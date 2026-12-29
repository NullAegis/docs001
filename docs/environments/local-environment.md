# 本地环境

[全书目录](../../CATALOG.md) · [上一章 · 选择运行环境](modes.md) · [下一章 · Git 工作树](git-worktrees.md)

<details>
<summary>本章目录</summary>

- [初始化脚本](#section-1)
- [操作](#section-2)
- [使用内置 Git 工具](#section-3)

</details>

您可以通过本地环境配置工作树的初始化步骤，以及项目的常用操作。

只有 ChatGPT 桌面应用中的 Codex 支持本地环境。
  配置或使用本地环境前，请先选择 **Codex**。

您可以在 [ChatGPT 桌面应用的设置](codex://settings)面板中配置本地环境。要与他人共享配置，您可以将生成的文件提交到项目的 Git 代码仓库。

Codex 将配置保存在项目根目录下的 `.codex` 文件夹中。如果代码仓库包含多个项目，请打开包含共享 `.codex` 文件夹的项目目录。

<a name="section-1"></a>

## 初始化脚本

工作树使用的目录与本地聊天使用的目录不同，因此工作树中的项目可能尚未完成配置，也可能缺少依赖项或未提交到代码仓库的文件。在新聊天开始时，如果 Codex 创建了新的工作树，初始化脚本就会自动运行。

您可以在脚本中运行配置环境所需的任何命令，例如安装依赖项或构建项目。

例如，对于 TypeScript 项目，您可以使用以下初始化脚本安装依赖项并执行首次构建：

```bash
npm install
npm run build
```

如果初始化步骤因平台而异，您可以为 macOS、Windows 或 Linux 定义初始化脚本，以覆盖默认脚本。

<a name="section-2"></a>

## 操作

您可以将常用任务定义为操作，例如启动应用的开发服务器或运行测试套件。这些操作会显示在 ChatGPT 桌面应用的顶部栏中，方便您随时使用。操作在应用的[集成终端](../integrated-terminal.md)中运行。

定义操作后，您就无需反复输入命令来构建项目或启动开发服务器。如果只是临时做一次快速调试，您可以直接使用集成终端。

> Illustration: ChatGPT 桌面应用设置中的项目操作列表

例如，对于 Node.js 项目，您可以创建名为“运行”的操作，并在其中添加以下脚本：

```bash
npm start
```

如果操作使用的命令因平台而异，请分别为 macOS、Windows 和 Linux 定义相应的脚本。

为每个操作选择一个与其用途相符的图标，方便您识别。

<a name="section-3"></a>

## 使用内置 Git 工具

在 ChatGPT 桌面应用中使用 Codex 时，每个本地项目和工作树旁都有常用的 Git 操作入口。差异面板会显示当前检出目录中的更改，您可以添加行内评论，让 Codex 处理其中的问题。您可以直接在应用中暂存或还原单个更改片段或整个文件，也可以提交更改、推送分支和创建 pull request。

对于应用界面未提供的 Git 操作，请使用[集成终端](../integrated-terminal.md)。如果您希望将并行任务产生的更改与本地检出目录隔离，请在[工作树](git-worktrees.md)中启动任务。

> Illustration: Codex 环境概览面板

---

[全书目录](../../CATALOG.md) · [上一章 · 选择运行环境](modes.md) · [下一章 · Git 工作树](git-worktrees.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/environments/local-environment)
