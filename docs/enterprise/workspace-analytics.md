# 工作区分析

[全书目录](../../CATALOG.md) · [上一章 · 用量洞察](usage-insights.md) · [下一章 · 分析 API](analytics-api.md)

<details>
<summary>本章目录</summary>

- [选择报告工具](#section-1)
- [查看 ChatGPT 工作空间分析](#section-2)
- [查看 Codex 分析](#section-4)
- [解读报告数据](#section-5)

</details>

使用 ChatGPT 工作空间分析了解整个工作空间的产品采用情况。要专门查看 Codex 的使用情况，请使用 Codex 分析。要通过程序获取汇总数据，请使用分析 API。要获取可供审计的记录，请使用合规 API。

这些报告工具不会授予产品访问权限，也不会设置运行时策略。有关管理权限的范围，请参阅[角色与工作空间权限](roles-and-workspace-permissions.md)。

<a name="section-1"></a>

## 选择报告工具

| 报告工具 | 用途 | 权威说明 |
| --- | --- | --- |
| ChatGPT 工作空间分析 | 交互式查看整个工作空间的产品采用情况和用户参与度 | [帮助中心的工作空间分析指南](https://help.openai.com/en/articles/10875114) |
| Codex 分析 | 交互式查看 Codex 的采用情况和使用活动 | 需要登录的 [Codex 分析仪表板](https://admin.openai.com/analytics/codex) |
| 分析 API | 通过程序获取 Codex 汇总报告 | 以 [Codex 分析 API 参考文档](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Enterprise%20Analytics)为准 |
| 合规 API | 获取用于审计、安全、法律事务和调查的记录 | 以[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference)为准 |

<a name="section-2"></a>

## 查看 ChatGPT 工作空间分析

通过 ChatGPT 工作空间分析，您可以交互式查看工作空间中受支持功能的采用情况和用户参与度。功能可用性、角色、仪表板栏目、数据时效性、隐私处理方式和导出格式都可能变化。有关当前的覆盖范围和操作步骤，请参阅[适用于 ChatGPT Enterprise 和 ChatGPT Edu 的工作空间分析](https://help.openai.com/en/articles/10875114)。

请将下载的报告视为可识别个人身份的组织数据。处理报告时，请遵循组织的访问、存储和保留政策。不要假定导出数据与仪表板上的汇总数据具有相同的隐私特性。

<a name="section-3"></a>

### 在合并视图中查看聊天和工作模式的使用情况

在**管理控制台 > 权限**中，找到已保存的预览设置，查看其下方是否有**试用整合聊天和工作模式的全新管理体验**选项。如果有，请选择该选项，即可预览报告，无需让成员加入 Beta 测试。在横幅中选择**查看使用情况概览**，然后打开**聊天**。

在**每日活跃用户数**下，选择**按类型分组**，比较**非智能体聊天**（即时）和**智能体聊天**（更高的推理强度）的使用情况。

如果成员在同一天使用了两种模式，则可能同时计入两个组。将两组人数相加可能会高估去重后的用户数。要查看 Codex 使用活动，请打开 **Codex** 选项卡。

这些统计数字反映的是使用活动。要估算费用，请查看[您的订阅方案如何对每个请求计费](chatgpt-work-usage-and-cost.md#explain-usage-in-the-combined-composer)。

<a name="section-4"></a>

## 查看 Codex 分析

[Codex 分析仪表板](https://admin.openai.com/analytics/codex)需要登录，专门提供 Codex 报告。您可以在仪表板中交互式探索数据，但请勿将其作为固定的数据模式规范。仪表板的类别、字段、筛选条件和导出格式都可能变化，即使本页尚未更新。

有关如何使用洞察仪表板，请参阅[使用情况洞察](usage-insights.md)。您可以浏览“用例”和“任务”，将活动量与用量和覆盖范围进行比较，并打开相应类别查看详情。

要自动生成报告，请使用[分析 API](analytics-api.md)，并遵循其 API 参考文档中的规范。要获取可供审计的记录，请使用[合规 API](compliance-api.md)。

<a name="section-5"></a>

## 解读报告数据

解读数据时，请注意以下几点：

- ChatGPT 工作空间分析与 Codex 分析涵盖的产品范围不同。
- 汇总分析数据与审计记录的用途不同，各有相应的规范。
- 分析数据反映使用活动，不会授予访问权限，也不会更改运行时权限。
- [ChatGPT 使用限额和支出控制](usage-limits.md)是工作空间的另一组独立限制，具体取决于订阅方案。

---

[全书目录](../../CATALOG.md) · [上一章 · 用量洞察](usage-insights.md) · [下一章 · 分析 API](analytics-api.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/workspace-analytics)
