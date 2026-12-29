# 用户组与预配

[全书目录](../../CATALOG.md) · [上一章 · 用户生命周期](user-lifecycle.md) · [下一章 · 动态用户组](dynamic-groups.md)

<details>
<summary>本章目录</summary>

- [比较群组成员资格的来源](#section-1)
- [了解群组的访问权限边界](#section-3)
- [使用最新的设置流程](#section-5)
- [相关文档](#section-7)

</details>

您可以在 ChatGPT 工作空间中按群组组织成员，并为群组分配自定义角色。群组成员资格不能替代席位分配，也不会自动授予工作空间功能权限、覆盖本地运行时策略或赋予成员访问平台 API 或已连接系统的权限。

有关完整的访问控制模型，请参阅[角色与工作空间权限](roles-and-workspace-permissions.md)。

<a name="section-1"></a>

## 比较群组成员资格的来源

您可以将有相同访问需求的人员归入同一群组，例如参与试点的人员、负责工作空间运维的人员，或需要使用同一项受支持功能的成员。

<a name="section-2"></a>

### 为有相同访问需求的人员创建群组

工作空间所有者和管理员可以创建和管理群组。如果人数较少或只需临时组建群组，可以创建手动管理的群组。如果成员名单应与组织目录保持一致，可以从身份提供商同步现有群组。如果需要根据 SCIM 用户属性按规则确定成员资格，请使用动态群组。

每个群组的成员资格都由一个权威来源决定：

| 群组类型 | 成员资格来源 | 适用情况 |
| ------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------- |
| 手动管理 | ChatGPT 工作空间管理后台 | 群组规模较小、仅临时使用，或不通过目录同步来管理 |
| 由身份提供商管理 | 通过 SCIM 同步的身份提供商目录 | 成员名单应与组织目录保持一致，并遵循组织的成员移除流程 |
| 动态群组 | 根据 SCIM 用户属性判断成员资格的规则 | 成员资格应由部门或所在地等属性决定 |

动态群组会根据您在 ChatGPT 管理后台定义的规则检查 SCIM 用户属性。有关设置步骤和支持的属性，请参阅[动态群组](dynamic-groups.md)。

手动管理的群组与由身份提供商管理的群组可以共存。对于由身份提供商管理的群组，成员资格由身份提供商决定，后续预配更新可能会覆盖您在工作空间中所做的更改。有关当前 SCIM 预配机制和设置步骤，请以帮助中心的说明为准。

<a name="section-3"></a>

## 了解群组的访问权限边界

加入群组本身不会赋予成员使用工作空间功能的权限。

<a name="section-4"></a>

### 为群组分配适当的权限

工作空间所有者可以将自定义角色分配给群组，也可以在支持直接分配时将角色分配给成员。成员拥有其各个普通角色授予的全部权限。锁定模式的限制、席位类型和产品使用资格要求仍然适用。请参阅[角色权限如何合并](roles-and-workspace-permissions.md#set-the-workspace-default-then-create-targeted-custom-roles)。

SCIM 用于预配工作空间成员资格并将成员分配到群组。它不会授予 GitHub、Google Drive、Slack 或其他已连接系统中的权限，也不能替代本地运行时要求或平台 API 的组织访问权限。

工作空间中基于角色的访问控制（RBAC）和本地运行时要求由不同的系统控制。同一个群组可能与两者都有关，但请勿根据群组在工作空间中的排列顺序推断托管要求的匹配规则或优先级。有关配置的下发方式及其在本地的优先级规则，请参阅[托管配置](managed-configuration.md)。

<a name="section-5"></a>

## 使用最新的设置流程

工作空间的管理方式可能会变化。有关当前界面的操作步骤、功能可用性和限制，请参阅以下文档：

- [管理成员、席位类型、角色和访问权限](https://help.openai.com/en/articles/8266401-managing-members-seat-types-roles-and-access-in-chatgpt-enterprise)
- [管理群组](https://help.openai.com/en/articles/9083985-group-permissions-in-gpts)
- [SCIM 集成常见问题](https://help.openai.com/en/articles/10011769-openai-platform-scim-integration-faq)
- [管理工作空间设置](https://help.openai.com/en/articles/8411955)

<a name="section-6"></a>

### 核实入职、调岗和离职人员的访问权限

- **入职人员：** 如有待接受的工作空间邀请，请确认成员已接受邀请。核实成员已获分配预期的席位、已加入相应群组，并拥有预期的权限且能够使用相应的受支持功能。
- **调岗人员：** 在决定群组成员资格的权威来源中更新成员信息，并核实成员通过所有适用角色实际获得的权限。
- **离职人员：** 对于通过 SCIM 管理的成员，请通过身份提供商撤销其访问权限，并确认该成员已无法访问工作空间。如果仅从工作空间中移除该成员，后续同步可能会恢复其访问权限。

<a name="section-7"></a>

## 相关文档

- [用户生命周期管理](user-lifecycle.md)
- [身份验证](../auth.md)
- [角色与工作空间权限](roles-and-workspace-permissions.md)
- [托管配置](managed-configuration.md)
- [管理员部署指南](admin-setup.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 用户生命周期](user-lifecycle.md) · [下一章 · 动态用户组](dynamic-groups.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/groups-and-provisioning)
