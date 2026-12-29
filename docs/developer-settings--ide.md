# IDE 设置

[全书目录](../CATALOG.md) · [上一章 · IDE 命令](developer-commands--ide.md) · [下一章 · 开发者设置](developer-settings.md)

<details>
<summary>本章目录</summary>

- [打开 Codex 设置](#section-1)
- [更改编辑器设置](#section-2)
- [编辑器设置参考](#section-3)

</details>

Codex IDE 扩展程序有两层设置：

- **Codex 设置**与 Codex CLI 共享，用于控制智能体的行为，包括模型、推理强度、权限、沙盒、MCP 服务器和个性化设置。Codex 从 `config.toml` 读取这些设置。
- **编辑器设置**控制扩展程序在 VS Code 和兼容编辑器中的行为。这些设置使用编辑器设置系统中的 `chatgpt.*` 键。

<a name="section-1"></a>

## 打开 Codex 设置

选择 Codex 侧边栏中的齿轮图标，再选择 **Codex 设置**。您可以在设置面板中调整智能体的常用设置，也可以选择 **打开 config.toml**，直接编辑当前使用的配置层。

有关配置层的优先顺序和常用键，请参阅[配置基础](config-file/config-basic.md)。如需查看 `config.toml` 支持的所有键，请参阅[配置参考](config-file/config-reference.md)。

<a name="section-2"></a>

## 更改编辑器设置

请按以下步骤更改设置：

1. 打开编辑器设置。
2. 搜索 `@ext:openai.chatgpt`、`Codex` 或设置名称。
3. 修改设置值。

Codex 聊天界面也会采用 VS Code 内置的聊天字体设置。

<a name="section-3"></a>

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

[全书目录](../CATALOG.md) · [上一章 · IDE 命令](developer-commands--ide.md) · [下一章 · 开发者设置](developer-settings.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/developer-settings?surface=ide)
