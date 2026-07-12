# Security Policy

## Design

The panel listens on `127.0.0.1` by default and is intended to be reached through an SSH tunnel. Basic authentication credentials therefore travel inside SSH encryption and the panel does not need a public management port.

Do not change `PANEL_HOST` to `0.0.0.0` unless you have added TLS, a restrictive firewall, and an additional authentication layer. The built-in Palworld REST API and RCON controls can expose administrative capabilities; keep them disabled unless you understand and secure them.

## Reporting a vulnerability

Please open a GitHub security advisory or contact the repository owner privately. Do not publish credentials, server addresses, save files, or exploit details in a public issue.

## Credential rotation

Change the panel password in `/etc/palworld-panel.env`, then restart the panel:

```bash
sudoedit /etc/palworld-panel.env
sudo systemctl restart palworld-panel
```
