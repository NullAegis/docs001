# 构建技能

[全书目录](../CATALOG.md) · [上一章 · 技能与插件概览](skills-and-plugins.md) · [下一章 · 录制与回放](extend/record-and-replay.md)

<details>
<summary>本章目录</summary>

- [ChatGPT 和 Codex 如何使用技能](#section-3)
- [创建技能](#section-6)
- [Codex 从哪些位置加载本地技能](#section-7)
- [通过插件分发技能](#section-8)
- [安装精选技能供本地使用](#section-9)
- [启用或禁用本地 Codex 技能](#section-10)
- [可选元数据](#section-11)
- [最佳实践](#section-12)

</details>

使用智能体技能，可以让 ChatGPT 和 Codex 具备完成特定任务的能力。技能将指令、资源和可选脚本打包在一起，让这两款产品都能可靠地执行工作流。技能基于[开放的智能体技能标准](https://agentskills.io)。

技能是编写可复用工作流的格式。您可以将可复用的技能和连接器打包成插件，通过 ChatGPT 和 Codex 共用的通用插件目录分发。插件可用于 ChatGPT 网页版、桌面版和移动版，也可用于 ChatGPT 桌面应用中的 Codex 和 Codex CLI。先用技能设计工作流，需要让其他人安装时，再将其打包成[插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

独立技能可在 ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序中使用。插件中包含的技能还可在 ChatGPT 网页版、桌面版和移动版中使用。

在 ChatGPT 桌面应用的侧边栏中打开**技能**，即可查看和浏览各个项目中创建的技能。

> Illustration: 技能选择器中列出了 ChatGPT 桌面应用的可用技能

技能采用**渐进式披露**。ChatGPT 和 Codex 先读取可用技能列表，选中某项技能后，再读取其 `SKILL.md` 文件中的完整指令。

从 0.176.0 版开始，Codex CLI 默认会在提供给模型的初始技能列表中省略技能描述。[了解详情](build-skills.md#section-4)

每项技能对应一个目录，其中包含一个 `SKILL.md` 文件，也可以包含脚本和参考资料。`SKILL.md` 文件必须包含 `name` 和 `description`。

```text
my-skill/
    SKILL.md  # 必需：指令和元数据
    scripts/  # 可选：可执行代码
    references/  # 可选：文档
    assets/  # 可选：模板和资源
    agents/
        openai.yaml  # 可选：外观和依赖项
```

<a id="how-codex-uses-skills"></a>

<a name="section-3"></a>

## ChatGPT 和 Codex 如何使用技能

ChatGPT 和 Codex 可以通过两种方式调用技能：

1. **显式调用：** 在提示词中直接指定技能。在 ChatGPT 中，输入 `@` 即可选择技能。在 Codex CLI 或 IDE 扩展程序中，运行 `/skills`，或输入 `$` 来提及某项技能。
2. **隐式调用：** 默认情况下，当某项技能的 `name` 与您的任务匹配时，模型可以自行选择该技能。

<a name="section-4"></a>

### Codex CLI 中的技能描述

在 Codex CLI 0.175.0 中，提供给模型的初始列表默认包含每项技能的名称、位置和描述。从 0.176.0 版开始，默认列表仅包含名称和位置。这样可以缩短初始提示词，避免与任务无关的描述触发技能。

如果只有技能描述中提到了某项任务，请显式提及该技能，或为其取一个能说明该任务的名称。例如，如果 `release` 用于编写发行说明，请将其重命名为 `write-release-notes`。

必填的 `description` 字段应简明扼要，说明何时应使用该技能，何时应跳过它。如果技能没有简短描述，CLI 技能选择器会显示此字段的内容。

要让初始列表重新包含技能描述，请将 `omit_skill_descriptions = false` 添加到 `[features]` 节下（位于 `~/.codex/config.toml` 中），然后重启 Codex。

<a name="section-5"></a>

### 初始技能列表的上下文预算

默认情况下，Codex 中所有技能的名称和位置合计最多占用模型上下文窗口的 2%。如果列表中包含技能描述，描述也计入这一上限。如果上下文窗口大小未知，则上限为 8,000 个字符。使用 [`skills.max_context_tokens`](config-file/config-reference.md) 可以自定义这一上限，最高可设为 10,000 个 Token。

如果列表超出上限，Codex 会先缩短列表中的技能描述。如果列表仍然超出上限，Codex 会省略部分技能，并显示警告。Codex 选中某项技能后读取的 `SKILL.md` 指令不受此上限约束。

<a name="section-6"></a>

## 创建技能

如果您已经熟悉某个工作流，而且演示起来比用文字描述更容易，可以使用[录制与回放](extend/record-and-replay.md)。录制工具会记录工作流，分析各个步骤，并根据演示起草一项可复用的技能。

如果您更希望用文字描述技能，可以使用内置的技能创建工具。在 ChatGPT 中，使用 `@skill-creator` 调用该工具。在 Codex 中，输入：

```text
$skill-creator
```

创建工具会询问技能的用途、触发条件，以及技能应仅包含指令还是也需要脚本。默认情况下，技能仅包含指令。

您也可以手动创建技能，只需新建一个文件夹，并在其中创建 `SKILL.md` 文件：

```md
---
name: skill-name
description: Explain exactly when this skill should and should not trigger.
---

在此编写供 ChatGPT 或 Codex 遵循的技能指令。
```

Codex 会自动检测技能的变化。如果更新未显示，请重启 Codex。

<a id="where-to-save-skills"></a>

<a name="section-7"></a>

## Codex 从哪些位置加载本地技能

Codex 从代码仓库、用户、管理员和系统这四个范围对应的位置读取技能。对于代码仓库，Codex 会从当前工作目录向上逐级扫描，直到代码仓库根目录，检查每一级目录中的 `.agents/skills`。如果两项技能的 `name` 相同，Codex 不会将其合并，两者都可能出现在技能选择器中。

| 技能范围 | 位置 | 建议用途 |
| :---------- | :-------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `REPO` | `$CWD/.agents/skills` <br /> 当前工作目录，即您启动 Codex 的位置。 | 在代码仓库或开发环境中，团队可以将适用于某个工作目录的技能提交到该目录，例如仅适用于某个微服务或模块的技能。 |
| `REPO` | `$CWD/../.agents/skills` <br /> 在 Git 代码仓库内启动 Codex 时，位于当前工作目录的上一级目录中。 | 如果代码仓库包含嵌套目录，组织可以将适用于多个子目录的技能提交到它们共用的父目录。 |
| `REPO` | `$REPO_ROOT/.agents/skills` <br /> 在 Git 代码仓库内启动 Codex 时，位于该代码仓库的根目录中。 | 如果代码仓库包含嵌套目录，组织可以在根目录提交适用于该代码仓库所有使用者的技能。这些根目录下的技能可在代码仓库的任意子目录中使用。 |
| `USER` | `$HOME/.agents/skills` <br /> 提交到用户个人文件夹的技能。 | 用于集中维护适合某位用户的技能，该用户可在其使用的任何代码仓库中调用这些技能。 |
| `ADMIN` | `/etc/codex/skills` <br /> 提交到机器或容器的系统共享位置的技能。 | 用于 SDK 脚本和自动化，也可在此提交默认的管理员技能，供机器上的每位用户使用。 |
| `SYSTEM` | 由 OpenAI 随 Codex 一同提供。 | 包含 `skill-creator` 和 `skill-installer`。系统技能默认启用。 |

Codex 支持通过符号链接引用的技能文件夹。扫描上述位置时，Codex 会沿符号链接访问目标目录。

您可以在这些位置编写技能，供 Codex 在本地发现。如果您希望在单个代码仓库之外分发可复用的技能，或希望将技能与连接器一起打包，请使用[插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

<a name="section-8"></a>

## 通过插件分发技能

直接使用技能文件夹最适合在本地编写技能，以及创建仅在某个代码仓库内使用的工作流。如果您希望分发一项可复用的技能、将两项或更多技能一起打包，或将技能与连接器一起发布，请将其打包成[插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

一个插件可以包含一项或多项技能。您还可以选择将已注册的 MCP 服务器连接、随插件提供的 MCP 服务器配置和用于界面展示的资源放在同一个包中。

<a name="section-9"></a>

## 安装精选技能供本地使用

如果您想在本地 Codex 环境中添加内置技能以外的精选技能，请使用 `$skill-installer`。例如，要安装 `$linear` 技能，请输入：

```bash
$skill-installer linear
```

您也可以通过提示词让安装工具从其他代码仓库下载技能。Codex 会自动检测新安装的技能。如果某项技能未显示，请重启 Codex。

这种安装方式适合本地配置和试用。如果要分发自己编写的技能供他人复用，建议使用插件。

<a name="section-10"></a>

## 启用或禁用本地 Codex 技能

使用 `[[skills.config]]` 配置项可以在 `~/.codex/config.toml` 中禁用某项技能，无需删除它：

```toml
[[skills.config]]
path = "/path/to/skill/SKILL.md"
enabled = false
```

每个配置项必须且只能指定一个选择器。将 `path` 设为绝对路径可匹配单个 `SKILL.md` 文件。使用 `name` 可匹配该名称对应的所有技能。如果多个配置项匹配同一项技能，则以最后一个匹配的配置项为准。

要为当前项目禁用所有随 Codex 提供的系统技能，请将以下设置添加到该项目受信任的 `.codex/config.toml` 文件中：

```toml
[skills.bundled]
enabled = false
```

修改配置后，请重启 Codex。

<a name="section-11"></a>

## 可选元数据

添加 `agents/openai.yaml` 文件，可以配置技能在 [ChatGPT 桌面应用](app.md)中的界面元数据、设置调用策略并声明工具依赖项，让技能使用起来更顺畅。

```yaml
interface:
  display_name: "Optional user-facing name"
  short_description: "Optional user-facing description"
  icon_small: "./assets/small-logo.svg"
  icon_large: "./assets/large-logo.png"
  brand_color: "#3B82F6"
  default_prompt: "Optional surrounding prompt to use the skill with"

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "openaiDeveloperDocs"
      description: "OpenAI Docs MCP server"
      transport: "streamable_http"
      url: "https://developers.openai.com/mcp"
```

`allow_implicit_invocation`（默认值为 `true`）：设为 `false` 时，Codex 不会根据用户提示词隐式调用该技能，但您仍可使用 `$skill` 显式调用它。

<a name="section-12"></a>

## 最佳实践

- 让每项技能专注于一项任务。
- 优先使用指令，除非您需要脚本来确保执行行为具有确定性或调用外部工具。
- 用祈使句编写步骤，明确说明输入和输出。
- 测试应当选中该技能的提示词，以及与之相似但应当跳过该技能的提示词。

更多示例请参阅 [GitHub CI 修复](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci)、[PDF](https://github.com/openai/skills/tree/main/skills/.curated/pdf)、[Linear](https://github.com/openai/skills/tree/main/skills/.curated/linear)、[openai/skills](https://github.com/openai/skills) 和[智能体技能规范](https://agentskills.io/specification)。如果要分发技能供他人安装，建议使用[插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

---

[全书目录](../CATALOG.md) · [上一章 · 技能与插件概览](skills-and-plugins.md) · [下一章 · 录制与回放](extend/record-and-replay.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/build-skills)
