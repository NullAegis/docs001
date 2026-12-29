# 从其他助手迁移

[全书目录](../CATALOG.md) · [上一章 · 登录与身份验证](auth.md) · [下一章 · 用 ChatGPT 处理工作](use-chatgpt-for-work.md)

<details>
<summary>本章目录</summary>

- [开始导入](#section-1)
- [导入的工作原理](#section-5)
- [ChatGPT 可以导入哪些内容](#section-6)
- [导入后完成设置](#section-7)
- [导入后需要检查哪些内容](#section-8)
- [导入之后](#section-9)

</details>

您可以通过导入功能，将其他智能体中的指令、设置、技能、插件、项目和近期工作内容导入 ChatGPT 桌面应用或 Codex CLI。桌面应用支持从 **Claude Code**、**Claude Cowork** 或 **Cursor** 导入。Codex CLI 支持从 **Claude Code** 或 **Cursor** 导入。

桌面应用会直接导入支持的内容。如果导入的插件或连接需要授权，您可以在应用中完成设置。您也可以开启自动更新，让导入的工作内容保持同步。

导入操作不会更改或删除您现有的智能体配置。

> Illustration: ChatGPT 导入界面，可在此选择要从哪些其他 AI 应用导入内容。

<a name="section-1"></a>

## 开始导入

<a name="section-2"></a>

### 在桌面应用中导入

1. 在 ChatGPT 桌面应用中，打开**设置 > 导入**。如果设置中还没有单独的**导入**页面，请打开**通用**，找到**导入其他智能体的配置**。
2. 选择**导入**。
3. 选择要从哪些智能体导入内容，然后选择**继续**。
4. 在**选择要导入的内容**页面上，勾选所需的内容，然后选择**继续**。
5. 导入完成后，打开导入的项目或聊天，继续工作。

<a name="section-3"></a>

### 让导入的工作内容保持同步

在 ChatGPT 桌面应用中，打开**设置 > 导入**并开启自动更新，让导入的工作内容与原智能体保持同步。您也可以在同一设置页面查看导入历史记录。

<a name="section-4"></a>

### 在 Codex CLI 中导入

1. 在空闲的 Codex CLI 会话中输入 `/import`。
2. 选择 **Claude Code** 或 **Cursor**。
3. 选择您要导入的受支持配置、项目文件和近期聊天。
4. 检查导入的配置，然后在 Codex 中继续工作。

Codex CLI 最多可导入最近 30 天内的 50 个聊天。连接到本地守护进程或远程服务器时，Codex 会在所连接的服务器上查找用户设置和近期聊天。如果当前项目目录可用，Codex 也会检查该目录。请参阅 [CLI 斜杠命令](developer-commands--cli.md#cli-import-claude-code-or-cursor-setup-with-import)。

> Illustration: ChatGPT 导入界面，可在此选择要导入的配置、项目和近期聊天。

<a name="section-5"></a>

## 导入的工作原理

导入时，系统会检查您的用户级配置和现有项目。用户级配置来自您设备上的文件，项目级配置则来自您所选代码仓库和文件夹中的文件。

导入时，ChatGPT 会：

1. 检测支持导入的配置和近期工作内容。
2. 导入您选择的内容。
3. 保留您现有的智能体配置，不作更改。
4. 检查导入的插件或连接是否仍需设置。
5. 在需要您完成设置时显示状态卡片。

<a name="section-6"></a>

## ChatGPT 可以导入哪些内容

| 导入内容 | 导入目标 |
| --------------------------------- | ------------------------------------------------------- |
| 指令文件 | [`AGENTS.md`](agent-configuration/agents-md.md) |
| `settings.json` | [`config.toml`](config-file/config-basic.md) |
| 技能 | [技能](build-skills.md) |
| 插件 | 插件 |
| 现有项目文件夹 | 使用原文件夹的项目 |
| Claude Code 中的项目记忆 | [记忆](customization/memories.md) |
| 最近 30 天内的聊天 | ChatGPT 聊天 |
| MCP 服务器配置 | [Codex MCP 配置](extend/mcp.md) |
| 钩子 | [Codex 钩子](hooks.md) |
| 斜杠命令 | [技能](build-skills.md) |
| 子智能体 | [Codex 子智能体](agent-configuration/subagents.md) |

<a name="section-7"></a>

## 导入后完成设置

导入完成后，应用会在左下角显示状态卡片。如果导入的插件或连接仍需设置，卡片会标明具体是哪一项。

如果应用标出了需要处理的内容，请选择**完成**，然后按提示完成设置。

<a name="section-8"></a>

## 导入后需要检查哪些内容

使用导入的配置前，请先检查以下内容：

- 导入的技能和智能体对工具的使用限制或权限设置。
- 使用自定义身份验证、请求头、环境变量或传输方式的 MCP 服务器设置。您可能需要重新登录。
- 导入后行为可能发生变化的钩子。
- 需要手动处理的插件、市场或其他配置。
- 依赖参数、shell 插值或文件路径占位符的提示词模板或命令式提示词。

<a name="section-9"></a>

## 导入之后

导入完成后，打开一个已导入的项目，即可在其中继续工作。有关如何开始下一项任务，请参阅 [ChatGPT 入门指南](get-started-with-chatgpt.md)。

---

[全书目录](../CATALOG.md) · [上一章 · 登录与身份验证](auth.md) · [下一章 · 用 ChatGPT 处理工作](use-chatgpt-for-work.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/import)
