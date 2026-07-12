# Contributing

欢迎提交问题和改进。提交代码前请：

1. 不要在 issue、日志、截图或测试夹具中提交真实服务器 IP、密码、存档或玩家信息。
2. 保持后端只依赖 Python 标准库，除非新依赖能解决明确且重要的问题。
3. 新参数必须加入字段白名单，并给出类型、范围、中文说明和合适的 UI 分类。
4. 网络与身份验证功能必须默认关闭或保持本机可见。
5. 为配置解析、验证和保存行为补充测试。

本地检查：

```bash
python3 -m py_compile app.py
node --check static/app.js
bash -n scripts/*.sh
python3 -m unittest discover -s tests -v
```

提交信息请简短说明行为变化。涉及 bug 修复时，在 PR 描述中写明根因、修复方式和验证方法。
