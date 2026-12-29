# 治理

[全书目录](../../CATALOG.md) · [上一章 · 安全管理](../security-administration.md) · [下一章 · 智能体安全](agent-security.md)

<details>
<summary>本章目录</summary>

- [访问管理工具和文档](#section-1)
- [分析仪表板](#section-2)
- [相关的 ChatGPT 用量控制](#section-3)
- [分析 API](#section-4)
- [合规 API](#section-5)
- [相关文档](#section-6)

</details>

Codex 活动治理涵盖交互式分析、通过程序生成报表、相关的 ChatGPT 用量控制以及审计记录。分析数据和合规数据各有用途，请根据您要解决的问题选择相应的工具。

<a id="governance-and-observability"></a>
<a id="ways-to-track-codex-usage"></a>

| 如果您需要 | 请先查看 |
| ------------------------------------------------------- | ------------------------------------------------------------------------- |
| 了解 ChatGPT 的整体采用情况 | [工作空间分析](workspace-analytics.md) |
| 以交互方式查看 Codex 的采用情况和活动 | [Codex 分析](governance.md#section-2) |
| 将 Codex 汇总报表数据导入其他系统 | [分析 API](analytics-api.md) |
| 导出记录以供审计或调查 | [合规 API](compliance-api.md) |
| 查看当前套餐支持的 ChatGPT 工作空间额度控制 | [ChatGPT 用量限制与支出控制](usage-limits.md) |

<a name="section-1"></a>

## 访问管理工具和文档

- 打开[工作空间分析](https://chatgpt.com/admin/usage)，以交互方式查看工作空间报表。[工作空间分析指南](https://help.openai.com/en/articles/10875114-workspace-analytics-for-chatgpt-enterprise-and-edu)介绍了当前支持的角色和视图。
- 如果您需要通过程序定期生成报表，请打开 [Codex 分析 API 参考文档](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Enterprise%20Analytics)。
- 如需集成审计和调查工具，请打开[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference)和[合规平台指南](https://help.openai.com/en/articles/9261474-compliance-api-for-chatgpt-enterprise-edu-and-chatgpt-for-teachers)。

例如，您可以通过工作空间分析快速查看采用情况，通过分析 API 将 Codex 汇总报表数据导入商业智能系统，或通过合规 API 将可供审计的记录发送到 SIEM 系统或电子证据开示工作流。

<a name="section-2"></a>

## 分析仪表板

<a id="dashboard-views"></a>
<a id="data-export"></a>

ChatGPT 提供覆盖整个工作空间的分析数据，便于了解整体采用情况和用户参与情况。Codex 分析专注于 Codex 活动。两者都提供交互式报表，不提供原始审计日志。

请参阅[工作空间分析](workspace-analytics.md)，比较这两种分析工具，并查找由各自负责团队维护的最新资料。您也可以直接打开[工作空间分析](https://chatgpt.com/admin/usage)。仪表板上的标签和下载报表中的字段可能随产品更新而变化，请勿将其用作报表集成的长期接口约定。

<a name="section-3"></a>

## 相关的 ChatGPT 用量控制

ChatGPT 工作空间的用量控制独立于分析功能，也不用于配置功能使用权限。视套餐而定，符合条件的 Codex 活动可能会消耗 ChatGPT 工作空间额度。达到用量上限后，相关功能可能会暂停使用。这些控制项既不为 Codex 设定统一的用量上限，也不管理平台 API 的计费。

有关这些控制项的适用范围和帮助中心的最新资料，请参阅 [ChatGPT 用量限制与支出控制](usage-limits.md)。

<a name="section-4"></a>

## 分析 API

<a id="what-it-measures"></a>
<a id="endpoints"></a>
<a id="usage"></a>
<a id="code-review-activity"></a>
<a id="user-engagement-with-code-review"></a>
<a id="how-it-works"></a>
<a id="common-use-cases"></a>

您可以通过分析 API 以编程方式获取 Codex 汇总报表数据。该 API 适用于数据仓库、商业智能系统，以及不宜依赖交互式仪表板的内部报表。

有关访问要求、路由、数据模式、字段、报表时间范围和分页方式，请查阅 API 参考文档。[分析 API](analytics-api.md) 页面提供集成指南和参考文档链接。

<a name="section-5"></a>

## 合规 API

通过工作云端访问本地计算机时，合规 API 提供与工作云端相同的支持，相关记录归入 `conversation_message` 和 `codex_log`。本地执行会另行生成 OpenTelemetry（OTel）事件，您可以配置 OTel 收集器端点来收集这些事件。请在受支持的审计和调查工作流中使用这些记录，并单独查看采用情况报表。

策略自动化。请使用策略 API 管理全局设置，并在智能体安全管理界面中管理本地设置和 Codex 云端设置。迁移后，现有的全局设置 API 工作流仍然可用。请测试脚本和 Terraform 集成，并确认策略分配和策略顺序均未发生变化。请将策略自动化与报表集成分开检查。

基于钩子的审计。如果您的工作空间已启用此功能，可以使用管理员定义的 MCP 钩子。这些钩子在云端协调器（编排器）上运行，处理受支持的生命周期事件和工具事件。在替换现有审计工作流之前，请测试回调连接、事件覆盖范围以及发生故障时的行为。请单独检查这些记录，并另行核实合规 API 的覆盖范围。

有关支持的记录类型，以及合规 API 记录、本地遥测数据和基于钩子的日志记录之间的区别，请参阅[合规 API 和审计事件](compliance-api.md#audit-records-for-local-computer-access-with-work-cloud)。仅凭可查看的对话，无法确认所有本地操作均有记录。

<a id="what-it-measures-1"></a>
<a id="what-you-can-export"></a>
<a id="activity-logs"></a>
<a id="metadata-for-audit-and-investigation"></a>
<a id="common-use-cases-1"></a>
<a id="what-it-does-not-provide"></a>

对于需要可审计记录的安全、法务和治理工作流，请使用合规 API。该 API 不提供用于衡量采用情况或生产效率的仪表板。

有关事件覆盖范围、数据模式、权限、筛选条件、数据保留和请求处理方式，请查阅 API 参考文档。[合规 API](compliance-api.md) 页面提供集成指南和参考文档链接。

<a id="recommended-pattern"></a>

有关这些工具的推出顺序和验证步骤，请参阅[管理员部署指南](admin-setup.md)。

<a name="section-6"></a>

## 相关文档

- [管理员部署指南](admin-setup.md)
- [工作空间分析](workspace-analytics.md)
- [分析 API](analytics-api.md)
- [合规 API](compliance-api.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 安全管理](../security-administration.md) · [下一章 · 智能体安全](agent-security.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/governance)
