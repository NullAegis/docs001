# 工作任务概览

[全书目录](../../CATALOG.md) · [上一章 · 部署指南](admin-setup.md) · [下一章 · 管理员常见问题](work-admin-faq.md)

<details>
<summary>本章目录</summary>

- [执行隔离、文件和设备访问](#section-1)
- [启用和管理云端工作模式的本地计算机访问功能](#section-4)
- [网络访问和外部目标地址](#section-5)
- [云端浏览器和网站访问](#section-6)
- [已连接应用、凭据和权限](#section-7)
- [隐私和数据处理](#section-8)

</details>

ChatGPT 和 Codex 中的任务共用核心执行、隔离和权限机制，都在您的 ChatGPT Business 或 Enterprise 协议规定的同一安全边界内运行。两者各自支持哪些功能和控制项，取决于任务在本地还是云端运行、任务可用的工具以及适用的工作空间策略。

ChatGPT 可以使用成员有权使用的文件、应用和工具来完成多步骤任务。启用本地计算机访问后，云端可以协调任务，调用已连接计算机上经批准的工具。

> **更新桌面应用。** 工作空间启用云端工作模式的本地计算机访问功能后，用户必须将 ChatGPT 桌面应用更新到最新版本，该功能才能生效。

如果成员同时拥有**云端工作模式**和**本地工作模式**的使用权限，ChatGPT 中的新任务会在云端运行。要让这些任务使用成员的计算机，请在**云端工作模式**下启用**允许访问本地计算机**。仅拥有**本地工作模式**使用权限的成员仍在本地运行任务。选择更高的推理级别不会改变这些权限。

    {"有关基本用法和可用范围，请参阅帮助中心的《"}
    [{"ChatGPT 和 Codex 的用法及可用范围"}](https://help.openai.com/articles/20001275)
    {"》。"}

有关托管环境中的执行、已连接账号的权限、浏览器和网络设置、数据保留以及可查看的审计信息，请参阅 [ChatGPT 云端安全](chatgpt-work-cloud-security.md)。

有关设备访问、本地浏览器会话、托管策略和本地数据处理，请参阅 [ChatGPT 本地安全](chatgpt-work-local-security.md)。

<a name="section-1"></a>

## 执行隔离、文件和设备访问

ChatGPT 可以使用哪些文件和工具，取决于任务的运行位置、用户权限和管理员配置。

<a name="section-2"></a>

### 本地工作模式

在本地执行时，工作模式下的任务可以使用计算机上经批准的资源，但须遵循用户权限、工作空间控制和受支持的设备策略。启用同步后，遇到需要在已连接计算机上运行的步骤，云端协调器会调用该计算机来执行。这台计算机必须在线并保持连接。

即使任务在本地执行，对话或任务上下文也不一定只保留在设备上。有关数据和设备的安全边界，请参阅[工作模式的本地安全](chatgpt-work-local-security.md)。

<a name="section-3"></a>

### 云端工作模式

云端步骤在 OpenAI 管理的基础设施上运行，遵循云端自身的执行要求。本地要求仅适用于在已连接计算机上运行的步骤。

云端执行环境不会自动获得计算机上的文件、应用、浏览器会话或网络访问权限。使用云端工作模式本地计算机访问功能的任务，还可以通过在线且已连接的计算机使用经批准的本地工具。上传文件、使用项目来源和通过已授权的已连接应用获取信息，仍是三种独立的方式。

如果[文件库](https://help.openai.com/en/articles/20001052-file-storage-and-library-in-chatgpt)可用，符合条件的上传文件或生成文件可以保存在其中。请查看您的工作空间提供的控制项。用户可以主动访问或附加其有权使用的文件。

请参阅[代码和 shell 沙盒](../sandboxing.md)、[创建和编辑文档、电子表格和演示文稿](https://help.openai.com/en/articles/20001278-creating-and-editing-documents-spreadsheets-and-presentations-with-chatgpt-work)以及 [ChatGPT 中的文件存储和文件库](https://help.openai.com/en/articles/20001052-library-for-chatgpt)。

要了解哪些任务可以跨设备继续，以及如何在各类设备上继续任务，请参阅[跨设备继续聊天](../use-chatgpt-for-work.md#continue-work-across-devices)。

<a name="section-4"></a>

## 启用和管理云端工作模式的本地计算机访问功能

工作空间所有者启用**允许访问本地计算机**之前，须先在**智能体安全**中查看工作模式所需的权限和云端策略。请为目标用户启用云端工作模式。**允许访问本地计算机**是云端工作模式下的设置项。您无需启用**在 ChatGPT 桌面应用上本地使用 Codex**。

启用同步前，请了解以下策略的适用范围：

- **企业要求。** 对于可访问本地计算机的工作模式和 dot，启用托管策略后，共用的云端编排器会应用受支持的全局策略。任务在已连接的计算机上执行时，须遵循本地 `requirements.toml` 中的适用要求。工作模式的云端容器和 dot 云端计算机使用各自的执行配置和要求，不使用其他类型执行器采用的托管环境配置包。本地执行限制不会自动应用到这些云端计算机。请检查云端功能权限，并分别测试本地执行和云端执行。

- **本地执行。** MDM 和旧版受管设备要求的优先级高于智能体安全设置。设备上的系统要求文件的优先级低于智能体安全设置。

- **企业钩子。** 请查看[云端编排时会运行哪些钩子](../hooks.md#hooks-with-cloud-orchestration)。推出此功能前，请针对工作空间所依赖的事件，验证回调能否送达、回调失败时系统如何处理，以及[审计覆盖哪些事件](cloud-local-access.md#check-hooks-and-network-compatibility)。

请在全局设置中配置审批、网页搜索等编排器控制项。如果提供了审批策略、审批审核者和网页搜索模式的相应控制项，请使用这些控制项。其他受支持的字段请通过 TOML 配置。有关字段列表和执行范围，请参阅[配置参考](../config-file/config-reference.md)。

关闭本地计算机访问前，请查看[需要告知受影响用户的事项](admin-setup.md#if-you-need-to-turn-local-computer-access-off)。

启用云端工作模式的本地计算机访问功能后，Codex 仍保留自己的配置和对话历史记录。请参阅[托管配置](managed-configuration.md)和[工作模式管理员常见问题](work-admin-faq.md)。

<a name="section-5"></a>

## 网络访问和外部目标地址

工作模式使用代码和 shell 执行工具、云端浏览器等工具来完成任务。每种工具的权限均可配置。

- **代码和 shell 命令**：能否访问公共互联网，取决于适用的工作空间策略和用户个人的工作模式网络设置。即使不允许访问公共互联网，命令仍可访问 OpenAI 批准且为工作模式正常运行所必需的目标地址。此设置控制的是可访问的网络目标地址，不限制可运行的命令。
- **网页搜索**：网页搜索有独立的控制项，与工作模式的代码和 shell 网络设置分开管理。

如果提供了个人代码和 shell 网络设置，您可以在**设置** > **数据控制** > **工作模式网络访问**下找到它。开启**允许访问公共互联网**不会覆盖管理员设定的适用限制。关闭此选项后，代码和 shell 命令只能访问托管允许列表中必需的目标地址。已连接应用、网页搜索和云端浏览器不会因此停用。

当前运行结束且工作模式刷新执行环境后，对代码和 shell 网络设置的更改才会生效。请参阅[代码和 shell 沙盒](../sandboxing.md)和[工作模式访问控制](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)。

出站交互控制与[工作空间 IP 访问限制](https://help.openai.com/en/articles/12111596-ip-allowlisting-for-chatgpt)分开管理。后者限制对 ChatGPT 工作空间或合规 API 的入站访问。

<a name="section-6"></a>

## 云端浏览器和网站访问

[云端浏览器](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)是 ChatGPT 可以使用的工具之一，与[应用内浏览器](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app)不同。云端浏览器在远程运行，使用独立于用户本地浏览器的会话。它无法访问本地标签页、扩展程序、浏览历史记录、已保存的密码或已通过身份验证的本地会话。

云端浏览器可以浏览公开网站，在受支持的公开表单中填写信息，并在处理网站任务时使用经批准的应用提供的相关信息。在 Enterprise 或 Edu 工作空间中，无法通过云端浏览器登录网站。浏览器是否可用，取决于您的套餐、所在地区、功能推出进度和工作空间权限。在 Enterprise 工作空间中，管理员除了启用工作模式访问权限，还必须启用云端浏览器访问权限。

网站访问和网站上的操作分别受不同的设置控制：

- 默认情况下，ChatGPT 会在访问新网站前询问用户。如果相应选项可用，用户可以选择**始终询问**、**自动批准**或**始终允许**，也可以允许或屏蔽特定网站。**自动批准**会执行自动风险检查。选择**始终允许**后，用户无需再逐次审核网站访问请求。管理员同样可以限制用户可选的审批设置（例如，在整个工作空间内禁用**始终允许**）。
- 允许访问某个网站，并不等于批准在该网站上执行所有操作。对于可能使用户承担财务、法律、账号相关责任或其他重大义务的操作，ChatGPT 可以在执行前单独请求确认。

用户可以在工作模式的对话中查看可用的页面截图和浏览器操作回放。用户能看到这些记录，并不代表合规 API 支持导出这些记录，也不代表管理员能查看完整的执行历史。

请参阅[在 ChatGPT 中使用云端浏览器](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)和[浏览器](../browser.md)。

<a name="section-7"></a>

## 已连接应用、凭据和权限

使用已连接应用或插件时，工作模式只能通过工作空间允许的集成，在该连接获授的权限范围内进行访问。管理员可以在管理控制台中设置插件和应用的可用范围、工作空间角色的访问权限、外部授权、操作选项以及源系统权限。

在 Enterprise 和 Edu 工作空间中，插件及其依赖的应用默认关闭。在 Business 工作空间中，插件和应用默认开启。开放插件不会自动启用其所需的应用，也不会自动授予账号访问权限。必须先为个人账号、共享账号或智能体拥有的账号授权所需的连接，ChatGPT 才能访问该账号。共享连接或智能体拥有的连接使用所连接账号在源系统中的权限，这可能与发出请求的用户所拥有的权限不同。

如果应用支持，管理员可以将应用限制为只能执行只读操作或一组经批准的操作。应用权限设置还可以决定 ChatGPT 在使用应用、进行更改或执行重要操作前是否询问用户。不同应用支持的操作控制项可能不同，并非每项操作都需要人工单独确认。

对于启用了同步的应用，源内容或权限的更改可能需要一段时间才能反映出来。断开应用连接不会自动移除已保存在对话、生成的文件或具有独立保留政策的记录中的信息。

请参阅[插件和应用的管理控制、安全与合规](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-in-apps-enterprise-edu-and-business)、[插件控制](apps-and-connectors.md)、[由管理员管理的 Google Workspace 设置](https://help.openai.com/en/articles/10929079-google-workspace-admin-managed-setup)和[支持同步的 ChatGPT 应用](https://help.openai.com/en/articles/10847137-chatgpt-apps-with-sync)。

<a name="section-8"></a>

## 隐私和数据处理

ChatGPT 遵循适用于您的 ChatGPT 工作空间的隐私、安全和数据处理政策。云端工作模式的本地计算机访问功能不提供严格的零数据保留保障。要了解目前哪些地区支持数据驻留和推理驻留，以及需要满足哪些条件才能纳入相应的驻留范围，请参阅帮助中心的《[ChatGPT 的数据驻留和推理驻留](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)》。对话、上传文件、生成的文件、已连接应用和浏览器数据可能适用不同的保留和删除规则。如果任何云端策略启用了 `enforce_residency`，工作模式和 dot 的**允许访问本地计算机**选项都会被禁用。这项保护措施不会配置工作空间的驻留设置，也不会单独导致云端工作模式或 dot 被禁用。

有关详情，请参阅[企业隐私](https://openai.com/enterprise-privacy/)、[聊天和文件保留政策](https://help.openai.com/en/articles/8983778-chat-and-file-retention-policies-in-chatgpt)、[数据驻留和推理驻留](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)以及 [ChatGPT 管理员常见问题](work-admin-faq.md)。

<a name="section-9"></a>

### 数据保留规则因数据类型而异

- **工作模式下的对话：** 遵循 ChatGPT 工作空间中适用的对话保留和删除设置。
- **保存到文件库的文件：** 遵循适用的文件和工作空间保留规则。删除对话不会删除存储在文件库中的文件。
- **项目文件：** 随项目保留，直至项目删除，并须遵循适用的删除规则和例外规定。
- **文件库以外的临时上传文件：** 在 Enterprise 工作空间中，临时上传的文件可能在 48 小时后过期，除非有其他适用的保留设置。
- **已保存的记忆（启用时）：** 遵循独立的记忆控制设置。
- **云端浏览器 Cookie：** 与本地浏览器数据分开保存。用户可以在云端浏览器设置中清除这些 Cookie。
- **合规日志平台记录：** 在平台上可供访问 30 天。导出的副本遵循接收系统的保留政策。
- **已连接应用的数据：** 源记录遵循已连接应用的政策。保存在聊天、文件或同步索引中的副本还须遵循适用的 OpenAI 存储和保留规则。

删除对话、结束工作模式下的任务、清除浏览器 Cookie 和保留合规记录是不同的操作。删除聊天后，该聊天会立即从视图中移除，系统会安排在 30 天内将其永久删除，但已公布的安全、法律和去标识化例外情况除外。

请参阅[聊天和文件保留政策](https://help.openai.com/en/articles/8983778-chat-and-file-retention-policies-in-chatgpt)、[ChatGPT 中的记忆](https://help.openai.com/en/articles/8590148-memory-in-chatgpt-faq)以及 [OpenAI 合规平台](https://help.openai.com/en/articles/9261474-compliance-api-for-chatgpt-enterprise-edu-and-chatgpt-for-teachers)。

---

[全书目录](../../CATALOG.md) · [上一章 · 部署指南](admin-setup.md) · [下一章 · 管理员常见问题](work-admin-faq.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/chatgpt-work-overview)
