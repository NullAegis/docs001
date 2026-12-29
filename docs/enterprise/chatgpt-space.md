# Space 管理

[全书目录](../../CATALOG.md) · [上一章 · 共享连接](shared-connections.md) · [下一章 · dots 管理](dots-admin-guide.md)

<details>
<summary>本章目录</summary>

- [什么是 ChatGPT 资料空间？](#section-1)
- [企业共享设置](#section-2)
- [帮助用户创建和共享页面](#section-3)
- [帮助用户创建和共享幻灯片](#section-4)
- [插件和已连接的账户](#section-5)
- [治理与数据保护](#section-6)
- [常见问题](#section-7)

</details>

<a name="section-1"></a>

## 什么是 ChatGPT 资料空间？

ChatGPT 资料空间（原名“资料库”）将页面、演示文稿、上传的文件和共享内容集中在一起，方便用户与智能体协作。团队可以起草文档、[编辑页面](../space/pages.md#revise-the-content)、[创建演示文稿](../space/getting-started.md#create-and-refine-slides)，或[请 ChatGPT 修改内容](../space/agents.md#start-with-a-bounded-request)。

有关产品使用方法，请参阅 [ChatGPT 资料空间指南](../space.md)和[帮助中心的资料库文件指南](https://help.openai.com/en/articles/20001052-using-library-to-manage-files-in-chatgpt)。

<a name="section-2"></a>

## 企业共享设置

您可以使用“[共享资料库文件和文件夹](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes)”设置，在[工作空间和角色层面](roles-and-workspace-permissions.md#set-the-workspace-default-then-create-targeted-custom-roles)管理共享权限。关闭共享后，用户无法发起新的共享或更改权限，但已获得共享访问权限的人仍可访问相应内容。用户仍可创建和查看私有内容。

仅凭管理员角色无法获得[访问敏感合规数据的权限](https://help.openai.com/en/articles/20001067-data-access-for-your-managed-chatgpt-account)。只有具备[合规 API 权限](compliance-api.md#get-started)，才能通过支持的端点[导出或删除资料库中符合条件的已保存文件](https://help.openai.com/en/articles/20001052-using-library-to-manage-files-in-chatgpt)。

<a name="section-3"></a>

## 帮助用户创建和共享页面

用户可以[创建页面](../space/getting-started.md#draft-your-first-page)，并[与个人或工作空间中可选的团队共享页面](../space/collaboration.md#share-a-page-or-space)，同时选择授予查看权限还是编辑权限。

共享页面后，私密聊天和已保存的记忆仍然保密。添加到页面中的私密信息则对该页面的协作者可见。

上传到页面的文件沿用页面的权限。通过链接引用的源文件保留各自的权限。复制到页面中的内容以及写入页面的内容摘要都对该页面的协作者可见。

<a name="section-4"></a>

## 帮助用户创建和共享幻灯片

成员可以使用 ChatGPT 幻灯片功能，在资料空间中与 ChatGPT 和团队成员一起创建和编辑演示文稿。幻灯片与资料空间和页面使用相同的访问权限设置。有关工作空间共享的说明，请参阅[资料空间的共享、数据和管理设置](https://help.openai.com/en/articles/20001544-chatgpt-space-sharing-data-and-controls)。

成员可以共享演示文稿，并授予查看或编辑权限。拥有编辑权限的人可以共同修改同一份演示文稿，并在共享评论中讨论改动。有关权限和反馈的说明，请参阅[协作编辑幻灯片](../space/collaboration.md#collaborate-on-slides)。

如果 Windows 桌面应用创建的是 PowerPoint 文件，而非可协作编辑的演示文稿，请引导成员切换到云端模式或使用 ChatGPT 网页版。有关完整流程，请参阅[创建和完善幻灯片](../space/getting-started.md#create-and-refine-slides)。有关平台要求，请参阅帮助中心的[在 ChatGPT 中创建和协作编辑幻灯片](https://help.openai.com/articles/20001605)。

<a name="section-5"></a>

## 插件和已连接的账户

[插件](../plugins.md#overview)可以提供应用、技能，也可以同时提供两者。安装插件不会自动为其中的应用授权。

请设置[哪些应用可用、哪些角色可以访问，以及允许执行哪些操作](apps-and-connectors.md#step-2-manage-capabilities)。已连接账户的权限决定该账户可以访问哪些内容。[审批设置](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)决定 ChatGPT 在哪些情况下需要先请求审批，再执行操作。

<a name="section-6"></a>

## 治理与数据保护

默认情况下，OpenAI 不会使用 ChatGPT Enterprise 数据训练模型。资料库中已保存的文件遵循工作空间的[保留政策](https://help.openai.com/en/articles/8983778-chat-and-file-retention-in-chatgpt)。

请限制共享范围和应用可执行的操作。对于可能产生重大影响的操作，如果支持审批，请要求先获得批准。[只读查询](https://developers.openai.com/zh-Hans/api/docs/mcp#risks-and-safety)仍可能向外部服务披露数据。页面、文件和工具返回的结果中可能含有[提示注入](https://openai.com/safety/prompt-injections/)内容，诱使 ChatGPT 偏离原定任务或泄露信息。防护措施可以降低这种风险，但无法将其完全消除。

<a name="section-7"></a>

## 常见问题

**共享项目可以使用个人资料空间中的文件吗？**

共享项目时，个人资料空间中的文件会从项目来源中移除，原文件会保留。成员仍可使用直接上传到项目的文件。请参阅[在 ChatGPT 中使用项目](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)。

**删除内容后会发生什么？**

删除页面或资料空间时，被删除的页面或资料空间会连同其中的子页面一起移至回收站。删除聊天或项目时，单独保存在资料空间中的文件仍会保留。有关删除已保存文件的详细说明，请参阅[资料库文件管理](https://help.openai.com/en/articles/20001052-using-library-to-manage-files-in-chatgpt)。

**成员离开工作空间后会发生什么？**

  [移除成员](https://help.openai.com/en/articles/8266418-data-retention-when-a-member-is-removed-from-a-workspace) 
  会立即撤销其工作空间访问权限。保留下来的 ChatGPT Enterprise 聊天和文件遵循工作空间的保留政策。 
  [断开应用连接](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt) 
  后，将无法再通过该连接访问数据，但已保存的内容不会自动删除。

---

[全书目录](../../CATALOG.md) · [上一章 · 共享连接](shared-connections.md) · [下一章 · dots 管理](dots-admin-guide.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/chatgpt-space)
