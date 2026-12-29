# Slack 与 Teams

[全书目录](../../CATALOG.md) · [上一章 · Sites 管理](sites.md) · [下一章 · GPT 与分享](gpts-and-sharing.md)

<details>
<summary>本章目录</summary>

- [访问权限如何生效](#section-1)
- [开始之前](#section-2)
- [设置 Slack](#section-3)
- [设置 Microsoft Teams](#section-8)
- [检查接入点的适用范围](#section-9)
- [配置公司访问权限](#section-10)
- [为 Slack 启用 Codex 云端](#section-11)
- [验证设置](#section-12)
- [维护接入点](#section-13)
- [设置常见问题](#section-14)

</details>

在支持 @ChatGPT 的 Slack 和 Microsoft Teams 对话中，用户可以请 @ChatGPT 汇总信息、起草回复或使用已获批准的工具。

有关日常使用方法，请参阅[帮助中心用户指南](https://help.openai.com/articles/20001537)。

ChatGPT 管理员负责连接平台，并配置接入点、[插件](apps-and-connectors.md#step-2-manage-capabilities)和[工作空间连接](shared-connections.md)。Slack 和 Teams 管理员负责各自消息平台的设置。

有关详细设置步骤，请参阅[帮助中心设置指南](https://help.openai.com/articles/20001538)。

<a name="section-1"></a>

## 访问权限如何生效

选择 @ChatGPT 的服务账号可以使用哪些插件和工作空间连接。能够使用该接入点的用户都可以使用这些工具并访问相关数据，访问范围可能与他们的个人权限不同。

@ChatGPT 使用已配置的连接和对话上下文，不会继承用户对文件、应用或私有频道的访问权限。在支持[个人插件访问](../plugins.md#how-permissions-and-data-sharing-work)的情况下，用户需要单独授权。对话参与者都可以看到共享回复。

<a name="section-2"></a>

## 开始之前

设置前，请确定您要将哪个 ChatGPT 工作空间与哪些 Slack 工作空间或哪个 Microsoft Teams 租户连接。确认您的组织可以使用 @ChatGPT，并与相关人员商定试点用户范围。

设置前，请明确以下分工：

- ChatGPT 工作空间管理员或所有者：连接平台，创建接入点，并为其选择插件和工作空间连接。

- Slack 或 Teams 管理员：批准权限请求并安装应用。Teams 管理员还负责指定哪些用户可以使用应用，并与有权授予许可的 Microsoft 管理员协调，取得所需许可。

- **连接负责人：** 准备已获批准的公司账号，并核实这些账号可以访问哪些资源、执行哪些操作。请按照[工作空间连接指南](shared-connections.md#create-a-workspace-connection)完成授权。

- **试点负责人：** 确定参与测试的用户以及要测试的受支持对话类型。测试人员中应包括不应具有访问权限的用户。

<a name="section-3"></a>

## 设置 Slack

<a name="section-4"></a>

### 1. 规划接入点配置

接入点决定用户可以在哪里使用 @ChatGPT，以及 @ChatGPT 可以使用哪些工具。

为每个 Slack 工作空间分别配置一个接入点，包括 Enterprise Grid 中每个已连接的工作空间。

<a name="section-5"></a>

### 2. 在 ChatGPT 中连接 Slack

在 [OpenAI 管理控制台](https://admin.openai.com/)中，选择目标工作空间，打开“智能体”以连接 Slack。查看连接所请求的权限。

请 Slack 工作空间所有者或获授权的应用管理员完成所需的审批，然后在 ChatGPT 中确认连接。

如果您的组织已在 Slack 中使用 ChatGPT，Slack 管理员必须批准新增的应用权限，用户才能使用新版 @ChatGPT。请参阅[针对已在 Slack 中安装 ChatGPT 的组织的指南](https://help.openai.com/articles/20001536)。新版上线时，已安装的应用不会立即停止工作。

<a name="section-6"></a>

### 3. 创建接入点并选择适用范围

为已连接的 Slack 工作空间创建接入点，并为其取一个易于识别的名称。

如果要在频道中开展试点，请选择**仅限所选频道**，然后添加已获批准的频道。此设置不会阻止用户向 @ChatGPT 发送私信。

<a name="section-7"></a>

### 4. 测试 @ChatGPT

添加公司连接之前，请分别在已获批准的 Slack 频道和私信中发送请求进行测试。

如果一分钟后 @ChatGPT 仍未回复，也未显示正在处理请求，请按照下文的[设置故障排查步骤](chatgpt-slack-and-teams.md#h.no5mkx5zlseo)进行检查。

<a name="section-8"></a>

## 设置 Microsoft Teams

Microsoft Teams 管理员负责安装应用、管理用户访问权限，并取得 Microsoft 要求的许可。ChatGPT 工作空间管理员负责管理 Teams 连接、接入点设置和[工作空间连接](shared-connections.md)。

有关分步设置说明，请参阅[帮助中心设置指南](https://help.openai.com/articles/20001538)。

<a name="section-9"></a>

## 检查接入点的适用范围

确认接入点对应的是预期的 Slack 工作空间或 Teams 租户。在 Enterprise Grid 中，每个已连接的工作空间都需要单独的接入点。

<a name="section-10"></a>

## 配置公司访问权限

请将公司管理的访问权限与个人授权分开：

1. **个人访问权限：** 在支持此功能的情况下，使用在 [ChatGPT.com](https://chatgpt.com/) 或桌面应用中连接的插件需要单独授权。此授权独立于公司共享访问权限。

2. **公司共享访问权限：** 接入点的插件使用已配置的公司账号的权限，这些权限可能与参与者的个人访问权限不同。成员无需分别为共享账号完成身份验证。

1. 检查接入点连接的是哪个 Slack 工作空间或 Teams 租户。

2. 请连接负责人核实已获批准的公司账号的权限。按照[工作空间连接指南](shared-connections.md#create-a-workspace-connection)完成设置和授权。

3. 添加已获批准的插件，并选择目标工作空间连接。

4. 保存设置，然后请试点负责人在相应的 Slack 或 Teams 对话中测试连接。

<a name="section-11"></a>

## 为 Slack 启用 Codex 云端

如果支持从 Slack 将任务委派给 Codex 云端，您需要单独设置此功能。

1. 为您的工作空间启用 **Codex 云端**。

2. 如果适用 [Codex 云端基于角色的访问控制](roles-and-workspace-permissions.md#review-codex-cloud-access-and-environment-administration)，请向 Slack 接入点的服务账号和发起请求的用户授予访问权限。

3. [发布云端环境并在工作空间内共享](../environments/cloud-environments.md#share-within-an-enterprise-workspace)。

4. 确认每位发起请求的用户都能访问该环境以及所有需要身份验证的代码仓库。

5. 请一位试点用户在 Slack 中请求调查代码仓库，并确认编码任务已启动。

服务账号负责查找环境，编码任务以发起请求的用户身份运行。服务账号无需拥有 GitHub 访问权限。

<a name="section-12"></a>

## 验证设置

在扩大访问范围之前，请使用已获批准的测试数据，逐一检查各类受支持的对话能否成功处理请求，以及访问范围是否符合预期。

- **Slack：** 分别在已获批准的频道、已排除的频道和私信中进行测试。频道限制不会阻止用户向 @ChatGPT 发送私信。

- Teams：分别使用已分配此应用和未分配此应用的用户账号进行测试。仅当接入点支持个人聊天时，才测试个人聊天。

- **连接和操作：** 核实执行操作的账号及其对数据源的访问权限，并检查已启用的写入或发送操作在获准的目标位置产生的结果。

- **回复可见性：** 确认哪些人可以看到回复，以及哪些人可以打开链接指向的数据源或文件。

<a name="section-13"></a>

## 维护接入点

指定一位负责人来维护平台连接、应用分配和已获批准的插件。需要更改安装或许可设置时，请平台管理员参与处理。需要重新授权时，请联系连接负责人。

更改权限或连接后，请再次执行相关的[验证步骤](chatgpt-slack-and-teams.md#h.ts4i3qduozr)，然后再扩大访问范围。请参阅[工作空间连接指南](shared-connections.md)，检查公司账号的访问权限并排查授权问题。

在办理离职或移除访问权限之前，请确定哪些接入点和连接会受到影响，并与相应的管理员协调。

<a name="section-14"></a>

## 设置常见问题

**为什么用户找不到 @ChatGPT 或收不到回复？**

对于 Slack 接入点：

- 确认您正在测试的 Slack 工作空间中已安装 @**ChatGPT**。

- 检查该频道是否属于接入点连接的 Slack 工作空间。

- 请 Slack 管理员在[应用详情页](https://slack.com/marketplace/A097V82EGG2-chatgpt)检查所需的权限范围。

对于 Teams 接入点：

- 确认 Microsoft Teams 管理员已为您的租户启用 @ChatGPT。

- 确认应用已分配给目标用户，并已通过获准的安装方式添加到您正在测试的团队。详细步骤请参阅[帮助中心设置指南](https://help.openai.com/articles/20001538)。

- 确认已为您正在测试的 Teams 租户创建 ChatGPT 接入点。

**为什么缺少公司信息？**

检查接入点的插件，以及[已连接账号在源系统中的访问权限](shared-connections.md#troubleshoot-access)。

**Slack 和 Teams 支持的功能相同吗？**

两个平台支持的对话类型和功能可能有所不同。请查阅[帮助中心用户指南](https://help.openai.com/articles/20001537)，并逐一测试您计划使用的工作流。

**@ChatGPT 会使用记忆吗？**

上线初期，@ChatGPT 不具备记忆功能，也不会使用用户个人的 ChatGPT 记忆。

---

[全书目录](../../CATALOG.md) · [上一章 · Sites 管理](sites.md) · [下一章 · GPT 与分享](gpts-and-sharing.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/chatgpt-slack-and-teams)
