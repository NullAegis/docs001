# 记忆

[全书目录](../../CATALOG.md) · [上一章 · 自定义行为](overview.md) · [下一章 · 电脑使用历史](computer-history.md)

<details>
<summary>本章目录</summary>

- [Codex 本地记忆的工作原理](#section-1)
- [本地记忆存储](#section-2)
- [按聊天控制本地记忆](#section-3)
- [检查本地记忆](#section-4)
- [配置本地记忆](#section-5)

</details>

有了记忆，ChatGPT 和 Codex 就能在后续工作中沿用先前的有用上下文。ChatGPT 网页版使用 ChatGPT 记忆，本地 Codex 客户端则使用独立的本地记忆存储和设置。

**app,cli,ide**

请将团队必须遵守的规范写入 `AGENTS.md` 或已纳入版本控制的文档。记忆可以帮助您回顾这些规范。对于必须始终遵守的规则，请勿仅依赖记忆。

**app**

在 ChatGPT 桌面应用中，您可以使用 `/memories` 分别决定当前聊天能否使用本地记忆，以及能否用于生成后续记忆。在**设置 > 个性化**中，您可以通过**启用 Codex 记忆**为所选设备开启或关闭此功能。通过**允许从使用工具的聊天中生成记忆**，您可以决定使用了 MCP 工具或网页搜索的聊天能否用于生成后续记忆。

要重置所选设备的记忆存储，请选择**删除 Codex 记忆**并确认。如果本机支持计算机历史记录功能，此操作还会清除本机的计算机历史记录。

**web**

您可以在**设置 > 个性化**中管理 ChatGPT 记忆。ChatGPT 网页版使用您的账号和工作空间可用的记忆设置，不使用 Codex 的本地记忆存储或本地记忆设置。

**cli**

在 Codex CLI 的交互式会话中，您可以使用 `/memories` 决定当前聊天能否使用已有的本地记忆，以及能否用于生成后续记忆。如果该命令不可用，请参阅[配置本地记忆](memories.md#configure-local-memories)。

**ide**

IDE 扩展程序使用所连接的 Codex 主机上的本地记忆存储。如果该主机已启用记忆，您可以使用与 Codex CLI 相同的设置来控制每个聊天的记忆行为。

**app**

[计算机历史记录](computer-history.md)是 macOS 桌面端的一项功能。它根据您在允许记录的应用和网站中的活动生成记忆和时间线，供 ChatGPT 和 Codex 参考。

<a id="how-memories-work"></a>
<a id="memory-storage"></a>
<a id="control-memories-per-thread"></a>
<a id="control-memories-per-chat"></a>
<a id="control-memories-per-task"></a>
<a id="review-memories"></a>

**app,cli,ide**

<a name="section-1"></a>

## Codex 本地记忆的工作原理

启用记忆后，Codex 可以从符合条件的过往聊天中提取有用的上下文，生成本地记忆文件。Codex 会跳过仍在进行的会话或短暂会话，并隐去所生成记忆字段中的机密信息。Codex 会在后台更新记忆，而不会在每次聊天结束时立即更新。

聊天结束后，记忆可能不会立即更新。Codex 会等到聊天闲置足够长的时间，以免过早总结仍在进行的工作。

如果您的 Codex 速率限制剩余额度占比低于设定的阈值，Codex 也可能跳过这一轮后台记忆生成，以免在您接近限额时消耗配额。

<a name="section-2"></a>

## 本地记忆存储

Codex 将记忆存储在您的 Codex 主目录下，默认路径为 `~/.codex`。请参阅[配置和状态的存储位置](../config-file/config-advanced.md#config-and-state-locations)，了解 Codex 如何使用 `CODEX_HOME`。

在新建的 Codex 主目录中启用记忆时，CLI 默认使用 `$CODEX_HOME/memories_v2/`。如果 `$CODEX_HOME/memories/` 已存在，CLI 默认继续使用该目录存储记忆。要显式指定版本，请设置 `memories.version`。如果没有显式指定版本，设置 `memories.dual_write = false` 后，即使是新建的配置也会使用 v1。

使用桌面应用时，请检查 `$CODEX_HOME/memories/` 和 `$CODEX_HOME/memories_v2/` 这两个目录，查看生成的摘要及其在过往聊天中的依据。迁移期间，启用了记忆的新本地聊天可以从 `memories/` 读取记忆，并向两个目录写入记忆，即使使用的是新建的配置也是如此。

这些文件是 Codex 自动生成的状态文件。您可以在排查问题时或共享 Codex 主目录前检查这些文件，但请勿将手动编辑文件作为管理记忆的主要方式。

<a id="control-local-memories-per-task"></a>

<a name="section-3"></a>

## 按聊天控制本地记忆

在 ChatGPT 桌面应用和 Codex TUI 中，您可以使用 `/memories` 调整当前聊天的记忆设置。您可以分别决定当前聊天能否使用已有记忆，以及 Codex 能否根据该聊天生成后续记忆。

针对单个聊天的选择不会更改您的全局记忆设置。

<a name="section-4"></a>

## 检查本地记忆

请勿在记忆中存储机密信息。Codex 会隐去所生成记忆字段中的机密信息，但在共享 Codex 主目录或生成的记忆产物之前，您仍应检查记忆文件。

<a id="enable-memories"></a>
<a id="configuration"></a>

<a name="section-5"></a>

## 配置本地记忆

Codex 本地记忆默认关闭。在 ChatGPT 桌面应用中，打开**设置 > 个性化**，然后打开**启用 Codex 记忆**开关。

如果您使用配置文件进行设置，请将以下功能开关添加到 `config.toml`：

```toml
[features]
memories = true
```

有关配置文件的位置和记忆相关设置的完整列表，请参阅[配置基础](../config-file/config-basic.md)和[配置参考](../config-file/config-reference.md)。

常用的记忆设置包括：

- `memories.generate_memories`：控制是否可以保存新建的聊天，用于生成记忆。
- `memories.use_memories`：控制 Codex 是否将已有记忆加入后续会话的上下文。
- `memories.disable_on_external_context`：设为 `true` 时，使用过外部上下文（例如 MCP 工具调用、网页搜索或工具搜索）的聊天不会用于生成记忆。旧键名 `memories.no_memories_if_mcp_or_web_search` 仍可用作别名。
- `memories.min_rate_limit_remaining_percent`：设置启动记忆生成所需的最低 Codex 速率限制剩余额度占比。
- `memories.extract_model`：指定从单个聊天中提取记忆时使用的模型，覆盖默认模型。
- `memories.consolidation_model`：指定整合全局记忆时使用的模型，覆盖默认模型。

---

[全书目录](../../CATALOG.md) · [上一章 · 自定义行为](overview.md) · [下一章 · 电脑使用历史](computer-history.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/customization/memories)
