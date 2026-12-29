# 在 Slack 使用 ChatGPT

[全书目录](../../CATALOG.md) · [上一章 · 共享与协作](../space/collaboration.md) · [下一章 · 认识 Sites](../sites.md)

<details>
<summary>本章目录</summary>

- [设置 Slack 应用](#section-1)
- [发起请求](#section-3)
- [在 Codex 云端处理代码仓库工作](#section-4)
- [处理审批并检查结果](#section-5)
- [数据使用、隐私和安全](#section-6)
- [切换到 ChatGPT 应用](#section-7)
- [使用提示与故障排查](#section-8)

</details>

在 Slack 频道中提及 `@ChatGPT` 即可发起请求。如果您的工作空间已启用云端委派，ChatGPT 可以在 [Codex 云端](../cloud.md)创建独立任务来处理代码仓库工作，并将结果发回原消息串。

**工作空间管理员请注意：** 有关应用设置、工作空间连接和访问控制的说明，请参阅[在 Slack 和 Microsoft Teams 中设置和管理 @ChatGPT](../enterprise/chatgpt-slack-and-teams.md)。

<a name="section-1"></a>

## 设置 Slack 应用

ChatGPT 工作空间所有者或管理员负责为工作空间配置 Slack 部署。可用的设置项取决于工作空间已启用的功能。

如果您看不到这些设置项，请向 ChatGPT 工作空间管理员确认是否支持 Slack 部署。您所在的 Slack 工作空间的应用策略也适用。

您的工作空间必须支持云端委派，而且必须有一个已发布并共享给该工作空间的环境。请让管理员[为 Slack 启用 Codex 云端](../enterprise/chatgpt-slack-and-teams.md#enable-codex-cloud-for-slack)。如果 Codex 云端已启用基于角色的访问控制，部署使用的服务账号和您的账号都需要有 Codex 云端访问权限。

<a name="section-2"></a>

### 按提示连接您的账号

配置工作空间和连接个人账号是两个独立的步骤。如果 ChatGPT 提示您先连接账号再继续，请按以下步骤操作：

1. 点击 Slack 消息中的连接链接，并在出现登录提示时登录。
2. 为您发起请求时所在的工作空间连接 Slack。
3. 返回原来的 Slack 消息串，再次提及 `@ChatGPT` 以重试。

<a id="start-a-task"></a>
<a id="start-a-chat"></a>

<a name="section-3"></a>

## 发起请求

1. 在已启用该应用的频道中提及 `@ChatGPT`，并说明您想要的结果。如果请求涉及编码，请指明代码仓库，并提供消息串中的相关上下文。
2. 按提示完成账号连接或审批。批准前，请核对请求涉及的工作和所需的访问权限。
3. 如有相关的后续请求，请在同一消息串中再次提及 `@ChatGPT`。

例如：

```text
@ChatGPT 请排查 acme/storefront 中的结账功能测试为何失败，并提出修复方案。
```

然后在同一消息串中提出后续请求：

```text
@ChatGPT 请为这项修复添加一个回归测试，并简要说明运行了哪些检查。
```

请使用您工作空间中已启用该应用的公开或私密频道。此流程不支持与其他组织共享的 Slack Connect 频道。

<a id="how-codex-chooses-an-environment-and-repo"></a>

<a name="section-4"></a>

## 在 Codex 云端处理代码仓库工作

云端委派需要一个符合条件的环境。该环境必须已共享给工作空间，且有已发布的版本。如果您使用的是企业工作空间，请按照[云端环境指南](../environments/cloud-environments.md)准备并发布经过测试的环境配置，然后按照说明[在企业工作空间内共享该环境](../environments/cloud-environments.md#share-within-an-enterprise-workspace)。请确认该环境可用于请求中指定的代码仓库。

- **环境选择**：ChatGPT 会从有权访问且已共享给工作空间的云端环境中选择。使用您的账号时，ChatGPT 会在启动任务前检查您是否有权访问该环境。个人云端环境不在选择范围内。您可以在请求中指明代码仓库或共享环境，以便 ChatGPT 选择。
- **独立的编码任务**：ChatGPT 使用您的账号，在独立任务中处理代码仓库工作。您需要有权访问所选环境，以及任务涉及的所有需要身份验证的代码仓库。
- **后续工作**：如果同一 Slack 消息串中的相关请求使用同一账号运行，就可以在原环境中继续原来的编码任务。使用其他账号发起请求时，可能会启动独立的编码任务。如果需要使用其他环境，请发起新对话。

共享环境不会授予代码仓库访问权限，也不会共享您的个人凭据值。共享前，请检查[环境自身的配置值和已准备好的文件](../environments/cloud-environments.md#share-within-an-enterprise-workspace)，因为使用该环境的人可能有权访问这些内容。

如果没有符合条件的共享环境可用，请先解决环境或访问权限问题，再重试。有关如何访问服务，请参阅[连接到服务](../environments/cloud-environments.md#connect-to-services)和[环境变量与网络密钥](../environments/cloud-environments.md#configure-environment-variables-and-network-secrets)。

<a id="enterprise-data-controls"></a>

<a name="section-5"></a>

## 处理审批并检查结果

当请求需要您授权时，ChatGPT 可以向您显示一张私密审批卡片，其中包含**允许**和**拒绝**按钮。请先核对任务内容，并查看有哪些环境可选，再做决定。

任务启动时，ChatGPT 可以在原消息串中发布消息。如果**查看进度**和**取消**按钮可用，请求发起人会看到这些按钮。点击**查看进度**可打开任务并查看执行情况。频道中的回复不会自动授予所有频道成员访问该任务的权限。

ChatGPT 会将结果发回消息串。使用或合并结果前，请检查答复、所做的更改以及任务报告的检查情况。如需更正或进一步处理，请在消息串中提及 `@ChatGPT`。

<a name="section-6"></a>

## 数据使用、隐私和安全

有权访问 Slack 频道的人都可以阅读发布到该频道的回复。请让 ChatGPT 只分享适合这些人查看的信息。即使审批卡片是私密的，最终回复仍对有权访问该频道的人可见。

请勿在 Slack 提示词中包含密钥等机密信息。处理代码仓库工作时，请使用环境提供的凭据管理功能。请参阅[智能体安全](../environments/cloud-environments.md#agent-security)和[部署的访问边界](../enterprise/chatgpt-slack-and-teams.md#security-faq)，并遵守工作空间的数据和应用策略。

<a name="section-7"></a>

## 切换到 ChatGPT 应用

如果您之前使用 `@Codex`，请在管理员启用 ChatGPT 应用后，改用 `@ChatGPT` 发起新请求。如有连接或审批提示，请按提示操作。

<a name="section-8"></a>

## 使用提示与故障排查

- **没有回复**：请确认频道已启用 ChatGPT，并在消息中明确提及 `@ChatGPT`。请使用组织内部的频道，而非 Slack Connect 频道。
- **再次提示连接账号**：请确认 ChatGPT 已连接到您发起请求时所在的 Slack 工作空间，然后在同一消息串中重试。
- **没有符合条件的云端环境**：请确认环境已发布并共享给工作空间，且运行任务的账号具有所需的访问权限。个人云端环境不会出现在此流程中。
- **编码任务无法启动**：请让管理员确认您的工作空间支持云端委派，且已启用 Codex 云端。如果 Codex 云端已启用基于角色的访问控制，请检查部署使用的服务账号和您的账号是否都有 Codex 云端访问权限。另请检查您是否有权访问所选环境及其代码仓库。
- **需要使用其他环境**：请发起新对话，并指明您想使用的代码仓库或共享环境。
- **任务按钮不可用**：**查看进度**和**取消**按钮是否可用取决于部署配置，这些按钮供请求发起人使用。
- **消息串过长**：请在最新请求中简要说明相关问题、预期结果以及涉及的代码仓库，为任务提供足够的上下文。

---

[全书目录](../../CATALOG.md) · [上一章 · 共享与协作](../space/collaboration.md) · [下一章 · 认识 Sites](../sites.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/third-party/slack)
