# 基础配置

[全书目录](../../CATALOG.md) · [上一章 · 子智能体](../agent-configuration/subagents.md) · [下一章 · 配置示例](config-sample.md)

<details>
<summary>本章目录</summary>

- [Codex 配置文件](#section-1)
- [配置优先级](#section-2)
- [常用配置选项](#section-3)
- [功能标志](#section-15)

</details>

Codex 会从多个位置读取配置。您的个人默认设置保存在 `~/.codex/config.toml` 中，您可以通过 `.codex/config.toml` 文件为特定项目覆盖这些设置。出于安全考虑，Codex 只会加载您信任的项目中的 `.codex/` 配置层。

<a name="section-1"></a>

## Codex 配置文件

Codex 将用户级配置保存在 `~/.codex/config.toml` 中。要让设置仅对特定项目或子文件夹生效，请在代码仓库的相应目录中添加 `.codex/config.toml` 文件。

要从 Codex IDE 扩展程序打开配置文件，请选择右上角的齿轮图标，然后选择 **Codex 设置 > 打开 config.toml**。

CLI 和 IDE 扩展程序使用相同的配置层。您可以通过这些配置层：

- 设置默认模型和提供商。
- 配置[审批策略和沙盒设置](../agent-approvals-security.md#sandbox-and-approvals)。
- 配置 [MCP 服务器](../extend/mcp.md)。

<a name="section-2"></a>

## 配置优先级

要求用于约束行为，配置值用于提供默认设置。通过工作模式的云端环境访问本地计算机时，适用以下要求：

- **不同策略之间：** 优先级较高的策略优先生效，即使优先级较低的策略更具体。
- **同一策略内：** 针对特定操作系统的环境覆盖设置优先级最高，其次是适用于所有操作系统的环境覆盖设置，最后是全局设置。
- **本地执行：** MDM 要求和旧版托管设备要求的优先级高于智能体安全策略。设备上的系统要求文件优先级低于智能体安全策略。
- **工作模式的云端环境：** 工作模式的云端容器继续沿用现有的工作模式云端策略。对于具有本地访问权限的工作模式和 dot，启用托管策略后，共享云端编排器受其支持的全局策略约束。已连接的计算机则受适用的本地执行要求约束。

部分要求的合并规则因字段而异。有关策略的适用范围和运行时限制，请参阅[托管配置](../enterprise/managed-configuration.md)。有关工作模式的兼容性，请参阅[配置参考](config-reference.md)。

Codex 按以下顺序确定配置值（优先级从高到低）：

1. CLI 标志和通过 `--config` 指定的覆盖值
2. 项目配置文件 `.codex/config.toml`，从项目根目录逐级读取到当前工作目录（离当前工作目录最近的文件优先，仅适用于受信任的项目）
3. [配置档案](config-advanced.md#profiles)文件，通过 `--profile profile-name` 选择（`~/.codex/profile-name.config.toml`）
4. 用户配置：`~/.codex/config.toml`
5. 云端托管的 `config.toml` 默认值（如果已向当前登录的工作空间下发）
6. 系统配置（如果存在）：Unix 系统上的 `/etc/codex/config.toml`
7. 内置默认值

按照这一优先级，您可以在 `config.toml` 中设置共用的默认值，仅在[配置档案文件](config-advanced.md#profiles)中指定与默认值不同的设置。

云端托管配置和系统配置都可以定义插件市场，并设置是否默认启用插件。这些设置与 `requirements.toml` 中强制执行的策略相互独立。请参阅[配置插件市场和默认设置](../enterprise/managed-configuration.md#configure-plugin-marketplaces-and-defaults)。

如果您将某个项目标记为不受信任，Codex 会跳过项目范围内的 `.codex/` 配置层，包括项目本地的配置、钩子和规则。Codex 仍会加载用户配置和系统配置，包括用户级和全局的钩子与规则。

要了解如何通过 `-c`/`--config` 临时覆盖设置，以及 TOML 中引号的用法，请参阅[高级配置](config-advanced.md#one-off-overrides-from-the-cli)。

在托管设备上，您的组织还可以通过 `requirements.toml` 强制执行限制，例如禁止使用 `approval_policy = "never"` 或 `sandbox_mode = "danger-full-access"`。请参阅[托管配置](../enterprise/managed-configuration.md)和[管理员强制执行的要求](../enterprise/managed-configuration.md#admin-enforced-requirements-requirementstoml)。

<a name="section-3"></a>

## 常用配置选项

以下是最常调整的几项设置。

<a name="section-4"></a>

#### 默认模型

选择 Codex 在 CLI 和 IDE 中默认使用的模型。

```toml
model = "gpt-6.1-sol"
```

<a name="section-5"></a>

#### 审批提示

设置 Codex 在哪些情况下需要先暂停并请求审批，再运行生成的命令。

```toml
approval_policy = "on-request"
```

要了解 `on-request` 和 `never` 的行为差异，请参阅[无需审批提示即可运行](../agent-approvals-security.md#run-without-approval-prompts)和[常见的沙盒与审批设置组合](../agent-approvals-security.md#common-sandbox-and-approval-combinations)。如果现有配置使用 `approval_policy = "untrusted"`，请参阅[从已停用的 `untrusted` 审批策略迁移](../agent-approvals-security.md#migrate-from-the-retired-untrusted-approval-policy)。

<a name="section-6"></a>

#### 沙盒级别

调整 Codex 执行命令时对文件系统和网络的访问权限。

```toml
sandbox_mode = "workspace-write"
```

要了解各模式的具体行为，包括对 `.git`、`.agents`、`.codex` 和 `.aws` 路径的保护以及默认网络设置，请参阅[沙盒与审批](../agent-approvals-security.md#sandbox-and-approvals)、[可写根目录中的受保护路径](../agent-approvals-security.md#protected-paths-in-writable-roots)和[网络访问](../agent-approvals-security.md#network-access)。

<a name="section-7"></a>

#### 权限配置档案

Codex 还支持为权限配置档案命名，以便重复使用同一套文件系统和网络策略。内置配置档案包括 `:read-only`、`:workspace` 和 `:danger-full-access`。自定义配置档案使用 `[permissions.<name>]` 表，并将 `default_permissions` 设为对应的名称。请参阅[权限](../permissions.md)。

<a name="section-8"></a>

#### Windows 沙盒模式

在 Windows 上，如果设备和策略支持 MXC，请优先使用 MXC。将旧版实现设为后备方案：

```toml
[windows]
sandbox = "elevated" # Legacy fallback

[features]
prefer_mxc = true
```

仅当无法以提升的权限完成设置，且您的组织策略允许时，才使用 `unelevated`。有关兼容性限制和分阶段启用的控制措施，请参阅 [Windows 沙盒指南](../windows/windows-sandbox.md#enable-mxc)。

<a name="section-9"></a>

#### 网页搜索模式

Codex 默认在本地聊天中启用网页搜索，并从网页搜索缓存中返回结果。该缓存是由 OpenAI 维护的网页搜索结果索引，因此缓存模式会返回预先编入索引的结果，无需实时抓取网页。这有助于降低任意实时网页内容带来的提示词注入风险。请将网页搜索结果视为不受信任的内容。如果您使用 `--yolo` 或其他授予[完全访问权限的沙盒设置](../agent-approvals-security.md#common-sandbox-and-approval-combinations)，网页搜索默认返回实时结果。使用 `web_search` 选择模式：

- `"cached"`（默认）从网页搜索缓存中返回结果。
- `"indexed"` 仅允许通过搜索索引检查的请求访问外部网页。
- `"live"` 从网上获取最新数据（与 `--search` 相同）。
- `"disabled"` 关闭网页搜索工具。

```toml
web_search = "cached"  # default; serves results from the web search cache
# web_search = "indexed" # gate external web access through the search index
# web_search = "live"  # fetch the most recent data from the web (same as --search)
# web_search = "disabled"
```

<a name="section-10"></a>

#### 推理强度

如果模型支持，您可以调整其推理强度。

```toml
model_reasoning_effort = "medium"
```

<a name="section-11"></a>

#### 沟通风格

要省略内置的个性指令，请使用以下设置：

```toml
personality = "none"
```

这会从模型的内置指令中移除 `Personality` 部分。您明确指定的自定义基础指令不受影响。旧版的 `friendly` 和 `pragmatic` 值已无法用于选择风格。Codex 也不再提供 `/personality` 命令。

<a name="section-12"></a>

#### TUI 快捷键映射

您可以在 `tui.keymap` 下自定义终端快捷键。部分编辑器操作会回退到 `tui.keymap.global` 中对应的键位绑定。如果支持针对特定上下文的绑定，则优先使用该绑定。将列表设为空即可解除该操作的键位绑定。

```toml
[tui.keymap.global]
open_transcript = "ctrl-t"

[tui.keymap.composer]
submit = ["enter", "ctrl-m"]

[tui.keymap.chat]
interrupt_turn = "f12"
```

<a name="section-13"></a>

#### 命令执行环境

您可以控制 Codex 向其启动的命令传递哪些环境变量。按变量名设置过滤规则，即可只保留所需的变量：

```toml
[shell_environment_policy]
ignore_default_excludes = false

[shell_environment_policy.filters]
"PATH" = "include"
"HOME" = "include"
```

`ignore_default_excludes` 默认为 `true`。使用该默认值时，Codex 不会自动过滤名称中包含 `KEY`、`SECRET` 或 `TOKEN` 的变量。要启用这项自动过滤功能，请将其设为 `false`。有关排除规则、优先级和旧版配置，请参阅 [Shell 环境策略](config-advanced.md#shell-environment-policy)。

<a name="section-14"></a>

#### 日志目录

您可以更改 Codex 写入本地日志文件的位置。显式设置 `log_dir` 还会启用 TUI 明文日志，并将其写入该目录下的 `codex-tui.log` 文件。此日志需要您主动启用。

```toml
log_dir = "/absolute/path/to/codex-logs"
```

如果只需为单次运行设置日志目录，也可以通过 CLI 指定：

```bash
codex -c log_dir=./.codex-log
```

<a name="section-15"></a>

## 功能标志

使用 `[features]` 表启用或禁用可选功能和实验性功能。该表位于 `config.toml` 中。

<a name="section-16"></a>

### 常用功能标志

| 键 | 默认值 | 成熟度 | 说明 |
| -------------------- | :-----: | ---------- | ---------------------------------------------------------------------------------------- |
| `apps` | true | 稳定 | 启用应用（连接器）集成 |
| `goals` | true | 稳定 | 启用目标持久化和自动继续执行功能 |
| `hooks` | true | 稳定 | 启用在 `hooks.json` 或内联 `[hooks]` 表中定义的生命周期钩子。请参阅[钩子](../hooks.md)。 |
| `fast_mode` | true | 稳定 | 允许选择快速模式，并启用 `service_tier = "fast"` 对应的执行路径 |
| `memories` | false | 稳定 | 启用[记忆](../customization/memories.md) |
| `multi_agent` | true | 稳定 | 启用子智能体协作工具 |
| `remote_plugin` | true | 稳定 | 启用远程插件目录 |
| `shell_snapshot` | true | 稳定 | 为 Shell 环境创建快照，加快重复执行命令的速度 |
| `shell_tool` | true | 稳定 | 启用命令执行工具 |
| `unified_exec` | true | 稳定 | 支持恢复命令执行，只有托管要求可以禁用此功能 |
| `web_search` | true | 已弃用 | 旧版开关，请优先使用顶层 `web_search` 设置 |
| `web_search_cached` | false | 已弃用 | 旧版开关，未指定顶层设置时映射到 `web_search = "cached"` |
| `web_search_request` | false | 已弃用 | 旧版开关，未指定顶层设置时映射到 `web_search = "live"` |

此表列出面向用户的常用标志，未涵盖所有内部功能或开发中的功能。“成熟度”列使用“实验性”“测试版”和“稳定”等标签。各标签的含义请参阅[功能成熟度](../feature-maturity.md)。

省略功能键即可保留其默认值。

有关生命周期钩子的配置，请参阅[钩子](../hooks.md)。

<a name="section-17"></a>

### 启用功能

- 在 `config.toml` 中添加 `feature_name = true`，将其放在 `[features]` 表下。
- 要通过 CLI 启用功能，请运行 `codex --enable feature_name`。
- 要启用多项功能，请运行 `codex --enable feature_a --enable feature_b`。
- 要禁用某项功能，请将其对应键的值设为 `false`，并将此设置写入 `config.toml`。

---

[全书目录](../../CATALOG.md) · [上一章 · 子智能体](../agent-configuration/subagents.md) · [下一章 · 配置示例](config-sample.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/config-file/config-basic)
