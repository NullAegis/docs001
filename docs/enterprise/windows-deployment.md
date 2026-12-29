# Windows 部署

[全书目录](../../CATALOG.md) · [上一章 · 工作区模型可用性](workspace-model-availability.md) · [下一章 · 应用更新](manage-app-updates.md)

<details>
<summary>本章目录</summary>

- [部署 Windows 应用](#section-39)
- [在 Windows 上部署 Codex CLI](#section-47)
- [管理更新](#section-57)
- [卸载和本地数据](#section-60)
- [故障排查](#section-61)
- [相关资源](#section-63)

</details>

您可以在受管理的 Windows 设备上部署 Windows 桌面应用、Codex CLI，或同时部署两者。员工需要从桌面访问时，选择桌面应用；需要从终端访问时，选择 CLI。

桌面应用和独立版 CLI 使用不同的安装上下文。部署 CLI 之前，请先选择并验证用于运行安装程序的账户。

| 您的目标 | 从这里开始 |
| --- | --- |
| 分发桌面应用 | [部署 Windows 应用](windows-deployment.md) |
| 让员工通过独立版 CLI 从终端访问 | [在 Windows 上部署 Codex CLI](windows-deployment.md) |
| 在 Windows 上应用 Codex 配置要求 | [配置受管理的要求](windows-deployment.md) |
| 为在 Windows 上执行命令做好准备 | [配置 Windows 沙盒](windows-deployment.md) |

<a name="部署-windows-应用"></a>

<a name="section-39"></a>

## 部署 Windows 应用

根据您使用的管理工具以及设备能否访问 Microsoft 的分发服务，选择部署方式。

部署前，请按照[受管理的配置](managed-configuration.md) 中的说明配置适用的控制措施。要让 Codex 能在桌面应用中执行命令，请按照 [Windows 沙盒设置](../windows/windows-sandbox.md) 中的说明检查设备兼容性，并按需完成旧版沙盒的设置。

下方的 MSIX 链接会下载各架构的最新版本，无法用于下载历史版本。请审核下载的包，并将获批的包保存在部署系统中。请按照[管理应用更新](manage-app-updates.md) 中的说明，协调应用内置更新程序与 Microsoft Store、Intune 及其他部署工具的更新。

<a name="windows-deployment-label"></a>

 部署方式         

安装包来源

<a name="windows-intune-source-label"></a>

 Intune 安装包来源   Microsoft Store（推荐）离线 MSIX

<a name="select-trigger-_r67R_0_"></a>

<a name="_r67R_5H1_"></a>

Intune 安装包来源

<a name="_r67R_5_"></a>

Microsoft Store（推荐）      

<a name="通过-microsoft-store-部署"></a>

<a name="section-40"></a>

### 通过 Microsoft Store 部署

使用 Intune 的 Microsoft Store 集成功能安装和更新应用。

1. 在 Intune 管理中心，依次选择应用 > 所有应用 > 创建。选择 Microsoft Store 应用（新）。

1. 搜索 ChatGPT，确认发布者为 OpenAI，或输入 Microsoft Store 产品 ID `9PLM9XGG6VKS`。选择该应用并检查安装设置。

1. 在应用信息页，将安装行为设为系统。

1. 在必需下添加目标组，让 Intune 自动安装应用，然后选择创建。

如果希望员工自行决定是否通过公司门户安装，请改用可用于已注册设备。

设备需要能够访问 Microsoft [网络要求](https://learn.microsoft.com/en-us/intune/fundamentals/endpoints#microsoft-store) 中列出的 Microsoft Store 和 Windows 更新端点。如果这些端点被阻止，请选择离线 MSIX。

有关安装上下文、网络要求和部署监视的详细信息，请参阅 Microsoft 的 [Intune 商店应用指南](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-microsoft-store) 。

<a name="使用-intune-部署离线包"></a>

<a name="section-41"></a>

### 使用 Intune 部署离线包

如果设备无法使用 Microsoft 的分发服务，或者您需要分发组织已审核的包，请使用下载的 MSIX。这些链接会下载最新版本。如需重复部署，请使用部署系统中保存的已批准安装包。要自动安装，请选择必需。

即使阻止用户访问 Microsoft Store 应用，Intune 仍可通过 Microsoft Store 集成功能部署应用。您仍可选择 Microsoft Store（推荐）。

分配方式

<a name="windows-intune-assignment-label"></a>

 Intune 分配方式   必需（推荐）可在公司门户中安装

<a name="select-trigger-_r65R_0_"></a>

<a name="_r65R_5H1_"></a>

Intune 分配方式

<a name="_r65R_5_"></a>

必需（推荐）       

1. 根据设备架构下载 [x64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-x64.msix)  或 [Arm64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-arm64.msix) 。

1. 在 Intune 管理中心，依次选择应用 > 所有应用 > 创建。选择业务线应用，上传 MSIX，然后检查包信息。

1. 在分配页的必需下添加目标设备组。

1. 在该分配的安装上下文列中，选择用户上下文，将其改为设备上下文并保存。

1. 检查设置并创建应用。在设备安装状态中确认安装成功，然后让员工照常启动 ChatGPT。

如果应用未出现，请让用户注销后重新登录。

有关详细信息，请参阅 Microsoft 的[业务线应用部署指南](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-lob-windows) 。

要让用户通过公司门户安装，请将离线包部署为 Windows 应用（Win32），并将分配方式设为可用于已注册设备：

1. 下载 [x64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-x64.msix)  或 [Arm64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-arm64.msix) ，并下载[离线许可证](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-License.xml) 。将包重命名为 `ChatGPT.msix`，并将两个文件保存在同一文件夹中。

1. 将以下脚本保存为 `Install-ChatGPT.ps1`，与下载的文件放在同一文件夹中：

````
#Requires -RunAsAdministrator
$ErrorActionPreference = 'Stop'

Add-AppxProvisionedPackage -Online `
  -PackagePath "$PSScriptRoot\ChatGPT.msix" `
  -LicensePath "$PSScriptRoot\ChatGPT-License.xml" `
  -Regions all
````

1. 将以下脚本保存为 `Uninstall-ChatGPT.ps1`，与 MSIX、许可证和安装脚本放在同一文件夹中。将 Intune 配置为在卸载应用时以系统上下文运行此脚本。脚本会移除预配的包，并取消该应用在设备上所有用户账户下的注册：

如果您选择[在卸载时移除本地数据](windows-deployment.md) ，请在运行此脚本前备份您希望保留的数据。

````
#Requires -RunAsAdministrator
$ErrorActionPreference = 'Stop'

Get-AppxProvisionedPackage -Online |
  Where-Object DisplayName -eq 'OpenAI.Codex' |
  Remove-AppxProvisionedPackage -Online -AllUsers

Get-AppxPackage -AllUsers -Name 'OpenAI.Codex' |
  Remove-AppxPackage -AllUsers
````

两个脚本都应遵循您组织的 PowerShell 脚本签名策略。

1. 按照 Microsoft 的 [Win32 应用部署流程](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-win32) ，将 MSIX、许可证、`Install-ChatGPT.ps1` 和 `Uninstall-ChatGPT.ps1` 一起打包。在 Intune 中添加 Windows 应用（Win32），将安装行为设为系统，并将目标架构设为该包对应的架构。配置下方的 64 位安装和卸载命令，然后将应用分配为可用于已注册设备。

Win32 安装、卸载和检测设置

将安装命令设为：

````
%SystemRoot%\Sysnative\WindowsPowerShell\v1.0\powershell.exe -NoProfile -File .\Install-ChatGPT.ps1
````

如果设备上的 Windows 安装在 `C:\Windows`，请将卸载命令设为：

````
C:\Windows\Sysnative\WindowsPowerShell\v1.0\powershell.exe -NoProfile -File .\Uninstall-ChatGPT.ps1
````

如果 Windows 安装在其他目录，请使用实际目录。显式指定此路径可让 Intune 在 32 位命令上下文中调用 64 位 Windows PowerShell。请勿在卸载命令字段中用 `%SystemRoot%` 替代实际目录，因为 Intune 不会在此字段中展开环境变量。如果需要展开变量，请按照 [Microsoft 的程序设置说明](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-win32#step-2-program) 将包装脚本纳入安装包。

在 64 位 PowerShell 中运行以下自定义检测脚本。如果设备上已预配该应用，脚本会报告成功。如需检测某个已批准的版本，还应将包的 `Version` 与该版本进行比较。

````
$package = Get-AppxProvisionedPackage -Online -ErrorAction Stop |
  Where-Object DisplayName -eq 'OpenAI.Codex'

if ($package) {
  Write-Output $package.PackageName
  exit 0
}
exit 1
````

Windows 会在用户登录时注册预配的包。如果应用未出现，请让用户注销后重新登录。

<a name="使用-microsoft-configuration-managersccm部署"></a>

<a name="section-42"></a>

### 使用 Microsoft Configuration Manager（SCCM）部署

通过 Configuration Manager 和软件中心部署下载的 MSIX。

1. 根据设备架构下载 [x64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-x64.msix)  或 [Arm64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-arm64.msix) 。将包放在 Configuration Manager 可以访问的网络共享位置。

1. 依次选择软件库 > 应用程序管理 > 应用程序 > 创建应用程序。选择 Windows 应用包并输入 MSIX 路径。检查检测到的包信息，并启用为设备上的所有用户预配此应用程序。

1. 将内容分发到分发点，并部署到设备集合。选择必需可自动安装；选择可用则允许用户从软件中心安装。

部署类型请选择 Windows 应用包，不要选择商店链接。有关包要求及如何为所有用户预配应用，请参阅 Microsoft 的 [Configuration Manager 指南](https://learn.microsoft.com/en-us/intune/configmgr/apps/get-started/creating-windows-applications) 。

如果部署流程需要许可证，请在下载安装包时一并下载[离线许可证](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-License.xml) 。

<a name="使用-configuration-manager-移除预配的应用"></a>

<a name="section-43"></a>

#### 使用 Configuration Manager 移除预配的应用

如果用户已经登录过预配了该应用的设备，请创建以下两个卸载部署：

1. 将第一个卸载部署分配给包含受影响设备的设备集合。

1. 将第二个卸载部署分配给用户集合，其中应包含已经登录过这些设备的用户。

从设备中移除预配的应用不会为现有用户卸载该应用。请分别验证设备和这些用户账户上的应用均已移除。请参阅 Microsoft 的[预配应用移除指南](https://learn.microsoft.com/en-us/intune/configmgr/apps/get-started/creating-windows-applications#provision-windows-app-packages-for-all-users-on-a-device) 。

安装包来源

<a name="windows-user-source-label"></a>

 用户自行安装时的安装包来源   Web 安装程序（推荐）离线 MSIX

<a name="select-trigger-_r63R_0_"></a>

<a name="_r63R_5H1_"></a>

用户自行安装时的安装包来源

<a name="_r63R_5_"></a>

Web 安装程序（推荐）      

<a name="让用户自行安装应用"></a>

<a name="section-44"></a>

### 让用户自行安装应用

如果用户可以自行安装应用，或可以获得管理员协助，请使用此方式。

1. 引导用户下载 [ChatGPT Windows 安装程序](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi) 。

1. 运行安装程序，并按 Windows 安装提示操作。安装必须获得管理员批准。

1. 打开 ChatGPT 并使用工作账户登录。

用户也可以从命令行安装：

````
winget install --id 9PLM9XGG6VKS -s msstore
````

安装程序提供自动更新。安装或更新期间可能会显示 Microsoft Store 组件，但用户无需浏览商店。

<a name="从离线包安装"></a>

<a name="section-45"></a>

### 从离线包安装

在已联网的计算机上下载文件，然后将其复制到目标设备。安装必须由管理员执行。

1. 下载 [x64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-x64.msix)  或 [Arm64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-arm64.msix) ，并下载[离线许可证](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-License.xml) 。将包重命名为 `ChatGPT.msix`，并将两个文件保存在同一文件夹中。

1. 在该文件夹中以管理员身份打开 Windows PowerShell，然后运行：

````
Add-AppxProvisionedPackage -Online `
  -PackagePath .\ChatGPT.msix `
  -LicensePath .\ChatGPT-License.xml `
  -Regions all
````

1. 如果应用未出现，请注销后重新登录，然后打开 ChatGPT 并使用工作账户登录。

下载链接提供各架构最新的商店签名包。离线安装后，使用 ChatGPT 仍需联网。桌面应用不提供独立 MSI 包或商店以外的 EXE 包。

<a name="使用其他管理工具部署"></a>

<a name="section-46"></a>

### 使用其他管理工具部署

按照您所用管理工具的 MSIX 部署流程操作。

1. 根据设备架构下载 [x64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-x64.msix)  或 [Arm64 MSIX](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-arm64.msix) 。

1. 将 MSIX 添加到部署工具中。将安装配置为在设备级别执行，并使用本地系统或管理员权限。

1. 为试点设备组分配自动安装。扩大部署范围前，请确认员工能使用日常登录的 Windows 账户打开 ChatGPT。

如果应用未出现，请让用户注销后重新登录。

使用 PowerShell 脚本安装

如果您的工具需要安装命令，请在下载 MSIX 时一并下载[离线许可证](https://persistent.oaistatic.com/codex-app-prod/ChatGPT-License.xml) 。将包重命名为 `ChatGPT.msix`，并将以下脚本保存为同一文件夹中的 `Install-ChatGPT.ps1`：

````
#Requires -RunAsAdministrator
$ErrorActionPreference = 'Stop'

Add-AppxProvisionedPackage -Online `
  -PackagePath "$PSScriptRoot\ChatGPT.msix" `
  -LicensePath "$PSScriptRoot\ChatGPT-License.xml" `
  -Regions all
````

将脚本和这两个文件一起打包。将管理工具配置为以本地系统或管理员身份，通过 64 位 Windows PowerShell 运行脚本。

<a name="在-windows-上部署-codex-cli"></a>

<a name="section-47"></a>

## 在 Windows 上部署 Codex CLI

准备 CLI 安装包，应用设备策略，并使用员工账户验证能否从终端访问 CLI。

<a name="准备工作"></a>

<a name="section-48"></a>

### 准备工作

- 确定目标 Windows 设备、使用这些设备的用户以及设备的处理器架构，然后选择安装方式。确认用户有权访问 Codex，并能完成您组织的登录流程。

- 如果使用 Intune，请确保您拥有应用管理权限，准备好符合 [Microsoft Win32 打包先决条件](https://learn.microsoft.com/en-us/intune/app-management/deployment/create-win32-package) 的已注册设备，以及支持无人参与安装的包。

- 明确由谁负责更新和移除 CLI。如果使用 npm，还需考虑受管理的 Node.js/npm 安装及其全局包位置。

<a name="选择安装方式"></a>

<a name="section-49"></a>

### 选择安装方式

选择安装方式，并明确要部署的 CLI 版本。查看 [GitHub 上的 CLI 发布版本](https://github.com/openai/codex/releases) ，然后将示例中的 `<approved-version>` 替换为已批准的版本号，格式为 `x.y.z`。安装包和检测规则应使用同一版本号。

如果未指定版本，独立安装程序默认使用 `latest`。请显式设置 `-Release`，将部署固定到指定版本。请参阅[安装程序的版本参数](https://github.com/openai/codex/blob/092d3acd6bec3e3a14bdc7e7a2810ab628ab759d/scripts/install/install.ps1#L1-L14) 。有关常规安装说明，请参阅 [CLI 安装](../codex/cli.md) 。

独立 PowerShell 安装程序。 打开新的 PowerShell 窗口，下载安装程序，并在运行时传入已批准的版本号：

````
$CodexRelease = '<approved-version>'
Invoke-WebRequest -UseBasicParsing -Uri 'https://chatgpt.com/codex/install.ps1' -OutFile '.\codex-install.ps1'
powershell -ExecutionPolicy Bypass -File .\codex-install.ps1 -Release $CodexRelease
````

npm。 如果设备上的 Node.js 和 npm 已纳入管理，请显式指定已批准的包版本：

````
$CodexRelease = '<approved-version>'
npm install -g "@openai/codex@$CodexRelease"
````

对于受管理的分发，请将已审核的安装程序或软件包纳入 IT 团队维护的部署包，并在其中指定选定的版本。请明确安装上下文、检测方式、移除方式和更新行为。指定版本不会改变安装程序默认使用当前用户配置文件的行为，也不能代替完整的无人参与部署脚本。

<a name="设置安装上下文"></a>

<a name="section-50"></a>

### 设置安装上下文

[独立安装程序](https://chatgpt.com/codex/install.ps1) 默认将运行时文件放在当前用户的配置文件中，将命令目录设为 `%LOCALAPPDATA%\Programs\OpenAI\Codex\bin`，并将该目录添加到用户 PATH。

以 SYSTEM 身份直接运行未经修改的安装程序时，安装程序会使用 SYSTEM 账户的配置文件和环境。在 Intune 中选择系统并不会为所有用户安装 CLI。

| 部署方式 | 验证内容 |
| --- | --- |
| 为已登录的员工安装 | 在该用户的上下文中执行安装和检测。打开新终端，确认员工能找到并运行 `codex`。 |
| 构建设备级安装包 | 明确并验证设备级安装目录布局、运行时文件、权限、命令如何通过 PATH 访问，以及检测和移除方式。默认安装程序不提供此方案。 |
| 使用 npm | 确认运行 npm 的账户所用的全局包前缀和命令位置。“全局”不一定涵盖所有 Windows 用户。 |

请分别处理用户安装、设备策略分发和需要管理员批准的沙盒设置。如果某项操作需要使用员工的配置文件，请以该员工的身份执行，不要使用 SYSTEM。

独立版的运行时文件应保存在一起。仅复制 `codex.exe` 无法组成完整的独立安装包。

<a name="通过-intune-打包和分配-cli"></a>

<a name="section-51"></a>

### 通过 Intune 打包和分配 CLI

准备并验证由 IT 团队维护的 Win32 包，其中应包含与所选安装上下文匹配的无人参与安装程序、卸载程序和检测逻辑。

1. 准备一个源文件夹，放入已批准的安装文件和无人参与安装脚本。在脚本中指定已批准的 CLI 版本，避免让脚本自动解析 `latest`。将 Microsoft 打包工具和输出文件夹放在源文件夹之外。

1. 使用 Microsoft Win32 内容准备工具生成 `.intunewin` 文件。以下示例假设已审核的安装脚本名为 `Install-Codex.ps1`：

````
IntuneWinAppUtil.exe -c C:\Packages\Codex\Source -s Install-Codex.ps1 -o C:\Packages\Codex\Output -q
````

该工具会将源文件夹中的内容打包。请参阅[创建 Win32 应用包](https://learn.microsoft.com/en-us/intune/app-management/deployment/create-win32-package) 。

1. 在 Intune 中创建 Windows 应用（Win32），并上传安装包。

1. 根据安装包设置安装和卸载命令，将安装行为设为用户或系统，并配置相应的要求和检测规则。

1. 将应用分配为必需或可用于已注册设备。

Intune 要求安装过程无需用户参与。自定义检测脚本必须以退出代码 `0` 结束，并向标准输出写入内容。如果向标准错误输出写入内容，检测就会失败。请参阅[添加和分配 Win32 应用](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-win32) 。

即使管理代理报告的退出代码表示成功，也请使用员工账户验证 CLI。

对于 Configuration Manager（SCCM），请在应用程序部署流程中使用已审核的 CLI 安装方案，并使用 CLI 专用的安装程序和检测规则。桌面应用的 MSIX 设置仅适用于桌面应用。

<a name="配置受管理的要求"></a>

<a name="section-52"></a>

### 配置受管理的要求

默认情况下，请将管理员强制执行的 Windows 配置要求部署到以下位置：

````
%ProgramData%\OpenAI\Codex\requirements.toml
````

如需更改默认位置，请将 `RequirementsPath` 字符串值设为配置要求文件的绝对路径。该值位于注册表项 `HKLM\SOFTWARE\Policies\OpenAI\Codex` 下。

通过终端设备管理工具分发此文件。授予目标用户读取权限，并防止普通用户修改由管理员维护的策略。

配置要求限定可用的设置值，配置默认值则提供初始值。请同时检查本地文件和适用的云端策略，以确定实际生效的配置。

根据需要为权限、审批、网络访问和沙盒行为设置要求。有关支持的字段及其优先级，请参阅[受管理的配置](managed-configuration.md) 。

部署后，以员工身份启动 Codex，使用 `/status` 和 `/debug-config` 确认实际生效的策略。安装 CLI 或分发配置要求都不会授予工作空间访问权限。

<a name="配置-windows-沙盒"></a>

<a name="section-53"></a>

### 配置 Windows 沙盒

选择 Windows 沙盒前，请检查设备兼容性。[Windows 沙盒指南](../windows/windows-sandbox.md) 介绍了 Microsoft 执行容器（MXC）和旧版沙盒实现。

<a name="在兼容设备上优先使用-mxc"></a>

<a name="section-54"></a>

#### 在兼容设备上优先使用 MXC

如果使用独立版 CLI，请在 `config.toml` 中启用优先使用 MXC 的设置：

````
[features]
prefer_mxc = true
````

您也可以通过 `requirements.toml` 强制执行此功能设置。启用此设置后，如果 MXC 不可用，仍可回退到旧版沙盒。启用前，请查看 Windows 沙盒指南中的设备要求。

对于 CLI 0.162.0 或更高版本，请从项目目录运行以下兼容性检查：

````
codex -c windows.sandbox=mxc sandbox --include-managed-config --permission-profile :workspace -- cmd.exe /d /c echo MXC_OK
$LASTEXITCODE
````

预期输出为 `MXC_OK`，退出代码为 `0`。此检查验证的是显式指定 MXC 的命令，还需检查员工日常使用的会话配置。

推广部署前，请将沙盒指南中列出的网络限制与您组织管理的网络策略进行对照。

<a name="准备旧版沙盒回退方案"></a>

<a name="section-55"></a>

#### 准备旧版沙盒回退方案

如果 MXC 不可用或已禁用，请优先回退到旧版 `elevated` 实现。其设置需要管理员批准，但沙盒中的命令会在没有管理员权限的情况下运行。

请按照[由 IT 团队执行的设置步骤](../windows/windows-sandbox.md) ，为员工账户及其 Codex 主目录完成设置。在已提升至所需权限的进程中运行以下示例：

````
codex sandbox setup --elevated --user 'DOMAIN\alice' --codex-home 'C:\Users\alice\.codex'
````

将示例中的用户身份和路径替换为目标用户的实际值。执行需要提升权限的设置时，请使用管理员信任的 CLI 安装版本。

如果只允许使用需要提升权限进行设置的旧版沙盒实现，请将以下设置添加到 `%ProgramData%\OpenAI\Codex\requirements.toml`，不要添加到 `config.toml`。请参阅[配置旧版沙盒回退方案](../windows/windows-sandbox.md) ：

````
[windows]
allowed_sandbox_implementations = ["elevated"]
````

此设置限制旧版沙盒的回退选项，不会阻止使用 MXC。在允许 `unelevated` 之前，请评估其限制：该实现的网络隔离较弱，且不支持按路径禁止读取。

<a name="验证-cli-部署"></a>

<a name="section-56"></a>

### 验证 CLI 部署

使用目标员工账户，以非管理员身份打开新的 PowerShell 窗口：

````
Get-Command codex
codex --version
codex
````

确认命令找到的可执行文件位于预期的安装位置，然后完成已批准的登录流程。在指定的测试项目中运行一个小任务，并检查当前生效的配置。

| 检查项 | 操作和预期结果 |
| --- | --- |
| 安装上下文 | 确认目标员工使用自己的账户可以找到 CLI，重新登录后也能找到。 |
| 管理工具检测 | 确认工具能检测到已安装 CLI 的设备，并且不会将未安装或已移除 CLI 的设备判定为已安装。 |
| 受管理的要求 | 确认会话中显示的生效策略符合预期。 |
| Windows 沙盒 | 验证 MXC 可在兼容设备上运行，并确认需要回退的设备已预配获批的旧版沙盒。 |
| 更新 | 确认部署后员工能运行已批准的新版本。 |
| 移除 | 确认卸载时会移除该包安装的内容及其 PATH 条目，并保留无关的用户配置和项目数据。 |

<a name="管理更新"></a>

<a name="section-57"></a>

## 管理更新

<a name="桌面应用"></a>

<a name="section-58"></a>

### 桌面应用

默认情况下，应用会检查更新，通过离线包安装后也会如此。要启用自动更新，请允许设备访问 `persistent.oaistatic.com`。如果禁用自动更新，请通过管理工具部署新版安装包。

请按照[管理应用更新](manage-app-updates.md) 中的说明协调所有更新来源。禁用内置更新程序不会阻止 Microsoft Store、Intune 或其他管理工具更新应用，也不会提供由 OpenAI 管理的版本锁定功能或独立发布渠道。请通过部署系统确认已安装的版本。

<a name="codex-cli"></a>

<a name="section-59"></a>

### Codex CLI

每次更新 CLI 时，请选择已批准的新版本，更新部署包中显式指定的 `-Release` 值或 npm 包版本，并更新相应的检测规则。按现有的软件包部署流程进行部署，然后验证已安装的版本、账户上下文和检测行为。请勿将受管理的包改回使用未指定版本的安装命令。请参阅 [CLI 发布版本](https://github.com/openai/codex/releases) 、[CLI 安装和更新](../codex/cli.md) 以及 [npm 版本选择](https://docs.npmjs.com/cli/v11/using-npm/package-spec) 。

<a name="卸载和本地数据"></a>

<a name="section-60"></a>

## 卸载和本地数据

通过 Windows 设置或 Intune、SCCM 等管理工具卸载桌面应用。卸载期间会自动执行清理。

默认情况下，本地编程聊天和设置会保留在用户的 [`CODEX_HOME`](../config-file/config-advanced.md)  中。

如果希望卸载时一并移除 `CODEX_HOME`，请在卸载前将以下设置添加到该文件夹中的 `config.toml`：

````
[desktop]
uninstall_codex_home = true
````

<a name="故障排查"></a>

<a name="section-61"></a>

## 故障排查

安装时提示用户输入管理员凭据

用户自行安装应用时，必须获得管理员批准。

如果使用 Intune 通过 Microsoft Store 部署：

1. 在 Intune 管理中心，依次选择应用 > 所有应用，然后选择 ChatGPT。

1. 检查安装行为，该设置位于应用的属性中。如果当前值为用户，请将应用重新添加为 Microsoft Store 应用（新），并选择系统作为应用信息页上的安装行为。

1. 在必需或可用于已注册设备下，将应用分配给目标组。如果添加了新应用，请从原应用中移除该组的分配。

1. 将受影响的设备与 Intune 同步，然后检查设备安装状态。如果分配方式为可用，请在公司门户中重试安装。

如果应用已经安装，再以系统安装行为部署可能会导致 Intune 报告 `0x87D1041C`。这种情况下安装仍会成功。请在受影响的设备上验证应用。

安装失败并返回错误 `0x80073D28`

当 Windows 因缺少管理员权限而无法安装包中的服务时，会返回 `0x80073D28`（`ERROR_PACKAGED_SERVICE_REQUIRES_ADMIN_PRIVILEGES`）。请以管理员身份运行安装程序，或将部署工具配置为在设备或系统上下文中安装。

对于现有的 SCCM 部署：

1. 打开应用程序的属性 > 部署类型。 
1. 编辑 Windows 应用包部署类型，并打开用户体验。 
1. 启用为设备上的所有用户预配此应用程序并保存。 
1. 刷新客户端的计算机策略，然后在软件中心重试安装。 

有关预配设置的详细信息，请参阅 Microsoft 的[应用程序部署设置](https://learn.microsoft.com/en-us/intune/configmgr/apps/deploy-use/create-applications#automatically-detect-application-information) 。

<a name="codex-cli-安装和配置"></a>

<a name="section-62"></a>

### Codex CLI 安装和配置

| 现象 | 检查内容 |
| --- | --- |
| Intune 报告成功，但员工无法运行 Codex | 检查用于安装的账户、运行时文件的位置，以及更新的是哪个账户的 PATH。以 SYSTEM 身份运行未经修改的安装程序不会将 CLI 安装到员工的配置文件中。 |
| 安装后无法识别 `codex` | 打开新终端。检查目标账户的命令目录和 PATH。 |
| 启动的 Codex 版本不正确 | 使用 `Get-Command codex` 检查命令实际指向的位置，确认是否存在其他独立安装或 npm 安装的 CLI。 |
| MXC 兼容性检查失败 | 对照 Windows 沙盒指南检查设备能力、CLI 版本和受管理的策略。必要时预配已批准的旧版沙盒回退方案。 |
| 设置旧版沙盒时请求管理员审批 | 由 IT 团队为员工的账户及其 Codex 主目录完成设置。 |
| 受管理的设置与本地要求文件不一致 | 使用 `/status` 和 `/debug-config` 检查实际生效的设置、策略优先级和支持的字段。 |

<a name="相关资源"></a>

<a name="section-63"></a>

## 相关资源

- [CLI 安装](../codex/cli.md) 

- [受管理的配置](managed-configuration.md) 

- [Windows 沙盒设置](../windows/windows-sandbox.md) 

- [适用于 Windows 的 ChatGPT 桌面应用](../windows/windows-app.md) 

- 参阅 [Microsoft Win32 打包指南](https://learn.microsoft.com/en-us/intune/app-management/deployment/create-win32-package) 

- 参阅 [Microsoft Win32 部署设置](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-win32)

---

[全书目录](../../CATALOG.md) · [上一章 · 工作区模型可用性](workspace-model-availability.md) · [下一章 · 应用更新](manage-app-updates.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/windows-deployment)
