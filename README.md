# Palworld Server Panel

一个面向 Linux Palworld 专用服务器的轻量级网页配置面板。无需 Node.js、数据库或 Docker，后端只使用 Python 标准库。

> 非官方社区项目，与 Pocketpair 无隶属或授权关系。Palworld 是其权利人的商标。

## 功能

- 覆盖 Palworld 1.0.0 Linux 服务端当前生成的 119 项配置。
- 根据数据类型使用开关、下拉菜单、滑块、精确数字框、文本框或高级列表输入。
- 提供中文说明、参数范围、原始参数名、好友服建议和玩法预设。
- 保存前展示修改清单，密码自动遮蔽。
- 每次保存和恢复前自动备份 `PalWorldSettings.ini`。
- 原子写入配置，校验字段类型和范围。
- 保存后重启 Palworld，并等待 UDP 游戏端口恢复后再显示成功。
- 查看服务状态、最近日志、配置备份并一键恢复。
- 面板默认只监听 `127.0.0.1`，通过 SSH 隧道安全访问。

## 适用环境

- Ubuntu 或其他使用 systemd 的 Linux。
- 已经安装并能正常运行的 Palworld Dedicated Server。
- Palworld 由 systemd 服务管理，默认服务名为 `palworld`。
- Python 3.10 或更高版本。
- 安装用户具有 `sudo` 权限。

本项目不会安装 Palworld 游戏服务器。请先按照 [Palworld 官方 Dedicated Server 文档](https://docs.palworldgame.com/)完成游戏服务部署。

## 快速安装

在 Palworld 服务器上执行：

```bash
git clone https://github.com/Pugelababy6956/palworld-server-panel.git
cd palworld-server-panel
sudo bash scripts/install.sh
```

安装完成会打印面板用户名、随机密码和 SSH 隧道命令。默认值：

```text
Palworld 配置：/opt/palworld/server/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini
Palworld 服务：palworld
游戏端口：8211/udp
面板地址：127.0.0.1:8080
```

安装路径或服务名不同，请在安装命令前指定：

```bash
sudo env \
  PALWORLD_CONFIG=/path/to/PalWorldSettings.ini \
  PALWORLD_SERVICE=palserver \
  PALWORLD_GAME_PORT=8211 \
  bash scripts/install.sh
```

## 打开面板

不要在云安全组中开放面板端口。请在自己的电脑上建立 SSH 隧道。

Windows PowerShell、macOS 或 Linux：

```bash
ssh -N -L 18080:127.0.0.1:8080 \
  -o ServerAliveInterval=30 \
  -o ServerAliveCountMax=3 \
  USER@SERVER_IP
```

保持终端窗口开启，然后访问：

```text
http://127.0.0.1:18080
```

Windows 用户也可以使用仓库中的脚本：

```powershell
.\scripts\open-tunnel.ps1 -Server SERVER_IP -User ubuntu
```

## 基本使用

1. 修改需要的参数。被修改的字段会显示黄色标记。
2. 点击“保存并重启”。
3. 在确认窗口检查旧值与新值。
4. 确认后，面板自动备份配置并重启游戏。
5. 等待顶部状态变为“游戏就绪”。

`RCON`、`REST API`、身份验证和网络端口位于“更多参数 → 网络与管理”。不了解用途时请保持默认值。

## 更新

```bash
cd palworld-server-panel
git pull
sudo bash scripts/update.sh
```

更新面板不会重启 Palworld 游戏服务。

## 健康检查

```bash
sudo bash scripts/check.sh
```

也可以手动查看：

```bash
sudo systemctl status palworld-panel
sudo journalctl -u palworld-panel -n 100 --no-pager
sudo systemctl status palworld
```

## 卸载

```bash
sudo bash scripts/uninstall.sh
```

卸载不会删除游戏配置、世界存档或面板创建的配置备份。

## 文档

- [详细部署](docs/DEPLOYMENT.md)
- [参数与日常使用](docs/USAGE.md)
- [故障排查](docs/TROUBLESHOOTING.md)
- [安全说明](SECURITY.md)

## 项目结构

```text
app.py                    Python 标准库后端
static/                   HTML、CSS 和 JavaScript 前端
scripts/install.sh        安装与 systemd 配置
scripts/update.sh         更新面板代码
scripts/uninstall.sh      卸载面板
scripts/check.sh          健康检查
scripts/open-tunnel.ps1   Windows SSH 隧道助手
tests/                    配置解析与安全测试
```

## 开发与测试

项目没有第三方运行时依赖。

```bash
python3 -m py_compile app.py
node --check static/app.js
bash -n scripts/*.sh
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
