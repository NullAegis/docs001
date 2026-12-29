# Windows 客户端

[全书目录](../../CATALOG.md) · [上一章 · 桌面版](../app.md) · [下一章 · Linux 客户端](../linux/linux-app.md)

<details>
<summary>本章目录</summary>

- [下载 ChatGPT 桌面应用](#section-1)
- [原生沙盒](#section-2)
- [自定义开发环境](#section-3)
- [适用于 Linux 的 Windows 子系统（WSL）](#section-6)
- [实用开发工具](#section-7)
- [故障排查与常见问题](#section-8)

</details>

使用 [Windows 版 ChatGPT 桌面应用](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi)，您可以在同一界面中处理多个项目、同时进行多个聊天并审查结果。
Windows 应用支持工作树、计划任务、Git 功能、应用内浏览器、文件预览、插件和技能等核心功能。
应用可通过 PowerShell 和 [Windows 沙盒](windows-sandbox.md#windows-sandbox)在 Windows 上原生运行，也可配置为在[适用于 Linux 的 Windows 子系统 2（WSL2）](windows-app.md#windows-subsystem-for-linux-wsl)中运行。

> Illustration: Windows 版 ChatGPT 桌面应用，显示项目侧边栏、当前聊天和审查窗格

<a name="section-1"></a>

## 下载 ChatGPT 桌面应用

下载适用于 Windows 的 [ChatGPT 桌面应用](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi)。

然后按照[快速入门指南](../quickstart.md)开始使用。

有关企业安装和更新选项，请参阅[部署 Windows 应用](../enterprise/windows-deployment.md)。

如果您希望通过命令行安装，请运行以下命令：

```powershell
winget install --id 9PLM9XGG6VKS -s msstore
```

<a name="section-2"></a>

## 原生沙盒

智能体在 PowerShell 中运行时，Windows 版 ChatGPT 桌面应用支持原生 [Windows 沙盒](windows-sandbox.md#windows-sandbox)。智能体在[适用于 Linux 的 Windows 子系统 2（WSL2）](windows-app.md#windows-subsystem-for-linux-wsl)中运行时，应用使用 Linux 沙盒。在这两种环境中，无论选择**请求审批**还是 **Approve for me**，这两种[权限模式](../permission-modes.md)都会保留沙盒保护。

在完全访问权限模式下，Codex 可以访问项目目录以外的位置，也可能意外执行破坏性操作，造成数据丢失。请保留沙盒边界，并使用[规则](../agent-configuration/rules.md)为特定情况设置例外。您也可以将[审批策略设为 never](../agent-approvals-security.md#run-without-approval-prompts)，让 Codex 根据您的[审批和安全设置](../agent-approvals-security.md)，在不请求提升权限的情况下尝试解决问题。

<a name="section-3"></a>

## 自定义开发环境

<a name="section-4"></a>

### 首选编辑器

为**打开**操作选择默认应用，例如 Visual Studio、VS Code 或其他编辑器。您可以为每个项目单独设置。如果已经在某个项目的**打开**菜单中选择了其他应用，该项目会优先使用您选择的应用。

> Illustration: Windows 版 ChatGPT 桌面应用设置，显示“打开”操作使用的默认应用

<a name="section-5"></a>

### 集成终端

您还可以选择默认的集成终端。可用选项取决于已安装的软件，包括：

- PowerShell
- 命令提示符
- Git Bash
- WSL

此更改仅对新建的终端会话生效。如果已经打开集成终端，请重启应用或开始新的聊天，以使用新设置的默认终端。

> Illustration: Windows 版 ChatGPT 桌面应用的设置，显示集成终端选项

<a name="section-6"></a>

## 适用于 Linux 的 Windows 子系统（WSL）

默认情况下，ChatGPT 桌面应用使用 Windows 原生 Codex 智能体，由智能体在 PowerShell 中运行命令。应用仍可处理存储在适用于 Linux 的 Windows 子系统 2（WSL2）中的项目，并会在需要时调用 `wsl` CLI。

要从 WSL 文件系统添加项目，请点击**添加新项目**或按 <kbd>Ctrl</kbd>+<kbd>O</kbd>，然后在文件资源管理器窗口中输入 `\\wsl$\`。接着选择您的 Linux 发行版，再选择要打开的文件夹。

如果打算继续使用 Windows 原生智能体，建议将项目存储在 Windows 文件系统中，并在 WSL 中通过 `/mnt/<drive>/...` 访问。这样比直接从 WSL 文件系统打开项目更可靠。

如果希望智能体本身在 WSL2 中运行，请打开 **[设置](codex://settings)**，将智能体从 Windows 原生切换为 WSL，然后**重启应用**。此更改在重启后才会生效。重启后，项目应仍在原来的位置。

Codex 对 WSL1 的支持持续到 `0.114` 版本。从 Codex `0.115` 开始，Linux 沙盒改用 `bubblewrap`，因此不再支持 WSL1。

> Illustration: ChatGPT 桌面应用设置中的智能体选择器，提供 Windows 原生和 WSL 两个选项

集成终端和智能体的运行环境可以分别配置。有关终端选项，请参阅[自定义开发环境](windows-app.md#customize-for-your-dev-setup)。根据工作流程，您可以让智能体在 WSL 中运行，同时在终端中使用 PowerShell，也可以让两者都使用 WSL。

<a name="section-7"></a>

## 实用开发工具

预先安装以下常用开发工具有助于 Codex 发挥最佳效果：

- **Git**：为 ChatGPT 桌面应用的审查面板提供支持，让您可以检查或撤销更改。
- **Node.js**：智能体常用的工具，有助于提高任务执行效率。
- **Python**：智能体常用的工具，有助于提高任务执行效率。
- **.NET SDK**：适用于构建原生 Windows 应用。
- **GitHub CLI**：为 ChatGPT 桌面应用中的 GitHub 专属功能提供支持。

要使用 Windows 默认包管理器 `winget` 安装这些工具，请将以下命令粘贴到[集成终端](../integrated-terminal.md)中运行，或让 Codex 代为安装：

```powershell
winget install --id Git.Git
winget install --id OpenJS.NodeJS.LTS
winget install --id Python.Python.3.14
winget install --id Microsoft.DotNet.SDK.10
winget install --id GitHub.cli
```

安装 GitHub CLI 后，运行 `gh auth login` 即可启用应用中的 GitHub 功能。

如果需要其他版本的 Python 或 .NET，请将命令中的包 ID 改为所需版本对应的 ID。

<a name="section-8"></a>

## 故障排查与常见问题

<a name="section-9"></a>

### 以提升的权限运行命令

如果需要 Codex 以提升的权限运行命令，请以管理员身份启动 ChatGPT 桌面应用。安装完成后，打开“开始”菜单，找到该应用，然后选择**以管理员身份运行**。Codex 智能体会继承应用的权限级别。

<a name="section-10"></a>

### PowerShell 执行策略阻止命令运行

如果您以前从未在 PowerShell 中使用过 Node.js 或 `npm` 等工具，Codex 智能体或集成终端可能会遇到执行策略错误。

如果 Codex 为您创建了 PowerShell 脚本，也可能出现这种情况。此时，您可能需要放宽执行策略，才能在 PowerShell 中运行这些脚本。

错误消息可能类似于以下内容：

```text
npm.ps1 cannot be loaded because running scripts is disabled on this system.
```

一种常见的解决方法是将执行策略设为 `RemoteSigned`：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned
```

更改策略前，请查阅 Microsoft 的[执行策略指南](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)，了解详细信息和其他选项。

<a name="section-11"></a>

### Windows 上的本地环境脚本

如果您的[本地环境](../environments/local-environment.md)使用 `npm` 脚本等跨平台命令，就可以让所有平台共用一个设置脚本或一组操作。

如果需要 Windows 特有的行为，请为 Windows 单独创建设置脚本或操作。

操作在集成终端所用的环境中运行。请参阅[自定义开发环境](windows-app.md#customize-for-your-dev-setup)。

本地设置脚本在智能体所用的环境中运行。如果智能体使用 WSL，脚本就在 WSL 中运行，否则就在 PowerShell 中运行。

<a name="section-12"></a>

### 与 WSL 共享配置、身份验证信息和会话

Windows 应用与 Windows 原生 Codex 使用同一个 Codex 主目录：`%USERPROFILE%\.codex`。

如果您还在 WSL 中运行 Codex CLI，CLI 默认使用 Linux 主目录，因此不会自动与 Windows 应用共享配置、缓存的身份验证信息或会话历史记录。

要共享这些数据，请选择以下一种方式：

- 将 WSL 中的 `~/.codex` 与文件系统中的 `%USERPROFILE%\.codex` 同步。
- 在 WSL 中设置 `CODEX_HOME`，使其指向 Windows 上的 Codex 主目录：

```bash
export CODEX_HOME=/mnt/c/Users/<windows-user>/.codex
```

如果希望此设置在每个 shell 会话中都生效，请将上述命令添加到 WSL 的 shell 配置文件中，例如 `~/.bashrc` 或 `~/.zshrc`。

<a name="section-13"></a>

### Git 功能不可用

如果未在 Windows 上原生安装 Git，应用的部分功能将不可用。请使用 `winget install Git.Git` 安装 Git。这条命令可在 PowerShell 或 `cmd.exe` 中运行。

<a name="section-14"></a>

### 从 `\\wsl$` 打开的项目检测不到 Git

如果希望使用 Windows 原生智能体，同时也能从 WSL 访问同一项目，目前最可靠的变通方法是将项目存储在 Windows 本机驱动器上，然后在 WSL 中通过 `/mnt/<drive>/...` 访问。

<a name="section-15"></a>

### “打开”对话框中没有列出 `Cmder`

如果已安装 `Cmder`，但它没有出现在 Codex 的“打开”对话框中，请将其添加到 Windows 的“开始”菜单：右键点击 `Cmder`，选择**固定到“开始”菜单**，然后重启 Codex 或重新启动计算机。

---

[全书目录](../../CATALOG.md) · [上一章 · 桌面版](../app.md) · [下一章 · Linux 客户端](../linux/linux-app.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/windows/windows-app)
