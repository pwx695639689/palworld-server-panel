import importlib.util
import os
import re
import tempfile
import unittest
from pathlib import Path


os.environ.setdefault("PANEL_PASSWORD", "test-password")
ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("palworld_panel", ROOT / "app.py")
panel = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(panel)


SAMPLE = """[/Script/Pal.PalGameWorldSettings]
OptionSettings=(ServerName=\"Test Server\",ExpRate=1.000000,bEnableFastTravel=True,CrossplayPlatforms=(Steam,Xbox,PS5,Mac),DenyTechnologyList=)
"""


class PanelTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.config = root / "PalWorldSettings.ini"
        self.config.write_text(SAMPLE, encoding="utf-8")
        panel.CONFIG_PATH = self.config
        panel.BACKUP_DIR = root / "backups"

    def tearDown(self):
        self.temp.cleanup()

    def test_parser_preserves_nested_platform_list(self):
        _, pairs, _ = panel.read_document()
        values = dict(pairs)
        self.assertEqual(values["CrossplayPlatforms"], "(Steam,Xbox,PS5,Mac)")

    def test_save_updates_only_requested_values_and_creates_backup(self):
        backup = panel.save_config({"ExpRate": 2.5, "bEnableFastTravel": False})
        text = self.config.read_text(encoding="utf-8")
        self.assertIn("ExpRate=2.500000", text)
        self.assertIn("bEnableFastTravel=False", text)
        self.assertIn("CrossplayPlatforms=(Steam,Xbox,PS5,Mac)", text)
        self.assertTrue((panel.BACKUP_DIR / backup).is_file())

    def test_rejects_unknown_and_unsafe_raw_values(self):
        with self.assertRaises(ValueError):
            panel.save_config({"UnknownSetting": 1})
        with self.assertRaises(ValueError):
            panel.validate_value("$(unsafe)", panel.FIELDS["DenyTechnologyList"])

    def test_forwarded_local_origin_is_allowed(self):
        request = type("Request", (), {"headers": {"Host": "127.0.0.1:18080", "Origin": "http://127.0.0.1:18080"}})()
        self.assertTrue(panel.Handler.valid_origin(request))

    def test_external_origin_is_rejected(self):
        request = type("Request", (), {"headers": {"Host": "127.0.0.1:18080", "Origin": "https://example.com"}})()
        self.assertFalse(panel.Handler.valid_origin(request))

    def test_current_server_schema_is_complete(self):
        self.assertEqual(len(panel.FIELDS), 119)
        self.assertEqual(sum(bool(spec.get("advanced")) for spec in panel.FIELDS.values()), 73)

    def test_panel_is_local_only_by_default(self):
        self.assertEqual(panel.HOST, "127.0.0.1")

    def test_local_markdown_links_exist(self):
        pattern = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")
        for markdown in ROOT.rglob("*.md"):
            for target in pattern.findall(markdown.read_text(encoding="utf-8")):
                path = (markdown.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(path.exists(), f"broken link in {markdown}: {target}")


if __name__ == "__main__":
    unittest.main()
