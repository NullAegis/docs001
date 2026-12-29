# 插件

[全书目录](../CATALOG.md) · [上一章 · 录制与回放](extend/record-and-replay.md) · [下一章 · 构建插件](build-plugins.md)

<details>
<summary>本章目录</summary>

- [概述](#section-1)
- [在现有的 Codex 云端聊天中检查插件是否可用](#section-3)
- [使用和安装插件](#section-4)
- [构建自己的插件](#section-16)
- [插件指南](#section-17)

</details>

<a name="section-1"></a>

## 概述

插件将多种能力整合为可在 ChatGPT 和 Codex 中重复使用的工作流，其中可以包含技能和 MCP 服务器。两款产品共用一个插件目录，因此您可以在各自支持插件的界面中找到相同的公开插件。

[Watch: ChatGPT 中的插件](https://www.youtube.com/watch?v=pKwRNdDtai0)

ChatGPT 网页版、桌面版和移动版均支持插件，ChatGPT 桌面应用中的 Codex 也支持插件。Codex CLI 还提供插件浏览器，供您在 Codex 环境中使用。IDE 扩展程序不支持插件。

**工作空间管理员**可参阅[工作空间连接](enterprise/shared-connections.md)，了解如何配置由公司管理的应用账户，以及如何控制谁可以使用这些账户。身份验证方式决定请求使用的外部身份及其权限。

标有**仅限桌面版**的插件需要使用 ChatGPT 桌面应用。您可以在网页版中找到这些插件，但必须打开 ChatGPT 桌面应用才能安装和使用。移动版不提供这些插件。

    {"如需了解如何安装和使用插件，请参阅帮助中心的"}
    [{"《ChatGPT 和 Codex 中的插件》"}](https://help.openai.com/articles/20001256)
    {"。"}

**app**

打开**插件**选项卡即可浏览和安装插件。安装后，您可以在 ChatGPT 或 Codex 中使用插件。已安装的插件可以为新聊天添加技能和 MCP 工具。

**web**

打开**插件**选项卡即可浏览和安装插件。安装后，您可以在聊天中使用这些插件。有些插件会提示您先连接外部服务，然后才能使用插件提供的工具。

**cli**

在 Codex CLI 中输入 `/plugins` 即可打开插件浏览器。从已配置的市场安装插件后，请先启动新会话，再使用插件附带的技能或工具。

**ide**

<a id="plugin-directory-in-the-ide-extension"></a>

<a name="section-2"></a>

### 在支持插件的界面中使用插件

IDE 扩展程序不支持插件。要浏览和安装适用于 Codex 的插件，请使用 ChatGPT 桌面应用或 Codex CLI。

您可以通过插件扩展 ChatGPT 和 Codex 的功能，例如：

- 安装 Codex Security 插件，扫描您有权扫描的代码，并核实疑似漏洞。
- 安装 Gmail 插件，在 Gmail 中处理邮件。
- 安装 Google 云端硬盘插件，在云端硬盘、文档、表格和幻灯片之间协同处理任务。
- 安装 Slack 插件，总结频道内容或起草回复。
- 在桌面应用中使用 Capture，[直观演示代码的运行效果](code-review.md#app-show-a-visual-change-with-capture)。
- 使用 SVG 与 3D 设计插件[创建可编辑的 SVG 图形和 3D 场景](https://learn.chatgpt.com/zh-Hans/guides/svg-3d-design)。

一个插件可以包含以下一个或多个部分：

- **技能**：针对特定类型任务的可复用指令。ChatGPT 和 Codex 可以按需加载技能，以便按正确的步骤执行任务，并使用合适的参考资料或辅助脚本。
- **MCP 服务器**：将 ChatGPT 和 Codex 连接到 GitHub、Slack 或 Google 云端硬盘等系统中的工具和信息的服务。MCP 服务器定义工具、强制执行身份验证、返回结构化数据，并在外部系统中执行操作。它们还可以提供自定义界面。
- **浏览器扩展程序**：为插件的工作流提供所需的浏览器功能。
- **钩子**：在 Codex 运行时生命周期的指定节点执行的命令。由云端协调的 ChatGPT 任务不支持插件钩子。启用同步后，工作模式仅支持由管理员定义并在“智能体安全”中配置的 MCP 钩子，详见[工作模式对话同步兼容性](enterprise/cloud-local-access.md#check-compatibility-and-data-requirements)。钩子脚本必须在执行环境中可用。在网页版中安装插件不会部署这些脚本。企业管理员可以通过移动设备管理（MDM）部署所需脚本。请在运行插件钩子前审查钩子，并确认其可信。有关配置方法和托管钩子策略，请参阅[钩子](hooks.md)。

您可以通过市场发布插件，与他人共享，例如发布到项目或团队的代码仓库市场。有关市场配置、插件打包和分发的说明，请参阅[构建插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

如果您正在开发集成，请先参阅[构建 MCP 服务器](https://developers.openai.com/zh-Hans/plugins/build/mcp-server)。如果插件需要自定义界面，请参阅[可选界面开发指南](https://developers.openai.com/zh-Hans/plugins/build/chatgpt-ui)。

<a name="section-3"></a>

## 在现有的 Codex 云端聊天中检查插件是否可用

在当前聊天中询问 Codex：“这里有哪些可用的插件工具？”您也可以询问它能否执行某项具体任务，例如：“你能在这个聊天中搜索 Google 云端硬盘吗？请不要执行搜索。”

本地聊天和云端聊天共用同一个公开插件目录。在当前工作空间中，Codex 云端可以使用已为您的账户安装并启用、且受云端支持的插件。

如果 Codex 没有列出您需要的工具，请查找提供该工具的插件。

1. 即使聊天中没有显示**来源**，也请在 ChatGPT 网页版或桌面应用中进入同一个工作空间，打开**插件**选项卡。查看**已安装**一栏，或浏览以您的工作空间命名的选项卡。
2. 如果需要安装插件，请打开插件详情，选择加号按钮。出现提示时，连接相应服务。
3. 在同一个聊天中再次提问。如果新工具或技能仍未出现，请尝试新建云端聊天。要继续处理原聊天中的文件，请返回原聊天。

**仅限桌面版**表示您需要使用 ChatGPT 桌面应用。即使在桌面应用中打开云端聊天，云端环境也无法因此访问仅安装在您计算机上的插件，或访问您的本地文件、凭据或桌面工具。

如果找不到插件，或工具无法完成任务，请检查以下设置：

- 如果插件出现在**已安装**一栏，请检查它是否已启用。
- 如果您的工作空间阻止使用该插件或执行该操作，请让管理员检查[插件控制设置](enterprise/apps-and-connectors.md)。
- 即使 Codex 列出了该工具，也请确认所连接的账户有权执行该任务。
- 如果工具在云端运行，请检查[云端环境的权限](enterprise/apps-and-connectors.md#review-permissions-for-the-computer-or-cloud-environment)。

<a name="section-4"></a>

## 使用和安装插件

<a id="plugin-directory-in-the-codex-app"></a>

**app,web**

<a name="section-5"></a>

### 通用插件目录

ChatGPT 和 Codex 共用同一个公开插件目录。在 ChatGPT 网页版或桌面应用中打开**插件**选项卡，即可浏览和安装插件。

**app,web**

插件目录按选项卡归类展示插件：

- **OpenAI**：由 OpenAI 开发的插件。
- **您的工作空间名称**：由您的工作空间提供的插件。
- **个人**：个人市场中的插件。如果有相应插件，此处还会显示**我创建的**和**与我共享的**分区。

您可以在单独列出的**已安装**一栏查看已安装的插件。

工作空间管理员可以为团队导入并同步 GitHub 市场。有关配置和访问要求，请参阅[从 GitHub 导入并同步插件](enterprise/plugin-management.md)。

<a name="section-6"></a>

### 安装和使用插件

打开插件目录后，请按以下步骤操作：

1. 通过搜索或浏览找到插件，然后打开插件详情。
2. 选择加号按钮安装插件。
3. 如果插件需要连接 MCP 服务器，请按提示连接。有些插件会在安装时要求您进行身份验证，另一些则会在首次使用时要求验证。
4. 安装后，开始新聊天，让 ChatGPT 或 Codex 使用该插件。

<a name="section-7"></a>

### 使用 ChatGPT 登录并连接支持此功能的合作伙伴服务

**使用 ChatGPT 登录**功能正以测试版形式逐步向支持该功能的插件和合作伙伴网站开放，包括 Airtable、GitLab、HubSpot、Notion、Supabase 和 Vercel。如果连接插件时出现**使用 ChatGPT 登录**选项，选择它即可在相应服务中创建账户或关联已有账户。

登录时，只会向合作伙伴共享您的姓名、电子邮件地址和头像（如有）。登录不会授予插件访问您数据的权限，也不会自动批准操作。使用连接前，您还需要单独审查并批准插件请求的权限。

安装插件后，您可以直接在提示词输入框中使用它：

**app,web**

<a name="section-8"></a>

#### 直接描述任务

说明您想要的结果，例如“总结今天 Gmail 中的未读邮件会话”或“从 Google 云端硬盘中找出最新的发布说明”。

如果您希望 ChatGPT 自行从已安装的工具中选择适合任务的工具，可以使用这种方式。

<a name="section-9"></a>

#### 选择特定插件

输入 `@` 即可明确调用某个插件或其附带的某项技能。

如果您希望指定 ChatGPT 使用的插件或技能，可以使用这种方式。请参阅[技能与插件](skills-and-plugins.md)。

<a id="bring-your-own-plugins-in-sites"></a>

<a name="section-10"></a>

### 在站点中使用插件

您可以在站点中使用插件，让构建的站点使用每位访客自己连接的账户及其权限。有关配置和访客访问要求，请参阅[通过插件将用户数据引入您的站点](sites/data-and-connections.md#bring-user-data-to-your-site-with-plugins)。

**app**

<a name="section-11"></a>

### 在 Codex 中使用 Apple 信息

在 macOS 版 ChatGPT 桌面应用中，所有套餐均可使用 Apple 信息插件。此插件可以读取和搜索您 Mac 上的 iMessage、SMS 和 RCS 对话，并通过“信息”应用代您发送信息。请在有权访问您 Mac 的聊天中使用此插件。此插件不支持通过“信息”远程访问 ChatGPT。

在此版本中，只有适用于 Apple 芯片（arm64）的 ChatGPT 桌面应用包含“信息”插件。

1. 打开**插件**，找到 Apple 信息插件并安装。
2. 在 ChatGPT 或 Codex 中开始新聊天，让它查找、总结、起草或发送信息。
3. 在 ChatGPT 读取“信息”中的内容前，授予所请求的 macOS 权限。
4. 允许发送前，请核对信息内容和收件人。

默认情况下，ChatGPT 只有在您确认信息内容和收件人后才会发送。选择**允许一次**可仅批准本次发送。如果选择**始终允许向此对话发送信息**，ChatGPT 今后可以直接向“信息”中的该对话发送信息，无需您再次批准发送。

对于可能包含不可信或误导性指令的对话，请保留逐次发送审批。持续授权后，ChatGPT 以您的身份发送信息前将不再请您做最后核对。请仅在您接受此风险时使用持续授权。

要恢复逐次发送审批，请打开**设置** > **计算机使用**，然后选择**信息**旁边的**管理**。在**始终允许发送**下，选择相应对话旁的垃圾桶图标，然后选择**移除**以确认。此后，ChatGPT 再向该对话发送信息时会先询问您。

**已知问题**：如果您的任务设置为**完全访问权限**，或通过其他方式关闭了审批提示，Apple 信息可能无法显示发送所需的确认提示。请切换到**请求审批**或**代我审批**，然后重试。

Apple 信息在您的 Mac 上运行。您无法直接在 ChatGPT 网页版或移动版、Codex CLI 或 IDE 扩展程序中使用它。

在托管工作空间中，管理员可以通过现有的计算机使用设置禁用 Apple 信息。

**cli**

<a id="plugin-directory-in-codex-cli"></a>

<a name="section-12"></a>

### Codex CLI 中的插件浏览器

在 Codex CLI 中运行以下命令，即可打开插件浏览器：

```text
codex
/plugins
```

CLI 插件浏览器按市场对插件分组。您可以通过市场选项卡切换来源，打开插件查看详情，安装或卸载市场中列出的插件。选中已安装的插件后，按<kbd>空格键</kbd>即可启用或停用该插件。

<a id="api-key-availability"></a>

**app,cli**

<a name="section-13"></a>

### 使用 API 密钥时可用的插件

如果您[使用 OpenAI API 密钥登录 Codex](auth.md#sign-in-with-an-api-key)，就可以在 Codex CLI 和 ChatGPT 桌面应用中的 Codex 里浏览、安装和管理由 OpenAI 精选且支持此登录方式的插件。有些插件的连接流程需要用到此登录方式不支持的 OAuth 功能，因此无法通过 API 密钥身份验证使用这些插件。您可以在[平台用量页面](https://platform.openai.com/usage)查看插件用量。

<a name="section-14"></a>

### 权限和数据共享的运作方式

**web**

在网页版中，插件使用您的 ChatGPT 工作空间中可用的权限和工具。MCP 服务器仍须获得授权，并具备对所连接服务的访问权限。个人连接使用您自己的账户。在支持共享账户连接的功能中，可以复用已获授权的共享账户连接，您无需每次都输入该账户的凭据。有些方式还要求验证请求者的身份。请确认连接将使用哪个身份。

**app,cli**

当插件功能通过 Codex 主机运行时，适用该主机的[沙盒和审批策略](agent-approvals-security.md)。连接外部服务时，使用该服务自身的身份验证和访问控制机制。

- 安装后，开始新聊天或启动新的 CLI 会话即可使用插件附带的技能。
- 如果插件包含 MCP 服务器，您可能需要先完成额外配置或身份验证才能使用这些服务器。
- 当 ChatGPT 通过 MCP 服务器发送数据时，适用相应服务的条款和隐私政策。

<a name="section-15"></a>

### 移除插件

要移除插件，请在支持的插件浏览器中打开该插件。如果提供**卸载插件**选项，请选择它。由工作空间安装的插件或默认插件可能不提供此选项，这些插件由工作空间管理员管理。

卸载插件会从相应的 ChatGPT 或 Codex 环境中移除插件包。单独连接的 MCP 服务器集成仍会在 ChatGPT 中保持连接，直到您在 ChatGPT 中断开连接。

<a name="section-16"></a>

## 构建自己的插件

要通过 ChatGPT 中的对话创建或编辑插件，请先参阅[构建插件](build-plugins.md)。如果您的工作空间提供插件创建器，该指南将引导您描述工作流、添加参考文件、测试插件并进行修改。

如果您想创建、测试或分发自己的插件，请参阅[插件构建开发者指南](https://developers.openai.com/zh-Hans/plugins/build/plugins)。该指南介绍了如何在本地生成项目骨架、手动配置市场以及在工作空间中共享插件，还提供了有关插件清单和打包的说明。

如果您的插件包含由服务器提供的功能，请参阅[构建 MCP 服务器](https://developers.openai.com/zh-Hans/plugins/build/mcp-server)。MCP 工具无需自定义界面即可运行。如果可视化界面有助于完成工作流，工具也可以返回界面。

当您的插件准备好接受审核时，请参阅[提交插件](https://developers.openai.com/zh-Hans/plugins/deploy/submission)，了解 OpenAI 平台的提交流程、所需权限、审核材料、MCP 检查和测试用例要求。

<a name="section-17"></a>

## 插件指南

- [录制与回放](extend/record-and-replay.md)：向 ChatGPT 演示一次工作流，即可将其转化为可复用的技能。
- [Codex Security 插件](security/plugin.md)：扫描您有权扫描的代码，核实发现的问题，并准备经过审查的修复方案。

---

[全书目录](../CATALOG.md) · [上一章 · 录制与回放](extend/record-and-replay.md) · [下一章 · 构建插件](build-plugins.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/plugins)
