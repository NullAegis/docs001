# 配置项参考

[全书目录](../../CATALOG.md) · [上一章 · 环境变量](environment-variables.md) · [下一章 · 审批与安全](../agent-approvals-security.md)

<details>
<summary>本章目录</summary>

- [工作云端访问本地计算机的设置](#section-1)
- [`config.toml`](#section-6)
- [`requirements.toml`](#section-7)

</details>

您可以在本页搜索 Codex 配置文件中的设置。有关基本概念和示例，请先参阅[配置基础](config-basic.md)和[高级配置](config-advanced.md)。

<a name="section-1"></a>

## 工作云端访问本地计算机的设置

启用工作云端访问本地计算机后，OpenAI 云端负责任务协调，受支持的工具则在云端或已连接的计算机上运行。要求用于设定限制，配置值用于提供默认设置。

使用策略 API 管理全局设置。要管理本地或 Codex 云端设置，请使用智能体安全管理界面。迁移后，现有的全局 API 工作流仍然可用。请测试您的脚本和 Terraform 集成，并确认策略分配和顺序保持不变。仅凭 `requirements.toml` 支持某个字段，无法确定该字段与 API 兼容。

| 设置或设置类别 | 工作云端访问本地计算机时的适用范围 | 配置说明 |
| --- | --- | --- |
| 审批策略和审查要求 | 启用托管策略时，适用于编排器的全局策略 | 请在全局范围内设置审批和审查控制。环境覆盖设置无法更改编排器的控制。本地执行和云端容器执行各有独立的策略范围。 |
| 托管应用、MCP 服务器、插件、市场和命令规则 | 全局策略 | 请在全局范围内设置这些控制。某个字段出现在模式中，并不代表可以按环境编辑该字段。 |
| 文件、沙盒和可跨环境使用的网络要求 | 本地执行 | 对于本地执行，MDM 和旧版托管设备要求的优先级高于智能体安全设置，设备系统要求文件的优先级则低于智能体安全设置。新的企业 `requirements.toml` 配置不适用于工作云端容器，这些容器继续使用现有的工作云端策略。 |
| 特定平台的执行器控制 | 执行该步骤的计算机 | 支持情况取决于执行器和平台。 |
| 托管钩子 | 启用后，管理员定义的 MCP 钩子会在云端协调器（编排器）上运行，处理受支持的生命周期事件和工具事件。 | 在依赖这些钩子之前，请测试回调连接，确认收到哪些事件，并检查失败对任务的影响。MCP 钩子无法提供完整的合规 API 审计记录。云端编排不支持命令钩子、本地配置钩子或插件钩子，即使工具在本地执行也是如此。对于编排和执行均在本地进行的工作模式线程和 Codex 线程，原有受支持的钩子仍然适用。 |
| 代理监听地址、端口和进程设置 | 无法跨环境使用的策略 | 云端运行时不支持托管 HTTP/SOCKS 监听端口，也不支持在非回环地址上监听的代理。是否支持套接字规则取决于执行路径。自定义代理配置与受支持的目标地址限制相互独立。 |
| 应用专用设置和常规本地默认值 | 云端协调过程不一定使用这些设置 | 即使工作云端访问本地计算机时不使用这些设置，应用自身强制执行的控制仍可生效。请分别验证策略的云端下发情况和云端浏览器的行为。 |

<a name="section-2"></a>

### 工作云端访问本地计算机时的智能体安全要求

对于具有本地访问权限的工作模式和 dot，启用托管策略后，受支持的全局策略适用于共享的云端编排器。本地执行要求适用于已连接的计算机。工作云端容器和 dot 云端计算机各自使用自己的执行配置和要求。请分别测试本地和云端控制。

<a name="section-3"></a>

#### 可在智能体安全管理界面中设置

- 允许的审批策略 
- 允许的审批请求审查者（`allowed_approvals_reviewers`） 
- 允许的网页搜索模式 

<a name="section-4"></a>

#### 通过 TOML 配置

- `auto_review` 
- `guardian_policy_config` 
- `apps` 
- `mcp_servers` 
- `plugins` 
- `rules` 

这些编排器要求始终属于全局设置。它们不会配置共享云端功能的权限，也不会让本地执行设置适用于工作云端容器或 dot 云端计算机。

<a name="section-5"></a>

### 工作云端访问本地计算机时的兼容性限制

支持情况取决于具体字段、策略下发方式和任务运行位置。启用同步之前，请检查对该成员实际生效的策略。部分控制需要在您的部署环境中测试，详见下表。

同一策略内，特定操作系统的环境覆盖设置优先于所有操作系统通用的环境覆盖设置，后者又优先于全局设置。不同策略之间，优先级较高的策略生效，即使较低优先级的策略更具体。

对于本地执行，MDM 和旧版托管设备要求优先于智能体安全设置，后者又优先于设备的系统要求文件。部分要求（包括网络要求）的合并规则和运行时限制因字段而异。有关示例，请参阅[托管配置](../enterprise/managed-configuration.md)。

| 设置或类别 | 与工作云端访问本地计算机的兼容性 | 管理员指南 |
| --- | --- | --- |
| `sqlite_home`、`log_dir`、`model_catalog_json` | 不支持用作托管云端覆盖设置。 | 本地路径无法更改云端存储或日志的位置。本地模型目录也不会沿用到云端。 |
| `model_provider`、`model_providers` | 工作云端访问本地计算机的托管要求和配置均不支持。 | 无法通过这些字段沿用自定义推理网关或提供方连接。模型选择是独立的设置。 |
| `enforce_residency` | 在任一云端策略中启用后，即会阻止工作云端访问本地计算机。 | 如果任一云端策略启用了 `enforce_residency`，工作模式和 dot 的允许访问本地计算机选项均会被禁用。这项保护措施不会配置工作空间的数据驻留，也不会单独禁用工作云端或 dot。 |
| `application.network.enabled` 和 `application.network.domains` | 工作云端访问本地计算机时不支持。 | 请勿使用这些应用目标地址限制来控制工作云端访问本地计算机时执行的命令的网络访问。 |
| `allow_browser_and_computer_use`、`in_app_browser`、`additional_developer_instructions` | 需要验证云端策略下发情况。工作云端访问本地计算机时会拒绝这些托管要求键。 | 应用端会检查浏览器限制，但这并不能证明策略已下发到云端或由云端浏览器强制执行。`additional_developer_instructions` 需要编排器支持。 |
| `experimental_network` 和 `permissions.<profile>.network` | 部分支持。受支持的目标地址和执行器限制与自定义代理配置不同。 | 云端运行时不支持托管 HTTP/SOCKS 监听端口，也不支持在非回环地址上监听的代理。是否支持套接字规则取决于执行路径。本地执行有独立的合并规则。对命令的网络限制不会禁用托管搜索、MCP 或应用工具。 |
| 功能 / `feature_requirements`、模型、`computer_use` | 部分支持。 | 系统会拒绝已停用的开关，例如 `tool_search` = false、`tool_search_always_defer_mcp_tools` = false、`js_repl` = true 和 `remote_control` = true。部分计算机使用设置仍需端到端验证。 |
| `browser_use`、`allow_appshots`、反馈、`allow_remote_control`、市场来源限制 | 在部分策略下发路径上，应用或应用服务器会强制执行这些控制。 | 即使工作云端访问本地计算机时忽略某个字段，应用端控制仍可生效。桌面浏览器的站点规则不适用于工作云端容器。请验证实际使用的产品界面和策略下发路径。 |

配置模式中的某些键可能不适用于工作云端访问本地计算机，也可能不支持环境覆盖设置。有关全局基线和优先级，请参阅[托管配置](../enterprise/managed-configuration.md)。

<a name="section-6"></a>

## `config.toml`

用户级配置位于 `~/.codex/config.toml`。您也可以在 `.codex/config.toml` 文件中添加项目级覆盖设置。只有在您信任项目时，Codex 才会加载项目级配置文件。

项目级配置无法覆盖本机的提供方、身份验证、由主机管理的应用请求元数据、通知、配置方案选择或遥测路由设置。如果 `openai_base_url`、`chatgpt_base_url`、`apps_mcp_product_sku`、`model_provider`、`model_providers`、`notify`、`profile`、`profiles`、`experimental_realtime_ws_base_url` 或 `otel` 出现在项目本地的 `.codex/config.toml` 中，Codex 会忽略这些键。请将提供方、通知和遥测键放在用户级配置中。[配置方案文件](config-advanced.md#profiles)与 `config.toml` 位于同一目录，路径格式为 `$CODEX_HOME/profile-name.config.toml`。使用 `--profile profile-name` 选择配置方案。

对于沙盒和审批键（`approval_policy`、`sandbox_mode` 和 `sandbox_workspace_write.*`），请结合本页参阅[沙盒与审批](../agent-approvals-security.md#sandbox-and-approvals)、[可写根目录中的受保护路径](../agent-approvals-security.md#protected-paths-in-writable-roots)和[网络访问](../agent-approvals-security.md#network-access)。有关测试版的权限配置方案，请参阅[权限](../permissions.md)。

Codex 和 ChatGPT 不再支持 `approval_policy = "untrusted"`。请移除此设置或选择受支持的策略。使用 `trust_level = "untrusted"` 的项目条目在用户级 `~/.codex/config.toml` 中仍受支持。有关示例以及选择审批方式时需要权衡的因素，请参阅[从已停用的 `untrusted` 审批策略迁移](../agent-approvals-security.md#migrate-from-the-retired-untrusted-approval-policy)。

请将 `model` 设为您当前登录的账号或工作空间可用的模型。使用示例值前，请查看[各套餐的模型可用性](../pricing.md#feature-availability)。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `agents` | `table` | 多智能体设置和自定义角色声明。标量设置名称为保留名称，不能用作自定义角色名。 |
| `agents.<name>.config_file` | `string (path)` | 该角色的 TOML 配置层路径。相对路径以声明该角色的配置文件所在目录为基准。 |
| `agents.<name>.description` | `string` | Codex 选择和创建此类智能体时可见的角色说明。 |
| `agents.default_subagent_model` | `string` | 创建子智能体时使用的默认模型。创建时显式指定的模型优先。 |
| `agents.default_subagent_reasoning_effort` | `string` | 创建子智能体时使用的默认推理强度。创建时显式指定的推理强度优先。 |
| `agents.enabled` | `boolean` | 启用或禁用多智能体工具，默认为 true。 |
| `agents.interrupt_message` | `boolean` | 当智能体的一轮交互中断时，记录一条模型可见的消息，默认为 true。 |
| `agents.max_concurrent_threads_per_session` | `number` | 可同时打开的子智能体线程数上限，不含主线程。未设置时由 Codex 选择默认值。 |
| `agents.max_threads` | `number` | `agents.max_concurrent_threads_per_session` 的旧版别名。 |
| `allow_login_shell` | `boolean` | 允许基于 shell 的工具使用登录 shell 语义。默认为 `true`。为 `false` 时，系统拒绝 `login = true` 请求，省略 `login` 时默认使用非登录 shell。 |
| `allow_symlinked_codex_home` | `boolean` | 在 macOS 上，允许位于 `$CODEX_HOME` 或其下的沙盒可写根目录跟随符号链接。Codex 仅在启动时从执行主机的 `$CODEX_HOME/config.toml` 读取此项。启用后，Codex 会信任指向该目录之外的链接目标，也会信任在两次命令执行之间发生变化的链接目标。此项不会增加可写根目录。默认为 `false`。 |
| `analytics.enabled` | `boolean` | 为此计算机或配置方案启用或禁用分析。设为 `false` 会禁用内置的 Statsig 指标导出器。显式配置的 OTLP 指标导出器仍会运行。未设置时使用客户端默认值。 |
| `approval_policy` | `on-request \| never \| { granular = { sandbox_approval = bool, rules = bool, mcp_elicitations = bool, request_permissions = bool, skill_approval = bool } }` | 控制 Codex 何时在执行命令前暂停并请求审批。您也可以使用 `approval_policy = { granular = { ... } }` 允许显示或自动拒绝特定类别的提示，同时让其他提示保持交互。系统不支持 `untrusted`，且已弃用 `on-failure`。交互式运行请使用 `on-request`，非交互式运行请使用 `never`。 |
| `approval_policy.granular.mcp_elicitations` | `boolean` | 为 `true` 时，允许显示 MCP 引导式提取提示，不会自动拒绝此类请求。 |
| `approval_policy.granular.request_permissions` | `boolean` | 为 `true` 时，允许显示 `request_permissions` 工具发出的提示。 |
| `approval_policy.granular.rules` | `boolean` | 为 `true` 时，允许显示 execpolicy 的 `prompt` 规则触发的审批提示。 |
| `approval_policy.granular.sandbox_approval` | `boolean` | 为 `true` 时，允许显示沙盒提权审批提示。 |
| `approval_policy.granular.skill_approval` | `boolean` | 为 `true` 时，允许显示技能脚本审批提示。 |
| `approvals_reviewer` | `user \| auto_review` | 指定在 `on-request` 或细粒度审批策略下由谁审查符合条件的请求。使用 `user` 进行人工审查，或使用 `auto_review` 进行自动审查。除非配置或策略另有指定，否则 CLI 使用 `user`。在桌面端，除非您已选择某项设置或有适用的工作空间审批策略，否则 Codex 默认使用 `auto_review`。此设置不会更改沙盒。 |
| `apps._default.approvals_reviewer` | `user \| auto_review` | 应用工具审批请求的默认审查者，可针对单个应用覆盖。省略时，应用继承顶层的 `approvals_reviewer` 值。 |
| `apps._default.default_tools_approval_mode` | `auto \| prompt \| writes \| approve` | 没有应用级或工具级覆盖设置时，应用工具的默认审批行为。 |
| `apps._default.destructive_enabled` | `boolean` | 默认允许或拒绝标记为 `destructive_hint = true` 的应用工具。 |
| `apps._default.enabled` | `boolean` | 所有应用的默认启用状态，可针对单个应用覆盖。 |
| `apps._default.open_world_enabled` | `boolean` | 默认允许或拒绝标记为 `open_world_hint = true` 的应用工具。 |
| `apps.<id>.approvals_reviewer` | `user \| auto_review` | 此应用的工具审批请求的审查者。覆盖 `apps._default.approvals_reviewer`。 |
| `apps.<id>.default_tools_approval_mode` | `auto \| prompt \| writes \| approve` | 此应用中工具的默认审批行为，可针对单个工具覆盖。 |
| `apps.<id>.default_tools_enabled` | `boolean` | 此应用中工具的默认启用状态，可针对单个工具覆盖。 |
| `apps.<id>.destructive_enabled` | `boolean` | 允许或阻止此应用中声明 `destructive_hint = true` 的工具。 |
| `apps.<id>.enabled` | `boolean` | 按 ID 启用或禁用指定应用或连接器，默认为 true。 |
| `apps.<id>.omit_tools_from` | `array<string>` | 在 `direct`、`deferred` 或 `code_mode` 接口中隐藏此应用的工具。应用和 MCP 服务器的隐藏设置同时生效。 |
| `apps.<id>.open_world_enabled` | `boolean` | 允许或阻止此应用中声明 `open_world_hint = true` 的工具。 |
| `apps.<id>.tools.<tool>.approval_mode` | `auto \| prompt \| writes \| approve` | 覆盖单个应用工具的审批行为。 |
| `apps.<id>.tools.<tool>.approvals_reviewer` | `user \| auto_review` | 指定由谁审查此工具的审批请求。此设置覆盖应用级审查者设置，但仍受托管要求约束。 |
| `apps.<id>.tools.<tool>.enabled` | `boolean` | 覆盖单个应用工具（例如 `repos/list`）的启用状态。 |
| `auto_review.policy` | `string` | 用于替换默认自动审查策略的 Markdown 文本。托管的 `guardian_policy_config` 优先。空白值会被忽略。 |
| `background_terminal_max_timeout` | `number` | 空 `write_stdin` 轮询（后台终端轮询）的最长等待时间，以毫秒为单位。默认为 `300000`（5 分钟）。此键取代旧的 `background_terminal_timeout`。 |
| `browser_use.allow_history_access` | `boolean` | 设为 `false` 可限制访问浏览器历史记录。托管要求可强制执行此限制。 |
| `browser_use.default_origin_policy` | `table` | 浏览器来源的回退限制。支持 `access`、`uploads`、`downloads` 和 `full_cdp_access`，每项可设为 `allow` 或 `deny`。 |
| `browser_use.origins.<origin>` | `table` | 针对各来源的浏览器限制，字段与 `browser_use.default_origin_policy` 相同。请指定 HTTP 或 HTTPS 协议，可附加端口，不要包含路径、查询参数或片段。本地值不能放宽托管策略的拒绝规则。 |
| `chatgpt_base_url` | `string` | 覆盖 ChatGPT 登录流程使用的基础 URL。 |
| `check_for_update_on_startup` | `boolean` | 启动时检查 Codex 更新。仅在集中管理更新时设为 false。 |
| `cli_auth_credentials_store` | `file \| keyring \| auto \| ephemeral` | 控制 CLI 缓存凭据的存储位置。 |
| `compact_prompt` | `string` | 直接在配置中覆盖历史记录压缩提示词。 |
| `computer_use.default_app_access` | `allow \| deny` | 计算机使用功能访问原生应用时的回退策略。可以针对应用指定策略，本地配置不能放宽托管限制。 |
| `computer_use.macos.bundle_ids` | `map<string, allow \| deny>` | 以应用包标识符为键设置 macOS 原生应用的访问权限。 |
| `computer_use.windows.always_allowed_app_ids` | `array<string>` | 计算机使用功能无需提示即可打开的 Windows 应用标识符。打开未列出的应用需要审批。您可以在 ChatGPT 桌面应用的计算机使用设置中移除已保存的条目。 |
| `computer_use.windows.aumids` | `map<string, allow \| deny>` | 以应用程序用户模型 ID（AUMID）为键设置 Windows 打包应用的访问权限。 |
| `computer_use.windows.exes` | `array<table>` | Windows 可执行文件的访问规则。每条规则必须包含 `publisher_name`、`product_name` 和 `access`（`allow` 或 `deny`）。`binary_name` 为可选项。 |
| `default_permissions` | `string` | 应用于沙盒工具调用的默认权限配置方案名称。内置方案为 `:read-only`、`:workspace` 和 `:danger-full-access`。自定义方案名称必须有匹配的 `[permissions.<name>]` 表。请勿与 `sandbox_mode` 或 `[sandbox_workspace_write]` 同时使用。 |
| `desktop.custom_file_handlers.<id>` | `table` | 仅适用于用户级配置。为 ChatGPT 桌面应用的打开方式菜单定义其他目标。有关示例和处理程序 ID 的限制，请参阅[添加自定义文件处理程序](config-advanced.md#add-custom-file-handlers)。 |
| `desktop.custom_file_handlers.<id>.args` | `array<string>` | 插入命令与文件输入之间的参数，默认为 `[]`。 |
| `desktop.custom_file_handlers.<id>.command` | `string` | 要检测并启动的可执行文件路径或命令名。必填。 |
| `desktop.custom_file_handlers.<id>.icon` | `string` | 处理程序图标的来源，可以是随应用提供的资源路径、Base64 编码的 `data:image/...` URL、文件 URI 或本地绝对路径。必填。来源不受支持时，使用默认的 VS Code 图标。 |
| `desktop.custom_file_handlers.<id>.input` | `path \| json_argument \| json_stdin` | 应用向处理程序传递文件输入的方式，默认为 `path`。 |
| `desktop.custom_file_handlers.<id>.label` | `string` | 打开方式菜单中的显示名称。必填。 |
| `desktop.custom_file_handlers.<id>.supports_ssh` | `boolean` | 为 SSH 工作空间中的文件提供此处理程序，默认为 `false`。 |
| `developer_instructions` | `string` | 注入会话的附加开发者指令，可选。 |
| `disable_paste_burst` | `boolean` | `tui.disable_paste_burst` 的旧版回退设置。请优先使用 `[tui]` 下的设置。 |
| `experimental_compact_prompt_file` | `string (path)` | 从文件加载替代压缩提示词（实验性）。 |
| `experimental_use_unified_exec_tool` | `boolean` | 用于启用统一命令执行的旧名称。请优先使用 `[features].unified_exec` 或 `codex --enable unified_exec`。 |
| `features.apps` | `boolean` | 启用应用（连接器）集成（稳定功能，默认开启）。沙盒命令的网络代理及其域名允许列表不会控制应用和连接器的流量。 |
| `features.code_mode.direct_only_tool_namespaces` | `array<string>` | 代码模式只能通过直接工具调用使用的工具命名空间。 |
| `features.code_mode.enabled` | `boolean` | 启用代码模式功能配置。此功能仍在开发中，默认关闭。 |
| `features.code_mode.excluded_tool_namespaces` | `array<string>` | 指定代码模式要排除的工具命名空间。嵌套代码模式的工具指引不包含这些命名空间，执行器也不会提供其中的工具。 |
| `features.context_management.experimental_mode` | `boolean` | 实验性上下文管理设置。此功能目前不可用。 |
| `features.enable_request_compression` | `boolean` | 在支持的情况下使用 zstd 压缩流式请求体（稳定功能，默认开启）。 |
| `features.fast_mode` | `boolean` | 启用当前模型声明支持的快速模式控件（稳定功能，默认开启），独立于 `features.ultrafast_mode`。可用性仍取决于模型和账号。 |
| `features.gateway_setup_wizard` | `boolean` | 在 CLI 登录期间，如果用户可以选择提供方，则提供设置自定义网关的选项。默认为 `false`。请参阅[连接到网关](../enterprise/connect-to-a-gateway.md#configure-the-provider)。 |
| `features.goals` | `boolean` | 启用目标持久化和自动继续执行（稳定功能，默认开启）。 |
| `features.hooks` | `boolean` | 启用从 `hooks.json` 或内联 `[hooks]` 配置加载的生命周期钩子。`features.codex_hooks` 是已弃用的别名。 |
| `features.mcp_lazy_stdio_startup` | `boolean` | 对于符合条件且工具列表已缓存的 stdio MCP 服务器，Codex 会在首次调用其工具时启动服务器。默认为 `true`。设为 `false` 可改为在线程启动时启动这些服务器。 |
| `features.memories` | `boolean` | 启用[记忆](../customization/memories.md)功能（默认关闭）。 |
| `features.multi_agent` | `boolean` | 启用多智能体协作工具（`spawn_agent`、`send_input`、`resume_agent`、`wait_agent` 和 `close_agent`）。此功能已稳定，默认开启。 |
| `features.network_proxy` | `boolean \| table` | 为沙盒命令启动网络代理（实验性功能，默认关闭）。要强制执行权限配置方案中的域名规则，必须启用此功能，除非已启用的管理员托管 `network_proxy` 要求会启动代理。设置 `domains` 等功能级策略选项时请使用表。此代理不会过滤网页搜索、应用、MCP 或其他托管工具的流量。 |
| `features.network_proxy.allow_local_binding` | `boolean` | 允许更广泛地访问本地或专用网络。默认为 `false`。使用确切本地 IP 地址字面量或 `localhost` 的允许规则仍可放行特定本地目标。 |
| `features.network_proxy.allow_upstream_proxy` | `boolean` | 允许串联环境中配置的上游代理。默认为 `true`。 |
| `features.network_proxy.dangerously_allow_all_unix_sockets` | `boolean` | 允许访问任意 Unix 套接字目标，不再限于允许列表。默认为 `false`。仅在严格受控的环境中使用。 |
| `features.network_proxy.dangerously_allow_non_loopback_proxy` | `boolean` | 允许在非回环地址上监听。默认为 `false`。启用后，localhost 以外的主机也可能访问代理监听器。 |
| `features.network_proxy.domains` | `map<string, allow \| deny>` | 沙盒网络的域名策略。默认不设置，添加 `allow` 规则前不允许访问任何外部目标。支持精确主机名、仅匹配子域名的 `*.example.com`、匹配根域名及其子域名的 `**.example.com`，以及全局 `*` 允许规则。建议限定规则范围，因为 `*` 会广泛开放对公网的出站访问。为需要阻止的目标添加 `deny` 规则。规则冲突时 `deny` 优先。 |
| `features.network_proxy.enable_socks5` | `boolean` | 提供 SOCKS5 支持。默认为 `true`。 |
| `features.network_proxy.enable_socks5_udp` | `boolean` | 允许通过 SOCKS5 传输 UDP。默认为 `true`。 |
| `features.network_proxy.enabled` | `boolean` | 启用命令网络访问时，启动沙盒命令的网络代理。默认为 `false`。代理关闭时，不会强制执行权限配置方案中的域名规则。 |
| `features.network_proxy.proxy_url` | `string` | 沙盒网络的 HTTP 监听 URL。默认为 `"http://127.0.0.1:3128"`。 |
| `features.network_proxy.socks_url` | `string` | SOCKS5 监听 URL。默认为 `"http://127.0.0.1:8081"`。 |
| `features.network_proxy.unix_sockets` | `map<string, allow \| deny>` | 沙盒网络的 Unix 套接字策略。默认不设置。请为允许访问的套接字添加 `allow` 条目。 |
| `features.personality` | `boolean` | 已移除的功能标志。为保持兼容，系统接受但忽略此设置。 |
| `features.prefer_mxc` | `boolean` | 原生功能和策略允许时，Windows 本地执行优先使用 MXC，否则沿用已配置的旧版沙盒及其设置。独立 CLI 默认禁用此功能，桌面应用可通过发布配置启用。命令失败不会触发回退。 |
| `features.prevent_idle_sleep` | `boolean` | 在一轮交互执行期间防止计算机进入睡眠（实验性功能，默认关闭）。 |
| `features.remote_plugin` | `boolean` | 启用远程插件目录（稳定功能，默认开启）。 |
| `features.rollout_budget.enabled` | `boolean` | 启用运行预算跟踪。此功能仍在开发中，默认关闭。启用时必须同时设置 `limit_tokens` 和 `reminder_at_remaining_tokens`。 |
| `features.rollout_budget.limit_tokens` | `integer` | 运行预算跟踪使用的 Token 上限，必须为正数。启用运行预算后必须设置此项。 |
| `features.rollout_budget.prefill_token_weight` | `number` | 计算运行预算时用于预填充 Token 的权重，必须为有限的非负数。默认为 `1.0`。 |
| `features.rollout_budget.reminder_at_remaining_tokens` | `array<integer>` | 剩余的加权 Token 预算每降至一个阈值时发送一次提醒。启用运行预算跟踪时须提供此列表。每个值都必须大于零且小于 `limit_tokens`。 |
| `features.rollout_budget.sampling_token_weight` | `number` | 计算运行预算时用于采样 Token 的权重，必须为有限的非负数。默认为 `1.0`。 |
| `features.shell_snapshot` | `boolean` | 为 shell 环境创建快照，以加快重复命令的执行（稳定功能，默认开启）。 |
| `features.shell_tool` | `boolean` | 启用命令执行工具（稳定功能，默认开启）。 |
| `features.skill_mcp_dependency_install` | `boolean` | 允许提示安装技能缺少的 MCP 依赖项并执行安装（稳定功能，默认开启）。 |
| `features.ultrafast_mode` | `boolean` | 启用超快模式控件（稳定功能，默认开启），独立于 `features.fast_mode`。可用性仍取决于模型和账号。 |
| `features.unified_exec` | `boolean` | 使用可恢复的命令执行机制（稳定功能，所有平台均已启用）。用户自行禁用此功能的设置会被忽略。托管要求可以禁用可恢复进程和 `write_stdin`，此时仍可使用一次性执行的 `exec_command`。 |
| `features.view_image` | `boolean` | 启用内置的 `view_image` 工具以打开本地图像。默认为 `true`。 |
| `features.web_search` | `boolean` | 已弃用的旧版开关。请优先使用顶层 `web_search` 设置。 |
| `features.web_search_cached` | `boolean` | 已弃用的旧版开关。未设置 `web_search` 时，true 对应 `web_search = "cached"`。 |
| `features.web_search_request` | `boolean` | 已弃用的旧版开关。未设置 `web_search` 时，true 对应 `web_search = "live"`。 |
| `feedback.enabled` | `boolean` | 允许在各本地客户端通过 `/feedback` 提交反馈，默认为 true。 |
| `file_opener` | `vscode \| vscode-insiders \| windsurf \| cursor \| none` | 打开 Codex 输出中的引用时使用的 URI 方案，默认为 `vscode`。 |
| `forced_chatgpt_workspace_id` | `string (uuid)` | 限制 ChatGPT 仅登录到具有指定标识符的工作空间。 |
| `forced_login_method` | `chatgpt \| api` | 限制 Codex 仅使用指定的身份验证方式。 |
| `goals.max_goal_token_budget` | `integer (positive)` | 设置新目标的默认 Token 预算。此值也是单个目标可请求的最大预算。省略此项则不为目标设置预算上限。 |
| `hide_agent_reasoning` | `boolean` | 在 TUI 和 `codex exec` 输出中隐藏推理事件。 |
| `history.max_bytes` | `number` | 设置后，通过丢弃最旧条目限制历史文件的大小，以字节为单位。 |
| `history.persistence` | `save-all \| none` | 控制 Codex 是否将会话记录保存到 history.jsonl。 |
| `hooks` | `table` | 直接在 `config.toml` 中配置的生命周期钩子。使用与 `hooks.json` 相同的事件模式。有关示例和受支持的事件，请参阅钩子指南。 |
| `hooks.<Event>` | `array<table>` | 钩子事件的匹配器组，例如 `PreModelRequest`、`PostModelRequest`、`PreToolUse`、`PermissionRequest`、`PostToolUse`、`PreCompact`、`PostCompact`、`SessionStart`、`SessionEnd`、`SubagentStart`、`SubagentStop`、`UserPromptSubmit`、`Stop` 或 `Interrupt`。 |
| `hooks.<Event>[].hooks` | `array<table>` | 匹配器组的钩子处理程序。支持命令钩子和 MCP 工具钩子。系统会解析提示词和智能体钩子处理程序，但会跳过执行。 |
| `hooks.<Event>[].hooks[].additionalContextLimit` | `integer` | 每个处理程序的大致 Token 阈值。超过阈值时，系统会将过长的 `additionalContext` 保存到磁盘，并向模型显示较短的预览。默认为 `2500`。设为 `0` 时会将完整上下文直接传给模型。请参阅[处理较大的钩子输出](../hooks.md#large-hook-output)。 |
| `hooks.<Event>[].hooks[].async` | `boolean` | 在后台运行命令钩子，不延迟触发该钩子的操作。默认为 `false`。`SessionEnd` 始终同步运行。请参阅[在后台运行钩子](../hooks.md#run-hooks-in-the-background)。 |
| `hooks.<Event>[].hooks[].commandWindows` | `string` | 仅在 Windows 上覆盖命令钩子使用的命令。也接受 TOML 别名 `command_windows`。 |
| `instructions` | `string` | 保留供未来使用。请优先使用 `model_instructions_file` 或 `AGENTS.md`。 |
| `log_dir` | `string (path)` | Codex 写入日志文件的目录，默认为 `$CODEX_HOME/log`。显式设置此目录也会开启默认关闭的 TUI 明文日志，并在该目录中生成 `codex-tui.log`。 |
| `marketplaces.<name>.ref` | `string` | 可选的市场 Git 分支、标签或提交。 |
| `marketplaces.<name>.source` | `string` | Git 代码仓库位置或本地市场根目录。本地来源请使用绝对路径，该目录中包含 .agents/plugins/marketplace.json。 |
| `marketplaces.<name>.source_type` | `git \| local` | 已配置插件市场的来源类型。可以在系统、云端托管、用户或受信任项目的 config.toml 中定义市场。 |
| `marketplaces.<name>.sparse_paths` | `array<string>` | Git 市场的可选稀疏检出路径。请包含市场目录清单及其引用的所有本地插件目录。 |
| `mcp_oauth_callback_port` | `integer` | MCP OAuth 登录期间本地 HTTP 回调服务器使用的可选全局固定端口。服务器专用的 `oauth.callback_port` 优先。两者均未设置时，Codex 会绑定到操作系统选择的临时端口。 |
| `mcp_oauth_callback_url` | `string` | MCP OAuth 登录使用的可选基础回调 URL，例如开发机的入口 URL。如果授权服务器支持签发方识别，新添加的预注册客户端会直接使用此 URL。没有已保存回调的现有客户端会附加服务器专用回调 ID。如果不支持签发方识别，且预注册 MCP 服务器配置的回调缺少所需 ID，Codex 会改用此 URL 并附加该 ID。回调 URL 中的端口不会决定监听端口。 |
| `mcp_oauth_credentials_store` | `auto \| file \| keyring` | MCP OAuth 凭据的首选存储方式。 |
| `mcp_optional_startup_grace_ms` | `integer (milliseconds)` | 构建初始工具目录时，等待所有可选 MCP 服务器的共用时限。默认为 `1000`。设为 `0` 时，改为按各服务器的 `startup_timeout_sec` 等待。 |
| `mcp_servers.<id>.args` | `array<string>` | 传给 MCP stdio 服务器启动命令的参数。 |
| `mcp_servers.<id>.auth` | `oauth \| chatgpt` | Codex 连接 MCP HTTP 服务器时使用的备用身份验证方式。已配置的持有者令牌和授权请求头优先。`oauth`（默认值）在有已存储的 MCP OAuth 凭据时使用这些凭据。对于受信任的第一方 ChatGPT 来源，`chatgpt` 先使用当前 ChatGPT 会话，再回退到已存储的 OAuth 凭据。如果所有凭据来源都无法提供凭据，两种模式都可以在不进行身份验证的情况下连接。 |
| `mcp_servers.<id>.bearer_token_env_var` | `string` | 为 MCP HTTP 服务器提供持有者令牌的环境变量。 |
| `mcp_servers.<id>.command` | `string` | 启动 MCP stdio 服务器的命令。 |
| `mcp_servers.<id>.cwd` | `string` | MCP stdio 服务器进程的工作目录。 |
| `mcp_servers.<id>.default_tools_approval_mode` | `auto \| prompt \| writes \| approve` | 此服务器上 MCP 工具的默认审批行为，可针对单个工具覆盖。 |
| `mcp_servers.<id>.disabled_tools` | `array<string>` | 对 MCP 服务器应用 `enabled_tools` 后生效的拒绝列表。 |
| `mcp_servers.<id>.enabled` | `boolean` | 无需移除配置即可禁用 MCP 服务器。 |
| `mcp_servers.<id>.enabled_tools` | `array<string>` | MCP 服务器可公开的工具名称允许列表。 |
| `mcp_servers.<id>.env` | `map<string,string>` | 转发给 MCP stdio 服务器的环境变量。 |
| `mcp_servers.<id>.env_http_headers` | `map<string,string>` | 使用环境变量填充的 MCP HTTP 服务器请求头。 |
| `mcp_servers.<id>.env_vars` | `array<string \| { name = string, source = "local" \| "remote" }>` | 为 MCP stdio 服务器额外加入允许列表的环境变量。字符串条目默认为 `source = "local"`。仅当远程 stdio 由执行器提供时，才使用 `source = "remote"`。 |
| `mcp_servers.<id>.environment_id` | `string` | MCP 服务器的执行环境，默认为 `local`。指定已配置执行器的 ID，即可在该环境中运行 stdio 服务器或连接可流式传输 HTTP 服务器。 |
| `mcp_servers.<id>.http_headers` | `map<string,string>` | 随每个 MCP HTTP 请求发送的静态 HTTP 请求头。 |
| `mcp_servers.<id>.http_headers_helper` | `string (command)` | 输出包含 HTTP 请求头名称和值的 JSON 对象的本地命令。仅支持本地连接的 HTTP MCP 服务器。显式指定的持有者令牌和 OAuth 凭据优先于辅助命令提供的 Authorization 请求头。 |
| `mcp_servers.<id>.oauth_resource` | `string` | 可选的 RFC 8707 OAuth 资源参数，在 MCP 登录时发送。 |
| `mcp_servers.<id>.oauth.callback_port` | `integer` | 此 MCP 服务器的固定 OAuth 回调监听端口。覆盖 `mcp_oauth_callback_port`。对于 URL 中显式指定端口的直接回环回调，请将监听端口设为相同值。 |
| `mcp_servers.<id>.oauth.callback_url` | `string` | 此服务器专用的 OAuth 回调 URL。如果支持签发方识别，或 URL 已以此服务器专用的回调 ID 结尾，预注册客户端会复用该 URL。否则，Codex 会在全局或默认回调 URL 后附加该 ID。没有预注册 ID 的客户端在注册时使用此回调。 |
| `mcp_servers.<id>.oauth.client_id` | `string` | 预先注册的 OAuth 客户端 ID，用于与此 MCP 服务器进行授权和令牌交换。 |
| `mcp_servers.<id>.oauth.client_secret` | `string` | 预注册客户端用于交换令牌的 OAuth 客户端密钥。必须指定非空的 `oauth.client_id`，密钥也不能为空。密钥存储在配置中。 |
| `mcp_servers.<id>.omit_tools_from` | `array<string>` | 在指定的模型接口中隐藏此服务器的工具。可选接口为 `direct`（初始工具）、`deferred`（工具搜索）或 `code_mode`（代码模式脚本）。要禁用工具，请使用 `disabled_tools`。空列表会清除继承的隐藏设置。 |
| `mcp_servers.<id>.required` | `boolean` | 要求此已启用的服务器在启动时就绪。如果使用 `startup_readiness = "catalog"`，有效的缓存目录即可满足此要求。 |
| `mcp_servers.<id>.scopes` | `array<string>` | 登录时请求的 OAuth 权限范围。省略时，Codex 使用初次身份验证质询中的权限范围。如果质询未提供，则使用受保护资源的元数据。 |
| `mcp_servers.<id>.startup_readiness` | `connection \| catalog` | 默认在建立实时连接后才视为启动就绪（`connection`）。也可以使用有效的缓存工具目录满足启动就绪要求（`catalog`）。调用工具仍需实时连接。 |
| `mcp_servers.<id>.startup_timeout_ms` | `number` | `startup_timeout_sec` 的别名，以毫秒为单位。 |
| `mcp_servers.<id>.startup_timeout_sec` | `number` | 覆盖 MCP 服务器默认的 10 秒启动超时。 |
| `mcp_servers.<id>.supports_parallel_tool_calls` | `boolean` | 将此服务器上的所有工具标记为可安全并行运行。仅当服务器能够处理对其所有工具的并发调用时才启用。默认为 `false`。 |
| `mcp_servers.<id>.tool_input_schema_max_bytes` | `integer (positive)` | 普通 MCP 工具的输入模式超过此 UTF-8 字节数时，对其进行压缩。默认值为 5,000 字节。如果显式设置此值，代码模式在呈现工具输入类型时也会使用它。 |
| `mcp_servers.<id>.tool_timeout_sec` | `number` | 覆盖 MCP 服务器各工具默认的 60 秒超时。 |
| `mcp_servers.<id>.tools.<tool>.approval_mode` | `auto \| prompt \| writes \| approve` | 覆盖此服务器上单个 MCP 工具的审批行为。 |
| `mcp_servers.<id>.tools.<tool>.output_token_limit` | `integer (positive)` | 单个 MCP 工具输出的 Token 预算，尚未计入标准的 20% 序列化余量。覆盖模型对此工具的默认输出截断预算。 |
| `mcp_servers.<id>.url` | `string` | MCP 可流式传输 HTTP 服务器的端点。 |
| `memories.consolidation_model` | `string` | 可为全局记忆整合指定其他模型。 |
| `memories.consolidation_service_tier` | `string` | 全局记忆整合使用的服务层级。默认为 `default`（标准）。 |
| `memories.disable_on_external_context` | `boolean` | 为 `true` 时，使用 MCP 工具调用、网页搜索或工具搜索等外部上下文的线程不会参与记忆生成。默认为 `false`。旧版别名为 `memories.no_memories_if_mcp_or_web_search`。 |
| `memories.dual_write` | `boolean` | 选择 `v1` 时，设为 `true` 可同时生成两个版本的存储，并继续读取 `v1`。选择 `v2` 时，Codex 只写入 `v2`。 |
| `memories.extract_model` | `string` | 可为从单个线程提取记忆指定其他模型。 |
| `memories.generate_memories` | `boolean` | 为 `false` 时，新建线程不会被保存为生成记忆的输入。默认为 `true`。 |
| `memories.max_raw_memories_for_consolidation` | `number` | 为全局整合保留的近期原始记忆数量上限。默认为 `256`，最高为 `4096`。 |
| `memories.max_rollout_age_days` | `number` | 可用于生成记忆的线程的最长存续天数。默认为 `30`，取值限制在 `0` 至 `90` 之间。 |
| `memories.max_rollouts_per_startup` | `number` | 每次启动时最多处理的候选运行记录数。默认为 `16`，最高为 `128`。 |
| `memories.max_unused_days` | `number` | 记忆自上次使用后仍可参与整合的最长天数。默认为 `30`，取值限制在 `0` 至 `365` 之间。 |
| `memories.min_rate_limit_remaining_percent` | `number` | 开始生成记忆前，Codex 速率限制窗口中必须剩余的最低额度百分比。默认为 `25`，取值限制在 `0` 至 `100` 之间。 |
| `memories.min_rollout_idle_hours` | `number` | 线程可用于生成记忆前必须空闲的最短时间，以小时为单位。默认为 `6`，取值限制在 `1` 至 `48` 之间。 |
| `memories.use_memories` | `boolean` | 为 `false` 时，Codex 不会将现有记忆注入后续会话。默认为 `true`。 |
| `memories.version` | `v1 \| v2` | 选择本地记忆存储版本。启用记忆后，对于全新的主目录，Codex 默认使用 `v2`。如果 `$CODEX_HOME/memories/` 已存在，则默认使用 `v1`。显式设置 `dual_write = false` 会使默认版本保持为 `v1`。 |
| `model` | `string` | 要使用的模型，例如 `gpt-6.2-sol`。 |
| `model_auto_compact_token_limit` | `number` | 触发历史记录自动压缩的 Token 阈值。未设置时使用模型默认值。 |
| `model_auto_compact_token_limit_scope` | `total \| body_after_prefix` | 控制自动压缩阈值的计数范围。`total`（默认值）计算整个当前上下文，`body_after_prefix` 仅计算从压缩窗口沿用的前缀之后新增的内容。 |
| `model_catalog_json` | `string (path)` | 启动时加载的 JSON 模型目录的可选路径。所选的 `$CODEX_HOME/profile-name.config.toml` 配置方案文件可以为该方案覆盖此路径。 |
| `model_context_window` | `number` | 当前模型的上下文窗口可容纳的 Token 数。 |
| `model_instructions_file` | `string (path)` | 指定替换内置指令的文件，无需使用 `AGENTS.md`。 |
| `model_post_turn_compact_threshold_percent` | `integer (0–100)` | 当前上下文占可用上下文窗口的比例达到此百分比时，Codex 会在给出最终回复后压缩历史记录。省略此项或设为 `0` 可禁用轮次结束时的压缩。常规自动压缩限制仍然适用。 |
| `model_provider` | `string` | `model_providers` 中的提供方 ID，默认为 `openai`。 |
| `model_providers.<id>` | `table` | 自定义提供方定义。内置提供方 ID（`openai`、`ollama` 和 `lmstudio`）是保留标识符，不能覆盖。 |
| `model_providers.<id>.auth` | `table` | 为自定义提供方配置通过命令获取的持有者令牌。请勿与 `env_key`、`experimental_bearer_token` 或 `requires_openai_auth` 同时使用。 |
| `model_providers.<id>.auth.args` | `array<string>` | 传给令牌获取命令的参数。 |
| `model_providers.<id>.auth.command` | `string` | Codex 需要持有者令牌时运行的命令。该命令必须将令牌输出到标准输出。 |
| `model_providers.<id>.auth.cwd` | `string (path)` | 令牌获取命令的工作目录。 |
| `model_providers.<id>.auth.refresh_interval_ms` | `number` | Codex 主动刷新令牌的间隔，以毫秒为单位，默认为 300000。设为 `0` 时，仅在重试身份验证后刷新。 |
| `model_providers.<id>.auth.timeout_ms` | `number` | 令牌获取命令的最长运行时间，以毫秒为单位，默认为 5000。 |
| `model_providers.<id>.base_url` | `string` | 模型提供方的 API 基础 URL。 |
| `model_providers.<id>.capabilities.external_web_access` | `boolean` | 提供方托管的网页搜索能否实时访问互联网。省略时沿用提供方默认设置。模型和当前轮次的设置可能进一步限制访问。 |
| `model_providers.<id>.capabilities.remote_compaction` | `unsupported \| v2` | 提供方的压缩协议。`unsupported` 使用本地压缩，`v2` 通过 Responses 发送压缩触发请求。省略时沿用提供方默认设置。模型和当前轮次的设置可能进一步限制支持范围。 |
| `model_providers.<id>.env_http_headers` | `map<string,string>` | 从已有的环境变量中读取值并填充的 HTTP 请求头。 |
| `model_providers.<id>.env_key` | `string` | 用于提供模型提供方 API 密钥的环境变量。 |
| `model_providers.<id>.env_key_instructions` | `string` | 有关设置提供方 API 密钥的可选说明。 |
| `model_providers.<id>.experimental_bearer_token` | `string` | 直接指定提供方的持有者令牌。不建议使用，请使用 `env_key`。 |
| `model_providers.<id>.gateway_oauth.credential_export` | `table` | 使用命令获取网关凭据。将 `command` 设为一个可执行文件，该文件运行时须输出一个访问令牌。可选字段为 `args` 和 `timeout_ms`（默认为 `30000`）。使用此表时，请省略 OAuth 客户端 ID 和端点设置。 |
| `model_providers.<id>.gateway_oauth.device_authorization_url` | `string` | 可选的设备授权端点，用于通过 SSH 或在没有浏览器的终端中登录网关。 |
| `model_providers.<id>.gateway_oauth.openai_delivery` | `table` | 通过自定义请求头发送提供方选定的凭据，并保留原有的授权方案。将 `kind` 设为 `"header"`，将 `name` 设为尚未使用的请求头名称。使用此选项时，请同时设置 `requires_openai_auth = true`，并在 `Authorization` 请求头中发送网关令牌。 |
| `model_providers.<id>.http_headers` | `map<string,string>` | 添加到提供方请求的静态 HTTP 请求头。 |
| `model_providers.<id>.model_catalog_url` | `string` | Codex 原生模型目录的完整 URL。如果该 URL 的协议、主机和端口均与 `base_url` 相同，Codex 可以使用现有的网关 OAuth 凭据获取该目录。省略时沿用提供方的默认模型发现机制。 |
| `model_providers.<id>.name` | `string` | 自定义模型提供方的显示名称。 |
| `model_providers.<id>.query_params` | `map<string,string>` | 附加到提供方请求的查询参数。 |
| `model_providers.<id>.request_max_retries` | `number` | 向提供方发送 HTTP 请求时的重试次数，默认为 4。 |
| `model_providers.<id>.requires_openai_auth` | `boolean` | 提供方是否使用 OpenAI 身份验证，默认为 false。 |
| `model_providers.<id>.stream_idle_timeout_ms` | `number` | SSE 流的空闲超时时间，以毫秒为单位，默认为 300000。 |
| `model_providers.<id>.stream_max_retries` | `number` | SSE 流中断后的重试次数，默认为 5。 |
| `model_providers.<id>.supports_standalone_web_search` | `boolean` | 声明支持兼容的独立网页搜索端点，默认为 false。独立搜索仍在开发中，默认关闭。提供方兼容此功能并不会自动启用它。 |
| `model_providers.<id>.supports_websockets` | `boolean` | 提供方是否支持 Responses API 的 WebSocket 传输方式。 |
| `model_providers.<id>.wire_api` | `responses` | 提供方使用的协议。唯一支持的值是 `responses`，也是省略此项时的默认值。 |
| `model_providers.amazon-bedrock.aws.profile` | `string` | 内置 `amazon-bedrock` 提供方使用的 AWS 配置方案名称。 |
| `model_providers.amazon-bedrock.aws.region` | `string` | 内置 `amazon-bedrock` 提供方使用的 AWS 区域。 |
| `model_providers.gcp.base_url` | `string` | 覆盖内置的 Google Cloud Vertex AI 端点。未设置时，Codex 根据项目 ID 和位置构建端点。 |
| `model_providers.gcp.credential_file` | `string (absolute path)` | Google 应用默认凭据（ADC）文件的路径。仅对提供方的身份验证命令覆盖 `GOOGLE_APPLICATION_CREDENTIALS`。 |
| `model_providers.gcp.location` | `string` | Vertex AI 端点使用的 Google Cloud 位置。优先于 `GOOGLE_CLOUD_LOCATION`。默认为 `global`。 |
| `model_providers.gcp.project_id` | `string` | Vertex AI 端点使用的 Google Cloud 项目 ID。优先于 `GOOGLE_CLOUD_PROJECT`。 |
| `model_reasoning_effort` | `string` | 所选模型声明支持的推理强度，例如 `low`、`medium`、`high`、`xhigh`、`max` 或 `ultra`。可用级别取决于模型和客户端。 |
| `model_reasoning_summary` | `auto \| concise \| detailed \| none` | 选择推理摘要的详细程度，或完全禁用摘要。 |
| `model_verbosity` | `low \| medium \| high` | 可覆盖 GPT-5 Responses API 的输出详细程度。未设置时使用所选模型或预设的默认值。 |
| `notice.hide_full_access_warning` | `boolean` | 记录用户是否已确认完全访问权限警告。 |
| `notice.hide_gpt-5.1-codex-max_migration_prompt` | `boolean` | 记录用户是否已确认 gpt-5.1-codex-max 迁移提示。 |
| `notice.hide_gpt5_1_migration_prompt` | `boolean` | 记录用户是否已确认 GPT-5.1 迁移提示。 |
| `notice.hide_rate_limit_model_nudge` | `boolean` | 记录用户是否已关闭达到速率限制时切换模型的提醒。 |
| `notice.hide_world_writable_warning` | `boolean` | 记录用户是否已确认 Windows 目录对所有用户可写的警告。 |
| `notice.model_migrations` | `map<string,string>` | 以旧模型到新模型的映射记录已确认的模型迁移。 |
| `notify` | `array<string>` | 发送通知时调用的命令，接收 Codex 提供的 JSON 数据。 |
| `openai_base_url` | `string` | 覆盖内置 `openai` 模型提供方的基础 URL。 |
| `oss_provider` | `lmstudio \| ollama` | 使用 `--oss` 运行时的默认本地提供方。未设置时，默认提示您选择。 |
| `otel.environment` | `string` | 附加到所发送 OpenTelemetry 事件的环境标签，默认为 `dev`。 |
| `otel.exporter` | `none \| otlp-http \| otlp-grpc` | 选择 OpenTelemetry 导出器并提供所需的端点元数据。 |
| `otel.exporter.<id>.endpoint` | `string` | OTEL 日志的导出器端点。 |
| `otel.exporter.<id>.headers` | `map<string,string>` | 随 OTEL 导出器请求发送的静态请求头。 |
| `otel.exporter.<id>.protocol` | `binary \| json` | OTLP/HTTP 导出器使用的协议。 |
| `otel.exporter.<id>.tls.ca-certificate` | `string` | OTEL 导出器建立 TLS 连接时使用的 CA 证书路径。 |
| `otel.exporter.<id>.tls.client-certificate` | `string` | OTEL 导出器建立 TLS 连接时使用的客户端证书路径。 |
| `otel.exporter.<id>.tls.client-private-key` | `string` | OTEL 导出器建立 TLS 连接时使用的客户端私钥路径。 |
| `otel.headers_helper` | `string` | 以 JSON 格式返回 OTLP/HTTP 请求头的命令。项目设置和托管导出器均无法使用此用户级设置。 |
| `otel.headers_helper_refresh_interval_ms` | `integer (positive)` | 请求头辅助程序的刷新间隔，以毫秒为单位。默认值为 1740000（29 分钟）。 |
| `otel.log_agent_responses` | `boolean` | 将主智能体及其创建的子智能体的最终回复文本发送到已配置的 OTLP 日志导出器。默认为 `false`。回复文本可能包含敏感数据，每条回复最多导出 64 KiB。 |
| `otel.log_guardian_assessments` | `boolean` | 将已完成的自动审批审查发送到已配置的 OTLP 日志导出器。默认为 `false`。审查理由可能包含敏感数据，每条理由最多导出 64 KiB。 |
| `otel.log_sse_deltas` | `boolean` | 在日志中记录名称以 `.delta` 结尾且成功发送的服务器发送事件。默认为 `true`。设为 `false` 可跳过这些日志条目。Codex 仍会记录错误、完成事件和指标。 |
| `otel.log_user_prompt` | `boolean` | 主动启用随 OpenTelemetry 日志导出原始用户提示词的功能。 |
| `otel.metrics_exporter` | `none \| statsig \| otlp-http \| otlp-grpc` | 选择 OpenTelemetry 指标导出器。默认导出器 `statsig` 遵循 `analytics.enabled` 设置。显式配置的 OTLP 导出器独立于此设置运行。设为 `none` 可禁用指标导出。 |
| `otel.span_attributes` | `map<string,string>` | 为每个导出的追踪跨度添加字符串属性。 |
| `otel.tool_result.max_bytes` | `integer (nonnegative)` | 每条工具结果可写入日志的最大 UTF-8 字节数，不含截断提示。默认为 `2048`。此设置仅影响日志中记录的输出。 |
| `otel.trace_exporter` | `none \| otlp-http \| otlp-grpc` | 选择 OpenTelemetry 追踪导出器并提供所需的端点元数据。 |
| `otel.trace_exporter.<id>.endpoint` | `string` | OTEL 日志的追踪导出器端点。 |
| `otel.trace_exporter.<id>.headers` | `map<string,string>` | 随 OTEL 追踪导出器请求发送的静态请求头。 |
| `otel.trace_exporter.<id>.protocol` | `binary \| json` | OTLP/HTTP 追踪导出器使用的协议。 |
| `otel.trace_exporter.<id>.tls.ca-certificate` | `string` | OTEL 追踪导出器建立 TLS 连接时使用的 CA 证书路径。 |
| `otel.trace_exporter.<id>.tls.client-certificate` | `string` | OTEL 追踪导出器建立 TLS 连接时使用的客户端证书路径。 |
| `otel.trace_exporter.<id>.tls.client-private-key` | `string` | OTEL 追踪导出器建立 TLS 连接时使用的客户端私钥路径。 |
| `otel.tracestate` | `map<string,map<string,string>>` | 传播追踪上下文时，设置 W3C tracestate 成员的字段。每个成员将字段名映射到字符串值。 |
| `permissions.<name>.description` | `string` | 供读者查看的命名配置方案说明。配置方案不会通过 `extends` 继承父方案的说明。 |
| `permissions.<name>.extends` | `string` | 可选的父配置方案，先于此命名方案应用。可设为另一个命名方案、`:read-only` 或 `:workspace`。系统会拒绝 `:danger-full-access`、未定义的父方案和循环继承。 |
| `permissions.<name>.filesystem` | `table` | 命名的文件系统权限配置方案。每个键均为绝对路径或特殊标记，例如 `:minimal` 或 `:workspace_roots`。 |
| `permissions.<name>.filesystem.":workspace_roots".<subpath-or-glob>` | `"read" \| "write" \| "deny"` | 相对于每个生效的工作空间根目录限定文件系统访问范围。使用 `"."` 表示根目录本身。对于 `"**/*.env"` 等 glob 子路径，可使用 `"deny"` 禁止读取。 |
| `permissions.<name>.filesystem.<path-or-glob>` | `"read" \| "write" \| "deny" \| table` | 为路径、glob 模式或特殊标记直接授予访问权限，或在该根目录下限定嵌套条目的作用范围。使用 `"deny"` 禁止读取匹配的路径。 |
| `permissions.<name>.filesystem.glob_scan_max_depth` | `number` | 在沙盒启动前为匹配项创建快照的平台上，展开禁止读取的 glob 模式时的最大深度。设置后必须至少为 `1`。 |
| `permissions.<name>.network.allow_local_binding` | `boolean` | 允许通过沙盒网络更广泛地访问本地或专用网络。即使此项保持为 `false`，使用确切本地 IP 地址字面量或 `localhost` 的允许规则仍可放行特定本地目标。 |
| `permissions.<name>.network.allow_upstream_proxy` | `boolean` | 允许沙盒网络串联其他上游代理。 |
| `permissions.<name>.network.dangerously_allow_all_unix_sockets` | `boolean` | 允许访问任意 Unix 套接字目标，取代默认的受限目标集合。仅在严格受控的环境中使用。 |
| `permissions.<name>.network.dangerously_allow_non_loopback_proxy` | `boolean` | 允许沙盒网络监听器绑定非回环地址。启用后，localhost 以外的主机也可能访问监听器。 |
| `permissions.<name>.network.domains` | `table` | 沙盒命令的域名规则。仅在 `features.network_proxy` 或已启用的管理员托管网络要求启动代理时强制执行。支持精确主机名、`*.example.com`、`**.example.com` 和全局 `*` 允许规则。`deny` 优先。不会限制网页搜索、应用或 MCP 服务器。 |
| `permissions.<name>.network.domains.<pattern>` | `allow \| deny` | 允许或拒绝精确主机名或限定范围的通配符模式，例如 `*.example.com` 或 `**.example.com`。 |
| `permissions.<name>.network.enable_socks5` | `boolean` | 此权限配置方案启用沙盒网络时提供 SOCKS5 支持。 |
| `permissions.<name>.network.enable_socks5_udp` | `boolean` | 启用后，允许通过 SOCKS5 监听器传输 UDP。 |
| `permissions.<name>.network.enabled` | `boolean` | 允许此权限配置方案中的命令访问网络。此设置不会启动网络代理。如果未启用 `features.network_proxy`，也没有已启用的管理员托管网络要求，命令将直接访问网络，配置方案中的域名规则不会强制执行。 |
| `permissions.<name>.network.mode` | `limited \| full` | 子进程流量使用的网络代理模式。 |
| `permissions.<name>.network.proxy_url` | `string` | 此权限配置方案启用沙盒网络时使用的 HTTP 监听 URL。 |
| `permissions.<name>.network.socks_url` | `string` | 此权限配置方案使用的 SOCKS5 代理端点。 |
| `permissions.<name>.network.unix_sockets` | `table` | 覆盖沙盒网络的 Unix 套接字允许列表。以套接字路径为键，使用 `allow` 添加路径，使用 `deny` 拒绝路径。 |
| `permissions.<name>.network.unix_sockets.<path>` | `allow \| deny` | 使用 `allow` 将 Unix 套接字绝对路径加入实际生效的允许列表，或使用 `deny` 拒绝该路径。被拒绝的条目不会出现在生效的允许列表中。 |
| `permissions.<name>.workspace_roots` | `table` | 配置方案定义的工作空间根目录，与会话运行时的工作空间根目录一起适用 `:workspace_roots` 文件系统规则。 |
| `permissions.<name>.workspace_roots.<path>` | `boolean` | 为 `true` 时，将该路径加入配置方案的工作空间根目录集合。已禁用的条目不生效。 |
| `personality` | `none \| friendly \| pragmatic` | 已弃用的兼容性设置。`friendly` 和 `pragmatic` 不再用于选择风格。`none` 会从模型指令中省略内置的个性部分，显式覆盖的指令不受影响。 |
| `plan_mode_reasoning_effort` | `string` | 使用所选模型支持的级别单独覆盖规划模式的推理强度。未设置时，规划模式使用其内置预设的默认值。 |
| `plugins._default.enabled` | `boolean` | 设置已安装插件的默认启用状态。对于来源已启用的插件，显式设置 `plugins.<plugin>.enabled` 可覆盖此默认值。省略此表可沿用来源或账号的启用设置。 |
| `plugins.<plugin>.enabled` | `boolean` | 使用 `plugin-name@marketplace-name` 键启用或禁用本地市场插件。此设置从合并后生效的配置中读取，受信任项目的设置可覆盖用户、云端托管和系统默认值。刷新市场时，即使已配置的插件处于禁用状态，仍可能安装或刷新这些插件。此设置不会覆盖由工作空间管理的启用状态。 |
| `plugins.<plugin>.mcp_servers.<server>.default_tools_approval_mode` | `auto \| prompt \| writes \| approve` | 插件提供的 MCP 服务器上工具的默认审批行为。 |
| `plugins.<plugin>.mcp_servers.<server>.disabled_tools` | `array<string>` | 对插件提供的 MCP 服务器应用 `enabled_tools` 后生效的拒绝列表。 |
| `plugins.<plugin>.mcp_servers.<server>.enabled` | `boolean` | 无需更改插件清单，即可启用或禁用已安装插件随附的 MCP 服务器。 |
| `plugins.<plugin>.mcp_servers.<server>.enabled_tools` | `array<string>` | 插件提供的 MCP 服务器可公开的工具允许列表。 |
| `plugins.<plugin>.mcp_servers.<server>.tools.<tool>.approval_mode` | `auto \| prompt \| writes \| approve` | 覆盖插件提供的单个 MCP 工具的审批行为。 |
| `project_doc_fallback_filenames` | `array<string>` | 缺少 `AGENTS.md` 时尝试读取的其他文件名。 |
| `project_doc_max_bytes` | `number` | 构建项目指令时从 `AGENTS.md` 读取的最大字节数。 |
| `project_root_markers` | `array<string>` | 标记项目根目录的文件名列表。向上搜索父目录以确定项目根目录时使用。 |
| `projects.<path>.trust_level` | `string` | 将项目或工作树标记为受信任或不受信任（`"trusted"` \| `"untrusted"`）。对于不受信任的项目，系统会跳过项目级 `.codex/` 配置层，包括项目本地的配置、钩子和规则。 |
| `review_model` | `string` | 可为 `/review` 指定其他模型，默认使用当前会话的模型。 |
| `sandbox_mode` | `read-only \| workspace-write \| danger-full-access` | 命令执行期间控制文件系统和网络访问的沙盒策略。 |
| `sandbox_workspace_write.exclude_slash_tmp` | `boolean` | 在 workspace-write 模式下，从可写根目录中排除 `/tmp`。 |
| `sandbox_workspace_write.exclude_tmpdir_env_var` | `boolean` | 在 workspace-write 模式下，从可写根目录中排除 `$TMPDIR`。 |
| `sandbox_workspace_write.network_access` | `boolean` | 允许 workspace-write 沙盒内的出站网络访问。 |
| `sandbox_workspace_write.writable_roots` | `array<string>` | `sandbox_mode = "workspace-write"` 时额外允许写入的根目录。 |
| `service_tier` | `string` | 新一轮交互的首选服务层级。请使用 `fast` 或当前模型声明支持的其他层级。`fast` 对应请求值 `priority`。 |
| `shell_environment_policy.exclude` | `array<string>` | 旧版环境变量排除模式。新配置请使用 `shell_environment_policy.filters`。请勿在同一配置层中同时使用两种形式。 |
| `shell_environment_policy.experimental_use_profile` | `boolean` | 创建子进程时使用用户的 shell 配置文件。 |
| `shell_environment_policy.filters` | `map<string, include \| exclude>` | 按模式筛选环境变量的标准配置，不区分大小写。包含条目构成允许列表，无法恢复已排除的值。显式 `set` 值在排除后应用。请勿在同一配置层中将筛选器与旧版 `exclude` 或 `include_only` 数组同时使用。 |
| `shell_environment_policy.ignore_default_excludes` | `boolean` | 在其他筛选器运行前保留名称包含 KEY、SECRET 或 TOKEN 的变量，默认为 true。设为 false 可自动排除名称表明可能含有密钥的变量。 |
| `shell_environment_policy.include_only` | `array<string>` | 旧版环境变量模式允许列表。新配置请使用 `shell_environment_policy.filters`。请勿在同一配置层中同时使用两种形式。 |
| `shell_environment_policy.inherit` | `all \| core \| none` | 创建子进程时继承环境变量的基线策略。 |
| `shell_environment_policy.set` | `map<string,string>` | 排除操作后注入的显式环境变量值。包含筛选器仍可将其移除。 |
| `show_raw_agent_reasoning` | `boolean` | 当前模型输出原始推理内容时显示该内容。 |
| `skills.bundled.enabled` | `boolean` | 加载 Codex 随附的系统技能。默认为 `true`。在受信任项目的配置中设为 `false`，即可仅对该项目禁用随附技能。 |
| `skills.config` | `array<object>` | 按名称或路径启用或禁用技能。如果多条规则匹配同一技能，以最后一条为准。 |
| `skills.config.<index>.enabled` | `boolean` | 启用或禁用指定技能。 |
| `skills.config.<index>.name` | `string` | 匹配名称与此值完全相同的所有技能。每个条目须指定 `name` 或 `path` 中的一项。 |
| `skills.config.<index>.path` | `string (path)` | 单个 `SKILL.md` 文件的绝对路径。 |
| `skills.include_instructions` | `boolean` | 将自动提供的技能指令纳入模型上下文。默认为 `true`。 |
| `skills.max_context_tokens` | `integer (positive)` | 可用技能目录的 Token 预算。默认为模型上下文窗口的 2%。显式设置的上限为 `10000` 个 Token。 |
| `sqlite_home` | `string (path)` | Codex 存放 SQLite 状态数据库的目录。该数据库用于智能体作业和其他可恢复的运行时状态。 |
| `suppress_unstable_features_warning` | `boolean` | 隐藏启用开发中功能标志时显示的警告。 |
| `thread_unload_delay_secs` | `integer (nonnegative)` | 线程处于非活动状态且没有订阅者时，应用服务器在卸载该线程前等待的秒数。设为 `0` 时，只要同时满足这两个条件就立即卸载。默认为 `60` 秒。 |
| `tool_output_token_limit` | `number` | 在历史记录中保存单次工具或函数输出的 Token 预算。 |
| `tool_suggest.disabled_tools` | `array<table>` | 禁用指定可发现连接器或插件的工具建议。每个条目使用 `type = "connector"` 或 `"plugin"`，并指定一个 `id`。 |
| `tool_suggest.discoverables` | `array<table>` | 允许为其他可发现的连接器或插件提供工具建议。每个条目使用 `type = "connector"` 或 `"plugin"`，并指定一个 `id`。 |
| `tools.web_search` | `boolean \| { context_size = "low\|medium\|high", allowed_domains = [string], location = { country, region, city, timezone } }` | 可选的网页搜索工具配置。对象形式可以设置搜索上下文大小、允许搜索的域名和用户的大致位置。这些搜索域名筛选器独立于沙盒命令的网络域名规则，不会限制连接器或 MCP 服务器。 |
| `tui` | `table` | 终端用户界面（TUI）专用选项，例如启用内联桌面通知。 |
| `tui.alternate_screen` | `auto \| always \| never` | 控制 TUI 是否使用备用屏幕，默认为 auto。在 Zellij 中，auto 会跳过备用屏幕，以保留可回滚查看的终端输出。 |
| `tui.animations` | `boolean` | 启用终端动画，包括欢迎界面、微光效果和加载指示器，默认为 true。 |
| `tui.auto_recap` | `boolean` | 终端失去焦点时自动生成对话回顾，默认为 true。设为 `false` 可禁用自动回顾，`/recap` 仍然可用。 |
| `tui.collapse_turn_details` | `boolean` | 在全屏会话记录中，汇总工具调用，并将已完成的活动折叠在对应的提示词下方。回复始终可见。默认为 `false`。 |
| `tui.disable_paste_burst` | `boolean` | 禁用 TUI 的突发粘贴检测，默认为 false。优先于旧版顶层 `disable_paste_burst` 设置。 |
| `tui.keymap.<context>.<action>` | `string \| array<string>` | 为 TUI 操作绑定快捷键。支持的上下文包括 `global`、`chat`、`composer`、`editor`、`vim_normal`、`vim_operator`、`vim_text_object`、`pager`、`list` 和 `approval`。部分编辑器操作会回退到匹配的 `tui.keymap.global` 绑定。在支持的情况下，特定上下文的绑定优先。 |
| `tui.keymap.<context>.<action> = []` | `empty array` | 解除该按键映射上下文中此操作的绑定。按键名称使用规范化字符串，例如 `ctrl-a`、`shift-enter`、`page-down` 或 `minus`。 |
| `tui.max_conversation_width` | `integer (20–65535)` | 设置对话区域和提示词输入框的最大宽度，以终端列数为单位。未设置时，Codex 使用终端的全部宽度。启用原始回滚模式时，内联输出仍按终端宽度换行。 |
| `tui.model_availability_nux.<model>` | `integer` | 以模型 Slug 为键记录的内部启动提示状态。 |
| `tui.notification_condition` | `unfocused \| always` | 控制 TUI 仅在终端失去焦点时发出通知，还是无论焦点状态如何都发出通知。默认为 `unfocused`。 |
| `tui.notification_method` | `auto \| osc9 \| bel` | 终端发送通知的方式，默认为 auto。 |
| `tui.notifications` | `boolean \| array<string>` | 启用 TUI 通知，也可仅为特定事件类型启用。 |
| `tui.presets.<digit>.input` | `string` | 可将提示词或斜杠命令存入十个预设位置（`0`–`9`）之一，通过 `/presets` 查看。文本不能为空，按 UTF-8 编码最多为 8,000 字节。不支持以 `!` 开头的 shell 命令。 |
| `tui.presets.<digit>.label` | `string` | 在选择器和快捷键提示中显示的预设名称，可选。 |
| `tui.raw_output_mode` | `boolean` | 启动 TUI 时使用原始回滚模式，便于在终端中选择和复制文本，默认为 false。您可以使用 `/raw` 或默认快捷键 `alt-r` 切换。 |
| `tui.resume_cwd` | `current \| session` | 恢复或派生会话时使用的工作目录。未设置时，如果当前目录与会话保存的目录不同，Codex 会提示您选择。 |
| `tui.show_server_version_notice` | `boolean` | 显示有关已连接应用服务器版本差异的提示，默认为 true。关闭后仍会显示兼容性错误和版本状态。 |
| `tui.show_tooltips` | `boolean` | 在 TUI 欢迎界面显示入门提示，默认为 true。 |
| `tui.status_line` | `array<string> \| null` | TUI 底部状态行项目标识符的有序列表。`null` 会禁用状态行。 |
| `tui.terminal_title` | `array<string> \| null` | 终端窗口或标签页标题项目标识符的有序列表。默认为 `["spinner", "project"]`。`null` 会禁用标题更新。 |
| `tui.theme` | `string` | 覆盖语法高亮主题，使用小写字母加连字符格式的主题名称。 |
| `tui.vim_mode_default` | `boolean` | 让编辑器启动时进入 Vim 普通模式而非插入模式，默认为 false。仍可在单个会话中使用 `/vim` 切换。 |
| `web_search` | `disabled \| cached \| indexed \| live` | 网页搜索模式，默认为 `"cached"`。cached 使用 OpenAI 维护的索引，不访问外部网页。indexed 仅允许在搜索索引控制下访问外部网页。如果使用 `--yolo` 或其他具有完全访问权限的沙盒设置，默认为 `"live"`。使用 `"live"` 可进行不受限制的实时检索，使用 `"disabled"` 可移除该工具。 |
| `windows.sandbox` | `mxc \| elevated \| unelevated` | 原生 Windows 沙盒实现。如果 MXC 不可用或托管要求禁止使用 MXC，显式选择 `mxc` 会失败。要自动选择 MXC 并支持回退，请同时设置 `features.prefer_mxc` 和一种旧版实现。 |

键名`agents`类型 / 取值`table`详细信息多智能体设置和自定义角色声明。标量设置名称为保留名称，不能用作自定义角色名。键名`agents.<name>.config_file`类型 / 取值`string (path)`详细信息该角色的 TOML 配置层路径。相对路径以声明该角色的配置文件所在目录为基准。键名`agents.<name>.description`类型 / 取值`string`详细信息Codex 选择和创建此类智能体时可见的角色说明。键名`agents.default_subagent_model`类型 / 取值`string`详细信息创建子智能体时使用的默认模型。创建时显式指定的模型优先。键名`agents.default_subagent_reasoning_effort`类型 / 取值`string`详细信息创建子智能体时使用的默认推理强度。创建时显式指定的推理强度优先。键名`agents.enabled`类型 / 取值`boolean`详细信息启用或禁用多智能体工具，默认为 true。键名`agents.interrupt_message`类型 / 取值`boolean`详细信息当智能体的一轮交互中断时，记录一条模型可见的消息，默认为 true。键名`agents.max_concurrent_threads_per_session`类型 / 取值`number`详细信息可同时打开的子智能体线程数上限，不含主线程。未设置时由 Codex 选择默认值。键名`agents.max_threads`类型 / 取值`number`详细信息`agents.max_concurrent_threads_per_session` 的旧版别名。键名`allow_login_shell`类型 / 取值`boolean`详细信息允许基于 shell 的工具使用登录 shell 语义。默认为 `true`。为 `false` 时，系统拒绝 `login = true` 请求，省略 `login` 时默认使用非登录 shell。键名`allow_symlinked_codex_home`类型 / 取值`boolean`详细信息在 macOS 上，允许位于 `$CODEX_HOME` 或其下的沙盒可写根目录跟随符号链接。Codex 仅在启动时从执行主机的 `$CODEX_HOME/config.toml` 读取此项。启用后，Codex 会信任指向该目录之外的链接目标，也会信任在两次命令执行之间发生变化的链接目标。此项不会增加可写根目录。默认为 `false`。键名`analytics.enabled`类型 / 取值`boolean`详细信息为此计算机或配置方案启用或禁用分析。设为 `false` 会禁用内置的 Statsig 指标导出器。显式配置的 OTLP 指标导出器仍会运行。未设置时使用客户端默认值。键名`approval_policy`类型 / 取值`on-request | never | { granular = { sandbox_approval = bool, rules = bool, mcp_elicitations = bool, request_permissions = bool, skill_approval = bool } }`详细信息控制 Codex 何时在执行命令前暂停并请求审批。您也可以使用 `approval_policy = { granular = { ... } }` 允许显示或自动拒绝特定类别的提示，同时让其他提示保持交互。系统不支持 `untrusted`，且已弃用 `on-failure`。交互式运行请使用 `on-request`，非交互式运行请使用 `never`。键名`approval_policy.granular.mcp_elicitations`类型 / 取值`boolean`详细信息为 `true` 时，允许显示 MCP 引导式提取提示，不会自动拒绝此类请求。键名`approval_policy.granular.request_permissions`类型 / 取值`boolean`详细信息为 `true` 时，允许显示 `request_permissions` 工具发出的提示。键名`approval_policy.granular.rules`类型 / 取值`boolean`详细信息为 `true` 时，允许显示 execpolicy 的 `prompt` 规则触发的审批提示。键名`approval_policy.granular.sandbox_approval`类型 / 取值`boolean`详细信息为 `true` 时，允许显示沙盒提权审批提示。键名`approval_policy.granular.skill_approval`类型 / 取值`boolean`详细信息为 `true` 时，允许显示技能脚本审批提示。键名`approvals_reviewer`类型 / 取值`user | auto_review`详细信息指定在 `on-request` 或细粒度审批策略下由谁审查符合条件的请求。使用 `user` 进行人工审查，或使用 `auto_review` 进行自动审查。除非配置或策略另有指定，否则 CLI 使用 `user`。在桌面端，除非您已选择某项设置或有适用的工作空间审批策略，否则 Codex 默认使用 `auto_review`。此设置不会更改沙盒。键名`apps._default.approvals_reviewer`类型 / 取值`user | auto_review`详细信息应用工具审批请求的默认审查者，可针对单个应用覆盖。省略时，应用继承顶层的 `approvals_reviewer` 值。键名`apps._default.default_tools_approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息没有应用级或工具级覆盖设置时，应用工具的默认审批行为。键名`apps._default.destructive_enabled`类型 / 取值`boolean`详细信息默认允许或拒绝标记为 `destructive_hint = true` 的应用工具。键名`apps._default.enabled`类型 / 取值`boolean`详细信息所有应用的默认启用状态，可针对单个应用覆盖。键名`apps._default.open_world_enabled`类型 / 取值`boolean`详细信息默认允许或拒绝标记为 `open_world_hint = true` 的应用工具。键名`apps.<id>.approvals_reviewer`类型 / 取值`user | auto_review`详细信息此应用的工具审批请求的审查者。覆盖 `apps._default.approvals_reviewer`。键名`apps.<id>.default_tools_approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息此应用中工具的默认审批行为，可针对单个工具覆盖。键名`apps.<id>.default_tools_enabled`类型 / 取值`boolean`详细信息此应用中工具的默认启用状态，可针对单个工具覆盖。键名`apps.<id>.destructive_enabled`类型 / 取值`boolean`详细信息允许或阻止此应用中声明 `destructive_hint = true` 的工具。键名`apps.<id>.enabled`类型 / 取值`boolean`详细信息按 ID 启用或禁用指定应用或连接器，默认为 true。键名`apps.<id>.omit_tools_from`类型 / 取值`array<string>`详细信息在 `direct`、`deferred` 或 `code_mode` 接口中隐藏此应用的工具。应用和 MCP 服务器的隐藏设置同时生效。键名`apps.<id>.open_world_enabled`类型 / 取值`boolean`详细信息允许或阻止此应用中声明 `open_world_hint = true` 的工具。键名`apps.<id>.tools.<tool>.approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息覆盖单个应用工具的审批行为。键名`apps.<id>.tools.<tool>.approvals_reviewer`类型 / 取值`user | auto_review`详细信息指定由谁审查此工具的审批请求。此设置覆盖应用级审查者设置，但仍受托管要求约束。键名`apps.<id>.tools.<tool>.enabled`类型 / 取值`boolean`详细信息覆盖单个应用工具（例如 `repos/list`）的启用状态。键名`auto_review.policy`类型 / 取值`string`详细信息用于替换默认自动审查策略的 Markdown 文本。托管的 `guardian_policy_config` 优先。空白值会被忽略。键名`background_terminal_max_timeout`类型 / 取值`number`详细信息空 `write_stdin` 轮询（后台终端轮询）的最长等待时间，以毫秒为单位。默认为 `300000`（5 分钟）。此键取代旧的 `background_terminal_timeout`。键名`browser_use.allow_history_access`类型 / 取值`boolean`详细信息设为 `false` 可限制访问浏览器历史记录。托管要求可强制执行此限制。键名`browser_use.default_origin_policy`类型 / 取值`table`详细信息浏览器来源的回退限制。支持 `access`、`uploads`、`downloads` 和 `full_cdp_access`，每项可设为 `allow` 或 `deny`。键名`browser_use.origins.<origin>`类型 / 取值`table`详细信息针对各来源的浏览器限制，字段与 `browser_use.default_origin_policy` 相同。请指定 HTTP 或 HTTPS 协议，可附加端口，不要包含路径、查询参数或片段。本地值不能放宽托管策略的拒绝规则。键名`chatgpt_base_url`类型 / 取值`string`详细信息覆盖 ChatGPT 登录流程使用的基础 URL。键名`check_for_update_on_startup`类型 / 取值`boolean`详细信息启动时检查 Codex 更新。仅在集中管理更新时设为 false。键名`cli_auth_credentials_store`类型 / 取值`file | keyring | auto | ephemeral`详细信息控制 CLI 缓存凭据的存储位置。键名`compact_prompt`类型 / 取值`string`详细信息直接在配置中覆盖历史记录压缩提示词。键名`computer_use.default_app_access`类型 / 取值`allow | deny`详细信息计算机使用功能访问原生应用时的回退策略。可以针对应用指定策略，本地配置不能放宽托管限制。键名`computer_use.macos.bundle_ids`类型 / 取值`map<string, allow | deny>`详细信息以应用包标识符为键设置 macOS 原生应用的访问权限。键名`computer_use.windows.always_allowed_app_ids`类型 / 取值`array<string>`详细信息计算机使用功能无需提示即可打开的 Windows 应用标识符。打开未列出的应用需要审批。您可以在 ChatGPT 桌面应用的计算机使用设置中移除已保存的条目。键名`computer_use.windows.aumids`类型 / 取值`map<string, allow | deny>`详细信息以应用程序用户模型 ID（AUMID）为键设置 Windows 打包应用的访问权限。键名`computer_use.windows.exes`类型 / 取值`array<table>`详细信息Windows 可执行文件的访问规则。每条规则必须包含 `publisher_name`、`product_name` 和 `access`（`allow` 或 `deny`）。`binary_name` 为可选项。键名`default_permissions`类型 / 取值`string`详细信息应用于沙盒工具调用的默认权限配置方案名称。内置方案为 `:read-only`、`:workspace` 和 `:danger-full-access`。自定义方案名称必须有匹配的 `[permissions.<name>]` 表。请勿与 `sandbox_mode` 或 `[sandbox_workspace_write]` 同时使用。键名`desktop.custom_file_handlers.<id>`类型 / 取值`table`详细信息仅适用于用户级配置。为 ChatGPT 桌面应用的打开方式菜单定义其他目标。有关示例和处理程序 ID 的限制，请参阅[添加自定义文件处理程序](config-advanced.md#add-custom-file-handlers)。键名`desktop.custom_file_handlers.<id>.args`类型 / 取值`array<string>`详细信息插入命令与文件输入之间的参数，默认为 `[]`。键名`desktop.custom_file_handlers.<id>.command`类型 / 取值`string`详细信息要检测并启动的可执行文件路径或命令名。必填。键名`desktop.custom_file_handlers.<id>.icon`类型 / 取值`string`详细信息处理程序图标的来源，可以是随应用提供的资源路径、Base64 编码的 `data:image/...` URL、文件 URI 或本地绝对路径。必填。来源不受支持时，使用默认的 VS Code 图标。键名`desktop.custom_file_handlers.<id>.input`类型 / 取值`path | json_argument | json_stdin`详细信息应用向处理程序传递文件输入的方式，默认为 `path`。键名`desktop.custom_file_handlers.<id>.label`类型 / 取值`string`详细信息打开方式菜单中的显示名称。必填。键名`desktop.custom_file_handlers.<id>.supports_ssh`类型 / 取值`boolean`详细信息为 SSH 工作空间中的文件提供此处理程序，默认为 `false`。键名`developer_instructions`类型 / 取值`string`详细信息注入会话的附加开发者指令，可选。键名`disable_paste_burst`类型 / 取值`boolean`详细信息`tui.disable_paste_burst` 的旧版回退设置。请优先使用 `[tui]` 下的设置。键名`experimental_compact_prompt_file`类型 / 取值`string (path)`详细信息从文件加载替代压缩提示词（实验性）。键名`experimental_use_unified_exec_tool`类型 / 取值`boolean`详细信息用于启用统一命令执行的旧名称。请优先使用 `[features].unified_exec` 或 `codex --enable unified_exec`。键名`features.apps`类型 / 取值`boolean`详细信息启用应用（连接器）集成（稳定功能，默认开启）。沙盒命令的网络代理及其域名允许列表不会控制应用和连接器的流量。键名`features.code_mode.direct_only_tool_namespaces`类型 / 取值`array<string>`详细信息代码模式只能通过直接工具调用使用的工具命名空间。键名`features.code_mode.enabled`类型 / 取值`boolean`详细信息启用代码模式功能配置。此功能仍在开发中，默认关闭。键名`features.code_mode.excluded_tool_namespaces`类型 / 取值`array<string>`详细信息指定代码模式要排除的工具命名空间。嵌套代码模式的工具指引不包含这些命名空间，执行器也不会提供其中的工具。键名`features.context_management.experimental_mode`类型 / 取值`boolean`详细信息实验性上下文管理设置。此功能目前不可用。键名`features.enable_request_compression`类型 / 取值`boolean`详细信息在支持的情况下使用 zstd 压缩流式请求体（稳定功能，默认开启）。键名`features.fast_mode`类型 / 取值`boolean`详细信息启用当前模型声明支持的快速模式控件（稳定功能，默认开启），独立于 `features.ultrafast_mode`。可用性仍取决于模型和账号。键名`features.gateway_setup_wizard`类型 / 取值`boolean`详细信息在 CLI 登录期间，如果用户可以选择提供方，则提供设置自定义网关的选项。默认为 `false`。请参阅[连接到网关](../enterprise/connect-to-a-gateway.md#configure-the-provider)。键名`features.goals`类型 / 取值`boolean`详细信息启用目标持久化和自动继续执行（稳定功能，默认开启）。键名`features.hooks`类型 / 取值`boolean`详细信息启用从 `hooks.json` 或内联 `[hooks]` 配置加载的生命周期钩子。`features.codex_hooks` 是已弃用的别名。键名`features.mcp_lazy_stdio_startup`类型 / 取值`boolean`详细信息对于符合条件且工具列表已缓存的 stdio MCP 服务器，Codex 会在首次调用其工具时启动服务器。默认为 `true`。设为 `false` 可改为在线程启动时启动这些服务器。键名`features.memories`类型 / 取值`boolean`详细信息启用[记忆](../customization/memories.md)功能（默认关闭）。键名`features.multi_agent`类型 / 取值`boolean`详细信息启用多智能体协作工具（`spawn_agent`、`send_input`、`resume_agent`、`wait_agent` 和 `close_agent`）。此功能已稳定，默认开启。键名`features.network_proxy`类型 / 取值`boolean | table`详细信息为沙盒命令启动网络代理（实验性功能，默认关闭）。要强制执行权限配置方案中的域名规则，必须启用此功能，除非已启用的管理员托管 `network_proxy` 要求会启动代理。设置 `domains` 等功能级策略选项时请使用表。此代理不会过滤网页搜索、应用、MCP 或其他托管工具的流量。键名`features.network_proxy.allow_local_binding`类型 / 取值`boolean`详细信息允许更广泛地访问本地或专用网络。默认为 `false`。使用确切本地 IP 地址字面量或 `localhost` 的允许规则仍可放行特定本地目标。键名`features.network_proxy.allow_upstream_proxy`类型 / 取值`boolean`详细信息允许串联环境中配置的上游代理。默认为 `true`。键名`features.network_proxy.dangerously_allow_all_unix_sockets`类型 / 取值`boolean`详细信息允许访问任意 Unix 套接字目标，不再限于允许列表。默认为 `false`。仅在严格受控的环境中使用。键名`features.network_proxy.dangerously_allow_non_loopback_proxy`类型 / 取值`boolean`详细信息允许在非回环地址上监听。默认为 `false`。启用后，localhost 以外的主机也可能访问代理监听器。键名`features.network_proxy.domains`类型 / 取值`map<string, allow | deny>`详细信息沙盒网络的域名策略。默认不设置，添加 `allow` 规则前不允许访问任何外部目标。支持精确主机名、仅匹配子域名的 `*.example.com`、匹配根域名及其子域名的 `**.example.com`，以及全局 `*` 允许规则。建议限定规则范围，因为 `*` 会广泛开放对公网的出站访问。为需要阻止的目标添加 `deny` 规则。规则冲突时 `deny` 优先。键名`features.network_proxy.enable_socks5`类型 / 取值`boolean`详细信息提供 SOCKS5 支持。默认为 `true`。键名`features.network_proxy.enable_socks5_udp`类型 / 取值`boolean`详细信息允许通过 SOCKS5 传输 UDP。默认为 `true`。键名`features.network_proxy.enabled`类型 / 取值`boolean`详细信息启用命令网络访问时，启动沙盒命令的网络代理。默认为 `false`。代理关闭时，不会强制执行权限配置方案中的域名规则。键名`features.network_proxy.proxy_url`类型 / 取值`string`详细信息沙盒网络的 HTTP 监听 URL。默认为 `"http://127.0.0.1:3128"`。键名`features.network_proxy.socks_url`类型 / 取值`string`详细信息SOCKS5 监听 URL。默认为 `"http://127.0.0.1:8081"`。键名`features.network_proxy.unix_sockets`类型 / 取值`map<string, allow | deny>`详细信息沙盒网络的 Unix 套接字策略。默认不设置。请为允许访问的套接字添加 `allow` 条目。键名`features.personality`类型 / 取值`boolean`详细信息已移除的功能标志。为保持兼容，系统接受但忽略此设置。键名`features.prefer_mxc`类型 / 取值`boolean`详细信息原生功能和策略允许时，Windows 本地执行优先使用 MXC，否则沿用已配置的旧版沙盒及其设置。独立 CLI 默认禁用此功能，桌面应用可通过发布配置启用。命令失败不会触发回退。键名`features.prevent_idle_sleep`类型 / 取值`boolean`详细信息在一轮交互执行期间防止计算机进入睡眠（实验性功能，默认关闭）。键名`features.remote_plugin`类型 / 取值`boolean`详细信息启用远程插件目录（稳定功能，默认开启）。键名`features.rollout_budget.enabled`类型 / 取值`boolean`详细信息启用运行预算跟踪。此功能仍在开发中，默认关闭。启用时必须同时设置 `limit_tokens` 和 `reminder_at_remaining_tokens`。键名`features.rollout_budget.limit_tokens`类型 / 取值`integer`详细信息运行预算跟踪使用的 Token 上限，必须为正数。启用运行预算后必须设置此项。键名`features.rollout_budget.prefill_token_weight`类型 / 取值`number`详细信息计算运行预算时用于预填充 Token 的权重，必须为有限的非负数。默认为 `1.0`。键名`features.rollout_budget.reminder_at_remaining_tokens`类型 / 取值`array<integer>`详细信息剩余的加权 Token 预算每降至一个阈值时发送一次提醒。启用运行预算跟踪时须提供此列表。每个值都必须大于零且小于 `limit_tokens`。键名`features.rollout_budget.sampling_token_weight`类型 / 取值`number`详细信息计算运行预算时用于采样 Token 的权重，必须为有限的非负数。默认为 `1.0`。键名`features.shell_snapshot`类型 / 取值`boolean`详细信息为 shell 环境创建快照，以加快重复命令的执行（稳定功能，默认开启）。键名`features.shell_tool`类型 / 取值`boolean`详细信息启用命令执行工具（稳定功能，默认开启）。键名`features.skill_mcp_dependency_install`类型 / 取值`boolean`详细信息允许提示安装技能缺少的 MCP 依赖项并执行安装（稳定功能，默认开启）。键名`features.ultrafast_mode`类型 / 取值`boolean`详细信息启用超快模式控件（稳定功能，默认开启），独立于 `features.fast_mode`。可用性仍取决于模型和账号。键名`features.unified_exec`类型 / 取值`boolean`详细信息使用可恢复的命令执行机制（稳定功能，所有平台均已启用）。用户自行禁用此功能的设置会被忽略。托管要求可以禁用可恢复进程和 `write_stdin`，此时仍可使用一次性执行的 `exec_command`。键名`features.view_image`类型 / 取值`boolean`详细信息启用内置的 `view_image` 工具以打开本地图像。默认为 `true`。键名`features.web_search`类型 / 取值`boolean`详细信息已弃用的旧版开关。请优先使用顶层 `web_search` 设置。键名`features.web_search_cached`类型 / 取值`boolean`详细信息已弃用的旧版开关。未设置 `web_search` 时，true 对应 `web_search = "cached"`。键名`features.web_search_request`类型 / 取值`boolean`详细信息已弃用的旧版开关。未设置 `web_search` 时，true 对应 `web_search = "live"`。键名`feedback.enabled`类型 / 取值`boolean`详细信息允许在各本地客户端通过 `/feedback` 提交反馈，默认为 true。键名`file_opener`类型 / 取值`vscode | vscode-insiders | windsurf | cursor | none`详细信息打开 Codex 输出中的引用时使用的 URI 方案，默认为 `vscode`。键名`forced_chatgpt_workspace_id`类型 / 取值`string (uuid)`详细信息限制 ChatGPT 仅登录到具有指定标识符的工作空间。键名`forced_login_method`类型 / 取值`chatgpt | api`详细信息限制 Codex 仅使用指定的身份验证方式。键名`goals.max_goal_token_budget`类型 / 取值`integer (positive)`详细信息设置新目标的默认 Token 预算。此值也是单个目标可请求的最大预算。省略此项则不为目标设置预算上限。键名`hide_agent_reasoning`类型 / 取值`boolean`详细信息在 TUI 和 `codex exec` 输出中隐藏推理事件。键名`history.max_bytes`类型 / 取值`number`详细信息设置后，通过丢弃最旧条目限制历史文件的大小，以字节为单位。键名`history.persistence`类型 / 取值`save-all | none`详细信息控制 Codex 是否将会话记录保存到 history.jsonl。键名`hooks`类型 / 取值`table`详细信息直接在 `config.toml` 中配置的生命周期钩子。使用与 `hooks.json` 相同的事件模式。有关示例和受支持的事件，请参阅钩子指南。键名`hooks.<Event>`类型 / 取值`array<table>`详细信息钩子事件的匹配器组，例如 `PreModelRequest`、`PostModelRequest`、`PreToolUse`、`PermissionRequest`、`PostToolUse`、`PreCompact`、`PostCompact`、`SessionStart`、`SessionEnd`、`SubagentStart`、`SubagentStop`、`UserPromptSubmit`、`Stop` 或 `Interrupt`。键名`hooks.<Event>[].hooks`类型 / 取值`array<table>`详细信息匹配器组的钩子处理程序。支持命令钩子和 MCP 工具钩子。系统会解析提示词和智能体钩子处理程序，但会跳过执行。键名`hooks.<Event>[].hooks[].additionalContextLimit`类型 / 取值`integer`详细信息每个处理程序的大致 Token 阈值。超过阈值时，系统会将过长的 `additionalContext` 保存到磁盘，并向模型显示较短的预览。默认为 `2500`。设为 `0` 时会将完整上下文直接传给模型。请参阅[处理较大的钩子输出](../hooks.md#large-hook-output)。键名`hooks.<Event>[].hooks[].async`类型 / 取值`boolean`详细信息在后台运行命令钩子，不延迟触发该钩子的操作。默认为 `false`。`SessionEnd` 始终同步运行。请参阅[在后台运行钩子](../hooks.md#run-hooks-in-the-background)。键名`hooks.<Event>[].hooks[].commandWindows`类型 / 取值`string`详细信息仅在 Windows 上覆盖命令钩子使用的命令。也接受 TOML 别名 `command_windows`。键名`instructions`类型 / 取值`string`详细信息保留供未来使用。请优先使用 `model_instructions_file` 或 `AGENTS.md`。键名`log_dir`类型 / 取值`string (path)`详细信息Codex 写入日志文件的目录，默认为 `$CODEX_HOME/log`。显式设置此目录也会开启默认关闭的 TUI 明文日志，并在该目录中生成 `codex-tui.log`。键名`marketplaces.<name>.ref`类型 / 取值`string`详细信息可选的市场 Git 分支、标签或提交。键名`marketplaces.<name>.source`类型 / 取值`string`详细信息Git 代码仓库位置或本地市场根目录。本地来源请使用绝对路径，该目录中包含 .agents/plugins/marketplace.json。键名`marketplaces.<name>.source_type`类型 / 取值`git | local`详细信息已配置插件市场的来源类型。可以在系统、云端托管、用户或受信任项目的 config.toml 中定义市场。键名`marketplaces.<name>.sparse_paths`类型 / 取值`array<string>`详细信息Git 市场的可选稀疏检出路径。请包含市场目录清单及其引用的所有本地插件目录。键名`mcp_oauth_callback_port`类型 / 取值`integer`详细信息MCP OAuth 登录期间本地 HTTP 回调服务器使用的可选全局固定端口。服务器专用的 `oauth.callback_port` 优先。两者均未设置时，Codex 会绑定到操作系统选择的临时端口。键名`mcp_oauth_callback_url`类型 / 取值`string`详细信息MCP OAuth 登录使用的可选基础回调 URL，例如开发机的入口 URL。如果授权服务器支持签发方识别，新添加的预注册客户端会直接使用此 URL。没有已保存回调的现有客户端会附加服务器专用回调 ID。如果不支持签发方识别，且预注册 MCP 服务器配置的回调缺少所需 ID，Codex 会改用此 URL 并附加该 ID。回调 URL 中的端口不会决定监听端口。键名`mcp_oauth_credentials_store`类型 / 取值`auto | file | keyring`详细信息MCP OAuth 凭据的首选存储方式。键名`mcp_optional_startup_grace_ms`类型 / 取值`integer (milliseconds)`详细信息构建初始工具目录时，等待所有可选 MCP 服务器的共用时限。默认为 `1000`。设为 `0` 时，改为按各服务器的 `startup_timeout_sec` 等待。键名`mcp_servers.<id>.args`类型 / 取值`array<string>`详细信息传给 MCP stdio 服务器启动命令的参数。键名`mcp_servers.<id>.auth`类型 / 取值`oauth | chatgpt`详细信息Codex 连接 MCP HTTP 服务器时使用的备用身份验证方式。已配置的持有者令牌和授权请求头优先。`oauth`（默认值）在有已存储的 MCP OAuth 凭据时使用这些凭据。对于受信任的第一方 ChatGPT 来源，`chatgpt` 先使用当前 ChatGPT 会话，再回退到已存储的 OAuth 凭据。如果所有凭据来源都无法提供凭据，两种模式都可以在不进行身份验证的情况下连接。键名`mcp_servers.<id>.bearer_token_env_var`类型 / 取值`string`详细信息为 MCP HTTP 服务器提供持有者令牌的环境变量。键名`mcp_servers.<id>.command`类型 / 取值`string`详细信息启动 MCP stdio 服务器的命令。键名`mcp_servers.<id>.cwd`类型 / 取值`string`详细信息MCP stdio 服务器进程的工作目录。键名`mcp_servers.<id>.default_tools_approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息此服务器上 MCP 工具的默认审批行为，可针对单个工具覆盖。键名`mcp_servers.<id>.disabled_tools`类型 / 取值`array<string>`详细信息对 MCP 服务器应用 `enabled_tools` 后生效的拒绝列表。键名`mcp_servers.<id>.enabled`类型 / 取值`boolean`详细信息无需移除配置即可禁用 MCP 服务器。键名`mcp_servers.<id>.enabled_tools`类型 / 取值`array<string>`详细信息MCP 服务器可公开的工具名称允许列表。键名`mcp_servers.<id>.env`类型 / 取值`map<string,string>`详细信息转发给 MCP stdio 服务器的环境变量。键名`mcp_servers.<id>.env_http_headers`类型 / 取值`map<string,string>`详细信息使用环境变量填充的 MCP HTTP 服务器请求头。键名`mcp_servers.<id>.env_vars`类型 / 取值`array<string | { name = string, source = "local" | "remote" }>`详细信息为 MCP stdio 服务器额外加入允许列表的环境变量。字符串条目默认为 `source = "local"`。仅当远程 stdio 由执行器提供时，才使用 `source = "remote"`。键名`mcp_servers.<id>.environment_id`类型 / 取值`string`详细信息MCP 服务器的执行环境，默认为 `local`。指定已配置执行器的 ID，即可在该环境中运行 stdio 服务器或连接可流式传输 HTTP 服务器。键名`mcp_servers.<id>.http_headers`类型 / 取值`map<string,string>`详细信息随每个 MCP HTTP 请求发送的静态 HTTP 请求头。键名`mcp_servers.<id>.http_headers_helper`类型 / 取值`string (command)`详细信息输出包含 HTTP 请求头名称和值的 JSON 对象的本地命令。仅支持本地连接的 HTTP MCP 服务器。显式指定的持有者令牌和 OAuth 凭据优先于辅助命令提供的 Authorization 请求头。键名`mcp_servers.<id>.oauth_resource`类型 / 取值`string`详细信息可选的 RFC 8707 OAuth 资源参数，在 MCP 登录时发送。键名`mcp_servers.<id>.oauth.callback_port`类型 / 取值`integer`详细信息此 MCP 服务器的固定 OAuth 回调监听端口。覆盖 `mcp_oauth_callback_port`。对于 URL 中显式指定端口的直接回环回调，请将监听端口设为相同值。键名`mcp_servers.<id>.oauth.callback_url`类型 / 取值`string`详细信息此服务器专用的 OAuth 回调 URL。如果支持签发方识别，或 URL 已以此服务器专用的回调 ID 结尾，预注册客户端会复用该 URL。否则，Codex 会在全局或默认回调 URL 后附加该 ID。没有预注册 ID 的客户端在注册时使用此回调。键名`mcp_servers.<id>.oauth.client_id`类型 / 取值`string`详细信息预先注册的 OAuth 客户端 ID，用于与此 MCP 服务器进行授权和令牌交换。键名`mcp_servers.<id>.oauth.client_secret`类型 / 取值`string`详细信息预注册客户端用于交换令牌的 OAuth 客户端密钥。必须指定非空的 `oauth.client_id`，密钥也不能为空。密钥存储在配置中。键名`mcp_servers.<id>.omit_tools_from`类型 / 取值`array<string>`详细信息在指定的模型接口中隐藏此服务器的工具。可选接口为 `direct`（初始工具）、`deferred`（工具搜索）或 `code_mode`（代码模式脚本）。要禁用工具，请使用 `disabled_tools`。空列表会清除继承的隐藏设置。键名`mcp_servers.<id>.required`类型 / 取值`boolean`详细信息要求此已启用的服务器在启动时就绪。如果使用 `startup_readiness = "catalog"`，有效的缓存目录即可满足此要求。键名`mcp_servers.<id>.scopes`类型 / 取值`array<string>`详细信息登录时请求的 OAuth 权限范围。省略时，Codex 使用初次身份验证质询中的权限范围。如果质询未提供，则使用受保护资源的元数据。键名`mcp_servers.<id>.startup_readiness`类型 / 取值`connection | catalog`详细信息默认在建立实时连接后才视为启动就绪（`connection`）。也可以使用有效的缓存工具目录满足启动就绪要求（`catalog`）。调用工具仍需实时连接。键名`mcp_servers.<id>.startup_timeout_ms`类型 / 取值`number`详细信息`startup_timeout_sec` 的别名，以毫秒为单位。键名`mcp_servers.<id>.startup_timeout_sec`类型 / 取值`number`详细信息覆盖 MCP 服务器默认的 10 秒启动超时。键名`mcp_servers.<id>.supports_parallel_tool_calls`类型 / 取值`boolean`详细信息将此服务器上的所有工具标记为可安全并行运行。仅当服务器能够处理对其所有工具的并发调用时才启用。默认为 `false`。键名`mcp_servers.<id>.tool_input_schema_max_bytes`类型 / 取值`integer (positive)`详细信息普通 MCP 工具的输入模式超过此 UTF-8 字节数时，对其进行压缩。默认值为 5,000 字节。如果显式设置此值，代码模式在呈现工具输入类型时也会使用它。键名`mcp_servers.<id>.tool_timeout_sec`类型 / 取值`number`详细信息覆盖 MCP 服务器各工具默认的 60 秒超时。键名`mcp_servers.<id>.tools.<tool>.approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息覆盖此服务器上单个 MCP 工具的审批行为。键名`mcp_servers.<id>.tools.<tool>.output_token_limit`类型 / 取值`integer (positive)`详细信息单个 MCP 工具输出的 Token 预算，尚未计入标准的 20% 序列化余量。覆盖模型对此工具的默认输出截断预算。键名`mcp_servers.<id>.url`类型 / 取值`string`详细信息MCP 可流式传输 HTTP 服务器的端点。键名`memories.consolidation_model`类型 / 取值`string`详细信息可为全局记忆整合指定其他模型。键名`memories.consolidation_service_tier`类型 / 取值`string`详细信息全局记忆整合使用的服务层级。默认为 `default`（标准）。键名`memories.disable_on_external_context`类型 / 取值`boolean`详细信息为 `true` 时，使用 MCP 工具调用、网页搜索或工具搜索等外部上下文的线程不会参与记忆生成。默认为 `false`。旧版别名为 `memories.no_memories_if_mcp_or_web_search`。键名`memories.dual_write`类型 / 取值`boolean`详细信息选择 `v1` 时，设为 `true` 可同时生成两个版本的存储，并继续读取 `v1`。选择 `v2` 时，Codex 只写入 `v2`。键名`memories.extract_model`类型 / 取值`string`详细信息可为从单个线程提取记忆指定其他模型。键名`memories.generate_memories`类型 / 取值`boolean`详细信息为 `false` 时，新建线程不会被保存为生成记忆的输入。默认为 `true`。键名`memories.max_raw_memories_for_consolidation`类型 / 取值`number`详细信息为全局整合保留的近期原始记忆数量上限。默认为 `256`，最高为 `4096`。键名`memories.max_rollout_age_days`类型 / 取值`number`详细信息可用于生成记忆的线程的最长存续天数。默认为 `30`，取值限制在 `0` 至 `90` 之间。键名`memories.max_rollouts_per_startup`类型 / 取值`number`详细信息每次启动时最多处理的候选运行记录数。默认为 `16`，最高为 `128`。键名`memories.max_unused_days`类型 / 取值`number`详细信息记忆自上次使用后仍可参与整合的最长天数。默认为 `30`，取值限制在 `0` 至 `365` 之间。键名`memories.min_rate_limit_remaining_percent`类型 / 取值`number`详细信息开始生成记忆前，Codex 速率限制窗口中必须剩余的最低额度百分比。默认为 `25`，取值限制在 `0` 至 `100` 之间。键名`memories.min_rollout_idle_hours`类型 / 取值`number`详细信息线程可用于生成记忆前必须空闲的最短时间，以小时为单位。默认为 `6`，取值限制在 `1` 至 `48` 之间。键名`memories.use_memories`类型 / 取值`boolean`详细信息为 `false` 时，Codex 不会将现有记忆注入后续会话。默认为 `true`。键名`memories.version`类型 / 取值`v1 | v2`详细信息选择本地记忆存储版本。启用记忆后，对于全新的主目录，Codex 默认使用 `v2`。如果 `$CODEX_HOME/memories/` 已存在，则默认使用 `v1`。显式设置 `dual_write = false` 会使默认版本保持为 `v1`。键名`model`类型 / 取值`string`详细信息要使用的模型，例如 `gpt-6.2-sol`。键名`model_auto_compact_token_limit`类型 / 取值`number`详细信息触发历史记录自动压缩的 Token 阈值。未设置时使用模型默认值。键名`model_auto_compact_token_limit_scope`类型 / 取值`total | body_after_prefix`详细信息控制自动压缩阈值的计数范围。`total`（默认值）计算整个当前上下文，`body_after_prefix` 仅计算从压缩窗口沿用的前缀之后新增的内容。键名`model_catalog_json`类型 / 取值`string (path)`详细信息启动时加载的 JSON 模型目录的可选路径。所选的 `$CODEX_HOME/profile-name.config.toml` 配置方案文件可以为该方案覆盖此路径。键名`model_context_window`类型 / 取值`number`详细信息当前模型的上下文窗口可容纳的 Token 数。键名`model_instructions_file`类型 / 取值`string (path)`详细信息指定替换内置指令的文件，无需使用 `AGENTS.md`。键名`model_post_turn_compact_threshold_percent`类型 / 取值`integer (0–100)`详细信息当前上下文占可用上下文窗口的比例达到此百分比时，Codex 会在给出最终回复后压缩历史记录。省略此项或设为 `0` 可禁用轮次结束时的压缩。常规自动压缩限制仍然适用。键名`model_provider`类型 / 取值`string`详细信息`model_providers` 中的提供方 ID，默认为 `openai`。键名`model_providers.<id>`类型 / 取值`table`详细信息自定义提供方定义。内置提供方 ID（`openai`、`ollama` 和 `lmstudio`）是保留标识符，不能覆盖。键名`model_providers.<id>.auth`类型 / 取值`table`详细信息为自定义提供方配置通过命令获取的持有者令牌。请勿与 `env_key`、`experimental_bearer_token` 或 `requires_openai_auth` 同时使用。键名`model_providers.<id>.auth.args`类型 / 取值`array<string>`详细信息传给令牌获取命令的参数。键名`model_providers.<id>.auth.command`类型 / 取值`string`详细信息Codex 需要持有者令牌时运行的命令。该命令必须将令牌输出到标准输出。键名`model_providers.<id>.auth.cwd`类型 / 取值`string (path)`详细信息令牌获取命令的工作目录。键名`model_providers.<id>.auth.refresh_interval_ms`类型 / 取值`number`详细信息Codex 主动刷新令牌的间隔，以毫秒为单位，默认为 300000。设为 `0` 时，仅在重试身份验证后刷新。键名`model_providers.<id>.auth.timeout_ms`类型 / 取值`number`详细信息令牌获取命令的最长运行时间，以毫秒为单位，默认为 5000。键名`model_providers.<id>.base_url`类型 / 取值`string`详细信息模型提供方的 API 基础 URL。键名`model_providers.<id>.capabilities.external_web_access`类型 / 取值`boolean`详细信息提供方托管的网页搜索能否实时访问互联网。省略时沿用提供方默认设置。模型和当前轮次的设置可能进一步限制访问。键名`model_providers.<id>.capabilities.remote_compaction`类型 / 取值`unsupported | v2`详细信息提供方的压缩协议。`unsupported` 使用本地压缩，`v2` 通过 Responses 发送压缩触发请求。省略时沿用提供方默认设置。模型和当前轮次的设置可能进一步限制支持范围。键名`model_providers.<id>.env_http_headers`类型 / 取值`map<string,string>`详细信息从已有的环境变量中读取值并填充的 HTTP 请求头。键名`model_providers.<id>.env_key`类型 / 取值`string`详细信息用于提供模型提供方 API 密钥的环境变量。键名`model_providers.<id>.env_key_instructions`类型 / 取值`string`详细信息有关设置提供方 API 密钥的可选说明。键名`model_providers.<id>.experimental_bearer_token`类型 / 取值`string`详细信息直接指定提供方的持有者令牌。不建议使用，请使用 `env_key`。键名`model_providers.<id>.gateway_oauth.credential_export`类型 / 取值`table`详细信息使用命令获取网关凭据。将 `command` 设为一个可执行文件，该文件运行时须输出一个访问令牌。可选字段为 `args` 和 `timeout_ms`（默认为 `30000`）。使用此表时，请省略 OAuth 客户端 ID 和端点设置。键名`model_providers.<id>.gateway_oauth.device_authorization_url`类型 / 取值`string`详细信息可选的设备授权端点，用于通过 SSH 或在没有浏览器的终端中登录网关。键名`model_providers.<id>.gateway_oauth.openai_delivery`类型 / 取值`table`详细信息通过自定义请求头发送提供方选定的凭据，并保留原有的授权方案。将 `kind` 设为 `"header"`，将 `name` 设为尚未使用的请求头名称。使用此选项时，请同时设置 `requires_openai_auth = true`，并在 `Authorization` 请求头中发送网关令牌。键名`model_providers.<id>.http_headers`类型 / 取值`map<string,string>`详细信息添加到提供方请求的静态 HTTP 请求头。键名`model_providers.<id>.model_catalog_url`类型 / 取值`string`详细信息Codex 原生模型目录的完整 URL。如果该 URL 的协议、主机和端口均与 `base_url` 相同，Codex 可以使用现有的网关 OAuth 凭据获取该目录。省略时沿用提供方的默认模型发现机制。键名`model_providers.<id>.name`类型 / 取值`string`详细信息自定义模型提供方的显示名称。键名`model_providers.<id>.query_params`类型 / 取值`map<string,string>`详细信息附加到提供方请求的查询参数。键名`model_providers.<id>.request_max_retries`类型 / 取值`number`详细信息向提供方发送 HTTP 请求时的重试次数，默认为 4。键名`model_providers.<id>.requires_openai_auth`类型 / 取值`boolean`详细信息提供方是否使用 OpenAI 身份验证，默认为 false。键名`model_providers.<id>.stream_idle_timeout_ms`类型 / 取值`number`详细信息SSE 流的空闲超时时间，以毫秒为单位，默认为 300000。键名`model_providers.<id>.stream_max_retries`类型 / 取值`number`详细信息SSE 流中断后的重试次数，默认为 5。键名`model_providers.<id>.supports_standalone_web_search`类型 / 取值`boolean`详细信息声明支持兼容的独立网页搜索端点，默认为 false。独立搜索仍在开发中，默认关闭。提供方兼容此功能并不会自动启用它。键名`model_providers.<id>.supports_websockets`类型 / 取值`boolean`详细信息提供方是否支持 Responses API 的 WebSocket 传输方式。键名`model_providers.<id>.wire_api`类型 / 取值`responses`详细信息提供方使用的协议。唯一支持的值是 `responses`，也是省略此项时的默认值。键名`model_providers.amazon-bedrock.aws.profile`类型 / 取值`string`详细信息内置 `amazon-bedrock` 提供方使用的 AWS 配置方案名称。键名`model_providers.amazon-bedrock.aws.region`类型 / 取值`string`详细信息内置 `amazon-bedrock` 提供方使用的 AWS 区域。键名`model_providers.gcp.base_url`类型 / 取值`string`详细信息覆盖内置的 Google Cloud Vertex AI 端点。未设置时，Codex 根据项目 ID 和位置构建端点。键名`model_providers.gcp.credential_file`类型 / 取值`string (absolute path)`详细信息Google 应用默认凭据（ADC）文件的路径。仅对提供方的身份验证命令覆盖 `GOOGLE_APPLICATION_CREDENTIALS`。键名`model_providers.gcp.location`类型 / 取值`string`详细信息Vertex AI 端点使用的 Google Cloud 位置。优先于 `GOOGLE_CLOUD_LOCATION`。默认为 `global`。键名`model_providers.gcp.project_id`类型 / 取值`string`详细信息Vertex AI 端点使用的 Google Cloud 项目 ID。优先于 `GOOGLE_CLOUD_PROJECT`。键名`model_reasoning_effort`类型 / 取值`string`详细信息所选模型声明支持的推理强度，例如 `low`、`medium`、`high`、`xhigh`、`max` 或 `ultra`。可用级别取决于模型和客户端。键名`model_reasoning_summary`类型 / 取值`auto | concise | detailed | none`详细信息选择推理摘要的详细程度，或完全禁用摘要。键名`model_verbosity`类型 / 取值`low | medium | high`详细信息可覆盖 GPT-5 Responses API 的输出详细程度。未设置时使用所选模型或预设的默认值。键名`notice.hide_full_access_warning`类型 / 取值`boolean`详细信息记录用户是否已确认完全访问权限警告。键名`notice.hide_gpt-5.1-codex-max_migration_prompt`类型 / 取值`boolean`详细信息记录用户是否已确认 gpt-5.1-codex-max 迁移提示。键名`notice.hide_gpt5_1_migration_prompt`类型 / 取值`boolean`详细信息记录用户是否已确认 GPT-5.1 迁移提示。键名`notice.hide_rate_limit_model_nudge`类型 / 取值`boolean`详细信息记录用户是否已关闭达到速率限制时切换模型的提醒。键名`notice.hide_world_writable_warning`类型 / 取值`boolean`详细信息记录用户是否已确认 Windows 目录对所有用户可写的警告。键名`notice.model_migrations`类型 / 取值`map<string,string>`详细信息以旧模型到新模型的映射记录已确认的模型迁移。键名`notify`类型 / 取值`array<string>`详细信息发送通知时调用的命令，接收 Codex 提供的 JSON 数据。键名`openai_base_url`类型 / 取值`string`详细信息覆盖内置 `openai` 模型提供方的基础 URL。键名`oss_provider`类型 / 取值`lmstudio | ollama`详细信息使用 `--oss` 运行时的默认本地提供方。未设置时，默认提示您选择。键名`otel.environment`类型 / 取值`string`详细信息附加到所发送 OpenTelemetry 事件的环境标签，默认为 `dev`。键名`otel.exporter`类型 / 取值`none | otlp-http | otlp-grpc`详细信息选择 OpenTelemetry 导出器并提供所需的端点元数据。键名`otel.exporter.<id>.endpoint`类型 / 取值`string`详细信息OTEL 日志的导出器端点。键名`otel.exporter.<id>.headers`类型 / 取值`map<string,string>`详细信息随 OTEL 导出器请求发送的静态请求头。键名`otel.exporter.<id>.protocol`类型 / 取值`binary | json`详细信息OTLP/HTTP 导出器使用的协议。键名`otel.exporter.<id>.tls.ca-certificate`类型 / 取值`string`详细信息OTEL 导出器建立 TLS 连接时使用的 CA 证书路径。键名`otel.exporter.<id>.tls.client-certificate`类型 / 取值`string`详细信息OTEL 导出器建立 TLS 连接时使用的客户端证书路径。键名`otel.exporter.<id>.tls.client-private-key`类型 / 取值`string`详细信息OTEL 导出器建立 TLS 连接时使用的客户端私钥路径。键名`otel.headers_helper`类型 / 取值`string`详细信息以 JSON 格式返回 OTLP/HTTP 请求头的命令。项目设置和托管导出器均无法使用此用户级设置。键名`otel.headers_helper_refresh_interval_ms`类型 / 取值`integer (positive)`详细信息请求头辅助程序的刷新间隔，以毫秒为单位。默认值为 1740000（29 分钟）。键名`otel.log_agent_responses`类型 / 取值`boolean`详细信息将主智能体及其创建的子智能体的最终回复文本发送到已配置的 OTLP 日志导出器。默认为 `false`。回复文本可能包含敏感数据，每条回复最多导出 64 KiB。键名`otel.log_guardian_assessments`类型 / 取值`boolean`详细信息将已完成的自动审批审查发送到已配置的 OTLP 日志导出器。默认为 `false`。审查理由可能包含敏感数据，每条理由最多导出 64 KiB。键名`otel.log_sse_deltas`类型 / 取值`boolean`详细信息在日志中记录名称以 `.delta` 结尾且成功发送的服务器发送事件。默认为 `true`。设为 `false` 可跳过这些日志条目。Codex 仍会记录错误、完成事件和指标。键名`otel.log_user_prompt`类型 / 取值`boolean`详细信息主动启用随 OpenTelemetry 日志导出原始用户提示词的功能。键名`otel.metrics_exporter`类型 / 取值`none | statsig | otlp-http | otlp-grpc`详细信息选择 OpenTelemetry 指标导出器。默认导出器 `statsig` 遵循 `analytics.enabled` 设置。显式配置的 OTLP 导出器独立于此设置运行。设为 `none` 可禁用指标导出。键名`otel.span_attributes`类型 / 取值`map<string,string>`详细信息为每个导出的追踪跨度添加字符串属性。键名`otel.tool_result.max_bytes`类型 / 取值`integer (nonnegative)`详细信息每条工具结果可写入日志的最大 UTF-8 字节数，不含截断提示。默认为 `2048`。此设置仅影响日志中记录的输出。键名`otel.trace_exporter`类型 / 取值`none | otlp-http | otlp-grpc`详细信息选择 OpenTelemetry 追踪导出器并提供所需的端点元数据。键名`otel.trace_exporter.<id>.endpoint`类型 / 取值`string`详细信息OTEL 日志的追踪导出器端点。键名`otel.trace_exporter.<id>.headers`类型 / 取值`map<string,string>`详细信息随 OTEL 追踪导出器请求发送的静态请求头。键名`otel.trace_exporter.<id>.protocol`类型 / 取值`binary | json`详细信息OTLP/HTTP 追踪导出器使用的协议。键名`otel.trace_exporter.<id>.tls.ca-certificate`类型 / 取值`string`详细信息OTEL 追踪导出器建立 TLS 连接时使用的 CA 证书路径。键名`otel.trace_exporter.<id>.tls.client-certificate`类型 / 取值`string`详细信息OTEL 追踪导出器建立 TLS 连接时使用的客户端证书路径。键名`otel.trace_exporter.<id>.tls.client-private-key`类型 / 取值`string`详细信息OTEL 追踪导出器建立 TLS 连接时使用的客户端私钥路径。键名`otel.tracestate`类型 / 取值`map<string,map<string,string>>`详细信息传播追踪上下文时，设置 W3C tracestate 成员的字段。每个成员将字段名映射到字符串值。键名`permissions.<name>.description`类型 / 取值`string`详细信息供读者查看的命名配置方案说明。配置方案不会通过 `extends` 继承父方案的说明。键名`permissions.<name>.extends`类型 / 取值`string`详细信息可选的父配置方案，先于此命名方案应用。可设为另一个命名方案、`:read-only` 或 `:workspace`。系统会拒绝 `:danger-full-access`、未定义的父方案和循环继承。键名`permissions.<name>.filesystem`类型 / 取值`table`详细信息命名的文件系统权限配置方案。每个键均为绝对路径或特殊标记，例如 `:minimal` 或 `:workspace_roots`。键名`permissions.<name>.filesystem.":workspace_roots".<subpath-or-glob>`类型 / 取值`"read" | "write" | "deny"`详细信息相对于每个生效的工作空间根目录限定文件系统访问范围。使用 `"."` 表示根目录本身。对于 `"**/*.env"` 等 glob 子路径，可使用 `"deny"` 禁止读取。键名`permissions.<name>.filesystem.<path-or-glob>`类型 / 取值`"read" | "write" | "deny" | table`详细信息为路径、glob 模式或特殊标记直接授予访问权限，或在该根目录下限定嵌套条目的作用范围。使用 `"deny"` 禁止读取匹配的路径。键名`permissions.<name>.filesystem.glob_scan_max_depth`类型 / 取值`number`详细信息在沙盒启动前为匹配项创建快照的平台上，展开禁止读取的 glob 模式时的最大深度。设置后必须至少为 `1`。键名`permissions.<name>.network.allow_local_binding`类型 / 取值`boolean`详细信息允许通过沙盒网络更广泛地访问本地或专用网络。即使此项保持为 `false`，使用确切本地 IP 地址字面量或 `localhost` 的允许规则仍可放行特定本地目标。键名`permissions.<name>.network.allow_upstream_proxy`类型 / 取值`boolean`详细信息允许沙盒网络串联其他上游代理。键名`permissions.<name>.network.dangerously_allow_all_unix_sockets`类型 / 取值`boolean`详细信息允许访问任意 Unix 套接字目标，取代默认的受限目标集合。仅在严格受控的环境中使用。键名`permissions.<name>.network.dangerously_allow_non_loopback_proxy`类型 / 取值`boolean`详细信息允许沙盒网络监听器绑定非回环地址。启用后，localhost 以外的主机也可能访问监听器。键名`permissions.<name>.network.domains`类型 / 取值`table`详细信息沙盒命令的域名规则。仅在 `features.network_proxy` 或已启用的管理员托管网络要求启动代理时强制执行。支持精确主机名、`*.example.com`、`**.example.com` 和全局 `*` 允许规则。`deny` 优先。不会限制网页搜索、应用或 MCP 服务器。键名`permissions.<name>.network.domains.<pattern>`类型 / 取值`allow | deny`详细信息允许或拒绝精确主机名或限定范围的通配符模式，例如 `*.example.com` 或 `**.example.com`。键名`permissions.<name>.network.enable_socks5`类型 / 取值`boolean`详细信息此权限配置方案启用沙盒网络时提供 SOCKS5 支持。键名`permissions.<name>.network.enable_socks5_udp`类型 / 取值`boolean`详细信息启用后，允许通过 SOCKS5 监听器传输 UDP。键名`permissions.<name>.network.enabled`类型 / 取值`boolean`详细信息允许此权限配置方案中的命令访问网络。此设置不会启动网络代理。如果未启用 `features.network_proxy`，也没有已启用的管理员托管网络要求，命令将直接访问网络，配置方案中的域名规则不会强制执行。键名`permissions.<name>.network.mode`类型 / 取值`limited | full`详细信息子进程流量使用的网络代理模式。键名`permissions.<name>.network.proxy_url`类型 / 取值`string`详细信息此权限配置方案启用沙盒网络时使用的 HTTP 监听 URL。键名`permissions.<name>.network.socks_url`类型 / 取值`string`详细信息此权限配置方案使用的 SOCKS5 代理端点。键名`permissions.<name>.network.unix_sockets`类型 / 取值`table`详细信息覆盖沙盒网络的 Unix 套接字允许列表。以套接字路径为键，使用 `allow` 添加路径，使用 `deny` 拒绝路径。键名`permissions.<name>.network.unix_sockets.<path>`类型 / 取值`allow | deny`详细信息使用 `allow` 将 Unix 套接字绝对路径加入实际生效的允许列表，或使用 `deny` 拒绝该路径。被拒绝的条目不会出现在生效的允许列表中。键名`permissions.<name>.workspace_roots`类型 / 取值`table`详细信息配置方案定义的工作空间根目录，与会话运行时的工作空间根目录一起适用 `:workspace_roots` 文件系统规则。键名`permissions.<name>.workspace_roots.<path>`类型 / 取值`boolean`详细信息为 `true` 时，将该路径加入配置方案的工作空间根目录集合。已禁用的条目不生效。键名`personality`类型 / 取值`none | friendly | pragmatic`详细信息已弃用的兼容性设置。`friendly` 和 `pragmatic` 不再用于选择风格。`none` 会从模型指令中省略内置的个性部分，显式覆盖的指令不受影响。键名`plan_mode_reasoning_effort`类型 / 取值`string`详细信息使用所选模型支持的级别单独覆盖规划模式的推理强度。未设置时，规划模式使用其内置预设的默认值。键名`plugins._default.enabled`类型 / 取值`boolean`详细信息设置已安装插件的默认启用状态。对于来源已启用的插件，显式设置 `plugins.<plugin>.enabled` 可覆盖此默认值。省略此表可沿用来源或账号的启用设置。键名`plugins.<plugin>.enabled`类型 / 取值`boolean`详细信息使用 `plugin-name@marketplace-name` 键启用或禁用本地市场插件。此设置从合并后生效的配置中读取，受信任项目的设置可覆盖用户、云端托管和系统默认值。刷新市场时，即使已配置的插件处于禁用状态，仍可能安装或刷新这些插件。此设置不会覆盖由工作空间管理的启用状态。键名`plugins.<plugin>.mcp_servers.<server>.default_tools_approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息插件提供的 MCP 服务器上工具的默认审批行为。键名`plugins.<plugin>.mcp_servers.<server>.disabled_tools`类型 / 取值`array<string>`详细信息对插件提供的 MCP 服务器应用 `enabled_tools` 后生效的拒绝列表。键名`plugins.<plugin>.mcp_servers.<server>.enabled`类型 / 取值`boolean`详细信息无需更改插件清单，即可启用或禁用已安装插件随附的 MCP 服务器。键名`plugins.<plugin>.mcp_servers.<server>.enabled_tools`类型 / 取值`array<string>`详细信息插件提供的 MCP 服务器可公开的工具允许列表。键名`plugins.<plugin>.mcp_servers.<server>.tools.<tool>.approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息覆盖插件提供的单个 MCP 工具的审批行为。键名`project_doc_fallback_filenames`类型 / 取值`array<string>`详细信息缺少 `AGENTS.md` 时尝试读取的其他文件名。键名`project_doc_max_bytes`类型 / 取值`number`详细信息构建项目指令时从 `AGENTS.md` 读取的最大字节数。键名`project_root_markers`类型 / 取值`array<string>`详细信息标记项目根目录的文件名列表。向上搜索父目录以确定项目根目录时使用。键名`projects.<path>.trust_level`类型 / 取值`string`详细信息将项目或工作树标记为受信任或不受信任（`"trusted"` | `"untrusted"`）。对于不受信任的项目，系统会跳过项目级 `.codex/` 配置层，包括项目本地的配置、钩子和规则。键名`review_model`类型 / 取值`string`详细信息可为 `/review` 指定其他模型，默认使用当前会话的模型。键名`sandbox_mode`类型 / 取值`read-only | workspace-write | danger-full-access`详细信息命令执行期间控制文件系统和网络访问的沙盒策略。键名`sandbox_workspace_write.exclude_slash_tmp`类型 / 取值`boolean`详细信息在 workspace-write 模式下，从可写根目录中排除 `/tmp`。键名`sandbox_workspace_write.exclude_tmpdir_env_var`类型 / 取值`boolean`详细信息在 workspace-write 模式下，从可写根目录中排除 `$TMPDIR`。键名`sandbox_workspace_write.network_access`类型 / 取值`boolean`详细信息允许 workspace-write 沙盒内的出站网络访问。键名`sandbox_workspace_write.writable_roots`类型 / 取值`array<string>`详细信息`sandbox_mode = "workspace-write"` 时额外允许写入的根目录。键名`service_tier`类型 / 取值`string`详细信息新一轮交互的首选服务层级。请使用 `fast` 或当前模型声明支持的其他层级。`fast` 对应请求值 `priority`。键名`shell_environment_policy.exclude`类型 / 取值`array<string>`详细信息旧版环境变量排除模式。新配置请使用 `shell_environment_policy.filters`。请勿在同一配置层中同时使用两种形式。键名`shell_environment_policy.experimental_use_profile`类型 / 取值`boolean`详细信息创建子进程时使用用户的 shell 配置文件。键名`shell_environment_policy.filters`类型 / 取值`map<string, include | exclude>`详细信息按模式筛选环境变量的标准配置，不区分大小写。包含条目构成允许列表，无法恢复已排除的值。显式 `set` 值在排除后应用。请勿在同一配置层中将筛选器与旧版 `exclude` 或 `include_only` 数组同时使用。键名`shell_environment_policy.ignore_default_excludes`类型 / 取值`boolean`详细信息在其他筛选器运行前保留名称包含 KEY、SECRET 或 TOKEN 的变量，默认为 true。设为 false 可自动排除名称表明可能含有密钥的变量。键名`shell_environment_policy.include_only`类型 / 取值`array<string>`详细信息旧版环境变量模式允许列表。新配置请使用 `shell_environment_policy.filters`。请勿在同一配置层中同时使用两种形式。键名`shell_environment_policy.inherit`类型 / 取值`all | core | none`详细信息创建子进程时继承环境变量的基线策略。键名`shell_environment_policy.set`类型 / 取值`map<string,string>`详细信息排除操作后注入的显式环境变量值。包含筛选器仍可将其移除。键名`show_raw_agent_reasoning`类型 / 取值`boolean`详细信息当前模型输出原始推理内容时显示该内容。键名`skills.bundled.enabled`类型 / 取值`boolean`详细信息加载 Codex 随附的系统技能。默认为 `true`。在受信任项目的配置中设为 `false`，即可仅对该项目禁用随附技能。键名`skills.config`类型 / 取值`array<object>`详细信息按名称或路径启用或禁用技能。如果多条规则匹配同一技能，以最后一条为准。键名`skills.config.<index>.enabled`类型 / 取值`boolean`详细信息启用或禁用指定技能。键名`skills.config.<index>.name`类型 / 取值`string`详细信息匹配名称与此值完全相同的所有技能。每个条目须指定 `name` 或 `path` 中的一项。键名`skills.config.<index>.path`类型 / 取值`string (path)`详细信息单个 `SKILL.md` 文件的绝对路径。键名`skills.include_instructions`类型 / 取值`boolean`详细信息将自动提供的技能指令纳入模型上下文。默认为 `true`。键名`skills.max_context_tokens`类型 / 取值`integer (positive)`详细信息可用技能目录的 Token 预算。默认为模型上下文窗口的 2%。显式设置的上限为 `10000` 个 Token。键名`sqlite_home`类型 / 取值`string (path)`详细信息Codex 存放 SQLite 状态数据库的目录。该数据库用于智能体作业和其他可恢复的运行时状态。键名`suppress_unstable_features_warning`类型 / 取值`boolean`详细信息隐藏启用开发中功能标志时显示的警告。键名`thread_unload_delay_secs`类型 / 取值`integer (nonnegative)`详细信息线程处于非活动状态且没有订阅者时，应用服务器在卸载该线程前等待的秒数。设为 `0` 时，只要同时满足这两个条件就立即卸载。默认为 `60` 秒。键名`tool_output_token_limit`类型 / 取值`number`详细信息在历史记录中保存单次工具或函数输出的 Token 预算。键名`tool_suggest.disabled_tools`类型 / 取值`array<table>`详细信息禁用指定可发现连接器或插件的工具建议。每个条目使用 `type = "connector"` 或 `"plugin"`，并指定一个 `id`。键名`tool_suggest.discoverables`类型 / 取值`array<table>`详细信息允许为其他可发现的连接器或插件提供工具建议。每个条目使用 `type = "connector"` 或 `"plugin"`，并指定一个 `id`。键名`tools.web_search`类型 / 取值`boolean | { context_size = "low|medium|high", allowed_domains = [string], location = { country, region, city, timezone } }`详细信息可选的网页搜索工具配置。对象形式可以设置搜索上下文大小、允许搜索的域名和用户的大致位置。这些搜索域名筛选器独立于沙盒命令的网络域名规则，不会限制连接器或 MCP 服务器。键名`tui`类型 / 取值`table`详细信息终端用户界面（TUI）专用选项，例如启用内联桌面通知。键名`tui.alternate_screen`类型 / 取值`auto | always | never`详细信息控制 TUI 是否使用备用屏幕，默认为 auto。在 Zellij 中，auto 会跳过备用屏幕，以保留可回滚查看的终端输出。键名`tui.animations`类型 / 取值`boolean`详细信息启用终端动画，包括欢迎界面、微光效果和加载指示器，默认为 true。键名`tui.auto_recap`类型 / 取值`boolean`详细信息终端失去焦点时自动生成对话回顾，默认为 true。设为 `false` 可禁用自动回顾，`/recap` 仍然可用。键名`tui.collapse_turn_details`类型 / 取值`boolean`详细信息在全屏会话记录中，汇总工具调用，并将已完成的活动折叠在对应的提示词下方。回复始终可见。默认为 `false`。键名`tui.disable_paste_burst`类型 / 取值`boolean`详细信息禁用 TUI 的突发粘贴检测，默认为 false。优先于旧版顶层 `disable_paste_burst` 设置。键名`tui.keymap.<context>.<action>`类型 / 取值`string | array<string>`详细信息为 TUI 操作绑定快捷键。支持的上下文包括 `global`、`chat`、`composer`、`editor`、`vim_normal`、`vim_operator`、`vim_text_object`、`pager`、`list` 和 `approval`。部分编辑器操作会回退到匹配的 `tui.keymap.global` 绑定。在支持的情况下，特定上下文的绑定优先。键名`tui.keymap.<context>.<action> = []`类型 / 取值`empty array`详细信息解除该按键映射上下文中此操作的绑定。按键名称使用规范化字符串，例如 `ctrl-a`、`shift-enter`、`page-down` 或 `minus`。键名`tui.max_conversation_width`类型 / 取值`integer (20–65535)`详细信息设置对话区域和提示词输入框的最大宽度，以终端列数为单位。未设置时，Codex 使用终端的全部宽度。启用原始回滚模式时，内联输出仍按终端宽度换行。键名`tui.model_availability_nux.<model>`类型 / 取值`integer`详细信息以模型 Slug 为键记录的内部启动提示状态。键名`tui.notification_condition`类型 / 取值`unfocused | always`详细信息控制 TUI 仅在终端失去焦点时发出通知，还是无论焦点状态如何都发出通知。默认为 `unfocused`。键名`tui.notification_method`类型 / 取值`auto | osc9 | bel`详细信息终端发送通知的方式，默认为 auto。键名`tui.notifications`类型 / 取值`boolean | array<string>`详细信息启用 TUI 通知，也可仅为特定事件类型启用。键名`tui.presets.<digit>.input`类型 / 取值`string`详细信息可将提示词或斜杠命令存入十个预设位置（`0`–`9`）之一，通过 `/presets` 查看。文本不能为空，按 UTF-8 编码最多为 8,000 字节。不支持以 `!` 开头的 shell 命令。键名`tui.presets.<digit>.label`类型 / 取值`string`详细信息在选择器和快捷键提示中显示的预设名称，可选。键名`tui.raw_output_mode`类型 / 取值`boolean`详细信息启动 TUI 时使用原始回滚模式，便于在终端中选择和复制文本，默认为 false。您可以使用 `/raw` 或默认快捷键 `alt-r` 切换。键名`tui.resume_cwd`类型 / 取值`current | session`详细信息恢复或派生会话时使用的工作目录。未设置时，如果当前目录与会话保存的目录不同，Codex 会提示您选择。键名`tui.show_server_version_notice`类型 / 取值`boolean`详细信息显示有关已连接应用服务器版本差异的提示，默认为 true。关闭后仍会显示兼容性错误和版本状态。键名`tui.show_tooltips`类型 / 取值`boolean`详细信息在 TUI 欢迎界面显示入门提示，默认为 true。键名`tui.status_line`类型 / 取值`array<string> | null`详细信息TUI 底部状态行项目标识符的有序列表。`null` 会禁用状态行。键名`tui.terminal_title`类型 / 取值`array<string> | null`详细信息终端窗口或标签页标题项目标识符的有序列表。默认为 `["spinner", "project"]`。`null` 会禁用标题更新。键名`tui.theme`类型 / 取值`string`详细信息覆盖语法高亮主题，使用小写字母加连字符格式的主题名称。键名`tui.vim_mode_default`类型 / 取值`boolean`详细信息让编辑器启动时进入 Vim 普通模式而非插入模式，默认为 false。仍可在单个会话中使用 `/vim` 切换。键名`web_search`类型 / 取值`disabled | cached | indexed | live`详细信息网页搜索模式，默认为 `"cached"`。cached 使用 OpenAI 维护的索引，不访问外部网页。indexed 仅允许在搜索索引控制下访问外部网页。如果使用 `--yolo` 或其他具有完全访问权限的沙盒设置，默认为 `"live"`。使用 `"live"` 可进行不受限制的实时检索，使用 `"disabled"` 可移除该工具。键名`windows.sandbox`类型 / 取值`mxc | elevated | unelevated`详细信息原生 Windows 沙盒实现。如果 MXC 不可用或托管要求禁止使用 MXC，显式选择 `mxc` 会失败。要自动选择 MXC 并支持回退，请同时设置 `features.prefer_mxc` 和一种旧版实现。 

`config.toml` 的最新 JSON 模式可在[此处查看](https://learn.chatgpt.com/codex/config-schema.json)。

要在 VS Code 或 Cursor 中编辑 `config.toml` 时使用自动补全和诊断功能，您可以安装 [Even Better TOML](https://marketplace.visualstudio.com/items?itemName=tamasfe.even-better-toml) 扩展程序，然后将下面这一行添加到 `config.toml` 顶部。

````
#:schema https://developers.openai.com/codex/config-schema.json
````

请注意，Codex 已弃用 `experimental_instructions_file`。请在现有配置中将此键重命名为 `model_instructions_file`。

<a name="section-7"></a>

## `requirements.toml`

`requirements.toml` 是由管理员强制执行的配置文件，用于约束涉及安全的设置，用户无法覆盖这些约束。有关详情、文件位置和示例，请参阅[管理员强制执行的要求](../enterprise/managed-configuration.md#admin-enforced-requirements-requirementstoml)。

对于 ChatGPT Business 和 Enterprise 用户，Codex 还可以应用从云端获取的要求。有关优先级的详细信息，请参阅安全页面。要通过您自己的 HTTPS 端点提供 CLI 策略，请参阅[为团队自行托管 Codex 配置](../enterprise/configuration-server.md)。

使用 `[features]` 表可在 `requirements.toml` 中固定运行时功能标志的值，键名与 `config.toml` 使用的规范键名相同。要求中还可以包含文档列出但不适用于 `config.toml` 的应用专用键。省略的键不受约束。

部分托管要求会强制使用确切的配置值，而不是指定允许列表。用户无法覆盖强制指定的路径、更新偏好、登录 shell 策略或反馈设置。

请将 `allowed_sandbox_modes` 与 `sandbox_mode` 搭配使用。如果部署使用权限配置方案，请将 `allowed_permission_profiles` 与托管的 `default_permissions` 搭配使用。

`untrusted` 仍可作为 `allowed_approval_policies` 的条目，允许 Codex 在项目使用 `trust_level = "untrusted"` 时采用由此推导出的更严格审批行为。此条目不允许显式设置 `approval_policy = "untrusted"`。

`[models.new_thread]` 表提供托管默认值，但不强制执行。如果您通过 `--model`、`--config` 或 `--profile` 显式覆盖模型或推理强度，Codex 会同时忽略 `model` 和 `model_reasoning_effort` 这两个字段在 `[models.new_thread]` 中的值。`service_tier` 独立生效。

浏览器相关要求分别控制三类操作。`in_app_browser` 控制用户直接打开和操作的浏览器面板。`browser_use` 控制智能体在浏览器中执行的操作。`computer_use` 控制智能体在原生桌面应用中执行的操作。

浏览器和计算机使用功能的嵌套策略值本身不会授予访问权限。针对特定来源或应用的 `allow` 可以覆盖同一策略来源中的回退值，但仍需通过常规功能、审批和其他策略检查。当托管要求和 `config.toml` 同时适用时，任一来源的 `deny` 均优先。

| 键名 | 类型 / 取值 | 详细信息 |
| --- | --- | --- |
| `additional_developer_instructions` | `string` | 以单独的开发者消息添加的托管开发者指令。如果指令连同上下文标记的估算长度超过 10,000 个 Token，Codex 会拒绝该指令。 |
| `allow_appshots` | `boolean` | 设为 `false` 可为受管理用户禁用应用快照。省略时，应用快照不受此要求约束，遵循产品常规可用性条件。 |
| `allow_browser_and_computer_use` | `boolean` | 设为 `false` 可同时阻止智能体操作浏览器和通过计算机使用功能操作原生应用。设为 `true` 或省略此项不会启用这两项功能，其他功能、策略和审批检查仍然适用。 |
| `allow_local` | `boolean` | 设为 `false` 可阻止 Codex 在加载这些要求的设备上启动会话。即使会话中的命令将在远程执行，此限制也同样适用。省略此项时，此要求不限制本地会话。 |
| `allow_login_shell` | `boolean` | 强制指定 shell 工具能否启动登录 shell。 |
| `allow_managed_hooks_only` | `boolean` | 为 `true` 时，Codex 会跳过用户、项目、会话和插件钩子，但仍允许来自 `requirements.toml` 和其他托管配置层的托管钩子。 |
| `allow_remote_control` | `boolean` | 设为 `false` 可为受管理用户禁用设备远程控制。省略时，设备远程控制不受此要求约束，遵循产品常规可用性条件。 |
| `allowed_approval_policies` | `array<string>` | 允许的审批策略，例如 `on-request`、`never` 和 `granular`。加入 `untrusted` 可允许 Codex 为不受信任的项目推导出更严格的策略。无法通过 `approval_policy` 直接选择此值。 |
| `allowed_approvals_reviewers` | `array<string>` | `approvals_reviewer` 允许的值，例如 `user` 和 `auto_review`。 |
| `allowed_chatgpt_workspaces` | `array<string>` | 将 ChatGPT 登录（包括使用 Codex 访问令牌登录）限制在所列 ID 对应的工作空间内。空列表会禁用 ChatGPT 登录，在策略允许时仍可使用 API 身份验证。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。 |
| `allowed_login_methods` | `array<string>` | 允许 `chatgpt`、`api` 或两者。省略时，此设置不限制登录方式。如果设置，列表必须至少包含一种方式。`api` 允许 API 身份验证，包括 Amazon Bedrock 身份验证。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。 |
| `allowed_permission_profiles` | `table<boolean>` | 允许使用的权限配置方案的完整列表。设为 `true` 的方案可以使用。省略或设为 `false` 的方案均被拒绝，包括未来版本新增的方案。合并多个要求来源时，条目按方案名称匹配。 |
| `allowed_permission_profiles.<name>` | `boolean` | 允许或拒绝已加载的配置或要求来源中定义的内置或自定义权限配置方案。后加载且优先级较高的要求来源可以使用 `false` 禁用先前由较低优先级来源允许的方案。 |
| `allowed_sandbox_modes` | `array<string>` | `sandbox_mode` 允许的值。 |
| `allowed_web_search_modes` | `array<string>` | `web_search` 允许的值（`disabled`、`cached`、`indexed`、`live`）。始终允许 `disabled`。空列表实际上只允许 `disabled`。 |
| `application` | `table` | 托管桌面应用要求。 |
| `application.network` | `table` | 桌面应用网络请求的目标地址限制，独立于命令网络访问和浏览器来源规则。此项不会限制原生模块或所创建进程的目标地址。 |
| `application.network.domains` | `table<allow \| deny>` | 桌面应用请求的精确域名规则。启用策略后，仅允许向显式放行的域名发送 HTTPS 和 WSS 请求。子域名不会自动获准。 |
| `application.network.domains.<domain>` | `allow \| deny` | 允许或拒绝确切的域名。请使用不含 URL 协议、端口或通配符的域名。 |
| `application.network.enabled` | `boolean` | 存在此表时默认为 true。为 true 时，桌面应用对外发送请求的域名必须被显式允许。域名映射为空时不允许访问任何外部目标。如果应用网络策略不存在或此值为 false，则此策略不限制目标地址。 |
| `application.storage` | `table` | 在支持托管存储的桌面版本中，为新创建的内容固定存储位置。每个路径分别覆盖对应的本地偏好设置。存储设置不会限制文件系统访问。 |
| `application.storage.default_project_parent` | `string (absolute path)` | 通过“从头开始”创建本地项目时使用的父目录。 |
| `application.storage.projectless_workspace_root` | `string (absolute path)` | 在项目之外新建聊天时使用的根目录。 |
| `apps` | `table` | 以应用标识符为键的托管应用要求。这些要求可以禁用应用，也可以约束单个工具的审批行为。 |
| `apps.<id>.enabled` | `boolean` | 设为 `false` 可禁用应用。合并多个要求来源时，禁用要求仍会限制该应用。 |
| `apps.<id>.tools.<tool>.approval_mode` | `auto \| prompt \| writes \| approve` | 为单个应用工具设置托管审批模式。 |
| `auto_review` | `table` | 托管的自动审查要求。 |
| `auto_review.ignore_rules` | `array<string>` | 指定完整模型 Slug，使 Codex 对这些模型忽略命令执行策略中的 `allow` 前缀规则。Slug 必须完全匹配，包括已有的提供方命名空间。`required_on_models` 接受不含命名空间的别名，此项要求使用完整 Slug。拒绝规则和网络规则仍然适用。 |
| `auto_review.required_on_models` | `array<string>` | 必须使用自动审查的模型 Slug。Slug 不能为空，不得包含提供方命名空间，首尾不得有空白字符。多个要求来源中的列表会合并。 |
| `browser_use` | `table` | 智能体操作浏览器时适用的托管要求。 |
| `browser_use.allow_global_persistent_approval` | `boolean` | 设为 `false` 可阻止浏览器功能创建或使用覆盖所有站点的 `Always allow` 审批，例如允许从任意站点下载。系统会忽略已保存的审批，但不会将其删除。设为 `true` 或省略此项不会创建审批。 |
| `browser_use.allow_history_access` | `boolean` | 设为 `false` 可阻止智能体通过浏览器功能读取浏览历史记录。设为 `true` 或省略时，仍沿用常规的历史记录设置和可用性检查。 |
| `browser_use.allow_webmcp` | `boolean` | 对于符合条件的托管套餐，允许通过工作空间策略访问站点工具（WebMCP）。设为 `true` 或不设置时，此策略均允许访问。设为 `false` 会关闭这一访问途径。如果该功能已向用户的账号开放，用户仍可能具有访问权限。浏览器设置和站点权限仍然适用。 |
| `browser_use.default_origin_policy` | `table` | 如果 `browser_use.origins` 下没有匹配条目定义某项浏览器设置，则使用此处的回退值。匹配的来源规则会替换同一策略来源中的回退值。随后，Codex 会在托管要求和用户配置的结果中采用较严格的一项。 |
| `browser_use.default_origin_policy.access` | `allow \| deny` | 使用 `deny` 可阻止智能体在采用回退策略的来源上操作浏览器。拒绝访问某个来源也会阻止在该来源上传、下载、使用完整浏览器调试权限以及执行自动审查。`allow` 仅允许继续进行常规审批和策略检查。 |
| `browser_use.default_origin_policy.access_approval_lifetime` | `turn \| thread` | 设置非持久性站点访问审批的有效期。`turn` 限于当前轮次，`thread` 则持续至当前线程结束。`persistent_approval` 单独控制 `Always allow` 是否可用。产品默认值为 `thread`。 |
| `browser_use.default_origin_policy.auto_review` | `allow \| deny` | 使用 `deny` 可对采用回退策略的来源跳过自动审查，改为向用户请求审批。使用 `allow` 时，只要其他设置允许，自动审查仍然可用。 |
| `browser_use.default_origin_policy.downloads` | `allow \| deny` | 使用 `deny` 可阻止智能体通过浏览器从采用回退策略的来源下载。`allow` 仅允许继续进行常规审批和策略检查。 |
| `browser_use.default_origin_policy.full_cdp_access` | `allow \| deny` | 使用 `deny` 可阻止对采用回退策略的来源使用完整 Chrome DevTools Protocol（CDP）访问权限。`allow` 仅允许继续进行常规的主动启用和审批检查。 |
| `browser_use.default_origin_policy.persistent_approval` | `boolean` | 设为 `false` 可阻止浏览器功能为采用回退策略的来源保存或使用 `Always allow` 审批。当前轮次或线程的审批仍可生效。`true` 使 `Always allow` 在其他条件允许时可用，但不会创建审批。 |
| `browser_use.default_origin_policy.uploads` | `allow \| deny` | 使用 `deny` 可阻止智能体通过浏览器向采用回退策略的来源上传。`allow` 仅允许继续进行常规审批和策略检查。 |
| `browser_use.disable_auto_review` | `boolean` | 设为 `true` 可跳过浏览器功能的自动审查，改为向用户请求审批。设为 `false` 或省略时，只要其他设置允许，自动审查仍然可用。 |
| `browser_use.extension` | `table` | 智能体通过受支持的 Chromium 浏览器扩展程序操作浏览器时适用的托管设置。 |
| `browser_use.extension.request_headers` | `array<table>` | 在受支持的 Chromium 扩展程序中，为智能体控制的标签页所发出的请求添加最多 16 个 HTTP 请求头。使用空列表则不发送任何托管请求头。 |
| `browser_use.extension.request_headers[].name` | `string` | 请求头名称。不得使用 `Authorization`、`Cookie` 等保留名称。名称和值均只支持 `{{session_id}}` 这一替换占位符。 |
| `browser_use.extension.request_headers[].value` | `string` | 随匹配的浏览器请求发送的请求头值。 |
| `browser_use.origins` | `map<string, table>` | 针对特定来源的浏览器策略。键的格式为 `<scheme>://<host-pattern>[:<port>]`，协议为 `http` 或 `https`。可使用精确主机名、仅匹配子域名的 `*.example.com`，或匹配基础域名及其子域名的 `**.example.com`。其他 `*` 通配符可以跨越点号，因此 `region*.example.com` 也匹配 `region.api.example.com`。主机名为 `*` 时，匹配使用该协议的所有主机。协议和非默认端口会影响匹配，显式指定的默认端口会在规范化时移除。路径、查询参数、内嵌用户名或密码，以及协议或端口中的通配符均无效。在 TOML 中，请用引号括起模式，例如 `[browser_use.origins."https://**.example.com"]`。 |
| `browser_use.origins.<pattern>` | `table` | 适用于匹配此模式的来源的策略。如果多个模式匹配，Codex 会为每项能力采用最严格的值。`deny` 优先于 `allow`，`false` 优先于 `true`，`turn` 优先于 `thread`。 |
| `browser_use.origins.<pattern>.access` | `allow \| deny` | 使用 `deny` 可阻止智能体在匹配的来源上操作浏览器。拒绝访问也会阻止在这些来源上传、下载、使用完整浏览器调试权限以及执行自动审查。`allow` 仅允许继续进行常规审批和策略检查。 |
| `browser_use.origins.<pattern>.access_approval_lifetime` | `turn \| thread` | 设置匹配来源的非持久性站点访问审批的有效期。`turn` 限于当前轮次，`thread` 则持续至当前线程结束。`persistent_approval` 单独控制 `Always allow` 是否可用。 |
| `browser_use.origins.<pattern>.auto_review` | `allow \| deny` | 使用 `deny` 可对匹配的来源跳过自动审查，改为向用户请求审批。使用 `allow` 时，只要其他设置允许，自动审查仍然可用。 |
| `browser_use.origins.<pattern>.downloads` | `allow \| deny` | 使用 `deny` 可阻止智能体通过浏览器从匹配的来源下载。`allow` 仅允许继续进行常规审批和策略检查。 |
| `browser_use.origins.<pattern>.full_cdp_access` | `allow \| deny` | 使用 `deny` 可阻止对匹配的来源使用完整 Chrome DevTools Protocol（CDP）访问权限。`allow` 仅允许继续进行常规的主动启用和审批检查。 |
| `browser_use.origins.<pattern>.persistent_approval` | `boolean` | 设为 `false` 可阻止浏览器功能为匹配的来源保存或使用 `Always allow` 审批。当前轮次或线程的审批仍可生效。`true` 使 `Always allow` 在其他条件允许时可用，但不会创建审批。 |
| `browser_use.origins.<pattern>.uploads` | `allow \| deny` | 使用 `deny` 可阻止智能体通过浏览器向匹配的来源上传。`allow` 仅允许继续进行常规审批和策略检查。 |
| `chatgpt_base_url` | `string` | 在身份验证和获取云端策略之前强制指定 ChatGPT 服务的基础 URL。此项不会配置 Codex 的所有网络目标。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。 |
| `check_for_update_on_startup` | `boolean` | 强制指定 Codex 启动时是否检查更新。 |
| `cli_auth_credentials_store` | `file \| keyring \| auto \| ephemeral` | 在加载身份验证信息前强制指定 CLI 凭据存储方式。`file` 使用 `CODEX_HOME/auth.json`。`keyring` 要求使用操作系统凭据存储。`auto` 在系统凭据存储不可用时回退到文件。`ephemeral` 仅在当前进程的内存中保留凭据。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。 |
| `computer_use` | `table` | 智能体在原生桌面应用中执行操作时适用的托管要求。托管应用规则和 `config.toml` 应用规则均会强制执行。每个策略来源都必须允许该应用。 |
| `computer_use.allow_locked_computer_use` | `boolean` | 设为 `false` 可阻止用户在受管理的 macOS 设备上启用锁屏使用功能。此要求会移除启用控件。如果此前已启用锁屏使用，此要求不会将其关闭。省略时遵循产品常规可用性条件。 |
| `computer_use.allow_persistent_approval` | `boolean` | 设为 `false` 可移除跨会话保存应用审批的选项。当前会话的审批仍然可用。设为 `true` 或省略此项不会批准任何应用。 |
| `computer_use.default_app_access` | `allow \| deny` | 原生应用不匹配任何平台专用规则时的回退访问策略。`deny` 阻止访问。`allow` 仅允许继续进行常规审批和策略检查。产品默认值为 `allow`。 |
| `computer_use.macos` | `table` | 计算机使用功能在 macOS 上的应用规则。 |
| `computer_use.macos.bundle_ids` | `map<string, allow \| deny>` | 将确切的 macOS 应用包标识符映射到 `allow` 或 `deny`。匹配的规则会替换同一策略来源中的 `computer_use.default_app_access`。托管要求或用户配置中的任一拒绝规则仍会阻止访问。 |
| `computer_use.macos.bundle_ids.<bundle-id>` | `allow \| deny` | 使用 `deny` 可阻止访问具有此确切应用包标识符的应用。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。 |
| `computer_use.windows` | `table` | 计算机使用功能针对已打包和未打包 Windows 应用的规则。 |
| `computer_use.windows.aumids` | `map<string, allow \| deny>` | 将已签名打包应用确切的已注册应用程序用户模型 ID（AUMID）映射到 `allow` 或 `deny`。匹配的规则会替换同一策略来源中的 `computer_use.default_app_access`。 |
| `computer_use.windows.aumids.<aumid>` | `allow \| deny` | 使用 `deny` 可阻止访问具有此确切标识的打包应用。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。 |
| `computer_use.windows.exes` | `array<table>` | 针对已签名且未打包的 Windows 可执行文件的规则。规则匹配可执行文件经验证的发布者和已签名的版本信息，不匹配其路径或当前文件名。同时匹配时，拒绝规则优先于允许规则。未签名的可执行文件使用 `computer_use.default_app_access`。如果无法明确验证可执行文件的签名身份，则会阻止该文件。 |
| `computer_use.windows.exes[].access` | `allow \| deny` | 必填。指定对匹配的可执行文件是否允许访问。`deny` 阻止访问。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。 |
| `computer_use.windows.exes[].binary_name` | `string` | 可选。取自可执行文件已签名版本信息中的 `OriginalFilename`。匹配时不区分大小写。如果匹配发布者和产品的规则要求此值，但可执行文件未提供，计算机使用功能会阻止该文件。 |
| `computer_use.windows.exes[].product_name` | `string` | 必填。必须与可执行文件已签名版本信息中的 `ProductName` 完全一致。 |
| `computer_use.windows.exes[].publisher_name` | `string` | 必填。来自可执行文件受信任签名证书的确切发布者名称，格式为 Windows X.500 可分辨名称。 |
| `config_server` | `table` | 将 Codex 注册到配置服务器。请在管理员控制的本地要求中设置此项。 |
| `config_server` | `table` | 通过本地托管要求将 Codex 注册到配置服务器。Codex 从该服务器获取策略包。云端策略不能自行指定提供该策略的服务器。 |
| `config_server.base_url` | `string (HTTPS URL)` | 管理员注册的配置服务器的基础 URL。Codex 会在此 URL 后附加 /codex/config/bundle。 |
| `config_server.base_url` | `string` | 必填的 HTTPS 基础 URL。Codex 会在其后附加 `/codex/config/bundle`。基础 URL 不得包含凭据、查询参数或片段。 |
| `config_server.oauth` | `table` | 可选的企业登录设置。省略此表即可在不提供凭据的情况下获取配置包。 |
| `config_server.oauth` | `table` | 登录配置服务器的 OAuth 设置。必须提供 `authorization_url`、`token_url` 和非空的 `client_id`。可选字段为 `device_authorization_url`、`resource`、`scopes`（默认为空列表）和 `redirect_port`（不能为零）。所有端点 URL 都必须使用 HTTPS。 |
| `config_server.oauth.authorization_url` | `string (HTTPS URL)` | 通过浏览器进行企业登录时使用的授权端点。配置 OAuth 时必填。 |
| `config_server.oauth.client_id` | `string` | 为 Codex 注册的公开 OAuth 客户端 ID。配置 OAuth 时必填。 |
| `config_server.oauth.redirect_port` | `number` | 127.0.0.1 上用于浏览器回调的可选端口。默认由 Codex 选择可用端口。 |
| `config_server.oauth.resource` | `string` | 身份提供方要求的 OAuth 资源标识符。此项可选。 |
| `config_server.oauth.scopes` | `array<string>` | 要向身份提供方请求的可选 OAuth 权限范围。 |
| `config_server.oauth.token_url` | `string (HTTPS URL)` | 企业登录和刷新令牌时使用的令牌端点。配置 OAuth 时必填。 |
| `default_permissions` | `string` | 托管的默认权限配置方案。`allowed_permission_profiles` 必须允许该方案。请显式设置此项以确保行为可预测。省略时，Codex 默认使用 `:workspace` 的前提是 `:workspace` 和 `:read-only` 均被显式允许。 |
| `enforce_residency` | `string` | 要求 Codex 服务流量使用受支持的数据驻留区域。目前接受 `us`。 |
| `features` | `table` | 固定的功能设置值。运行时功能请使用 `config.toml` 中的规范名称。此处也支持文档列出的应用专用要求键。 |
| `features.<name>` | `boolean` | 要求文档列出的运行时或应用功能保持启用或禁用。 |
| `features.api_key_cyber_access_programs` | `boolean` | 使用 API 密钥进行身份验证时，允许 Codex 在发给内置 OpenAI 提供方的请求中附上显式选择的网络安全访问计划。账号和模型必须已经具备该计划的访问权限。 |
| `features.apps` | `boolean` | 为受管理用户固定启用或禁用应用集成。 |
| `features.browser_annotation_api` | `boolean` | 设为 `false` 可阻止内置浏览器使用网站提供的自定义批注功能。用户仍可自行批注网页。设为 `true` 时，如果应用和账号均支持，即可使用自定义批注功能。 |
| `features.browser_use` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可禁用由智能体操作的浏览器功能。 |
| `features.browser_use_external` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可阻止 Codex 通过 ChatGPT 浏览器扩展程序操作受支持的浏览器，包括已有标签页和已登录的会话。 |
| `features.browser_use_full_cdp_access` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可禁用本地运行时的完整 Chrome DevTools Protocol 访问权限（包括浏览器开发者模式），并阻止 ChatGPT 桌面应用启用相应设置。省略时遵循产品常规可用性条件。 |
| `features.computer_use` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可禁用计算机使用、录制与回放，以及相关的安装或启用流程。 |
| `features.fast_mode` | `boolean` | 允许或禁止受管理用户使用快速模式。旧版应用服务器也使用此设置控制超快模式。 |
| `features.guardian_approval` | `boolean` | 为受管理用户固定启用或禁用 Guardian 审批。 |
| `features.in_app_browser` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可禁用由用户直接打开和控制的内置浏览器面板。 |
| `features.in_app_chat` | `boolean` | 设为 `false` 可在 ChatGPT 桌面应用中隐藏 ChatGPT 对话界面（包括独立的工作模式界面，如有）及相关云端自动化界面。此设置不会阻止 ChatGPT 语音，也不会停止现有的云任务。设为 `true` 不会绕过账号、工作空间权限或功能发布范围检查。 |
| `features.in_app_dictation` | `boolean` | 设为 `false` 可禁用桌面应用的应用内听写功能。设为 `true` 不会绕过其他可用性检查。 |
| `features.in_app_local_automation` | `boolean` | 设为 `false` 可禁用桌面应用中的本地计划任务。设为 `true` 不会绕过其他可用性检查。 |
| `features.in_app_updates` | `boolean` | 在 `requirements.toml` 中将此项设为 `false` 可禁用应用内更新。省略此要求时，默认启用更新。 |
| `features.in_app_voice` | `boolean` | 设为 `false` 可禁用桌面应用中的 Codex 实时语音。请使用 `features.in_app_dictation` 单独管理听写功能。 |
| `features.memories` | `boolean` | 为受管理用户固定启用或禁用记忆功能。 |
| `features.multi_agent` | `boolean` | 为受管理用户固定启用或禁用多智能体功能。 |
| `features.pets` | `boolean` | 设为 `false` 可禁用桌面应用中的宠物功能，包括宠物创建功能。 |
| `features.pets_creation` | `boolean` | 设为 `false` 可禁止在桌面应用中创建自定义宠物。如果您允许使用宠物，用户仍可选择现有宠物或安装他人分享的宠物。 |
| `features.plugin_sharing` | `boolean` | 在云端托管的 `requirements.toml` 中将此项设为 `false`，可禁止在工作空间中共享本地构建的插件。 |
| `features.plugins` | `boolean` | 为受管理用户固定启用或禁用插件。 |
| `features.realtime_conversation` | `boolean` | 设为 `false` 可禁用 Codex CLI 中实验性的 `/voice` 命令。请勿依赖此设置阻止桌面应用中的 [ChatGPT 语音](../features/voice.md)或应用服务器上的语音会话。设为 `true` 不会绕过客户端或功能发布范围检查。 |
| `features.remote_plugin` | `boolean` | 为受管理用户固定启用或禁用远程插件目录。 |
| `features.standalone_web_search` | `boolean` | 实验性功能。如果原本可以通过 MCP 使用托管搜索，将此项设为 `true` 可保留桌面应用的原生网页搜索配置。 |
| `features.ultrafast_mode` | `boolean` | 允许或禁止受管理用户使用超快模式。在支持独立速度设置的应用服务器上，即使禁用了快速模式，此设置也会生效。可用性取决于模型和账号。 |
| `features.workspace_dependencies` | `boolean` | 为受管理用户固定启用或禁用随附的工作空间依赖项运行时。 |
| `feedback` | `table` | 托管反馈设置。 |
| `feedback.enabled` | `boolean` | 强制指定用户能否在各 Codex 客户端提交反馈。 |
| `guardian_policy_config` | `string` | 用于替换默认自动审查策略的托管 Markdown 文本。此设置优先于本地 `[auto_review].policy`。空白值会被忽略。 |
| `hooks` | `table` | 管理员强制执行的托管生命周期钩子。必须指定托管钩子目录。事件模式与内联 `[hooks]` 配置在 `config.toml` 中使用的模式相同。 |
| `hooks.<Event>` | `array<table>` | 钩子事件的匹配器组，例如 `PreModelRequest`、`PostModelRequest`、`PreToolUse`、`PermissionRequest`、`PostToolUse`、`PreCompact`、`PostCompact`、`SessionStart`、`SessionEnd`、`SubagentStart`、`SubagentStop`、`UserPromptSubmit` 或 `Stop`。 |
| `hooks.<Event>[].hooks` | `array<table>` | 匹配器组的钩子处理程序。支持命令钩子和 MCP 工具钩子。系统会解析提示词和智能体钩子处理程序，但会跳过执行。 |
| `hooks.<Event>[].hooks[].additionalContextLimit` | `integer` | 每个处理程序的大致 Token 阈值。超过阈值时，系统会将过长的 `additionalContext` 保存到磁盘，并向模型显示较短的预览。默认为 `2500`。设为 `0` 时会将完整上下文直接传给模型。请参阅[处理较大的钩子输出](../hooks.md#large-hook-output)。 |
| `hooks.<Event>[].hooks[].async` | `boolean` | 在后台运行命令钩子，不延迟触发该钩子的操作。默认为 `false`。`SessionEnd` 始终同步运行。请参阅[在后台运行钩子](../hooks.md#run-hooks-in-the-background)。 |
| `hooks.<Event>[].hooks[].commandWindows` | `string` | 仅在 Windows 上覆盖命令钩子使用的命令。也接受 TOML 别名 `command_windows`。 |
| `hooks.managed_dir` | `string (absolute path)` | macOS 和 Linux 上存放托管钩子脚本的目录。加载托管钩子前，Codex 会验证路径是否为绝对路径以及目录是否存在。 |
| `hooks.windows_managed_dir` | `string (absolute path)` | Windows 上存放托管钩子脚本的目录。加载托管钩子前，Codex 会验证路径是否为绝对路径以及目录是否存在。 |
| `in_app_browser` | `table` | 内置浏览器面板的要求。这些设置不控制由智能体操作的浏览器功能。 |
| `in_app_browser.allow_external_browser_settings_import` | `boolean` | 设为 `false` 可阻止用户从外部浏览器向内置浏览器导入设置或浏览数据。设为 `true` 或省略时，只要其他产品检查允许，导入功能就仍然可用。此项仅适用于托管设置，无法通过 `config.toml` 覆盖。 |
| `log_dir` | `string (path)` | 强制指定 Codex 写入本地日志文件的目录。 |
| `marketplaces` | `table` | 管理员对插件市场来源的要求。当 `restrict_to_allowed_sources` 为 `true` 时，规则生效。 |
| `marketplaces.allowed_sources` | `table` | 允许的市场来源，以管理员选择的规则名称为键。不同名称的规则会跨要求层累积，同名规则下的字段遵循常规层级优先顺序。 |
| `marketplaces.allowed_sources.<name>` | `table` | 一条允许来源的规则。要求合并后，最终的 `source` 值决定 Codex 解析哪些同级字段。 |
| `marketplaces.allowed_sources.<name>.host_pattern` | `string` | `source = "host_pattern"` 时必填的正则表达式。Codex 将 HTTPS、SSH 或 SCP 格式的 Git 来源解析为小写主机名，再与表达式匹配。使用 `^` 和 `$` 可要求匹配完整主机名。 |
| `marketplaces.allowed_sources.<name>.path` | `string (absolute path)` | `source = "local"` 时必填的本地市场目录。Codex 要求使用绝对路径，并在规范化后比较路径。 |
| `marketplaces.allowed_sources.<name>.ref` | `string` | `git` 规则可选的精确 Git 引用。省略时，规则允许匹配代码仓库中的任意引用。 |
| `marketplaces.allowed_sources.<name>.source` | `git \| host_pattern \| local` | 市场来源匹配器类型。使用 `git` 匹配单个代码仓库，使用 `host_pattern` 通过正则表达式匹配 Git 主机，使用 `local` 匹配单个目录。 |
| `marketplaces.allowed_sources.<name>.url` | `string` | `source = "git"` 时必填的 Git 代码仓库 URL。Codex 会先规范化已配置的 URL 和允许的 URL，再要求代码仓库完全匹配。 |
| `marketplaces.restrict_to_allowed_sources` | `boolean` | 为 `true` 时，添加市场、安装或刷新插件以及在运行时加载插件都要求配置的市场来源匹配 `allowed_sources`。OpenAI 精选的 Git 目录（包括 API 密钥目录）也必须匹配允许列表。随附的插件和远程安装的工作空间插件不属于此精选 Git 来源策略的范围。 |
| `mcp_servers` | `table` | 可以启用的 MCP 服务器允许列表。服务器名称（`<id>`）和身份必须同时匹配，才能启用 MCP 服务器。配置中未列入允许列表或身份不匹配的 MCP 服务器都会被禁用。 |
| `mcp_servers.<id>.identity` | `table` | 单个 MCP 服务器的身份规则。请设置 `command`（stdio）或 `url`（可流式传输 HTTP）中的一项。 |
| `mcp_servers.<id>.identity.command` | `string \| table` | 可通过精确命令字符串允许 MCP stdio 服务器，也可使用匹配器表，要求可执行文件完全匹配且参数按顺序匹配。字符串形式不检查参数、`cwd`、`env` 或 `env_vars`。 |
| `mcp_servers.<id>.identity.command.args` | `array<table>` | stdio 服务器的有序参数匹配器。配置的参数列表必须长度相同，且每个位置都必须匹配。命令匹配器不检查 `cwd`、`env` 或 `env_vars`。 |
| `mcp_servers.<id>.identity.command.args[].expression` | `string` | `regex` 参数匹配器使用的正则表达式。表达式必须有效，且必须匹配完整的参数值。 |
| `mcp_servers.<id>.identity.command.args[].match` | `exact \| prefix \| regex` | 此参数位置的匹配方式。 |
| `mcp_servers.<id>.identity.command.args[].value` | `string` | `exact` 或 `prefix` 参数匹配器使用的值。 |
| `mcp_servers.<id>.identity.command.executable` | `string` | stdio 服务器配置的 `command` 必须完全匹配的可执行文件。 |
| `mcp_servers.<id>.identity.url` | `string \| table` | 可通过精确 URL 字符串允许 MCP 可流式传输 HTTP 服务器，也可使用 `exact`、`prefix` 或 `regex` 值匹配器表。 |
| `mcp_servers.<id>.identity.url.expression` | `string` | `regex` URL 匹配器使用的正则表达式。表达式必须有效，且必须匹配完整的 URL 值。 |
| `mcp_servers.<id>.identity.url.match` | `exact \| prefix \| regex` | 已配置的 MCP 服务器 URL 的匹配方式。 |
| `mcp_servers.<id>.identity.url.value` | `string` | `exact` 或 `prefix` URL 匹配器使用的值。 |
| `model_catalog_json` | `string (path)` | 强制指定 Codex 启动时使用的 JSON 模型目录。 |
| `model_provider` | `string` | 强制指定模型提供方 ID，覆盖本地和会话配置。 |
| `model_providers` | `map<string, table>` | 托管模型提供方定义。每个条目会完整替换配置中相同 ID 的提供方，不会与用户定义逐字段合并。其他 ID 的提供方仍然可用。 |
| `model_providers.<id>` | `table` | 完整的托管提供方定义。使用与 `config.toml` 相同的提供方字段，包括 `name`、`base_url`、身份验证和传输设置。 |
| `models` | `table` | 包含 `[models.new_thread]` 表。 |
| `models.new_thread` | `table` | 启动新本地线程时应用的可选默认值。优先于用户和项目默认值，但可以通过显式设置覆盖。 |
| `models.new_thread.model` | `string` | 新线程的默认模型。显式覆盖模型或推理强度中的任一项时，系统会同时忽略这两个字段。 |
| `models.new_thread.model_reasoning_effort` | `string` | 新线程的默认推理强度。显式覆盖模型或推理强度中的任一项时，系统会同时忽略这两个字段。 |
| `models.new_thread.service_tier` | `string` | 新线程的默认服务层级。显式覆盖服务层级时，系统会忽略此字段。 |
| `network_proxy` | `table` | 管理员为沙盒中的本地命令设置的网络要求。Codex 接受 `[network_proxy]` 及其别名 `[experimental_network]`。每个要求层只能使用其中一个名称。启用后，即使未启用 `features.network_proxy`，这些要求也可以启动命令网络代理。浏览器工具会单独检查托管网络拒绝规则和仅允许所列目标的列表。这些要求不会将浏览器流量路由到代理，也不会控制网页搜索、应用、MCP 服务器、原生应用或其他特定功能的流量。在受支持的托管 Codex 云端执行路径上，这些要求与独立的云端环境互联网设置共同约束命令网络访问。在策略允许的情况下，经审批的完整沙盒提权可以绕过命令代理。工作云端不会继承这些要求。 |
| `network_proxy.allow_local_binding` | `boolean` | 允许沙盒网络更广泛地访问本地或专用网络。在受支持的 Codex 云端代理路径上，显式设置 false 可以阻止访问上游代理，即使域名已被允许。仅当适用的要求、选定的网络配置方案和代理功能设置均未提供值时，此项才默认为 true。继承的 false 仍视为显式值。受支持且优先级较高的云端覆盖设置可以更改此值，无需放宽适用于本地环境的全局策略，也无需添加域名允许条目。请验证执行器是否支持。请勿将此云端默认值应用于本地环境。 |
| `network_proxy.allow_upstream_proxy` | `boolean` | 允许沙盒网络串联环境中配置的上游代理。 |
| `network_proxy.allowed_domains` | `array<string>` | 启用托管网络代理时，管理员为沙盒命令网络访问设置的允许规则。这些规则不适用于网页搜索、应用或 MCP 服务器。请勿与 `network_proxy.domains` 同时使用。 |
| `network_proxy.dangerously_allow_all_unix_sockets` | `boolean` | 允许访问任意 Unix 套接字目标，不再限于允许列表。仅在严格受控的环境中使用。 |
| `network_proxy.dangerously_allow_non_loopback_proxy` | `boolean` | 允许 `[network_proxy]` 要求使用非回环监听地址。启用后，localhost 以外的主机也可能访问监听器。 |
| `network_proxy.denied_domains` | `array<string>` | 管理员以列表形式定义的沙盒网络拒绝规则。请勿与 `network_proxy.domains` 同时使用。 |
| `network_proxy.domains` | `map<string, allow \| deny>` | 管理员以映射形式定义的沙盒网络域名策略。支持精确主机名、仅匹配子域名的 `*.example.com`、匹配根域名及其子域名的 `**.example.com`，以及全局 `*` 允许规则。建议限定规则范围，因为 `*` 会广泛开放对公网的出站访问。在同一策略内，环境规则可以替换同名的全局域名键。优先级较高的值会替换同名键的值，其他继承的键保持有效。合并后，如果另一条 `deny` 规则也匹配请求（包括继承的通配符规则），仍会阻止该请求。空的环境映射不会清除全局规则。请验证执行器是否支持。请勿与 `network_proxy.allowed_domains` 或 `network_proxy.denied_domains` 同时使用。 |
| `network_proxy.domains.<pattern>` | `allow \| deny` | 允许或拒绝沙盒访问与该域名模式匹配的网络目标。如果多个模式匹配，拒绝规则优先。 |
| `network_proxy.enabled` | `boolean` | 启用沙盒网络要求。如果当前沙盒禁用了命令网络访问，此设置不会授予网络访问权限。 |
| `network_proxy.http_port` | `integer` | `[network_proxy]` 要求使用的回环 HTTP 监听端口。 |
| `network_proxy.managed_allowed_domains_only` | `boolean` | 启用网络要求且此项为 true 时，常规用户配置和单个域名的审批都无法扩展托管代理的允许列表。如果配置或继承的允许条目均未生效，普通托管命令就没有可访问的目标。仅含拒绝规则的策略不会放行互联网中的其余目标。此要求不涵盖所有工具，也不涵盖经审批的完整沙盒提权。 |
| `network_proxy.review_domains` | `array<string>` | 对于匹配的主机，即使命中允许规则，也必须经过网络访问审批。显式拒绝规则优先。获批的请求仍须接受 DNS 和专用地址检查。默认为空列表。 |
| `network_proxy.socks_port` | `integer` | `[network_proxy]` 要求使用的回环 SOCKS5 监听端口。 |
| `network_proxy.unix_sockets` | `map<string, allow \| deny>` | 管理员为 macOS 沙盒网络管理的 Unix 套接字允许列表。必须使用绝对路径。 |
| `network_proxy.unix_sockets.<path>` | `allow \| deny` | 在 macOS 上，`allow` 将 Unix 套接字绝对路径加入允许列表，`deny` 将其排除。启用允许所有 Unix 套接字的设置时，`deny` 条目无法阻止访问套接字。 |
| `otel` | `table` | 强制执行指定的 OpenTelemetry 设置。每个导出器设置会完整替换对应的导出器定义。追踪跨度属性和 tracestate 字段仅覆盖匹配的条目。 |
| `otel.environment` | `string` | 强制指定遥测数据的环境标签。 |
| `otel.exporter` | `none \| otlp-http \| otlp-grpc` | 强制指定日志导出器，包括端点、请求头和 TLS 设置。 |
| `otel.headers_helper` | `string` | 在系统要求或 MDM 中指定 OTLP/HTTP 请求头辅助程序的绝对路径。请在同一要求层中配置使用该程序的导出器。 |
| `otel.headers_helper_refresh_interval_ms` | `integer (positive)` | 托管请求头辅助程序的刷新间隔，以毫秒为单位。默认值为 1740000（29 分钟）。 |
| `otel.log_agent_responses` | `boolean` | 控制 OTLP 日志是否包含主智能体及其创建的子智能体的最终回复文本。 |
| `otel.log_guardian_assessments` | `boolean` | 控制 OTLP 日志是否包含已完成的自动审批评估及其理由。 |
| `otel.log_sse_deltas` | `boolean` | 控制日志是否包含名称以 `.delta` 结尾且成功发送的服务器发送事件。 |
| `otel.log_user_prompt` | `boolean` | 控制导出的日志是否包含用户提示词文本。 |
| `otel.metrics_exporter` | `none \| statsig \| otlp-http \| otlp-grpc` | 强制指定指标导出器。Statsig 导出器遵循 `analytics.enabled` 设置。显式配置的 OTLP 指标导出器独立于此设置运行。 |
| `otel.span_attributes` | `map<string,string>` | 逐项强制指定导出的追踪跨度上的字符串属性。对于同一属性，以优先级较高的要求为准。 |
| `otel.tool_result` | `table` | 将工具结果的日志设置作为一个整体强制执行。使用空表会强制使用默认字节数上限。 |
| `otel.tool_result.max_bytes` | `integer (nonnegative)` | 日志中每条工具结果文本的最大 UTF-8 字节数，不含截断提示。存在此托管表时，默认为 `2048`。 |
| `otel.trace_exporter` | `none \| otlp-http \| otlp-grpc` | 强制指定追踪导出器，包括端点、请求头和 TLS 设置。 |
| `otel.tracestate` | `map<string,map<string,string>>` | 逐项强制指定 W3C tracestate 成员的字段。对于同一成员的同一字段，以优先级较高的要求为准。 |
| `permissions` | `table` | 管理员定义的权限配置方案，以方案名称为键。使用与 `config.toml` 相同的方案字段。 |
| `permissions.<name>` | `table` | 管理员定义的权限配置方案。名称不能以 `:` 开头，不能使用保留名称 `filesystem`，也不能与已加载配置中的方案重名。使用与 `config.toml` 相同的方案字段。完整的配置方案模式请参阅权限指南。 |
| `permissions.filesystem.deny_read` | `array<string>` | 管理员强制执行的文件系统读取限制。条目可以是路径或 glob 模式，用户无法通过本地配置放宽限制。 |
| `plugins` | `table` | 各插件专用的 MCP 服务器允许列表，以插件标识符为键。存在此表时，如果插件及其随附的服务器没有对应的匹配条目，该服务器会被禁用。 |
| `plugins.<plugin>.mcp_servers` | `table` | 单个插件随附的 MCP 服务器允许列表。插件服务器要求使用与顶层 `mcp_servers` 要求相同的精确身份和匹配器形式。 |
| `plugins.<plugin>.mcp_servers.<server>.identity` | `table` | 插件随附的单个 MCP 服务器的身份规则。请设置 `command`（stdio）或 `url`（可流式传输 HTTP）中的一项。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command` | `string \| table` | 可通过精确命令字符串允许插件的 stdio MCP 服务器，也可使用匹配器表，要求可执行文件完全匹配且参数按顺序匹配。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command.args` | `array<table>` | 插件随附的 stdio 服务器的有序参数匹配器。配置的参数列表必须长度相同，且每个位置都必须匹配。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command.args[].expression` | `string` | `regex` 参数匹配器使用的正则表达式。表达式必须匹配完整的参数值。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command.args[].match` | `exact \| prefix \| regex` | 此参数位置的匹配方式。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command.args[].value` | `string` | `exact` 或 `prefix` 参数匹配器使用的值。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.command.executable` | `string` | 插件随附的 stdio 服务器所配置的命令必须完全匹配的可执行文件。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.url` | `string \| table` | 可通过精确 URL 字符串允许插件的可流式传输 HTTP MCP 服务器，也可使用 `exact`、`prefix` 或 `regex` 值匹配器表。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.url.expression` | `string` | `regex` URL 匹配器使用的正则表达式。表达式必须匹配完整的 URL 值。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.url.match` | `exact \| prefix \| regex` | 插件随附的 MCP 服务器 URL 的匹配方式。 |
| `plugins.<plugin>.mcp_servers.<server>.identity.url.value` | `string` | `exact` 或 `prefix` URL 匹配器使用的值。 |
| `remote_sandbox_config` | `array<table>` | 特定主机的沙盒要求。对于同一要求来源，首个 `hostname_patterns` 与解析出的主机名匹配的条目会覆盖顶层 `allowed_sandbox_modes`。目前主机专用条目只能覆盖沙盒模式。 |
| `remote_sandbox_config[].allowed_sandbox_modes` | `array<string>` | 此主机专用条目匹配时允许使用的沙盒模式。 |
| `remote_sandbox_config[].hostname_patterns` | `array<string>` | 不区分大小写的主机名模式。`*` 匹配任意字符序列，`?` 匹配单个字符。 |
| `rules` | `table` | 管理员强制执行的命令规则，会与 `.rules` 文件中的规则合并。要求中定义的规则必须具有限制性。 |
| `rules.prefix_rules` | `array<table>` | 强制执行的前缀规则列表。每条规则必须包含 `pattern` 和 `decision`。 |
| `rules.prefix_rules[].decision` | `prompt \| forbidden` | 必填。要求中的规则只能请求审批或禁止执行，不能直接允许执行。 |
| `rules.prefix_rules[].justification` | `string` | 可选的理由说明，会显示在审批提示或拒绝消息中。如果提供，内容不能为空。 |
| `rules.prefix_rules[].pattern` | `array<table>` | 以一系列模式标记表示的命令前缀。每个标记设置 `token` 或 `any_of` 中的一项。 |
| `rules.prefix_rules[].pattern[].any_of` | `array<string>` | 此位置允许匹配的备选标记列表。 |
| `rules.prefix_rules[].pattern[].token` | `string` | 此位置上的单个字面标记。 |
| `sqlite_home` | `string (path)` | 强制指定 Codex 存储 SQLite 运行时状态的目录。 |
| `unsafe_enforce_sqlite_journal_mode` | `boolean` | 在 Linux 上设为 `true`，即可在打开数据库进行写入之前，将 NFS 上现有 SQLite 数据库的日志模式从 WAL 迁移到 DELETE。默认为 `false`。挂载点必须支持跨主机 POSIX 锁。请在所有主机上停止使用这些数据库的所有其他 SQLite 客户端，直到迁移成功。替换后的文件保留原文件的模式位，所有者为执行迁移的用户，不会复制原文件的所有者、所属组或扩展 ACL。 |
| `windows` | `table` | 原生 Windows 沙盒要求。 |
| `windows.allow_mxc` | `boolean` | 设为 `false` 可禁止显式选择 MXC，也禁止通过 `features.prefer_mxc` 自动选择 MXC。省略此要求或设为 `true` 仅表示允许使用 MXC，不会启用或强制使用它。回退时仍适用旧版实现限制。 |
| `windows.allowed_sandbox_implementations` | `array<string>` | 允许使用的旧版原生 Windows 沙盒实现（`elevated` 和 `unelevated`）。列表不能为空。如果两种实现均被允许且未选择模式，Codex 优先使用 `elevated`。当 `mxc` 沙盒可用时，此列表不会限制它。 |
| `windows.require_mxc` | `boolean` | 在 Windows 上设为 `true` 后，实际使用的沙盒实现必须是 MXC。请另行选择 MXC。如果 Codex 无法使用 MXC，配置将失败，不会回退到旧版沙盒。 |

键名`additional_developer_instructions`类型 / 取值`string`详细信息以单独的开发者消息添加的托管开发者指令。如果指令连同上下文标记的估算长度超过 10,000 个 Token，Codex 会拒绝该指令。键名`allow_appshots`类型 / 取值`boolean`详细信息设为 `false` 可为受管理用户禁用应用快照。省略时，应用快照不受此要求约束，遵循产品常规可用性条件。键名`allow_browser_and_computer_use`类型 / 取值`boolean`详细信息设为 `false` 可同时阻止智能体操作浏览器和通过计算机使用功能操作原生应用。设为 `true` 或省略此项不会启用这两项功能，其他功能、策略和审批检查仍然适用。键名`allow_local`类型 / 取值`boolean`详细信息设为 `false` 可阻止 Codex 在加载这些要求的设备上启动会话。即使会话中的命令将在远程执行，此限制也同样适用。省略此项时，此要求不限制本地会话。键名`allow_login_shell`类型 / 取值`boolean`详细信息强制指定 shell 工具能否启动登录 shell。键名`allow_managed_hooks_only`类型 / 取值`boolean`详细信息为 `true` 时，Codex 会跳过用户、项目、会话和插件钩子，但仍允许来自 `requirements.toml` 和其他托管配置层的托管钩子。键名`allow_remote_control`类型 / 取值`boolean`详细信息设为 `false` 可为受管理用户禁用设备远程控制。省略时，设备远程控制不受此要求约束，遵循产品常规可用性条件。键名`allowed_approval_policies`类型 / 取值`array<string>`详细信息允许的审批策略，例如 `on-request`、`never` 和 `granular`。加入 `untrusted` 可允许 Codex 为不受信任的项目推导出更严格的策略。无法通过 `approval_policy` 直接选择此值。键名`allowed_approvals_reviewers`类型 / 取值`array<string>`详细信息`approvals_reviewer` 允许的值，例如 `user` 和 `auto_review`。键名`allowed_chatgpt_workspaces`类型 / 取值`array<string>`详细信息将 ChatGPT 登录（包括使用 Codex 访问令牌登录）限制在所列 ID 对应的工作空间内。空列表会禁用 ChatGPT 登录，在策略允许时仍可使用 API 身份验证。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。键名`allowed_login_methods`类型 / 取值`array<string>`详细信息允许 `chatgpt`、`api` 或两者。省略时，此设置不限制登录方式。如果设置，列表必须至少包含一种方式。`api` 允许 API 身份验证，包括 Amazon Bedrock 身份验证。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。键名`allowed_permission_profiles`类型 / 取值`table<boolean>`详细信息允许使用的权限配置方案的完整列表。设为 `true` 的方案可以使用。省略或设为 `false` 的方案均被拒绝，包括未来版本新增的方案。合并多个要求来源时，条目按方案名称匹配。键名`allowed_permission_profiles.<name>`类型 / 取值`boolean`详细信息允许或拒绝已加载的配置或要求来源中定义的内置或自定义权限配置方案。后加载且优先级较高的要求来源可以使用 `false` 禁用先前由较低优先级来源允许的方案。键名`allowed_sandbox_modes`类型 / 取值`array<string>`详细信息`sandbox_mode` 允许的值。键名`allowed_web_search_modes`类型 / 取值`array<string>`详细信息`web_search` 允许的值（`disabled`、`cached`、`indexed`、`live`）。始终允许 `disabled`。空列表实际上只允许 `disabled`。键名`application`类型 / 取值`table`详细信息托管桌面应用要求。键名`application.network`类型 / 取值`table`详细信息桌面应用网络请求的目标地址限制，独立于命令网络访问和浏览器来源规则。此项不会限制原生模块或所创建进程的目标地址。键名`application.network.domains`类型 / 取值`table<allow | deny>`详细信息桌面应用请求的精确域名规则。启用策略后，仅允许向显式放行的域名发送 HTTPS 和 WSS 请求。子域名不会自动获准。键名`application.network.domains.<domain>`类型 / 取值`allow | deny`详细信息允许或拒绝确切的域名。请使用不含 URL 协议、端口或通配符的域名。键名`application.network.enabled`类型 / 取值`boolean`详细信息存在此表时默认为 true。为 true 时，桌面应用对外发送请求的域名必须被显式允许。域名映射为空时不允许访问任何外部目标。如果应用网络策略不存在或此值为 false，则此策略不限制目标地址。键名`application.storage`类型 / 取值`table`详细信息在支持托管存储的桌面版本中，为新创建的内容固定存储位置。每个路径分别覆盖对应的本地偏好设置。存储设置不会限制文件系统访问。键名`application.storage.default_project_parent`类型 / 取值`string (absolute path)`详细信息通过“从头开始”创建本地项目时使用的父目录。键名`application.storage.projectless_workspace_root`类型 / 取值`string (absolute path)`详细信息在项目之外新建聊天时使用的根目录。键名`apps`类型 / 取值`table`详细信息以应用标识符为键的托管应用要求。这些要求可以禁用应用，也可以约束单个工具的审批行为。键名`apps.<id>.enabled`类型 / 取值`boolean`详细信息设为 `false` 可禁用应用。合并多个要求来源时，禁用要求仍会限制该应用。键名`apps.<id>.tools.<tool>.approval_mode`类型 / 取值`auto | prompt | writes | approve`详细信息为单个应用工具设置托管审批模式。键名`auto_review`类型 / 取值`table`详细信息托管的自动审查要求。键名`auto_review.ignore_rules`类型 / 取值`array<string>`详细信息指定完整模型 Slug，使 Codex 对这些模型忽略命令执行策略中的 `allow` 前缀规则。Slug 必须完全匹配，包括已有的提供方命名空间。`required_on_models` 接受不含命名空间的别名，此项要求使用完整 Slug。拒绝规则和网络规则仍然适用。键名`auto_review.required_on_models`类型 / 取值`array<string>`详细信息必须使用自动审查的模型 Slug。Slug 不能为空，不得包含提供方命名空间，首尾不得有空白字符。多个要求来源中的列表会合并。键名`browser_use`类型 / 取值`table`详细信息智能体操作浏览器时适用的托管要求。键名`browser_use.allow_global_persistent_approval`类型 / 取值`boolean`详细信息设为 `false` 可阻止浏览器功能创建或使用覆盖所有站点的 `Always allow` 审批，例如允许从任意站点下载。系统会忽略已保存的审批，但不会将其删除。设为 `true` 或省略此项不会创建审批。键名`browser_use.allow_history_access`类型 / 取值`boolean`详细信息设为 `false` 可阻止智能体通过浏览器功能读取浏览历史记录。设为 `true` 或省略时，仍沿用常规的历史记录设置和可用性检查。键名`browser_use.allow_webmcp`类型 / 取值`boolean`详细信息对于符合条件的托管套餐，允许通过工作空间策略访问站点工具（WebMCP）。设为 `true` 或不设置时，此策略均允许访问。设为 `false` 会关闭这一访问途径。如果该功能已向用户的账号开放，用户仍可能具有访问权限。浏览器设置和站点权限仍然适用。键名`browser_use.default_origin_policy`类型 / 取值`table`详细信息如果 `browser_use.origins` 下没有匹配条目定义某项浏览器设置，则使用此处的回退值。匹配的来源规则会替换同一策略来源中的回退值。随后，Codex 会在托管要求和用户配置的结果中采用较严格的一项。键名`browser_use.default_origin_policy.access`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体在采用回退策略的来源上操作浏览器。拒绝访问某个来源也会阻止在该来源上传、下载、使用完整浏览器调试权限以及执行自动审查。`allow` 仅允许继续进行常规审批和策略检查。键名`browser_use.default_origin_policy.access_approval_lifetime`类型 / 取值`turn | thread`详细信息设置非持久性站点访问审批的有效期。`turn` 限于当前轮次，`thread` 则持续至当前线程结束。`persistent_approval` 单独控制 `Always allow` 是否可用。产品默认值为 `thread`。键名`browser_use.default_origin_policy.auto_review`类型 / 取值`allow | deny`详细信息使用 `deny` 可对采用回退策略的来源跳过自动审查，改为向用户请求审批。使用 `allow` 时，只要其他设置允许，自动审查仍然可用。键名`browser_use.default_origin_policy.downloads`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体通过浏览器从采用回退策略的来源下载。`allow` 仅允许继续进行常规审批和策略检查。键名`browser_use.default_origin_policy.full_cdp_access`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止对采用回退策略的来源使用完整 Chrome DevTools Protocol（CDP）访问权限。`allow` 仅允许继续进行常规的主动启用和审批检查。键名`browser_use.default_origin_policy.persistent_approval`类型 / 取值`boolean`详细信息设为 `false` 可阻止浏览器功能为采用回退策略的来源保存或使用 `Always allow` 审批。当前轮次或线程的审批仍可生效。`true` 使 `Always allow` 在其他条件允许时可用，但不会创建审批。键名`browser_use.default_origin_policy.uploads`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体通过浏览器向采用回退策略的来源上传。`allow` 仅允许继续进行常规审批和策略检查。键名`browser_use.disable_auto_review`类型 / 取值`boolean`详细信息设为 `true` 可跳过浏览器功能的自动审查，改为向用户请求审批。设为 `false` 或省略时，只要其他设置允许，自动审查仍然可用。键名`browser_use.extension`类型 / 取值`table`详细信息智能体通过受支持的 Chromium 浏览器扩展程序操作浏览器时适用的托管设置。键名`browser_use.extension.request_headers`类型 / 取值`array<table>`详细信息在受支持的 Chromium 扩展程序中，为智能体控制的标签页所发出的请求添加最多 16 个 HTTP 请求头。使用空列表则不发送任何托管请求头。键名`browser_use.extension.request_headers[].name`类型 / 取值`string`详细信息请求头名称。不得使用 `Authorization`、`Cookie` 等保留名称。名称和值均只支持 `{{session_id}}` 这一替换占位符。键名`browser_use.extension.request_headers[].value`类型 / 取值`string`详细信息随匹配的浏览器请求发送的请求头值。键名`browser_use.origins`类型 / 取值`map<string, table>`详细信息针对特定来源的浏览器策略。键的格式为 `<scheme>://<host-pattern>[:<port>]`，协议为 `http` 或 `https`。可使用精确主机名、仅匹配子域名的 `*.example.com`，或匹配基础域名及其子域名的 `**.example.com`。其他 `*` 通配符可以跨越点号，因此 `region*.example.com` 也匹配 `region.api.example.com`。主机名为 `*` 时，匹配使用该协议的所有主机。协议和非默认端口会影响匹配，显式指定的默认端口会在规范化时移除。路径、查询参数、内嵌用户名或密码，以及协议或端口中的通配符均无效。在 TOML 中，请用引号括起模式，例如 `[browser_use.origins."https://**.example.com"]`。键名`browser_use.origins.<pattern>`类型 / 取值`table`详细信息适用于匹配此模式的来源的策略。如果多个模式匹配，Codex 会为每项能力采用最严格的值。`deny` 优先于 `allow`，`false` 优先于 `true`，`turn` 优先于 `thread`。键名`browser_use.origins.<pattern>.access`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体在匹配的来源上操作浏览器。拒绝访问也会阻止在这些来源上传、下载、使用完整浏览器调试权限以及执行自动审查。`allow` 仅允许继续进行常规审批和策略检查。键名`browser_use.origins.<pattern>.access_approval_lifetime`类型 / 取值`turn | thread`详细信息设置匹配来源的非持久性站点访问审批的有效期。`turn` 限于当前轮次，`thread` 则持续至当前线程结束。`persistent_approval` 单独控制 `Always allow` 是否可用。键名`browser_use.origins.<pattern>.auto_review`类型 / 取值`allow | deny`详细信息使用 `deny` 可对匹配的来源跳过自动审查，改为向用户请求审批。使用 `allow` 时，只要其他设置允许，自动审查仍然可用。键名`browser_use.origins.<pattern>.downloads`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体通过浏览器从匹配的来源下载。`allow` 仅允许继续进行常规审批和策略检查。键名`browser_use.origins.<pattern>.full_cdp_access`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止对匹配的来源使用完整 Chrome DevTools Protocol（CDP）访问权限。`allow` 仅允许继续进行常规的主动启用和审批检查。键名`browser_use.origins.<pattern>.persistent_approval`类型 / 取值`boolean`详细信息设为 `false` 可阻止浏览器功能为匹配的来源保存或使用 `Always allow` 审批。当前轮次或线程的审批仍可生效。`true` 使 `Always allow` 在其他条件允许时可用，但不会创建审批。键名`browser_use.origins.<pattern>.uploads`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止智能体通过浏览器向匹配的来源上传。`allow` 仅允许继续进行常规审批和策略检查。键名`chatgpt_base_url`类型 / 取值`string`详细信息在身份验证和获取云端策略之前强制指定 ChatGPT 服务的基础 URL。此项不会配置 Codex 的所有网络目标。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。键名`check_for_update_on_startup`类型 / 取值`boolean`详细信息强制指定 Codex 启动时是否检查更新。键名`cli_auth_credentials_store`类型 / 取值`file | keyring | auto | ephemeral`详细信息在加载身份验证信息前强制指定 CLI 凭据存储方式。`file` 使用 `CODEX_HOME/auth.json`。`keyring` 要求使用操作系统凭据存储。`auto` 在系统凭据存储不可用时回退到文件。`ephemeral` 仅在当前进程的内存中保留凭据。请通过本地系统要求文件或 macOS MDM 设置此项。云端托管值会被忽略。键名`computer_use`类型 / 取值`table`详细信息智能体在原生桌面应用中执行操作时适用的托管要求。托管应用规则和 `config.toml` 应用规则均会强制执行。每个策略来源都必须允许该应用。键名`computer_use.allow_locked_computer_use`类型 / 取值`boolean`详细信息设为 `false` 可阻止用户在受管理的 macOS 设备上启用锁屏使用功能。此要求会移除启用控件。如果此前已启用锁屏使用，此要求不会将其关闭。省略时遵循产品常规可用性条件。键名`computer_use.allow_persistent_approval`类型 / 取值`boolean`详细信息设为 `false` 可移除跨会话保存应用审批的选项。当前会话的审批仍然可用。设为 `true` 或省略此项不会批准任何应用。键名`computer_use.default_app_access`类型 / 取值`allow | deny`详细信息原生应用不匹配任何平台专用规则时的回退访问策略。`deny` 阻止访问。`allow` 仅允许继续进行常规审批和策略检查。产品默认值为 `allow`。键名`computer_use.macos`类型 / 取值`table`详细信息计算机使用功能在 macOS 上的应用规则。键名`computer_use.macos.bundle_ids`类型 / 取值`map<string, allow | deny>`详细信息将确切的 macOS 应用包标识符映射到 `allow` 或 `deny`。匹配的规则会替换同一策略来源中的 `computer_use.default_app_access`。托管要求或用户配置中的任一拒绝规则仍会阻止访问。键名`computer_use.macos.bundle_ids.<bundle-id>`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止访问具有此确切应用包标识符的应用。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。键名`computer_use.windows`类型 / 取值`table`详细信息计算机使用功能针对已打包和未打包 Windows 应用的规则。键名`computer_use.windows.aumids`类型 / 取值`map<string, allow | deny>`详细信息将已签名打包应用确切的已注册应用程序用户模型 ID（AUMID）映射到 `allow` 或 `deny`。匹配的规则会替换同一策略来源中的 `computer_use.default_app_access`。键名`computer_use.windows.aumids.<aumid>`类型 / 取值`allow | deny`详细信息使用 `deny` 可阻止访问具有此确切标识的打包应用。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。键名`computer_use.windows.exes`类型 / 取值`array<table>`详细信息针对已签名且未打包的 Windows 可执行文件的规则。规则匹配可执行文件经验证的发布者和已签名的版本信息，不匹配其路径或当前文件名。同时匹配时，拒绝规则优先于允许规则。未签名的可执行文件使用 `computer_use.default_app_access`。如果无法明确验证可执行文件的签名身份，则会阻止该文件。键名`computer_use.windows.exes[].access`类型 / 取值`allow | deny`详细信息必填。指定对匹配的可执行文件是否允许访问。`deny` 阻止访问。`allow` 仅覆盖此策略来源的默认值，其他策略来源和常规审批流程仍须允许该应用。键名`computer_use.windows.exes[].binary_name`类型 / 取值`string`详细信息可选。取自可执行文件已签名版本信息中的 `OriginalFilename`。匹配时不区分大小写。如果匹配发布者和产品的规则要求此值，但可执行文件未提供，计算机使用功能会阻止该文件。键名`computer_use.windows.exes[].product_name`类型 / 取值`string`详细信息必填。必须与可执行文件已签名版本信息中的 `ProductName` 完全一致。键名`computer_use.windows.exes[].publisher_name`类型 / 取值`string`详细信息必填。来自可执行文件受信任签名证书的确切发布者名称，格式为 Windows X.500 可分辨名称。键名`config_server`类型 / 取值`table`详细信息将 Codex 注册到配置服务器。请在管理员控制的本地要求中设置此项。键名`config_server`类型 / 取值`table`详细信息通过本地托管要求将 Codex 注册到配置服务器。Codex 从该服务器获取策略包。云端策略不能自行指定提供该策略的服务器。键名`config_server.base_url`类型 / 取值`string (HTTPS URL)`详细信息管理员注册的配置服务器的基础 URL。Codex 会在此 URL 后附加 /codex/config/bundle。键名`config_server.base_url`类型 / 取值`string`详细信息必填的 HTTPS 基础 URL。Codex 会在其后附加 `/codex/config/bundle`。基础 URL 不得包含凭据、查询参数或片段。键名`config_server.oauth`类型 / 取值`table`详细信息可选的企业登录设置。省略此表即可在不提供凭据的情况下获取配置包。键名`config_server.oauth`类型 / 取值`table`详细信息登录配置服务器的 OAuth 设置。必须提供 `authorization_url`、`token_url` 和非空的 `client_id`。可选字段为 `device_authorization_url`、`resource`、`scopes`（默认为空列表）和 `redirect_port`（不能为零）。所有端点 URL 都必须使用 HTTPS。键名`config_server.oauth.authorization_url`类型 / 取值`string (HTTPS URL)`详细信息通过浏览器进行企业登录时使用的授权端点。配置 OAuth 时必填。键名`config_server.oauth.client_id`类型 / 取值`string`详细信息为 Codex 注册的公开 OAuth 客户端 ID。配置 OAuth 时必填。键名`config_server.oauth.redirect_port`类型 / 取值`number`详细信息127.0.0.1 上用于浏览器回调的可选端口。默认由 Codex 选择可用端口。键名`config_server.oauth.resource`类型 / 取值`string`详细信息身份提供方要求的 OAuth 资源标识符。此项可选。键名`config_server.oauth.scopes`类型 / 取值`array<string>`详细信息要向身份提供方请求的可选 OAuth 权限范围。键名`config_server.oauth.token_url`类型 / 取值`string (HTTPS URL)`详细信息企业登录和刷新令牌时使用的令牌端点。配置 OAuth 时必填。键名`default_permissions`类型 / 取值`string`详细信息托管的默认权限配置方案。`allowed_permission_profiles` 必须允许该方案。请显式设置此项以确保行为可预测。省略时，Codex 默认使用 `:workspace` 的前提是 `:workspace` 和 `:read-only` 均被显式允许。键名`enforce_residency`类型 / 取值`string`详细信息要求 Codex 服务流量使用受支持的数据驻留区域。目前接受 `us`。键名`features`类型 / 取值`table`详细信息固定的功能设置值。运行时功能请使用 `config.toml` 中的规范名称。此处也支持文档列出的应用专用要求键。键名`features.<name>`类型 / 取值`boolean`详细信息要求文档列出的运行时或应用功能保持启用或禁用。键名`features.api_key_cyber_access_programs`类型 / 取值`boolean`详细信息使用 API 密钥进行身份验证时，允许 Codex 在发给内置 OpenAI 提供方的请求中附上显式选择的网络安全访问计划。账号和模型必须已经具备该计划的访问权限。键名`features.apps`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用应用集成。键名`features.browser_annotation_api`类型 / 取值`boolean`详细信息设为 `false` 可阻止内置浏览器使用网站提供的自定义批注功能。用户仍可自行批注网页。设为 `true` 时，如果应用和账号均支持，即可使用自定义批注功能。键名`features.browser_use`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可禁用由智能体操作的浏览器功能。键名`features.browser_use_external`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可阻止 Codex 通过 ChatGPT 浏览器扩展程序操作受支持的浏览器，包括已有标签页和已登录的会话。键名`features.browser_use_full_cdp_access`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可禁用本地运行时的完整 Chrome DevTools Protocol 访问权限（包括浏览器开发者模式），并阻止 ChatGPT 桌面应用启用相应设置。省略时遵循产品常规可用性条件。键名`features.computer_use`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可禁用计算机使用、录制与回放，以及相关的安装或启用流程。键名`features.fast_mode`类型 / 取值`boolean`详细信息允许或禁止受管理用户使用快速模式。旧版应用服务器也使用此设置控制超快模式。键名`features.guardian_approval`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用 Guardian 审批。键名`features.in_app_browser`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可禁用由用户直接打开和控制的内置浏览器面板。键名`features.in_app_chat`类型 / 取值`boolean`详细信息设为 `false` 可在 ChatGPT 桌面应用中隐藏 ChatGPT 对话界面（包括独立的工作模式界面，如有）及相关云端自动化界面。此设置不会阻止 ChatGPT 语音，也不会停止现有的云任务。设为 `true` 不会绕过账号、工作空间权限或功能发布范围检查。键名`features.in_app_dictation`类型 / 取值`boolean`详细信息设为 `false` 可禁用桌面应用的应用内听写功能。设为 `true` 不会绕过其他可用性检查。键名`features.in_app_local_automation`类型 / 取值`boolean`详细信息设为 `false` 可禁用桌面应用中的本地计划任务。设为 `true` 不会绕过其他可用性检查。键名`features.in_app_updates`类型 / 取值`boolean`详细信息在 `requirements.toml` 中将此项设为 `false` 可禁用应用内更新。省略此要求时，默认启用更新。键名`features.in_app_voice`类型 / 取值`boolean`详细信息设为 `false` 可禁用桌面应用中的 Codex 实时语音。请使用 `features.in_app_dictation` 单独管理听写功能。键名`features.memories`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用记忆功能。键名`features.multi_agent`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用多智能体功能。键名`features.pets`类型 / 取值`boolean`详细信息设为 `false` 可禁用桌面应用中的宠物功能，包括宠物创建功能。键名`features.pets_creation`类型 / 取值`boolean`详细信息设为 `false` 可禁止在桌面应用中创建自定义宠物。如果您允许使用宠物，用户仍可选择现有宠物或安装他人分享的宠物。键名`features.plugin_sharing`类型 / 取值`boolean`详细信息在云端托管的 `requirements.toml` 中将此项设为 `false`，可禁止在工作空间中共享本地构建的插件。键名`features.plugins`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用插件。键名`features.realtime_conversation`类型 / 取值`boolean`详细信息设为 `false` 可禁用 Codex CLI 中实验性的 `/voice` 命令。请勿依赖此设置阻止桌面应用中的 [ChatGPT 语音](../features/voice.md)或应用服务器上的语音会话。设为 `true` 不会绕过客户端或功能发布范围检查。键名`features.remote_plugin`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用远程插件目录。键名`features.standalone_web_search`类型 / 取值`boolean`详细信息实验性功能。如果原本可以通过 MCP 使用托管搜索，将此项设为 `true` 可保留桌面应用的原生网页搜索配置。键名`features.ultrafast_mode`类型 / 取值`boolean`详细信息允许或禁止受管理用户使用超快模式。在支持独立速度设置的应用服务器上，即使禁用了快速模式，此设置也会生效。可用性取决于模型和账号。键名`features.workspace_dependencies`类型 / 取值`boolean`详细信息为受管理用户固定启用或禁用随附的工作空间依赖项运行时。键名`feedback`类型 / 取值`table`详细信息托管反馈设置。键名`feedback.enabled`类型 / 取值`boolean`详细信息强制指定用户能否在各 Codex 客户端提交反馈。键名`guardian_policy_config`类型 / 取值`string`详细信息用于替换默认自动审查策略的托管 Markdown 文本。此设置优先于本地 `[auto_review].policy`。空白值会被忽略。键名`hooks`类型 / 取值`table`详细信息管理员强制执行的托管生命周期钩子。必须指定托管钩子目录。事件模式与内联 `[hooks]` 配置在 `config.toml` 中使用的模式相同。键名`hooks.<Event>`类型 / 取值`array<table>`详细信息钩子事件的匹配器组，例如 `PreModelRequest`、`PostModelRequest`、`PreToolUse`、`PermissionRequest`、`PostToolUse`、`PreCompact`、`PostCompact`、`SessionStart`、`SessionEnd`、`SubagentStart`、`SubagentStop`、`UserPromptSubmit` 或 `Stop`。键名`hooks.<Event>[].hooks`类型 / 取值`array<table>`详细信息匹配器组的钩子处理程序。支持命令钩子和 MCP 工具钩子。系统会解析提示词和智能体钩子处理程序，但会跳过执行。键名`hooks.<Event>[].hooks[].additionalContextLimit`类型 / 取值`integer`详细信息每个处理程序的大致 Token 阈值。超过阈值时，系统会将过长的 `additionalContext` 保存到磁盘，并向模型显示较短的预览。默认为 `2500`。设为 `0` 时会将完整上下文直接传给模型。请参阅[处理较大的钩子输出](../hooks.md#large-hook-output)。键名`hooks.<Event>[].hooks[].async`类型 / 取值`boolean`详细信息在后台运行命令钩子，不延迟触发该钩子的操作。默认为 `false`。`SessionEnd` 始终同步运行。请参阅[在后台运行钩子](../hooks.md#run-hooks-in-the-background)。键名`hooks.<Event>[].hooks[].commandWindows`类型 / 取值`string`详细信息仅在 Windows 上覆盖命令钩子使用的命令。也接受 TOML 别名 `command_windows`。键名`hooks.managed_dir`类型 / 取值`string (absolute path)`详细信息macOS 和 Linux 上存放托管钩子脚本的目录。加载托管钩子前，Codex 会验证路径是否为绝对路径以及目录是否存在。键名`hooks.windows_managed_dir`类型 / 取值`string (absolute path)`详细信息Windows 上存放托管钩子脚本的目录。加载托管钩子前，Codex 会验证路径是否为绝对路径以及目录是否存在。键名`in_app_browser`类型 / 取值`table`详细信息内置浏览器面板的要求。这些设置不控制由智能体操作的浏览器功能。键名`in_app_browser.allow_external_browser_settings_import`类型 / 取值`boolean`详细信息设为 `false` 可阻止用户从外部浏览器向内置浏览器导入设置或浏览数据。设为 `true` 或省略时，只要其他产品检查允许，导入功能就仍然可用。此项仅适用于托管设置，无法通过 `config.toml` 覆盖。键名`log_dir`类型 / 取值`string (path)`详细信息强制指定 Codex 写入本地日志文件的目录。键名`marketplaces`类型 / 取值`table`详细信息管理员对插件市场来源的要求。当 `restrict_to_allowed_sources` 为 `true` 时，规则生效。键名`marketplaces.allowed_sources`类型 / 取值`table`详细信息允许的市场来源，以管理员选择的规则名称为键。不同名称的规则会跨要求层累积，同名规则下的字段遵循常规层级优先顺序。键名`marketplaces.allowed_sources.<name>`类型 / 取值`table`详细信息一条允许来源的规则。要求合并后，最终的 `source` 值决定 Codex 解析哪些同级字段。键名`marketplaces.allowed_sources.<name>.host_pattern`类型 / 取值`string`详细信息`source = "host_pattern"` 时必填的正则表达式。Codex 将 HTTPS、SSH 或 SCP 格式的 Git 来源解析为小写主机名，再与表达式匹配。使用 `^` 和 `$` 可要求匹配完整主机名。键名`marketplaces.allowed_sources.<name>.path`类型 / 取值`string (absolute path)`详细信息`source = "local"` 时必填的本地市场目录。Codex 要求使用绝对路径，并在规范化后比较路径。键名`marketplaces.allowed_sources.<name>.ref`类型 / 取值`string`详细信息`git` 规则可选的精确 Git 引用。省略时，规则允许匹配代码仓库中的任意引用。键名`marketplaces.allowed_sources.<name>.source`类型 / 取值`git | host_pattern | local`详细信息市场来源匹配器类型。使用 `git` 匹配单个代码仓库，使用 `host_pattern` 通过正则表达式匹配 Git 主机，使用 `local` 匹配单个目录。键名`marketplaces.allowed_sources.<name>.url`类型 / 取值`string`详细信息`source = "git"` 时必填的 Git 代码仓库 URL。Codex 会先规范化已配置的 URL 和允许的 URL，再要求代码仓库完全匹配。键名`marketplaces.restrict_to_allowed_sources`类型 / 取值`boolean`详细信息为 `true` 时，添加市场、安装或刷新插件以及在运行时加载插件都要求配置的市场来源匹配 `allowed_sources`。OpenAI 精选的 Git 目录（包括 API 密钥目录）也必须匹配允许列表。随附的插件和远程安装的工作空间插件不属于此精选 Git 来源策略的范围。键名`mcp_servers`类型 / 取值`table`详细信息可以启用的 MCP 服务器允许列表。服务器名称（`<id>`）和身份必须同时匹配，才能启用 MCP 服务器。配置中未列入允许列表或身份不匹配的 MCP 服务器都会被禁用。键名`mcp_servers.<id>.identity`类型 / 取值`table`详细信息单个 MCP 服务器的身份规则。请设置 `command`（stdio）或 `url`（可流式传输 HTTP）中的一项。键名`mcp_servers.<id>.identity.command`类型 / 取值`string | table`详细信息可通过精确命令字符串允许 MCP stdio 服务器，也可使用匹配器表，要求可执行文件完全匹配且参数按顺序匹配。字符串形式不检查参数、`cwd`、`env` 或 `env_vars`。键名`mcp_servers.<id>.identity.command.args`类型 / 取值`array<table>`详细信息stdio 服务器的有序参数匹配器。配置的参数列表必须长度相同，且每个位置都必须匹配。命令匹配器不检查 `cwd`、`env` 或 `env_vars`。键名`mcp_servers.<id>.identity.command.args[].expression`类型 / 取值`string`详细信息`regex` 参数匹配器使用的正则表达式。表达式必须有效，且必须匹配完整的参数值。键名`mcp_servers.<id>.identity.command.args[].match`类型 / 取值`exact | prefix | regex`详细信息此参数位置的匹配方式。键名`mcp_servers.<id>.identity.command.args[].value`类型 / 取值`string`详细信息`exact` 或 `prefix` 参数匹配器使用的值。键名`mcp_servers.<id>.identity.command.executable`类型 / 取值`string`详细信息stdio 服务器配置的 `command` 必须完全匹配的可执行文件。键名`mcp_servers.<id>.identity.url`类型 / 取值`string | table`详细信息可通过精确 URL 字符串允许 MCP 可流式传输 HTTP 服务器，也可使用 `exact`、`prefix` 或 `regex` 值匹配器表。键名`mcp_servers.<id>.identity.url.expression`类型 / 取值`string`详细信息`regex` URL 匹配器使用的正则表达式。表达式必须有效，且必须匹配完整的 URL 值。键名`mcp_servers.<id>.identity.url.match`类型 / 取值`exact | prefix | regex`详细信息已配置的 MCP 服务器 URL 的匹配方式。键名`mcp_servers.<id>.identity.url.value`类型 / 取值`string`详细信息`exact` 或 `prefix` URL 匹配器使用的值。键名`model_catalog_json`类型 / 取值`string (path)`详细信息强制指定 Codex 启动时使用的 JSON 模型目录。键名`model_provider`类型 / 取值`string`详细信息强制指定模型提供方 ID，覆盖本地和会话配置。键名`model_providers`类型 / 取值`map<string, table>`详细信息托管模型提供方定义。每个条目会完整替换配置中相同 ID 的提供方，不会与用户定义逐字段合并。其他 ID 的提供方仍然可用。键名`model_providers.<id>`类型 / 取值`table`详细信息完整的托管提供方定义。使用与 `config.toml` 相同的提供方字段，包括 `name`、`base_url`、身份验证和传输设置。键名`models`类型 / 取值`table`详细信息包含 `[models.new_thread]` 表。键名`models.new_thread`类型 / 取值`table`详细信息启动新本地线程时应用的可选默认值。优先于用户和项目默认值，但可以通过显式设置覆盖。键名`models.new_thread.model`类型 / 取值`string`详细信息新线程的默认模型。显式覆盖模型或推理强度中的任一项时，系统会同时忽略这两个字段。键名`models.new_thread.model_reasoning_effort`类型 / 取值`string`详细信息新线程的默认推理强度。显式覆盖模型或推理强度中的任一项时，系统会同时忽略这两个字段。键名`models.new_thread.service_tier`类型 / 取值`string`详细信息新线程的默认服务层级。显式覆盖服务层级时，系统会忽略此字段。键名`network_proxy`类型 / 取值`table`详细信息管理员为沙盒中的本地命令设置的网络要求。Codex 接受 `[network_proxy]` 及其别名 `[experimental_network]`。每个要求层只能使用其中一个名称。启用后，即使未启用 `features.network_proxy`，这些要求也可以启动命令网络代理。浏览器工具会单独检查托管网络拒绝规则和仅允许所列目标的列表。这些要求不会将浏览器流量路由到代理，也不会控制网页搜索、应用、MCP 服务器、原生应用或其他特定功能的流量。在受支持的托管 Codex 云端执行路径上，这些要求与独立的云端环境互联网设置共同约束命令网络访问。在策略允许的情况下，经审批的完整沙盒提权可以绕过命令代理。工作云端不会继承这些要求。键名`network_proxy.allow_local_binding`类型 / 取值`boolean`详细信息允许沙盒网络更广泛地访问本地或专用网络。在受支持的 Codex 云端代理路径上，显式设置 false 可以阻止访问上游代理，即使域名已被允许。仅当适用的要求、选定的网络配置方案和代理功能设置均未提供值时，此项才默认为 true。继承的 false 仍视为显式值。受支持且优先级较高的云端覆盖设置可以更改此值，无需放宽适用于本地环境的全局策略，也无需添加域名允许条目。请验证执行器是否支持。请勿将此云端默认值应用于本地环境。键名`network_proxy.allow_upstream_proxy`类型 / 取值`boolean`详细信息允许沙盒网络串联环境中配置的上游代理。键名`network_proxy.allowed_domains`类型 / 取值`array<string>`详细信息启用托管网络代理时，管理员为沙盒命令网络访问设置的允许规则。这些规则不适用于网页搜索、应用或 MCP 服务器。请勿与 `network_proxy.domains` 同时使用。键名`network_proxy.dangerously_allow_all_unix_sockets`类型 / 取值`boolean`详细信息允许访问任意 Unix 套接字目标，不再限于允许列表。仅在严格受控的环境中使用。键名`network_proxy.dangerously_allow_non_loopback_proxy`类型 / 取值`boolean`详细信息允许 `[network_proxy]` 要求使用非回环监听地址。启用后，localhost 以外的主机也可能访问监听器。键名`network_proxy.denied_domains`类型 / 取值`array<string>`详细信息管理员以列表形式定义的沙盒网络拒绝规则。请勿与 `network_proxy.domains` 同时使用。键名`network_proxy.domains`类型 / 取值`map<string, allow | deny>`详细信息管理员以映射形式定义的沙盒网络域名策略。支持精确主机名、仅匹配子域名的 `*.example.com`、匹配根域名及其子域名的 `**.example.com`，以及全局 `*` 允许规则。建议限定规则范围，因为 `*` 会广泛开放对公网的出站访问。在同一策略内，环境规则可以替换同名的全局域名键。优先级较高的值会替换同名键的值，其他继承的键保持有效。合并后，如果另一条 `deny` 规则也匹配请求（包括继承的通配符规则），仍会阻止该请求。空的环境映射不会清除全局规则。请验证执行器是否支持。请勿与 `network_proxy.allowed_domains` 或 `network_proxy.denied_domains` 同时使用。键名`network_proxy.domains.<pattern>`类型 / 取值`allow | deny`详细信息允许或拒绝沙盒访问与该域名模式匹配的网络目标。如果多个模式匹配，拒绝规则优先。键名`network_proxy.enabled`类型 / 取值`boolean`详细信息启用沙盒网络要求。如果当前沙盒禁用了命令网络访问，此设置不会授予网络访问权限。键名`network_proxy.http_port`类型 / 取值`integer`详细信息`[network_proxy]` 要求使用的回环 HTTP 监听端口。键名`network_proxy.managed_allowed_domains_only`类型 / 取值`boolean`详细信息启用网络要求且此项为 true 时，常规用户配置和单个域名的审批都无法扩展托管代理的允许列表。如果配置或继承的允许条目均未生效，普通托管命令就没有可访问的目标。仅含拒绝规则的策略不会放行互联网中的其余目标。此要求不涵盖所有工具，也不涵盖经审批的完整沙盒提权。键名`network_proxy.review_domains`类型 / 取值`array<string>`详细信息对于匹配的主机，即使命中允许规则，也必须经过网络访问审批。显式拒绝规则优先。获批的请求仍须接受 DNS 和专用地址检查。默认为空列表。键名`network_proxy.socks_port`类型 / 取值`integer`详细信息`[network_proxy]` 要求使用的回环 SOCKS5 监听端口。键名`network_proxy.unix_sockets`类型 / 取值`map<string, allow | deny>`详细信息管理员为 macOS 沙盒网络管理的 Unix 套接字允许列表。必须使用绝对路径。键名`network_proxy.unix_sockets.<path>`类型 / 取值`allow | deny`详细信息在 macOS 上，`allow` 将 Unix 套接字绝对路径加入允许列表，`deny` 将其排除。启用允许所有 Unix 套接字的设置时，`deny` 条目无法阻止访问套接字。键名`otel`类型 / 取值`table`详细信息强制执行指定的 OpenTelemetry 设置。每个导出器设置会完整替换对应的导出器定义。追踪跨度属性和 tracestate 字段仅覆盖匹配的条目。键名`otel.environment`类型 / 取值`string`详细信息强制指定遥测数据的环境标签。键名`otel.exporter`类型 / 取值`none | otlp-http | otlp-grpc`详细信息强制指定日志导出器，包括端点、请求头和 TLS 设置。键名`otel.headers_helper`类型 / 取值`string`详细信息在系统要求或 MDM 中指定 OTLP/HTTP 请求头辅助程序的绝对路径。请在同一要求层中配置使用该程序的导出器。键名`otel.headers_helper_refresh_interval_ms`类型 / 取值`integer (positive)`详细信息托管请求头辅助程序的刷新间隔，以毫秒为单位。默认值为 1740000（29 分钟）。键名`otel.log_agent_responses`类型 / 取值`boolean`详细信息控制 OTLP 日志是否包含主智能体及其创建的子智能体的最终回复文本。键名`otel.log_guardian_assessments`类型 / 取值`boolean`详细信息控制 OTLP 日志是否包含已完成的自动审批评估及其理由。键名`otel.log_sse_deltas`类型 / 取值`boolean`详细信息控制日志是否包含名称以 `.delta` 结尾且成功发送的服务器发送事件。键名`otel.log_user_prompt`类型 / 取值`boolean`详细信息控制导出的日志是否包含用户提示词文本。键名`otel.metrics_exporter`类型 / 取值`none | statsig | otlp-http | otlp-grpc`详细信息强制指定指标导出器。Statsig 导出器遵循 `analytics.enabled` 设置。显式配置的 OTLP 指标导出器独立于此设置运行。键名`otel.span_attributes`类型 / 取值`map<string,string>`详细信息逐项强制指定导出的追踪跨度上的字符串属性。对于同一属性，以优先级较高的要求为准。键名`otel.tool_result`类型 / 取值`table`详细信息将工具结果的日志设置作为一个整体强制执行。使用空表会强制使用默认字节数上限。键名`otel.tool_result.max_bytes`类型 / 取值`integer (nonnegative)`详细信息日志中每条工具结果文本的最大 UTF-8 字节数，不含截断提示。存在此托管表时，默认为 `2048`。键名`otel.trace_exporter`类型 / 取值`none | otlp-http | otlp-grpc`详细信息强制指定追踪导出器，包括端点、请求头和 TLS 设置。键名`otel.tracestate`类型 / 取值`map<string,map<string,string>>`详细信息逐项强制指定 W3C tracestate 成员的字段。对于同一成员的同一字段，以优先级较高的要求为准。键名`permissions`类型 / 取值`table`详细信息管理员定义的权限配置方案，以方案名称为键。使用与 `config.toml` 相同的方案字段。键名`permissions.<name>`类型 / 取值`table`详细信息管理员定义的权限配置方案。名称不能以 `:` 开头，不能使用保留名称 `filesystem`，也不能与已加载配置中的方案重名。使用与 `config.toml` 相同的方案字段。完整的配置方案模式请参阅权限指南。键名`permissions.filesystem.deny_read`类型 / 取值`array<string>`详细信息管理员强制执行的文件系统读取限制。条目可以是路径或 glob 模式，用户无法通过本地配置放宽限制。键名`plugins`类型 / 取值`table`详细信息各插件专用的 MCP 服务器允许列表，以插件标识符为键。存在此表时，如果插件及其随附的服务器没有对应的匹配条目，该服务器会被禁用。键名`plugins.<plugin>.mcp_servers`类型 / 取值`table`详细信息单个插件随附的 MCP 服务器允许列表。插件服务器要求使用与顶层 `mcp_servers` 要求相同的精确身份和匹配器形式。键名`plugins.<plugin>.mcp_servers.<server>.identity`类型 / 取值`table`详细信息插件随附的单个 MCP 服务器的身份规则。请设置 `command`（stdio）或 `url`（可流式传输 HTTP）中的一项。键名`plugins.<plugin>.mcp_servers.<server>.identity.command`类型 / 取值`string | table`详细信息可通过精确命令字符串允许插件的 stdio MCP 服务器，也可使用匹配器表，要求可执行文件完全匹配且参数按顺序匹配。键名`plugins.<plugin>.mcp_servers.<server>.identity.command.args`类型 / 取值`array<table>`详细信息插件随附的 stdio 服务器的有序参数匹配器。配置的参数列表必须长度相同，且每个位置都必须匹配。键名`plugins.<plugin>.mcp_servers.<server>.identity.command.args[].expression`类型 / 取值`string`详细信息`regex` 参数匹配器使用的正则表达式。表达式必须匹配完整的参数值。键名`plugins.<plugin>.mcp_servers.<server>.identity.command.args[].match`类型 / 取值`exact | prefix | regex`详细信息此参数位置的匹配方式。键名`plugins.<plugin>.mcp_servers.<server>.identity.command.args[].value`类型 / 取值`string`详细信息`exact` 或 `prefix` 参数匹配器使用的值。键名`plugins.<plugin>.mcp_servers.<server>.identity.command.executable`类型 / 取值`string`详细信息插件随附的 stdio 服务器所配置的命令必须完全匹配的可执行文件。键名`plugins.<plugin>.mcp_servers.<server>.identity.url`类型 / 取值`string | table`详细信息可通过精确 URL 字符串允许插件的可流式传输 HTTP MCP 服务器，也可使用 `exact`、`prefix` 或 `regex` 值匹配器表。键名`plugins.<plugin>.mcp_servers.<server>.identity.url.expression`类型 / 取值`string`详细信息`regex` URL 匹配器使用的正则表达式。表达式必须匹配完整的 URL 值。键名`plugins.<plugin>.mcp_servers.<server>.identity.url.match`类型 / 取值`exact | prefix | regex`详细信息插件随附的 MCP 服务器 URL 的匹配方式。键名`plugins.<plugin>.mcp_servers.<server>.identity.url.value`类型 / 取值`string`详细信息`exact` 或 `prefix` URL 匹配器使用的值。键名`remote_sandbox_config`类型 / 取值`array<table>`详细信息特定主机的沙盒要求。对于同一要求来源，首个 `hostname_patterns` 与解析出的主机名匹配的条目会覆盖顶层 `allowed_sandbox_modes`。目前主机专用条目只能覆盖沙盒模式。键名`remote_sandbox_config[].allowed_sandbox_modes`类型 / 取值`array<string>`详细信息此主机专用条目匹配时允许使用的沙盒模式。键名`remote_sandbox_config[].hostname_patterns`类型 / 取值`array<string>`详细信息不区分大小写的主机名模式。`*` 匹配任意字符序列，`?` 匹配单个字符。键名`rules`类型 / 取值`table`详细信息管理员强制执行的命令规则，会与 `.rules` 文件中的规则合并。要求中定义的规则必须具有限制性。键名`rules.prefix_rules`类型 / 取值`array<table>`详细信息强制执行的前缀规则列表。每条规则必须包含 `pattern` 和 `decision`。键名`rules.prefix_rules[].decision`类型 / 取值`prompt | forbidden`详细信息必填。要求中的规则只能请求审批或禁止执行，不能直接允许执行。键名`rules.prefix_rules[].justification`类型 / 取值`string`详细信息可选的理由说明，会显示在审批提示或拒绝消息中。如果提供，内容不能为空。键名`rules.prefix_rules[].pattern`类型 / 取值`array<table>`详细信息以一系列模式标记表示的命令前缀。每个标记设置 `token` 或 `any_of` 中的一项。键名`rules.prefix_rules[].pattern[].any_of`类型 / 取值`array<string>`详细信息此位置允许匹配的备选标记列表。键名`rules.prefix_rules[].pattern[].token`类型 / 取值`string`详细信息此位置上的单个字面标记。键名`sqlite_home`类型 / 取值`string (path)`详细信息强制指定 Codex 存储 SQLite 运行时状态的目录。键名`unsafe_enforce_sqlite_journal_mode`类型 / 取值`boolean`详细信息在 Linux 上设为 `true`，即可在打开数据库进行写入之前，将 NFS 上现有 SQLite 数据库的日志模式从 WAL 迁移到 DELETE。默认为 `false`。挂载点必须支持跨主机 POSIX 锁。请在所有主机上停止使用这些数据库的所有其他 SQLite 客户端，直到迁移成功。替换后的文件保留原文件的模式位，所有者为执行迁移的用户，不会复制原文件的所有者、所属组或扩展 ACL。键名`windows`类型 / 取值`table`详细信息原生 Windows 沙盒要求。键名`windows.allow_mxc`类型 / 取值`boolean`详细信息设为 `false` 可禁止显式选择 MXC，也禁止通过 `features.prefer_mxc` 自动选择 MXC。省略此要求或设为 `true` 仅表示允许使用 MXC，不会启用或强制使用它。回退时仍适用旧版实现限制。键名`windows.allowed_sandbox_implementations`类型 / 取值`array<string>`详细信息允许使用的旧版原生 Windows 沙盒实现（`elevated` 和 `unelevated`）。列表不能为空。如果两种实现均被允许且未选择模式，Codex 优先使用 `elevated`。当 `mxc` 沙盒可用时，此列表不会限制它。键名`windows.require_mxc`类型 / 取值`boolean`详细信息在 Windows 上设为 `true` 后，实际使用的沙盒实现必须是 MXC。请另行选择 MXC。如果 Codex 无法使用 MXC，配置将失败，不会回退到旧版沙盒。

---

[全书目录](../../CATALOG.md) · [上一章 · 环境变量](environment-variables.md) · [下一章 · 审批与安全](../agent-approvals-security.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/config-file/config-reference)
