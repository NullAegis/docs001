# 子智能体

[全书目录](../../CATALOG.md) · [上一章 · 规则](rules.md) · [下一章 · 基础配置](../config-file/config-basic.md)

<details>
<summary>本章目录</summary>

- [可用性](#section-1)
- [子智能体工作流有什么帮助](#section-2)
- [核心术语](#section-3)
- [触发子智能体工作流](#section-4)
- [选择模型和推理设置](#section-5)
- [智能体编排与线程控制](#section-8)
- [管理子智能体](#section-9)
- [审批与沙盒控制](#section-10)
- [自定义智能体](#section-11)

</details>

ChatGPT 和 Codex 可以启动多个各有分工的智能体，让它们并行工作，再将结果汇总到一条回复中。这种子智能体工作流尤其适合可以拆分成多个并行任务的复杂工作，例如探索代码库或按多步计划实现一项功能。

在本地 Codex 客户端中，您还可以定义自定义智能体，为不同任务指定不同的模型配置和指令。

<a name="section-1"></a>

## 可用性

**web**

符合条件的账号可以在 ChatGPT 中使用子智能体工作流并查看子智能体的活动。

<a id="custom-agents"></a>

**app,cli,ide**

当前版本的 Codex 默认启用子智能体工作流。您可以在 ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序中查看子智能体的活动。

由于每个子智能体都需要单独调用模型和工具，使用子智能体工作流比使用单个智能体执行同类任务消耗更多 Token。

**web**

您可以让 ChatGPT 将相互独立的任务委派给子智能体。智能体在 ChatGPT 的托管环境中运行，其活动和结果会显示在聊天中。在大多数智能级别下，您需要明确要求委派任务。使用 Ultra 时，如果多个智能体并行工作能显著提高速度或质量，ChatGPT 可以主动委派任务。

**app**

在应用的聊天中，让 Codex 将可以独立完成的部分委派给子智能体。当前版本的本地 Codex 会在您明确提出要求，或适用的 `AGENTS.md` 或技能指令要求委派时，将任务交给子智能体。应用会显示每个子智能体的线程，方便您查看其工作过程以及它返回给主聊天的摘要。

**cli**

在交互式 CLI 会话中，让 Codex 使用子智能体。Codex 也可以按照适用的 `AGENTS.md` 或技能指令的要求委派任务。智能体运行期间，您可以使用 `/subagents` 查看和切换智能体线程。主线程会汇总子智能体的结果并给出最终回复。

**ide**

在 IDE 聊天中，让 Codex 将可以独立完成的部分委派给子智能体。Codex 也可以按照适用的 `AGENTS.md` 或技能指令的要求委派任务。如果后台智能体界面可用，正在运行的子智能体会显示在编辑器上方。展开面板即可查看其状态、停止所有正在运行的子智能体，或打开某个子智能体的线程。

<a name="section-2"></a>

## 子智能体工作流有什么帮助

即使上下文窗口很大，模型也有局限。您会在主聊天中明确需求、设定约束并做出决策。如果主聊天中充斥着探索笔记、测试日志、堆栈跟踪和命令输出等干扰信息，随着会话持续进行，模型的表现可能会越来越不可靠。

这种现象通常有两种描述：

- **上下文污染**：有用信息被淹没在大量中间输出中。
- **上下文衰退**：随着聊天中相关性较低的细节越来越多，模型的表现逐渐下降。

有关背景，请参阅 Chroma 关于[上下文衰退](https://research.trychroma.com/context-rot)的文章。

子智能体工作流可以将产生大量中间输出的工作移出主线程：

- 让**主智能体**专注于需求、决策和最终输出。
- 让各有分工的**子智能体**并行探索代码、运行测试或分析日志。
- 让子智能体返回**摘要**，省去原始中间输出。

如果各项工作可以独立并行执行，子智能体还可以节省时间。将大型任务拆分为范围明确的小任务，也更便于处理。例如，分析一份包含数百万个 Token 的文档时，Codex 可以将分析任务拆分成多个小问题，再将提炼出的要点返回给主线程。

您可以先在以读取为主的任务中使用并行智能体，例如探索代码、运行测试、排查问题和总结信息。对于涉及大量写入的并行工作流，请更加谨慎，因为多个智能体同时编辑代码可能会造成冲突，增加协调成本。

<a name="section-3"></a>

## 核心术语

Codex 在子智能体工作流中使用以下相关术语：

- **子智能体工作流**：Codex 并行运行多个智能体并汇总其结果的工作流。
- **子智能体**：由 Codex 启动并负责处理特定任务的智能体。
- **智能体线程**：子智能体执行工作的线程。在支持此功能的客户端中，您可以打开这些线程查看进度或结果。

<a name="section-4"></a>

## 触发子智能体工作流

**web**

在大多数智能级别下，请直接要求使用子智能体或让多个智能体并行工作。Ultra 支持主动委派，因此 ChatGPT 可以自行委派适合独立完成的任务，无需您另行提出要求。

**app,cli,ide**

请直接要求使用子智能体或让多个智能体并行工作。如果适用的项目或技能指令要求委派任务，Codex 也可以执行委派。

要手动触发子智能体工作流，您可以直接给出指令，例如“启动两个智能体”“把这项工作委派给多个智能体并行处理”或“为每个要点分配一个智能体”。由于每个子智能体都需要单独调用模型和工具，使用子智能体工作流比使用单个智能体执行同类任务消耗更多 Token。

为子智能体编写提示词时，请说明如何分工、Codex 是否应等所有智能体完成后再继续，以及应返回什么样的摘要或输出。

```text
请启动三个子智能体，并行审查当前分支：一个排查安全风险，一个查找测试覆盖缺口，一个评估代码的可维护性。等三个子智能体都完成审查后，再按类别汇总审查结果，并注明相关文件。
```

<a name="section-5"></a>

## 选择模型和推理设置

不同智能体需要不同的模型和推理设置。

**web**

在 ChatGPT 的消息输入框中，选择受支持的模型和推理级别。根据所选模型，可用的智能级别可能包括**轻度**、**中**、**高**、**极高**和 **Max**。只有符合条件的账号才能在支持的模型上使用 **Ultra**。此级别采用最高推理强度，并允许 ChatGPT 主动将合适的任务委派给子智能体。

使用其他智能级别时，如果您希望委派任务并行执行，请明确要求使用子智能体。

**app,cli,ide**

如果您既未为子智能体配置模型，也未配置 `model_reasoning_effort`，子智能体会继承父智能体的模型和推理强度。如果启动请求明确指定了模型，或 `[agents]` 默认设置指定了模型，但启动请求和配置均未指定推理强度，子智能体会使用该模型的默认推理强度。要为每项任务权衡智能水平、速度和价格，您可以在提示词中指定模型或推理强度，将 `[agents]` 的默认值写入 `config.toml`，或直接在自定义智能体文件中设置 `model` 和 `model_reasoning_effort`。
例如，可以用 `gpt-6-luna` 进行快速扫描，或在任务要求较高时提高 Sol 的推理强度。

如果您的[套餐和客户端](../pricing.md#feature-availability)支持 Sol，日常任务可以先用 Sol。如果无法使用 Sol，请从模型选择器中选择一个模型。对于较简单的任务，可以使用成本更低的 `gpt-6-luna`。

<a name="section-6"></a>

### 模型选择

- **`gpt-6.3-astra`**：排查涉及多个服务的复杂问题时，请使用 Astra。
- **`gpt-6.2-sol`**：日常需要制定计划、使用工具和检查结果的智能体可以使用 Sol。
- **`gpt-6-luna`**：适用于需要快速响应、职责范围明确的智能体，可用于处理要求清晰、重复性强或数量大的任务。

<a name="section-7"></a>

### 推理强度（`model_reasoning_effort`）

如果父智能体使用 GPT-6.3 Astra 或 GPT-6.2 Sol，子智能体可以先沿用相同的模型和推理强度。需要深入排查的子任务可以提高推理强度，快速扫描则可以降低推理强度。如果明确选择 GPT-6 Luna，请从 `high` 开始。

- **`ultra`**：如果所选模型支持此级别，可用于需要最深入推理的任务。
- **`max`** 和 **`xhigh`**：如果所选模型支持这些级别，可用于推理要求特别高的任务。
- **`high`**：适用于需要追踪复杂逻辑、检查假设或分析边界情况的智能体，例如负责代码审查或安全检查的智能体。
- **`medium`**：兼顾速度和推理深度。
- **`low`**：适用于简单且最看重速度的任务。

提高推理强度会延长响应时间并增加 Token 用量，但可能提升复杂任务的完成质量。详情请参阅[模型](../models.md)、[配置基础](../config-file/config-basic.md)和[配置参考](../config-file/config-reference.md)。

<a name="section-8"></a>

## 智能体编排与线程控制

ChatGPT 或 Codex 负责协调各个智能体，包括启动新的子智能体、将后续指令发送到相应的智能体、等待结果以及关闭智能体线程。

多个智能体同时运行时，Codex 会等到所请求的结果全部就绪，再汇总成一条回复。

**web**

在大多数智能级别下，ChatGPT 会在您直接提出要求后启动智能体。使用 Ultra 时，如果并行执行有助于完成任务，ChatGPT 也可以主动委派工作。

**app,cli,ide**

当前版本的本地 Codex 会在您直接提出要求，或适用的项目或技能指令有此要求时启动智能体。

要查看实际效果，您可以在项目中试用以下提示词：

```text
请对比当前分支与 main，从以下几个方面审查当前 PR。为每一项启动一个智能体，等所有智能体都完成审查后，再逐项汇总结果。
1. 安全问题
2. 代码质量
3. 程序缺陷
4. 竞态条件
5. 测试是否会间歇性失败
6. 代码的可维护性
```

<a name="section-9"></a>

## 管理子智能体

**web**

打开**子智能体**，即可查看**进行中**和**已完成**两个只读列表。选择一个已完成任务的子智能体，即可查看详情和结果。网页版侧边栏会显示子智能体的活动，但不提供停止或指导单个子智能体的控件。

**app**

- 在主线程显示的活动中打开子智能体线程，查看其工作过程。
- 您可以直接让 Codex 指导正在运行的子智能体、将其停止，或关闭已完成任务的子智能体线程。

> Illustration: Codex 桌面聊天中，两个子智能体正在并行工作。

> Illustration: Codex 桌面端的子智能体面板中没有正在运行的子智能体，三项审查已完成。

**cli**

- 在 CLI 中使用 `/subagents` 切换正在运行的智能体线程，并查看当前线程的工作进展。
- 您可以直接让 Codex 指导正在运行的子智能体、将其停止，或关闭已完成任务的智能体线程。

**ide**

- 如果后台智能体面板可用，展开面板即可查看状态、停止正在运行的子智能体，或打开某个子智能体线程。
- 您可以直接让 Codex 指导正在运行的子智能体、将其停止，或关闭已完成任务的子智能体线程。

<a name="section-10"></a>

## 审批与沙盒控制

**app,cli,ide**

子智能体会继承您当前的沙盒策略。

**web**

对于云任务，ChatGPT 会在其托管环境中运行子智能体，不提供本地 Codex 沙盒或审批模式控件。子智能体可以使用父聊天中可用的工具。访问网站和连接器所需的权限仍由各工具分别控制。

**app**

子智能体会继承您在编辑器下方选择的权限模式。请先为父智能体的当前轮次选择权限模式，再让 Codex 委派任务。

**cli**

在交互式 CLI 会话中，即使您正在查看主线程，界面也可能显示来自其他非活动智能体线程的审批请求。审批浮层会显示请求来源线程的标签。您可以按 `o` 打开该线程，再批准、拒绝或答复请求。

在非交互式流程中，或运行期间无法显示新的审批请求时，需要新审批的操作会失败，Codex 会将错误返回给父工作流。

子智能体会继承父智能体当前轮次的沙盒和审批设置，包括通过 `/permissions` 或 `--yolo` 所做的更改。自定义智能体文件无法覆盖这些设置。

**ide**

子智能体会继承您在编辑器下方选择的权限模式。请先为父智能体的当前轮次选择权限模式，再让 Codex 委派任务。

**app,cli,ide**

请在父会话中设置沙盒和审批控制。自定义智能体指令可以要求智能体避免编辑文件，但无法创建独立的只读沙盒。

<a name="section-11"></a>

## 自定义智能体

Codex 提供以下内置智能体：

- `default`：用作后备选项的通用智能体。
- `worker`：侧重执行的智能体，负责功能实现和问题修复。
- `explorer`：以读取为主，负责探索代码库的智能体。

要定义自定义智能体，请添加独立的 TOML 文件。个人智能体的文件放在 `~/.codex/agents/` 下，项目专用智能体的文件放在 `.codex/agents/` 下。

每个文件定义一个自定义智能体。您可以在文件中更改模型设置和指令，或禁用支持的功能。自定义智能体会继承父智能体的权限、提供商和 MCP 服务器，文件无法覆盖这些设置。

每个独立的自定义智能体文件都必须定义以下字段：

- `name`
- `description`
- `developer_instructions`

如果自定义智能体文件设置了 `model` 或 `model_reasoning_effort`，则以文件中的值为准。在应用文件设置之前，Codex 会先为每项设置确定取值：优先采用启动时明确指定的值，其次采用 `[agents]` 中相应的默认值，最后采用父智能体的值。如果启动请求或 `[agents]` 默认设置指定了模型，但两者均未指定推理强度，Codex 会使用该模型的默认推理强度。如果自定义智能体文件仅设置了 `model`，此前确定的推理强度会保留。如果所选模型不支持该强度，或您希望使用其他强度，请在文件中同时设置 `model_reasoning_effort`。自定义智能体会继承父智能体的技能，也可以通过 `skills.config` 禁用个别技能。

<a name="section-12"></a>

### 全局设置

子智能体的全局设置仍位于[配置](../config-file/config-basic.md#configuration-precedence)的 `[agents]` 部分。

| 字段 | 类型 | 必填 | 用途 |
| ------------------------------------------- | ------- | :------: | ------------------------------------------------------------------- |
| `agents.enabled` | 布尔值 | 否 | 启用或禁用多智能体工具。 |
| `agents.max_concurrent_threads_per_session` | 数值 | 否 | 限制同时打开的子智能体线程数量，不计主线程。 |
| `agents.default_subagent_model` | 字符串 | 否 | 设置新启动的智能体使用的默认模型。 |
| `agents.default_subagent_reasoning_effort` | 字符串 | 否 | 设置新启动的智能体使用的默认推理强度。 |
| `agents.interrupt_message` | 布尔值 | 否 | 当智能体的某一轮运行被中断时，记录一条模型可见的消息。 |

**说明：**

- `agents.enabled` 的默认值为 `true`。将其设为 `false` 即可禁用多智能体工具。
- 如果您未设置 `agents.max_concurrent_threads_per_session`，Codex 会选择默认值。现有配置可以继续使用旧别名 `agents.max_threads`。
- 启动时明确指定的值会覆盖 `agents.default_subagent_model` 和 `agents.default_subagent_reasoning_effort`。
- `agents.interrupt_message` 的默认值为 `true`。将其设为 `false` 后，智能体的上下文中就不会包含模型可见的中断消息。
- 如果自定义智能体与内置智能体（例如 `explorer`）同名，则优先使用自定义智能体。

<a name="section-13"></a>

### 自定义智能体文件模式

| 字段 | 类型 | 必填 | 用途 |
| ------------------------ | ------ | :------: | --------------------------------------------------------------- |
| `name` | 字符串 | 是 | Codex 启动或引用此智能体时使用的名称。 |
| `description` | 字符串 | 是 | 供人阅读的说明，描述 Codex 应在何时使用此智能体。 |
| `developer_instructions` | 字符串 | 是 | 定义智能体行为的核心指令。 |

使用 `model`、`model_reasoning_effort`、`model_reasoning_summary` 和 `model_verbosity` 可以自定义模型行为。有关这些设置的可用值，请参阅[配置参考](../config-file/config-reference.md)。

要限制自定义智能体的能力，请将支持的功能键设为 `false`：`features.shell_tool`、`features.apps`、`features.plugins`、`features.memories` 或 `features.request_permissions_tool`。使用 `skills.config` 可禁用个别技能，使用 `skills.bundled.enabled = false` 可禁用随附的技能。设置 `skills.include_instructions = false` 可省略自动添加的技能指令块。受管理的要求仍然适用。

其他会话设置，包括 `sandbox_mode`、`approval_policy`、`model_provider` 和 `mcp_servers`，即使写入自定义智能体文件，也不会覆盖父会话的配置。服务层级同样遵循根会话的偏好设置。请在父会话中配置 MCP 服务器，以便智能体使用。

Codex 通过 `name` 字段识别自定义智能体。最简单的命名方式是让文件名与智能体名称一致，但实际名称以 `name` 字段为准。

<a name="section-14"></a>

### 自定义智能体示例

自定义智能体的职责越专一、工作方式越明确，效果越好。请为每个智能体分配一项明确的任务，提供与任务相匹配的工具，并通过指令限定职责范围，避免它转而处理其他工作。

以下代码审查和浏览器调试示例在应用或 CLI 中使用 Sol。如果还要在 IDE 扩展程序中运行某个自定义智能体，请为其选择在各客户端中均可用的 `model`。

<a name="section-15"></a>

#### 示例 1：PR 审查

此模式将审查工作分配给三个各有分工的自定义智能体：

- `pr_explorer` 梳理代码库结构并收集证据。
- `reviewer` 检查正确性、安全性和测试方面的风险。
- `docs_researcher` 通过专用 MCP 服务器查阅框架或 API 文档。

项目配置（`.codex/config.toml`）：

```toml
[agents]
max_concurrent_threads_per_session = 8

[mcp_servers.openaiDeveloperDocs]
url = "https://developers.openai.com/mcp"
```

`.codex/agents/pr-explorer.toml`：

```toml
name = "pr_explorer"
description = "Read-only codebase explorer for gathering evidence before changes are proposed."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Stay in exploration mode.
Do not edit files.
Trace the real execution path, cite files and symbols, and avoid proposing fixes unless the parent agent asks for them.
Prefer fast search and targeted file reads over broad scans.
"""
```

`.codex/agents/reviewer.toml`：

```toml
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests."
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
developer_instructions = """
Review code like an owner.
Do not edit files.
Prioritize correctness, security, behavior regressions, and missing test coverage.
Lead with concrete findings, include reproduction steps when possible, and avoid style-only comments unless they hide a real bug.
"""
```

`.codex/agents/docs-researcher.toml`：

```toml
name = "docs_researcher"
description = "Documentation specialist that uses the docs MCP server to verify APIs and framework behavior."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Use the docs MCP server to confirm APIs, options, and version-specific behavior.
Return concise answers with links or exact references when available.
Do not make code changes.
"""

```

此配置适用于类似下面的提示词：

```text
请以 main 为基准审查当前分支。让 pr_explorer 梳理受影响的代码路径，让 reviewer 找出实际存在的风险，并让 docs_researcher 核实补丁所依赖的框架 API。
```

<a name="section-16"></a>

#### 示例 2：前端集成调试

此模式适合排查 UI 回归问题、浏览器操作流程间歇性失败的问题，以及涉及应用代码和实际运行产品的集成缺陷。

项目配置（`.codex/config.toml`）：

```toml
[agents]
max_concurrent_threads_per_session = 6

[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
startup_timeout_sec = 20
```

`.codex/agents/code-mapper.toml`：

```toml
name = "code_mapper"
description = "Read-only codebase explorer for locating the relevant frontend and backend code paths."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Map the code that owns the failing UI flow.
Do not edit files.
Identify entry points, state transitions, and likely files before the worker starts editing.
"""
```

`.codex/agents/browser-debugger.toml`：

```toml
name = "browser_debugger"
description = "UI debugger that uses browser tooling to reproduce issues and capture evidence."
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
developer_instructions = """
Reproduce the issue in the browser, capture exact steps, and report what the UI actually does.
Use browser tooling for screenshots, console output, and network evidence.
Do not edit application code.
"""
```

`.codex/agents/ui-fixer.toml`：

```toml
name = "ui_fixer"
description = "Implementation-focused agent for small, targeted fixes after the issue is understood."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Own the fix once the issue is reproduced.
Make the smallest defensible change, keep unrelated files untouched, and validate only the behavior you changed.
"""

[[skills.config]]
path = "/Users/me/.agents/skills/docs-editor/SKILL.md"
enabled = false
```

此配置适用于类似下面的提示词：

```text
请排查为什么在设置对话框中保存更改会失败。让 browser_debugger 复现问题，让 code_mapper 追踪导致保存失败的代码路径。等具体的故障表现明确后，再让 ui_fixer 用尽可能小的改动修复问题。
```

---

[全书目录](../../CATALOG.md) · [上一章 · 规则](rules.md) · [下一章 · 基础配置](../config-file/config-basic.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/subagents)
