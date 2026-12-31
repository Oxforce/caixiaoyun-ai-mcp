# Changelog

## v1.0.0 (2026-12-31)

- Initial public documentation and registry manifest release for **CaiXiaoYun AI MCP (`caixiaoyun-ai`)**.
- Remote Streamable HTTP endpoint (`https://my.caixiaoyun.com.cn/ai/mcp/client`) with OAuth 2.1 (RFC 7591 DCR + PKCE S256) and Bearer API Key support.
- Covers 24 deterministic Chinese SME tax calculators (`E01`–`E55`), 4 business decision checkup scenarios (`rd-tech`, `new-company`, `qual-upgrade`, `switch-close`), desensitized public-record checkup summaries, authorized enterprise bookkeeping progress, and read-only business ledger queries.
- Includes `server.json` (Official MCP Registry schema), `glama.json`, and client configuration examples for Claude Code, Cursor, Codex CLI, WorkBuddy, QwenWork, and generic Streamable HTTP hosts.
