# 旧版云环境

[全书目录](../../CATALOG.md) · [上一章 · 云端环境](cloud-environments.md) · [下一章 · 旧版云环境的网络访问](../cloud/internet-access.md)

<details>
<summary>本章目录</summary>

- [Codex 云端聊天的运行方式](#section-1)
- [默认通用镜像](#section-2)
- [环境变量和密钥](#section-3)
- [自动设置](#section-4)
- [手动设置](#section-5)
- [容器缓存](#section-6)
- [互联网访问和网络代理](#section-7)
- [智能体安全对命令网络访问的要求](#section-8)

</details>

**Codex 云端（旧版）** 继续支持用于代码审查以及 Linear 和 GitHub 集成的环境。

有关 Web 端、移动端和桌面端的当前使用方式，请参阅[云端环境指南](cloud-environments.md)。

您可以通过环境配置来控制 Codex 在云端聊天期间安装和运行的内容。例如，您可以添加依赖项，安装代码检查工具和格式化工具，以及设置环境变量。

请在 [Codex 设置](https://chatgpt.com/codex/settings/environments)中配置环境。

<a id="how-codex-cloud-tasks-run"></a>

<a name="section-1"></a>

## Codex 云端聊天的运行方式

提交任务后，流程如下：

1. Codex 创建容器，并从您的代码仓库检出所选分支或提交 SHA 对应的版本。
2. Codex 运行设置脚本。如果恢复的是已缓存的容器，Codex 还会运行您提供的维护脚本（可选）。
3. Codex 应用您的互联网访问设置。设置脚本运行时可以访问互联网。智能体默认无法访问互联网，您可以根据需要允许受限或不受限的访问。请参阅[智能体互联网访问](../cloud/internet-access.md)。
4. 智能体循环执行终端命令，修改代码、运行检查，并尝试验证结果。如果您的代码仓库中有 `AGENTS.md`，智能体会从中查找项目专用的代码检查和测试命令。
5. 智能体完成任务后，会显示答复，并列出所修改文件的具体差异。您可以发起 PR，也可以继续提问。

<a name="section-2"></a>

## 默认通用镜像

Codex 智能体在名为 `universal` 的默认容器镜像中运行。该镜像预装了常用的编程语言、软件包和工具。

在环境设置中，选择**设置软件包版本**，即可固定 Python、Node.js 和其他运行时的版本。

要查看预装内容，请参阅 [openai/codex-universal](https://github.com/openai/codex-universal)。其中提供了可供参考的 Dockerfile，以及可拉取到本地进行测试的镜像。

为方便快速使用，`codex-universal` 预装了多种编程语言。您也可以通过[设置脚本](cloud-environment.md#section-5)在容器中安装其他软件包。

<a name="section-3"></a>

## 环境变量和密钥

**环境变量**在整个聊天期间均有效，包括设置脚本运行阶段和智能体运行阶段。

**密钥**与环境变量类似，但有两点区别：

- 密钥在存储时会多加一层加密，仅在执行任务时解密。
- 只有设置脚本可以访问密钥。出于安全考虑，Codex 会在智能体开始运行前移除密钥。

<a name="section-4"></a>

## 自动设置

对于使用常见包管理器（`npm`、`yarn`、`pnpm`、`pip`、`pipenv` 和 `poetry`）的项目，Codex 可以自动安装依赖项和工具。

<a name="section-5"></a>

## 手动设置

如果您的开发环境配置较为复杂，也可以提供自定义设置脚本。例如：

```bash
# Install type checker
pip install pyright

# Install dependencies
poetry install --with test
pnpm install
```

设置脚本和智能体在不同的 Bash 会话中运行，因此 `export` 等命令的效果不会延续到智能体运行阶段。要让环境变量持续生效，请将其添加到 `~/.bashrc`，或在环境设置中配置。

<a name="section-6"></a>

## 容器缓存

Codex 最多会将容器状态缓存 12 小时，以便更快地开始新聊天和处理后续提问。

缓存环境时：

- Codex 克隆代码仓库并检出默认分支。
- Codex 运行设置脚本，并缓存脚本运行后的容器状态。

恢复已缓存的容器时：

- Codex 检出为本次聊天指定的分支。
- Codex 运行维护脚本（可选）。如果设置脚本是在较早的提交版本上运行的，而现在需要更新依赖项，就可以使用维护脚本。

如果您更改设置脚本、维护脚本、环境变量或密钥，Codex 会自动使缓存失效。如果代码仓库发生变更，导致缓存的状态不再兼容，请在环境页面上选择**重置缓存**。

对于 Business 和 Enterprise 用户，所有有权访问同一环境的用户共享该环境的缓存。使缓存失效会影响工作空间中使用该环境的所有用户。

<a name="section-7"></a>

## 互联网访问和网络代理

设置脚本运行时可以访问互联网以安装依赖项。智能体运行时默认无法访问互联网，但您可以配置受限或不受限的访问。请参阅[智能体互联网访问](../cloud/internet-access.md)。

为保障安全并防止滥用，环境在 HTTP/HTTPS 网络代理后运行。所有发往互联网的流量都经过该代理。

<a name="section-8"></a>

## 智能体安全对命令网络访问的要求

如果您的工作空间通过智能体安全功能管理命令的网络访问，请同时检查环境的互联网访问设置和托管策略。要了解这些控制措施如何应用于命令，请参阅[网络隔离](../agent-approvals-security.md#network-isolation)。

---

[全书目录](../../CATALOG.md) · [上一章 · 云端环境](cloud-environments.md) · [下一章 · 旧版云环境的网络访问](../cloud/internet-access.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/environments/cloud-environment)
