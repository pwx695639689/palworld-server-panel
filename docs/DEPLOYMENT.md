# 详细部署

## 1. 部署前检查

确认 Palworld 游戏服务已经运行：

```bash
systemctl is-active palworld
sudo ss -lunp | grep ':8211'
```

确认配置文件存在：

```bash
sudo test -f /opt/palworld/server/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini
```

如果服务名或路径不同，记录真实值，安装时通过环境变量传入。

## 2. 下载项目

```bash
git clone https://github.com/Pugelababy6956/palworld-server-panel.git
cd palworld-server-panel
```

## 3. 默认安装

```bash
sudo bash scripts/install.sh
```

安装器会：

- 检查 Palworld 配置和 systemd 服务；
- 安装缺少的 `python3`、`curl`、`openssl`；
- 把面板安装到 `/opt/palworld-panel`；
- 生成 `/etc/palworld-panel.env` 和随机面板密码；
- 创建并启用 `palworld-panel.service`；
- 保持面板仅监听 `127.0.0.1`；
- 通过本机 API 请求验证安装结果。

## 4. 自定义安装

支持的安装变量：

| 变量 | 默认值 | 用途 |
|---|---|---|
| `PALWORLD_CONFIG` | `/opt/palworld/server/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini` | 游戏配置文件 |
| `PALWORLD_SERVICE` | `palworld` | systemd 游戏服务名 |
| `PALWORLD_GAME_PORT` | `8211` | 游戏 UDP 监听端口 |
| `PALWORLD_BACKUP_DIR` | `/opt/palworld/config-backups` | 配置备份目录 |
| `PANEL_USER` | `admin` | 面板登录用户 |
| `PANEL_PASSWORD` | 随机生成 | 面板登录密码 |
| `PANEL_PORT` | `8080` | 面板本机端口 |
| `PANEL_INSTALL_DIR` | `/opt/palworld-panel` | 面板安装目录 |

示例：

```bash
sudo env \
  PALWORLD_CONFIG=/srv/palworld/Pal/Saved/Config/LinuxServer/PalWorldSettings.ini \
  PALWORLD_SERVICE=palserver \
  PALWORLD_GAME_PORT=8211 \
  PANEL_PORT=9080 \
  bash scripts/install.sh
```

## 5. SSH 隧道

面板不应直接暴露公网。在本地电脑运行：

```bash
ssh -N -L 18080:127.0.0.1:8080 \
  -o ServerAliveInterval=30 \
  -o ServerAliveCountMax=3 \
  -o ExitOnForwardFailure=yes \
  USER@SERVER_IP
```

然后访问 `http://127.0.0.1:18080`。

如果本机 `18080` 已被占用，可改成 `18081`，远端端口仍保持安装时的面板端口：

```bash
ssh -N -L 18081:127.0.0.1:8080 USER@SERVER_IP
```

## 6. 找回或修改面板登录信息

查看用户名和密码：

```bash
sudo grep -E '^PANEL_(USER|PASSWORD)=' /etc/palworld-panel.env
```

修改后重启面板：

```bash
sudoedit /etc/palworld-panel.env
sudo systemctl restart palworld-panel
```

修改面板配置不会重启 Palworld 游戏服务。

## 7. systemd 沙箱

面板需要以 root 身份运行，以便原子写入游戏配置并重启指定的 Palworld systemd 服务。服务单元启用了以下限制：

- `NoNewPrivileges=true`
- `PrivateTmp=true`
- `PrivateDevices=true`
- `ProtectHome=true`
- `ProtectSystem=strict`
- 仅允许写入游戏配置目录、配置备份目录和 systemd 运行目录
- 仅允许 `AF_UNIX`、`AF_INET`、`AF_INET6`

面板还使用字段白名单、类型与范围验证、Basic Auth、Origin/Host 同源检查以及原子替换来降低误操作风险。
