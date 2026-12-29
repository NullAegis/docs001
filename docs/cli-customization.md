# 自定义 CLI

[全书目录](../CATALOG.md) · [上一章 · CLI 命令与选项](developer-commands--cli.md) · [下一章 · IDE 命令](developer-commands--ide.md)

<details>
<summary>本章目录</summary>

- [语法高亮和主题](#section-1)
- [会话宽度](#section-2)
- [Shell 命令补全](#section-3)
- [提示词编辑器](#section-4)

</details>

在 Codex CLI 中，您可以自定义终端交互式会话的外观，以及输入命令和提示词的方式。

<a name="section-1"></a>

## 语法高亮和主题

终端用户界面（TUI）支持对 Markdown 围栏代码块和文件差异进行语法高亮。运行 `/theme` 打开主题选择器，即可预览主题，并将所选主题保存到 `tui.theme` 配置项中（位于 `$CODEX_HOME/config.toml`）。

要添加自定义主题，请将 `.tmTheme` 文件放入 `$CODEX_HOME/themes`，然后在主题选择器中选择该主题。

<a name="section-2"></a>

## 会话宽度

`tui.max_conversation_width` 用于设置会话区域和提示词输入框的最大宽度，单位为终端列。支持的宽度范围为 20 至 65535 列。如果未设置此项，Codex 会使用终端的全部宽度。

要将宽度限制为 80 列，请将以下配置添加到 `~/.codex/config.toml`：

```toml
[tui]
max_conversation_width = 80
```

如果配置文件中已有 `[tui]` 节，只需将第二行添加到该节中。

<a name="section-3"></a>

## Shell 命令补全

您可以为 Bash、Zsh、Fish 或 PowerShell 生成补全脚本。以下命令以 Zsh 为例：

```bash
codex completion zsh
```

在 shell 配置文件中加载该脚本。如果您使用 Zsh，请添加以下内容：

```bash
eval "$(codex completion zsh)"
```

如果 Zsh 报错 `command not found: compdef`，请先初始化 Zsh 的补全系统，再加载 Codex 补全脚本：

```bash
autoload -Uz compinit && compinit
eval "$(codex completion zsh)"
```

重新启动 shell，输入 `codex`，然后按 <kbd>Tab</kbd> 键，检查命令补全是否生效。

<a name="section-4"></a>

## 提示词编辑器

编写较长的提示词时，您可以在 Codex 编辑器中按 <kbd>Ctrl</kbd>+<kbd>G</kbd> 打开外部编辑器。Codex 优先使用 `VISUAL` 指定的编辑器。只有在 `EDITOR` 已设置且 `VISUAL` 未设置时，Codex 才会使用前者指定的编辑器。保存文本并关闭外部编辑器后，文本会回到 Codex 编辑器中，您就可以发送提示词了。

有关交互式会话的键盘操作以及完整的命令和选项列表，请参阅[命令](developer-commands--cli.md#cli-interactive-shortcuts)。

---

[全书目录](../CATALOG.md) · [上一章 · CLI 命令与选项](developer-commands--cli.md) · [下一章 · IDE 命令](developer-commands--ide.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/cli-customization)
