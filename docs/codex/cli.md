# Codex CLI

[全书目录](../../CATALOG.md) · [上一章 · 开发者概览](../developers.md) · [下一章 · IDE 扩展](ide.md)

<details>
<summary>本章目录</summary>

- [在终端中查看、编辑和运行代码](#section-1)
- [Getting started](#section-4)
- [了解 Codex CLI 的功能](#section-13)
- [围绕 Codex 构建终端工作流](#section-14)
- [何时使用 Codex CLI](#section-15)

</details>

<a name="section-1"></a>

## 在终端中查看、编辑和运行代码

直接在终端中查看和修改代码、运行命令，并自动完成重复性工作。

<a name="section-2"></a>

### Start here

- [安装 Codex](cli.md#section-4)
- [CLI 参考文档](../developer-commands--cli.md)

<a name="section-3"></a>

### Why use Codex CLI

- **在本地代码仓库中工作:** 让 Codex 查看和编辑文件，并运行您计算机上已安装的工具。
- **自主控制任务的执行方式:** 选择适合任务的模型、推理强度、权限和命令。
- **与脚本和 CI 集成:** 以交互方式使用 Codex，或在可重复执行的工作流和流水线中调用 codex exec。

<a name="section-4"></a>

## Getting started

**开始使用 Codex CLI.**

安装并登录 Codex，然后在项目目录中运行第一个任务。

<a name="section-5"></a>

### 1. 安装 Codex

Choose one of these install methods:

<a name="section-6"></a>

#### macOS/Linux

在 macOS 或 Linux 上使用独立安装程序安装 Codex CLI。

**Install:**

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

**Update:**

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

<a name="section-7"></a>

#### Windows

在 Windows 上使用独立安装程序安装 Codex CLI。
请在新打开的 PowerShell 窗口中运行相应的命令。

**Install:**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

**Update:**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

<a name="section-8"></a>

#### npm

您也可以使用 npm 安装 Codex CLI。

**Install:**

```bash
npm install -g @openai/codex
```

**Update:**

```bash
npm install -g @openai/codex
```

<a name="section-9"></a>

#### Homebrew

您也可以使用 Homebrew 安装 Codex CLI。

**Install:**

```bash
brew install --cask codex
```

**Update:**

```bash
brew upgrade --cask codex
```

<a name="section-10"></a>

### 2. 运行 Codex 并登录

进入项目目录并运行 `codex`。首次运行 Codex 时，请选择“ **使用 ChatGPT 登录** ”或其他可用的登录方式。

[查看身份验证选项](../auth.md)

<a name="section-11"></a>

### 3. 开始您的第一个任务

描述您想完成的任务。例如，您可以让 Codex 讲解项目、做一项有针对性的修改，或帮您调试问题。

```text
Tell me about this project
```

在任务开始前和结束后各创建一个 Git 检查点，以便回退更改。请参阅 [最佳实践](https://learn.chatgpt.com/zh-Hans/guides/best-practices).

<a name="section-12"></a>

### 后续步骤

- [查阅 CLI 参考文档](../developer-commands--cli.md)
- [配置 Codex](../configuration.md)
- [使用 codex exec 实现自动化](../non-interactive-mode.md)

<a name="section-13"></a>

## 了解 Codex CLI 的功能

在同一终端中以交互方式处理任务、运行自动化流程、审查代码或委派任务。

- [在终端中完成整个编码流程](../developer-commands--cli.md): 在代码仓库中启动 Codex，了解不熟悉的代码、规划改动、编辑文件并运行本地开发工具。您可以在本轮任务进行时调整方向，实时查看命令和代码差异，并在同一会话中处理后续工作。
- [使用技能和插件](../skills-and-plugins.md): 将可复用的指令打包为技能，再添加插件，即可在 CLI 中让 Codex 接入团队的工具和数据。
- [在发布前审查改动](../code-review.md): 您可以专门审查尚未提交的改动或某次提交，也可以对照基准分支审查差异。Codex 会按优先级列出发现的问题，不会修改工作树，方便您在提交代码或发起 pull request 前处理风险。

<a name="section-14"></a>

## 围绕 Codex 构建终端工作流

了解如何使用 CLI 功能恢复会话、用图像和网页补充上下文、拆分复杂任务，以及将 Codex 连接到您的开发工具。

- [**继续已保存的聊天**](../developer-commands--cli.md#codex-resume) — `codex resume`: 您可以重新打开当前代码仓库中最近的聊天。如果需要继续更早的工作，可以搜索所有本地聊天。
- [**用图像为提示词补充上下文**](../image-inputs.md) — `codex --image`: 您可以在发送第一条提示词时附上报错截图、架构图或设计参考图，也可以将图像粘贴到交互式编辑器中。
- [**拆分较大的调查任务**](../agent-configuration/subagents.md) — `subagents`: 让 Codex 将各项子任务分配给擅长相应工作的智能体，再把调查结果汇总到主终端会话中。
- [**搜索最新背景信息**](../web-search.md) — `codex --search`: 如果任务依赖最新版本、文档或外部系统的当前行为，您可以在本次运行中切换到实时网页搜索。搜索过程会保留在会话记录中，方便随时查看。
- [**通过 MCP 连接外部工具**](../extend/mcp.md) — `codex mcp`: 添加本地或远程 MCP 服务器，根据需要完成身份验证，并在 Codex 使用工具前查看当前会话有哪些工具可用。
- [**为每次运行设定权限边界**](../agent-approvals-security.md) — `/permissions`: 指定 Codex 在哪些情况下可以直接编辑文件或运行命令而无需询问您，并在继续之前检查当前生效的沙盒和可写根目录。
- [**按您的终端使用习惯配置 Codex**](../cli-customization.md) — `codex completion`: 为您的 shell 生成补全脚本，选择语法高亮主题，并在 VISUAL 或 EDITOR 指定的编辑器中打开较长的提示词。

<a name="section-15"></a>

## 何时使用 Codex CLI

- [您在终端中工作](../developer-commands--cli.md): 在同一终端中浏览、编辑和运行代码仓库中的代码。
- [您需要使用脚本或 CI](../non-interactive-mode.md): 在可重复执行的工作流中运行非交互式命令。
- [您希望在本地审查代码](../code-review.md): 在提交代码或发起 pull request 前检查改动。

---

[全书目录](../../CATALOG.md) · [上一章 · 开发者概览](../developers.md) · [下一章 · IDE 扩展](ide.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/codex/cli)
