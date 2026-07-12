#!/usr/bin/env python3
import base64
import hmac
import json
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


CONFIG_PATH = Path(os.environ.get(
    "PALWORLD_CONFIG",
    "/opt/palworld/server/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini",
))
BACKUP_DIR = Path(os.environ.get("PALWORLD_BACKUP_DIR", "/opt/palworld/config-backups"))
STATIC_DIR = Path(__file__).resolve().parent / "static"
HOST = os.environ.get("PANEL_HOST", "127.0.0.1")
PORT = int(os.environ.get("PANEL_PORT", "8080"))
GAME_PORT = int(os.environ.get("PALWORLD_GAME_PORT", "8211"))
SERVICE_NAME = os.environ.get("PALWORLD_SERVICE", "palworld")
USERNAME = os.environ.get("PANEL_USER", "admin")
PASSWORD = os.environ.get("PANEL_PASSWORD", "")

FIELDS = {
    "ServerName": {"type": "string", "max": 80},
    "ServerDescription": {"type": "string", "max": 200},
    "ServerPassword": {"type": "string", "max": 64},
    "AdminPassword": {"type": "string", "max": 64},
    "ServerPlayerMaxNum": {"type": "int", "min": 1, "max": 32},
    "CrossplayPlatforms": {"type": "enum", "values": ["(Steam)", "(Steam,Xbox,PS5,Mac)"]},
    "ExpRate": {"type": "float", "min": 0.1, "max": 20},
    "PalCaptureRate": {"type": "float", "min": 0.1, "max": 20},
    "PalSpawnNumRate": {"type": "float", "min": 0.1, "max": 5},
    "CollectionDropRate": {"type": "float", "min": 0.1, "max": 20},
    "EnemyDropItemRate": {"type": "float", "min": 0.1, "max": 20},
    "PalEggDefaultHatchingTime": {"type": "float", "min": 0, "max": 240},
    "DayTimeSpeedRate": {"type": "float", "min": 0.1, "max": 5},
    "NightTimeSpeedRate": {"type": "float", "min": 0.1, "max": 5},
    "WorkSpeedRate": {"type": "float", "min": 0.1, "max": 20},
    "PlayerDamageRateAttack": {"type": "float", "min": 0.1, "max": 10},
    "PlayerDamageRateDefense": {"type": "float", "min": 0.1, "max": 10},
    "PalDamageRateAttack": {"type": "float", "min": 0.1, "max": 10},
    "PalDamageRateDefense": {"type": "float", "min": 0.1, "max": 10},
    "PlayerStomachDecreaceRate": {"type": "float", "min": 0.1, "max": 10},
    "PlayerStaminaDecreaceRate": {"type": "float", "min": 0.1, "max": 10},
    "PalStomachDecreaceRate": {"type": "float", "min": 0.1, "max": 10},
    "PalStaminaDecreaceRate": {"type": "float", "min": 0.1, "max": 10},
    "BuildObjectDeteriorationDamageRate": {"type": "float", "min": 0, "max": 10},
    "CollectionObjectRespawnSpeedRate": {"type": "float", "min": 0.1, "max": 10},
    "DeathPenalty": {"type": "enum", "values": ["None", "Item", "ItemAndEquipment", "All"]},
    "bIsPvP": {"type": "bool"},
    "bEnableFriendlyFire": {"type": "bool"},
    "bHardcore": {"type": "bool"},
    "bEnableInvaderEnemy": {"type": "bool"},
    "bEnableFastTravel": {"type": "bool"},
    "bIsShowJoinLeftMessage": {"type": "bool"},
    "bShowPlayerList": {"type": "bool"},
    "bAllowClientMod": {"type": "bool"},
    "bAllowGlobalPalboxExport": {"type": "bool"},
    "bAllowGlobalPalboxImport": {"type": "bool"},
    "bIsUseBackupSaveData": {"type": "bool"},
    "GuildPlayerMaxNum": {"type": "int", "min": 1, "max": 100},
    "BaseCampMaxNumInGuild": {"type": "int", "min": 1, "max": 10},
    "BaseCampWorkerMaxNum": {"type": "int", "min": 1, "max": 50},
    "BaseCampMaxNum": {"type": "int", "min": 1, "max": 1024},
    "DropItemMaxNum": {"type": "int", "min": 100, "max": 50000},
    "MaxBuildingLimitNum": {"type": "int", "min": 0, "max": 100000},
    "AutoSaveSpan": {"type": "float", "min": 10, "max": 3600},
    "SupplyDropSpan": {"type": "int", "min": 1, "max": 10080},
    "ChatPostLimitPerMinute": {"type": "int", "min": 1, "max": 600},
}


def advanced(kind, label, group, help_text, **limits):
    return {"type": kind, "label": label, "group": group, "help": help_text, "advanced": True, **limits}


FIELDS.update({
    # Survival and combat
    "PlayerAutoHPRegeneRate": advanced("float", "玩家自然回血倍率", "生存与战斗", "越高，玩家自然恢复生命越快。", min=0, max=20),
    "PlayerAutoHpRegeneRateInSleep": advanced("float", "玩家睡眠回血倍率", "生存与战斗", "玩家睡眠状态下的生命恢复倍率。", min=0, max=20),
    "PalAutoHPRegeneRate": advanced("float", "帕鲁自然回血倍率", "生存与战斗", "越高，帕鲁自然恢复生命越快。", min=0, max=20),
    "PalAutoHpRegeneRateInSleep": advanced("float", "帕鲁盒内回血倍率", "生存与战斗", "帕鲁在帕鲁盒内的生命恢复倍率。", min=0, max=20),
    "BuildObjectHpRate": advanced("float", "建筑生命值倍率", "生存与战斗", "越高，建筑可承受的伤害越多。", min=0.1, max=20),
    "BuildObjectDamageRate": advanced("float", "建筑承受伤害倍率", "生存与战斗", "越低，建筑受到的伤害越少。", min=0, max=20),
    "CollectionObjectHpRate": advanced("float", "采集物生命值倍率", "生存与战斗", "越高，矿石和树木需要更多攻击才能破坏。", min=0.1, max=20),
    "ItemWeightRate": advanced("float", "物品重量倍率", "生存与战斗", "越低，物品占用负重越少。", min=0, max=20),
    "EquipmentDurabilityDamageRate": advanced("float", "装备耐久损耗倍率", "生存与战斗", "越低，装备耐久消耗越慢。", min=0, max=20),
    "ItemCorruptionMultiplier": advanced("float", "食物腐败速度倍率", "生存与战斗", "越低，食物保存时间越长。", min=0, max=20),
    "MonsterFarmActionSpeedRate": advanced("float", "放牧生产速度倍率", "生存与战斗", "帕鲁在牧场生产物品的速度倍率。", min=0.1, max=20),

    # World features
    "RandomizerType": advanced("enum", "帕鲁随机化模式", "世界功能", "None 关闭；Region 按区域随机；All 完全随机。", values=["None", "Region", "All"]),
    "RandomizerSeed": advanced("string", "随机化种子", "世界功能", "相同种子可生成相同的随机化结果。", max=128),
    "bIsRandomizerPalLevelRandom": advanced("bool", "帕鲁等级完全随机", "世界功能", "关闭时等级仍遵循区域的大致范围。"),
    "bEnableAimAssistPad": advanced("bool", "手柄辅助瞄准", "世界功能", "允许手柄玩家使用辅助瞄准。"),
    "bEnableAimAssistKeyboard": advanced("bool", "键鼠辅助瞄准", "世界功能", "允许键盘鼠标玩家使用辅助瞄准。"),
    "bAutoResetGuildNoOnlinePlayers": advanced("bool", "自动清理长期离线公会", "世界功能", "开启后按离线时长自动删除公会建筑和基地帕鲁。"),
    "AutoResetGuildTimeNoOnlinePlayers": advanced("float", "公会自动清理时间（小时）", "世界功能", "仅在自动清理离线公会开启时生效。", min=1, max=8760),
    "bEnableNonLoginPenalty": advanced("bool", "启用长期未登录惩罚", "世界功能", "控制长期未登录相关惩罚机制。"),
    "bEnableFastTravelOnlyBaseCamp": advanced("bool", "仅允许基地间快速传送", "世界功能", "开启后限制快速传送只能在基地之间进行。"),
    "bIsStartLocationSelectByMap": advanced("bool", "允许地图选择出生点", "世界功能", "允许新玩家从地图选择开始位置。"),
    "bExistPlayerAfterLogout": advanced("bool", "玩家离线后保留身体", "世界功能", "离线后角色会留在原地睡眠。"),
    "bInvisibleOtherGuildBaseCampAreaFX": advanced("bool", "隐藏其他公会基地范围", "世界功能", "控制其他公会基地边界效果的显示。"),
    "bBuildAreaLimit": advanced("bool", "限制特殊地点附近建造", "世界功能", "阻止在传送点等特殊设施附近建造。"),
    "EnablePredatorBossPal": advanced("bool", "启用掠食者头目帕鲁", "世界功能", "控制掠食者头目帕鲁是否出现。"),
    "DenyTechnologyList": advanced("raw", "禁用科技 ID 列表", "世界功能", "高级格式，例如 (\"PALBOX\",\"RepairBench\")；留空表示不禁用。", max=2000),
    "GuildRejoinCooldownMinutes": advanced("int", "重新加入公会冷却（分钟）", "世界功能", "退出公会后再次加入公会需要等待的时间。", min=0, max=10080),
    "bEnableBuildingPlayerUIdDisplay": advanced("bool", "建筑显示建造者 ID", "世界功能", "在建筑上显示创建者的玩家 ID。"),
    "bAllowEnhanceStat_Health": advanced("bool", "允许加点生命", "世界功能", "允许玩家把属性点分配到生命值。"),
    "bAllowEnhanceStat_Attack": advanced("bool", "允许加点攻击", "世界功能", "允许玩家把属性点分配到攻击。"),
    "bAllowEnhanceStat_Stamina": advanced("bool", "允许加点体力", "世界功能", "允许玩家把属性点分配到体力。"),
    "bAllowEnhanceStat_Weight": advanced("bool", "允许加点负重", "世界功能", "允许玩家把属性点分配到负重。"),
    "bAllowEnhanceStat_WorkSpeed": advanced("bool", "允许加点工作速度", "世界功能", "允许玩家把属性点分配到工作速度。"),

    # PvP and voice
    "bEnablePlayerToPlayerDamage": advanced("bool", "玩家可互相造成伤害", "PvP 与语音", "独立控制玩家之间是否能造成伤害。"),
    "bPalLost": advanced("bool", "死亡永久失去队伍帕鲁", "PvP 与语音", "高风险规则：死亡后永久失去队伍中的帕鲁。"),
    "bCharacterRecreateInHardcore": advanced("bool", "硬核死亡后可重建角色", "PvP 与语音", "仅在硬核模式下使用。"),
    "bCanPickupOtherGuildDeathPenaltyDrop": advanced("bool", "可拾取其他公会死亡掉落", "PvP 与语音", "允许拾取其他公会玩家的死亡惩罚掉落。"),
    "bEnableDefenseOtherGuildPlayer": advanced("bool", "允许防御其他公会玩家", "PvP 与语音", "与公会对抗和基地防御行为有关。"),
    "BlockRespawnTime": advanced("float", "复活冷却（秒）", "PvP 与语音", "玩家死亡后再次复活前的基础等待时间。", min=0, max=3600),
    "RespawnPenaltyDurationThreshold": advanced("float", "复活惩罚存活阈值（秒）", "PvP 与语音", "存活达到该时间后，再次死亡会应用复活惩罚倍率。", min=0, max=86400),
    "RespawnPenaltyTimeScale": advanced("float", "复活冷却惩罚倍率", "PvP 与语音", "满足阈值后应用到复活冷却的倍率。", min=0, max=100),
    "bDisplayPvPItemNumOnWorldMap_BaseCamp": advanced("bool", "地图显示基地 PvP 物品数", "PvP 与语音", "在世界地图显示各基地的 PvP 专用物品数量。"),
    "bDisplayPvPItemNumOnWorldMap_Player": advanced("bool", "地图显示玩家 PvP 物品数", "PvP 与语音", "在世界地图显示玩家位置和 PvP 专用物品数量。"),
    "bAdditionalDropItemWhenPlayerKillingInPvPMode": advanced("bool", "PvP 击杀掉落额外物品", "PvP 与语音", "开启后玩家击杀会掉落指定额外物品。"),
    "AdditionalDropItemWhenPlayerKillingInPvPMode": advanced("string", "PvP 额外掉落物品 ID", "PvP 与语音", "仅在 PvP 额外掉落开关开启时生效。", max=128),
    "AdditionalDropItemNumWhenPlayerKillingInPvPMode": advanced("int", "PvP 额外掉落数量", "PvP 与语音", "指定 PvP 击杀额外物品的数量。", min=0, max=10000),
    "bEnableVoiceChat": advanced("bool", "启用游戏内语音", "PvP 与语音", "开启服务器内置语音聊天。"),
    "VoiceChatMaxVolumeDistance": advanced("float", "语音满音量距离", "PvP 与语音", "在该距离内语音不会衰减。", min=0, max=100000),
    "VoiceChatZeroVolumeDistance": advanced("float", "语音静音距离", "PvP 与语音", "超过该距离后听不到语音。", min=0, max=100000),

    # Performance and replication
    "PhysicsActiveDropItemMaxNum": advanced("int", "启用物理的掉落物上限", "性能与同步", "-1 使用游戏默认；提高会增加物理计算负载。", min=-1, max=50000),
    "DropItemMaxNum_UNKO": advanced("int", "特殊区域掉落物上限", "性能与同步", "UNKO 特殊区域允许保留的掉落物数量。", min=0, max=50000),
    "DropItemAliveMaxHours": advanced("float", "掉落物保留时间（小时）", "性能与同步", "越高，地图掉落物保留越久。", min=0, max=720),
    "ServerReplicatePawnCullDistance": advanced("float", "帕鲁同步距离（厘米）", "性能与同步", "官方范围 5000–15000；越高网络和 CPU 压力越大。", min=5000, max=15000),
    "ItemContainerForceMarkDirtyInterval": advanced("float", "容器强制同步间隔（秒）", "性能与同步", "打开容器界面时强制重新同步的间隔。", min=0.1, max=60),
    "PlayerDataPalStorageUpdateCheckTickInterval": advanced("float", "玩家帕鲁存储检查间隔", "性能与同步", "内部同步间隔，建议保持默认。", min=0.1, max=60),
    "AutoTransferMasterCheckIntervalSeconds": advanced("float", "公会会长转移检查间隔（秒）", "性能与同步", "检查是否需要自动转移公会会长的周期。", min=60, max=86400),
    "AutoTransferMasterThresholdDays": advanced("int", "公会会长转移阈值（天）", "性能与同步", "会长离线达到该天数后允许自动转移。", min=1, max=3650),
    "MaxGuildsPerFrame": advanced("int", "每帧处理公会数量", "性能与同步", "内部性能参数，建议保持默认。", min=1, max=1000),
    "BuildingNameDisplayCacheTTLSeconds": advanced("int", "建筑名称缓存时间（秒）", "性能与同步", "建筑名称显示数据的缓存有效期。", min=0, max=86400),

    # Network and management
    "PublicIP": advanced("string", "社区服务器公网 IP", "网络与管理", "仅用于社区服务器信息，不改变实际监听地址。", max=64),
    "PublicPort": advanced("int", "社区服务器公开端口", "网络与管理", "仅用于社区服务器信息，不改变服务实际监听端口。", min=1, max=65535),
    "RCONEnabled": advanced("bool", "启用 RCON", "网络与管理", "高风险：启用前应设置防火墙并确认管理员密码安全。"),
    "RCONPort": advanced("int", "RCON 端口", "网络与管理", "启用 RCON 后使用的 TCP 端口。", min=1, max=65535),
    "RESTAPIEnabled": advanced("bool", "启用 REST API", "网络与管理", "高风险：API 尚未提供 HTTPS，官方不建议直接暴露公网。"),
    "RESTAPIPort": advanced("int", "REST API 端口", "网络与管理", "启用 REST API 后使用的监听端口。", min=1, max=65535),
    "Region": advanced("string", "服务器地区", "网络与管理", "社区服务器列表使用的地区文本。", max=64),
    "bUseAuth": advanced("bool", "启用平台身份验证", "网络与管理", "建议保持开启。"),
    "BanListURL": advanced("string", "封禁列表 URL", "网络与管理", "服务器获取官方或自定义封禁列表的地址。", max=500),
    "LogFormatType": advanced("enum", "日志格式", "网络与管理", "Text 便于阅读；Json 便于程序处理。", values=["Text", "Json"]),

    # Compatibility and reserved fields generated by the server
    "Difficulty": advanced("string", "难度预留值", "兼容与预留", "当前自定义服务器通常保持 None；官方标记部分参数为预留或弃用。", max=32),
    "bActiveUNKO": advanced("bool", "特殊区域功能开关", "兼容与预留", "服务端生成的兼容参数，建议保持默认。"),
    "bIsMultiplay": advanced("bool", "多人模式内部标记", "兼容与预留", "专用服务器内部兼容参数，建议保持默认。"),
    "CoopPlayerMaxNum": advanced("int", "合作模式人数上限", "兼容与预留", "主要用于非专用服务器合作模式。", min=1, max=32),
})


def run(*args):
    return subprocess.run(args, text=True, capture_output=True, timeout=15)


def service_status():
    active = run("systemctl", "is-active", SERVICE_NAME).stdout.strip() == "active"
    enabled = run("systemctl", "is-enabled", SERVICE_NAME).stdout.strip() == "enabled"
    listeners = run("ss", "-lun").stdout if active else ""
    ready = active and f":{GAME_PORT} " in listeners
    return {"active": active, "enabled": enabled, "ready": ready}


def split_settings(value):
    parts, current, depth, quoted, escaped = [], [], 0, False, False
    for char in value:
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\" and quoted:
            current.append(char)
            escaped = True
        elif char == '"':
            current.append(char)
            quoted = not quoted
        elif not quoted and char == "(":
            depth += 1
            current.append(char)
        elif not quoted and char == ")":
            depth -= 1
            current.append(char)
        elif not quoted and depth == 0 and char == ",":
            parts.append("".join(current))
            current = []
        else:
            current.append(char)
    if current:
        parts.append("".join(current))
    return parts


def read_document(path=None):
    path = path or CONFIG_PATH
    text = path.read_text(encoding="utf-8")
    match = re.search(r"OptionSettings=\((.*)\)\s*$", text, re.DOTALL)
    if not match:
        raise ValueError("OptionSettings format is invalid")
    prefix = text[:match.start(1)]
    suffix = text[match.end(1):]
    pairs = []
    for item in split_settings(match.group(1)):
        key, sep, raw = item.partition("=")
        if sep:
            pairs.append([key.strip(), raw.strip()])
    return prefix, pairs, suffix


def decode_value(raw, spec):
    kind = spec["type"]
    if kind == "string":
        if raw.startswith('"') and raw.endswith('"'):
            return raw[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        return raw
    if kind == "bool":
        return raw.lower() == "true"
    if kind == "int":
        return int(float(raw))
    if kind == "float":
        return float(raw)
    return raw


def validate_value(value, spec):
    kind = spec["type"]
    if kind == "string":
        value = str(value)
        if len(value) > spec["max"] or any(c in value for c in "\r\n"):
            raise ValueError("text is too long or contains a line break")
        return value
    if kind == "bool":
        if not isinstance(value, bool):
            raise ValueError("expected true or false")
        return value
    if kind == "enum":
        if value not in spec["values"]:
            raise ValueError("unsupported option")
        return value
    if kind == "raw":
        value = str(value).strip()
        if len(value) > spec["max"]:
            raise ValueError("raw value is too long")
        if not re.fullmatch(r'[A-Za-z0-9_.,()"\-\s]*', value):
            raise ValueError("raw value contains unsupported characters")
        return value
    number = int(value) if kind == "int" else float(value)
    if number < spec["min"] or number > spec["max"]:
        raise ValueError(f"must be between {spec['min']} and {spec['max']}")
    return number


def encode_value(value, spec):
    kind = spec["type"]
    if kind == "string":
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    if kind == "bool":
        return "True" if value else "False"
    if kind == "float":
        return f"{value:.6f}"
    return str(value)


def current_config():
    _, pairs, _ = read_document()
    raw_values = dict(pairs)
    values = {}
    for key, spec in FIELDS.items():
        if key in raw_values:
            try:
                values[key] = decode_value(raw_values[key], spec)
            except (TypeError, ValueError):
                values[key] = raw_values[key]
    return values


def save_config(changes):
    if not isinstance(changes, dict) or not changes:
        raise ValueError("No settings supplied")
    unknown = set(changes) - set(FIELDS)
    if unknown:
        raise ValueError(f"Unsupported settings: {', '.join(sorted(unknown))}")

    validated = {}
    for key, value in changes.items():
        try:
            validated[key] = validate_value(value, FIELDS[key])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{key}: {exc}") from exc

    prefix, pairs, suffix = read_document()
    found = set()
    for pair in pairs:
        key = pair[0]
        if key in validated:
            pair[1] = encode_value(validated[key], FIELDS[key])
            found.add(key)
    for key in validated.keys() - found:
        pairs.append([key, encode_value(validated[key], FIELDS[key])])

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = BACKUP_DIR / f"PalWorldSettings-{stamp}.ini"
    shutil.copy2(CONFIG_PATH, backup)

    content = prefix + ",".join(f"{key}={raw}" for key, raw in pairs) + suffix
    fd, temp_name = tempfile.mkstemp(prefix=".palworld-", dir=CONFIG_PATH.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        shutil.copystat(CONFIG_PATH, temp_name)
        os.replace(temp_name, CONFIG_PATH)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)
    return backup.name


def list_backups():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    items = sorted(BACKUP_DIR.glob("PalWorldSettings-*.ini"), reverse=True)[:20]
    return [{"name": p.name, "size": p.stat().st_size} for p in items]


def restore_backup(name):
    if not re.fullmatch(r"PalWorldSettings-\d{8}-\d{6}\.ini", name):
        raise ValueError("Invalid backup name")
    source = BACKUP_DIR / name
    if not source.is_file():
        raise ValueError("Backup not found")
    read_document(source)
    safety = BACKUP_DIR / f"PalWorldSettings-{datetime.now().strftime('%Y%m%d-%H%M%S')}.ini"
    shutil.copy2(CONFIG_PATH, safety)
    shutil.copy2(source, CONFIG_PATH)


class Handler(BaseHTTPRequestHandler):
    server_version = "PalworldPanel/1.0"

    def log_message(self, fmt, *args):
        print(f"{self.address_string()} - {fmt % args}", flush=True)

    def send_headers(self, status, content_type="application/json; charset=utf-8", length=None):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; img-src 'self' data:")
        if length is not None:
            self.send_header("Content-Length", str(length))
        self.end_headers()

    def json_response(self, status, data):
        payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_headers(status, length=len(payload))
        self.wfile.write(payload)

    def authorized(self):
        header = self.headers.get("Authorization", "")
        if not header.startswith("Basic "):
            return False
        try:
            supplied = base64.b64decode(header[6:]).decode("utf-8")
        except Exception:
            return False
        expected = f"{USERNAME}:{PASSWORD}"
        return bool(PASSWORD) and hmac.compare_digest(supplied, expected)

    def require_auth(self):
        if self.authorized():
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Palworld Control Panel", charset="UTF-8"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def valid_origin(self):
        origin = self.headers.get("Origin")
        if not origin:
            return True
        host_header = self.headers.get("Host", "")
        try:
            parsed_origin = urlparse(origin)
            parsed_host = urlparse(f"//{host_header}")
            origin_port = parsed_origin.port or 80
            host_port = parsed_host.port or 80
        except ValueError:
            return False
        loopback_hosts = {"127.0.0.1", "localhost", "::1"}
        return (
            parsed_origin.scheme == "http"
            and parsed_origin.hostname in loopback_hosts
            and parsed_host.hostname in loopback_hosts
            and parsed_origin.hostname == parsed_host.hostname
            and origin_port == host_port
        )

    def read_json(self):
        if self.headers.get_content_type() != "application/json":
            raise ValueError("Content-Type must be application/json")
        length = int(self.headers.get("Content-Length", "0"))
        if length < 1 or length > 65536:
            raise ValueError("Invalid request size")
        return json.loads(self.rfile.read(length))

    def do_GET(self):
        if not self.require_auth():
            return
        try:
            if self.path == "/" or self.path == "/index.html":
                data = (STATIC_DIR / "index.html").read_bytes()
                self.send_headers(200, "text/html; charset=utf-8", len(data))
                self.wfile.write(data)
            elif self.path == "/app.css":
                data = (STATIC_DIR / "app.css").read_bytes()
                self.send_headers(200, "text/css; charset=utf-8", len(data))
                self.wfile.write(data)
            elif self.path == "/app.js":
                data = (STATIC_DIR / "app.js").read_bytes()
                self.send_headers(200, "application/javascript; charset=utf-8", len(data))
                self.wfile.write(data)
            elif self.path == "/api/config":
                schema = {key: spec for key, spec in FIELDS.items() if spec.get("advanced")}
                self.json_response(200, {"config": current_config(), "status": service_status(), "backups": list_backups(), "advancedSchema": schema})
            elif self.path == "/api/status":
                self.json_response(200, {"status": service_status()})
            elif self.path == "/api/logs":
                result = run("journalctl", "-u", SERVICE_NAME, "--no-pager", "-n", "80", "-o", "short-iso")
                self.json_response(200, {"logs": result.stdout[-30000:]})
            else:
                self.json_response(404, {"error": "Not found"})
        except Exception as exc:
            self.json_response(500, {"error": str(exc)})

    def do_POST(self):
        if not self.require_auth():
            return
        if not self.valid_origin():
            self.json_response(403, {"error": "Origin rejected"})
            return
        try:
            body = self.read_json()
            if self.path == "/api/save":
                backup = save_config(body.get("config"))
                restarted = bool(body.get("restart", True))
                if restarted:
                    result = run("systemctl", "restart", SERVICE_NAME)
                    if result.returncode:
                        raise RuntimeError(result.stderr.strip() or "Restart failed")
                self.json_response(200, {"ok": True, "backup": backup, "restarted": restarted, "status": service_status()})
            elif self.path == "/api/restart":
                result = run("systemctl", "restart", SERVICE_NAME)
                if result.returncode:
                    raise RuntimeError(result.stderr.strip() or "Restart failed")
                self.json_response(200, {"ok": True, "status": service_status()})
            elif self.path == "/api/restore":
                restore_backup(str(body.get("name", "")))
                result = run("systemctl", "restart", SERVICE_NAME)
                if result.returncode:
                    raise RuntimeError(result.stderr.strip() or "Restart failed")
                self.json_response(200, {"ok": True, "status": service_status()})
            else:
                self.json_response(404, {"error": "Not found"})
        except (ValueError, json.JSONDecodeError) as exc:
            self.json_response(400, {"error": str(exc)})
        except Exception as exc:
            self.json_response(500, {"error": str(exc)})


if __name__ == "__main__":
    if not PASSWORD:
        raise SystemExit("PANEL_PASSWORD is required")
    print(f"Palworld panel listening on http://{HOST}:{PORT}")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
