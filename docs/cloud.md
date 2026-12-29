# Codex Cloud

[全书目录](../CATALOG.md) · [上一章 · IDE 扩展](codex/ide.md) · [下一章 · 集成终端](integrated-terminal.md)

<details>
<summary>本章目录</summary>

- [在云端运行编码任务](#section-1)
- [Getting started](#section-4)
- [了解 Codex 云端的功能](#section-9)
- [何时使用 Codex 云端](#section-10)

</details>

<a name="section-1"></a>

## 在云端运行编码任务

从排查缺陷到开发功能，您都可以将编码任务交给 Codex 在云端处理。您可以在网页版、移动应用或桌面应用中审查改动并继续工作。

> Illustration: 已发布的云端环境旁是新任务编辑器，编辑器中已选中该环境。

<a name="section-2"></a>

### Start here

- [开始使用](cloud.md#section-4)

<a name="section-3"></a>

### Why use Codex 云端

- **启动任务时可按需选择代码仓库:** 如果默认环境可用，您无需选择代码仓库即可启动任务。您也可以让 Codex 检出它有权通过您已连接的 GitHub 或 GitLab 账户访问的任意代码仓库。
- **让任务持续运行:** 每项任务都有独立的工作空间，即使您的计算机进入睡眠状态，任务也能继续运行。
- **审查任务结果:** 查看修改过的文件和各项检查的结果，按需提出进一步的修改要求。准备就绪后，您可以提交代码或发起 pull request。

<a name="section-4"></a>

## Getting started

**开始使用 Codex 云端.**

选择第一个任务的运行环境。如果希望后续任务使用相同的代码仓库和工具，您可以创建并发布一个可复用的环境。

<a name="section-5"></a>

### 1. 选择“云端”

登录 ChatGPT。在网页版或桌面应用中，开始聊天，然后选择“Work in” > “云端”。在移动设备上，打开 Codex。

<a name="section-6"></a>

### 2. 选择环境

如果看到默认环境，选择它即可开始，无需选择代码仓库。如果想使用他人准备好的配置，请选择已发布的环境。在 Enterprise 工作空间中，请选择您有权访问的已发布环境。

<a name="section-7"></a>

### 3. 发送第一个任务

试试无需代码仓库的任务，例如：“编写一个 Python 脚本，按文件内容查找重复文件，然后用示例文件测试脚本。”查看脚本和测试结果，如需修改，请在同一聊天中提出。

<a name="section-8"></a>

### 后续步骤

- [创建并发布可复用的环境](environments/cloud-environments.md#create-and-publish-an-environment)
- [配置互联网访问权限](environments/cloud-environments.md#connect-to-services)
- [设置环境变量和网络密钥](environments/cloud-environments.md#configure-environment-variables-and-network-secrets)
- [了解已保存的状态](environments/cloud-environments.md#reuse-and-update-saved-state)
- [在 Slack 中使用 ChatGPT](third-party/slack.md)

<a name="section-9"></a>

## 了解 Codex 云端的功能

运行编码任务时，Codex 可以使用项目工具并访问已获授权的服务。任务完成后，您可以审查结果。

- [准备开发工作流](environments/cloud-environments.md#create-and-publish-an-environment): 让 Codex 检查代码仓库，并准备所需的依赖项和工具。发布环境前，请查看各项检查的结果。
- [复用项目配置](environments/cloud-environments.md#reuse-and-update-saved-state): 在多项任务中复用相同的代码仓库、依赖项和工具。每项任务都有独立的工作空间。项目发生变化时，请相应更新配置。
- [连接工具和服务](environments/cloud-environments.md#connect-to-services): 让 Codex 访问项目所需的软件包仓库、API 和私有服务。在环境设置中配置网络访问权限并提供凭据。

<a name="section-10"></a>

## 何时使用 Codex 云端

- [任务需要远程运行](environments/cloud-environments.md): 为 Codex 提供包含所需代码仓库和工具的云端环境。
- [多项任务需要相同的配置](environments/cloud-environments.md): 从已发布的环境启动多项任务，各项任务的工作状态彼此独立。
- [工作流需要服务凭据](environments/cloud-environments.md#connect-to-services): 为获准访问的 HTTPS 服务配置网络密钥，并限制环境可访问的网络地址。

---

[全书目录](../CATALOG.md) · [上一章 · IDE 扩展](codex/ide.md) · [下一章 · 集成终端](integrated-terminal.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/cloud)
