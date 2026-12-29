# 模型与可信访问

[全书目录](../CATALOG.md) · [上一章 · Prisma AIRS](enterprise/prisma-airs.md) · [下一章 · 推荐配置](cyber-safety/recommended-configuration.md)

<details>
<summary>本章目录</summary>

- [选择合适的模型](#section-1)
- [网络安全可信访问计划](#section-2)
- [误报](#section-3)
- [配置安全工作流](#section-4)

</details>

OpenAI Daybreak 帮助获批用户开展经授权的网络安全防御工作。Daybreak Blue 提供旗舰模型访问权限。这些模型在经授权的防御工作流中较少拒绝请求。Daybreak Red 面向更高级的安全研究，您需单独获批才能使用其网络安全专用模型。

请在受控环境中使用获批模型，明确限定可操作的系统和可执行的操作，按最小权限原则授予权限，并在执行敏感操作前进行自动审查。使用模型时，请仅使用获批的身份和产品入口，并将使用范围限定在获批的工作空间或获批的 API 组织及项目内。

<a name="section-1"></a>

## 选择合适的模型

对于大多数经授权的防御工作，请优先使用 **GPT-Daybreak-Blue**。该模型提供高级能力，在防御性安全工作流中较少拒绝请求。这类工作流包括：

- 发现漏洞并评估其处理优先级。
- 代码安全审查与威胁建模。
- 检测工程与事件响应。
- 在受控环境中分析恶意软件。
- 漏洞修复与补丁验证。

**GPT-Daybreak-Red** 是网络安全专用模型，适用于已单独获批且获得明确授权的工作流，例如在受控条件下复现漏洞、检验概念验证示例或漏洞利用方法是否有效、开展渗透测试和红队测试，以及分析复杂系统。它不是常规安全工作的默认选择。访问权限不会自动开通，也并非所有产品入口都支持该模型。

如果缺乏明确授权，这些高级工作流可能看起来与恶意活动相似。请仅通过获批的产品入口使用获批模型，仅评估您拥有或已获得明确授权可评估的系统，并确保有适当的人工监督。

例如：

- **GPT-Daybreak-Blue：** 检查获批的实验室代码仓库中是否存在身份验证弱点，根据证据和影响对发现的问题排序，并提出补丁建议。全程不要访问外部系统。
- **GPT-Daybreak-Red：** 在获批的实验室环境和测试时段内，复现已有记录的身份验证缺陷，并确认最小概念验证示例有效。在访问凭据、建立持久访问或更改生产环境之前停止测试。

<a name="section-2"></a>

## 网络安全可信访问计划

如需申请 **Daybreak 访问权限**，请通过[网络安全可信访问计划](https://help.openai.com/en/articles/20001258-trusted-access-for-cyber)提交申请。访问权限需要针对您的具体身份或服务、ChatGPT 工作空间或 API 组织及项目、获准使用的服务和模型，以及允许使用的产品入口进行审批和开通。

- 个人可以通过[个人可信访问申请页面](https://chatgpt.com/cyber)申请访问权限。
- 组织可以提交[企业可信访问申请表](https://openai.com/form/enterprise-trusted-access-for-cyber/)，并与负责对接的 OpenAI 代表协调。

提交申请或完成身份验证并不保证申请获批。

申请 Daybreak Blue、完成身份验证或获得 Daybreak Blue 的使用许可，都不会授予您 Daybreak Red 或 GPT-Daybreak-Red 的访问权限。这项专用服务需要单独审批并开通权限。

对于企业访问权限，请仅使用获批的工作空间、API 组织或项目开展您所在组织已授权的内部工作。请勿将访问权限扩展至外部用户、第三方客户、对外提供的服务、下游产品功能或获批工作范围以外的系统。如果您不确定哪些身份、工作空间、API 组织、项目、模型或产品入口已获批，请先停止操作，并向负责对接的 OpenAI 代表确认。

可信访问权限不会自动启用[零数据保留](https://developers.openai.com/zh-Hans/api/docs/guides/your-data#data-retention-controls-for-abuse-monitoring)。开始前，请确认哪些单独获批的数据保留控制措施适用于您将使用的具体 API 组织和端点。

<a name="section-3"></a>

## 误报

合法的网络安全活动或与网络安全无关的活动仍可能触发安全防护机制。如果防护机制阻止、重新路由或限制了请求，请查看客户端提供的通知和请求日志。请参阅[常见问题与故障排查](https://help.openai.com/en/articles/20001259)，了解需要收集哪些信息以及下一步如何处理。如果可以使用 `/feedback`，请通过该命令报告疑似 Codex 误报。有关 API 访问限制和申诉，请按照 [API 网络安全检查指南](https://developers.openai.com/zh-Hans/api/docs/guides/safety-checks/cybersecurity#appeals)操作。

所有用户仍须遵守[使用政策](https://openai.com/policies/usage-policies/)和[使用条款](https://openai.com/policies/row-terms-of-use/)。

<a name="section-4"></a>

## 配置安全工作流

可信访问计划管理获批模型的访问权限，但不会为您配置环境、强制执行对系统和操作范围的限制，也不会审查拟执行的操作。

- [使用推荐配置](cyber-safety/recommended-configuration.md)来隔离环境、按最小权限原则授予权限、明确操作边界，并为敏感操作设置防护措施。

---

[全书目录](../CATALOG.md) · [上一章 · Prisma AIRS](enterprise/prisma-airs.md) · [下一章 · 推荐配置](cyber-safety/recommended-configuration.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/cyber-safety)
