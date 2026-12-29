# 高级配置

[全书目录](../../CATALOG.md) · [上一章 · 配置示例](config-sample.md) · [下一章 · 环境变量](environment-variables.md)

<details>
<summary>本章目录</summary>

- [将这些示例用于工作云端的本地计算机访问功能](#section-44)
- [配置档案](#section-45)
- [通过 CLI 临时覆盖配置](#section-46)
- [配置和状态的存储位置](#section-47)
- [项目配置文件（`.codex/config.toml`）](#section-48)
- [钩子](#section-49)
- [智能体角色（`【agents】`，位于 `config.toml` 中）](#section-50)
- [项目根目录检测](#section-51)
- [自定义模型提供商](#section-52)
- [OSS 模式（本地提供商）](#section-55)
- [Azure 提供商和各提供商的参数调整](#section-56)
- [使用数据驻留的 API 组织](#section-57)
- [模型推理、回复详略和限制](#section-58)
- [审批策略和沙盒模式](#section-59)
- [Shell 环境策略](#section-61)
- [MCP 服务器](#section-62)
- [可观测性和遥测](#section-63)
- [通知](#section-77)
- [历史记录持久化](#section-79)
- [可点击的引用](#section-80)
- [查找项目指令](#section-81)
- [桌面应用](#section-82)
- [TUI 选项](#section-84)

</details>

如果您需要更细致地控制提供商、策略和集成，可以使用这些选项。如需快速上手，请参阅[配置基础](config-basic.md) 。

有关项目指令、可复用的能力、自定义斜杠命令、子智能体工作流和集成的背景信息，请参阅[自定义](../customization/overview.md) 。有关配置键，请参阅[配置参考](config-reference.md) 。

<a name="将这些示例用于工作云端的本地计算机访问功能"></a>

<a name="section-44"></a>

## 将这些示例用于工作云端的本地计算机访问功能

这些示例介绍的是 Codex 配置。如果您要调整示例，以便通过工作云端访问本地计算机，请先查阅[配置参考](config-reference.md) 。

- 策略适用范围： 对于具有本地访问权限的工作模式和 dot，启用托管策略后，共享的云端编排器受其支持的全局策略约束，连接的计算机则受适用的本地执行要求约束。工作模式的云端容器继续沿用现有的工作云端策略。 
- 本地执行： MDM 要求和旧版受管设备要求的优先级高于智能体安全策略。设备上的系统要求文件优先级低于智能体安全策略。 
- 企业钩子： 如果您的工作空间已启用此功能，管理员可以为受支持的生命周期事件和工具事件定义 MCP 钩子。这些钩子在云端协调器（编排器）上运行。即使工具在本地执行，云端编排也不支持命令钩子或来自本地配置或插件的钩子。 
- 审计： 在依赖这些钩子之前，请测试回调连接，确认它能收到哪些事件，并检查回调失败会如何影响任务。MCP 钩子无法提供完整的合规 API 审计记录。 
- 其他设置： 托管配置不会将自定义模型提供商和主机本地路径应用到此功能。有关网络限制和各字段的合并规则，请参阅[托管配置](../enterprise/managed-configuration.md) 。 

有关支持范围和设置方法，请参阅[钩子](../hooks.md) 。

<a name="配置档案"></a>

<a name="section-45"></a>

## 配置档案

您可以将配置层保存为具名的配置档案，并在 CLI 中切换档案。传入 `--profile profile-name` 时，Codex 先加载 `~/.codex/config.toml`，再叠加 `~/.codex/profile-name.config.toml` 中的设置。档案名称可以包含字母、数字、连字符和下划线。

请为每个配置档案创建单独的 TOML 文件。在文件顶层设置配置键，不要将其嵌套在 `[profiles.profile-name]` 下。

本示例使用 [GPT-6.1 Sol](../models.md) ，您登录的账号或工作空间需要有权访问该模型。如果无法访问，请选择您可以使用的模型。

````
# ~/.codex/deep-review.config.toml
model = "gpt-6.1-sol"
model_reasoning_effort = "medium"
approval_policy = "on-request"
model_catalog_json = "/Users/me/.codex/model-catalogs/deep-review.json"
````

````
codex --profile deep-review
codex exec --profile deep-review "review this change"
````

配置档案的优先级高于用户基础配置，低于项目和 CLI 配置，因此只需写入与基础配置不同的值。配置档案也可以覆盖 `model_catalog_json`。如果两个文件都设置了这个键，Codex 使用配置档案中的值。

从 Codex 0.134.0 开始，`--profile` 不再读取 `[profiles.profile-name]`（位于 `config.toml` 中），顶层的 `profile = "profile-name"` 选择器也不再受支持。请将旧版配置档案中的设置移至 `~/.codex/profile-name.config.toml`，然后删除对应的 `[profiles.profile-name]` 表和 `profile = "profile-name"` 选择器（两者均位于 `config.toml` 中）。

<a name="通过-cli-临时覆盖配置"></a>

<a name="section-46"></a>

## 通过 CLI 临时覆盖配置

您可以编辑 `~/.codex/config.toml`，也可以通过 CLI 仅为本次运行覆盖配置：

- 如果有专用参数，请优先使用，例如 `--model`。 
- 如需覆盖任意配置键，请使用 `-c` 或 `--config`。 

下面的模型覆盖示例同样需要 [GPT-6.1 Sol 访问权限](../models.md) 。如果您没有访问权限，请将其替换为您可用的模型：

````
# Dedicated flag
codex --model gpt-6.1-sol
# Generic key/value override (value is TOML, not JSON)
codex --config model='"gpt-6.1-sol"'
codex --config sandbox_workspace_write.network_access=true
codex --config 'shell_environment_policy.include_only=["PATH","HOME"]'
````

注意：

- 配置键可以使用点号设置嵌套值，例如 `mcp_servers.context7.enabled=false`。 
- `--config` 的值按 TOML 格式解析。如果不确定是否需要引号，请用引号括住值，避免 shell 按空格拆分。 
- 如果某个值无法按 TOML 格式解析，Codex 会将其视为字符串。 

<a name="配置和状态的存储位置"></a>

<a name="section-47"></a>

## 配置和状态的存储位置

Codex 将本地状态存储在 `CODEX_HOME` 下（默认为 `~/.codex`）。

其中常见的文件和状态包括：

- `config.toml`（本地配置） 
- `auth.json`（如果使用文件存储凭据），也可以使用操作系统的钥匙串或密钥环存储凭据 
- `history.jsonl`（如果已启用历史记录持久化） 
- 日志、缓存等按用户存储的其他状态 

有关身份验证的详细信息（包括凭据存储模式），请参阅[身份验证](../auth.md) 。如需查看完整的配置键列表，请参阅[配置参考](config-reference.md) 。

有关存放在代码仓库或系统路径中的共享默认设置、规则和技能，请参阅[团队配置](../enterprise/admin-setup.md#step-4-standardize-local-configuration-with-team-config) 。

如果您只需让内置 OpenAI 提供商连接到 LLM 代理、路由器或启用了数据驻留的项目，请设置 `openai_base_url`（位于 `config.toml` 中），无需定义新提供商。这样即可更改内置 `openai` 提供商的基础 URL，无需单独添加 `model_providers.<id>` 条目。

````
openai_base_url = "https://us.api.openai.com/v1"
````

<a name="项目配置文件codexconfigtoml"></a>

<a name="section-48"></a>

## 项目配置文件（`.codex/config.toml`）

除了用户配置，Codex 还会从代码仓库内的 `.codex/config.toml` 文件读取项目级覆盖设置。Codex 从项目根目录逐级查找到当前工作目录，加载沿途找到的每个 `.codex/config.toml` 文件。如果多个文件定义了同一个键，则以最接近工作目录的文件为准。

出于安全考虑，Codex 仅在项目受信任时加载项目级配置文件。如果项目不受信任，Codex 会忽略项目的 `.codex/` 配置层，包括 `.codex/config.toml`、项目本地钩子和项目本地规则。用户级和系统级配置层独立于项目配置，仍会加载。

项目配置中的相对路径（例如 `model_instructions_file`）以 `.codex/` 文件夹为基准解析，即 `config.toml` 所在的文件夹。

项目配置文件不能覆盖以下设置：重定向凭据、更改由主机控制的应用请求元数据、更改提供商身份验证方式、选择配置档案，或在本机运行通知或遥测命令。Codex 启动时如果在项目本地 `.codex/config.toml` 中发现以下键，会忽略这些键并发出警告：`openai_base_url`、`chatgpt_base_url`、`apps_mcp_product_sku`、`model_provider`、`model_providers`、`notify`、`profile`、`profiles`、`experimental_realtime_ws_base_url` 和 `otel`。请在用户级 `~/.codex/config.toml` 中设置提供商、通知和遥测相关的键，并使用 `--profile profile-name` 和 `~/.codex/profile-name.config.toml` 选择配置档案。

<a name="钩子"></a>

<a name="section-49"></a>

## 钩子

Codex 也可以从各个生效配置层所在目录加载生命周期钩子。您可以将钩子写在 `hooks.json` 文件中，也可以使用内联 `[hooks]` 表，将其写在 `config.toml` 文件中。

实际配置时最常用的四个位置是：

- `~/.codex/hooks.json` 
- `~/.codex/config.toml` 
- `<repo>/.codex/hooks.json` 
- `<repo>/.codex/config.toml` 

只有项目的 `.codex/` 层受信任时，才会加载项目本地钩子。用户级钩子不受项目是否受信任的影响。

内联 TOML 钩子使用与 `hooks.json` 相同的事件结构：

````
[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py"'
timeout = 30
statusMessage = "Checking Bash command"
````

如果同一配置层同时包含 `hooks.json` 和内联 `[hooks]` 表，Codex 会加载两者并发出警告。建议每层只使用一种写法。

有关当前的事件列表、输入字段、输出行为和限制，请参阅[钩子](../hooks.md) 。

<a name="智能体角色agents位于-configtoml-中"></a>

<a name="section-50"></a>

## 智能体角色（`[agents]`，位于 `config.toml` 中）

有关子智能体角色配置（`[agents]`，位于 `config.toml` 中），请参阅[子智能体](../agent-configuration/subagents.md) 。

<a name="项目根目录检测"></a>

<a name="section-51"></a>

## 项目根目录检测

Codex 从工作目录向上逐级查找项目配置（例如 `.codex/` 层和 `AGENTS.md`），直到项目根目录。

默认情况下，Codex 将包含 `.git` 的目录视为项目根目录。要自定义此行为，请设置 `project_root_markers`（位于 `config.toml` 中）：

````
# Treat a directory as the project root when it contains any of these markers.
project_root_markers = [".git", ".hg", ".sl"]
````

设置 `project_root_markers = []` 可跳过对父目录的搜索，将当前工作目录视为项目根目录。

<a name="自定义模型提供商"></a>

<a name="section-52"></a>

## 自定义模型提供商

如果您的组织提供模型网关，请按照[连接到网关](../enterprise/connect-to-a-gateway.md) 中的说明设置并验证客户端。如需在整个组织中部署，请参阅[部署网关](../enterprise/roll-out-a-gateway.md) 。

模型提供商定义 Codex 连接模型的方式，包括基础 URL、通信 API、身份验证方式和可选的 HTTP 请求头。请为每个自定义提供商选择唯一的 ID。Codex 为内置提供商保留了以下 ID：`openai`、`ollama`、`lmstudio`、`amazon-bedrock`、`amazon-bedrock-runtime` 和 `gcp`。

您可以定义更多提供商，并将 `model_provider` 指向其中一个：

````
model = "gpt-6.1-sol"
model_provider = "proxy"
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "http://proxy.example.com"
env_key = "OPENAI_API_KEY"
[model_providers.local_ollama]
name = "Ollama"
base_url = "http://localhost:11434/v1"
[model_providers.mistral]
name = "Mistral"
base_url = "https://api.mistral.ai/v1"
env_key = "MISTRAL_API_KEY"
````

如果自定义提供商支持独立的网页搜索端点，请在提供商配置中声明此能力：

````
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "https://proxy.example.com/v1"
env_key = "OPENAI_API_KEY"
supports_standalone_web_search = true
````

对于自定义提供商，此设置默认为 `false`。独立网页搜索仍在开发中，默认关闭。将提供商能力设为 `true` 不会启用此功能：提供商必须支持兼容的端点，所选模型和运行时也必须支持独立搜索。已配置的 [`web_search` 模式](../web-search.md) 和托管搜索限制仍然适用。

如有需要，可以添加请求头：

````
[model_providers.example]
http_headers = { "X-Example-Header" = "example-value" }
env_http_headers = { "X-Example-Features" = "EXAMPLE_FEATURES" }
````

如需通过组织的身份提供商登录，请使用[原生网关 OAuth](../enterprise/connect-to-a-gateway.md) 。在 `[model_providers.<id>.gateway_oauth]` 中配置授权 URL、令牌 URL 和公共客户端 ID。如果网关支持设备代码登录，请设置 `device_authorization_url`，以便 CLI 用户通过 SSH 登录。

如果提供商需要 Codex 从外部凭据辅助程序获取 Bearer 令牌，请使用基于命令的身份验证：

````
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "https://proxy.example.com/v1"
wire_api = "responses"

[model_providers.proxy.auth]
command = "/usr/local/bin/fetch-codex-token"
args = ["--audience", "codex"]
timeout_ms = 5000
refresh_interval_ms = 300000
````

身份验证命令不会收到 `stdin` 输入，且必须将令牌写入标准输出。Codex 会去除首尾空白字符，将空令牌视为错误，并按 `refresh_interval_ms` 指定的间隔主动刷新令牌。设置 `refresh_interval_ms = 0` 可改为仅在身份验证重试后刷新。请勿将 `[model_providers.<id>.auth]` 与 `env_key`、`experimental_bearer_token` 或 `requires_openai_auth` 配合使用。

<a name="amazon-bedrock-提供商"></a>

<a name="section-53"></a>

### Amazon Bedrock 提供商

如果使用 Bedrock Mantle 端点，请将 `model_provider` 设为 `amazon-bedrock`；如果使用 Runtime 端点，则设为 `amazon-bedrock-runtime`。要为 Mantle 选择 AWS 凭据和区域，请配置其 `aws` 表。

````
model_provider = "amazon-bedrock"
model = "<bedrock-model-id>"

[model_providers.amazon-bedrock.aws]
profile = "default"
region = "eu-central-1"
````

如果省略 `profile`，Codex 会使用标准 AWS 凭据链。请将 `region` 设为您希望用于处理请求且受 Bedrock 支持的区域。

有关完整设置流程、身份验证选项、受支持的模型和功能可用性，请参阅[将 ChatGPT 和 Codex 与 Amazon Bedrock 配合使用](../amazon-bedrock.md) 。

<a name="google-cloud-vertex-ai-提供商"></a>

<a name="section-54"></a>

### Google Cloud Vertex AI 提供商

要使用您的项目有权访问的 Vertex AI 模型，请在 `config.toml` 中设置内置提供商：

````
model_provider = "gcp"

[model_providers.gcp]
project_id = "my-project"
location = "global"
````

如果省略 `project_id` 或 `location`，Codex 会分别读取对应的环境变量 `GOOGLE_CLOUD_PROJECT` 或 `GOOGLE_CLOUD_LOCATION`。位置默认为 `global`。

要使用默认身份验证，请在运行 Codex 的计算机上安装 Google Cloud CLI。运行 `gcloud auth application-default login` 在本地登录。Codex 会运行 `gcloud auth application-default print-access-token` 获取访问令牌。

如需使用特定的 ADC 文件，请将 `credential_file` 设为该文件的绝对路径，配置位置为 `[model_providers.gcp]`。Codex 在运行身份验证命令时会将 `GOOGLE_APPLICATION_CREDENTIALS` 设为该路径。

如果您的部署使用不同的端点、令牌获取命令或静态请求头，请分别设置 `base_url`、`auth` 或 `http_headers`，配置位置为 `[model_providers.gcp]`。

<a name="oss-模式本地提供商"></a>

<a name="section-55"></a>

## OSS 模式（本地提供商）

传入 `--oss` 后，Codex 可以连接 Ollama 或 LM Studio 等本地“开源”提供商。使用 `--local-provider` 为单次运行选择提供商，或通过 `oss_provider` 设置默认提供商。如果两者均未设置，交互式 CLI 会提示您选择，而 `codex exec` 会报错并退出。

````
# Default local provider used with `--oss`
oss_provider = "ollama" # or "lmstudio"
````

<a name="azure-提供商和各提供商的参数调整"></a>

<a name="section-56"></a>

## Azure 提供商和各提供商的参数调整

````
[model_providers.azure]
name = "Azure"
base_url = "https://YOUR_PROJECT_NAME.openai.azure.com/openai"
env_key = "AZURE_OPENAI_API_KEY"
query_params = { api-version = "2025-04-01-preview" }
wire_api = "responses"
request_max_retries = 4
stream_max_retries = 10
stream_idle_timeout_ms = 300000
````

要更改内置 OpenAI 提供商的基础 URL，请使用 `openai_base_url`。请勿创建 `[model_providers.openai]`，因为内置提供商 ID 无法覆盖。

<a name="使用数据驻留的-api-组织"></a>

<a name="section-57"></a>

## 使用数据驻留的 API 组织

如果项目在创建时启用了[数据驻留](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt) ，您可以为该项目创建模型提供商，将 `base_url` 更新为带有[正确前缀](https://developers.openai.com/zh-Hans/api/docs/guides/data-residency#which-models-and-features-are-eligible-for-data-residency) 的地址。启用了数据驻留的 ChatGPT 工作空间无需自定义提供商。使用 ChatGPT 登录时，Codex 会遵循工作空间的数据驻留设置。

````
model_provider = "openaidr"
[model_providers.openaidr]
name = "OpenAI Data Residency"
base_url = "https://us.api.openai.com/v1" # Replace 'us' with domain prefix
````

<a name="模型推理回复详略和限制"></a>

<a name="section-58"></a>

## 模型推理、回复详略和限制

````
model_reasoning_summary = "none" # Disable summaries
model_verbosity = "low"          # Shorten responses
model_context_window = 128000    # Context window size
````

`model_verbosity` 仅适用于使用 Responses API 的提供商。使用 Chat Completions 的提供商会忽略此设置。

<a name="审批策略和沙盒模式"></a>

<a name="section-59"></a>

## 审批策略和沙盒模式

您可以选择审批的严格程度（决定 Codex 何时暂停以等待审批）和沙盒级别（决定文件和网络访问权限）。

有关编辑 `config.toml` 的说明，请参阅[常用沙盒和审批组合](../agent-approvals-security.md) 、[可写根目录中的受保护路径](../agent-approvals-security.md) 和[网络访问](../agent-approvals-security.md) 。

Codex 和 ChatGPT 不再支持 `approval_policy = "untrusted"`。有关受支持的设置以及如何根据项目配置实施更严格的审批，请参阅[从已停用的 `untrusted` 审批策略迁移](../agent-approvals-security.md) 。

有关同时配置文件系统和网络访问权限的测试版权限档案，请参阅[权限](../permissions.md) 。

您也可以使用细粒度审批策略（`approval_policy = { granular = { ... } }`），按类别允许发起审批请求或自动拒绝请求。这样，部分情况仍可正常进行交互式审批，而其他请求（例如 `request_permissions` 或技能脚本审批请求）则会自动被拒绝。

设置 `approvals_reviewer = "auto_review"` 可将符合条件的交互式审批请求交由自动审查处理。如需替换审查方使用的策略，请参阅[自动审查配置](../sandboxing/auto-review.md) 。

````
approval_policy = "on-request"  # Other options: never or { granular = { ... } }
approvals_reviewer = "user"     # Or "auto_review" for Auto-review
sandbox_mode = "workspace-write"
allow_login_shell = false       # Optional hardening: disallow login shells for shell tools

# Example granular approval policy:
# approval_policy = { granular = {
#   sandbox_approval = true,
#   rules = true,
#   mcp_elicitations = true,
#   request_permissions = false,
#   skill_approval = false
# } }

[sandbox_workspace_write]
exclude_tmpdir_env_var = false  # Allow $TMPDIR
exclude_slash_tmp = false       # Allow /tmp
writable_roots = ["/Users/YOU/.pyenv/shims"]
network_access = false          # Opt in to outbound network
````

<a name="具名权限档案"></a>

<a name="section-60"></a>

### 具名权限档案

有关内置档案、自定义档案语法，以及完整的文件系统和网络配置模型，请参阅[权限](../permissions.md) 。

有关完整的配置键列表及管理要求施加的限制，请参阅[配置参考](config-reference.md) 和[托管配置](../enterprise/managed-configuration.md) 。

在 workspace-write 模式下，即使工作空间的其他部分可写，某些环境仍会将 `.git/`、`.agents/`、`.codex/` 和 `.aws/` 设为只读。因此，`git commit` 等命令可能仍需获得审批才能在沙盒外运行。如果您希望 Codex 跳过特定命令（例如阻止在沙盒外运行 `git commit`），请使用[规则](../agent-configuration/rules.md) 。

完全禁用沙盒（仅当您的环境已隔离进程时使用）：

````
sandbox_mode = "danger-full-access"
````

<a name="shell-环境策略"></a>

<a name="section-61"></a>

## Shell 环境策略

`shell_environment_policy` 控制 Codex 将哪些环境变量传递给它启动的命令。使用 `inherit = "none"` 从空环境开始，或使用 `inherit = "core"` 仅继承一组精简的变量。您可以显式设置变量值并按变量名配置过滤规则，避免将不必要的密钥等敏感信息传递给命令。

````
[shell_environment_policy]
inherit = "core"
set = { MY_FLAG = "1" }
ignore_default_excludes = false

[shell_environment_policy.filters]
"AWS_*" = "exclude"
"AZURE_*" = "exclude"
````

过滤模式不区分大小写，支持 `*` 和 `?`。使用 `"exclude"` 可移除匹配的变量。如果任一模式使用 `"include"`，Codex 就只保留匹配至少一个包含模式的变量。包含模式不会恢复已排除的变量。不同配置层中的过滤键在合并时不区分大小写。

`ignore_default_excludes` 默认为 `true`，因此 Codex 不会自动移除名称中包含 `KEY`、`SECRET` 或 `TOKEN` 的变量。将其设为 `false`，可在执行显式过滤规则之前自动排除这些变量。

Codex 先应用自动排除规则，再应用自定义排除规则，然后应用 `set` 中的值，最后应用由包含模式组成的允许列表。由于 `set` 在排除规则之后生效，它可以恢复已排除的变量。允许列表仍然可以移除恢复的值。

现有配置仍可使用旧版 `exclude` 和 `include_only` 数组。请勿在同一配置层中将其中任一数组与 `[shell_environment_policy.filters]` 配合使用，Codex 会拒绝这种组合。

<a name="mcp-服务器"></a>

<a name="section-62"></a>

## MCP 服务器

有关配置详情，请参阅 [MCP 文档](../extend/mcp.md) 。

<a name="可观测性和遥测"></a>

<a name="section-63"></a>

## 可观测性和遥测

启用 OpenTelemetry（OTel）日志导出后，您可以跟踪 Codex 运行过程中的 API 请求、SSE 和其他事件、提示词，以及工具审批和执行结果。此功能默认关闭，可通过 `[otel]` 主动启用：

````
[otel]
environment = "staging"   # defaults to "dev"
exporter = "none"         # set to otlp-http or otlp-grpc to send events
log_user_prompt = false   # redact user prompts unless explicitly enabled
````

管理员可以在 [`requirements.toml`](../enterprise/managed-configuration.md)  中强制指定导出器和各项日志记录设置。

选择导出器：

````
[otel]
exporter = { otlp-http = {
  endpoint = "https://otel.example.com/v1/logs",
  protocol = "binary",
  headers = { "x-otlp-api-key" = "${OTLP_TOKEN}" }
}}
````

````
[otel]
exporter = { otlp-grpc = {
  endpoint = "https://otel.example.com:4317",
  headers = { "x-otlp-meta" = "abc123" }
}}
````

如果设置 `exporter = "none"`，Codex 会记录事件，但不会发送。导出器会异步批量发送事件，并在关闭时发送剩余事件。事件元数据包括服务名称、CLI 版本、环境标签、对话 ID、模型、沙盒和审批设置，以及各类事件特有的字段（请参阅[配置参考](config-reference.md) ）。

<a name="刷新收集器凭据"></a>

<a name="section-64"></a>

### 刷新收集器凭据

要刷新 OTLP/HTTP 收集器的凭据，请在 `~/.codex/config.toml` 中配置用于刷新凭据的辅助命令。

````
[otel]
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
headers_helper = "/opt/company/bin/otel-auth"
````

辅助程序必须将一个 JSON 对象写入标准输出，其中请求头名称和值都必须是字符串，例如 `{"Authorization":"Bearer example-token"}`。

Codex 在启动时运行辅助程序，之后每 29 分钟运行一次。如需更改刷新间隔，请将 `headers_helper_refresh_interval_ms` 设为大于零的毫秒数。辅助程序返回的请求头会覆盖同名的静态请求头。如果刷新失败，或辅助程序返回了无效的请求头，受影响的导出操作会暂停，直到辅助程序成功返回有效的请求头。

辅助程序支持通过 OTLP/HTTP 导出日志、跟踪数据和指标。您无法在项目配置中设置此辅助程序，也无法通过它修改托管导出器。有关系统级部署和通过 MDM 部署的说明，请参阅[托管收集器凭据](../enterprise/managed-configuration.md) 。

<a name="记录哪些事件"></a>

<a name="section-65"></a>

### 记录哪些事件

Codex 会为运行过程和工具使用情况生成结构化日志事件。常见的事件类型包括：

- `codex.conversation_starts`（模型、推理设置、沙盒和审批策略） 
- `codex.api_request`（第几次请求、状态、是否成功、耗时和错误详情） 
- `codex.sse_event`（流事件类型、成功或失败、耗时，以及 `response.completed` 事件中的 Token 数量） 
- `codex.websocket_request` 和 `codex.websocket_event`（请求耗时，以及每条消息的类型、是否成功和错误信息） 
- `codex.user_prompt`（提示词长度，除非显式启用内容记录，否则会隐去内容） 
- `codex.agent_response`（当 `otel.log_agent_responses = true` 时，记录主智能体及其启动的子智能体的最终回答） 
- `codex.guardian_assessment`（当 `otel.log_guardian_assessments = true` 时，记录已完成的审批请求自动审查） 
- `codex.tool_decision`（是否批准，以及决定来自配置还是用户） 
- `codex.tool_result`（耗时、是否成功和输出片段） 

<a name="上报的-otel-指标"></a>

<a name="section-66"></a>

### 上报的 OTel 指标

启用 OTel 指标管道后，Codex 会为 API 请求、流处理和工具活动上报计数器和耗时直方图。

以下每项指标还包含默认元数据标签：`auth_mode`、`originator`、`session_source`、`model` 和 `app.version`。

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `codex.api_request` | 计数器 | `status`、`success` | 按 HTTP 状态和成功与否统计的 API 请求次数。 |
| `codex.api_request.duration_ms` | 直方图 | `status`、`success` | API 请求耗时，单位为毫秒。 |
| `codex.sse_event` | 计数器 | `kind`、`success` | 按事件类型和成功与否统计的 SSE 事件数。 |
| `codex.sse_event.duration_ms` | 直方图 | `kind`、`success` | SSE 事件处理耗时，单位为毫秒。 |
| `codex.websocket.request` | 计数器 | `success` | 按成功与否统计的 WebSocket 请求次数。 |
| `codex.websocket.request.duration_ms` | 直方图 | `success` | WebSocket 请求耗时，单位为毫秒。 |
| `codex.websocket.event` | 计数器 | `kind`、`success` | 按类型和成功与否统计的 WebSocket 消息或事件数。 |
| `codex.websocket.event.duration_ms` | 直方图 | `kind`、`success` | WebSocket 消息或事件的处理耗时，单位为毫秒。 |
| `codex.tool.call` | 计数器 | `tool`、`success` | 按工具名称和成功与否统计的调用次数。 |
| `codex.tool.call.duration_ms` | 直方图 | `tool`、`success` | 按工具名称和结果统计的执行耗时，单位为毫秒。 |

有关遥测的安全和隐私指导，请参阅[安全](../agent-approvals-security.md) 。

<a name="指标"></a>

<a name="section-67"></a>

### 指标

默认情况下，Codex 会定期向 OpenAI 发送少量匿名使用情况和运行状况数据。这些数据有助于发现 Codex 运行异常，并了解哪些功能和配置选项有人使用，让 Codex 团队能优先改进最重要的部分。这些指标不含任何个人身份信息（PII）。指标收集独立于 OTel 日志和跟踪数据导出。

要禁用分析功能和内置的 `statsig` 指标导出器，请在配置中设置分析开关：

````
[analytics]
enabled = false
````

如需同时禁用自定义 OTLP 指标导出器，请设置 `otel.metrics_exporter = "none"`。

每项指标都包含自身的字段和以下默认上下文字段。

<a name="默认上下文字段适用于所有事件和指标"></a>

<a name="section-68"></a>

#### 默认上下文字段（适用于所有事件和指标）

- `auth_mode`：`swic` | `api` | `unknown`。 
- `model`：所用模型的名称。 
- `app.version`：Codex 版本。 

<a name="指标目录"></a>

<a name="section-69"></a>

#### 指标目录

每项指标都包含所需字段和上述默认上下文字段。以下指标名称省略了 `codex.` 前缀。 大多数指标名称集中定义在 `codex-rs/otel/src/metrics/names.rs` 中。此处也列出了在该文件之外上报的特定功能指标。 如果指标包含 `tool` 字段，其值表示使用的内部工具（例如 `apply_patch` 或 `shell`），不包含 `codex` 尝试执行的具体 shell 命令或应用的补丁内容。

<a name="运行时和模型传输"></a>

<a name="section-70"></a>

#### 运行时和模型传输

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `api_request` | 计数器 | `status`、`success` | 按 HTTP 状态和成功与否统计的 API 请求次数。 |
| `api_request.duration_ms` | 直方图 | `status`、`success` | API 请求耗时，单位为毫秒。 |
| `sse_event` | 计数器 | `kind`、`success` | 按事件类型和成功与否统计的 SSE 事件数。 |
| `sse_event.duration_ms` | 直方图 | `kind`、`success` | SSE 事件处理耗时，单位为毫秒。 |
| `websocket.request` | 计数器 | `success` | 按成功与否统计的 WebSocket 请求次数。 |
| `websocket.request.duration_ms` | 直方图 | `success` | WebSocket 请求耗时，单位为毫秒。 |
| `websocket.event` | 计数器 | `kind`、`success` | 按类型和成功与否统计的 WebSocket 消息或事件数。 |
| `websocket.event.duration_ms` | 直方图 | `kind`、`success` | WebSocket 消息或事件的处理耗时，单位为毫秒。 |
| `responses_api_overhead.duration_ms` | 直方图 |  | WebSocket 响应中报告的 Responses API 额外耗时。 |
| `responses_api_inference_time.duration_ms` | 直方图 |  | WebSocket 响应中报告的 Responses API 推理耗时。 |
| `responses_api_engine_iapi_ttft.duration_ms` | 直方图 |  | Responses API 引擎 IAPI 的首个 Token 延迟。 |
| `responses_api_engine_service_ttft.duration_ms` | 直方图 |  | Responses API 引擎服务的首个 Token 延迟。 |
| `responses_api_engine_iapi_tbt.duration_ms` | 直方图 |  | Responses API 引擎 IAPI 的相邻 Token 时间间隔。 |
| `responses_api_engine_service_tbt.duration_ms` | 直方图 |  | Responses API 引擎服务的相邻 Token 时间间隔。 |
| `transport.fallback_to_http` | 计数器 | `from_wire_api` | 从 WebSocket 回退到 HTTP 的次数。 |
| `remote_models.fetch_update.duration_ms` | 直方图 |  | 获取远程模型定义的耗时。 |
| `remote_models.load_cache.duration_ms` | 直方图 |  | 加载远程模型缓存的耗时。 |
| `startup_prewarm.duration_ms` | 直方图 | `status` | 按结果统计的启动预热耗时。 |
| `startup_prewarm.age_at_first_turn_ms` | 直方图 | `status` | 首个实际交互轮次取得预热结果时，距启动预热已过去的时间。 |
| `cloud_requirements.fetch.duration_ms` | 直方图 |  | 获取工作空间托管的云端要求的耗时。 |
| `cloud_requirements.fetch_attempt` | 计数器 | 见下文 | 尝试获取工作空间托管的云端要求的次数。 |
| `cloud_requirements.fetch_final` | 计数器 | 见下文 | 获取工作空间托管的云端要求的最终结果。 |
| `cloud_requirements.load` | 计数器 | `trigger`、`outcome` | 加载工作空间托管的云端要求的结果。 |

`cloud_requirements.fetch_attempt` 指标包含 `trigger`、`attempt`、`outcome` 和 `status_code` 字段。`cloud_requirements.fetch_final` 指标包含 `trigger`、`outcome`、`reason`、`attempt_count` 和 `status_code` 字段。

<a name="交互轮次和工具活动"></a>

<a name="section-71"></a>

#### 交互轮次和工具活动

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `turn.e2e_duration_ms` | 直方图 |  | 一个完整交互轮次的端到端耗时。 |
| `turn.ttft.duration_ms` | 直方图 |  | 本轮产生首个 Token 的耗时。 |
| `turn.ttfm.duration_ms` | 直方图 |  | 本轮产生首个模型输出项的耗时。 |
| `turn.network_proxy` | 计数器 | `active`、`tmp_mem_enabled` | 本轮是否启用了托管网络代理。 |
| `turn.memory` | 计数器 | `read_allowed`、`feature_enabled`、`config_use_memories`、`has_citations` | 每轮是否可以读取记忆，以及是否引用了记忆。 |
| `turn.tool.call` | 直方图 | `tmp_mem_enabled` | 本轮调用工具的次数。 |
| `turn.token_usage` | 直方图 | `token_type`、`tmp_mem_enabled` | 按 Token 类型（`total`、`input`、`cached_input`、`output` 或 `reasoning_output`）统计的每轮 Token 用量。 |
| `tool.call` | 计数器 | `tool`、`success` | 按工具名称和成功与否统计的调用次数。 |
| `tool.call.duration_ms` | 直方图 | `tool`、`success` | 按工具名称和结果统计的执行耗时，单位为毫秒。 |
| `tool.unified_exec` | 计数器 | `tty` | 按 TTY 模式统计的统一执行工具调用次数。 |
| `approval.requested` | 计数器 | `tool`、`approved` | 工具审批请求结果（`approved`、`approved_with_amendment`、`approved_for_session`、`denied`、`abort`）。 |
| `mcp.call` | 计数器 | 见下文 | MCP 工具调用结果。 |
| `mcp.call.duration_ms` | 直方图 | 见下文 | MCP 工具调用耗时。 |
| `mcp.tools.list.duration_ms` | 直方图 | `cache` | 获取 MCP 工具列表的耗时，并记录是否命中缓存。 |
| `mcp.tools.fetch_uncached.duration_ms` | 直方图 |  | 未命中缓存时获取 MCP 工具的耗时。 |
| `mcp.tools.cache_write.duration_ms` | 直方图 |  | 写入 Codex 应用 MCP 工具缓存的耗时。 |
| `hooks.run` | 计数器 | `hook_name`、`source`、`status` | 按钩子名称、来源和状态统计的运行次数。 |
| `hooks.run.duration_ms` | 直方图 | `hook_name`、`source`、`status` | 钩子运行耗时，单位为毫秒。 |

`mcp.call` 和 `mcp.call.duration_ms` 指标包含 `status`。正常上报工具调用时，还会包含 `tool`，以及可获取的 `connector_id` 和 `connector_name`。如果 Codex 应用的 MCP 调用被阻止，上报的 `mcp.call` 可能仅包含 `status`。

<a name="线程任务和功能"></a>

<a name="section-72"></a>

#### 线程、任务和功能

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `feature.state` | 计数器 | `feature`、`value` | 与默认值不同的功能设置，每项非默认设置上报一条记录。 |
| `status_line` | 计数器 |  | 启动会话时已配置状态行。 |
| `model_warning` | 计数器 |  | 向模型发送了警告。 |
| `thread.started` | 计数器 | `is_git` | 创建了新线程，并标记工作目录是否位于 Git 代码仓库中。 |
| `conversation.turn.count` | 计数器 |  | 每个线程中用户与助手的交互轮数，在线程结束时记录。 |
| `thread.fork` | 计数器 | `source` | 从现有线程派生了新线程。 |
| `thread.rename` | 计数器 |  | 重命名了线程。 |
| `thread.side` | 计数器 | `source` | 创建了旁支对话。 |
| `thread.skills.enabled_total` | 直方图 |  | 为新线程启用的技能数。 |
| `thread.skills.kept_total` | 直方图 |  | 渲染提示词后保留的已启用技能数。 |
| `thread.skills.truncated` | 直方图 |  | 渲染技能时是否截断了已启用技能列表（`1` 或 `0`）。 |
| `task.compact` | 计数器 | `type` | 按类型（`remote` 或 `local`）统计的上下文压缩次数，包括手动和自动压缩。 |
| `task.review` | 计数器 |  | 触发审查的次数。 |
| `task.undo` | 计数器 |  | 触发撤销操作的次数。 |
| `task.user_shell` | 计数器 |  | 用户执行 shell 操作的次数，例如在 TUI 中使用 `!`。 |
| `shell_snapshot` | 计数器 | 见下文 | 是否成功创建了 shell 快照。 |
| `shell_snapshot.duration_ms` | 直方图 | `success` | 创建 shell 快照的耗时。 |
| `skill.injected` | 计数器 | `status`、`skill` | 按技能统计的技能注入结果。 |
| `plugins.startup_sync` | 计数器 | `transport`、`status` | 启动时尝试同步精选插件的次数。 |
| `plugins.startup_sync.final` | 计数器 | `transport`、`status` | 启动时同步精选插件的最终结果。 |
| `multi_agent.spawn` | 计数器 | `role` | 按角色统计的智能体启动次数。 |
| `multi_agent.resume` | 计数器 |  | 智能体恢复运行的次数。 |
| `multi_agent.nickname_pool_reset` | 计数器 |  | 智能体昵称池的重置次数。 |

`shell_snapshot` 指标包含 `success`，失败时还包含 `failure_reason`。

<a name="记忆和本地状态"></a>

<a name="section-73"></a>

#### 记忆和本地状态

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `memory.phase1` | 计数器 | `status` | 按状态统计的记忆第一阶段作业数。 |
| `memory.phase1.e2e_ms` | 直方图 |  | 记忆第一阶段的端到端耗时。 |
| `memory.phase1.output` | 计数器 |  | 记忆第一阶段写入的输出数。 |
| `memory.phase1.token_usage` | 直方图 | `token_type` | 按 Token 类型统计的记忆第一阶段 Token 用量。 |
| `memory.phase2` | 计数器 | `status` | 按状态统计的记忆第二阶段作业数。 |
| `memory.phase2.e2e_ms` | 直方图 |  | 记忆第二阶段的端到端耗时。 |
| `memory.phase2.input` | 计数器 |  | 记忆第二阶段的输入数。 |
| `memory.phase2.token_usage` | 直方图 | `token_type` | 按 Token 类型统计的记忆第二阶段 Token 用量。 |
| `memories.usage` | 计数器 | `kind`、`tool`、`success` | 按类型、工具和成功与否统计的记忆使用情况。 |
| `external_agent_config.detect` | 计数器 | 见下文 | 按迁移项类型统计的外部智能体配置检测次数。 |
| `external_agent_config.import` | 计数器 | 见下文 | 按迁移项类型统计的外部智能体配置导入次数。 |
| `db.backfill` | 计数器 | `status` | 状态数据库首次回填的结果（`upserted`、`failed`）。 |
| `db.backfill.duration_ms` | 直方图 | `status` | 状态数据库首次回填的耗时。 |
| `db.error` | 计数器 | `stage` | 状态数据库操作期间发生的错误。 |

`external_agent_config.detect` 和 `external_agent_config.import` 指标包含 `migration_type`。迁移技能时还包含 `skills_count`。

<a name="windows-沙盒"></a>

<a name="section-74"></a>

#### Windows 沙盒

| 指标 | 类型 | 字段 | 说明 |
| --- | --- | --- | --- |
| `windows_sandbox.setup_success` | 计数器 | `originator`、`mode` | Windows 沙盒设置成功的次数。 |
| `windows_sandbox.setup_failure` | 计数器 | `originator`、`mode` | Windows 沙盒设置失败的次数。 |
| `windows_sandbox.setup_duration_ms` | 直方图 | `result`、`originator`、`mode` | Windows 沙盒设置耗时。 |
| `windows_sandbox.elevated_setup_success` | 计数器 |  | 以提升的权限成功设置 Windows 沙盒的次数。 |
| `windows_sandbox.elevated_setup_failure` | 计数器 | 见下文 | 以提升的权限设置 Windows 沙盒失败的次数。 |
| `windows_sandbox.elevated_setup_canceled` | 计数器 | 见下文 | 以提升的权限设置 Windows 沙盒时取消操作的次数。 |
| `windows_sandbox.elevated_setup_duration_ms` | 直方图 | `result` | 以提升的权限设置 Windows 沙盒的耗时。 |
| `windows_sandbox.elevated_prompt_shown` | 计数器 |  | 显示沙盒提权设置提示的次数。 |
| `windows_sandbox.elevated_prompt_accept` | 计数器 |  | 用户接受沙盒提权设置提示的次数。 |
| `windows_sandbox.elevated_prompt_use_legacy` | 计数器 |  | 用户在提权提示中选择旧版沙盒的次数。 |
| `windows_sandbox.elevated_prompt_quit` | 计数器 |  | 用户在提权提示中选择退出的次数。 |
| `windows_sandbox.fallback_prompt_shown` | 计数器 |  | 显示沙盒回退提示的次数。 |
| `windows_sandbox.fallback_retry_elevated` | 计数器 |  | 用户在回退提示中选择重试提权设置的次数。 |
| `windows_sandbox.fallback_use_legacy` | 计数器 |  | 用户在回退提示中选择旧版沙盒的次数。 |
| `windows_sandbox.fallback_prompt_quit` | 计数器 |  | 用户在回退提示中选择退出的次数。 |
| `windows_sandbox.legacy_setup_preflight_failed` | 计数器 | 见下文 | 旧版 Windows 沙盒设置预检失败的次数。 |
| `windows_sandbox.setup_elevated_sandbox_command` | 计数器 |  | 调用沙盒提权设置命令的次数。 |
| `windows_sandbox.createprocessasuserw_failed` | 计数器 | `error_code`、`path_kind`、`exe`、`level` | Windows `CreateProcessAsUserW` 调用失败的次数。 |

如果能获取 Windows 设置失败的详细信息，提权设置失败指标会包含 `code` 和 `message`。从共享设置流程上报时，还可能包含 `originator`。从共享设置流程上报的 `windows_sandbox.legacy_setup_preflight_failed` 指标会包含 `originator`，但从回退提示触发的预检失败可能不包含任何字段。

<a name="反馈设置"></a>

<a name="section-75"></a>

### 反馈设置

默认情况下，用户可以在本地客户端通过 `/feedback` 发送反馈。要在一台计算机上同时禁用 ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序的反馈上传功能，请更新配置：

````
[feedback]
enabled = false
````

如果本地应用服务器支持诊断归档，即使已关闭上传，您仍可按 Ctrl+ S （在 CLI 的 `/feedback` 编辑器中）将诊断归档保存为本地 ZIP 文件。

<a name="隐藏或显示推理事件"></a>

<a name="section-76"></a>

### 隐藏或显示推理事件

如果“推理”输出过多（例如在 CI 日志中），您可以将其隐藏：

````
hide_agent_reasoning = true
````

如果您希望在模型输出原始推理内容时显示这些内容，请设置：

````
show_raw_agent_reasoning = true
````

请仅在工作流允许显示原始推理内容时启用此设置。有些模型或提供商（例如 `gpt-oss`）不输出原始推理内容，此时启用该设置不会产生可见效果。

<a name="通知"></a>

<a name="section-77"></a>

## 通知

使用 `notify` 可在 Codex 发出受支持的事件（目前仅支持 `agent-turn-complete`）时触发外部程序。您可以通过这种方式发送桌面弹出通知、触发聊天 Webhook、更新 CI 状态，或通过内置 TUI 通知未覆盖的其他渠道发送提醒。

````
notify = ["python3", "/path/to/notify.py"]
````

这些程序会在 macOS 上响应 `agent-turn-complete` 事件。请先安装 `terminal-notifier`。

如果使用 TypeScript，请将源代码保存为 `notify.ts`，然后在配置中设置 `notify = ["node", "--experimental-strip-types", "/path/to/notify.ts"]`。

<a name="select-trigger-_r70R_9_"></a>

<a name="_r70R_7p_"></a>

TypeScript

````
import { execFileSync } from "node:child_process";

const argument = process.argv[2];
if (!argument)
  throw new Error("Pass the Codex notification JSON as one argument");
const notification = JSON.parse(argument);
if (notification.type === "agent-turn-complete") {
  execFileSync(
    "terminal-notifier",
    [
      "-title",
      `Codex: ${notification["last-assistant-message"] ?? "Turn Complete!"}`,
      "-message",
      (notification["input-messages"] ?? []).join(" "),
      "-group",
      `codex-${notification["thread-id"] ?? ""}`,
      "-activate",
      "com.googlecode.iterm2",
    ],
    { stdio: "inherit" }
  );
}
````

Python

````
#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Show a Codex turn-completion notification on macOS."
    )
    parser.add_argument("notification", type=json.loads, help="Codex notification JSON")
    notification = parser.parse_args().notification
    if notification.get("type") != "agent-turn-complete":
        return 0
    title = f"Codex: {notification.get('last-assistant-message', 'Turn Complete!')}"
    message = " ".join(notification.get("input-messages", []))
    subprocess.check_output(
        [
            "terminal-notifier",
            "-title",
            title,
            "-message",
            message,
            "-group",
            "codex-" + notification.get("thread-id", ""),
            "-activate",
            "com.googlecode.iterm2",
        ]
    )
    return 0

if __name__ == "__main__":
    sys.exit(main())
````

Go

````
package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"os/exec"
	"strings"
)

type notificationEvent struct {
	Type                 string   `json:"type"`
	LastAssistantMessage *string  `json:"last-assistant-message"`
	InputMessages        []string `json:"input-messages"`
	ThreadID             string   `json:"thread-id"`
}

func run(arguments []string) error {
	if len(arguments) != 1 {
		return errors.New("Pass the Codex notification JSON as one argument")
	}
	var notification *notificationEvent
	if err := json.Unmarshal([]byte(arguments[0]), &notification); err != nil {
		return fmt.Errorf("parse Codex notification: %w", err)
	}
	if notification == nil {
		return errors.New("Codex notification must be a JSON object")
	}
	if notification.Type != "agent-turn-complete" {
		return nil
	}
	command := notificationCommand(notification)
	command.Stdin = os.Stdin
	command.Stdout = os.Stdout
	command.Stderr = os.Stderr
	return command.Run()
}

// notificationCommand builds an argument vector without invoking a shell.
func notificationCommand(notification *notificationEvent) *exec.Cmd {
	lastMessage := "Turn Complete!"
	if notification.LastAssistantMessage != nil {
		lastMessage = *notification.LastAssistantMessage
	}
	return exec.Command(
		"terminal-notifier",
		"-title", "Codex: "+lastMessage,
		"-message", strings.Join(notification.InputMessages, " "),
		"-group", "codex-"+notification.ThreadID,
		"-activate", "com.googlecode.iterm2",
	)
}

func main() {
	if err := run(os.Args[1:]); err != nil {
		var exitError *exec.ExitError
		if errors.As(err, &exitError) && exitError.ExitCode() >= 0 {
			os.Exit(exitError.ExitCode())
		}
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
````

Java

````
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.StringJoiner;

if (args.length != 1) {
  throw new IllegalArgumentException("Pass the Codex notification JSON as one argument");
}
JsonNode notification =
    new ObjectMapper().enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS).readTree(args[0]);
if (notification == null || !notification.isObject()) {
  throw new IllegalArgumentException("Codex notification must be a JSON object");
}
if (notification.path("type").asText("").equals("agent-turn-complete")) {
  StringJoiner message = new StringJoiner(" ");
  JsonNode inputs = notification.path("input-messages");
  if (!inputs.isMissingNode() && !inputs.isNull()) {
    if (!inputs.isArray()) {
      throw new IllegalArgumentException("input-messages must be an array");
    }
    for (JsonNode input : inputs) {
      if (!input.isTextual() && !input.isNull()) {
        throw new IllegalArgumentException("input-messages must contain strings or null");
      }
      message.add(input.asText(""));
    }
  }
  Process process =
      new ProcessBuilder(
              "terminal-notifier",
              "-title",
              "Codex: " + notification.path("last-assistant-message").asText("Turn Complete!"),
              "-message",
              message.toString(),
              "-group",
              "codex-" + notification.path("thread-id").asText(""),
              "-activate",
              "com.googlecode.iterm2")
          .inheritIO()
          .start();
  System.exit(process.waitFor());
}
````

C#

````
using System;
using System.Diagnostics;
using System.Linq;
using System.Text.Json;
using System.Threading.Tasks;

string[] arguments = Environment.GetCommandLineArgs();
if (arguments.Length < 2)
{
    throw new ArgumentException("Pass the Codex notification JSON as one argument");
}

using JsonDocument document = JsonDocument.Parse(arguments[^1]);
JsonElement notification = document.RootElement;
if (notification.TryGetProperty("type", out JsonElement type)
    && type.GetString() == "agent-turn-complete")
{
    string lastMessage = notification.TryGetProperty("last-assistant-message", out JsonElement last)
        ? last.GetString() ?? "Turn Complete!"
        : "Turn Complete!";
    string message = notification.TryGetProperty("input-messages", out JsonElement inputs)
        && inputs.ValueKind != JsonValueKind.Null
        ? string.Join(" ", inputs.EnumerateArray().Select(item => item.GetString() ?? ""))
        : "";
    string threadId = notification.TryGetProperty("thread-id", out JsonElement thread)
        ? thread.GetString() ?? ""
        : "";

    ProcessStartInfo startInfo = new("terminal-notifier")
    {
        UseShellExecute = false,
    };
    foreach (string argument in new[]
    {
        "-title", $"Codex: {lastMessage}",
        "-message", message,
        "-group", $"codex-{threadId}",
        "-activate", "com.googlecode.iterm2",
    })
    {
        startInfo.ArgumentList.Add(argument);
    }

    using Process process = Process.Start(startInfo)
        ?? throw new InvalidOperationException("Could not start terminal-notifier");
    await process.WaitForExitAsync();
    if (process.ExitCode != 0)
    {
        Environment.Exit(process.ExitCode);
    }
}
````

Ruby

````
require "json"

raise ArgumentError, "Pass the Codex notification JSON as one argument" unless ARGV.length == 1

notification = JSON.parse(ARGV.fetch(0))
raise ArgumentError, "Codex notification must be a JSON object" unless notification.is_a?(Hash)

if notification["type"] == "agent-turn-complete"
  inputs = notification["input-messages"]
  inputs = [] if inputs.nil?
  raise ArgumentError, "input-messages must be an array of strings or null" unless inputs.is_a?(Array)

  unless inputs.all? { |input| input.nil? || input.is_a?(String) }
    raise ArgumentError, "input-messages must be an array of strings or null"
  end

  pid = Process.spawn(
    "terminal-notifier",
    "-title", "Codex: #{notification["last-assistant-message"] || "Turn Complete!"}",
    "-message", inputs.join(" "),
    "-group", "codex-#{notification["thread-id"] || ""}",
    "-activate", "com.googlecode.iterm2"
  )
  _, status = Process.wait2(pid)
  raise "Notification child status unavailable" unless status

  exit(status.exitstatus || 128 + status.termsig)
end
````

脚本接收一个 JSON 参数。常见字段包括：

- `type`（目前为 `agent-turn-complete`） 
- `thread-id`（会话标识符） 
- `turn-id`（交互轮次标识符） 
- `cwd`（工作目录） 
- `input-messages`（触发本轮交互的用户消息） 
- `last-assistant-message`（助手最后一条消息的文本） 

将脚本保存到磁盘，然后将 `notify` 指向该脚本。

<a name="notify-与-tuinotifications-的区别"></a>

<a name="section-78"></a>

#### `notify` 与 `tui.notifications` 的区别

- `notify` 运行外部程序，适用于 Webhook、桌面通知程序和 CI 钩子。 
- `tui.notifications` 是 TUI 内置的通知功能，可以按事件类型过滤，例如仅显示 `agent-turn-complete` 和 `approval-requested` 事件。 
- `tui.notification_method` 控制 TUI 发送终端通知的方式（`auto`、`osc9` 或 `bel`）。 
- `tui.notification_condition` 控制 TUI 是仅在终端未获得焦点时（`unfocused`）发送通知，还是始终发送（`always`）。 

在 `auto` 模式下，Codex 优先使用 OSC 9 通知（部分终端会将这种转义序列解释为桌面通知），不支持时则回退到 BEL（`\x07`）。

有关具体配置键，请参阅[配置参考](config-reference.md) 。

<a name="历史记录持久化"></a>

<a name="section-79"></a>

## 历史记录持久化

默认情况下，Codex 将本地会话记录保存在 `CODEX_HOME` 下（例如 `~/.codex/history.jsonl`）。要禁用本地历史记录持久化，请设置：

````
[history]
persistence = "none"
````

如需限制历史记录文件的大小，请设置 `history.max_bytes`。当文件超过上限时，Codex 会删除最早的条目并压缩文件，保留最新记录。

````
[history]
max_bytes = 104857600 # 100 MiB
````

<a name="可点击的引用"></a>

<a name="section-80"></a>

## 可点击的引用

如果您的终端与编辑器集成支持此功能，Codex 可以将文件引用显示为可点击的链接。配置 `file_opener` 可选择 Codex 使用的 URI 方案：

````
file_opener = "vscode" # or cursor, windsurf, vscode-insiders, none
````

例如，`/home/user/project/main.py:42` 这样的引用可以转换为可点击的 `vscode://file/...:42` 链接。

<a name="查找项目指令"></a>

<a name="section-81"></a>

## 查找项目指令

Codex 会读取 `AGENTS.md` 和相关文件，并在会话的第一轮交互中纳入一定篇幅的项目指令。以下两项设置控制这一过程：

- `project_doc_max_bytes`：从每个 `AGENTS.md` 文件读取的最大字节数 
- `project_doc_fallback_filenames`：如果某一级目录中没有 `AGENTS.md`，则尝试查找的其他文件名 

有关详细说明，请参阅[使用 AGENTS.md 自定义指令](../agent-configuration/agents-md.md) 。

<a name="桌面应用"></a>

<a name="section-82"></a>

## 桌面应用

本节中的选项仅适用于 ChatGPT 桌面应用。

<a name="添加自定义文件处理程序"></a>

<a name="section-83"></a>

### 添加自定义文件处理程序

在用户级 `~/.codex/config.toml` 中，将条目添加到 `desktop.custom_file_handlers` 下，即可使用 ChatGPT 桌面应用默认不支持的编辑器或内部启动器打开文件。每个条目都会在应用的打开方式菜单中添加一个编辑器选项。如果 `command` 是指向现有文件的绝对路径，或者能通过应用的 `PATH` 找到该命令，应用就会列出此选项。

以下示例展示了将文件传递给处理程序的三种方式：

````
# Append the opened path directly after the command.
[desktop.custom_file_handlers.vscodium]
label = "VSCodium"
icon = "/Users/you/.codex/icons/vscodium.png"
command = "codium"

# Place fixed arguments before the opened path.
[desktop.custom_file_handlers.textedit]
label = "TextEdit"
icon = "/Users/you/.codex/icons/textedit.png"
command = "/usr/bin/open"
args = ["-a", "TextEdit"]

# Append one JSON argument with the path and editor context.
[desktop.custom_file_handlers.company_editor]
label = "Company Editor"
icon = "/opt/company/editor/icon.png"
command = "/opt/company/bin/editor"
input = "json_argument"
````

保存 `config.toml`，然后重启 ChatGPT 桌面应用。

处理程序 ID 是 TOML 表头的最后一段。ID 长度必须为 1–64 个字符，以 ASCII 字母或数字开头，其余字符仅可使用 ASCII 字母、数字、英文句点、下划线或连字符。应用会为该 ID 加上 `custom:` 前缀，例如将 `company_editor` 表示为 `custom:company_editor`。如果 ID 包含英文句点，请用引号括住，避免 TOML 将其解析为嵌套表。例如：

````
[desktop.custom_file_handlers."company.editor"]
label = "Company Editor"
icon = "/opt/company/editor/icon.png"
command = "/opt/company/bin/editor"
````

每个处理程序都支持以下字段：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `label` | 是 | 在应用中显示的名称。 |
| `icon` | 是 | 可以是应用自带的图标（例如 `apps/vscode.png`）、Base64 编码的 `data:image/...` URL、`file:` URI 或本地图像的绝对路径。如果图标来源不受支持，将使用默认的 VS Code 图标。 |
| `command` | 是 | 应用要查找并启动的可执行文件路径或命令名称。 |
| `args` | 否 | 插入 `command` 和文件输入之间的字符串数组，默认为 `[]`。 |
| `input` | 否 | 应用传递文件输入的方式：`path`、`json_argument` 或 `json_stdin`。默认为 `path`。 |
| `supports_ssh` | 否 | 是否为 SSH 工作空间中的文件提供此处理程序，默认为 `false`。如果处理程序需要远程主机和路径的详细信息，请使用 `json_stdin`。 |

`input` 的值决定应用在 `args` 之后如何传递文件信息：

- `path` 将文件路径追加为最后一个命令参数。 
- `json_argument` 追加一个包含 `target`、`path`、`appPath` 和 `location` 的 JSON 对象。`location` 的值可以是包含从 1 开始计数的 `line` 和 `column` 的对象，也可以是 `null`。 
- `json_stdin` 将 JSON 对象写入标准输入，无需追加参数。该对象还包含 `hostConfig`、`remoteWorkspaceRoot` 和 `remotePath`，这些字段在不适用时为 `null`。 

例如，`company_editor` 可以在用户打开源文件中的某个具体位置时收到以下参数：

````
{
  "target": "custom:company_editor",
  "path": "/repo/src/index.ts",
  "appPath": null,
  "location": { "line": 12, "column": 3 }
}
````

将自定义处理程序选为首选编辑器后，应用会像保存内置编辑器选择一样保存此设置，也支持按项目保存偏好。

<a name="tui-选项"></a>

<a name="section-84"></a>

## TUI 选项

运行 `codex` 时不指定子命令，即可启动交互式终端用户界面（TUI）。Codex 在 `[tui]` 下提供了 TUI 专用配置，其中包括：

- `tui.notifications`：启用或禁用通知，也可以限定通知类型 
- `tui.notification_method`：选择终端通知方式，可选 `auto`、`osc9` 或 `bel` 
- `tui.notification_condition`：选择仅在终端未获得焦点时（`unfocused`）发送通知，还是始终发送（`always`） 
- `tui.animations`：启用或禁用 ASCII 动画和微光效果 
- `tui.alternate_screen`：控制是否使用备用屏幕缓冲区（设为 `never` 可保留终端的回滚记录） 
- `tui.max_conversation_width`：限制较宽终端中的[对话显示宽度](../cli-customization.md)  
- `tui.show_tooltips`：在欢迎界面上显示或隐藏入门提示 

`tui.notification_method` 默认为 `auto`。在 `auto` 模式下，如果终端看起来支持 OSC 9 通知，Codex 会优先使用它（部分终端会将这种转义序列解释为桌面通知），否则会回退到 BEL（`\x07`）。

有关完整的配置键列表，请参阅[配置参考](config-reference.md) 。

---

[全书目录](../../CATALOG.md) · [上一章 · 配置示例](config-sample.md) · [下一章 · 环境变量](environment-variables.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/config-file/config-advanced)
