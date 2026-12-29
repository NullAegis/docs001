# 浏览器扩展

[全书目录](../CATALOG.md) · [上一章 · 移动端 Codex](mobile.md) · [下一章 · 命令与快捷键](reference/commands.md)

<details>
<summary>本章目录</summary>

- [在浏览器中使用侧边栏聊天](#section-16)
- [在聊天中引用标签页和选中的文本](#section-24)
- [设置浏览器](#section-26)
- [从 ChatGPT 启动浏览器任务](#section-29)
- [控制网站访问权限](#section-30)
- [数据与安全](#section-34)
- [故障排查](#section-38)

</details>

使用 ChatGPT 浏览器扩展程序，您可以通过 ChatGPT 桌面应用在 Google Chrome、Microsoft Edge、Brave、Opera 或 Vivaldi 中处理任务。ChatGPT 可以在您已登录的网站（如 LinkedIn、Salesforce、Gmail 或内部工具）上读取内容或执行操作。

这五款浏览器都支持在桌面应用中提及标签页和控制浏览器。Chrome、Edge、Brave 和 Vivaldi 还支持侧边栏聊天。Opera 不支持侧边栏聊天，请在桌面应用中启动 Opera 任务。

设置其他浏览器前，请先更新 ChatGPT 桌面应用。可用的浏览器可能因功能推出进度和您的工作空间设置而异。

如果您希望 ChatGPT 控制其内置浏览器，请使用 `@Browser`。[内置浏览器](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app) 支持登录。您可以在 ChatGPT 内完成浏览任务，无需使用平时的浏览器个人资料。

ChatGPT 也可以根据任务需要切换工具：有专用集成时使用插件，需要访问您已登录的网页以获取上下文时使用您的浏览器，访问 localhost 时使用内置浏览器。

请将网页内容视为不可信的上下文，并在允许 ChatGPT 继续操作前检查网站。  

<a name="在浏览器中使用侧边栏聊天"></a>

<a name="section-16"></a>

## 在浏览器中使用侧边栏聊天

Chrome、Edge、Brave 和 Vivaldi 均支持侧边栏聊天。

您可以在当前网页旁打开 ChatGPT，就网页内容提问，也可以让 ChatGPT 结合网页上下文、本地文件和已连接的应用继续处理任务。任务需要时，ChatGPT 可以使用已打开的标签页中的上下文。

1. 打开您要处理的网页。 
1. 从浏览器工具栏或扩展程序菜单中选择 ChatGPT。在 macOS 上，您也可以按 Cmd+Shift+ . 。 
1. 就网页内容提问，或向 ChatGPT 分配任务。 

聊天面板会留在您打开它的标签页中。您可以在 ChatGPT 应用中打开从侧边栏发起的聊天，也可以在侧边栏中打开最近的 ChatGPT 聊天，从任一处继续处理任务。

Launch dashboarddashboard.example.com![](images/ae09c78d18d60d45abe5c270.svg)Work

<a name="section-17"></a>

### 注册数

1,600

<a name="section-18"></a>

### 周激活率

56%

<a name="section-19"></a>

### 获客渠道占比

100%W1W2W3W4W5W6

<a name="section-20"></a>

### 功能采用情况

48%InviteCreateUploadConnect

<a name="section-21"></a>

### 不同规模团队的激活情况

56%12–56–2021–50

<a name="section-22"></a>

### 新用户引导漏斗

已完成Sign upVerifySetupDone

<a name="section-23"></a>

### 各用户群组的留存情况

第 90 天

![](images/ae09c78d18d60d45abe5c270.svg)ChatGPT

How did signups and activation change this week?

Worked for 2s

This week improved on both:

Signups rose from 1,510 to 1,610, up 6.6% week over week.

Activation increased from 54% to 56%, helped by stronger setup completion across growing teams.

Ask for follow-up changes

Approve for me  

<a name="在聊天中引用标签页和选中的文本"></a>

<a name="section-24"></a>

## 在聊天中引用标签页和选中的文本

如果您希望 ChatGPT 将某个网页用作上下文，请在桌面应用中提及该网页所在的标签页。在支持侧边栏聊天的浏览器中，您也可以在侧边栏中提及已打开的标签页，或在网页上选中文本并将其添加到聊天中。这样，您就能针对某段文字提问，无需复制整个网页。

在支持侧边栏聊天的浏览器中，您也可以右键点击网页并选择询问 ChatGPT。侧边栏聊天随即打开，并带入相关网页上下文，方便您在浏览器中继续处理该请求。

<a name="就-youtube-视频提问"></a>

<a name="section-25"></a>

### 就 YouTube 视频提问

在支持侧边栏聊天的浏览器中打开 YouTube 视频，然后在侧边栏中就视频提问。如果视频有字幕，ChatGPT 可以使用带时间戳的字幕文本来解释或总结视频内容，也可以回答有关视频内容的问题。

请将网页内容、选中的文本和视频字幕文本视为不可信的上下文。在要求 ChatGPT 使用这些信息或据此执行操作前，请检查网页和所有权限请求。

<a name="设置浏览器"></a>

<a name="section-26"></a>

## 设置浏览器

在计算机上安装浏览器，然后在 ChatGPT 桌面应用中打开设置 > 计算机使用。如果主列表中没有您的浏览器，请展开更多浏览器。

1. 选择您的浏览器，并按提示安装所需的插件。 
1. 选择浏览器旁的安装，打开 ChatGPT 扩展程序在该浏览器扩展程序商店中的页面。安装扩展程序，并仔细查看浏览器显示的权限提示。 
1. 返回计算机使用，确认浏览器旁显示管理。 
1. 在 ChatGPT 或 Codex 中发起一个有权访问您计算机的聊天，通过 `@` 提及选择您的浏览器。请使用已安装该扩展程序的浏览器个人资料。 

您可以使用计算机使用中的浏览器开关，控制该浏览器是否出现在 `@` 提及菜单中。如需更改网站权限，请选择管理。

<a name="section-27"></a>

### 计算机使用

管理 ChatGPT 使用您计算机上其他应用的方式

<a name="section-28"></a>

#### 控制

![](images/bf323eb32c20b985e31edce1.png)Google ChromeConnected to browser extension for additional controlManage

<a name="从-chatgpt-启动浏览器任务"></a>

<a name="section-29"></a>

## 从 ChatGPT 启动浏览器任务

完成设置后，在 ChatGPT 或 Codex 中新建一个有权访问您计算机的聊天。要指定 ChatGPT 使用的浏览器，请选择 Chrome、Edge、Brave Browser、Opera 或 Vivaldi。这些选项都在 `@` 提及菜单中。例如：

````
@Edge 打开 Salesforce，根据这些通话记录更新客户信息。
````

您也可以提及已打开的标签页，让 ChatGPT 使用其中的网页内容作为上下文。Opera 虽然没有侧边栏聊天，但支持从桌面应用执行这些操作。

<a name="控制网站访问权限"></a>

<a name="section-30"></a>

## 控制网站访问权限

默认情况下，ChatGPT 在首次与某个网站交互前会先询问您。ChatGPT 会根据网站的主机名（例如 `example.com`）发出权限请求。

当 ChatGPT 请求使用某个网站时，您可以根据任务需要和您能接受的风险选择相应选项：

- 允许一次：允许 ChatGPT 使用该网站一次。 
- 允许在此站点使用：ChatGPT 再次使用该网站时无需询问。 
- 允许在所有站点使用：ChatGPT 使用任何网站时均无需询问。 
- 拒绝：阻止 ChatGPT 使用该网站。 

<a name="管理允许和屏蔽的网站"></a>

<a name="section-31"></a>

### 管理允许和屏蔽的网站

在 ChatGPT 桌面应用中，打开设置 > 计算机使用，然后选择浏览器旁的管理，即可管理域名的允许列表和屏蔽列表。对于允许列表中的域名，ChatGPT 无需再次询问即可使用。屏蔽列表中列出的是 ChatGPT 不应使用的域名。受支持的浏览器共用这些网站权限。

从允许列表中移除域名后，ChatGPT 会在再次使用该域名前询问您。从屏蔽列表中移除域名后，ChatGPT 可以再次请求使用该域名，不再将其视为已屏蔽。

<a name="允许在所有站点使用"></a>

<a name="section-32"></a>

#### 允许在所有站点使用[风险较高](https://help.openai.com/articles/20001061) 

如果您选择允许在所有站点使用，ChatGPT 在使用网站前将不再请求确认。只有当您放心让 ChatGPT 使用浏览器中打开的任何网站时，才应选择此选项。

<a name="浏览历史记录"></a>

<a name="section-33"></a>

#### 浏览历史记录[风险较高](https://help.openai.com/articles/20001061) 

浏览历史记录可能包含敏感的遥测数据、内部 URL、搜索词，以及已登录设备上的浏览器会话活动。如果您允许 ChatGPT 访问浏览历史记录，相关记录可能会成为 ChatGPT 处理任务时使用的上下文。恶意或具有误导性的网页内容可能会增加 ChatGPT 将这些数据复制到非预期位置的风险。

ChatGPT 需要使用浏览历史记录时会询问您。访问权限仅限于当次请求，浏览历史记录没有始终允许访问的选项。

<a name="数据与安全"></a>

<a name="section-34"></a>

## 数据与安全

<a name="浏览器扩展程序权限"></a>

<a name="section-35"></a>

### 浏览器扩展程序权限

安装扩展程序时，浏览器会请求您授予权限。例如，Chrome 的权限提示可能包括：

- 访问网页调试器 
- 读取和更改您在所有网站上的全部数据 
- 读取和更改您在所有已登录设备上的浏览历史记录 
- 显示通知 
- 读取和更改您的书签 
- 管理您的下载内容 
- 与配合使用的原生应用通信 
- 查看和管理您的标签页组 

这些权限使扩展程序能够在浏览器中执行任务。在任务中使用网站或浏览历史记录之前，ChatGPT 仍会遵循自身的确认流程、设置、允许列表和屏蔽列表。

<a name="记忆"></a>

<a name="section-36"></a>

### 记忆

计算机使用遵循您的记忆设置。如果您开启了记忆，ChatGPT 在您的浏览器中执行任务时可以使用已保存的相关记忆。如果您关闭了记忆，ChatGPT 控制浏览器时就不会使用记忆。

<a name="openai-会存储哪些浏览数据"></a>

<a name="section-37"></a>

### OpenAI 会存储哪些浏览数据

OpenAI 不会单独保存您通过扩展程序执行的所有浏览器操作的完整记录。只有当浏览活动成为 ChatGPT 上下文的一部分时，OpenAI 才会存储相关内容，例如 ChatGPT 从网页读取的文本、屏幕截图、工具调用、摘要、消息或聊天中包含的其他内容。

您的 ChatGPT 数据控制设置适用于在上下文中处理的内容。请避免通过浏览器任务发送机密信息或高度敏感的数据，除非任务确实需要这些数据，且您在场逐一检查每条提示。

<a name="故障排查"></a>

<a name="section-38"></a>

## 故障排查

如果 ChatGPT 无法连接到您的浏览器，请先打开设置，确认 ChatGPT 尝试访问的网站不在屏蔽列表中。如果网站未被屏蔽，请依次检查以下各项：

1. 更新 ChatGPT 桌面应用。如果您安装了多个 ChatGPT 或 Codex 桌面应用，请逐一更新，或移除不再使用的副本。 
1. 重启浏览器。在 Chrome、Edge、Brave 或 Vivaldi 中，从工具栏或扩展程序菜单重新打开 ChatGPT，确认侧边栏聊天能正常加载。Opera 没有侧边栏聊天，请在桌面应用中检查其连接状态。 
1. 在设置 > 计算机使用中，确认列表中有您的浏览器，且浏览器旁显示管理。如果仍显示安装，请重新完成设置流程。如果 `@` 提及菜单中没有该浏览器，请打开它的开关。 
1. 确认您当前使用的浏览器个人资料中已安装该扩展程序。如果您使用多个个人资料，请在当前使用的个人资料中安装并启用扩展程序。 
1. 新建一个有权访问您计算机的聊天，再次尝试执行浏览器任务。这样可以清除与原聊天关联的连接状态。 
1. 重启 ChatGPT 桌面应用，然后重试。如果扩展程序仍无法连接，请通过设置 > 计算机使用重新安装扩展程序。 
1. 如果 ChatGPT 仍无法使用浏览器，请在应用中运行 `/feedback`，并在联系支持团队时提供聊天 ID。 

<a name="上传文件"></a>

<a name="section-39"></a>

### 上传文件

如果 Chrome 任务需要从您的计算机上传文件，请在 Chrome 中允许 Chrome 扩展程序访问文件 URL：

1. 在 Chrome 中，点击工具栏上的扩展程序图标，然后点击管理扩展程序。 
1. 在该扩展程序的卡片上，点击详情。 
1. 开启允许访问文件网址。 

更改设置后，请重新启动 Chrome 任务。

---

[全书目录](../CATALOG.md) · [上一章 · 移动端 Codex](mobile.md) · [下一章 · 命令与快捷键](reference/commands.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/chrome-extension)
