# GitLab 合并请求

[全书目录](../../CATALOG.md) · [上一章 · GitHub 拉取请求](github.md) · [下一章 · 在 Linear 使用 Codex](linear.md)

<details>
<summary>本章目录</summary>

- [开始之前](#section-1)
- [设置 Codex 代码审查](#section-2)
- [请求 Codex 审查](#section-11)
- [启用自动审查](#section-12)
- [自定义 Codex 审查的内容](#section-13)
- [处理审查发现的问题](#section-14)
- [向 Codex 分配其他任务](#section-15)
- [排查代码审查问题](#section-16)

</details>

使用 Codex 代码审查，您可以为 GitLab 合并请求增加一轮专注于重要问题的审查。Codex 会检查合并请求中的代码差异，遵循代码仓库中的指引，并以 GitLab 的标准代码审查形式指出严重问题。

GitLab 代码审查集成目前处于测试阶段，适用于所有 ChatGPT 套餐。该集成在 Codex 云端运行。本次测试尚未提供桌面应用中用于 GitHub 的代码仓库操作，例如**创建 pull request**。

[创建云端环境](../environments/cloud-environments.md)时，如果代码仓库选择器中出现 GitLab，请从 GitLab.com 选择一个已连接的账户有权访问的项目。要从 GitLab 触发任务或审查，请按下文说明配置 webhook。

<a name="section-1"></a>

## 开始之前

请确认您已具备以下条件：

- 已连接 GitLab 账户。对于 GitLab.com，请按[标准连接流程](https://help.openai.com/articles/20001486)操作。对于自托管 GitLab 或 GitLab Dedicated 实例，需要[由工作空间管理员设置模板](https://help.openai.com/articles/20001487)。
- 如果您希望 Codex 遵循代码仓库专用的审查指引，请准备一个 `AGENTS.md` 文件。

<a name="section-2"></a>

## 设置 Codex 代码审查

<a name="section-3"></a>

### 设置 GitLab 连接和 Codex 的审查身份

如果您使用 GitLab.com，请先[在 ChatGPT 中连接 GitLab](https://help.openai.com/articles/20001486)，再在 Codex 中连接您的 GitLab 账户。如果您使用自托管 GitLab 或 GitLab Dedicated，每位审查者都应在[工作空间管理员模板](https://help.openai.com/articles/20001487)发布后连接自己的账户。

对于自托管 GitLab 或 GitLab Dedicated，请打开 **Codex 云端** → **设置** → [**连接器**](https://chatgpt.com/codex/cloud/settings/connectors)。工作空间管理员可以让 Codex 创建服务账户，也可以保存现有服务账户的个人访问令牌。

<a name="section-4"></a>

#### 让 Codex 创建账户

在 **Codex 云端** → **设置** → **连接器**中，选择自托管 GitLab 或 GitLab Dedicated 主机对应的应用，再依次选择**设置服务账户** → **创建服务账户**。执行设置的工作空间管理员必须拥有该 GitLab 实例的管理员权限。选择**选定的群组**或**仅限选定的项目**，然后指定 Codex 的工作范围并创建账户。选择群组时，服务账户会获得每个选定群组的开发者权限，群组下的项目和子群组会继承该权限。选择项目时，服务账户仅获得所选项目的开发者权限。Codex 将创建名为 ChatGPT Codex Connector 的实例服务账户，并为其创建具有 `api` 作用域的个人访问令牌。

<a name="section-5"></a>

#### 使用现有账户

在 GitLab 中创建或选择一个服务账户，仅在需要 Codex 执行操作的群组或项目中授予该账户开发者权限。在**服务账户**页面选择该账户，然后依次选择**管理访问令牌** → **添加新令牌**，以[创建个人访问令牌](https://docs.gitlab.com/user/profile/service_accounts/#create-a-personal-access-token-for-a-service-account)。将作用域设为 `api`，并将到期日期设在至少 30 天后。返回 Codex，选择**使用现有服务账户**，粘贴令牌，然后选择**保存令牌**。令牌会加密保存，之后不会再显示。

<a name="section-6"></a>

#### 管理服务账户令牌

工作空间管理员可以在 **Codex 云端** → **设置** → **连接器**中管理服务账户。对于 Codex 创建的账户，管理员可以撤销当前令牌并生成新令牌。对于现有账户，管理员可以在 Codex 中替换或移除已保存的令牌，并在需要时另行前往 GitLab 撤销令牌。配置有效令牌后，Codex 才能响应 GitLab 活动。

<a name="section-7"></a>

### 选择将 GitLab 活动发送到 Codex 的方式

<a name="section-8"></a>

#### 为编码任务或项目专用配置创建项目环境

如果您希望 Codex 为某个项目编写或执行代码，例如编辑文件、提交更改或向合并请求分支推送更新，请在 **Codex 云端** → **设置** → **环境**中选择相应的 GitLab 项目，并创建项目环境。如果审查依赖项目专用的密钥、网络访问权限或设置命令，也需要创建项目环境。

对于 GitLab.com，启用 Codex 审查也需要项目环境。

创建环境时，开启**允许 GitLab 活动触发 Codex**，以安装项目 webhook，将合并请求、评论和议题事件发送到 Codex。创建项目 webhook 需要维护者、所有者或管理员权限，也可以使用有权管理项目 webhook 的自定义角色。项目和群组 webhook 的签名功能要求使用 GitLab 19.0 或更高版本。如果您使用自托管 GitLab 19.0，请确认已启用 `webhook_signing_token` 功能标志。该标志默认启用，已在 GitLab 19.1 中移除。

<a name="section-9"></a>

#### 为整个 GitLab 群组的项目启用活动以支持 Codex 审查

对于自托管 GitLab 或 GitLab Dedicated，工作空间管理员可以打开**环境** → **GitLab 活动** → **管理群组**，为某个群组及其子群组启用 Codex 审查。Codex 将安装一个群组 webhook，覆盖该群组下的所有项目。已连接的 GitLab 用户必须是群组所有者。群组 webhook 要求使用 GitLab Premium 或 Ultimate 套餐，且 GitLab 版本必须为 19.0 或更高版本。

启用群组活动后即可进行代码审查，但不会自动创建项目环境。要运行 GitLab 触发的编码任务，例如编辑文件、运行命令、提交更改或向合并请求推送更新，请创建项目环境。

<a name="section-10"></a>

### 配置代码审查策略

在 [Codex 审查设置](https://chatgpt.com/settings/code-review?provider=gitlab)中配置代码审查策略。选择您的代码仓库，然后在**审查代码**下开启**自动审查**。通过**审查**选择要审查哪些人的合并请求，通过**触发条件**选择何时运行审查。代码仓库设置可以覆盖个人默认设置。

<a name="section-11"></a>

## 请求 Codex 审查

1. 在合并请求的评论中输入 `@codex review`。
2. 等待 Codex 用 👀 回应并发布审查结果。

Codex 会像团队成员一样，在合并请求中发起 GitLab 讨论并发表评论。默认情况下，手动请求的审查可以指出 P0、P1 和 P2 级问题，自动审查则重点关注 P0 和 P1 级问题。

<a name="section-12"></a>

## 启用自动审查

要自动审查符合条件的合并请求，请在 Codex 设置中开启**自动审查**，选择 GitLab 代码仓库策略，再选择触发条件：**创建合并请求时**、**每次推送时**或**智能触发（实验性）**。当合并请求事件符合所选策略和触发条件时，Codex 会自动运行，无需发表 `@codex review` 评论。

必须通过项目 webhook 或上级群组的 webhook 启用 GitLab 活动。对于自托管 GitLab 或 GitLab Dedicated，所配置的服务账户还必须有权向项目写回结果。如果已配置项目环境，Codex 会使用该环境。如果上级群组已启用活动，其下各级项目都会继承这一设置。

<a name="section-13"></a>

## 自定义 Codex 审查的内容

Codex 会在代码仓库中查找 `AGENTS.md` 文件，并遵循适用的代码审查规则。请在距离规则所适用的代码最近的文件中添加 `## Code Review Rules` 一节。必要时，可用 `###` 标题将相关检查项归为一组。

例如，生成实验报告的服务可以使用以下规则，避免用户接触实验后的行为影响哪些用户被纳入比较：

```md
## Code Review Rules

### 实验分组

- 比较不同实验处理的效果时，不要根据用户接触实验后的行为（包括转化或留存）筛选用户。
  安全做法：根据实验分配或曝光记录确定各组成员，将转化作为实验结果报告。
```

将适用于整个代码仓库的规则写入根目录的 `AGENTS.md`，将特定服务的规则写入相应子目录下的文件，例如 `services/experiment_reporting/AGENTS.md`。对于每个发生更改的文件，Codex 会同时遵循根目录的指引和适用于该文件的更具体指引，因此无关更改无需附带特定服务的上下文。

可以先写两三条简明的规则，涵盖审查者经常需要解释的检查项。编写规则时：

- **关注代码仓库中特有且影响重大的行为。** 说明需要指出哪些兼容性约束、数据边界或不安全的副作用，以及它们为何重要。
- **说明安全做法或例外情况。** 提供足够的上下文，让 Codex 能区分真正的问题和预期行为。
- **明确规则的适用范围，让规则长期有效。** 优先描述预期结果，避免依赖可能变动的函数名，并将指引放在靠近相关代码的位置。
- **将机械性检查交给 CI。** 格式检查、静态代码检查等结果确定的检查无需写入审查规则。

打开一个有代表性的合并请求，并使用 `@codex review` 请求审查。根据审查发现的问题和收到的反馈调整规则。对于经常产生无关提示的指引，请缩小其适用范围或将其移除。

代码审查规则为 Codex 提供指引，不能替代测试、分支保护或必要的审批。

如果您希望某次审查重点关注特定问题，可以在合并请求评论中说明：

`@codex review 请重点检查数据库迁移中是否存在问题`

<a name="section-14"></a>

## 处理审查发现的问题

要让 Codex 修复审查发现的问题，必须有**已配置的项目环境**。仅启用群组活动可以进行审查，但无法运行编码任务。如果项目已有环境，您可以在同一合并请求中再发一条评论，让 Codex 修复问题：

```md
@codex 请修复这个 P1 级问题
```

Codex 会以该合并请求为上下文启动一个[旧版云端聊天](../environments/cloud-environment.md)，并可在权限允许时将修复推送到该分支。

<a name="section-15"></a>

## 向 Codex 分配其他任务

其他编码任务也需要**已配置的项目环境**。仅启用群组活动只能进行审查。如果您在评论中提及 `@codex` 并输入 `review` 以外的内容，Codex 会启动一个[旧版云端聊天](../environments/cloud-environment.md)，以您的合并请求为上下文。

```md
@codex 请修复导致 CI 失败的问题
```

<a name="section-16"></a>

## 排查代码审查问题

如果 Codex 没有回应或发布审查结果：

- 确认已选择正确的 GitLab 应用。如果您使用项目专用配置，请确认该项目已配置预期的 Codex 云端环境。
- 确认已为项目或其上级群组启用活动。在 GitLab 中查看 **Webhooks** → [**近期事件**](https://docs.gitlab.com/user/project/integrations/webhooks/)，验证合并请求和评论事件是否已成功送达。
- 对于自托管 GitLab 或 GitLab Dedicated，请确认项目或群组 webhook 已签名、已启用 SSL 验证，且实例运行的是 GitLab 19.0 或更高版本。如果您使用自托管 GitLab 19.0，请确认已启用 `webhook_signing_token` 功能标志，并修复因投递失败而被自动停用的 webhook。
- 对于自托管 GitLab 或 GitLab Dedicated，如果使用现有服务账户的个人访问令牌，请确认令牌有效且具有 `api` 作用域。如果服务账户由 Codex 创建，请确认已在 [Codex 连接器设置](https://chatgpt.com/codex/cloud/settings/connectors)中正确配置该账户，并已为项目或群组启用活动。
- 对于自托管 GitLab 或 GitLab Dedicated，除了检查已连接的 GitLab 用户外，还要确认工作空间服务账户对项目或其上级群组拥有开发者权限，以便 Codex 发布审查结果和表情回应。成员资格可以继承，但活动设置与服务账户权限是分开管理的。
- 确认已启用**代码审查**或**自动审查**，且合并请求符合代码仓库策略和触发条件。
- 使用 `@codex review`。

---

[全书目录](../../CATALOG.md) · [上一章 · GitHub 拉取请求](github.md) · [下一章 · 在 Linear 使用 Codex](linear.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/third-party/gitlab)
