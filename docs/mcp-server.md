# Codex MCP 服务移除说明

[全书目录](../CATALOG.md) · [上一章 · 通过 ChatGPT 登录](sign-in-with-chatgpt.md) · [下一章 · 非交互模式](non-interactive-mode.md)

<details>
<summary>本章目录</summary>

- [使用 Codex App Server](#section-1)
- [将 Codex 连接到 MCP 工具](#section-2)

</details>

`codex mcp-server` 命令和独立的 `codex-mcp-server` 二进制文件均已移除。如果您的集成会运行其中任一命令，就必须在升级 Codex 前完成迁移。本页原有的 MCP 工具参考文档和 Agents SDK 示例已不再受支持。

<a name="section-1"></a>

## 使用 Codex App Server

如果您的集成需要身份验证、对话历史记录、审批功能以及流式接收智能体事件，请使用 [Codex App Server](app-server.md)。

App Server 使用自己的 [JSON-RPC 协议](app-server.md#protocol)。它不是 MCP 服务器，也无法直接替代 MCP 客户端。请更新您的集成，将原有的 MCP 工具调用改为通过 App Server 协议通信。app-server 命令仍处于实验阶段，不支持生产环境中的工作负载。

<a name="section-2"></a>

## 将 Codex 连接到 MCP 工具

Codex 仍然支持[外部 MCP 服务器](extend/mcp.md)。请使用 `codex mcp` 管理这些连接。此次移除仅影响将 Codex 作为 MCP 服务器运行的用法。

---

[全书目录](../CATALOG.md) · [上一章 · 通过 ChatGPT 登录](sign-in-with-chatgpt.md) · [下一章 · 非交互模式](non-interactive-mode.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/mcp-server)
