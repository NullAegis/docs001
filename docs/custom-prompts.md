# 自定义提示词

[全书目录](../CATALOG.md) · [上一章 · 开发者设置](developer-settings.md) · [下一章 · 代码审查](code-review.md)

<details>
<summary>本章目录</summary>

- [添加元数据和参数](#section-1)
- [调用和管理自定义命令](#section-2)

</details>

自定义提示词已弃用。请使用[技能](build-skills.md)来编写可复用的指令，Codex 可以显式或隐式调用这些指令。

自定义提示词（已弃用）可将 Markdown 文件转为可复用的提示词。您可以在 Codex CLI 和 Codex IDE 扩展程序中通过斜杠命令调用这些提示词。

自定义提示词必须显式调用。它们存储在本地 Codex 主目录（例如 `~/.codex`）中，因此不会随代码仓库共享。如果您想共享提示词，或希望 Codex 隐式调用它，请[使用技能](build-skills.md)。

1. 创建提示词目录：

```bash
   mkdir -p ~/.codex/prompts
```

2. 创建 `~/.codex/prompts/draftpr.md`，写入可复用的指令：

```markdown
   ---
   description: 创建分支、提交更改并发起草稿 PR
   argument-hint: [FILES=<paths>] [PR_TITLE="<title>"]
   ---

   为这项工作创建一个名为 `dev/<feature_name>` 的分支。
   如果指定了文件，请先将 $FILES 中列出的文件加入暂存区。
   提交已暂存的更改，并写一条清晰的提交说明。
   从同一分支发起草稿 PR。如果提供了 $PR_TITLE，就将其用作标题。否则，请自行拟定标题，简要概括更改内容。
```

3. 重启 Codex 以加载新提示词。请重启 CLI 会话。如果您正在使用 IDE 扩展程序，也请重新加载该扩展程序。

预期结果：在斜杠命令菜单中输入 `/prompts:draftpr` 后，您会看到自定义命令及其在文件头部元数据中设置的描述。参数提示会说明文件和 PR 标题均为可选项。

<a name="section-1"></a>

## 添加元数据和参数

下次启动会话时，Codex 会读取提示词元数据并解析占位符。

- **描述：** 显示在弹出菜单的命令名称下方。请在文件头部的 YAML 元数据中使用 `description:` 设置描述。
- **参数提示：** 使用 `argument-hint: KEY=<value>` 说明命令接受哪些参数。
- **位置占位符：** `$1` 至 `$9` 依次替换为您在命令后提供的参数，参数之间以空格分隔。`$ARGUMENTS` 包含所有参数。
- **命名占位符：** 使用大写名称，例如 `$FILE` 或 `$TICKET_ID`，并以 `KEY=value` 的形式提供值。包含空格的值要用引号括起来（例如 `FOCUS="loading state"`）。
- **美元符号：** 写入 `$$` 即可在展开后的提示词中输出一个 `$`。

编辑提示词文件后，请重启 Codex 或打开新的聊天以加载更改。Codex 会忽略提示词目录中的非 Markdown 文件。

<a name="section-2"></a>

## 调用和管理自定义命令

1. 在 Codex（CLI 或 IDE 扩展程序）中输入 `/`，打开斜杠命令菜单。
2. 输入 `prompts:` 或提示词名称，例如 `/prompts:draftpr`。
3. 提供所需参数：

```text
   /prompts:draftpr FILES="src/pages/index.astro src/lib/api.ts" PR_TITLE="Add hero animation"
```

4. 按回车键发送展开后的指令。两个参数都可以按需省略。

预期结果：Codex 会展开 `draftpr.md` 的内容，将占位符替换为您提供的参数，然后将结果作为一条消息发送。

您可以通过编辑或删除 `~/.codex/prompts/` 下的文件来管理提示词。Codex 只扫描该目录顶层的 Markdown 文件，因此请将每个自定义提示词文件直接放在 `~/.codex/prompts/` 下，避免放入子目录。

---

[全书目录](../CATALOG.md) · [上一章 · 开发者设置](developer-settings.md) · [下一章 · 代码审查](code-review.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/custom-prompts)
