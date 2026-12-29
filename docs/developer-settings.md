# 开发者设置

[全书目录](../CATALOG.md) · [上一章 · IDE 设置](developer-settings--ide.md) · [下一章 · 自定义提示词](custom-prompts.md)

<details>
<summary>本章目录</summary>

- [项目和终端行为](#section-1)
- [代码审查](#section-2)
- [与 IDE 扩展程序同步](#section-3)
- [智能体配置](#section-4)
- [Git](#section-5)
- [集成与 MCP](#section-6)
- [浏览器开发者模式](#section-7)
- [查看当前设置](#section-8)
- [更改单次运行的设置](#section-9)
- [配置层](#section-10)
- [在终端界面中更改设置](#section-11)
- [设置参考资料](#section-12)
- [打开 Codex 设置](#section-13)
- [更改编辑器设置](#section-14)
- [编辑器设置参考](#section-15)

</details>

**web**

在网页版中，您可以通过 ChatGPT 设置管理产品和工作空间的偏好设置。云任务在托管环境中运行，不会读取本地 Codex 配置文件。请在 ChatGPT 设置中使用您的工作空间提供的选项。部分设置可能由工作空间管理员管理。

**app**

[设置](reference/settings.md)总览页介绍了应用的偏好设置，包括个人资料、键盘快捷键、通知、外观、个性化、记忆和已归档的聊天。

<a name="section-1"></a>

## 项目和终端行为

您可以选择文件的打开位置、聊天中显示的命令输出量，以及终端标签页的默认打开位置。

<a name="section-2"></a>

## 代码审查

在 **设置 > Git** 中，找到 **审查方式**。选择 **内联** 可在条件允许时在当前聊天中运行 `/review`，选择 **独立** 可另开一个聊天进行审查。

<a name="section-3"></a>

## 与 IDE 扩展程序同步

当 ChatGPT 桌面应用和 IDE 扩展程序打开同一个项目时，两者会共享当前活跃的聊天和编辑器上下文。在应用的消息编辑器中开启 **IDE 上下文**，即可让 Codex 使用您当前在代码编辑器中打开的文件。如果您希望在应用中发送的提示词不包含这些上下文，请关闭此选项。

您可以在 IDE 扩展程序中打开应用里的聊天，也可以在应用中继续 IDE 里的聊天。两端都根据同一个项目确定要共享哪些聊天和上下文。

<a name="section-4"></a>

## 智能体配置

应用中的 Codex 智能体沿用 IDE 扩展程序和 CLI 的配置。您可以在应用中调整常用设置，也可以编辑 `config.toml` 来配置高级选项。详情请参阅[智能体审批与安全](agent-approvals-security.md)和[配置基础](config-file/config-basic.md)。

<a name="section-5"></a>

## Git

您可以在 Git 设置中统一分支命名规则，并选择是否让 Codex 使用强制推送。您还可以为 Codex 设置用于生成提交消息和 pull request 描述的提示词。

<a name="section-6"></a>

## 集成与 MCP

通过模型上下文协议（MCP）连接外部工具。您可以启用推荐的服务器，也可以添加自己的服务器。如果服务器要求使用 OAuth，应用会启动身份验证流程。由于 MCP 配置保存在 `config.toml` 中，这些设置也适用于 Codex CLI 和 IDE 扩展程序。详情请参阅[模型上下文协议](extend/mcp.md)。

<a name="section-7"></a>

## 浏览器开发者模式

在 **开发者模式** 下，开启 **启用完整 CDP 访问权限**，即可让 ChatGPT 使用 Chrome DevTools Protocol 分析性能，并进行更深入的浏览器调试。如果您的组织已禁用完整 CDP 访问权限，您就无法在本地启用它。有关设置步骤、风险、审批和管理员要求，请参阅[开发者模式](browser.md#app-developer-mode)。

**cli**

Codex CLI 从 `~/.codex/config.toml` 读取您的个人默认设置。如果某个项目需要覆盖默认设置，请在受信任的项目或其子文件夹中添加 `.codex/config.toml` 文件。CLI 和 IDE 扩展程序共享这些配置层。

<a name="section-8"></a>

## 查看当前设置

使用以下命令可查看当前会话中实际生效的设置：

- 运行 `/status` 可查看当前使用的模型、审批策略、可写根目录和 Token 用量。
- 运行 `/debug-config` 可按优先级查看各配置层，并了解托管策略要求的来源。
- 启动 Codex 时加上 `--strict-config`，遇到无法识别的 `config.toml` 键时就会报错，而不会忽略这些键。

完整的交互式命令参考请参阅[开发者命令](developer-commands--cli.md)。

<a name="section-9"></a>

## 更改单次运行的设置

如果有专用命令行参数，请使用该参数。常见参数包括 `--model`、`--sandbox`、`--ask-for-approval`、`--profile` 和 `--search`。使用 `-c` 或 `--config` 可在单次运行中覆盖任何受支持的配置键。

以下示例指定的模型需要 GPT-6.2 Sol 访问权限。如果您的账号或工作空间无法使用该模型，请省略 `--model`，或选择 `/model` 列出的模型。请参阅[各套餐的模型可用情况](pricing.md#feature-availability)。

```bash
codex --model gpt-6.2-sol
codex --profile deep-review
codex --config model_reasoning_effort='"medium"'
```

命令行参数和 `--config` 指定的值具有最高优先级。完整的参数列表请参阅[开发者命令](developer-commands--cli.md)。

<a name="section-10"></a>

## 配置层

CLI 优先采用命令行参数和 `--config` 指定的覆盖值，然后依次采用项目设置、配置方案设置、用户设置、系统设置和内置设置。按此顺序，您可以将共享的默认设置保存在配置文件中，并在命令行中指定仅对本次运行生效的更改。

完整的优先顺序和常用选项请参阅[配置基础](config-file/config-basic.md)。

<a name="section-11"></a>

## 在终端界面中更改设置

在交互式终端界面中，您可以使用以下命令打开相应的选项，调整常用的会话和显示设置：

| 目标 | 命令 | 相关配置 |
| ------------------------- | -------------------------------------------- | ---------------------------------------------- |
| 选择终端模式 | `/tui` | `tui.fullscreen_transcript`（需要重启） |
| 选择模型 | `/model` | `model`、`model_reasoning_effort` |
| 更改权限 | `/permissions` | 审批和沙盒设置 |
| 配置可选工具 | `/experimental`、`/memories` | 各功能对应的 `config.toml` 键 |
| 自定义终端界面 | `/keymap`、`/statusline`、`/title`、`/theme` | `[tui]` 下的键 |
| 设置默认编辑行为 | `/vim`、`/raw` | `tui.vim_mode_default`、`tui.raw_output_mode` |

在全屏会话记录中打开 `/config`，选择 **会话**，然后开启 **折叠轮次详情**。每条提示词下方已完成的活动记录会折叠起来。最终回答仍然可见，搜索会话记录时也能搜到已折叠的输出。此设置默认关闭。

有些命令只对当前会话生效，有些选择界面则允许您保存所选项。如果您希望某项设置成为后续会话的默认值，请设置相应的配置键。有关终端主题、编辑器、补全和快捷键的使用方法，请参阅[自定义 CLI](cli-customization.md)。

<a name="section-12"></a>

## 设置参考资料

- [高级配置](config-file/config-advanced.md)介绍配置方案、单次运行的配置覆盖和其他高级用法。
- [配置参考](config-file/config-reference.md)列出可用的配置键和值。
- [配置示例](config-file/config-sample.md)提供完整的示例文件。
- [环境变量](config-file/environment-variables.md)介绍 CLI 和安装程序使用的变量。

**ide**

Codex IDE 扩展程序有两层设置：

- **Codex 设置**与 Codex CLI 共享，用于控制智能体的行为，包括模型、推理强度、权限、沙盒、MCP 服务器和个性化设置。Codex 从 `config.toml` 读取这些设置。
- **编辑器设置**控制扩展程序在 VS Code 和兼容编辑器中的行为。这些设置使用编辑器设置系统中的 `chatgpt.*` 键。

<a name="section-13"></a>

## 打开 Codex 设置

选择 Codex 侧边栏中的齿轮图标，再选择 **Codex 设置**。您可以在设置面板中调整智能体的常用设置，也可以选择 **打开 config.toml**，直接编辑当前使用的配置层。

有关配置层的优先顺序和常用键，请参阅[配置基础](config-file/config-basic.md)。如需查看 `config.toml` 支持的所有键，请参阅[配置参考](config-file/config-reference.md)。

<a name="section-14"></a>

## 更改编辑器设置

请按以下步骤更改设置：

1. 打开编辑器设置。
2. 搜索 `@ext:openai.chatgpt`、`Codex` 或设置名称。
3. 修改设置值。

Codex 聊天界面也会采用 VS Code 内置的聊天字体设置。

<a name="section-15"></a>

## 编辑器设置参考

| 设置 | 默认值 | 说明 |
| -------------------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `chatgpt.commentCodeLensEnabled` | `true` | 在 `TODO` 注释上方显示 CodeLens，以便让 Codex 处理这些待办事项。 |
| `chatgpt.openOnStartup` | `false` | 扩展程序启动完成后，将焦点移到 Codex 侧边栏。 |
| `chatgpt.followUpQueueMode` | `queue` | 选择如何处理运行期间发送的消息：让消息排队等待下一次运行（`queue`），或用消息引导当前运行（`steer`）。扩展程序会将旧值 `interrupt` 视为 `steer`。按 <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Enter</kbd> 可仅对这一条消息采用另一种处理方式。 |
| `chatgpt.composerEnterBehavior` | `enter` | 选择发送方式：始终按 <kbd>Enter</kbd> 发送（`enter`），仅在发送多行提示词时需要按 <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>Enter</kbd>（`cmdIfMultiline`），或每次发送时都需要同时按住修饰键（`cmdAlways`）。 |
| `chatgpt.reviewDelivery` | `inline` | 在条件允许时在当前聊天中运行 `/review`（`inline`），或另开一个聊天进行审查（`detached`）。 |
| `chatgpt.localeOverride` | 自动 | 设置 Codex 界面的首选语言。留空即可自动检测语言。 |
| `chatgpt.runCodexInWindowsSubsystemForLinux` | `false` | 仅适用于 Windows。启用后，如果 WSL 可用，Codex 就会在 WSL 中运行。如果您的代码仓库和工具都在 WSL2 中，或您需要使用 Linux 原生工具，请使用此设置。更改此设置会重新加载 VS Code。 |
| `chatgpt.cliExecutable` | 未设置 | 仅供开发使用。此设置用于指定 Codex CLI 可执行文件的路径。只有在开发 Codex CLI 时才需要此设置。手动指定其他可执行文件来替代扩展程序自带的可执行文件，可能会导致扩展程序的部分功能无法正常工作。 |
| `chat.fontSize` | 编辑器默认值 | 控制 Codex 侧边栏中的聊天文字大小，包括聊天内容和消息编辑器中的文字。 |
| `chat.editor.fontSize` | 编辑器默认值 | 控制 Codex 聊天中以代码格式显示的内容的字号，包括代码片段和差异对比。 |

上面的 `chatgpt.*` 键属于 IDE 扩展程序，请勿将它们写入 `config.toml`。有关共享的智能体设置，请参阅[配置基础](config-file/config-basic.md)、[高级配置](config-file/config-advanced.md)和[配置参考](config-file/config-reference.md)。

---

[全书目录](../CATALOG.md) · [上一章 · IDE 设置](developer-settings--ide.md) · [下一章 · 自定义提示词](custom-prompts.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/developer-settings)
