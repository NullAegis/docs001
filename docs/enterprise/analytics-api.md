# 分析 API

[全书目录](../../CATALOG.md) · [上一章 · 工作区分析](workspace-analytics.md) · [下一章 · 安全管理](../security-administration.md)

<details>
<summary>本章目录</summary>

- [何时使用分析 API](#section-1)
- [确认管理权限范围](#section-2)
- [相关文档](#section-3)

</details>

分析 API 提供 ChatGPT 工作空间的使用情况和活动汇总指标。统一的每日使用情况分析 API 按天报告 ChatGPT、Codex 和“工作”模式的使用情况。使用前，请确认您的工作空间已启用该端点。

有关当前访问要求、路由、请求和响应模式、指标、时间语义及分页规则，请以[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference)为准。

<a name="section-1"></a>

## 何时使用分析 API

如果您有以下需求，可以使用分析 API：

- 定期自动生成工作空间使用情况报表。
- 将汇总后的使用指标与组织内部数据关联起来。
- 构建报表层，控制访问权限，仅向获准的人员提供报表。
- 避免集成依赖交互式仪表板。

分析 API 不提供原始审计日志。如果您的工作流程需要可审计的活动记录，请使用[合规 API](compliance-api.md)。

<a name="section-2"></a>

## 确认管理权限范围

分析 API 返回的结果仅涵盖一个 ChatGPT 工作空间。要访问统一的每日使用情况分析 API，请使用作用范围限定为该工作空间且具有 `enterprise.analytics.usage.read` 权限的管理员密钥。仅凭 Codex 的 `codex.enterprise.analytics.read` 权限无法访问该端点。

有关当前的密钥配置方式、所需权限范围、路由、模式、字段、时间语义及分页行为，请以 API 参考文档为准。本页不再重复这些接口规范。

<a name="section-3"></a>

## 相关文档

- [工作空间分析](workspace-analytics.md)
- [管理员部署指南](admin-setup.md)
- [治理](governance.md)
- [合规 API](compliance-api.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 工作区分析](workspace-analytics.md) · [下一章 · 安全管理](../security-administration.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/analytics-api)
