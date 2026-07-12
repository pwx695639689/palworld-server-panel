# 故障排查

## 页面打不开

确认 SSH 隧道窗口仍在运行：

```bash
ssh -N -L 18080:127.0.0.1:8080 \
  -o ServerAliveInterval=30 \
  -o ServerAliveCountMax=3 \
  USER@SERVER_IP
```

服务器端检查：

```bash
sudo systemctl status palworld-panel
sudo ss -ltnp | grep ':8080'
```

正常情况下只应监听 `127.0.0.1:8080`。

## 显示“隧道断开”或无法连接

不要刷新页面，未保存的表单修改仍保留在浏览器中。重新建立 SSH 隧道后再次点击保存。

## 显示 Origin rejected

新版面板支持 SSH 本地端口转发，并要求浏览器 `Origin` 与请求 `Host` 一致。先更新面板：

```bash
git pull
sudo bash scripts/update.sh
```

不要使用其他网站反向代理面板，除非代理正确保留主机与来源并提供 TLS。

## 保存后游戏未恢复

查看状态和日志：

```bash
sudo bash scripts/check.sh
sudo journalctl -u palworld -n 150 --no-pager
sudo journalctl -u palworld-panel -n 100 --no-pager
```

确认 UDP 端口监听：

```bash
sudo ss -lunp | grep ':8211'
```

## 参数保存后没有效果

1. 保存前确认修改清单包含目标参数。
2. 保存后等待顶部显示“游戏就绪”。
3. 重新读取配置，确认字段仍是新值。
4. 查阅 Palworld 当前版本文档；部分字段是预留、弃用或只在特定模式下生效。
5. `PublicPort` 不会改变实际监听端口。

## 找不到 Palworld 服务

查找实际服务名：

```bash
systemctl list-units --type=service | grep -i pal
```

使用真实服务名重新安装：

```bash
sudo env PALWORLD_SERVICE=palserver bash scripts/install.sh
```

## 配置路径不同

查找配置：

```bash
sudo find /opt /srv /home -path '*/LinuxServer/PalWorldSettings.ini' 2>/dev/null
```

然后指定路径安装：

```bash
sudo env PALWORLD_CONFIG=/real/path/PalWorldSettings.ini bash scripts/install.sh
```
