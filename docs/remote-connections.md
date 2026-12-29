# 远程连接

[全书目录](../CATALOG.md) · [上一章 · Git 工作树](environments/git-worktrees.md) · [下一章 · 远程开发机](environments/dev-box.md)

<details>
<summary>本章目录</summary>

- [通过工作云端和远程连接访问本地计算机](#section-22)
- [您可以远程执行哪些操作](#section-23)
- [设置移动访问前的准备工作](#section-24)
- [设置移动访问](#section-25)
- [选择要连接的设备或环境](#section-29)
- [已连接的主机提供哪些资源](#section-33)
- [在另一台设备上继续工作](#section-34)
- [连接到 SSH 主机](#section-37)
- [在主机之间移交聊天](#section-40)
- [身份验证与网络暴露](#section-41)
- [故障排查](#section-42)
- [另请参阅](#section-48)

</details>

通过远程连接，您可以访问另一台设备或计算机上正在运行的任务。在 iOS 版 ChatGPT 移动应用中，打开 Codex，即可使用已连接的 Mac 或 Windows 设备上的 ChatGPT 或 Codex 聊天。如果移动应用仍显示远程，请打开该入口。您也可以在另一台运行 ChatGPT 桌面应用的受支持设备上继续工作，或将桌面应用连接到 SSH 主机上的项目。

远程访问使用已连接主机上的项目、聊天、文件、凭据、权限、插件、计算机使用功能、浏览器配置和本地工具。

<a name="local-computer-access-and-remote-connections"></a>

<a name="通过工作云端和远程连接访问本地计算机"></a>

<a name="section-22"></a>

## 通过工作云端和远程连接访问本地计算机

要在桌面端、移动端或网页端继续工作模式下的对话，请按[跨设备继续聊天](use-chatgpt-for-work.md) 中的说明操作。工作云端可以通过已连接的计算机使用获准访问的本地资源。下文介绍如何从 Codex 连接到桌面主机，或打开 SSH 主机上的项目。

<a name="您可以远程执行哪些操作"></a>

<a name="section-23"></a>

## 您可以远程执行哪些操作

- 在主机上的项目中新建聊天，或继续现有聊天。 
- 发送后续指令、回答问题，并指导正在进行的工作。 
- 批准命令和其他操作。 
- 查看输出、差异、测试结果、终端输出和屏幕截图。 
- 在 ChatGPT 完成任务或需要您处理时收到通知。 
- 在已连接的主机和聊天之间切换。 

以下几节介绍如何使用 ChatGPT 移动应用访问桌面主机。要将 Codex 连接到 SSH 主机上的项目，请参阅[连接到 SSH 主机](remote-connections.md) 。

Codex 移动版扫描二维码即可设置新手机或管理
现有连接iOSAndroid![](images/4b957956e6558411d83f5127.webp)         

<a name="设置移动访问前的准备工作"></a>

<a name="section-24"></a>

## 设置移动访问前的准备工作

远程访问支持在 macOS 或 Windows 上运行 ChatGPT 桌面应用的主机。您可以通过 iOS 或 Android 版 ChatGPT 控制主机。如果另一台 Mac 或 Windows 设备上提供了控制其他设备选项，您也可以从该设备控制主机。功能是否可用取决于推出进度。

请确认满足以下条件：

- 您打算使用的 ChatGPT 账号和工作空间具有 Codex 访问权限。 
- iOS 或 Android 设备上已安装最新版 ChatGPT 移动应用。如果您在 iOS 上看不到 Codex，或在仍使用远程标签的应用中看不到该入口，请先更新 ChatGPT。 
- 主机上正在运行适用于 macOS 或 Windows 的最新版 ChatGPT 桌面应用。主机处于唤醒状态且已联网，桌面应用已登录同一账号和工作空间。移动访问必须从桌面应用开始设置，无法通过 Codex CLI 或 IDE 扩展程序设置。 
- 您已按账号或工作空间的要求配置多因素身份验证、SSO 或通行密钥。 

如果您通过 ChatGPT 工作空间使用 Codex，管理员可能需要先启用远程控制访问权限，您才能从手机连接主机。

<a name="设置移动访问"></a>

<a name="section-25"></a>

## 设置移动访问

在您要连接的主机上打开 ChatGPT 桌面应用，开始设置。设置流程会先为这台主机启用远程访问，然后显示一个二维码，供您用手机扫描。 扫描二维码即可将这部手机与这台主机配对。对于每部手机或每台运行受支持桌面应用的设备，都要分别与您想通过它控制的每台主机配对。

自 2026 年 6 月 8 日以来使用过的现有连接会保留配对状态。如果您自该日期以来没有使用过某个现有连接，请更新两端的应用，然后重新配对设备。

1. 在计算机上开始设置。

在主机上打开 ChatGPT 桌面应用。前往设置 > 连接 > 控制这台 Mac 或 PC，然后选择设置或添加。批准远程访问，并按提示完成验证。

1. 扫描二维码。

用手机扫描桌面应用显示的二维码。扫码后会打开 ChatGPT，您可以在其中完成移动应用与主机的连接。

1. 在 ChatGPT 中完成设置。

ChatGPT 会打开连接设置流程。确认使用的是同一 ChatGPT 账号和工作空间，然后按要求完成多因素身份验证、SSO 或通行密钥验证。设置成功后，主机会出现在 iOS 版应用的 Codex 中。如果移动应用仍显示远程标签，主机会出现在该入口中。

1. 查看主机设置。

在主机上的应用中，前往设置 > 连接，即可管理已连接的设备。您还可以选择是否让计算机保持唤醒、启用计算机使用功能或安装 Chrome 扩展程序。

<a name="section-26"></a>

### Connections

控制这台 Mac控制其他设备SSH

<a name="section-27"></a>

#### Devices that can control this Mac

![](images/770fb09081f3ded793b2b5e5.svg)Allow connectionsLoading device list

<a name="section-28"></a>

#### Other settings

![](images/dd2ee13db2911332e913b14c.svg)

Keep this Mac awake

Prevent sleep when computer is plugged in and remote access is enabled

<a name="选择要连接的设备或环境"></a>

<a name="section-29"></a>

## 选择要连接的设备或环境

先连接您平时使用 ChatGPT 的笔记本电脑或台式机。如果需要持续访问或使用不同的环境，可以添加一台持续开机的计算机或 SSH 主机。

<a name="您的笔记本电脑或台式机"></a>

<a name="section-30"></a>

### 您的笔记本电脑或台式机

连接已安装桌面应用的 Mac 或 Windows PC，即可远程访问您平时使用的项目、聊天、凭据、插件和本地配置。

如果这台计算机进入睡眠状态、网络断开或桌面应用关闭，远程访问就会中断，直到主机恢复可用。如果您用这台计算机作为主机，请保持电源连接。如果主机的连接设置提供保持唤醒的选项，请启用该选项。

使用 Mac 笔记本电脑时，接通电源并保持开盖，即可让远程访问保持可用。如果要合盖，还需连接外接显示器。选择睡眠仍会中断远程访问。

如果任务需要[计算机使用](computer-use.md) 功能，请让 Windows 主机上的会话保持解锁且可用。Windows 上的计算机使用功能在前台运行，因此最好将主机桌面留给任务，通过远程控制启动任务或查看进度。

<a name="持续开机的专用计算机"></a>

<a name="section-31"></a>

### 持续开机的专用计算机

如果您希望在长时间运行任务时随时访问 ChatGPT，可以使用一台持续开机的专用 Mac 或 Windows PC。

在这台计算机上部署项目、配置凭据，并安装 ChatGPT 或 Codex 需要使用的 MCP 服务器、技能和工具。

<a name="远程开发环境"></a>

<a name="section-32"></a>

### 远程开发环境

如果项目已经位于远程环境中，请使用 SSH 主机或托管的远程开发环境。先将运行桌面应用的主机连接到该环境。手机仍连接到同一台主机，而 ChatGPT 会在远程环境中工作，使用其中的依赖项和计算资源，并遵循该环境的安全策略。

有关 SSH 设置的详细说明，请参阅[连接到 SSH 主机](remote-connections.md) 。

如果要在持续开机的计算机或远程主机上执行浏览器或桌面任务，请在该主机上启用计算机使用功能，并安装 Chrome 扩展程序。

<a name="已连接的主机提供哪些资源"></a>

<a name="section-33"></a>

## 已连接的主机提供哪些资源

您的手机向 ChatGPT 发送提示词、审批结果和后续消息。ChatGPT 使用的运行环境由已连接的主机提供。

具体来说：

- 代码仓库文件和本地文档来自已连接的主机。 
- Shell 命令在该主机或远程环境中运行。 
- 可用的 MCP 服务器、技能、浏览器访问权限和计算机使用功能取决于主机配置。 
- 只有当主机能够访问已登录的网站和桌面应用时，您才能在远程会话中使用它们。 
- 沙盒设置、安全控制和操作审批仍适用于已连接的会话。 

安全中继层使您已授权的 ChatGPT 设备都能访问受信任的计算机，无需将这些计算机直接暴露在公共互联网上。

<a name="在另一台设备上继续工作"></a>

<a name="section-34"></a>

## 在另一台设备上继续工作

您可以在另一台已登录、运行 ChatGPT 桌面应用且支持远程控制的设备上继续工作。例如，如果笔记本电脑暂时不可用，您可以用手机在一台持续开机的主机上发起聊天，之后再打开笔记本电脑上的应用，继续同一聊天。

在支持此功能的 Mac 或 Windows 设备上，前往设置 > 连接 > 控制其他设备，添加另一台主机。一台设备可以在允许其他设备远程访问的同时控制另一台设备。

<a name="section-35"></a>

### Connections

控制这台 Mac控制其他设备SSH

<a name="section-36"></a>

#### Devices you can control from this Mac

![](images/2d2695e377c5cd9aa86bdf57.svg)

Access and control other devices from this computer

Set up

<a name="连接到-ssh-主机"></a>

<a name="section-37"></a>

## 连接到 SSH 主机

您可以在 ChatGPT 桌面应用中添加 SSH 主机上的远程项目，并在聊天中使用远程文件系统和 Shell。远程项目中的聊天会在远程主机上运行命令、读取文件并写入更改。

如果要在 AWS 上配置既没有公网 IP 地址也没有 SSH 入站规则的开发机，请按照[设置开发机](environments/dev-box.md) 中的步骤操作。

请按常规 SSH 访问的安全要求配置远程主机：使用受信任的密钥，仅向账号授予必要权限，并确保对公网开放的监听服务均要求身份验证。

1. 将主机添加到 SSH 配置中，以便 Codex 自动发现它。

````
Host devbox
  HostName devbox.example.com
  User you
  IdentityFile ~/.ssh/id_ed25519
````

Codex 从 `~/.ssh/config` 读取明确指定的主机别名，使用 OpenSSH 解析这些别名，并忽略仅通过匹配模式指定的主机条目。

1. 确认您可以从运行桌面应用的计算机通过 SSH 连接到主机。

````
ssh devbox
````

1. 在远程主机上安装 Codex 并完成身份验证。

桌面应用通过 SSH 使用远程用户的登录 Shell 启动远程 Codex App Server。请确保 `codex` 命令所在的目录已包含在远程主机上该 Shell 的 `PATH` 中。

1. 在应用中打开设置 > 连接，添加或启用 SSH 主机，然后选择一个远程项目文件夹。

<a name="section-38"></a>

### Connections

控制这台 Mac控制其他设备SSH

<a name="section-39"></a>

#### SSH connections from this Mac

Add![](images/71f11b4c7b87e85e9e16a831.svg)

devbox

SSH![](images/ace58af7688fc6de9e24cfc6.svg)![](images/71f11b4c7b87e85e9e16a831.svg)

build-server

SSH![](images/ace58af7688fc6de9e24cfc6.svg)![](images/71f11b4c7b87e85e9e16a831.svg)

remote-workstation

SSH·重启以更新 CLI 版本![](images/ab2fa2b84b5e02e99b06b500.svg)![](images/ace58af7688fc6de9e24cfc6.svg)![](images/b94fa4f0bed336d3fba6353f.svg)

<a name="在主机之间移交聊天"></a>

<a name="section-40"></a>

## 在主机之间移交聊天

通过移交，您可以在本地计算机与已连接的远程主机之间转移现有聊天及其 Git 状态。您可以先在本地开始工作，再转到远程计算机的工作树中继续，之后再将聊天移回本地。

移交聊天前，请连接目标主机，并在该主机上保存同一 Git 代码仓库对应的项目。如果项目位于代码仓库的子目录中，请在两台主机上将同一子目录保存为项目。Codex 只会列出已保存匹配项目的目标主机。

要移交聊天，请按以下步骤操作：

1. 在桌面应用中打开聊天。 
1. 在聊天底部选择当前运行位置，然后选择目标主机。要将远程聊天移回本地计算机，请选择这台计算机。 
1. 核对目标主机和分支，然后选择移交。 

Codex 会在目标主机上创建或复用工作树，转移聊天及其 Git 状态，并将聊天切换到该主机。如果聊天仍在运行，Codex 会先中断当前回复，再移交聊天。

您也可以在另一个聊天中要求 Codex 将指定名称的聊天移交给已连接的主机。Codex 无法移交发出请求的聊天，也不支持将聊天移交到 Codex 云端环境。

<a name="身份验证与网络暴露"></a>

<a name="section-41"></a>

## 身份验证与网络暴露

远程连接通过 SSH 启动和管理远程 Codex App Server。请勿将 App Server 的传输接口直接暴露在共享网络或公共网络上。

如果需要访问当前网络以外的远程计算机，请使用 VPN 或网状网络工具，避免将 App Server 直接暴露在互联网上。

<a name="故障排查"></a>

<a name="section-42"></a>

## 故障排查

<a name="手机上看不到主机"></a>

<a name="section-43"></a>

### 手机上看不到主机

请确认桌面应用正在主机上运行，已启用允许其他设备连接，且两台设备使用同一 ChatGPT 账号和工作空间。如果您自 2026 年 6 月 8 日以来没有使用过该连接，请更新两端的应用，然后重新配对设备。

<a name="重新登录后远程控制处于关闭状态"></a>

<a name="section-44"></a>

### 重新登录后远程控制处于关闭状态

退出 ChatGPT 账号会关闭远程控制，但会保留已有的设备配对。重新登录后，请开启远程控制以恢复之前的连接状态。

如果开启远程控制并选择添加后出现错误，请重启主机上的 ChatGPT 桌面应用，然后重试。

<a name="未显示审批请求"></a>

<a name="section-45"></a>

### 未显示审批请求

在 iOS 版 ChatGPT 移动应用中打开 Codex。如果移动应用仍显示远程，请打开该入口。确认手机与主机使用同一 ChatGPT 账号和工作空间，然后重新扫描二维码，或从主机重新开始设置。如果您使用 ChatGPT 工作空间，请让管理员确认是否已启用远程控制访问权限。

<a name="远程会话断开连接"></a>

<a name="section-46"></a>

### 远程会话断开连接

检查主机是否进入睡眠状态、网络是否断开，或应用是否已关闭。ChatGPT 执行任务期间，请让主机保持唤醒并联网。

<a name="因身份验证问题无法完成设置"></a>

<a name="section-47"></a>

### 因身份验证问题无法完成设置

请按设置过程中显示的提示，完成账号或工作空间的身份验证。如果您的组织要求使用 SSO、多因素身份验证或通行密钥，请先完成相应的验证流程，然后重试。如果仍无法完成设置，请让工作空间管理员确认是否已启用远程控制访问权限。

<a name="另请参阅"></a>

<a name="section-48"></a>

## 另请参阅

- [ChatGPT 桌面应用](app.md)  
- [功能](features.md)  
- [ChatGPT 桌面应用设置](reference/settings.md)  
- [计算机使用](computer-use.md)  
- [Chrome 扩展程序](chrome-extension.md)  
- [命令行选项](developer-commands--cli.md)  
- [身份验证](auth.md)

---

[全书目录](../CATALOG.md) · [上一章 · Git 工作树](environments/git-worktrees.md) · [下一章 · 远程开发机](environments/dev-box.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/remote-connections)
