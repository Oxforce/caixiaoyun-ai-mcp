# 财小云 AI MCP（`caixiaoyun-ai`）

[![MCP Streamable HTTP](https://img.shields.io/badge/MCP-Streamable_HTTP-126596)](https://my.caixiaoyun.com.cn/ai/mcp/client)
[![Auth OAuth 2.1](https://img.shields.io/badge/Auth-OAuth_2.1-08775b)](https://my.caixiaoyun.com.cn/workbench/#/me/agent)
[![License MIT](https://img.shields.io/badge/License-MIT-475569)](LICENSE)

[English](README_EN.md) ｜ [官方网站](https://caixiaoyun.com.cn/) ｜ [接入我的 AI（控制台）](https://my.caixiaoyun.com.cn/workbench/#/me/agent) ｜ [魔搭 ModelScope](https://www.modelscope.cn/mcp/servers/ZTCCloud/caixiaoyun-ai)

**财小云 AI MCP（`caixiaoyun-ai`）** 是面向中国中小企业的确定性商事与税费试算、经营决策自查、企业公示体检脱敏摘要、企业空间进度与生意账只读查询远程 MCP 服务，由**财小云（深圳市财芯科技有限公司，中兴新云旗下）**运营。

> **双服务分工**：本服务负责确定性税费计算、经营自查与本人/企业账务只读工作流，**不检索官方法规原文**；如需检索中国财税法律、企业会计准则原文、按业务日核验效力与逐字审校引文，请搭配同主体开源文档仓 [**中国财税知识库 MCP（`Oxforce/china-tax-mcp`）**](https://github.com/Oxforce/china-tax-mcp)。

---

## 能做什么

| 模块 | 权限 Scope | 核心能力 | 计费与复验边界 |
| :--- | :--- | :--- | :--- |
| **24 项确定性税费试算** | `calc:read` | 股东发工资 vs 分红（`E25`）、小型微利企业所得税（`E01`）、六税两费（`E02`）、研发费用加计扣除（`E03`）、软件即征即退（`E04`）、小规模增值税（`E17`）、增值税身份选择（`E18`）、年终奖计税对比（`E36`）、家庭个税最优分配（`E53`）、设备一次性扣除（`E47`）、汇算纳税调整（`E51`）、进项抵扣与转出（`E52`）、留抵退税（`E54`）、以前年度错账调整（`E55`）等全部 24 项确定性算子 | **0 点免费、只读、免短信复验** |
| **4 类经营决策自查** | `calc:read` | 新设研发科技企业（`rd-tech`）、新设企业主体与税制（`new-company`）、科技资质升级（`qual-upgrade`）、换代账与注销前风险核查（`switch-close`），输出五档优先级清单与时间门槛 | **0 点免费、只读、免短信复验** |
| **企业公示体检脱敏摘要** | `checkup:read` | 读取本人账号在财小云工作台已生成的企业公示体检报告列表与脱敏摘要（得分、命中规则、优先待办、未覆盖项），自动剥离开户行与银行账号等高敏字段 | 只读、免短信复验；对话内不实时查企、不下单扣款 |
| **企业空间进度与资料交接** | `portal:read` / `portal:write` | `portal:read` 查看已授权企业本月记账报税进度、服务单、缺件数与待办；`portal:write` 生成 10 分钟有效一次性网页上传链接与 3 级网页本人确认卡 | 按指定企业隔离；每 7 天本人复验；签约/付款/退款保留在网页 |
| **生意账只读查询** | `bizledger:read` | 查看已授权个人或企业生意账账本的月度收支概览、缺票流水、应收应付往来与 0 点规则查账 | 个人与企业空间严格隔离；严格只读（无入账/删除工具） |

---

## 快速接入（Remote Streamable HTTP）

- **远程端点 URL**：`https://my.caixiaoyun.com.cn/ai/mcp/client`
- **认证方式**：支持 **OAuth 2.1（RFC 7591 动态注册 + PKCE S256，推荐）** 与 **Bearer API Key**。

### 1. Claude Code（推荐 OAuth 2.1）

```sh
claude mcp add --transport http caixiaoyun-ai https://my.caixiaoyun.com.cn/ai/mcp/client
```

完整说明见 [examples/claude-code.md](examples/claude-code.md)。

### 2. Cursor / 通用 Streamable HTTP 客户端

```json
{
  "mcpServers": {
    "caixiaoyun-ai": {
      "type": "streamableHttp",
      "url": "https://my.caixiaoyun.com.cn/ai/mcp/client"
    }
  }
}
```

如需使用 API Key（可在[财小云工作台「接入我的 AI」](https://my.caixiaoyun.com.cn/workbench/#/me/agent)按最小权限签发）：

```json
{
  "mcpServers": {
    "caixiaoyun-ai": {
      "type": "streamableHttp",
      "url": "https://my.caixiaoyun.com.cn/ai/mcp/client",
      "headers": {
        "Authorization": "Bearer ${CAIXIAOYUN_AI_API_KEY}"
      }
    }
  }
}
```

更多客户端配置示例：
- [Cursor 配置](examples/cursor.json)
- [Codex CLI 配置](examples/codex.toml)
- [WorkBuddy 接入指南](examples/workbuddy.md)
- [千问办公接入指南](examples/qwenwork.md)
- [通用 Streamable HTTP 配置](examples/generic-streamable-http.json)
- [可直接提问的示例集](examples/sample-prompts.md)

---

## 已上线 / 在审官方平台生态

- **千问办公开放平台**：连接器「财小云 AI」（已公开发布）＋高频单技能「中小企业税费与分红试算」「新设与研发科技企业合规自查」
- **魔搭 ModelScope MCP 广场**：[`@ZTCCloud/caixiaoyun-ai`](https://www.modelscope.cn/mcp/servers/ZTCCloud/caixiaoyun-ai)（Hosted Remote MCP）
- **腾讯 WorkBuddy 开放平台**：连接器「财小云 AI」（v1.5.1，支持原生 OAuth 2.1 一键连接）

---

## 安全、隐私与免责声明

- 本公开仓库仅包含文档、接入配置示例、安全说明与元数据清单，**不包含任何后端业务源码、数据库、客户数据或密钥**。
- 试算与经营自查仅需提供脱敏数字与业务口径，请勿在对话中发送密码、短信验证码、身份证号或完整银行账号。
- 试算、经营自查与体检摘要结果仅供业务决策与内部核对参考，不替代正式纳税申报，也不构成企业征信产品、税务或法律意见。
- 安全问题报告请见 [SECURITY.md](SECURITY.md) 或邮件联系 <info@caixiaoyun.com.cn>。
