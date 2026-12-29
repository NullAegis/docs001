# 服务账号

[全书目录](../../CATALOG.md) · [上一章 · 动态用户组](dynamic-groups.md) · [下一章 · 访问令牌](access-tokens.md)

<details>
<summary>本章目录</summary>

- [创建并设置服务账号](#section-12)
- [连接插件](#section-15)
- [创建访问令牌](#section-16)
- [分配角色和群组](#section-17)
- [无需登录即可运行 Codex](#section-18)
- [使用 SCIM 预配服务账号](#section-19)
- [使用管理 API 管理服务账号](#section-20)
- [保护和管理服务账号](#section-23)
- [相关文档](#section-24)

</details>

使用服务账号，您可以在整个组织中运行无需图形界面的 Codex 工作流，并按需扩大运行规模，无需依赖员工账号。每个持续集成（CI）运行器、定时作业或共享集成都有独立的 ChatGPT 工作空间身份。您可以像管理工作空间成员一样，为这些身份分配群组和角色、控制访问权限并审计活动。

只有工作空间所有者和管理员可以创建服务账号。他们可以授权其他人员或群组管理账号、配置插件或创建访问令牌。

只有按量付费方案支持服务账号。 

服务账号代表工作空间中的非个人身份。[个人访问令牌](access-tokens.md) 代表创建该令牌的工作空间成员。API 平台的项目服务账号和 API 密钥使用独立的项目访问权限和计费机制。

<a name="创建并设置服务账号"></a>

<a name="section-12"></a>

## 创建并设置服务账号

以下交互式演示以 GitHub 为例，展示如何创建账号、配置插件、创建令牌，以及分配群组和角色。

<a name="section-13"></a>

### Interactive walkthrough

Select the plus button, name your service account, and select Create.

Codex 企业版

<a name="section-14"></a>

### Service accounts

Create workspace-owned accounts for automated workflows that need their own access.

| Name | Status | Created by | Date added | Actions |
| --- | --- | --- | --- | --- |
|  | Active | Alex Kimalex@example.com | Jul 23, 2026 | |
|  | Active | Jordan Leejordan@example.com | Jul 18, 2026 | |
|  | Active | Sam Patelsam@example.com | Jul 8, 2026 | |

1/1

1. 在工作空间设置中打开[服务账号](https://chatgpt.com/admin/service-accounts) 。 
1. 选择加号（+）按钮，然后输入能说明账号用途的名称，例如 `release-automation`。 
1. 选择创建。 

<a name="连接插件"></a>

<a name="section-15"></a>

## 连接插件

请为服务账号单独配置插件。服务账号不会继承创建者的插件或已连接的应用。

1. 打开账号的插件部分，然后选择添加插件。 
1. 选择一个插件，并确认其状态显示为已配置或已启用。 

具有配置或管理者角色的人员可以设置插件。具有用户角色的人员没有此权限。

<a name="创建访问令牌"></a>

<a name="section-16"></a>

## 创建访问令牌

您可以在服务账号的详情页创建令牌。令牌代表服务账号，而非创建令牌的人员。

1. 打开账号详情页，选择创建令牌（位于访问令牌部分）。 
1. 为令牌命名，确认其权限范围为 Codex，然后选择有效期。 
1. 选择创建，并将令牌保存到密钥管理器中。 

完整令牌只显示一次。可选的有效期由工作空间策略决定。

<a name="分配角色和群组"></a>

<a name="section-17"></a>

## 分配角色和群组

与个人成员一样，服务账号可以获得工作空间角色并加入群组。请直接为服务账号分配访问权限，因为它不会继承创建者的权限。

要授权人员或群组管理账号，请选择共享，然后选择添加人员或群组，并分配角色：

| 共享账号角色 | 配置账号及其插件 | 创建服务账号访问令牌 |
| --- | --- | --- |
| 用户 | 否 | 是 |
| 配置 | 是 | 否 |
| 管理者 | 是 | 是 |

这些角色决定管理账号的人员可以执行哪些操作，与分配给服务账号本身的工作空间角色和群组相互独立。

具有配置或管理者角色的人员可以启用或停用账号。只有工作空间所有者和管理员可以创建、删除或共享账号。操作人员使用自己的 ChatGPT 账号登录后管理共享账号。

有关工作空间权限的更多信息，请参阅[角色和工作空间权限](roles-and-workspace-permissions.md) 。

<a name="无需登录即可运行-codex"></a>

<a name="section-18"></a>

## 无需登录即可运行 Codex

服务账号访问令牌要求使用 `0.142.0` 或更高版本的 Codex CLI。设置 `CODEX_ACCESS_TOKEN` 后，无需打开浏览器即可运行 Codex：

````
export CODEX_ACCESS_TOKEN="<service-account-access-token>"
codex exec --json "Inspect this repository and summarize its current state."
````

在 CI 中，请通过密钥管理器或运行器的密钥配置提供令牌。

要在受信任的机器上保存登录凭据，请通过标准输入传入令牌：

````
printf '%s' "$CODEX_ACCESS_TOKEN" | codex login --with-access-token
codex exec "Summarize the changes in the current branch."
````

这样会将凭据保存在本地。在共享或临时运行器上，请使用 `CODEX_ACCESS_TOKEN`，不要保存登录凭据。

<a name="使用-scim-预配服务账号"></a>

<a name="section-19"></a>

## 使用 SCIM 预配服务账号

如果您的工作空间支持通过跨域身份管理系统（SCIM）协议预配服务账号，请在身份提供商中将 `userType` 设置为 `ServiceAccount`：

````
{
  "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
  "userName": "svc-codex-release@company.example",
  "displayName": "Codex release automation",
  "active": true,
  "userType": "ServiceAccount"
}
````

将该身份分配到工作空间和所需群组，然后执行同步。身份提供商负责管理账号名称、群组成员资格和账号生命周期。您无法在 ChatGPT 中重命名或删除由 SCIM 管理的账号。请参阅[群组和预配](groups-and-provisioning.md) 。

<a name="使用管理-api-管理服务账号"></a>

<a name="section-20"></a>

## 使用管理 API 管理服务账号

如果您的工作空间有权使用 ChatGPT 管理 API，您可以使用该 API 的密钥管理账号、令牌和共享权限。读取操作需要 `chatgpt.enterprise.service_account.read` 权限，更改操作需要 `chatgpt.enterprise.service_account.write` 权限。服务账号令牌不能用于管理 API 请求的身份验证。

请查阅[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference) ，了解可用操作和当前的请求路径。

<a name="账号"></a>

<a name="section-21"></a>

### 账号

| 操作 | 方法 | 说明 |
| --- | --- | --- |
| 列出账号 | `GET` | 返回工作空间中的服务账号列表 |
| 创建账号 | `POST` | 使用指定名称创建服务账号 |
| 获取账号 | `GET` | 返回单个服务账号 |
| 启用或停用账号 | `PATCH` | 更新账号的 `enabled` 值 |
| 删除账号 | `DELETE` | 删除账号并撤销其令牌 |

使用 `POST /v1/manage/workspaces/{workspace_id}/service-accounts` 创建账号。更新账号时只能更改 `enabled`。

<a name="令牌"></a>

<a name="section-22"></a>

### 令牌

| 操作 | 方法 | 说明 |
| --- | --- | --- |
| 列出令牌 | `GET` | 返回账号的令牌元数据 |
| 创建令牌 | `POST` | 创建具有指定权限范围的访问令牌 |
| 撤销令牌 | `DELETE` | 永久撤销单个令牌 |

例如，以下请求体用于创建一个 30 天后过期的 Codex 令牌：

````
{
  "name": "production-release-runner",
  "ttl": 2592000,
  "scopes": ["chatgpt.workspace.feature.allow-codex-local-access.access"]
}
````

`ttl` 表示令牌的有效期，单位为秒。如果为令牌指定有效期，则有效期必须短于一年，并符合工作空间的令牌有效期策略。API 仅在创建令牌时返回完整的 `access_token`。

管理 API 还可以列出、添加、更新和移除共享账号的访问权限。角色值为 `manager`、`configurer` 和 `user`。其中，`configurer` 在 ChatGPT 中显示为配置。

<a name="保护和管理服务账号"></a>

<a name="section-23"></a>

## 保护和管理服务账号

- 仅分配工作流所需的角色、群组、插件和连接。 
- 将令牌存储在密钥管理器中，并使用受信任的运行器。 
- 不要将凭据写入日志、发送到聊天中或提交到版本控制系统。 
- 为令牌设置到期时间，并定期审查账号的访问权限和活动记录。 
- 轮换令牌时，先创建新令牌，更新工作流并验证访问是否正常，然后在工作空间中或通过管理 API 撤销旧令牌。 
- 立即撤销已泄露的令牌，并调查账号的近期活动。 
- 在工作空间中或通过管理 API 停用或删除不再使用的账号。这两种操作都会撤销该账号所有仍然有效的令牌。停用的账号可以重新启用并使用新令牌。删除操作无法撤销。 

运行记录归属于服务账号。您还可以通过工作空间中可用的分析数据和审计记录，确定谁创建了令牌或更改了账号设置。请查阅[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference) ，确认涵盖哪些事件。

<a name="相关文档"></a>

<a name="section-24"></a>

## 相关文档

- [身份验证](../auth.md)  
- [个人访问令牌](access-tokens.md)  
- [角色和工作空间权限](roles-and-workspace-permissions.md)  
- [群组和预配](groups-and-provisioning.md)  
- [治理](governance.md)  
- [合规 API 和审计事件](compliance-api.md)  
- [非交互模式](../non-interactive-mode.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 动态用户组](dynamic-groups.md) · [下一章 · 访问令牌](access-tokens.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/service-accounts)
