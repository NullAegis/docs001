# 集成终端

[全书目录](../CATALOG.md) · [上一章 · Codex Cloud](cloud.md) · [下一章 · Fast 与 Ultrafast 模式](agent-configuration/speed.md)

<details>
<summary>本章目录</summary>

- [运行并验证项目](#section-1)
- [创建可重复使用的操作](#section-2)

</details>

在 ChatGPT 桌面应用中，每个聊天都有一个终端，其作用范围限于该聊天当前的项目或工作树。先选择**新建标签页**，再选择**终端**，或按 <kbd>Ctrl</kbd>+<kbd>`</kbd>。

> Illustration: ChatGPT 聊天下方展开的集成终端面板

<a name="section-1"></a>

## 运行并验证项目

您可以在终端中验证更改、运行脚本和执行 Git 操作，无需切换应用。ChatGPT 可以读取当前的终端输出，因此在与您协作时，它可以检查正在运行的开发服务器，也可以参考构建失败时的输出。

常用命令包括：

- `git status`
- `git pull --rebase`
- `pnpm test` 或 `npm test`
- `pnpm run lint` 或项目专用的其他检查命令

<a name="section-2"></a>

## 创建可重复使用的操作

如果您经常运行某个命令，可以在[本地环境](environments/local-environment.md#actions)中将其定义为一项操作。这些操作会以快捷方式显示在 ChatGPT 桌面应用中，并在集成终端中运行。

按 <kbd>Cmd</kbd>+<kbd>K</kbd> 会打开应用的命令面板，不会清空终端。要清空终端，请按 <kbd>Ctrl</kbd>+<kbd>L</kbd>。

---

[全书目录](../CATALOG.md) · [上一章 · Codex Cloud](cloud.md) · [下一章 · Fast 与 Ultrafast 模式](agent-configuration/speed.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/integrated-terminal)
