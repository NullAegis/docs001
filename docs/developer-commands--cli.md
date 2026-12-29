# CLI 命令与选项

[全书目录](../CATALOG.md) · [上一章 · Fast 与 Ultrafast 模式](agent-configuration/speed.md) · [下一章 · 自定义 CLI](cli-customization.md)

<details>
<summary>本章目录</summary>

- [ChatGPT 桌面应用命令](#section-104)
- [如何使用本参考](#section-105)
- [全局标志](#section-106)
- [命令概览](#section-107)
- [命令详解](#section-108)
- [标志组合和安全提示](#section-139)
- [交互快捷操作](#section-140)
- [相关资源](#section-141)
- [内置斜杠命令](#section-142)
- [使用斜杠命令控制会话](#section-143)
- [绑定快捷键](#section-203)
- [扩展程序命令](#section-204)
- [使用斜杠命令](#section-205)
- [可用的斜杠命令](#section-206)

</details>

ChatGPT web  

ChatGPT 网页版的编辑器有自己的命令菜单。输入 `/` 即可查看当前聊天中可用的操作。网页版不提供 ChatGPT 桌面应用或 CLI 的命令集。本参考中列出的 Codex 斜杠命令、CLI 命令和标志均不适用于 ChatGPT 网页版。

 ChatGPT desktop app  

<a name="chatgpt-桌面应用命令"></a>

<a name="section-104"></a>

## ChatGPT 桌面应用命令

通用[命令](reference/commands.md) 页面介绍应用导航、聊天快捷键、键盘快捷键自定义，以及用于打开聊天、设置、技能、计划任务、插件和宠物的深层链接。

[斜杠命令](https://learn.chatgpt.com/zh-Hans/docs/reference/slash-commands) 页面介绍应用编辑器中可用的命令，包括 `/feedback`、`/goal`、`/init`、`/mcp`、`/plan`、`/review` 和 `/status`。

 Codex CLI  

<a name="如何使用本参考"></a>

<a name="section-105"></a>

## 如何使用本参考

本页汇总了文档中列出的所有 Codex CLI 命令和标志。您可以在交互式表格中按键名或描述搜索。各节说明选项的成熟度，并标出已弃用的选项和有风险的组合。

CLI 的大多数默认设置来自 `~/.codex/config.toml`。在命令行中传入的 `-c key=value` 会在本次调用中优先生效。详情请参阅[配置基础](config-file/config-basic.md) 。

<a name="全局标志"></a>

<a name="section-106"></a>

## 全局标志

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--add-dir` | `path` | 除主工作空间外，还授予对其他目录的写入权限。如需指定多个路径，请重复使用此标志。 |
| `--approve-for-me, --not-so-yolo` | `boolean` | 使用 `on-request` 审批策略和 `workspace-write` 沙盒，并自动审查审批请求。此选项与 `--sandbox` 和 `--yolo` 冲突，交互式 CLI 还不允许同时使用 `--ask-for-approval`。 |
| `--ask-for-approval, -a` | `on-request \| never` | 控制 Codex 在哪些情况下会在运行命令前暂停，等待人工审批。 |
| `--cd, -C` | `path` | 在智能体开始处理您的请求之前，为其设置工作目录。 |
| `--config, -c` | `key=value` | 覆盖配置值。优先将值解析为 TOML，无法解析时则使用原始字符串。 |
| `--dangerously-bypass-approvals-and-sandbox, --yolo` | `boolean` | 运行所有命令，既不要求审批，也不使用沙盒。仅在已通过外部措施加固的环境中使用。 |
| `--dangerously-bypass-hook-trust` | `boolean` | 本次调用中无需预先保存钩子的信任设置即可运行已启用的钩子。仅适用于已对钩子来源进行审查的自动化流程。 |
| `--disable` | `feature` | 强制禁用某个功能标志（等同于 `-c features.<name>=false`）。可重复使用。 |
| `--enable` | `feature` | 强制启用某个功能标志（等同于 `-c features.<name>=true`）。可重复使用。 |
| `--image, -i` | `path[,path...]` | 将一个或多个图像文件附加到初始提示词。多个路径可用逗号分隔，也可重复使用此标志。 |
| `--local-provider` | `lmstudio \| ollama` | 选择与 `--oss` 配合使用的本地提供商，在本次运行中覆盖 `oss_provider`。 |
| `--model, -m` | `string` | 覆盖配置中指定的模型（例如 `gpt-6.2-sol`）。 |
| `--no-alt-screen` | `boolean` | 禁用 TUI 的备用屏幕模式（在本次运行中覆盖 `tui.alternate_screen`）。 |
| `--no-daemon` | `boolean` | 运行交互式 CLI 时不使用共享后台服务器。不能与 `--remote` 或 `codex agents` 同时使用。 |
| `--oss` | `boolean` | 使用本地开源模型提供商。Codex 会使用 `--local-provider` 或您配置的 `oss_provider`，也可能提示您在 LM Studio 和 Ollama 之间进行选择。 |
| `--profile, -p` | `string` | 在用户基础配置之上叠加 `$CODEX_HOME/profile-name.config.toml`。 |
| `--remote` | `ws://host:port \| wss://host:port \| unix:// \| unix://PATH` | 通过 WebSocket 或 Unix 套接字连接到远程 app-server 端点。`codex`、`codex agents`、`codex queue`、`codex resume`、`codex fork`、`codex archive`、`codex delete` 和 `codex unarchive` 支持远程模式，其他子命令会拒绝使用此模式。 |
| `--remote-auth-token-env` | `ENV_VAR` | 从此环境变量读取持有者令牌，并在使用 `--remote` 连接时发送。必须指定 `--remote`。令牌仅通过 `wss://` URL 或仅限本地访问的 `ws://` URL 发送。 |
| `--sandbox, -s` | `read-only \| workspace-write \| danger-full-access` | 选择适用于模型生成的 shell 命令的沙盒策略。 |
| `--search` | `boolean` | 启用实时网页搜索（设置为 `web_search = "live"`，取代默认值 `"cached"`）。 |
| `--strict-config` | `boolean` | 如果 `config.toml` 包含当前版本的 Codex 无法识别的字段，则报错。支持此选项的运行时命令包括 `codex`、`exec`、`review`、`resume`、`fork`、`app-server` 和 `exec-server`。 |
| `--worktree` | `boolean` | 在新建的托管 Git 工作树中启动。支持新建交互式会话、`codex fork <SESSION_ID>`、`codex exec` 和 `codex exec fork`，必须在本地执行。 |
| `PROMPT` | `string` | 用于启动会话的可选文本指令。省略此参数即可启动 TUI，且不预填消息。 |

键名`--add-dir`类型 / 取值`path`详细信息除主工作空间外，还授予对其他目录的写入权限。如需指定多个路径，请重复使用此标志。键名`--approve-for-me, --not-so-yolo`类型 / 取值`boolean`详细信息使用 `on-request` 审批策略和 `workspace-write` 沙盒，并自动审查审批请求。此选项与 `--sandbox` 和 `--yolo` 冲突，交互式 CLI 还不允许同时使用 `--ask-for-approval`。键名`--ask-for-approval, -a`类型 / 取值`on-request | never`详细信息控制 Codex 在哪些情况下会在运行命令前暂停，等待人工审批。键名`--cd, -C`类型 / 取值`path`详细信息在智能体开始处理您的请求之前，为其设置工作目录。键名`--config, -c`类型 / 取值`key=value`详细信息覆盖配置值。优先将值解析为 TOML，无法解析时则使用原始字符串。键名`--dangerously-bypass-approvals-and-sandbox, --yolo`类型 / 取值`boolean`详细信息运行所有命令，既不要求审批，也不使用沙盒。仅在已通过外部措施加固的环境中使用。键名`--dangerously-bypass-hook-trust`类型 / 取值`boolean`详细信息本次调用中无需预先保存钩子的信任设置即可运行已启用的钩子。仅适用于已对钩子来源进行审查的自动化流程。键名`--disable`类型 / 取值`feature`详细信息强制禁用某个功能标志（等同于 `-c features.<name>=false`）。可重复使用。键名`--enable`类型 / 取值`feature`详细信息强制启用某个功能标志（等同于 `-c features.<name>=true`）。可重复使用。键名`--image, -i`类型 / 取值`path[,path...]`详细信息将一个或多个图像文件附加到初始提示词。多个路径可用逗号分隔，也可重复使用此标志。键名`--local-provider`类型 / 取值`lmstudio | ollama`详细信息选择与 `--oss` 配合使用的本地提供商，在本次运行中覆盖 `oss_provider`。键名`--model, -m`类型 / 取值`string`详细信息覆盖配置中指定的模型（例如 `gpt-6.2-sol`）。键名`--no-alt-screen`类型 / 取值`boolean`详细信息禁用 TUI 的备用屏幕模式（在本次运行中覆盖 `tui.alternate_screen`）。键名`--no-daemon`类型 / 取值`boolean`详细信息运行交互式 CLI 时不使用共享后台服务器。不能与 `--remote` 或 `codex agents` 同时使用。键名`--oss`类型 / 取值`boolean`详细信息使用本地开源模型提供商。Codex 会使用 `--local-provider` 或您配置的 `oss_provider`，也可能提示您在 LM Studio 和 Ollama 之间进行选择。键名`--profile, -p`类型 / 取值`string`详细信息在用户基础配置之上叠加 `$CODEX_HOME/profile-name.config.toml`。键名`--remote`类型 / 取值`ws://host:port | wss://host:port | unix:// | unix://PATH`详细信息通过 WebSocket 或 Unix 套接字连接到远程 app-server 端点。`codex`、`codex agents`、`codex queue`、`codex resume`、`codex fork`、`codex archive`、`codex delete` 和 `codex unarchive` 支持远程模式，其他子命令会拒绝使用此模式。键名`--remote-auth-token-env`类型 / 取值`ENV_VAR`详细信息从此环境变量读取持有者令牌，并在使用 `--remote` 连接时发送。必须指定 `--remote`。令牌仅通过 `wss://` URL 或仅限本地访问的 `ws://` URL 发送。键名`--sandbox, -s`类型 / 取值`read-only | workspace-write | danger-full-access`详细信息选择适用于模型生成的 shell 命令的沙盒策略。键名`--search`类型 / 取值`boolean`详细信息启用实时网页搜索（设置为 `web_search = "live"`，取代默认值 `"cached"`）。键名`--strict-config`类型 / 取值`boolean`详细信息如果 `config.toml` 包含当前版本的 Codex 无法识别的字段，则报错。支持此选项的运行时命令包括 `codex`、`exec`、`review`、`resume`、`fork`、`app-server` 和 `exec-server`。键名`--worktree`类型 / 取值`boolean`详细信息在新建的托管 Git 工作树中启动。支持新建交互式会话、`codex fork <SESSION_ID>`、`codex exec` 和 `codex exec fork`，必须在本地执行。键名`PROMPT`类型 / 取值`string`详细信息用于启动会话的可选文本指令。省略此参数即可启动 TUI，且不预填消息。

这些选项适用于基础命令 `codex`，大多数也会传递给子命令。例外情况请参阅上方说明或相应命令的帮助。使用可传递的标志时，请遵循相应命令的帮助说明。例如，`codex exec --oss ...` 会将 `--oss` 应用于 `exec`。

<a name="命令概览"></a>

<a name="section-107"></a>

## 命令概览

成熟度列使用实验性、Beta、稳定和已弃用等功能成熟度标签。各标签的含义请参阅[功能成熟度](feature-maturity.md) 。

| 键名 | 成熟度 | 详细信息 |
| --- | --- | --- |
| [`codex`](developer-commands--cli.md)  | 稳定 | 启动终端用户界面。支持上述全局标志，还可选择提供提示词或附加图像。 |
| [`codex agents`](developer-commands--cli.md)  | 稳定 | 在共享的本地或远程服务器上打开智能体控制中心。 |
| [`codex app`](developer-commands--cli.md)  | 稳定 | 在 macOS 或 Windows 上启动 ChatGPT 桌面应用。在 macOS 上，Codex 可以打开工作空间路径。在 Windows 上，Codex 会输出要打开的路径。 |
| [`codex app-server`](developer-commands--cli.md)  | 实验性 | 启动 Codex 应用服务器，以便通过 stdio、WebSocket 或 Unix 套接字进行本地开发或调试。 |
| [`codex archive`](developer-commands--cli.md)  | 稳定 | 按会话 ID 或会话名称归档已保存的交互式会话。 |
| [`codex completion`](developer-commands--cli.md)  | 稳定 | 为 Bash、Zsh、Fish 或 PowerShell 生成 shell 补全脚本。 |
| [`codex debug app-server send-message-v2`](developer-commands--cli.md)  | 实验性 | 通过内置测试客户端发送一条 V2 消息来调试 app-server。 |
| [`codex debug models`](developer-commands--cli.md)  | 实验性 | 输出 Codex 可见的原始模型目录，也可选择仅查看随附的模型目录。 |
| [`codex debug prompt-input`](developer-commands--cli.md)  | 实验性 | 以 JSON 格式呈现模型可见的提示词输入列表，可选择包含提示词和图像。 |
| [`codex delete`](developer-commands--cli.md)  | 稳定 | 按会话 ID 或会话名称永久删除已保存的交互式会话。 |
| [`codex doctor`](developer-commands--cli.md)  | 稳定 | 生成诊断报告，排查本地安装、配置、身份验证、运行时、Git、终端、app-server 和对话线程清单方面的问题。 |
| [`codex exec`](developer-commands--cli.md)  | 稳定 | 以非交互方式运行 Codex。别名为 `codex e`。可将结果以流式方式输出到 stdout 或以 JSONL 格式输出，也可恢复会话或从中派生新会话。 |
| [`codex execpolicy`](developer-commands--cli.md)  | 实验性 | 评估 execpolicy 规则文件，查看命令会被允许执行、触发确认提示还是被阻止。 |
| [`codex features`](developer-commands--cli.md)  | 稳定 | 列出功能标志，并在 `config.toml` 中持久保存其启用或禁用设置。 |
| [`codex fork`](developer-commands--cli.md)  | 稳定 | 从之前的交互式会话派生新聊天，并保留原始对话记录。 |
| [`codex login`](developer-commands--cli.md)  | 稳定 | 使用 ChatGPT OAuth、设备身份验证、API 密钥或通过管道传入 stdin 的访问令牌对 Codex 进行身份验证。 |
| [`codex logout`](developer-commands--cli.md)  | 稳定 | 移除已保存的身份验证凭据。 |
| [`codex mcp`](developer-commands--cli.md)  | 稳定 | 管理模型上下文协议（MCP）服务器，可列出、添加、移除服务器或进行身份验证。 |
| [`codex plugin`](developer-commands--cli.md)  | 稳定 | 安装、列出和移除来自已配置市场源的插件。 |
| [`codex plugin marketplace`](developer-commands--cli.md)  | 稳定 | 添加、列出、升级或移除来自 Git 或本地来源的插件市场。 |
| [`codex queue`](developer-commands--cli.md)  | 稳定 | 通过 UUID 或完整匹配的会话名称，将一条文本消息加入现有会话的队列。 |
| [`codex remote-control`](developer-commands--cli.md)  | 实验性 | 启动或管理本地 app-server 的远程控制功能，或创建短期有效的配对码。 |
| [`codex resume`](developer-commands--cli.md)  | 稳定 | 按 ID 继续之前的交互式会话，或恢复最近一次聊天。 |
| [`codex review`](developer-commands--cli.md)  | 稳定 | 以非交互方式审查未提交的更改、与基准分支的差异或某次提交，也可按自定义指令进行审查。 |
| [`codex sandbox`](developer-commands--cli.md)  | 稳定 | 在 Codex 提供的 macOS、Linux 或 Windows 沙盒中运行任意命令。 |
| [`codex unarchive`](developer-commands--cli.md)  | 稳定 | 按会话 ID 或会话名称恢复已归档的交互式会话。 |
| [`codex update`](developer-commands--cli.md)  | 稳定 | 如果已安装的版本支持自行更新，则检查并应用 Codex CLI 更新。 |

键名[`codex`](developer-commands--cli.md) 成熟度稳定详细信息启动终端用户界面。支持上述全局标志，还可选择提供提示词或附加图像。键名[`codex agents`](developer-commands--cli.md) 成熟度稳定详细信息在共享的本地或远程服务器上打开智能体控制中心。键名[`codex app`](developer-commands--cli.md) 成熟度稳定详细信息在 macOS 或 Windows 上启动 ChatGPT 桌面应用。在 macOS 上，Codex 可以打开工作空间路径。在 Windows 上，Codex 会输出要打开的路径。键名[`codex app-server`](developer-commands--cli.md) 成熟度实验性详细信息启动 Codex 应用服务器，以便通过 stdio、WebSocket 或 Unix 套接字进行本地开发或调试。键名[`codex archive`](developer-commands--cli.md) 成熟度稳定详细信息按会话 ID 或会话名称归档已保存的交互式会话。键名[`codex completion`](developer-commands--cli.md) 成熟度稳定详细信息为 Bash、Zsh、Fish 或 PowerShell 生成 shell 补全脚本。键名[`codex debug app-server send-message-v2`](developer-commands--cli.md) 成熟度实验性详细信息通过内置测试客户端发送一条 V2 消息来调试 app-server。键名[`codex debug models`](developer-commands--cli.md) 成熟度实验性详细信息输出 Codex 可见的原始模型目录，也可选择仅查看随附的模型目录。键名[`codex debug prompt-input`](developer-commands--cli.md) 成熟度实验性详细信息以 JSON 格式呈现模型可见的提示词输入列表，可选择包含提示词和图像。键名[`codex delete`](developer-commands--cli.md) 成熟度稳定详细信息按会话 ID 或会话名称永久删除已保存的交互式会话。键名[`codex doctor`](developer-commands--cli.md) 成熟度稳定详细信息生成诊断报告，排查本地安装、配置、身份验证、运行时、Git、终端、app-server 和对话线程清单方面的问题。键名[`codex exec`](developer-commands--cli.md) 成熟度稳定详细信息以非交互方式运行 Codex。别名为 `codex e`。可将结果以流式方式输出到 stdout 或以 JSONL 格式输出，也可恢复会话或从中派生新会话。键名[`codex execpolicy`](developer-commands--cli.md) 成熟度实验性详细信息评估 execpolicy 规则文件，查看命令会被允许执行、触发确认提示还是被阻止。键名[`codex features`](developer-commands--cli.md) 成熟度稳定详细信息列出功能标志，并在 `config.toml` 中持久保存其启用或禁用设置。键名[`codex fork`](developer-commands--cli.md) 成熟度稳定详细信息从之前的交互式会话派生新聊天，并保留原始对话记录。键名[`codex login`](developer-commands--cli.md) 成熟度稳定详细信息使用 ChatGPT OAuth、设备身份验证、API 密钥或通过管道传入 stdin 的访问令牌对 Codex 进行身份验证。键名[`codex logout`](developer-commands--cli.md) 成熟度稳定详细信息移除已保存的身份验证凭据。键名[`codex mcp`](developer-commands--cli.md) 成熟度稳定详细信息管理模型上下文协议（MCP）服务器，可列出、添加、移除服务器或进行身份验证。键名[`codex plugin`](developer-commands--cli.md) 成熟度稳定详细信息安装、列出和移除来自已配置市场源的插件。键名[`codex plugin marketplace`](developer-commands--cli.md) 成熟度稳定详细信息添加、列出、升级或移除来自 Git 或本地来源的插件市场。键名[`codex queue`](developer-commands--cli.md) 成熟度稳定详细信息通过 UUID 或完整匹配的会话名称，将一条文本消息加入现有会话的队列。键名[`codex remote-control`](developer-commands--cli.md) 成熟度实验性详细信息启动或管理本地 app-server 的远程控制功能，或创建短期有效的配对码。键名[`codex resume`](developer-commands--cli.md) 成熟度稳定详细信息按 ID 继续之前的交互式会话，或恢复最近一次聊天。键名[`codex review`](developer-commands--cli.md) 成熟度稳定详细信息以非交互方式审查未提交的更改、与基准分支的差异或某次提交，也可按自定义指令进行审查。键名[`codex sandbox`](developer-commands--cli.md) 成熟度稳定详细信息在 Codex 提供的 macOS、Linux 或 Windows 沙盒中运行任意命令。键名[`codex unarchive`](developer-commands--cli.md) 成熟度稳定详细信息按会话 ID 或会话名称恢复已归档的交互式会话。键名[`codex update`](developer-commands--cli.md) 成熟度稳定详细信息如果已安装的版本支持自行更新，则检查并应用 Codex CLI 更新。

<a name="命令详解"></a>

<a name="section-108"></a>

## 命令详解

<a name="codex交互模式"></a>

<a name="section-109"></a>

### `codex`（交互模式）

运行 `codex` 而不指定子命令，会启动交互式终端界面（TUI）。智能体支持上述全局标志，也接受图片附件。网页搜索默认使用缓存模式，使用 `--search` 可切换到实时浏览。要在本地工作时减少审批打断，请使用 `--sandbox workspace-write --ask-for-approval on-request`。

使用 `--remote ws://host:port` 或 `--remote wss://host:port` 可将 TUI 连接到通过 `codex app-server --listen ws://IP:PORT` 启动的 App Server。对于本地 Unix 套接字，使用 `--remote unix://` 连接默认套接字，或使用 `--remote unix://PATH` 指定路径。如果服务器要求使用持有者令牌进行 WebSocket 身份验证，请添加 `--remote-auth-token-env <ENV_VAR>`。

<a name="codex-agents"></a>

<a name="section-110"></a>

### `codex agents`

打开命令中心，浏览共享服务器上的聊天并在智能体之间切换。使用 `--remote <URL>` 连接远程服务器，使用 `--cd <DIR>` 设置新远程任务的目录。`codex agents` 不支持 `--no-daemon`。

<a name="codex-queue"></a>

<a name="section-111"></a>

### `codex queue`

将一条文本消息加入现有会话的队列：

````
codex queue --thread <SESSION_ID> --message "Run the remaining checks"
````

`--thread` 接受 UUID 或完全匹配的会话名称。多个会话同名时，请使用 UUID。队列中的消息由该会话的模型处理。此命令仅接受文本。

添加 `--resume` 后，Codex 会先将消息加入队列，然后在会话尚未加载时恢复该会话。要恢复会话，必须有正在运行的本地守护进程，或使用 `--remote` 指定服务器。如果服务器要求提供令牌，请使用 `--remote-auth-token-env`。如果无法恢复会话，Codex 会输出警告，但仍以成功状态退出。

<a name="codex-app-server"></a>

<a name="section-112"></a>

### `codex app-server`

在本地启动 Codex App Server。此命令主要用于开发和调试，可能会随时变更，恕不另行通知。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--analytics-default-enabled` | `boolean` | 默认对第一方 app-server 客户端启用分析功能，除非用户在配置中明确选择退出。 |
| `--code-mode-host` | `http://HOST[:PORT] \| https://HOST[:PORT]` | 让多个对话线程共享一条到远程 Code Mode 主机的出站 HTTP/2 gRPC 连接。请提供 HTTP 或 HTTPS 源地址，不得包含凭据、路径、查询字符串或片段。 |
| `--listen` | `stdio:// \| ws://IP:PORT \| unix:// \| unix://PATH \| off` | 传输层监听 URL。使用 `stdio://` 指定 JSONL，使用 `ws://IP:PORT` 指定基于 TCP 的 WebSocket 端点，使用 `unix://` 指定默认 Unix 套接字，使用 `unix://PATH` 指定自定义 Unix 套接字，或使用 `off` 禁用本地传输。 |
| `--stdio` | `boolean` | 使用 stdio 传输。等同于 `--listen stdio://`，与 `--listen` 互斥。 |
| `--ws-audience` | `string` | 已签名持有者令牌中 `aud` 声明的预期值。必须指定 `--ws-auth signed-bearer-token`。 |
| `--ws-auth` | `capability-token \| signed-bearer-token` | app-server 的 WebSocket 客户端身份验证模式。省略时会禁用 WebSocket 身份验证，非本地监听器会在启动时发出警告。 |
| `--ws-issuer` | `string` | 已签名持有者令牌中 `iss` 声明的预期值。必须指定 `--ws-auth signed-bearer-token`。 |
| `--ws-max-clock-skew-seconds` | `number` | 验证已签名持有者令牌中的 `exp` 和 `nbf` 声明时允许的时钟偏差。必须指定 `--ws-auth signed-bearer-token`。 |
| `--ws-shared-secret-file` | `absolute path` | 包含 HMAC 共享密钥的文件，该密钥用于验证已签名的 JWT 持有者令牌。使用 `--ws-auth signed-bearer-token` 时必须提供此文件。 |
| `--ws-token-file` | `absolute path` | 包含共享能力令牌的文件。除非改为提供 `--ws-token-sha256`，否则请与 `--ws-auth capability-token` 配合使用。 |
| `--ws-token-sha256` | `hexadecimal SHA-256 digest` | 用于能力令牌身份验证的预期 SHA-256 摘要。如果客户端令牌来自其他来源，请使用此选项替代 `--ws-token-file`。 |

键名`--analytics-default-enabled`类型 / 取值`boolean`详细信息默认对第一方 app-server 客户端启用分析功能，除非用户在配置中明确选择退出。键名`--code-mode-host`类型 / 取值`http://HOST[:PORT] | https://HOST[:PORT]`详细信息让多个对话线程共享一条到远程 Code Mode 主机的出站 HTTP/2 gRPC 连接。请提供 HTTP 或 HTTPS 源地址，不得包含凭据、路径、查询字符串或片段。键名`--listen`类型 / 取值`stdio:// | ws://IP:PORT | unix:// | unix://PATH | off`详细信息传输层监听 URL。使用 `stdio://` 指定 JSONL，使用 `ws://IP:PORT` 指定基于 TCP 的 WebSocket 端点，使用 `unix://` 指定默认 Unix 套接字，使用 `unix://PATH` 指定自定义 Unix 套接字，或使用 `off` 禁用本地传输。键名`--stdio`类型 / 取值`boolean`详细信息使用 stdio 传输。等同于 `--listen stdio://`，与 `--listen` 互斥。键名`--ws-audience`类型 / 取值`string`详细信息已签名持有者令牌中 `aud` 声明的预期值。必须指定 `--ws-auth signed-bearer-token`。键名`--ws-auth`类型 / 取值`capability-token | signed-bearer-token`详细信息app-server 的 WebSocket 客户端身份验证模式。省略时会禁用 WebSocket 身份验证，非本地监听器会在启动时发出警告。键名`--ws-issuer`类型 / 取值`string`详细信息已签名持有者令牌中 `iss` 声明的预期值。必须指定 `--ws-auth signed-bearer-token`。键名`--ws-max-clock-skew-seconds`类型 / 取值`number`详细信息验证已签名持有者令牌中的 `exp` 和 `nbf` 声明时允许的时钟偏差。必须指定 `--ws-auth signed-bearer-token`。键名`--ws-shared-secret-file`类型 / 取值`absolute path`详细信息包含 HMAC 共享密钥的文件，该密钥用于验证已签名的 JWT 持有者令牌。使用 `--ws-auth signed-bearer-token` 时必须提供此文件。键名`--ws-token-file`类型 / 取值`absolute path`详细信息包含共享能力令牌的文件。除非改为提供 `--ws-token-sha256`，否则请与 `--ws-auth capability-token` 配合使用。键名`--ws-token-sha256`类型 / 取值`hexadecimal SHA-256 digest`详细信息用于能力令牌身份验证的预期 SHA-256 摘要。如果客户端令牌来自其他来源，请使用此选项替代 `--ws-token-file`。

`codex app-server --listen stdio://` 保留通过标准输入输出传输 JSONL 的默认行为，`codex app-server --stdio` 是这种传输方式的别名。`--listen ws://IP:PORT` 为 App Server 客户端启用 WebSocket 传输。服务器接受 `ws://` 监听 URL。如果客户端通过 `wss://` 连接，请使用 TLS 终止或安全代理。使用 `--listen unix://` 可在 Codex 的默认 Unix 套接字上接受 WebSocket 握手，也可使用 `--listen unix:///absolute/path.sock` 指定套接字路径。如果您要为客户端绑定生成模式，请添加 `--experimental` 以包含受功能开关控制的字段和方法。

使用 `--code-mode-host https://code-mode.example.com` 可让 App Server 进程中的所有线程通过 gRPC 连接到远程代码模式主机。`--listen` 控制客户端连接 App Server 的方式。

<a name="codex-remote-control"></a>

<a name="section-113"></a>

### `codex remote-control`

运行 `codex remote-control` 启动远程控制。条件允许时，Codex 会使用托管后台服务器，否则会在前台运行。要明确指定在前台运行，请使用 `codex remote-control --no-daemon`。使用 `codex remote-control start` 启动本地 App Server 守护进程并启用远程控制，使用 `codex remote-control stop` 停止该进程。托管的远程控制客户端和 SSH 远程工作流使用这些命令。如果您在构建本地协议客户端，仍需使用 `codex app-server --listen`。

守护进程运行后，使用 `codex remote-control pair` 生成并打印短期有效的手动配对码。向任意远程控制命令添加 `--json` 即可获得机器可读的输出。对于 `pair`，JSON 响应包含 `pairingCode`、`manualPairingCode`、`environmentId` 和 `expiresAt`。`--no-daemon` 仅适用于不带子命令的 `remote-control`，请勿将其与 `start`、`stop` 或 `pair` 组合使用。

<a name="codex-app"></a>

<a name="section-114"></a>

### `codex app`

在 macOS 或 Windows 上从终端启动 ChatGPT 桌面应用。在 macOS 上，Codex 可以打开指定路径的工作空间。在 Windows 上，Codex 会打印需要打开的路径。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--download-url` | `url` | 高级选项，用于覆盖安装 ChatGPT 桌面应用时使用的安装程序 URL。 |
| `PATH` | `path` | ChatGPT 桌面应用的工作空间路径。在 macOS 上，Codex 会打开此路径。在 Windows 上，Codex 会输出此路径。 |

键名`--download-url`类型 / 取值`url`详细信息高级选项，用于覆盖安装 ChatGPT 桌面应用时使用的安装程序 URL。键名`PATH`类型 / 取值`path`详细信息ChatGPT 桌面应用的工作空间路径。在 macOS 上，Codex 会打开此路径。在 Windows 上，Codex 会输出此路径。

`codex app` 会打开已安装的 ChatGPT 桌面应用。如果尚未安装，则启动安装程序。在 macOS 上，Codex 会打开您提供的工作空间路径。在 Windows 上，它会打印安装后需要打开的路径。

<a name="codex-debug-app-server-send-message-v2"></a>

<a name="section-115"></a>

### `codex debug app-server send-message-v2`

使用内置的 App Server 测试客户端，通过 App Server 的 V2 线程和轮次流程发送一条消息。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `USER_MESSAGE` | `string` | 通过内置 V2 测试客户端流程发送到 app-server 的消息文本。 |

键名`USER_MESSAGE`类型 / 取值`string`详细信息通过内置 V2 测试客户端流程发送到 app-server 的消息文本。

此调试流程使用 `experimentalApi: true` 初始化，启动线程，发起一轮交互，并以流式方式接收服务器通知。您可以用它在本地复现并检查 App Server 的协议行为。

<a name="codex-debug-models"></a>

<a name="section-116"></a>

### `codex debug models`

以 JSON 格式打印 Codex 读取到的原始模型目录。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--bundled` | `boolean` | 跳过刷新，仅输出当前 Codex 二进制文件随附的模型目录。 |

键名`--bundled`类型 / 取值`boolean`详细信息跳过刷新，仅输出当前 Codex 二进制文件随附的模型目录。

如果您只想检查当前二进制文件附带的模型目录，而不从远程模型端点刷新目录，请使用 `--bundled`。

<a name="codex-debug-prompt-input"></a>

<a name="section-117"></a>

### `codex debug prompt-input`

以 JSON 格式输出模型实际可见的提示词输入列表。调试指令查找、会话上下文或提示词构建过程时，可使用此命令。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--image, -i` | `path[,path...]` | 将一张或多张图像附加到用户提示词。多个路径可用逗号分隔，也可重复使用此标志。 |
| `PROMPT` | `string` | 追加到会话上下文之后的可选用户提示词。 |

键名`--image, -i`类型 / 取值`path[,path...]`详细信息将一张或多张图像附加到用户提示词。多个路径可用逗号分隔，也可重复使用此标志。键名`PROMPT`类型 / 取值`string`详细信息追加到会话上下文之后的可选用户提示词。

<a name="codex-review"></a>

<a name="section-118"></a>

### `codex review`

以非交互方式运行代码审查。请选择一个且仅一个审查目标，或通过提示词传入自定义审查指令。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--base` | `branch` | 以指定的基准分支为参照审查更改。 |
| `--commit` | `SHA` | 审查指定提交引入的更改。 |
| `--strict-config` | `boolean` | 如果 `config.toml` 包含当前版本的 Codex 无法识别的字段，则报错。 |
| `--title` | `string` | 设置审查摘要中显示的提交标题。必须指定 `--commit`。 |
| `--trust` | `boolean` | 在本次审查和今后的聊天中信任此项目及其配置的 MCP 服务器。如果项目已明确标记为不受信任，Codex 会拒绝审查该项目。 |
| `--uncommitted` | `boolean` | 审查已暂存、未暂存和未跟踪的更改。 |
| `PROMPT` | `string \| - (read stdin)` | 自定义审查指令。使用 `-` 从 stdin 读取指令。 |

键名`--base`类型 / 取值`branch`详细信息以指定的基准分支为参照审查更改。键名`--commit`类型 / 取值`SHA`详细信息审查指定提交引入的更改。键名`--strict-config`类型 / 取值`boolean`详细信息如果 `config.toml` 包含当前版本的 Codex 无法识别的字段，则报错。键名`--title`类型 / 取值`string`详细信息设置审查摘要中显示的提交标题。必须指定 `--commit`。键名`--trust`类型 / 取值`boolean`详细信息在本次审查和今后的聊天中信任此项目及其配置的 MCP 服务器。如果项目已明确标记为不受信任，Codex 会拒绝审查该项目。键名`--uncommitted`类型 / 取值`boolean`详细信息审查已暂存、未暂存和未跟踪的更改。键名`PROMPT`类型 / 取值`string | - (read stdin)`详细信息自定义审查指令。使用 `-` 从 stdin 读取指令。

`--uncommitted`、`--base`、`--commit` 和自定义 `PROMPT` 互斥。`--title` 只能与 `--commit` 一起使用。

<a name="codex-archive-和-codex-unarchive"></a>

<a name="section-119"></a>

### `codex archive` 和 `codex unarchive`

按会话 ID 或名称归档或恢复已保存的交互式会话。如果您想整理会话选择器中的列表，同时保留聊天记录，请使用这些命令。会话 ID 优先于会话名称。

归档或恢复会话时，Codex 也会尝试对该会话创建的子智能体会话及其所有后代会话执行相同操作。

````
codex archive <SESSION>
codex unarchive <SESSION>
````

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--remote` | `ws://host:port \| wss://host:port \| unix:// \| unix://PATH` | 在更改归档状态之前连接到远程 app-server 端点。 |
| `--remote-auth-token-env` | `ENV_VAR` | 如果 `--remote` 要求进行身份验证，则从此环境变量读取持有者令牌。 |
| `SESSION` | `session ID \| session name` | 要归档或恢复的已保存会话。会话 ID 优先于会话名称。 |

键名`--remote`类型 / 取值`ws://host:port | wss://host:port | unix:// | unix://PATH`详细信息在更改归档状态之前连接到远程 app-server 端点。键名`--remote-auth-token-env`类型 / 取值`ENV_VAR`详细信息如果 `--remote` 要求进行身份验证，则从此环境变量读取持有者令牌。键名`SESSION`类型 / 取值`session ID | session name`详细信息要归档或恢复的已保存会话。会话 ID 优先于会话名称。

<a name="codex-delete"></a>

<a name="section-120"></a>

### `codex delete`

按会话 ID 或名称永久删除已保存的交互式会话。仅当您确实想删除聊天记录，而非仅在活跃会话列表中将其隐藏时，才使用此命令。

````
codex delete <SESSION>
codex delete <SESSION_UUID> --force
````

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--force` | `boolean` | 删除时不提示确认。会话参数必须是 UUID，使用会话名称时仍需交互式确认。 |
| `--remote` | `ws://host:port \| wss://host:port \| unix:// \| unix://PATH` | 在删除会话之前连接到远程 app-server 端点。 |
| `--remote-auth-token-env` | `ENV_VAR` | 如果 `--remote` 要求进行身份验证，则从此环境变量读取持有者令牌。 |
| `SESSION` | `session ID \| session name` | 要删除的已保存会话。会话 ID 优先于会话名称。 |

键名`--force`类型 / 取值`boolean`详细信息删除时不提示确认。会话参数必须是 UUID，使用会话名称时仍需交互式确认。键名`--remote`类型 / 取值`ws://host:port | wss://host:port | unix:// | unix://PATH`详细信息在删除会话之前连接到远程 app-server 端点。键名`--remote-auth-token-env`类型 / 取值`ENV_VAR`详细信息如果 `--remote` 要求进行身份验证，则从此环境变量读取持有者令牌。键名`SESSION`类型 / 取值`session ID | session name`详细信息要删除的已保存会话。会话 ID 优先于会话名称。

`--force` 只能与会话 UUID 一起使用。按名称删除会话时仍需确认，以免 Codex 在名称重复或指向不明确时直接删除会话。

<a name="codex-completion"></a>

<a name="section-121"></a>

### `codex completion`

生成 shell 补全脚本，并将输出重定向到相应位置，例如 `codex completion zsh > "${fpath[1]}/_codex"`。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `SHELL` | `bash \| zsh \| fish \| power-shell \| elvish` | 要为其生成补全脚本的 shell。结果输出到 stdout。 |

键名`SHELL`类型 / 取值`bash | zsh | fish | power-shell | elvish`详细信息要为其生成补全脚本的 shell。结果输出到 stdout。

<a name="codex-doctor"></a>

<a name="section-122"></a>

### `codex doctor`

在提交支持工单前，或在排查 Codex 安装故障时，生成本地诊断报告。报告会检查安装、配置、身份验证、运行时、Git、终端、App Server 和线程清单是否正常。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--all` | `boolean` | 在便于阅读的详细报告中展开长列表。 |
| `--ascii` | `boolean` | 在供人阅读的输出中使用 ASCII 状态标签和分隔符。 |
| `--json` | `boolean` | 输出已隐去敏感信息的机器可读支持报告。 |
| `--network-only` | `boolean` | 仅检查配置、网络环境、与提供商的 HTTP 连接以及 Responses WebSocket 连接是否正常。 |
| `--no-color` | `boolean` | 在供人阅读的输出中禁用 ANSI 颜色。 |
| `--summary` | `boolean` | 仅显示按组排列的检查项和最终计数汇总。 |

键名`--all`类型 / 取值`boolean`详细信息在便于阅读的详细报告中展开长列表。键名`--ascii`类型 / 取值`boolean`详细信息在供人阅读的输出中使用 ASCII 状态标签和分隔符。键名`--json`类型 / 取值`boolean`详细信息输出已隐去敏感信息的机器可读支持报告。键名`--network-only`类型 / 取值`boolean`详细信息仅检查配置、网络环境、与提供商的 HTTP 连接以及 Responses WebSocket 连接是否正常。键名`--no-color`类型 / 取值`boolean`详细信息在供人阅读的输出中禁用 ANSI 颜色。键名`--summary`类型 / 取值`boolean`详细信息仅显示按组排列的检查项和最终计数汇总。

<a name="codex-features"></a>

<a name="section-123"></a>

### `codex features`

管理存储在 `$CODEX_HOME/config.toml` 中的功能标志。`enable` 和 `disable` 命令会保存更改，使其在后续会话中生效。`features` 子命令不接受 `--profile`。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `Disable subcommand` | `codex features disable <feature>` | 在 `$CODEX_HOME/config.toml` 中禁用某个功能标志并持久保存此设置。 |
| `Enable subcommand` | `codex features enable <feature>` | 在 `$CODEX_HOME/config.toml` 中启用某个功能标志并持久保存此设置。 |
| `List subcommand` | `codex features list` | 显示已知的功能标志、各自所处的成熟度阶段及实际生效状态。 |

键名`Disable subcommand`类型 / 取值`codex features disable <feature>`详细信息在 `$CODEX_HOME/config.toml` 中禁用某个功能标志并持久保存此设置。键名`Enable subcommand`类型 / 取值`codex features enable <feature>`详细信息在 `$CODEX_HOME/config.toml` 中启用某个功能标志并持久保存此设置。键名`List subcommand`类型 / 取值`codex features list`详细信息显示已知的功能标志、各自所处的成熟度阶段及实际生效状态。

<a name="codex-exec"></a>

<a name="section-124"></a>

### `codex exec`

对于需要在无人干预的情况下完成的脚本或 CI 任务，请使用 `codex exec`（简写为 `codex e`）。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--approve-for-me, --not-so-yolo` | `boolean` | 使用 `on-request` 审批策略和 `workspace-write` 沙盒，并自动审查审批请求。此选项与 `--sandbox` 和 `--yolo` 冲突，交互式 CLI 还不允许同时使用 `--ask-for-approval`。 |
| `--cd, -C` | `path` | 在执行任务之前设置工作空间根目录。 |
| `--color` | `always \| never \| auto` | 控制 stdout 中的 ANSI 颜色显示。 |
| `--cyber-access-program` | `standard \| daybreak_blue \| daybreak_red` | 请求在本轮对话中使用网络安全访问计划（实验性功能，仅限 OpenAI 提供商）。账户和模型均须具有访问权限。审查时不可用。派生会话时必须提供提示词。 |
| `--dangerously-bypass-approvals-and-sandbox, --yolo` | `boolean` | 跳过审批提示并绕过沙盒。此操作存在危险，仅可在隔离的运行器中使用。 |
| `--dangerously-bypass-hook-trust` | `boolean` | 本次调用中无需预先保存钩子的信任设置即可运行已启用的钩子。仅适用于已对钩子来源进行审查的自动化流程。 |
| `--ephemeral` | `boolean` | 运行时不将会话执行记录文件保存到磁盘。 |
| `--ignore-rules` | `boolean` | 本次运行不加载用户或项目的 execpolicy `.rules` 文件。 |
| `--ignore-user-config` | `boolean` | 不加载 `$CODEX_HOME/config.toml`。身份验证仍使用 `CODEX_HOME`。 |
| `--image, -i` | `path[,path...]` | 将图像附加到第一条消息。可重复使用，支持以逗号分隔的列表。 |
| `--json, --experimental-json` | `boolean` | 输出以换行符分隔的 JSON 事件，取代格式化文本。 |
| `--local-provider` | `lmstudio \| ollama` | 选择与 `--oss` 配合使用的本地提供商，在本次运行中覆盖 `oss_provider`。 |
| `--model, -m` | `string` | 在本次运行中覆盖已配置的模型。 |
| `--oss` | `boolean` | 使用本地开源模型提供商。Codex 会使用 `--local-provider` 或您配置的 `oss_provider`。如果两者均未设置，Codex 会报错并退出。 |
| `--output-last-message, -o` | `path` | 将助手的最后一条消息写入文件，便于后续脚本处理。 |
| `--output-schema` | `path` | 用于定义模型最终响应格式的 JSON 模式文件路径。 |
| `--profile, -p` | `string` | 在用户基础配置之上叠加 `$CODEX_HOME/profile-name.config.toml`。 |
| `--sandbox, -s` | `read-only \| workspace-write \| danger-full-access` | 适用于模型生成的命令的沙盒策略。默认使用配置中的设置。 |
| `--skip-git-repo-check` | `boolean` | 允许在 Git 代码仓库之外运行（适用于临时使用的目录）。 |
| `--thread-source` | `SOURCE` | 为新建或派生的对话线程设置来源标签。恢复对话线程时保留其原始标签。 |
| `--trust` | `boolean` | 保存项目信任设置，使其在本次运行和今后的聊天中生效，即使使用 `--ephemeral` 也会保存。与 `--ignore-user-config` 冲突。 |
| `--worktree` | `boolean` | 在托管 Git 工作树中运行新建或派生的会话。必须在本地执行，不能与 `resume`、`review`、`--ephemeral` 或 `--ignore-user-config` 同时使用。 |
| `-c, --config` | `key=value` | 以内联方式覆盖本次非交互式运行的配置（可重复使用）。 |
| `PROMPT` | `string \| - (read stdin)` | 任务的初始指令。使用 `-` 可通过管道从 stdin 传入提示词。 |
| `Resume subcommand` | `codex exec resume [SESSION_ID]` | 按 ID 恢复 exec 会话，或添加 `--last` 以继续当前工作目录中最近一次会话。添加 `--all` 可将查找范围扩展到所有目录。可选择提供后续提示词。 |

键名`--approve-for-me, --not-so-yolo`类型 / 取值`boolean`详细信息使用 `on-request` 审批策略和 `workspace-write` 沙盒，并自动审查审批请求。此选项与 `--sandbox` 和 `--yolo` 冲突，交互式 CLI 还不允许同时使用 `--ask-for-approval`。键名`--cd, -C`类型 / 取值`path`详细信息在执行任务之前设置工作空间根目录。键名`--color`类型 / 取值`always | never | auto`详细信息控制 stdout 中的 ANSI 颜色显示。键名`--cyber-access-program`类型 / 取值`standard | daybreak_blue | daybreak_red`详细信息请求在本轮对话中使用网络安全访问计划（实验性功能，仅限 OpenAI 提供商）。账户和模型均须具有访问权限。审查时不可用。派生会话时必须提供提示词。键名`--dangerously-bypass-approvals-and-sandbox, --yolo`类型 / 取值`boolean`详细信息跳过审批提示并绕过沙盒。此操作存在危险，仅可在隔离的运行器中使用。键名`--dangerously-bypass-hook-trust`类型 / 取值`boolean`详细信息本次调用中无需预先保存钩子的信任设置即可运行已启用的钩子。仅适用于已对钩子来源进行审查的自动化流程。键名`--ephemeral`类型 / 取值`boolean`详细信息运行时不将会话执行记录文件保存到磁盘。键名`--ignore-rules`类型 / 取值`boolean`详细信息本次运行不加载用户或项目的 execpolicy `.rules` 文件。键名`--ignore-user-config`类型 / 取值`boolean`详细信息不加载 `$CODEX_HOME/config.toml`。身份验证仍使用 `CODEX_HOME`。键名`--image, -i`类型 / 取值`path[,path...]`详细信息将图像附加到第一条消息。可重复使用，支持以逗号分隔的列表。键名`--json, --experimental-json`类型 / 取值`boolean`详细信息输出以换行符分隔的 JSON 事件，取代格式化文本。键名`--local-provider`类型 / 取值`lmstudio | ollama`详细信息选择与 `--oss` 配合使用的本地提供商，在本次运行中覆盖 `oss_provider`。键名`--model, -m`类型 / 取值`string`详细信息在本次运行中覆盖已配置的模型。键名`--oss`类型 / 取值`boolean`详细信息使用本地开源模型提供商。Codex 会使用 `--local-provider` 或您配置的 `oss_provider`。如果两者均未设置，Codex 会报错并退出。键名`--output-last-message, -o`类型 / 取值`path`详细信息将助手的最后一条消息写入文件，便于后续脚本处理。键名`--output-schema`类型 / 取值`path`详细信息用于定义模型最终响应格式的 JSON 模式文件路径。键名`--profile, -p`类型 / 取值`string`详细信息在用户基础配置之上叠加 `$CODEX_HOME/profile-name.config.toml`。键名`--sandbox, -s`类型 / 取值`read-only | workspace-write | danger-full-access`详细信息适用于模型生成的命令的沙盒策略。默认使用配置中的设置。键名`--skip-git-repo-check`类型 / 取值`boolean`详细信息允许在 Git 代码仓库之外运行（适用于临时使用的目录）。键名`--thread-source`类型 / 取值`SOURCE`详细信息为新建或派生的对话线程设置来源标签。恢复对话线程时保留其原始标签。键名`--trust`类型 / 取值`boolean`详细信息保存项目信任设置，使其在本次运行和今后的聊天中生效，即使使用 `--ephemeral` 也会保存。与 `--ignore-user-config` 冲突。键名`--worktree`类型 / 取值`boolean`详细信息在托管 Git 工作树中运行新建或派生的会话。必须在本地执行，不能与 `resume`、`review`、`--ephemeral` 或 `--ignore-user-config` 同时使用。键名`-c, --config`类型 / 取值`key=value`详细信息以内联方式覆盖本次非交互式运行的配置（可重复使用）。键名`PROMPT`类型 / 取值`string | - (read stdin)`详细信息任务的初始指令。使用 `-` 可通过管道从 stdin 传入提示词。键名`Resume subcommand`类型 / 取值`codex exec resume [SESSION_ID]`详细信息按 ID 恢复 exec 会话，或添加 `--last` 以继续当前工作目录中最近一次会话。添加 `--all` 可将查找范围扩展到所有目录。可选择提供后续提示词。

Codex 默认输出格式化文本。添加 `--json` 可接收以换行符分隔的 JSON 事件，每次状态变化对应一个事件。可选子命令 `resume` 可用于继续非交互式任务。使用 `--last` 选择当前工作目录中最近的会话，或添加 `--all` 以在所有会话中搜索。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--all` | `boolean` | 选择最近一次会话时，也将当前工作目录之外的会话纳入范围。 |
| `--image, -i` | `path[,path...]` | 将一张或多张图像附加到后续提示词。多个路径可用逗号分隔，也可重复使用此标志。 |
| `--last` | `boolean` | 恢复当前工作目录中最近一次聊天。 |
| `PROMPT` | `string \| - (read stdin)` | 恢复会话后立即发送的可选后续指令。 |
| `SESSION_ID` | `uuid \| session name` | 恢复指定会话。省略此参数并使用 `--last` 即可继续最近一次会话。 |

键名`--all`类型 / 取值`boolean`详细信息选择最近一次会话时，也将当前工作目录之外的会话纳入范围。键名`--image, -i`类型 / 取值`path[,path...]`详细信息将一张或多张图像附加到后续提示词。多个路径可用逗号分隔，也可重复使用此标志。键名`--last`类型 / 取值`boolean`详细信息恢复当前工作目录中最近一次聊天。键名`PROMPT`类型 / 取值`string | - (read stdin)`详细信息恢复会话后立即发送的可选后续指令。键名`SESSION_ID`类型 / 取值`uuid | session name`详细信息恢复指定会话。省略此参数并使用 `--last` 即可继续最近一次会话。

使用 `codex exec fork <SESSION_ID> [PROMPT]` 将已保存的会话复制为新会话。会话参数接受 UUID 或名称。如果不提供提示词，Codex 会创建派生会话，但不会发起新一轮交互。将 `-` 作为提示词参数传入，可从标准输入读取提示词。添加 `--image` 可附加图片。

使用图片、`--output-schema`、`--output-last-message` 或 `--ephemeral` 时，必须提供提示词。

开始一次新的运行或从已有会话派生运行时，添加 `--worktree` 可创建托管的 Git 工作树：

````
codex exec --worktree "implement the next step"
codex exec fork <SESSION_ID> --worktree "try an alternative approach"
````

`--worktree` 要求在本地执行。请勿将其与 `resume`、`review`、`--ephemeral` 或 `--ignore-user-config` 组合使用。

<a name="codex-execpolicy"></a>

<a name="section-125"></a>

### `codex execpolicy`

在保存 `execpolicy` 规则文件前对其进行检查。`codex execpolicy check` 接受一个或多个 `--rules` 标志来指定规则文件（例如 `~/.codex/rules` 下的文件），并以 JSON 格式输出最严格的判定结果和所有匹配的规则。添加 `--pretty` 可对输出进行格式化。`execpolicy` 命令目前处于预览阶段。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--pretty` | `boolean` | 以易读的格式输出 JSON 结果。 |
| `--rules, -r` | `path (repeatable)` | 要评估的 execpolicy 规则文件路径。重复使用此标志可合并多个文件中的规则。 |
| `COMMAND...` | `var-args` | 要根据指定策略检查的命令。 |

键名`--pretty`类型 / 取值`boolean`详细信息以易读的格式输出 JSON 结果。键名`--rules, -r`类型 / 取值`path (repeatable)`详细信息要评估的 execpolicy 规则文件路径。重复使用此标志可合并多个文件中的规则。键名`COMMAND...`类型 / 取值`var-args`详细信息要根据指定策略检查的命令。

<a name="codex-login"></a>

<a name="section-126"></a>

### `codex login`

使用 ChatGPT 账户、API 密钥或访问令牌对 CLI 进行身份验证。如果不指定标志，Codex 会打开浏览器，启动 ChatGPT OAuth 流程。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--device-auth` | `boolean` | 使用 OAuth 设备代码流程，无需打开浏览器窗口。 |
| `--with-access-token` | `boolean` | 从 stdin 读取访问令牌（例如 `printenv CODEX_ACCESS_TOKEN \| codex login --with-access-token`）。 |
| `--with-api-key` | `boolean` | 从 stdin 读取 API 密钥（例如 `printenv OPENAI_API_KEY \| codex login --with-api-key`）。 |
| `status subcommand` | `codex login status` | 输出当前使用的身份验证模式。如果已登录，则以退出码 0 退出。 |

键名`--device-auth`类型 / 取值`boolean`详细信息使用 OAuth 设备代码流程，无需打开浏览器窗口。键名`--with-access-token`类型 / 取值`boolean`详细信息从 stdin 读取访问令牌（例如 `printenv CODEX_ACCESS_TOKEN | codex login --with-access-token`）。键名`--with-api-key`类型 / 取值`boolean`详细信息从 stdin 读取 API 密钥（例如 `printenv OPENAI_API_KEY | codex login --with-api-key`）。键名`status subcommand`类型 / 取值`codex login status`详细信息输出当前使用的身份验证模式。如果已登录，则以退出码 0 退出。

如果存在凭据，`codex login status` 会以状态码 `0` 退出，方便自动化脚本判断登录状态。

<a name="codex-logout"></a>

<a name="section-127"></a>

### `codex logout`

移除为 API 密钥和 ChatGPT 身份验证保存的凭据。此命令没有标志。

<a name="codex-mcp"></a>

<a name="section-128"></a>

### `codex mcp`

管理存储在 `~/.codex/config.toml` 中的模型上下文协议服务器条目。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `add <name>` | `-- <command...> \| --url <value>` | 使用 stdio 启动命令或可流式传输的 HTTP URL 注册服务器。使用 stdio 传输时支持 `--env KEY=VALUE`。 |
| `get <name>` | `--json` | 显示指定服务器的配置。使用 `--json` 可输出原始配置条目。 |
| `list` | `--json` | 列出已配置的 MCP 服务器。添加 `--json` 可获得机器可读的输出。 |
| `login <name>` | `[--scopes scope1,scope2] [--no-browser] [--oauth-client-registration auto\|cimd\|dcr]` | 登录支持 OAuth 的可流式传输 HTTP 服务器。使用 `--no-browser` 时，请在浏览器中打开输出的 URL，然后将完整的重定向 URL 粘贴到 CLI 中。 |
| `logout <name>` |  | 移除为可流式传输 HTTP 服务器保存的 OAuth 凭据。 |
| `remove <name>` |  | 删除已保存的 MCP 服务器定义。 |

键名`add <name>`类型 / 取值`-- <command...> | --url <value>`详细信息使用 stdio 启动命令或可流式传输的 HTTP URL 注册服务器。使用 stdio 传输时支持 `--env KEY=VALUE`。键名`get <name>`类型 / 取值`--json`详细信息显示指定服务器的配置。使用 `--json` 可输出原始配置条目。键名`list`类型 / 取值`--json`详细信息列出已配置的 MCP 服务器。添加 `--json` 可获得机器可读的输出。键名`login <name>`类型 / 取值`[--scopes scope1,scope2] [--no-browser] [--oauth-client-registration auto|cimd|dcr]`详细信息登录支持 OAuth 的可流式传输 HTTP 服务器。使用 `--no-browser` 时，请在浏览器中打开输出的 URL，然后将完整的重定向 URL 粘贴到 CLI 中。键名`logout <name>`详细信息移除为可流式传输 HTTP 服务器保存的 OAuth 凭据。键名`remove <name>`详细信息删除已保存的 MCP 服务器定义。

`add` 子命令支持标准输入输出和可流式传输的 HTTP 两种传输方式。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--bearer-token-env-var` | `ENV_VAR` | 连接到可流式传输 HTTP 服务器时，其值会作为持有者令牌发送的环境变量。 |
| `--env KEY=VALUE` | `repeatable` | 启动 stdio 服务器时应用的环境变量赋值。 |
| `--oauth-client-id` | `CLIENT_ID` | 使用可流式传输 HTTP 的 MCP 服务器的 OAuth 客户端标识符。必须指定 `--url`。 |
| `--oauth-resource` | `RESOURCE` | 登录使用可流式传输 HTTP 的 MCP 服务器时要包含的 OAuth 资源参数。必须指定 `--url`。 |
| `--url` | `https://…` | 注册使用可流式传输 HTTP 的服务器，取代 stdio 服务器。与 `COMMAND...` 互斥。 |
| `COMMAND...` | `stdio transport` | 用于启动 MCP 服务器的可执行文件及其参数。请在 `--` 之后提供。 |

键名`--bearer-token-env-var`类型 / 取值`ENV_VAR`详细信息连接到可流式传输 HTTP 服务器时，其值会作为持有者令牌发送的环境变量。键名`--env KEY=VALUE`类型 / 取值`repeatable`详细信息启动 stdio 服务器时应用的环境变量赋值。键名`--oauth-client-id`类型 / 取值`CLIENT_ID`详细信息使用可流式传输 HTTP 的 MCP 服务器的 OAuth 客户端标识符。必须指定 `--url`。键名`--oauth-resource`类型 / 取值`RESOURCE`详细信息登录使用可流式传输 HTTP 的 MCP 服务器时要包含的 OAuth 资源参数。必须指定 `--url`。键名`--url`类型 / 取值`https://…`详细信息注册使用可流式传输 HTTP 的服务器，取代 stdio 服务器。与 `COMMAND...` 互斥。键名`COMMAND...`类型 / 取值`stdio transport`详细信息用于启动 MCP 服务器的可执行文件及其参数。请在 `--` 之后提供。

OAuth 操作（`login`、`logout`）仅适用于支持 OAuth 且使用可流式传输 HTTP 的服务器。

<a name="codex-plugin"></a>

<a name="section-129"></a>

### `codex plugin`

安装、列出和移除来自已配置市场的插件。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `add <plugin[@marketplace]>` | `[--marketplace, -m NAME] [--json]` | 从已配置的市场安装插件。如果插件参数中省略了 `@marketplace`，请使用 `--marketplace` 或 `-m`。 |
| `list` | `[--marketplace, -m NAME] [--available --json] [--json]` | 列出已安装的插件。使用 `--json` 时，输出中包含 `installed` 和 `available` 数组。使用 `--available` 可同时列出市场中尚未安装的插件，此选项必须与 `--json` 配合使用。 |
| `marketplace` |  | 管理已配置的市场源。请参阅下文的 `codex plugin marketplace`。 |
| `remove <plugin[@marketplace]>` | `[--marketplace, -m NAME] [--json]` | 从本地配置和缓存中移除已安装的插件。使用 `--json` 可获得便于自动化处理的输出。 |

键名`add <plugin[@marketplace]>`类型 / 取值`[--marketplace, -m NAME] [--json]`详细信息从已配置的市场安装插件。如果插件参数中省略了 `@marketplace`，请使用 `--marketplace` 或 `-m`。键名`list`类型 / 取值`[--marketplace, -m NAME] [--available --json] [--json]`详细信息列出已安装的插件。使用 `--json` 时，输出中包含 `installed` 和 `available` 数组。使用 `--available` 可同时列出市场中尚未安装的插件，此选项必须与 `--json` 配合使用。键名`marketplace`详细信息管理已配置的市场源。请参阅下文的 `codex plugin marketplace`。键名`remove <plugin[@marketplace]>`类型 / 取值`[--marketplace, -m NAME] [--json]`详细信息从本地配置和缓存中移除已安装的插件。使用 `--json` 可获得便于自动化处理的输出。

`codex plugin add --json` 输出 `pluginId`、`name`、`marketplaceName`、`version`、`installedPath` 和 `authPolicy`。`codex plugin list --json` 输出 `installed` 和 `available` 数组。数组条目包含 `pluginId`、`name`、`marketplaceName`、`version`、`installed`、`enabled`、`source`、`installPolicy` 和 `authPolicy`。如果有市场来源信息，条目还会包含 `marketplaceSource`，其中记录所配置的市场来源类型和值。`codex plugin remove --json` 输出 `pluginId`、`name` 和 `marketplaceName`。

<a name="codex-plugin-marketplace"></a>

<a name="section-130"></a>

### `codex plugin marketplace`

管理 Codex 可用于浏览和安装插件的市场来源。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `add <source>` | `[--ref REF] [--sparse PATH] [--json]` | 通过 GitHub 简写、Git URL、SSH URL 或本地市场根目录安装插件市场。仅 Git 来源支持 `--sparse`，此标志可重复使用。 |
| `list` | `[--json]` | 显示 Codex 当前纳入考虑范围的插件市场及各市场的根路径。 |
| `remove <marketplace-name>` | `[--json]` | 移除已配置的插件市场。 |
| `upgrade [marketplace-name]` | `[--json]` | 刷新一个已配置的 Git 市场。如果未提供名称，则刷新所有已配置的 Git 市场。 |

键名`add <source>`类型 / 取值`[--ref REF] [--sparse PATH] [--json]`详细信息通过 GitHub 简写、Git URL、SSH URL 或本地市场根目录安装插件市场。仅 Git 来源支持 `--sparse`，此标志可重复使用。键名`list`类型 / 取值`[--json]`详细信息显示 Codex 当前纳入考虑范围的插件市场及各市场的根路径。键名`remove <marketplace-name>`类型 / 取值`[--json]`详细信息移除已配置的插件市场。键名`upgrade [marketplace-name]`类型 / 取值`[--json]`详细信息刷新一个已配置的 Git 市场。如果未提供名称，则刷新所有已配置的 Git 市场。

`codex plugin marketplace add` 接受 `owner/repo` 或 `owner/repo@ref` 等 GitHub 简写、HTTP 或 HTTPS Git URL、SSH Git URL，以及本地市场根目录。使用 `--ref` 可固定 Git 引用。对于使用 Git 的市场代码仓库，可重复指定 `--sparse PATH` 以进行稀疏检出。

`codex plugin marketplace list` 输出当前范围内的市场名称和根目录，包括自动发现的默认市场和已配置的市场快照。

为市场的添加、列出、升级或移除命令添加 `--json`，可获得便于自动化处理的输出。添加市场的 JSON 输出包含 `marketplaceName`、`installedRoot` 和 `alreadyAdded`。列出市场的 JSON 输出包含 `marketplaces` 数组，其中各项包含 `name`、`root` 和可选的 `marketplaceSource`。升级市场的 JSON 输出包含 `selectedMarketplaces`、`upgradedRoots` 和 `errors`。移除市场的 JSON 输出包含 `marketplaceName` 和 `installedRoot`。

<a name="codex-mcp-server"></a>

<a name="section-131"></a>

### `codex mcp-server`

`codex mcp-server` 命令和独立的 `codex-mcp-server` 二进制文件已移除。请改用 [Codex App Server](app-server.md) 。

<a name="codex-resume"></a>

<a name="section-132"></a>

### `codex resume`

按 ID 继续交互式会话，或恢复最近的聊天。对于 `codex resume`，`--last` 默认只查找当前工作目录中的会话，除非您传入 `--all`。此命令允许覆盖模型和沙盒设置，但不接受 `--worktree`。

如果当前工作目录与会话保存的目录不同，Codex 会询问要使用哪个目录。将 [`tui.resume_cwd`](config-file/config-reference.md)  设为 `"current"` 或 `"session"`，即可直接沿用该选择，无需再次询问。显式指定的 `--cd`（`-C`）优先于 `tui.resume_cwd`。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--all` | `boolean` | 选择最近一次会话时，也将当前工作目录之外的会话纳入范围。 |
| `--include-non-interactive` | `boolean` | 在选择器中和使用 `--last` 选择会话时，均纳入非交互式会话。 |
| `--last` | `boolean` | 跳过选择器，恢复当前工作目录中最近一次聊天。 |
| `SESSION_ID` | `uuid \| session name` | 恢复指定会话。省略此参数并使用 `--last` 即可继续最近一次会话。 |

键名`--all`类型 / 取值`boolean`详细信息选择最近一次会话时，也将当前工作目录之外的会话纳入范围。键名`--include-non-interactive`类型 / 取值`boolean`详细信息在选择器中和使用 `--last` 选择会话时，均纳入非交互式会话。键名`--last`类型 / 取值`boolean`详细信息跳过选择器，恢复当前工作目录中最近一次聊天。键名`SESSION_ID`类型 / 取值`uuid | session name`详细信息恢复指定会话。省略此参数并使用 `--last` 即可继续最近一次会话。

<a name="codex-fork"></a>

<a name="section-133"></a>

### `codex fork`

从之前的交互式会话派生新聊天。默认情况下，`codex fork` 会打开会话选择器。使用 `--last` 可从当前目录中最近的会话派生新聊天。使用 `--last --all` 可从所有目录中最近的会话派生新聊天。

如果当前目录与会话保存的目录不同，`codex fork` 会询问要使用哪个工作目录，并遵循 `tui.resume_cwd` 设置，与 `codex resume` 的行为相同。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--all` | `boolean` | 在选择器中也显示当前工作目录之外的会话。 |
| `--last` | `boolean` | 跳过选择器，自动从最近一次聊天派生新聊天。 |
| `SESSION_ID` | `uuid` | 从指定会话派生新会话。省略此参数并使用 `--last` 即可从最近一次会话派生新会话。 |

键名`--all`类型 / 取值`boolean`详细信息在选择器中也显示当前工作目录之外的会话。键名`--last`类型 / 取值`boolean`详细信息跳过选择器，自动从最近一次聊天派生新聊天。键名`SESSION_ID`类型 / 取值`uuid`详细信息从指定会话派生新会话。省略此参数并使用 `--last` 即可从最近一次会话派生新会话。

要在托管的 Git 工作树中创建派生会话，请运行 `codex fork <SESSION_ID> --worktree`。此操作必须在本地执行并显式指定会话 ID，不支持 `--last` 或会话选择器。

<a name="codex-sandbox"></a>

<a name="section-134"></a>

### `codex sandbox`

使用沙盒辅助工具，在与 Codex 内部相同的策略下运行命令。

<a name="macos-seatbelt"></a>

<a name="section-135"></a>

#### macOS seatbelt

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--allow-unix-socket` | `path` | 允许沙盒中的命令绑定或连接以此路径为根目录的 Unix 套接字。重复使用此标志可允许多个路径。 |
| `--cd, -C` | `DIR` | 用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。 |
| `--config, -c` | `key=value` | 将配置覆盖值传入沙盒运行环境（可重复使用）。 |
| `--include-managed-config` | `boolean` | 解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。 |
| `--log-denials` | `boolean` | 在命令运行期间使用 `log stream` 捕获 macOS 沙盒拒绝访问的记录，并在命令退出后输出这些记录。 |
| `--permission-profile, -P` | `NAME` | 应用当前配置栈中指定名称的权限配置方案。 |
| `--profile, -p` | `NAME` | 在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。 |
| `COMMAND...` | `var-args` | 要在 macOS Seatbelt 下执行的 shell 命令。`--` 之后的所有内容都会转发。 |

键名`--allow-unix-socket`类型 / 取值`path`详细信息允许沙盒中的命令绑定或连接以此路径为根目录的 Unix 套接字。重复使用此标志可允许多个路径。键名`--cd, -C`类型 / 取值`DIR`详细信息用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。键名`--config, -c`类型 / 取值`key=value`详细信息将配置覆盖值传入沙盒运行环境（可重复使用）。键名`--include-managed-config`类型 / 取值`boolean`详细信息解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。键名`--log-denials`类型 / 取值`boolean`详细信息在命令运行期间使用 `log stream` 捕获 macOS 沙盒拒绝访问的记录，并在命令退出后输出这些记录。键名`--permission-profile, -P`类型 / 取值`NAME`详细信息应用当前配置栈中指定名称的权限配置方案。键名`--profile, -p`类型 / 取值`NAME`详细信息在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。键名`COMMAND...`类型 / 取值`var-args`详细信息要在 macOS Seatbelt 下执行的 shell 命令。`--` 之后的所有内容都会转发。

<a name="linux-沙盒"></a>

<a name="section-136"></a>

#### Linux 沙盒

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--cd, -C` | `DIR` | 用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。 |
| `--config, -c` | `key=value` | 在启动沙盒之前应用的配置覆盖值（可重复使用）。 |
| `--include-managed-config` | `boolean` | 解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。 |
| `--permission-profile, -P` | `NAME` | 应用当前配置栈中指定名称的权限配置方案。 |
| `--profile, -p` | `NAME` | 在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。 |
| `COMMAND...` | `var-args` | 要在 bubblewrap 文件系统隔离和 seccomp 过滤机制下执行的命令。请在 `--` 之后指定可执行文件。 |

键名`--cd, -C`类型 / 取值`DIR`详细信息用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。键名`--config, -c`类型 / 取值`key=value`详细信息在启动沙盒之前应用的配置覆盖值（可重复使用）。键名`--include-managed-config`类型 / 取值`boolean`详细信息解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。键名`--permission-profile, -P`类型 / 取值`NAME`详细信息应用当前配置栈中指定名称的权限配置方案。键名`--profile, -p`类型 / 取值`NAME`详细信息在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。键名`COMMAND...`类型 / 取值`var-args`详细信息要在 bubblewrap 文件系统隔离和 seccomp 过滤机制下执行的命令。请在 `--` 之后指定可执行文件。

<a name="windows"></a>

<a name="section-137"></a>

#### Windows

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `--cd, -C` | `DIR` | 用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。 |
| `--config, -c` | `key=value` | 在启动沙盒之前应用的配置覆盖值（可重复使用）。 |
| `--include-managed-config` | `boolean` | 解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。 |
| `--permission-profile, -P` | `NAME` | 应用当前配置栈中指定名称的权限配置方案。 |
| `--profile, -p` | `NAME` | 在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。 |
| `COMMAND...` | `var-args` | 要在 Windows 原生沙盒中执行的命令。请在 `--` 之后指定可执行文件。 |

键名`--cd, -C`类型 / 取值`DIR`详细信息用于解析配置方案和执行命令的工作目录。必须指定 `--permission-profile`。键名`--config, -c`类型 / 取值`key=value`详细信息在启动沙盒之前应用的配置覆盖值（可重复使用）。键名`--include-managed-config`类型 / 取值`boolean`详细信息解析显式指定的权限配置方案时，纳入托管配置的要求。必须指定 `--permission-profile`。键名`--permission-profile, -P`类型 / 取值`NAME`详细信息应用当前配置栈中指定名称的权限配置方案。键名`--profile, -p`类型 / 取值`NAME`详细信息在用户基础配置之上叠加 `$CODEX_HOME/NAME.config.toml`。键名`COMMAND...`类型 / 取值`var-args`详细信息要在 Windows 原生沙盒中执行的命令。请在 `--` 之后指定可执行文件。

卸载旧版 Windows 沙盒前，请先关闭所有使用该沙盒的应用。如果已安装沙盒预配服务，也请停止该服务。然后以管理员身份运行 `codex sandbox uninstall`。此命令会移除整台计算机上的沙盒账户和网络规则，并保留 Codex 主目录，包括其中的沙盒目录和文件系统权限。

<a name="codex-update"></a>

<a name="section-138"></a>

### `codex update`

如果已安装的发行版本支持自更新，此命令会检查并应用 Codex CLI 更新。如果使用的是调试版本，Codex 会提示您安装发行版本。

<a name="标志组合和安全提示"></a>

<a name="section-139"></a>

## 标志组合和安全提示

- 对于可在工作空间内完成的无人值守本地任务，请使用 `--sandbox workspace-write`。除非您在专用沙盒虚拟机中运行，否则请避免使用 `--dangerously-bypass-approvals-and-sandbox`。 
- 如果需要授予 Codex 对更多目录的写入权限，请优先使用 `--add-dir`，避免强制使用 `--sandbox danger-full-access`。 
- 在 CI 中搭配使用 `--json` 和 `--output-last-message`，可同时获取机器可读的进度信息和最终的自然语言摘要。 

<a name="交互快捷操作"></a>

<a name="section-140"></a>

## 交互快捷操作

- 输入 `@` 可在工作空间中搜索文件，并将其路径添加到提示词中。 
- 按 Up 或 Down 可调出历史草稿。 
- 按 Ctrl+R 可搜索历史提示词，然后按 Enter 使用匹配项，或按 Escape 取消。 
- 按 Ctrl+ O  可复制最近一条已完成的回复。运行 `/copy` 可选择要复制的内容。 
- 在行首输入 `!`，可按当前审批和沙盒设置运行本地 shell 命令。 
- 在 Codex 工作时按 Tab，可将后续提示词、斜杠命令或 shell 命令加入队列，留待下一轮处理。 
- 在 Codex 工作时按 Enter，可将新指令加入当前轮次。 
- 在编辑器为空时按两次 Escape，可编辑上一条用户消息，并从该处派生聊天。 
- 按 Ctrl+C 或运行 `/exit` 可关闭会话。 

<a name="相关资源"></a>

<a name="section-141"></a>

## 相关资源

- [Codex CLI 概览](codex/cli.md) ：安装、升级和使用技巧。 
- [配置基础](config-file/config-basic.md) ：保存模型、提供方等默认设置。 
- [高级配置](config-file/config-advanced.md) ：配置方案、提供方、沙盒调优和集成。 
- [AGENTS.md](agent-configuration/agents-md.md) ：Codex 智能体能力概览和最佳实践。 

使用斜杠命令，您可以直接通过键盘快速控制 Codex。在编辑器中输入 `/` 打开斜杠命令菜单，然后选择命令，Codex 就会执行相应操作，例如切换模型、调整权限或总结较长的聊天，全程无需离开终端。

本指南介绍如何完成以下操作。

- 找到适合当前任务的内置斜杠命令 
- 使用 `/model`、`/fast`、`/permissions`、`/approve`、`/raw`、`/agents`、`/subagents` 和 `/status` 等命令控制活跃会话 

<a name="内置斜杠命令"></a>

<a name="section-142"></a>

## 内置斜杠命令

Codex 内置以下命令。打开斜杠命令菜单，输入命令名称即可筛选列表。如果命令显示参数建议，按 Tab 即可补全高亮显示的参数。例如，输入 `/mcp lo` 并按 Tab，即可补全为 `/mcp login`。

聊天正在运行时，您可以输入斜杠命令并按 `Tab`，将其加入队列，留待下一轮执行。Codex 会在执行时解析队列中的斜杠命令，因此命令菜单和错误会在当前轮次结束后出现。在命令加入队列之前，仍可使用斜杠命令补全。

| 命令 | 用途 | 使用场景 |
| --- | --- | --- |
| [`/permissions`](developer-commands--cli.md)  | 设置 Codex 无需事先询问即可执行的操作。 | 在会话中放宽或收紧审批要求，例如在自动和只读之间切换。 |
| [`/ide`](developer-commands--cli.md)  | 纳入打开的文件、当前选区和其他 IDE 上下文。 | 将编辑器上下文加入下一条提示词，无需重新说明 IDE 中打开了什么。 |
| [`/config`](developer-commands--cli.md)  | 搜索和更改终端偏好设置。 | 调整主题、通知、快捷键或文本选择方式。 |
| [`/keymap`](developer-commands--cli.md)  | 重新映射 TUI 快捷键。 | 查看自定义快捷键绑定，并将其保存到 `config.toml`。 |
| [`/vim`](developer-commands--cli.md)  | 切换编辑器的 Vim 模式。 | 在 Vim 的普通和插入模式与编辑器的默认编辑方式之间切换。 |
| [`/setup-default-sandbox`](developer-commands--cli.md)  | 设置具有提升权限的智能体沙盒（仅限 Windows）。 | 当 Codex 提示可以设置提升权限的沙盒时，用它替换降级运行的 Windows 沙盒。 |
| [`/agents`](developer-commands--cli.md)  | 打开智能体命令中心。 | 浏览已连接服务器上的聊天，并在智能体之间切换。 |
| [`/subagents`](developer-commands--cli.md)  | 切换当前活跃的子智能体线程。 | 从当前会话查看或继续子智能体的工作。 |
| [`/apps`](developer-commands--cli.md)  | 浏览应用（连接器）并将其插入提示词。 | 以 `$app-slug` 的形式附加应用，然后让 Codex 使用它。 |
| [`/plugins`](developer-commands--cli.md)  | 浏览已安装的插件和可发现的插件。 | 查看插件工具、安装推荐插件或管理插件的可用状态。 |
| [`/hooks`](developer-commands--cli.md)  | 查看和管理生命周期钩子。 | 检查已配置的钩子，将新增或更改过的钩子标记为可信，或在非托管钩子运行前将其禁用。 |
| [`/clear`](developer-commands--cli.md)  | 清空终端并开始新聊天。 | 想重新开始时，同时重置可见界面和聊天上下文。 |
| [`/rename`](developer-commands--cli.md)  | 重命名当前聊天。 | 直接在 TUI 中为已保存的会话起一个便于识别的名称。 |
| [`/archive`](developer-commands--cli.md)  | 归档当前会话。 | 将当前会话从活跃会话列表中移除，同时保留聊天记录。 |
| [`/delete`](developer-commands--cli.md)  | 永久删除当前会话。 | 如果归档不能满足需求，可删除聊天记录及其所有后代会话。 |
| [`/compact`](developer-commands--cli.md)  | 总结可见的聊天内容，释放 Token 空间。 | 长时间运行后保留要点，避免超出上下文窗口容量。 |
| [`/copy`](developer-commands--cli.md)  | 复制回复、代码块或引文。 | 按 Ctrl+ O  可直接复制最近一条已完成的回复，无需打开菜单。 |
| [`/diff`](developer-commands--cli.md)  | 显示 Git 差异，包括 Git 尚未跟踪的文件。 | 在提交或运行测试前检查 Codex 的修改。 |
| [`/exit`](developer-commands--cli.md)  | 退出 CLI（与 `/quit` 相同）。 | 这是退出命令的另一种写法，两者均可退出会话。 |
| [`/experimental`](developer-commands--cli.md)  | 开启或关闭实验性功能。 | 启用网络代理、运行时防止休眠等选项。 |
| [`/approve`](developer-commands--cli.md)  | 批准重试一次最近被自动审查拒绝的操作。 | 重试自动审查拒绝的命令或操作。 |
| [`/memories`](developer-commands--cli.md)  | 配置记忆的使用和生成。 | 直接在 TUI 中开启或关闭记忆注入或记忆生成。 |
| [`/skills`](developer-commands--cli.md)  | 浏览和使用技能。 | 选择相关的本地技能，让 Codex 更好地处理特定任务。 |
| [`/import`](developer-commands--cli.md)  | 导入 Claude Code 或 Cursor 的设置、项目和聊天。 | 将支持的外部智能体数据迁移到 Codex 配置和本地文件中。 |
| [`/feedback`](developer-commands--cli.md)  | 发送反馈或保存诊断 ZIP 文件。 | 报告问题或向支持团队提供诊断信息。 |
| [`/init`](developer-commands--cli.md)  | 在当前目录中生成 `AGENTS.md` 模板。 | 记录适用于当前代码仓库或子目录的长期指令。 |
| [`/logout`](developer-commands--cli.md)  | 退出 Codex 账户。 | 在共享计算机上清除本地凭据。 |
| [`/mcp`](developer-commands--cli.md)  | 列出已配置的模型上下文协议（MCP）工具。 | 查看 Codex 在会话中可调用哪些外部工具。添加 `verbose` 可查看服务器详情。 |
| [`/mention`](developer-commands--cli.md)  | 将文件附加到聊天。 | 指定希望 Codex 接下来检查的文件或文件夹。 |
| [`/model`](developer-commands--cli.md)  | 选择当前模型，并在可用时选择推理强度。 | 如果您的工作空间可以使用 GPT-6.2 Sol，请选择它来完成日常编程任务。 |
| [`/presets`](developer-commands--cli.md)  | 保存和运行提示词或斜杠命令。 | 调出常用的命令或提示词。 |
| [`/fast`](developer-commands--cli.md)  | 在模型目录提供快速服务层级时，开启或关闭该层级。 | 开启或关闭当前模型的快速服务层级，并保存选择。 |
| [`/daybreak`](developer-commands--cli.md)  | 如果账户和模型符合条件，可开启或关闭 Daybreak。 | 在聊天中使用已获批准的网络安全访问计划。 |
| [`/voice`](developer-commands--cli.md)  | 在语音功能可用时开始或结束语音对话。 | 在支持语音的终端版本中与 Codex 交谈。 |
| [`/plan`](developer-commands--cli.md)  | 切换到计划模式，可同时发送提示词。 | 让 Codex 在开始实施前提出执行计划。 |
| [`/goal`](developer-commands--cli.md)  | 设置、编辑、暂停、恢复、查看或清除任务目标。 | 为 Codex 设定一个持续有效的目标，供其在执行较大任务时跟踪。 |
| [`/ps`](developer-commands--cli.md)  | 显示后台终端及其最近的输出。 | 无需离开主聊天记录即可查看长时间运行的命令。 |
| [`/stop`](developer-commands--cli.md)  | 停止所有后台终端。 | 取消当前会话启动的后台终端任务。 |
| [`/fork`](developer-commands--cli.md)  | 从当前聊天派生新聊天。 | 从活跃会话派生新会话以探索其他方案，同时保留当前聊天记录。 |
| [`/app`](developer-commands--cli.md)  | 在 ChatGPT 桌面应用中继续当前会话。 | 在 macOS 或 Windows 上从 TUI 切换到桌面应用。 |
| [`/side`, `/btw`](developer-commands--cli.md)  | 打开旁支聊天。 | 就某个具体问题追问，同时保持主聊天记录不受影响。 |
| [`/raw`](developer-commands--cli.md)  | 切换原始回滚模式。 | 查看较长输出时，减少格式对终端文本选择和复制的影响。 |
| [`/resume`](developer-commands--cli.md)  | 从会话列表中恢复已保存的聊天。 | 接着之前的 CLI 会话继续工作，无需从头开始。 |
| [`/new`](developer-commands--cli.md)  | 在同一 CLI 会话中开始新聊天。 | 在同一代码仓库中重新提问时，无需离开 CLI 即可重置聊天上下文。 |
| [`/quit`](developer-commands--cli.md)  | 退出 CLI。 | 立即离开会话。 |
| [`/review`](developer-commands--cli.md)  | 让 Codex 审查工作树。 | 在 Codex 完成工作后运行，或让 Codex 再检查一遍本地更改。 |
| [`/status`](developer-commands--cli.md)  | 显示会话配置和 Token 用量。 | 确认当前模型、审批策略、可写根目录和剩余上下文容量。 |
| [`/usage`](developer-commands--cli.md)  | 查看账户 Token 用量或使用速率限制重置机会。 | 在 TUI 中查看 ChatGPT 每日、每周或累计的 Token 使用情况。 |
| [`/debug-config`](developer-commands--cli.md)  | 输出配置层和策略要求的诊断信息。 | 排查优先级和策略要求，包括实验性网络限制。 |
| [`/statusline`](developer-commands--cli.md)  | 交互式配置 TUI 状态栏字段。 | 选择页脚项目（模型、上下文、限制、Git、Token、会话），调整顺序并保存到 config.toml。 |
| [`/title`](developer-commands--cli.md)  | 交互式配置终端窗口或标签页的标题字段。 | 选择项目、状态、线程、分支、模型、任务进度等标题项并调整顺序。 |
| [`/theme`](developer-commands--cli.md)  | 选择语法高亮主题。 | 预览并保存终端语法高亮主题。 |
| [`/pets`, `/pet`](developer-commands--cli.md)  | 选择或隐藏终端宠物。 | 使用内置或自定义宠物装点 TUI。 |
| [`/tui`](developer-commands--cli.md)  | 选择下次启动时使用的终端模式。 | 在终端回滚模式和全屏聊天记录模式之间切换。 |
| [`/export`](developer-commands--cli.md)  | 将对话导出为 Markdown。 | 将完整聊天记录保存到文件或复制到剪贴板。 |
| [`/recap`](developer-commands--cli.md)  | 生成当前对话的摘要。 | 在保留完整上下文的情况下快速了解聊天内容。 |
| [`/cd`](developer-commands--cli.md)  | 更改会话的工作目录。 | 在另一个目录中继续当前空闲的主聊天。 |
| [`/pwd`, `/cwd`](developer-commands--cli.md)  | 显示工作目录。 | 查看活跃会话正在使用的目录。 |
| [`/worktree`](developer-commands--cli.md)  | 在托管的 Git 工作树中开始或继续聊天。 | 在本地代码仓库的独立检出目录中工作。 |
| [`/daemon`](developer-commands--cli.md)  | 打开后台服务器控制界面。 | 检查连接并管理由 Codex 负责运行的本地服务器。 |
| [`/warnings`](developer-commands--cli.md)  | 查看已保留的警告和诊断信息。 | 再次查看会话期间出现过的警告。 |

`/quit` 和 `/exit` 均会退出 CLI。请先保存或提交所有重要工作，再使用这两个命令。

使用 `/permissions` 调整 Codex 无需事先询问即可执行的操作。仅当您需要重试最近被自动审查拒绝的操作时，才使用 `/approve`。

<a name="使用斜杠命令控制会话"></a>

<a name="section-143"></a>

## 使用斜杠命令控制会话

通过以下操作，您可以在不重启 Codex 的情况下管理会话。

<a name="使用-config-更改终端偏好设置"></a>

<a name="section-144"></a>

### 使用 `/config` 更改终端偏好设置

输入 `/config` 打开终端偏好设置。您可以按组浏览设置，也可以按  /  搜索。Codex 会自动保存更改。

<a name="使用-tui-选择终端模式"></a>

<a name="section-145"></a>

### 使用 `/tui` 选择终端模式

1. 输入 `/tui`。 
1. 选择回滚模式或全屏模式，然后确认。 
1. 重启 Codex 以应用所选模式。 

预期结果：下次启动时会使用已保存的终端模式。`--no-alt-screen` 等启动时指定的覆盖选项仍会生效。

<a name="使用-export-导出对话"></a>

<a name="section-146"></a>

### 使用 `/export` 导出对话

1. 输入 `/export`。 
1. 选择复制到剪贴板或保存到文件。 

预期结果：Codex 将完整对话导出为 Markdown。要直接保存到文件，请运行 `/export session.md`。请等当前轮次结束后再导出。

<a name="使用-recap-总结聊天"></a>

<a name="section-147"></a>

### 使用 `/recap` 总结聊天

1. 在 Codex 空闲时输入 `/recap`。 

预期结果：即使设置了 `tui.auto_recap = false`，Codex 也会生成对话摘要。如果您想释放上下文空间，请使用 `/compact`。

<a name="使用-cd-切换目录"></a>

<a name="section-148"></a>

### 使用 `/cd` 切换目录

1. 输入 `/pwd`（或 `/cwd`）查看当前目录。 
1. 输入 `/cd <path>` 切换目录，或输入 `/cd` 切换到您的主目录。 

预期结果：Codex 在所选目录中继续聊天。只有主会话处于空闲状态，且没有排队的输入或后台终端时，才能切换目录。

<a name="使用-worktree-在工作树中继续聊天"></a>

<a name="section-149"></a>

### 使用 `/worktree` 在工作树中继续聊天

1. 在本地 Git 代码仓库中输入 `/worktree`。 
1. 选择在新工作树中开始新聊天，还是继续当前对话。 

预期结果：Codex 创建托管的 Git 工作树，并在其中打开所选聊天。选择浏览工作树可查找现有工作树及其所属聊天。此命令要求本地支持工作树，且在任务运行期间不可用。

<a name="使用-daemon-管理后台服务器"></a>

<a name="section-150"></a>

### 使用 `/daemon` 管理后台服务器

1. 输入 `/daemon`。 
1. 查看服务器连接和可用操作。 

预期结果：Codex 会让您选择安装最新的公开稳定版，或使用当前 CLI 构建版本来运行本地后台服务器。确认更新会退出 Codex，并可能中断正在进行的工作。要重启托管的本地服务器，请选择重启后台服务器并确认。Codex 会自动重新连接。重启可能会中断其他聊天中正在运行或排队等待的任务。如果使用远程连接，请在服务器所在的主机上进行管理。

<a name="使用-warnings-检查警告"></a>

<a name="section-151"></a>

### 使用 `/warnings` 检查警告

1. 输入 `/warnings`。 

预期结果：Codex 显示已保留的警告及其诊断详情。

<a name="使用-model-设置当前模型"></a>

<a name="section-152"></a>

### 使用 `/model` 设置当前模型

选择器会显示您的账户和工作空间可用的模型。请参阅[各套餐的模型可用情况](pricing.md) 。

1. 启动 Codex 并打开编辑器。 
1. 输入 `/model` 并按 Enter。 
1. 从列表中选择模型。对于复杂的调试任务，请选择 GPT-6.3 Astra。对于日常编程，请选择 GPT-6.2 Sol。 

预期结果：Codex 在聊天记录中确认新模型。运行 `/status` 可验证更改。

要直接更改当前会话的设置，请使用 `/model [model] [--reasoning=<level>] [--speed=<tier>]`。例如，`/model --reasoning=high` 会沿用当前模型，并在模型支持时将推理强度设为高。

<a name="使用-presets-复用提示词和命令"></a>

<a name="section-153"></a>

### 使用 `/presets` 复用提示词和命令

输入 `/presets`，然后按  n  将提示词或斜杠命令保存到带编号的位置。按  s  可根据当前的模型、权限、终端标题或状态栏设置创建预设。要运行已保存的预设，请打开 `/presets` 并按下对应的数字键。

<a name="使用-fast-切换快速模式"></a>

<a name="section-154"></a>

### 使用 `/fast` 切换快速模式

1. 输入 `/fast` 开启当前模型的快速服务层级。 
1. 再次输入 `/fast` 将其关闭。 

预期结果：Codex 切换服务层级并保存选择。您还可以使用 `/statusline` 在 TUI 页脚的状态栏中显示快速模式。

快速服务层级命令是否可用取决于模型目录。如果目录中未注明当前模型支持快速服务层级，Codex 就不会显示 `/fast`。

<a name="开启或关闭-daybreak"></a>

<a name="section-155"></a>

### 开启或关闭 Daybreak

如果您使用 OpenAI 作为提供方，且您的账户和模型均有 [Daybreak 访问权限](cyber-safety.md) ，可使用 `/daybreak` 开启或关闭 Daybreak。Codex 会将所选设置应用于当前聊天，并将其保存为后续聊天的默认设置。

<a name="使用-voice-与-codex-进行语音对话"></a>

<a name="section-156"></a>

### 使用 `/voice` 与 Codex 进行语音对话

如果您的 CLI 版本和当前会话均支持语音，可使用 `/voice` 或按 F8 开始或停止语音对话。使用 `/voice mute` 可开启或关闭麦克风，使用 `/voice stop` 可结束对话。使用 `/voice settings` 可为后续对话选择语音。

<a name="使用-plan-切换到计划模式"></a>

<a name="section-157"></a>

### 使用 `/plan` 切换到计划模式

1. 输入 `/plan` 并按 Enter，将活跃聊天切换到计划模式。 
1. 您也可以在命令后直接输入提示词，例如 `/plan 为这项服务拟定迁移计划`。 
1. 使用 `/plan` 的行内参数时，可以粘贴内容或附加图片。 

预期结果：Codex 进入计划模式。如果您提供了行内提示词，Codex 会将其作为第一个规划请求。

选择是，清除上下文并实施计划，即可在新聊天中按完整计划开始实施。如果无法将计划转入新聊天，Codex 会保持当前聊天打开。

Codex 正在工作时，`/plan` 暂不可用。

<a name="使用-goal-设置或查看任务目标"></a>

<a name="section-158"></a>

### 使用 `/goal` 设置或查看任务目标

1. 输入 `/goal <objective>` 设置目标，例如 `/goal 完成迁移，并确保测试始终通过`。 
1. 输入 `/goal` 查看当前目标。 
1. 使用 `/goal edit` 修改目标。使用 `/goal pause`、`/goal resume` 或 `/goal clear` 暂停、恢复或移除目标。 

预期结果：在工作持续进行期间，Codex 会将目标保留在活跃聊天中。

目标不能为空，且最多可包含 4,000 个字符。如果指令较长，请将详细内容写入文件，并在目标中指明该文件。

<a name="使用-experimental-开启或关闭实验性功能"></a>

<a name="section-159"></a>

### 使用 `/experimental` 开启或关闭实验性功能

1. 输入 `/experimental` 并按 Enter。 
1. 开启或关闭所需功能（例如网络代理或运行时防止休眠）。如果提示您重启，请重启 Codex。 

预期结果：Codex 将您选择的功能保存到配置中，并在重启时应用。

<a name="使用-approve-批准重试被自动审查拒绝的操作"></a>

<a name="section-160"></a>

### 使用 `/approve` 批准重试被自动审查拒绝的操作

如果自动审查拒绝了最近的某项操作，而您希望 Codex 重试一次，请使用 `/approve`。

1. 输入 `/approve`。 
1. Codex 显示被拒绝的操作后，确认重试。 

预期结果：Codex 按当前会话策略重试该操作一次。

<a name="使用-memories-配置记忆"></a>

<a name="section-161"></a>

### 使用 `/memories` 配置记忆

1. 输入 `/memories`。 
1. 选择让 Codex 使用现有记忆、生成新记忆，或保持禁用记忆功能。 

预期结果：Codex 更新相应的记忆设置，供后续会话使用。

<a name="使用-skills-选择技能"></a>

<a name="section-162"></a>

### 使用 `/skills` 选择技能

1. 输入 `/skills`。 
1. 选择希望 Codex 应用的技能。 

预期结果：Codex 插入所选技能的上下文，以便在处理下一个请求时遵循该技能的指令。

<a name="使用-import-导入-claude-code-或-cursor-的设置"></a>

<a name="section-163"></a>

### 使用 `/import` 导入 Claude Code 或 Cursor 的设置

1. 输入 `/import`。 
1. 选择 Claude Code 或 Cursor。 
1. 选择要迁移的设置、项目文件或最近的聊天。 

Codex 会查找过去 30 天内最多 50 个聊天。连接到本地守护进程或远程服务器时，Codex 会在运行该守护进程或服务器的计算机上读取并导入文件。请等当前任务结束后再开始导入。

有关桌面应用的操作流程和支持的数据类型，请参阅[从其他智能体导入](import.md) 。

<a name="使用-clear-清空终端并开始新聊天"></a>

<a name="section-164"></a>

### 使用 `/clear` 清空终端并开始新聊天

1. 输入 `/clear` 并按 Enter。 

预期结果：Codex 清空终端，重置可见的聊天记录，并在同一 CLI 会话中开始新聊天。

要在创建新聊天时为其命名，请运行 `/clear release prep`。

使用 Ctrl+L 时只会清空终端视图，使用 `/clear` 时还会开始新聊天。

Ctrl+L 会保留当前聊天。任务执行期间，Codex 会禁用这两项操作。

<a name="使用-archive-归档当前会话"></a>

<a name="section-165"></a>

### 使用 `/archive` 归档当前会话

1. 输入 `/archive` 并按 Enter。 
1. 确认归档当前会话。 

预期结果：Codex 归档会话。如果已连接到本地后台服务器或远程服务器，Codex 会返回命令中心。如果未使用共享服务器，Codex 会退出。聊天记录会保留，之后可使用 `codex unarchive <SESSION>` 恢复。

如果当前轮次仍在运行，确认 `/archive` 会先停止该轮次，再归档会话。

<a name="使用-delete-删除当前会话"></a>

<a name="section-166"></a>

### 使用 `/delete` 删除当前会话

1. 输入 `/delete` 并按 Enter。 
1. 确认删除当前会话。 

预期结果：Codex 永久删除当前会话的聊天记录、已保存的旁支聊天，以及由此会话创建的所有后代会话。如果已连接到本地后台服务器或远程服务器，Codex 会返回命令中心。如果未使用共享服务器，Codex 会退出。

聊天运行期间或在旁支聊天中，`/delete` 不可用。

<a name="使用-permissions-更新权限"></a>

<a name="section-167"></a>

### 使用 `/permissions` 更新权限

1. 输入 `/permissions` 并按 Enter。 
1. 选择符合您要求的审批预设，例如使用 `Auto` 让任务自动运行，或使用 `Read Only` 以只读方式审查修改。启用命名权限配置方案时，选择器还会显示已配置的自定义方案及其说明。 

要按 ID 为当前会话选择配置方案，请使用 `/permissions <profile-id> [--approval-policy=<policy>] [--reviewer=user|auto_review]`。例如，`/permissions :workspace --approval-policy=on-request --reviewer=user` 会选择工作空间访问权限，并在配置允许时将审批请求发送给您。

<a name="使用-ide-纳入-ide-上下文"></a>

<a name="section-168"></a>

### 使用 `/ide` 纳入 IDE 上下文

1. 输入 `/ide`。 
1. 如果您想说明 Codex 应如何处理 IDE 中的当前选区或打开的文件，可以在命令后直接输入说明。 

预期结果：Codex 将可用的 IDE 上下文加入下一条提示词。

<a name="使用-vim-切换-vim-模式"></a>

<a name="section-169"></a>

### 使用 `/vim` 切换 Vim 模式

1. 输入 `/vim`。 
1. 在编辑器中继续编辑。 

预期结果：Codex 切换当前会话中编辑器的 Vim 模式。要将 Vim 模式设为新会话的默认模式，请将 `tui.vim_mode_default = true` 写入 `config.toml`。

<a name="使用-setup-default-sandbox-设置具有提升权限的-windows-沙盒"></a>

<a name="section-170"></a>

### 使用 `/setup-default-sandbox` 设置具有提升权限的 Windows 沙盒

此命令仅在 Windows 上出现，且仅在 Codex 使用降级的受限令牌沙盒时可见。

1. 输入 `/setup-default-sandbox`。 
1. 按照管理员设置流程操作。 

预期结果：Codex 配置具有提升权限的 Windows 沙盒，并选择相应的自动审批预设。

<a name="使用-copy-复制最新回复"></a>

<a name="section-171"></a>

### 使用 `/copy` 复制最新回复

在回滚模式下，输入 `/copy`，然后选择最近一条已完成的回复全文，或选择其中的代码块或引文。在全屏模式下，从聊天记录中选择一个内容块。按 Enter 复制所选内容。

运行 `/status` 后，可使用 `/copy` 复制完整状态或单个字段。要直接复制最近一条已完成的回复，请按 Ctrl+ O 。

<a name="使用-raw-切换原始回滚模式"></a>

<a name="section-172"></a>

### 使用 `/raw` 切换原始回滚模式

1. 输入 `/raw`、`/raw on` 或 `/raw off`。 

预期结果：Codex 切换原始回滚模式，方便您直接在终端中选择和复制文本。您也可以使用默认快捷键 Alt+R，或通过 `tui.raw_output_mode = true` 将该模式保存为默认设置。

<a name="使用-status-检查会话"></a>

<a name="section-173"></a>

### 使用 `/status` 检查会话

1. 在任意聊天中输入 `/status`。 
1. 查看输出中的当前模型、审批策略、可写根目录和当前 Token 用量。如果 TUI 使用远程连接，输出还会显示远程地址和服务器版本。 

预期结果：Codex 输出会话摘要，供您确认其运行位置是否符合预期。

<a name="使用-usage-查看账户用量"></a>

<a name="section-174"></a>

### 使用 `/usage` 查看账户用量

1. 输入 `/usage` 打开用量菜单。 
1. 选择查看 Token 使用情况，或兑换已获得且可用的速率限制重置机会。 
1. 要直接查看 Token 使用情况，请输入 `/usage daily`、`/usage weekly` 或 `/usage cumulative`。 

预期结果：Codex 打开用量操作菜单，或按所选视图显示账户的 Token 使用情况。如果会话尚未通过 Codex 服务的账户身份验证，Codex 会提示您登录。

<a name="使用-debug-config-检查配置层"></a>

<a name="section-175"></a>

### 使用 `/debug-config` 检查配置层

1. 输入 `/debug-config`。 
1. 查看输出中的配置层顺序（优先级从低到高）、启用状态和策略来源。 

预期结果：Codex 输出各配置层的诊断信息和策略详情，例如已配置的 `allowed_approval_policies`、`allowed_sandbox_modes`、`mcp_servers`、`rules` 和 `network_proxy`。

如果实际生效的设置与 `config.toml` 不同，您可以根据此输出排查原因。

<a name="使用-statusline-配置页脚项目"></a>

<a name="section-176"></a>

### 使用 `/statusline` 配置页脚项目

1. 输入 `/statusline`。 
1. 在选择器中开启或关闭项目，调整顺序，然后确认。 

预期结果：页脚状态栏立即更新。Codex 将所选项目作为 `tui.status_line` 保存到 `config.toml` 中。

可显示的状态栏项目包括模型、模型与推理信息、上下文统计、速率限制、Git 分支、Token 计数、会话 ID、当前目录或项目根目录，以及 Codex 版本。

如果只想设置当前会话的页脚，请按显示顺序列出各项。例如，`/statusline model project-name` 会先显示模型，再显示项目名称。使用 `/statusline --clear` 可隐藏当前会话的所有页脚项目。

<a name="使用-title-配置终端标题项"></a>

<a name="section-177"></a>

### 使用 `/title` 配置终端标题项

1. 输入 `/title`。 
1. 在选择器中开启或关闭项目，调整顺序，然后确认。 

预期结果：终端窗口或标签页标题立即更新，所选项目会作为 `tui.terminal_title` 保存到 `config.toml` 中。

可用的标题项包括应用名称、项目、旋转进度指示器、状态、线程、Git 分支、模型和任务进度。

如果只想设置当前会话的标题，请按显示顺序列出各项。例如，`/title project-name model` 会先显示项目名称，再显示模型。使用 `/title --clear` 可清除当前会话的标题项。

<a name="使用-theme-选择语法高亮主题"></a>

<a name="section-178"></a>

### 使用 `/theme` 选择语法高亮主题

1. 输入 `/theme`。 
1. 在选择器中预览主题，然后确认。 

预期结果：Codex 更新语法高亮效果，并将所选主题作为 `tui.theme` 保存到 `config.toml` 中。

<a name="使用-pets-选择终端宠物"></a>

<a name="section-179"></a>

### 使用 `/pets` 选择终端宠物

1. 输入 `/pets`（或 `/pet`）打开宠物选择器。 
1. 选择内置或自定义宠物，或关闭宠物功能。 

预期结果：Codex 在支持此功能的终端中显示所选宠物，并保存您的选择。您也可以输入 `/pets off` 隐藏宠物。

<a name="使用-keymap-重新映射-tui-快捷键"></a>

<a name="section-180"></a>

### 使用 `/keymap` 重新映射 TUI 快捷键

使用 `/keymap` 可查看、更新和保存 TUI 的快捷键绑定。

1. 输入 `/keymap`。 
1. 选择要修改的快捷键适用场景和操作。 
1. 输入新的按键绑定，或移除现有绑定。 

预期结果：Codex 更新当前的按键映射，并将自定义绑定作为 `tui.keymap` 写入 `config.toml`。

按键绑定使用 `ctrl-a`、`shift-enter` 和 `page-down` 等名称。特定场景的绑定优先于 `tui.keymap.global`。绑定列表为空时，该操作的按键绑定会被解除。

<a name="使用-ps-检查后台终端"></a>

<a name="section-181"></a>

### 使用 `/ps` 检查后台终端

1. 输入 `/ps`。 
1. 查看后台终端列表及其状态。 

预期结果：Codex 显示各后台终端运行的命令，并列出最近最多 3 行非空输出，方便您快速判断进度。

使用 `unified_exec` 时会显示后台终端，否则列表可能为空。

<a name="使用-stop-停止后台终端"></a>

<a name="section-182"></a>

### 使用 `/stop` 停止后台终端

1. 输入 `/stop`。 
1. 如果 Codex 在停止列出的终端前要求确认，请确认。 

预期结果：Codex 停止当前会话的所有后台终端。`/clean` 仍可作为 `/stop` 的别名使用。

<a name="使用-compact-精简聊天记录"></a>

<a name="section-183"></a>

### 使用 `/compact` 精简聊天记录

1. 长时间交流后，输入 `/compact`。 
1. 当 Codex 提示是否总结目前的聊天内容时，进行确认。 

预期结果：Codex 用简明摘要替换较早的交互轮次，在保留关键信息的同时释放上下文空间。

<a name="使用-diff-查看更改"></a>

<a name="section-184"></a>

### 使用 `/diff` 查看更改

1. 输入 `/diff` 检查 Git 差异。 
1. 在 CLI 中滚动查看输出，检查修改和新增文件。 

预期结果：Codex 显示已暂存的更改、尚未暂存的更改，以及 Git 尚未跟踪的文件，供您决定保留哪些内容。

<a name="使用-mention-指定文件"></a>

<a name="section-185"></a>

### 使用 `/mention` 指定文件

1. 输入 `/mention` 并在其后附上路径，例如 `/mention src/lib/api.ts`。 
1. 在弹出菜单中选择匹配的结果。 

预期结果：Codex 将文件加入聊天，供后续轮次直接引用。

<a name="使用-new-开始新聊天"></a>

<a name="section-186"></a>

### 使用 `/new` 开始新聊天

1. 输入 `/new` 并按 Enter。 
1. 如果 Codex 提示选择检出位置，请选择当前目录或新工作树。 

预期结果：Codex 在同一 CLI 会话中开始新聊天，方便您直接在终端中切换聊天。

要在创建新聊天时为其命名，请运行 `/new bug bash`。

与 `/clear` 不同，`/new` 不会先清空当前终端视图。

<a name="使用-rename-重命名当前聊天"></a>

<a name="section-187"></a>

### 使用 `/rename` 重命名当前聊天

1. 输入 `/rename <name>`，或输入 `/rename` 打开命名提示框。 
1. 输入一个简短且便于日后查找的聊天名称。 

预期结果：Codex 更新已保存的聊天名称，聊天记录保持不变。

<a name="使用-resume-恢复已保存的聊天"></a>

<a name="section-188"></a>

### 使用 `/resume` 恢复已保存的聊天

1. 输入 `/resume` 并按 Enter。 
1. 在选择器中选择搜索范围。`Cwd` 显示当前目录中的聊天。如果 `Repo` 可用，其搜索范围还包括关联的本地工作树中的对应目录。`All` 可跨目录搜索。 
1. 选择要恢复的聊天。 

预期结果：Codex 重新加载所选聊天的记录，您可以从上次结束的地方继续，原始记录会完整保留。

在选择器中按 Ctrl+ T  可预览所选聊天。点击预览中的线程链接，可阅读该链接指向的聊天记录。在已打开的聊天中点击线程链接，则会切换到该链接指向的聊天。

<a name="使用-fork-从当前聊天派生新聊天"></a>

<a name="section-189"></a>

### 使用 `/fork` 从当前聊天派生新聊天

1. 输入 `/fork` 并按 Enter。 
1. 如果 Codex 提示选择检出位置，请选择当前目录或新工作树。 

预期结果：Codex 将当前聊天复制为具有新 ID 的聊天，原聊天记录保持不变，方便您并行探索其他方案。

如果要从已保存的其他会话派生新聊天，请在终端中运行 `codex fork` 打开会话选择器。

<a name="使用-app-在桌面应用中继续聊天"></a>

<a name="section-190"></a>

### 使用 `/app` 在桌面应用中继续聊天

在 macOS 和 Windows 上，输入 `/app` 可在 ChatGPT 桌面应用中打开当前会话。如果应用尚未安装或未运行，Codex 会显示错误并提示您安装或启动应用。

预期结果：桌面应用打开同一个已保存的聊天，您可以在其中继续工作。

<a name="使用-side-开始旁支聊天"></a>

<a name="section-191"></a>

### 使用 `/side` 开始旁支聊天

主聊天继续运行时，您可以使用 `/side` 在单独的聊天中追问。

1. 输入 `/side` 打开旁支聊天。 
1. 您也可以在命令后直接输入提示词，例如 `/side 检查这个计划是否存在明显风险`。 
1. 讨论完该问题后，返回父聊天。 

预期结果：Codex 打开旁支聊天，其记录与父聊天的记录相互独立。在旁支模式下，TUI 会继续显示父聊天的状态，方便您查看主聊天是否仍在运行。

旁支聊天默认为临时聊天。在本地全屏会话中，如果已启用 `features.tui_workspace` 且有已保存的历史记录，`/side` 会重新打开已有的旁支聊天，`/side <prompt>` 则会开始新的旁支聊天。重启 Codex 后，您可以从侧边栏重新打开已保存的旁支聊天。

在旁支聊天中或处于审查模式时，`/side` 不可用。

<a name="生成-agentsmd-的命令-init"></a>

<a name="section-192"></a>

### 生成 `AGENTS.md` 的命令 `/init`

1. 在希望 Codex 查找长期指令的目录中运行 `/init`。 
1. 检查生成的 `AGENTS.md`，然后根据代码仓库的约定进行编辑。 

预期结果：Codex 创建 `AGENTS.md` 模板，您可以完善并提交该文件，供后续会话使用。

<a name="使用-review-请求审查工作树"></a>

<a name="section-193"></a>

### 使用 `/review` 请求审查工作树

1. 输入 `/review`。 
1. 如果想检查具体的文件更改，请接着运行 `/diff`。 

预期结果：Codex 汇总在工作树中发现的问题，重点关注行为变化和缺失的测试。默认使用当前会话的模型，除非您通过 `review_model` 在 `config.toml` 中指定其他模型。

<a name="使用-mcp-列出-mcp-工具"></a>

<a name="section-194"></a>

### 使用 `/mcp` 列出 MCP 工具

1. 输入 `/mcp`。 
1. 查看列表，确认哪些 MCP 服务器和工具可用。 

预期结果：您可以看到已配置且 Codex 在本次会话中可调用的模型上下文协议（MCP）工具。

使用 `/mcp verbose` 可查看详细的服务器诊断信息。使用 `/mcp login <name>` 可从当前会话登录已配置的 MCP 服务器。

<a name="使用-apps-浏览应用"></a>

<a name="section-195"></a>

### 使用 `/apps` 浏览应用

1. 输入 `/apps`。 
1. 从列表中选择应用。 

预期结果：Codex 将应用引用以 `$app-slug` 的形式插入编辑器，您随即就可以让 Codex 使用该应用。

<a name="使用-plugins-浏览插件"></a>

<a name="section-196"></a>

### 使用 `/plugins` 浏览插件

1. 输入 `/plugins`。 
1. 选择市场标签页，再选择插件以查看其功能或可用操作。 

预期结果：Codex 打开插件浏览器，您可以查看已安装的插件、当前配置允许发现的插件，以及已安装插件的状态。选中已安装的插件后，按 Space 可启用或禁用该插件。

<a name="使用-hooks-查看和管理生命周期钩子"></a>

<a name="section-197"></a>

### 使用 `/hooks` 查看和管理生命周期钩子

1. 输入 `/hooks`。 
1. 选择钩子事件，查看与之匹配的处理程序。 
1. 根据需要将非托管钩子标记为可信、禁用或重新启用。 

预期结果：Codex 打开钩子浏览器，供您查看已配置的生命周期钩子。托管钩子会标记为托管，无法在用户钩子浏览器中禁用。

<a name="使用-agents-管理聊天"></a>

<a name="section-198"></a>

### 使用 `/agents` 管理聊天

1. 输入 `/agents` 并按 Enter，或在终端中运行 `codex agents`。 
1. 要查找较早的聊天，请按 F3 或  / ，然后输入聊天名称、提示词预览或工作目录中的一部分。搜索不区分大小写。 
1. 选择要打开的聊天。 

在任务列表中，按 Shift+ ↓  可跳到下一组的第一个任务，按 Shift+ ↑  可跳到上一组的第一个任务。

在 macOS 和 Linux 上，使用 ChatGPT 登录且符合条件的本地会话可以使用实验性的云端连接。启用 `features.tui_multi_backend`，然后在发送第一条提示词之前，使用新聊天编辑器中显示的主机切换快捷键，从本地切换到云端。在云端聊天中，您可以发送图片、为下一轮交互选择模型和推理强度，以及归档或恢复聊天。

<a name="使用-subagents-切换智能体线程"></a>

<a name="section-199"></a>

### 使用 `/subagents` 切换智能体线程

1. 输入 `/subagents` 并按 Enter。 
1. 在选择器中选择所需线程。 

预期结果：Codex 切换活跃线程，方便您查看或继续该智能体的工作。

<a name="使用-feedback-发送反馈"></a>

<a name="section-200"></a>

### 使用 `/feedback` 发送反馈

1. 输入 `/feedback` 并按 Enter。 
1. 选择反馈类别，并决定是否附上日志。 
1. 在反馈编辑器中按 Enter 提交反馈。如果使用本地连接，也可以按 Ctrl+ S  将诊断信息保存为 ZIP 文件。 

Codex 会显示 ZIP 文件的路径。即使您的设置禁止上传，仍可保存该文件。

<a name="使用-logout-退出账户"></a>

<a name="section-201"></a>

### 使用 `/logout` 退出账户

1. 输入 `/logout` 并按 Enter。 

预期结果：Codex 清除当前用户会话的本地凭据。

<a name="使用-quit-或-exit-退出-cli"></a>

<a name="section-202"></a>

### 使用 `/quit` 或 `/exit` 退出 CLI

1. 输入 `/quit`（或 `/exit`）并按 Enter。 

预期结果：Codex 立即退出。请先保存或提交所有重要工作。

 Codex IDE extension  

使用以下命令可从 VS Code 命令面板控制 Codex。您也可以为这些命令绑定快捷键。

<a name="绑定快捷键"></a>

<a name="section-203"></a>

## 绑定快捷键

按以下步骤为 Codex 命令设置或更改快捷键。

1. 打开命令面板（macOS 上按 Cmd+Shift+P，Windows/Linux 上按 Ctrl+Shift+P）。 
1. 运行首选项：打开键盘快捷方式。 
1. 搜索 `Codex` 或命令 ID（例如 `chatgpt.newChat`）。 
1. 选择铅笔图标，然后输入所需的快捷键。 

<a name="扩展程序命令"></a>

<a name="section-204"></a>

## 扩展程序命令

| 命令 | 默认快捷键 | 说明 |
| --- | --- | --- |
| `chatgpt.addToThread` | - | 将选中的文本作为上下文添加到当前聊天 |
| `chatgpt.addFileToThread` | - | 将整个文件作为上下文添加到当前聊天 |
| `chatgpt.newChat` | macOS：`Cmd+N` Windows/Linux：`Ctrl+N` | 创建新聊天 |
| `chatgpt.newCodexPanel` | - | 创建新的 Codex 面板 |
| `chatgpt.openCommandMenu` | - | 打开 Codex 命令菜单 |
| `chatgpt.openSidebar` | - | 打开 Codex 侧边栏面板 |

通过斜杠命令，您可以直接在编辑器中控制 Codex，例如查看状态、在本地模式和云端模式之间切换，或发送反馈。

<a name="使用斜杠命令"></a>

<a name="section-205"></a>

## 使用斜杠命令

1. 在 Codex 编辑器中输入 `/`。 
1. 从列表中选择命令，或继续输入以筛选命令（例如 `/status`）。 
1. 按 Enter。 

<a name="可用的斜杠命令"></a>

<a name="section-206"></a>

## 可用的斜杠命令

| 斜杠命令 | 说明 |
| --- | --- |
| `/approve` | 在自动审查已启用时，批准重试一次最近被自动审查拒绝的操作。 |
| `/cloud` | 在云端执行可用时，在云端运行聊天。 |
| `/cloud-environment` | 选择聊天使用的云端环境。 |
| `/compact` | 压缩当前聊天的上下文。 |
| `/fast` | 在模型目录提供快速服务层级时，开启或关闭该层级。 |
| `/feedback` | 打开反馈对话框以提交反馈，可选择附上日志。 |
| `/fork` | 将本地聊天复制为新的本地聊天。 |
| `/goal` | 设定持续有效的目标，让 Codex 朝该目标工作。 |
| `/ide-context` | 开启或关闭自动添加 IDE 上下文的功能。 |
| `/init` | 为当前项目生成 `AGENTS.md` 模板。 |
| `/local` | 在本地工作空间中运行聊天。 |
| `/mcp` | 打开 MCP 状态界面以查看已连接的服务器。 |
| `/memories` | 在记忆功能可用时，配置聊天是否可以使用或生成记忆。 |
| `/model` | 选择当前聊天使用的模型。 |
| `/plan` | 开启或关闭计划模式，以便规划多步骤任务。 |
| `/project` | 为新聊天选择项目。 |
| `/reasoning` | 选择当前聊天的推理强度。 |
| `/review` | 启动代码审查模式，以审查未提交的更改或与基准分支进行比较。 |
| `/side` | 开始临时的旁支聊天，无需中断主聊天。 |
| `/status` | 显示聊天 ID、上下文用量和速率限制。 |
| `/worktree` | 在新的 Git 工作树中运行聊天。 |

---

[全书目录](../CATALOG.md) · [上一章 · Fast 与 Ultrafast 模式](agent-configuration/speed.md) · [下一章 · 自定义 CLI](cli-customization.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/developer-commands?surface=cli)
