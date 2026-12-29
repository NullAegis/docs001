# IDE 扩展

[全书目录](../../CATALOG.md) · [上一章 · Codex CLI](cli.md) · [下一章 · Codex Cloud](../cloud.md)

<details>
<summary>本章目录</summary>

- [利用编辑器中已有的上下文编写代码](#section-1)
- [Getting started](#section-4)
- [了解 Codex 在 IDE 中的功能](#section-9)
- [何时使用 Codex IDE 扩展程序](#section-10)

</details>

<a name="section-1"></a>

## 利用编辑器中已有的上下文编写代码

在编辑器中一边查看代码，一边与 Codex 协作。您可以在提示词中引用已打开的文件和选中的内容，就地审查改动，也可以把耗时较长的任务委派出去，继续手头的工作。

> Illustration: 与代码编辑器并排显示的 Codex IDE 扩展程序交互演示

<a name="section-2"></a>

### Start here

- [安装扩展程序](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)
- [扩展程序快速入门](ide.md#section-4)

<a name="section-3"></a>

### Why use Codex IDE 扩展程序

- **使用已打开的内容作为上下文:** 直接在消息输入框中引用已打开的文件、选中的代码和最近的聊天。Codex 会从您正在查看的代码入手，让您少花时间重复描述问题。
- **在代码旁审查改动:** 阅读摘要，查看相关代码的差异，并在同一聊天中继续跟进。您可以对照源代码和修改理由，只保留需要的改动。
- **将规模更大的任务委派给云端:** 在本地快速迭代。如果任务需要更多时间和运行空间，可以连接 Codex Web，稍后回到同一编辑器审查结果。

<a name="section-4"></a>

## Getting started

**在 IDE 中开始使用 Codex.**

安装或启用 Codex 并登录，然后以编辑器中已打开的内容为上下文开始聊天。

<a name="section-5"></a>

### 1. 安装或启用 Codex

选择您的 IDE。VS Code 及其兼容编辑器使用 Codex 扩展程序。Xcode 和 JetBrains IDE 则提供各自的集成方式。

- [Visual Studio Code](vscode:extension/openai.chatgpt)
- [Cursor](cursor:extension/openai.chatgpt)
- [Windsurf](windsurf:extension/openai.chatgpt)
- [Visual Studio Code Insiders](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)
- [Xcode](https://developer.apple.com/documentation/Xcode/setting-up-coding-intelligence)
- [JetBrains IDEs](https://www.jetbrains.com/help/ai-assistant/codex-agent.html)

<a name="section-6"></a>

### 2. 打开 Codex

**VS Code、Cursor 或 Windsurf：** 选择 Codex 图标。如果看不到该图标，请打开命令面板并运行 **Codex: Open Codex Sidebar**.

**Xcode：** 打开编程助手，新建对话，然后选择 Codex 作为智能体。

**JetBrains IDE：** 打开 AI Chat 并选择 Codex。

<a name="section-7"></a>

### 3. 开始第一次聊天

打开一个项目，让 Codex 讲解代码库、进行一项有针对性的修改，或帮您调试问题。请在任务开始前和完成后分别创建 Git 检查点，以便回退更改。

[阅读最佳实践](https://learn.chatgpt.com/zh-Hans/guides/best-practices)

<a name="section-8"></a>

### 后续步骤

- [在提示词中引用编辑器上下文](../prompting.md#use-editor-context)
- [了解 IDE 命令](../developer-commands--ide.md)
- [配置扩展程序](../developer-settings--ide.md)

<a name="section-9"></a>

## 了解 Codex 在 IDE 中的功能

您可以一边查看代码，一边让 Codex 解释、编辑或审查代码，也可以让它委派任务。

- [使用已打开的内容作为上下文](../prompting.md#use-editor-context): 将已打开的文件、选中的内容或最近的聊天添加到消息输入框，再让 Codex 根据这些上下文解释或编辑代码。
- [在代码旁审查改动](../prompting.md): 直接查看简明摘要和有改动的代码行，无需打开额外的导航面板。检查两个受影响的文件，只保留需要的修改，然后在同一视图中提出后续要求。
- [将规模更大的任务委派给云端](../cloud.md#delegate-from-the-ide-extension): 您可以在本地动手修改、快速迭代，也可以连接 Codex Web，委派耗时较长的任务。回来审查结果时，您仍可继续原来的聊天。

<a name="section-10"></a>

## 何时使用 Codex IDE 扩展程序

- [您正在做有针对性的修改](../prompting.md#use-editor-context): 在同一视图中查看相关文件并使用 Codex。
- [您正在熟悉陌生代码](../prompting.md#use-editor-context): 针对编辑器中已打开的文件和其中的符号提问。
- [您希望就地审查改动](../prompting.md): 对照源代码检查并应用修改。
- [您希望委派规模更大的任务](../cloud.md#delegate-from-the-ide-extension): 从 IDE 启动云端任务，稍后返回查看结果。

---

[全书目录](../../CATALOG.md) · [上一章 · Codex CLI](cli.md) · [下一章 · Codex Cloud](../cloud.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/codex/ide)
