# 动态用户组

[全书目录](../../CATALOG.md) · [上一章 · 用户组与预配](groups-and-provisioning.md) · [下一章 · 服务账号](service-accounts.md)

<details>
<summary>本章目录</summary>

- [开始之前](#section-1)
- [创建动态群组](#section-2)
- [编辑成员资格规则](#section-3)
- [重新同步群组成员](#section-4)
- [查看成员的 SCIM 属性](#section-5)
- [支持的 SCIM 属性](#section-6)
- [相关文档](#section-7)

</details>

动态群组根据身份提供商通过 SCIM 发送的用户属性对工作空间成员进行分组。您可以使用部门、地点等受支持的属性来定义成员资格规则。属性发生变化时，群组会自动添加符合规则的成员，并移除不再符合规则的成员。

例如，您可以创建一个动态群组，纳入部门为 Engineering 且地点为 London 的成员。您在 ChatGPT 管理后台管理规则，用户属性则由身份提供商提供。

<a name="section-1"></a>

## 开始之前

- 以工作空间所有者或管理员的身份登录支持动态群组的工作空间。
- 为工作空间配置 SCIM 预配，并确认身份提供商会发送您要使用的属性。
- 选择与身份提供商发送的值相匹配的属性值。有关支持的属性及其在有效载荷中的路径，请参阅本指南中的属性表。

群组成员资格与功能权限分别管理。成员的访问权限仍取决于其适用角色、席位类型和产品使用资格。有关访问权限模型，请参阅[群组与预配](groups-and-provisioning.md)。

<a name="section-2"></a>

## 创建动态群组

1. 打开 [ChatGPT 管理后台](https://admin.openai.com/)，然后选择您的工作空间。
2. 在**身份与访问**下，选择**群组与角色**。
3. 选择**创建群组**（可通过 **+** 按钮打开菜单）。
4. 输入群组名称，例如 **Demo**，启用**动态群组**，然后选择**下一步**。

![创建 Demo 群组时已启用“动态群组”选项](../images/b552987cc261d210b97ae365.webp)

5. 在**添加成员资格规则**下，选择**属性**和**运算符**，并指定**值**。本例中，选择 **department** 和**等于**，然后输入 **Engineering**。
6. 选择**添加条件**以添加另一条规则。本例中，选择 **location** 和**等于**，然后输入 **London**。

成员必须满足**所有条件**。在以下示例中，成员的部门必须为 Engineering，**并且**地点必须为 London。

![成员资格规则要求部门为 Engineering 且地点为 London](../images/68453a4da1023f493674e44b.webp)

7. 选择**创建**。打开群组的**设置**选项卡，查看群组名称和成员资格规则。

![Demo 群组的设置中显示了已保存的动态成员资格规则和“重新同步”按钮](../images/ec2025b782c1a2d0c13d2124.webp)

创建群组时，系统会保存其成员资格规则。选择**重新同步**，将这些规则应用于工作空间的现有成员。

<a name="section-3"></a>

## 编辑成员资格规则

要更改动态群组的成员资格条件，请按以下步骤操作：

1. 打开群组并选择**设置**。
2. 编辑成员资格规则，然后选择**保存更改**。
3. 选择**重新同步**，将已保存的规则应用于工作空间的现有成员。

**保存更改**只保存规则，不会启动重新同步。**重新同步**使用已保存的规则。如果还有未保存的更改，此选项将不可用。

<a name="section-4"></a>

## 重新同步群组成员

选择**重新同步**后，系统会根据群组的当前规则和工作空间中已有的 SCIM 属性，重新判断哪些成员符合入组条件。

1. 打开动态群组并选择**设置**。
2. 在**成员资格规则**中，选择**重新同步**。
3. 在**正在同步群组成员**状态面板中查看进度。同步任务排队时，面板可能会显示**距离开始**及倒计时，提示还有多久开始处理。您可以折叠面板，也可以在**取消同步**选项可用时选择该选项。
4. 处理完成后，打开**群组成员**查看结果。

![“正在同步群组成员”面板中显示了倒计时和“取消同步”控件](../images/7395fb7a1caef3b6c63c1273.webp)

同步期间，成员资格规则控件不可用。取消同步可能导致只有部分成员的资格得到更新。如果您修改了规则，请先保存更改，再选择**重新同步**以应用已保存的规则。如果某位应当入组的成员未出现在群组中，请检查工作空间是否已收到该成员的 SCIM 属性，以及属性值是否满足每一项条件。

<a name="section-5"></a>

## 查看成员的 SCIM 属性

在成员的个人资料卡中，您可以查看工作空间中已有的 SCIM 属性值，并将这些值与动态群组的成员资格规则进行比较。

1. 在**身份与访问**下，选择**成员**。
2. 按姓名或电子邮件地址搜索成员，然后选择该成员的姓名以打开个人资料卡。
3. 查看 **SCIM 属性**表，其中列出了每个可用属性及其值。

以下示例展示了一名测试成员的 SCIM 属性值，包括 `department`、`title` 和 `costCenter`。

![成员个人资料卡显示了 SCIM 属性名称和值，成员姓名、电子邮件地址和群组名称已遮盖](../images/2507b2111fe7579667bbd31c.webp)

<a name="section-6"></a>

## 支持的 SCIM 属性

下表列出了支持的属性名称，以及系统可从用户有效载荷中识别的对应字段。表中所有属性均为字符串类型，包括 `isAdmin`。

单独的字段名表示顶层字段。以 `/` 开头的路径表示指定 SCIM 扩展对象中的字段。例如，`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/department` 指的是 `department` 字段，该字段位于 `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User` 对象中。

| 属性名称 | SCIM 有效载荷中可识别的字段 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `department` | `department`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/department`<br />`/urn:scim:schemas:extension:enterprise:1.0/department`<br />`/urn:scim:schemas:extension:enterprise:2.0/department` |
| `title` | `title` |
| `manager` | `manager`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/manager/value`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/manager/displayName`<br />`/urn:scim:schemas:extension:enterprise:1.0/manager/value`<br />`/urn:scim:schemas:extension:enterprise:1.0/manager/displayName`<br />`/urn:scim:schemas:extension:enterprise:2.0/manager/value`<br />`/urn:scim:schemas:extension:enterprise:2.0/manager/displayName` |
| `costCenter` | `costCenter`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/costCenter`<br />`/urn:scim:schemas:extension:enterprise:1.0/costCenter` |
| `division` | `division`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/division`<br />`/urn:scim:schemas:extension:enterprise:1.0/division` |
| `organization` | `organization`<br />`/urn:ietf:params:scim:schemas:extension:enterprise:2.0:User/organization`<br />`/urn:scim:schemas:extension:enterprise:1.0/organization` |
| `userType` | `userType` |
| `country` | `country` |
| `isAdmin` | `isAdmin` |
| `location` | `location` |

对于 `manager`，系统可以识别同名顶层字段，也可以识别扩展对象中嵌套的 `value` 或 `displayName` 字段。对于 `country`，请发送表中所示的顶层字段。

<a name="section-7"></a>

## 相关文档

- [群组与预配](groups-and-provisioning.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 用户组与预配](groups-and-provisioning.md) · [下一章 · 服务账号](service-accounts.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/dynamic-groups)
