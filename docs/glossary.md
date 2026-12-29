# 术语表

[全书目录](../CATALOG.md) · [上一章 · 价格](pricing.md) · [下一章 · 功能成熟度](feature-maturity.md)

您可以在此快速查阅 Codex 应用、CLI、IDE 扩展程序、云端、SDK 及相关集成中使用的术语。

| Term | Definition | Applies to |
| --- | --- | --- |
| [AGENTS.md](agent-configuration/agents-md.md) | 代码仓库级或用户级的指导文件，为 Codex 提供持续生效的指令。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [API 密钥登录](auth.md#sign-in-with-an-api-key) | 使用 OpenAI API 密钥进行身份验证。 | 桌面应用、CLI、IDE 扩展程序 |
| [ChatGPT 工作](use-chatgpt-for-work.md) | 在分析文件或创建演示文稿等任务中，您可能仍会看到这一名称。如果“聊天”和“工作”分别显示，请选择“工作”。否则，直接在同一聊天中向 ChatGPT 提出请求即可。 | 桌面应用、Web、移动端 |
| [ChatGPT 桌面应用](app.md) | 集成 ChatGPT 和 Codex 的桌面应用，提供项目、文件预览、计划任务和开发者工具等功能。 | 桌面端 |
| [ChatGPT 登录](auth.md#sign-in-with-chatgpt) | 使用 ChatGPT 账户和工作空间权限进行身份验证。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [Codex](_home.md) | OpenAI 用于完成软件开发任务的编码智能体。 | 桌面应用、CLI、IDE 扩展程序、Web、云端、SDK |
| [Codex app-server](app-server.md) | 本地 JSON-RPC 服务器，用于在自定义客户端中集成 Codex 的线程、轮次、审批、历史记录和流式事件。 | 桌面应用、IDE 扩展程序、SDK |
| [Codex CLI](codex/cli.md) | 支持交互式运行 Codex 或通过脚本运行 Codex 的终端客户端。 | 终端 |
| [codex exec](non-interactive-mode.md) | 用于从脚本或 CI 以非交互方式运行 Codex 的 CLI 命令。 | CLI |
| [Codex IDE 扩展程序](codex/ide.md) | 让您可以在 VS Code、JetBrains IDE、Cursor 和 Windsurf 等 IDE 中使用 Codex 的编辑器集成。 | IDE |
| [Codex SDK](codex-sdk.md) | 用于构建基于 Codex 的工作流或集成的编程接口。 | SDK |
| [Codex 云端](cloud.md) | 在云端运行的编码任务，每项任务都有自己的工作空间、代码仓库和工具。 | 桌面应用、IDE 扩展程序、Web |
| [Codex 托管的工作树](environments/git-worktrees.md#codex-managed-worktrees) | Codex 为一次聊天创建并管理的临时工作树。 | 桌面应用 |
| [config.toml](config-file/config-reference.md#section-6) | Codex 的本地配置文件。 | 桌面应用、CLI、IDE 扩展程序 |
| [Git 工作树](environments/git-worktrees.md#whats-a-worktree) | 从同一代码仓库额外检出的一份工作副本，可用于在不同分支上并行工作。 | 桌面应用、Git |
| [MCP](extend/mcp.md) | 模型上下文协议，一种将 Codex 连接到外部工具和上下文的标准。 | 桌面应用、CLI、IDE 扩展程序 |
| [MCP 工具](extend/mcp.md#supported-mcp-features) | MCP 服务器提供的操作，Codex 可在执行任务时调用。 | 桌面应用、CLI、IDE 扩展程序 |
| [MCP 服务器](extend/mcp.md#supported-mcp-features) | 通过 MCP 提供外部工具或上下文的服务。 | 桌面应用、CLI、IDE 扩展程序 |
| [MCP 资源](extend/mcp.md#supported-mcp-features) | MCP 服务器提供的可读上下文，供 Codex 查看。 | 桌面应用、CLI、IDE 扩展程序 |
| [MDM](enterprise/managed-configuration.md#macos-managed-preferences-mdm) | 移动设备管理工具，用于分发设备配置描述文件和托管的 Codex 设置。 | 企业版 |
| [Pull request 审查](code-review.md#app-pull-request-reviews) | Codex 对 pull request 中的变更或反馈进行的审查。 | 桌面应用、CLI、GitHub |
| [RBAC](enterprise/roles-and-workspace-permissions.md) | 基于角色的访问控制，用于管理工作空间权限。 | 企业版 |
| [requirements.toml](config-file/config-reference.md#section-7) | 管理员用于对托管的 Codex 环境强制实施配置要求的文件。 | 企业版 |
| [STDIO MCP 服务器](extend/mcp.md#stdio-servers) | 使用已配置的命令和参数作为本地进程启动的 MCP 服务器。 | CLI、IDE 扩展程序 |
| [上下文](prompting.md#context) | Codex 执行任务时可使用的信息，例如文件、先前的消息、工具输出和指令。 | 桌面应用、CLI、IDE 扩展程序、云端、SDK |
| [上下文窗口](https://developers.openai.com/zh-Hans/api/docs/guides/conversation-state#managing-the-context-window) | 模型一次能够处理的最大信息量。 | 桌面应用、CLI、IDE 扩展程序、云端、SDK |
| [临时会话](non-interactive-mode.md#basic-usage) | 结束后不保存会话状态的非交互式运行。 | CLI |
| [云端环境](environments/cloud-environments.md) | 供 Codex 云端任务重复使用的代码仓库、依赖项、工具和访问设置。 | 云端 |
| [云端聊天](environments/cloud-environments.md#how-codex-cloud-tasks-run) | 在云端环境中远程运行的 Codex 聊天。 | 云端 |
| [交接](environments/git-worktrees.md#working-between-local-and-worktree) | 在本地模式和工作树模式之间转移聊天及其相关工作。 | 桌面应用 |
| [任务](projects.md) | ChatGPT 或 Codex 要实现的明确目标，例如修复缺陷、创建文档或研究某个主题。 | 桌面应用、Web、移动端、CLI、IDE 扩展程序、云端 |
| [分析仪表板](enterprise/workspace-analytics.md) | 管理员可在此查看 ChatGPT 工作空间的使用情况和 Codex 专项报告。 | 企业版 |
| [初始化脚本](environments/local-environment.md#setup-scripts) | 在智能体启动前运行的脚本，用于安装依赖项或准备工具。 | 桌面应用工作树 |
| [前缀规则](agent-configuration/rules.md#understand-the-rules-language) | 按前缀匹配命令的规则，用于允许执行、提示用户确认或禁止执行匹配的命令。 | 桌面应用、CLI、IDE 扩展程序、企业版 |
| [压缩](prompting.md#context) | 将较早的上下文概括成摘要，让耗时较长的任务能够继续进行。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [发现结果](automations.md#managing-tasks) | 计划任务发现的值得关注的结果或问题。 | 桌面应用 |
| [只读模式](sandboxing.md) | 在此模式下，Codex 可以查看文件，但必须获得批准才能修改文件。 | 桌面应用、CLI、IDE 扩展程序 |
| [可写根目录](agent-approvals-security.md#protected-paths-in-writable-roots) | 允许 Codex 修改的目录。 | 桌面应用、CLI、IDE 扩展程序 |
| [合规 API](enterprise/compliance-api.md) | 用于导出受支持的 ChatGPT 工作空间记录和审计元数据的 API。 | 企业版 |
| [域名允许列表](environments/cloud-environments.md#connect-to-services) | Codex 云端环境的网络策略允许访问的域名集合。 | 云端 |
| [子智能体](agent-configuration/subagents.md) | 为完成任务的一部分而创建的专用子智能体。 | 桌面应用、CLI |
| [子智能体工作流](agent-configuration/subagents.md#core-terms) | Codex 将工作分派给多个智能体，让它们并行执行，再汇总结果的工作流。 | 桌面应用、CLI |
| [完全访问权限](sandboxing.md#configure-defaults) | Codex 运行时不受常规沙盒限制的模式。 | 桌面应用、CLI、IDE 扩展程序 |
| [实时网页搜索](config-file/config-basic.md#web-search-mode) | 实时搜索网页以获取最新信息。 | 桌面应用、CLI、IDE 扩展程序 |
| [审批策略](agent-approvals-security.md#sandbox-and-approvals) | 规定 Codex 在哪些情况下必须先请求审批才能执行操作。 | 桌面应用、CLI、IDE 扩展程序 |
| [审批请求](agent-approvals-security.md#automatic-approval-reviews) | Codex 为执行受限操作而发出的许可请求。 | 桌面应用、CLI、IDE 扩展程序 |
| [审批请求自动审查](agent-approvals-security.md#automatic-approval-reviews) | 在继续处理符合条件的审批请求之前，由模型对请求进行审查。 | 桌面应用、CLI、IDE 扩展程序 |
| [审查窗格](code-review.md) | 桌面应用中用于查看差异、评论和 Git 变更的视图。 | 桌面应用 |
| [对话](projects.md#start-a-chat) | 用户在一次聊天中与 ChatGPT 或 Codex 持续交换消息、共享上下文的过程。 | 桌面应用、Web、移动端、CLI、IDE 扩展程序、云端 |
| [工作树](environments/git-worktrees.md) | Codex 使用单独的 Git 工作树隔离变更的模式。 | 桌面应用 |
| [差异](code-review.md#app-what-changes-it-shows) | 一组 Git 文件变更，可供查看、评论、暂存或还原。 | 桌面应用、Git、审查 |
| [差异块](code-review.md#app-staging-and-reverting-files) | 差异中的一个连续片段，可以单独暂存、取消暂存或还原。 | 桌面应用、Git、审查 |
| [已连接的主机](remote-connections.md#what-comes-from-the-connected-host) | 为通过远程连接打开的 ChatGPT 或 Codex 聊天提供文件、工具和 shell 访问权限的计算机或开发环境。 | 桌面应用、移动端 |
| [应用（配置）](plugins.md) | Codex 配置和 app-server 中以 `apps` 为名存储连接器设置的字段。 | 桌面应用、CLI、IDE 扩展程序 |
| [心跳任务](automations.md#schedule-a-task-inside-a-chat) | 让 ChatGPT 定期返回同一聊天的计划任务。 | 桌面应用 |
| [快速模式](agent-configuration/speed.md#fast-mode) | 让支持此模式的模型更快响应、同时消耗更多额度的速度设置。 | CLI、IDE 扩展程序 |
| [托管配置](enterprise/managed-configuration.md) | 由组织统一管理的 Codex 默认设置和限制。 | 企业版 |
| [技能](build-skills.md) | 可复用的工作流包，包含指令，还可包含脚本或参考资料。 | 桌面应用、Web、CLI、IDE 扩展程序 |
| [技能调用](build-skills.md#how-codex-uses-skills) | 显式或隐式地启用一项技能。 | 桌面应用、Web、CLI、IDE 扩展程序 |
| [推理强度](config-file/config-basic.md#reasoning-effort) | 控制模型使用多少推理预算的设置。 | 桌面应用、CLI、IDE 扩展程序、SDK |
| [提示词](prompting.md) | 发送给 ChatGPT 或 Codex 的问题、指令或目标。 | 桌面应用、CLI、IDE 扩展程序、云端、SDK |
| [插件](plugins.md) | 可安装的功能包，可包含技能、连接器和工具等，通过 ChatGPT 和 Codex 共用的目录分发。 | 桌面应用、Web、CLI |
| [插件清单](https://developers.openai.com/zh-Hans/plugins/build/plugins#plugin-structure) | 用于标识插件的元数据文件，指向插件随附的技能、连接器映射、MCP 服务器、钩子和元数据。 | 插件开发 |
| [操作](agent-approvals-security.md) | 用户、ChatGPT 或 Codex 执行的动作，例如编辑文件、运行命令或使用已连接的服务。 | 桌面应用、Web、移动端、CLI、IDE 扩展程序、云端 |
| [文件系统权限](permissions.md#filesystem-permissions) | 权限配置中用于允许或禁止读写指定路径的规则。 | 桌面应用、CLI、IDE 扩展程序 |
| [斜杠命令](developer-commands--cli.md) | 输入时以斜杠开头的命令，用于控制或查看 Codex CLI 会话。 | CLI |
| [智能体](_home.md) | 根据上下文进行推理、使用工具并完成任务的 Codex 智能体。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [智能快照](appshots.md) | 发送到 ChatGPT 或 Codex 聊天的快照，显示当前位于最前方的应用窗口。 | 桌面应用 |
| [本地](environments/git-worktrees.md#working-between-local-and-worktree) | Codex 在用户计算机上执行任务的模式。 | 桌面应用、CLI、IDE 扩展程序 |
| [本地聊天](environments/modes.md) | 在用户设备上运行的 ChatGPT 或 Codex 聊天。 | 桌面应用、CLI、IDE 扩展程序 |
| [权限配置](permissions.md#define-and-select-a-profile) | 具有名称的最小权限策略，结合文件系统规则和网络规则，限制本地命令执行时的权限。 | 桌面应用、CLI、IDE 扩展程序 |
| [模型](models.md) | Codex 用来进行推理和调用工具的 AI 模型。 | 桌面应用、CLI、IDE 扩展程序、云端、SDK |
| [沙盒](sandboxing.md) | 强制限制 Codex 命令可访问或修改哪些内容的安全边界。 | 桌面应用、CLI、IDE 扩展程序 |
| [沙盒模式](config-file/config-basic.md#sandbox-level) | 规定 Codex 在文件系统和网络访问方面所受限制的配置。 | 桌面应用、CLI、IDE 扩展程序 |
| [沙盒预设](codex-sdk.md#sandbox-presets) | SDK 中用于指定常用沙盒策略的简写，例如 read-only（只读）、workspace-write（工作空间可写）或完全访问权限。 | SDK |
| [派生线程](app-server.md#start-or-resume-a-thread) | 从现有线程已保存的历史记录中派生出的新线程。 | App-server、SDK |
| [流式 HTTP MCP 服务器](extend/mcp.md#streamable-http-servers) | 通过 HTTP 访问的 MCP 服务器，可选择使用持有者令牌或 OAuth 进行身份验证。 | CLI、IDE 扩展程序 |
| [浏览器中的计算机使用](browser.md#app-computer-use-in-the-browser) | 让 ChatGPT 能够直接操作内置浏览器的功能。 | 桌面应用 |
| [渐进式披露](build-skills.md) | 仅在需要时加载技能详情，以节省上下文空间。 | 桌面应用、Web、CLI、IDE 扩展程序 |
| [独立任务](projects.md) | 未归入任何项目的 Codex 任务。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [独立的计划任务](automations.md) | 每次运行都会新建聊天，并在分流视图中报告发现结果的计划任务。 | 桌面应用、Web |
| [环境（本地）](environments/local-environment.md) | 指定 Codex 如何为项目设置工作树的桌面应用配置。 | 桌面应用、工作树 |
| [环境变量](environments/cloud-environments.md#environment-variables-and-secrets) | 任务执行期间可用的运行时配置值。 | 云端、CLI、IDE 扩展程序 |
| [禁止读取规则](permissions.md#deny-reads-with-exact-paths-or-globs) | 文件系统权限规则，可阻止 Codex 读取指定的敏感路径或与 glob 模式匹配的路径。 | 桌面应用、CLI、IDE 扩展程序、企业版 |
| [线程](app-server.md#threads) | Codex app-server API 中的对象，包含轮次和已保存的对话历史记录。 | App-server、SDK |
| [网络密钥](environments/cloud-environments.md#environment-variables-and-secrets) | 用于特定 HTTPS 服务的凭据。程序收到的是占位符。在环境设置和任务执行期间，代理仅在请求发往允许的目标时才将占位符替换为实际凭据。 | Codex 云端 |
| [网络策略](agent-approvals-security.md#network-policy) | 按域名允许或拒绝访问的规则，用于限制沙盒中的出站网络流量。 | 桌面应用、CLI、IDE 扩展程序 |
| [网络访问权限](agent-approvals-security.md#network-access) | 允许命令或环境访问互联网的权限。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [网页搜索缓存](config-file/config-basic.md#web-search-mode) | 已预先建立索引的搜索结果，Codex 无需实时浏览网页即可使用。 | 桌面应用、CLI、IDE 扩展程序 |
| [聊天](projects.md#start-a-chat) | 用于与 ChatGPT 或 Codex 互发消息的空间，会保存共享上下文、结果和操作。 | 桌面应用、Web、移动端、CLI、IDE 扩展程序、云端 |
| [聊天中的计划任务](automations.md#schedule-a-task-inside-a-chat) | 使用现有聊天的上下文，并将每次运行的结果返回到该聊天的计划任务。 | 桌面应用、Web |
| [自定义智能体](agent-configuration/subagents.md#custom-agents) | 由用户定义的智能体角色，具有自己的指令和设置。 | 桌面应用、CLI |
| [行内评论](code-review.md#app-inline-comments-for-feedback) | 附在差异中某一行上的反馈。 | 桌面应用 |
| [规则](agent-configuration/rules.md) | 针对命令前缀或权限例外制定的策略，可允许、要求确认或拒绝相应操作。 | 桌面应用、CLI、IDE 扩展程序 |
| [计划](https://learn.chatgpt.com/zh-Hans/guides/best-practices#plan-first-for-difficult-tasks) | Codex 为完成任务而提出或跟踪的一系列步骤。 | 桌面应用、CLI、IDE 扩展程序、云端 |
| [计划任务](automations.md) | 由 ChatGPT 在未来某个时间或按固定周期执行的提示词。每项任务都有自己的设置和运行记录。 | 桌面应用、Web |
| [计划任务运行](automations.md#managing-tasks) | 计划任务的一次执行，包括本次运行的状态，以及运行期间发现的任何重要结果或问题。 | 桌面应用、Web |
| [计算机使用](computer-use.md) | 让 ChatGPT 能够通过用户界面操作其他应用的桌面功能。 | 桌面应用 |
| [计算机历史记录](customization/computer-history.md) | 一项需要用户主动启用的 macOS 功能，可根据用户在获准访问的应用和网站中的交互事件生成记忆和时间线。 | 桌面应用 |
| [记忆](customization/memories.md) | 存储在本地、可供 Codex 跨会话复用的上下文。 | 桌面应用、CLI、IDE 扩展程序 |
| [身份验证缓存](auth.md#login-caching) | 保存在本地、可供 Codex 重复使用的登录凭据。 | 桌面应用、CLI、IDE 扩展程序 |
| [轮次](app-server.md#core-primitives) | 聊天中的一次交互，通常包括用户的提示词以及智能体的回复和操作。 | 桌面应用、CLI、IDE 扩展程序、云端、SDK |
| [输出模式](non-interactive-mode.md#create-structured-outputs-with-a-schema) | 传递给 `codex exec` 的 JSON Schema，用于约束最终回复的结构。 | CLI |
| [运行计划](automations.md) | 指定计划任务何时运行的规则。 | 桌面应用 |
| [远程连接](remote-connections.md) | 让您可以通过已连接的主机访问另一台设备上的 ChatGPT 或 Codex 聊天的连接方式。 | 桌面应用、移动端 |
| [连接器](plugins.md) | 让 ChatGPT 或 Codex 能够访问外部服务的数据并调用其操作的插件组件。 | 桌面应用、Web |
| [配置预设](config-file/config-advanced.md#profiles) | 具有名称的 Codex 配置预设。 | CLI、IDE 扩展程序 |
| [钩子](hooks.md) | 当 Codex 事件符合条件时运行的生命周期处理程序。例如，使用工具、请求权限或结束一个轮次时都可以触发钩子。 | 桌面应用、CLI、IDE 扩展程序 |
| [钩子事件](hooks.md#config-shape) | 生命周期中可以触发已配置的钩子处理程序的节点。 | 桌面应用、CLI、IDE 扩展程序 |
| [非交互模式](non-interactive-mode.md) | 用于从脚本或 CI 运行 Codex 的 CLI 模式。 | CLI |
| [项目](projects.md) | 一组相关聊天和共享资料来源，也可以是用于处理文件的本地文件夹。 | 桌面应用 |

Term[AGENTS.md](agent-configuration/agents-md.md)Definition代码仓库级或用户级的指导文件，为 Codex 提供持续生效的指令。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[API 密钥登录](auth.md#sign-in-with-an-api-key)Definition使用 OpenAI API 密钥进行身份验证。Applies to桌面应用、CLI、IDE 扩展程序Term[ChatGPT 工作](use-chatgpt-for-work.md)Definition在分析文件或创建演示文稿等任务中，您可能仍会看到这一名称。如果“聊天”和“工作”分别显示，请选择“工作”。否则，直接在同一聊天中向 ChatGPT 提出请求即可。Applies to桌面应用、Web、移动端Term[ChatGPT 桌面应用](app.md)Definition集成 ChatGPT 和 Codex 的桌面应用，提供项目、文件预览、计划任务和开发者工具等功能。Applies to桌面端Term[ChatGPT 登录](auth.md#sign-in-with-chatgpt)Definition使用 ChatGPT 账户和工作空间权限进行身份验证。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[Codex](_home.md)DefinitionOpenAI 用于完成软件开发任务的编码智能体。Applies to桌面应用、CLI、IDE 扩展程序、Web、云端、SDKTerm[Codex app-server](app-server.md)Definition本地 JSON-RPC 服务器，用于在自定义客户端中集成 Codex 的线程、轮次、审批、历史记录和流式事件。Applies to桌面应用、IDE 扩展程序、SDKTerm[Codex CLI](codex/cli.md)Definition支持交互式运行 Codex 或通过脚本运行 Codex 的终端客户端。Applies to终端Term[codex exec](non-interactive-mode.md)Definition用于从脚本或 CI 以非交互方式运行 Codex 的 CLI 命令。Applies toCLITerm[Codex IDE 扩展程序](codex/ide.md)Definition让您可以在 VS Code、JetBrains IDE、Cursor 和 Windsurf 等 IDE 中使用 Codex 的编辑器集成。Applies toIDETerm[Codex SDK](codex-sdk.md)Definition用于构建基于 Codex 的工作流或集成的编程接口。Applies toSDKTerm[Codex 云端](cloud.md)Definition在云端运行的编码任务，每项任务都有自己的工作空间、代码仓库和工具。Applies to桌面应用、IDE 扩展程序、WebTerm[Codex 托管的工作树](environments/git-worktrees.md#codex-managed-worktrees)DefinitionCodex 为一次聊天创建并管理的临时工作树。Applies to桌面应用Term[config.toml](config-file/config-reference.md#section-6)DefinitionCodex 的本地配置文件。Applies to桌面应用、CLI、IDE 扩展程序Term[Git 工作树](environments/git-worktrees.md#whats-a-worktree)Definition从同一代码仓库额外检出的一份工作副本，可用于在不同分支上并行工作。Applies to桌面应用、GitTerm[MCP](extend/mcp.md)Definition模型上下文协议，一种将 Codex 连接到外部工具和上下文的标准。Applies to桌面应用、CLI、IDE 扩展程序Term[MCP 工具](extend/mcp.md#supported-mcp-features)DefinitionMCP 服务器提供的操作，Codex 可在执行任务时调用。Applies to桌面应用、CLI、IDE 扩展程序Term[MCP 服务器](extend/mcp.md#supported-mcp-features)Definition通过 MCP 提供外部工具或上下文的服务。Applies to桌面应用、CLI、IDE 扩展程序Term[MCP 资源](extend/mcp.md#supported-mcp-features)DefinitionMCP 服务器提供的可读上下文，供 Codex 查看。Applies to桌面应用、CLI、IDE 扩展程序Term[MDM](enterprise/managed-configuration.md#macos-managed-preferences-mdm)Definition移动设备管理工具，用于分发设备配置描述文件和托管的 Codex 设置。Applies to企业版Term[Pull request 审查](code-review.md#app-pull-request-reviews)DefinitionCodex 对 pull request 中的变更或反馈进行的审查。Applies to桌面应用、CLI、GitHubTerm[RBAC](enterprise/roles-and-workspace-permissions.md)Definition基于角色的访问控制，用于管理工作空间权限。Applies to企业版Term[requirements.toml](config-file/config-reference.md#section-7)Definition管理员用于对托管的 Codex 环境强制实施配置要求的文件。Applies to企业版Term[STDIO MCP 服务器](extend/mcp.md#stdio-servers)Definition使用已配置的命令和参数作为本地进程启动的 MCP 服务器。Applies toCLI、IDE 扩展程序Term[上下文](prompting.md#context)DefinitionCodex 执行任务时可使用的信息，例如文件、先前的消息、工具输出和指令。Applies to桌面应用、CLI、IDE 扩展程序、云端、SDKTerm[上下文窗口](https://developers.openai.com/zh-Hans/api/docs/guides/conversation-state#managing-the-context-window)Definition模型一次能够处理的最大信息量。Applies to桌面应用、CLI、IDE 扩展程序、云端、SDKTerm[临时会话](non-interactive-mode.md#basic-usage)Definition结束后不保存会话状态的非交互式运行。Applies toCLITerm[云端环境](environments/cloud-environments.md)Definition供 Codex 云端任务重复使用的代码仓库、依赖项、工具和访问设置。Applies to云端Term[云端聊天](environments/cloud-environments.md#how-codex-cloud-tasks-run)Definition在云端环境中远程运行的 Codex 聊天。Applies to云端Term[交接](environments/git-worktrees.md#working-between-local-and-worktree)Definition在本地模式和工作树模式之间转移聊天及其相关工作。Applies to桌面应用Term[任务](projects.md)DefinitionChatGPT 或 Codex 要实现的明确目标，例如修复缺陷、创建文档或研究某个主题。Applies to桌面应用、Web、移动端、CLI、IDE 扩展程序、云端Term[分析仪表板](enterprise/workspace-analytics.md)Definition管理员可在此查看 ChatGPT 工作空间的使用情况和 Codex 专项报告。Applies to企业版Term[初始化脚本](environments/local-environment.md#setup-scripts)Definition在智能体启动前运行的脚本，用于安装依赖项或准备工具。Applies to桌面应用工作树Term[前缀规则](agent-configuration/rules.md#understand-the-rules-language)Definition按前缀匹配命令的规则，用于允许执行、提示用户确认或禁止执行匹配的命令。Applies to桌面应用、CLI、IDE 扩展程序、企业版Term[压缩](prompting.md#context)Definition将较早的上下文概括成摘要，让耗时较长的任务能够继续进行。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[发现结果](automations.md#managing-tasks)Definition计划任务发现的值得关注的结果或问题。Applies to桌面应用Term[只读模式](sandboxing.md)Definition在此模式下，Codex 可以查看文件，但必须获得批准才能修改文件。Applies to桌面应用、CLI、IDE 扩展程序Term[可写根目录](agent-approvals-security.md#protected-paths-in-writable-roots)Definition允许 Codex 修改的目录。Applies to桌面应用、CLI、IDE 扩展程序Term[合规 API](enterprise/compliance-api.md)Definition用于导出受支持的 ChatGPT 工作空间记录和审计元数据的 API。Applies to企业版Term[域名允许列表](environments/cloud-environments.md#connect-to-services)DefinitionCodex 云端环境的网络策略允许访问的域名集合。Applies to云端Term[子智能体](agent-configuration/subagents.md)Definition为完成任务的一部分而创建的专用子智能体。Applies to桌面应用、CLITerm[子智能体工作流](agent-configuration/subagents.md#core-terms)DefinitionCodex 将工作分派给多个智能体，让它们并行执行，再汇总结果的工作流。Applies to桌面应用、CLITerm[完全访问权限](sandboxing.md#configure-defaults)DefinitionCodex 运行时不受常规沙盒限制的模式。Applies to桌面应用、CLI、IDE 扩展程序Term[实时网页搜索](config-file/config-basic.md#web-search-mode)Definition实时搜索网页以获取最新信息。Applies to桌面应用、CLI、IDE 扩展程序Term[审批策略](agent-approvals-security.md#sandbox-and-approvals)Definition规定 Codex 在哪些情况下必须先请求审批才能执行操作。Applies to桌面应用、CLI、IDE 扩展程序Term[审批请求](agent-approvals-security.md#automatic-approval-reviews)DefinitionCodex 为执行受限操作而发出的许可请求。Applies to桌面应用、CLI、IDE 扩展程序Term[审批请求自动审查](agent-approvals-security.md#automatic-approval-reviews)Definition在继续处理符合条件的审批请求之前，由模型对请求进行审查。Applies to桌面应用、CLI、IDE 扩展程序Term[审查窗格](code-review.md)Definition桌面应用中用于查看差异、评论和 Git 变更的视图。Applies to桌面应用Term[对话](projects.md#start-a-chat)Definition用户在一次聊天中与 ChatGPT 或 Codex 持续交换消息、共享上下文的过程。Applies to桌面应用、Web、移动端、CLI、IDE 扩展程序、云端Term[工作树](environments/git-worktrees.md)DefinitionCodex 使用单独的 Git 工作树隔离变更的模式。Applies to桌面应用Term[差异](code-review.md#app-what-changes-it-shows)Definition一组 Git 文件变更，可供查看、评论、暂存或还原。Applies to桌面应用、Git、审查Term[差异块](code-review.md#app-staging-and-reverting-files)Definition差异中的一个连续片段，可以单独暂存、取消暂存或还原。Applies to桌面应用、Git、审查Term[已连接的主机](remote-connections.md#what-comes-from-the-connected-host)Definition为通过远程连接打开的 ChatGPT 或 Codex 聊天提供文件、工具和 shell 访问权限的计算机或开发环境。Applies to桌面应用、移动端Term[应用（配置）](plugins.md)DefinitionCodex 配置和 app-server 中以 `apps` 为名存储连接器设置的字段。Applies to桌面应用、CLI、IDE 扩展程序Term[心跳任务](automations.md#schedule-a-task-inside-a-chat)Definition让 ChatGPT 定期返回同一聊天的计划任务。Applies to桌面应用Term[快速模式](agent-configuration/speed.md#fast-mode)Definition让支持此模式的模型更快响应、同时消耗更多额度的速度设置。Applies toCLI、IDE 扩展程序Term[托管配置](enterprise/managed-configuration.md)Definition由组织统一管理的 Codex 默认设置和限制。Applies to企业版Term[技能](build-skills.md)Definition可复用的工作流包，包含指令，还可包含脚本或参考资料。Applies to桌面应用、Web、CLI、IDE 扩展程序Term[技能调用](build-skills.md#how-codex-uses-skills)Definition显式或隐式地启用一项技能。Applies to桌面应用、Web、CLI、IDE 扩展程序Term[推理强度](config-file/config-basic.md#reasoning-effort)Definition控制模型使用多少推理预算的设置。Applies to桌面应用、CLI、IDE 扩展程序、SDKTerm[提示词](prompting.md)Definition发送给 ChatGPT 或 Codex 的问题、指令或目标。Applies to桌面应用、CLI、IDE 扩展程序、云端、SDKTerm[插件](plugins.md)Definition可安装的功能包，可包含技能、连接器和工具等，通过 ChatGPT 和 Codex 共用的目录分发。Applies to桌面应用、Web、CLITerm[插件清单](https://developers.openai.com/zh-Hans/plugins/build/plugins#plugin-structure)Definition用于标识插件的元数据文件，指向插件随附的技能、连接器映射、MCP 服务器、钩子和元数据。Applies to插件开发Term[操作](agent-approvals-security.md)Definition用户、ChatGPT 或 Codex 执行的动作，例如编辑文件、运行命令或使用已连接的服务。Applies to桌面应用、Web、移动端、CLI、IDE 扩展程序、云端Term[文件系统权限](permissions.md#filesystem-permissions)Definition权限配置中用于允许或禁止读写指定路径的规则。Applies to桌面应用、CLI、IDE 扩展程序Term[斜杠命令](developer-commands--cli.md)Definition输入时以斜杠开头的命令，用于控制或查看 Codex CLI 会话。Applies toCLITerm[智能体](_home.md)Definition根据上下文进行推理、使用工具并完成任务的 Codex 智能体。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[智能快照](appshots.md)Definition发送到 ChatGPT 或 Codex 聊天的快照，显示当前位于最前方的应用窗口。Applies to桌面应用Term[本地](environments/git-worktrees.md#working-between-local-and-worktree)DefinitionCodex 在用户计算机上执行任务的模式。Applies to桌面应用、CLI、IDE 扩展程序Term[本地聊天](environments/modes.md)Definition在用户设备上运行的 ChatGPT 或 Codex 聊天。Applies to桌面应用、CLI、IDE 扩展程序Term[权限配置](permissions.md#define-and-select-a-profile)Definition具有名称的最小权限策略，结合文件系统规则和网络规则，限制本地命令执行时的权限。Applies to桌面应用、CLI、IDE 扩展程序Term[模型](models.md)DefinitionCodex 用来进行推理和调用工具的 AI 模型。Applies to桌面应用、CLI、IDE 扩展程序、云端、SDKTerm[沙盒](sandboxing.md)Definition强制限制 Codex 命令可访问或修改哪些内容的安全边界。Applies to桌面应用、CLI、IDE 扩展程序Term[沙盒模式](config-file/config-basic.md#sandbox-level)Definition规定 Codex 在文件系统和网络访问方面所受限制的配置。Applies to桌面应用、CLI、IDE 扩展程序Term[沙盒预设](codex-sdk.md#sandbox-presets)DefinitionSDK 中用于指定常用沙盒策略的简写，例如 read-only（只读）、workspace-write（工作空间可写）或完全访问权限。Applies toSDKTerm[派生线程](app-server.md#start-or-resume-a-thread)Definition从现有线程已保存的历史记录中派生出的新线程。Applies toApp-server、SDKTerm[流式 HTTP MCP 服务器](extend/mcp.md#streamable-http-servers)Definition通过 HTTP 访问的 MCP 服务器，可选择使用持有者令牌或 OAuth 进行身份验证。Applies toCLI、IDE 扩展程序Term[浏览器中的计算机使用](browser.md#app-computer-use-in-the-browser)Definition让 ChatGPT 能够直接操作内置浏览器的功能。Applies to桌面应用Term[渐进式披露](build-skills.md)Definition仅在需要时加载技能详情，以节省上下文空间。Applies to桌面应用、Web、CLI、IDE 扩展程序Term[独立任务](projects.md)Definition未归入任何项目的 Codex 任务。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[独立的计划任务](automations.md)Definition每次运行都会新建聊天，并在分流视图中报告发现结果的计划任务。Applies to桌面应用、WebTerm[环境（本地）](environments/local-environment.md)Definition指定 Codex 如何为项目设置工作树的桌面应用配置。Applies to桌面应用、工作树Term[环境变量](environments/cloud-environments.md#environment-variables-and-secrets)Definition任务执行期间可用的运行时配置值。Applies to云端、CLI、IDE 扩展程序Term[禁止读取规则](permissions.md#deny-reads-with-exact-paths-or-globs)Definition文件系统权限规则，可阻止 Codex 读取指定的敏感路径或与 glob 模式匹配的路径。Applies to桌面应用、CLI、IDE 扩展程序、企业版Term[线程](app-server.md#threads)DefinitionCodex app-server API 中的对象，包含轮次和已保存的对话历史记录。Applies toApp-server、SDKTerm[网络密钥](environments/cloud-environments.md#environment-variables-and-secrets)Definition用于特定 HTTPS 服务的凭据。程序收到的是占位符。在环境设置和任务执行期间，代理仅在请求发往允许的目标时才将占位符替换为实际凭据。Applies toCodex 云端Term[网络策略](agent-approvals-security.md#network-policy)Definition按域名允许或拒绝访问的规则，用于限制沙盒中的出站网络流量。Applies to桌面应用、CLI、IDE 扩展程序Term[网络访问权限](agent-approvals-security.md#network-access)Definition允许命令或环境访问互联网的权限。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[网页搜索缓存](config-file/config-basic.md#web-search-mode)Definition已预先建立索引的搜索结果，Codex 无需实时浏览网页即可使用。Applies to桌面应用、CLI、IDE 扩展程序Term[聊天](projects.md#start-a-chat)Definition用于与 ChatGPT 或 Codex 互发消息的空间，会保存共享上下文、结果和操作。Applies to桌面应用、Web、移动端、CLI、IDE 扩展程序、云端Term[聊天中的计划任务](automations.md#schedule-a-task-inside-a-chat)Definition使用现有聊天的上下文，并将每次运行的结果返回到该聊天的计划任务。Applies to桌面应用、WebTerm[自定义智能体](agent-configuration/subagents.md#custom-agents)Definition由用户定义的智能体角色，具有自己的指令和设置。Applies to桌面应用、CLITerm[行内评论](code-review.md#app-inline-comments-for-feedback)Definition附在差异中某一行上的反馈。Applies to桌面应用Term[规则](agent-configuration/rules.md)Definition针对命令前缀或权限例外制定的策略，可允许、要求确认或拒绝相应操作。Applies to桌面应用、CLI、IDE 扩展程序Term[计划](https://learn.chatgpt.com/zh-Hans/guides/best-practices#plan-first-for-difficult-tasks)DefinitionCodex 为完成任务而提出或跟踪的一系列步骤。Applies to桌面应用、CLI、IDE 扩展程序、云端Term[计划任务](automations.md)Definition由 ChatGPT 在未来某个时间或按固定周期执行的提示词。每项任务都有自己的设置和运行记录。Applies to桌面应用、WebTerm[计划任务运行](automations.md#managing-tasks)Definition计划任务的一次执行，包括本次运行的状态，以及运行期间发现的任何重要结果或问题。Applies to桌面应用、WebTerm[计算机使用](computer-use.md)Definition让 ChatGPT 能够通过用户界面操作其他应用的桌面功能。Applies to桌面应用Term[计算机历史记录](customization/computer-history.md)Definition一项需要用户主动启用的 macOS 功能，可根据用户在获准访问的应用和网站中的交互事件生成记忆和时间线。Applies to桌面应用Term[记忆](customization/memories.md)Definition存储在本地、可供 Codex 跨会话复用的上下文。Applies to桌面应用、CLI、IDE 扩展程序Term[身份验证缓存](auth.md#login-caching)Definition保存在本地、可供 Codex 重复使用的登录凭据。Applies to桌面应用、CLI、IDE 扩展程序Term[轮次](app-server.md#core-primitives)Definition聊天中的一次交互，通常包括用户的提示词以及智能体的回复和操作。Applies to桌面应用、CLI、IDE 扩展程序、云端、SDKTerm[输出模式](non-interactive-mode.md#create-structured-outputs-with-a-schema)Definition传递给 `codex exec` 的 JSON Schema，用于约束最终回复的结构。Applies toCLITerm[运行计划](automations.md)Definition指定计划任务何时运行的规则。Applies to桌面应用Term[远程连接](remote-connections.md)Definition让您可以通过已连接的主机访问另一台设备上的 ChatGPT 或 Codex 聊天的连接方式。Applies to桌面应用、移动端Term[连接器](plugins.md)Definition让 ChatGPT 或 Codex 能够访问外部服务的数据并调用其操作的插件组件。Applies to桌面应用、WebTerm[配置预设](config-file/config-advanced.md#profiles)Definition具有名称的 Codex 配置预设。Applies toCLI、IDE 扩展程序Term[钩子](hooks.md)Definition当 Codex 事件符合条件时运行的生命周期处理程序。例如，使用工具、请求权限或结束一个轮次时都可以触发钩子。Applies to桌面应用、CLI、IDE 扩展程序Term[钩子事件](hooks.md#config-shape)Definition生命周期中可以触发已配置的钩子处理程序的节点。Applies to桌面应用、CLI、IDE 扩展程序Term[非交互模式](non-interactive-mode.md)Definition用于从脚本或 CI 运行 Codex 的 CLI 模式。Applies toCLITerm[项目](projects.md)Definition一组相关聊天和共享资料来源，也可以是用于处理文件的本地文件夹。Applies to桌面应用

---

[全书目录](../CATALOG.md) · [上一章 · 价格](pricing.md) · [下一章 · 功能成熟度](feature-maturity.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/glossary)
