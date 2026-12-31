# Security Policy / 安全问题报告

If you discover a potential credential exposure, unauthorized access path, or privacy issue involving **CaiXiaoYun AI MCP (`caixiaoyun-ai`)**, please report it privately to **info@caixiaoyun.com.cn** with the subject `CaiXiaoYun AI MCP Security Report`.

Please include the MCP client name/version, timestamp, affected tool or flow, and desensitized reproduction details. Do **not** include API keys, OAuth tokens, SMS verification codes, customer records, or personal identity numbers in emails, public issues, or screenshots.

If you suspect a credential has been exposed, immediately revoke the API key or disconnect the OAuth client in your CaiXiaoYun Workbench console:
[Manage Connected AI Clients](https://my.caixiaoyun.com.cn/workbench/#/me/agent).

## Offline Repository Audit

Run the zero-dependency audit script from the repository root to verify JSON schemas, icon integrity, and zero credential/superlative leakage:

```sh
python3 -B scripts/audit_public_repo.py
```
