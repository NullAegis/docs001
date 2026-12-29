# 价格

[全书目录](../CATALOG.md) · [上一章 · 模型一览](models.md) · [下一章 · 术语表](glossary.md)

<details>
<summary>本章目录</summary>

- [定价选项](#section-1)
- [套餐内含用量](#section-9)
- [速度模式倍数](#section-10)
- [Token 费率](#section-11)
- [邀请好友和同事](#section-12)
- [常见问题](#section-13)
- [功能可用性](#section-21)

</details>

如果您的 Plus、Pro 或 Business 套餐中 ChatGPT 和 Codex 共用套餐内含用量，则“即时”模式下的文本回复不计入共享用量。如果 ChatGPT 切换到更高的推理级别或生成图像，即使您最初选择的是“即时”模式，这一步也会计入共享用量。请前往设置 > 用量查看剩余可用量和重置时间。

- 套餐内含用量：您的 ChatGPT 套餐包含一定的可用量。请参阅[套餐选项](pricing.md#pricing-options)和[套餐内含用量](pricing.md#included-usage)。 
- 额度与按量付费：符合条件的套餐可以使用额度或以美元按用量计费，以增加可用量。请参阅 [Token 费率](pricing.md#token-rates)和[速度模式倍数](pricing.md#speed-multipliers)。 
- API 密钥计费：使用 API 密钥的会话按单独的 [API 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)计费，不消耗 ChatGPT 套餐内含用量。无法根据 API 价格估算套餐内可完成的任务数。 

<a name="section-1"></a>

## 定价选项

<a name="section-2"></a>

### 免费版

通过简短的编程任务体验 Codex 的功能。

$0/月[使用免费版](https://chatgpt.com/plans/free/) 

- 在桌面应用中以标准速度使用 GPT-6 Luna，此功能将逐步推出 

<a name="section-3"></a>

### Go

使用 Codex 完成轻量级编程任务。

$8/月[订阅 Go](https://chatgpt.com/plans/go) 

- 在桌面应用中以标准速度使用 GPT-6 Luna，此功能将逐步推出 

<a name="section-4"></a>

### Plus

适合每周集中进行几次编程的用户。

$20/月[订阅 Plus](https://chatgpt.com/explore/plus?utm_internal_source=openai_developers_codex) 

- 在网页端、CLI、IDE 扩展程序和 iOS 上使用 Codex 
- 使用自动代码审查、Slack 集成等云端集成功能 
- [可选模型](pricing.md#feature-availability)包括 GPT-6.3 Astra、GPT-6.2 Sol 和 GPT-6 Luna 
- 使用 [ChatGPT 额度](pricing.md#credits-overview)灵活增加可用量 
- 使用 Plus 套餐中的其他 [ChatGPT 功能](https://chatgpt.com/pricing) 

<a name="section-5"></a>

### Pro

根据您的用量选择合适的 Pro 套餐。

起价$100/月[订阅 Pro](https://chatgpt.com/explore/pro?utm_internal_source=openai_developers_codex)包含 Plus 的全部功能及以下权益 

- 月费分为 100、200 和 500 美元三档 
- 符合条件的档位支持[超快速模式](agent-configuration/speed.md#ultrafast-mode) 
- 使用 Pro 套餐中的其他 [ChatGPT 功能](https://chatgpt.com/pricing) 
[比较各档 Pro 套餐及其用量上限。](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans)

<a name="section-6"></a>

### API 密钥

适合在 CI 等共享环境中运行自动化任务。

[了解更多](auth.md) 

- 在 CLI、SDK 或 IDE 扩展程序中使用 Codex 
- 不支持云端功能（如 GitHub 代码审查、Slack 集成等） 
- 可用模型取决于您的密钥有权访问哪些 API 模型 
- Codex 用量按 [API 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)计费 

<a name="section-7"></a>

### Business

让您的初创公司或成长型企业用上 Codex。

$20/用户/月*[订阅 Business](https://chatgpt.com/team-sign-up) 

- 在桌面和移动应用中使用 ChatGPT 和 Codex 
- 使用配置更高的虚拟机，加快云端聊天的运行速度 
- 使用 [ChatGPT 额度](pricing.md#credits-overview)灵活增加可用量 
- 使用安全的专属工作空间，配备基本管理控制、SAML SSO 和 MFA 
- 默认不使用您的业务数据进行训练。[了解更多](https://openai.com/business-data/) 
- 使用 Business 套餐中的其他 [ChatGPT 功能](https://chatgpt.com/pricing) 

*按年计费，至少 2 名用户。按月计费时，每位用户每月 25 美元。

<a name="section-8"></a>

### Enterprise 和 Edu

让整个组织都能使用 Codex 及其企业级功能。

[联系销售团队](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex)包含 Business 的全部功能及以下权益 

- 优先处理请求 
- 企业级安全和控制功能，包括 SCIM、EKM、用户分析、域名验证和基于角色的访问控制（[RBAC](https://help.openai.com/en/articles/11750701-rbac)） 
- 通过[合规 API](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Tasks)访问审计日志并监控用量 
- 数据保留和数据驻留控制 
- 使用 Enterprise 套餐中的其他 [ChatGPT 功能](https://chatgpt.com/pricing) 

### API 密钥

适合在 CI 等共享环境中运行自动化任务。

[了解更多](auth.md) 

- 在 CLI、SDK 或 IDE 扩展程序中使用 Codex 
- 不支持云端功能（如 GitHub 代码审查、Slack 集成等） 
- 可用模型取决于您的密钥有权访问哪些 API 模型 
- Codex 用量按 [API 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)计费 

<a name="section-9"></a>

## 套餐内含用量

您可以发送多少条消息，取决于所用模型、任务的规模和复杂程度，以及任务是在本地还是云端运行。编写小脚本或常规函数可能只消耗一小部分可用量。对于较大的项目、长时间运行的任务，或需要智能体保留更多上下文的长会话，每条消息的消耗都会明显增加。

看似相似的任务，实际消耗的用量可能不同。模型选择、上下文、推理、工具使用、检索和缓存都会影响用量，因此仅凭提示词长度难以准确估算。

您可以比较 [GPT-6.3 Astra](models.md#app-gpt-63-astra) 和 [GPT-6.2 Sol](models.md#app-gpt-62-sol)，也可以查看[所有模型](models.md)。

下表列出了 Plus 和标准 Business 套餐每 5 小时可发送的本地消息数估算值。Pro 套餐目前没有 5 小时用量上限。云任务可能比本地消息消耗更多可用量，实际用量取决于模型和任务。表中的数字仅供估算，并非固定的消息数上限。请查看[用量面板](pricing.md#where-can-i-see-my-current-usage-limits)，了解当前上限和重置时间。

| 模型 | Plus | 标准 Business 套餐 |
| --- | --- | --- |
| GPT-6.3 Astra | 18-150 | 18-150 |
| GPT-6.2 Astra | 6-50 | 6-50 |
| GPT-6.2 Sol | 17-180 | 17-180 |
| GPT-6 Astra | 5-45 | 5-45 |
| GPT-6.1 Sol | 15-160 | 15-160 |
| GPT-6.1 Terra | 35-285 | 35-285 |
| GPT-6 Sol | 15-150 | 15-150 |
| GPT-6 Luna | 350-3,000 | 350-3,000 |
|   本地消息和云端聊天共享套餐内含用量，也可能受每周用量上限约束。 |
|   采用灵活定价的 Enterprise 和 Edu 用户没有固定的速率限制，可用量取决于[额度](pricing.md#credits-overview)。 |
|   对于未采用灵活定价的 Enterprise 和 Edu 套餐，大多数功能的每席位用量上限与 Plus 相同，但 GPT-6.3 Astra 的用量上限与 Plus 不同。 |

其他智能体功能的定价生效后，这些功能也会共用上述用量上限。目前，Plus 和 Pro 套餐中的 [ChatGPT for Excel](https://help.openai.com/articles/20001063) 已计入这一上限。

在 Codex 或 ChatGPT 中使用 GPT-6.1 Sol 时，计入订阅的用量不加收长上下文费用。

<a name="section-10"></a>

## 速度模式倍数

如果同一模型支持标准模式，下列倍数以该模型的标准模式为基准。“额度 / 按量付费”指已购买的额度和 Enterprise 按量付费的用量。

快速

截至 2026 年 12 月 31 日（含当日），ChatGPT Business 的快速模式按标准模式费率计费。

| 模型 | 套餐内含用量 | 额度 / 按量付费 |
| --- | --- | --- |
| GPT-6.3 Astra | 2 倍 | 2 倍 |
| GPT-6.2 Astra GPT-6.2 Sol | 2 倍 | 2 倍 |
| GPT-6.1 Sol GPT-6.1 Terra | 2.5 倍 | 2 倍 |
| GPT-6 Astra GPT-6 Sol GPT-6 Luna | 2.5 倍 | 2 倍 |

超快速

| 模型 | 套餐内含用量 | 额度 / 按量付费 |
| --- | --- | --- |
| GPT-6.2 Astra GPT-6.2 Sol | 6 倍 | 3 倍* / 6 倍 |
| GPT-6 Astra | 8 倍 | 6 倍 |
| GPT-6.1 Sol | 8 倍 | 6 倍 |

* 对于 GPT-6.2 Astra 和 GPT-6.2 Sol，使用已购买的额度支付的符合条件的超额用量，以及符合条件的 Enterprise 按量付费用量，截至 2027 年 2 月 28 日（含当日）均按标准费率的 3 倍计费。自 2027 年 3 月 1 日起（太平洋时间），两者均按标准费率的 6 倍计费。套餐内含用量始终按 6 倍消耗。

请查看[用量面板](pricing.md#where-can-i-see-my-current-usage-limits)，了解当前上限和重置时间。有关支持的模型、符合条件的套餐和管理员控制选项，请参阅[速度](agent-configuration/speed.md)。

<a name="section-11"></a>

## Token 费率

Token 是 ChatGPT 读写信息时使用的基本单位。您的提示词、文件、聊天记录、工具结果和 ChatGPT 的回复都会消耗 Token。

在按额度计费的套餐中，符合条件的用量以额度结算。达到套餐内含用量上限后，您可以使用可用额度继续工作。额度的购买价格和适用折扣取决于您的套餐或协议。

下表列出标准速度下的费率，分别以每百万输入 Token、缓存输入 Token 和输出 Token 所需的额度表示。[详细了解 Token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)。

在标准速度下，GPT-6.2 Sol 和 GPT-6.2 Sol Work 的 Token 费率相同。

使用 GPT-6.3 Astra 时，音频和视频都会消耗输入 Token。从视频中采样的帧按图像输入计算。所有经过处理的音频均按每秒 20 个输入 Token 计算。视频不单独收费。

Codex 按额度计费时，不对写入缓存单独收费。使用 API 密钥时，按 [API 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)计费。

请查看[用量面板](pricing.md#where-can-i-see-my-current-usage-limits)，了解您的套餐当前的用量上限。

少数 Enterprise 客户仍需沿用旧版费率表，直到我们为其切换到新的按 Token 计费方式。如需了解详情，请[联系 OpenAI 销售团队](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex)。

| 每百万 Token 所需额度 | 输入 Token | 缓存输入 Token | 输出 Token |
| --- | --- | --- | --- |
| GPT-6.3 Astra | 200 个额度 | 10 个额度 | 1,000 个额度 |
| GPT-6.2 Astra | 200 个额度 | 10 个额度 | 1,000 个额度 |
| GPT-6 Astra | 250 个额度 | 25 个额度 | 1,250 个额度 |
| GPT-6.2 Sol | 50 个额度 | 2.5 个额度 | 250 个额度 |
| GPT-6.1 Sol | 50 个额度 | 2.5 个额度 | 250 个额度 |
| GPT-6.1 Terra | 25 个额度 | 1.25 个额度 | 125 个额度 |
| GPT-6 Sol | 50 个额度 | 5 个额度 | 250 个额度 |
| GPT-6 Luna | 2.5 个额度 | 0.25 个额度 | 12.5 个额度 |
| GPT-5.6 Sol | 125 个额度 | 12.5 个额度 | 750 个额度 |
| Daybreak Blue | 125 个额度 | 12.5 个额度 | 750 个额度 |
| Daybreak Red | 312.5 个额度 | 31.25 个额度 | 1875 个额度 |
| GPT-5.6 Terra | 50 个额度 | 5 个额度 | 300 个额度 |
| GPT-5.6 Luna | 5 个额度 | 0.5 个额度 | 30 个额度 |
| GPT-6 Rosalind Research * | 250 个额度 | 25 个额度 | 1,250 个额度 |
| GPT-5.5 Rosalind Research | 125 个额度 | 12.5 个额度 | 625 个额度 |
| GPT-5.5 Rosalind Discovery | 125 个额度 | 12.5 个额度 | 625 个额度 |
| GPT-Image-2（图像） | 200 个额度 | 50 个额度 | 750 个额度 |
| GPT-Image-2（文本） | 125 个额度 | 31.25 个额度 | 250 个额度 |
|   使用 GPT-6.2 Sol 执行一项典型的 Codex 任务可能消耗 2 至 15 个额度。 |
|   在标准速度下以美元按用量计费时，GPT-6.3 Astra 和 GPT-6.2 Astra 的费率均为每百万输入 Token 8 美元、每百万缓存输入 Token 0.40 美元、每百万输出 Token 40 美元。GPT-6.2 Sol 的对应费率分别为每百万 Token 2 美元、0.10 美元和 10 美元。有关可用性和计费详情，请参阅[速度](agent-configuration/speed.md)。 |
|   使用 Daybreak 须通过[网络安全可信访问](cyber-safety.md#trusted-access-for-cyber)审批。Daybreak Blue 采用 GPT-5.6 Sol 的额度费率。Daybreak Red 需要单独审批和开通。 |

* GPT‑6 Rosalind Research 的优惠价格至少持续至 2026 年 12 月 31 日（含当日）。

使用已购买的额度支付 GPT-5.6 Sol 用量时享受的优惠至少持续至 2026 年 11 月 21 日（含当日），现已结束。以往的用量仍按当时适用的费率计费。

[详细了解 ChatGPT Plus 和 Pro 的额度。](https://help.openai.com/en/articles/12642688)

[详细了解 ChatGPT Business、Enterprise 和 Edu 的额度。](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)

如果您的 Business、Enterprise 或 Edu 套餐按额度计费，请使用[额度费率表](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing)。如果您的 Enterprise 协议规定以美元按用量计费，请以 [Enterprise 美元费率表](https://help.openai.com/en/articles/20001415-chatgpt-rate-card-enterprise-token-based-pricing)和您的协议为准。工作空间管理员还可以查看 [ChatGPT 用量与费用](enterprise/chatgpt-work-usage-and-cost.md#understand-tokens-and-credits)。

<a name="section-12"></a>

## 邀请好友和同事

符合条件的用户可以从应用左下角的个人资料菜单发送 Codex 邀请。如果您使用符合条件的个人套餐，请选择邀请好友。如果您在符合条件的 Business 工作空间中，请选择邀请同事。然后输入收件人的电子邮件地址并发送邀请。

邀请对话框会列出您的套餐或推广活动当前提供的奖励、受邀人需满足的条件、邀请上限和奖励到期时间。个人和 Business 推荐计划各有不同的奖励和参与条件。ChatGPT Enterprise 目前不支持推荐邀请。

Business 推荐计划另行发放共享工作空间额度奖励。发送邀请前，请查看[现行条款](https://help.openai.com/en/articles/20001271)。

<a name="section-13"></a>

## 常见问题

<a name="section-14"></a>

### 站点如何收费？

站点功能已向符合条件的套餐开放公测。您能否使用该功能取决于所在地区和工作空间设置。

我们计划从 2027 年 1 月 1 日起在应用中显示您的站点托管用量。截至 2027 年 1 月 31 日（含当日），站点托管免费。我们计划从 2027 年 2 月 1 日起，对 Plus、Pro 和 Business 客户超出套餐每月内含用量的托管用量收费。Enterprise 客户的托管费用按其组织的协议结算。

有关套餐内含用量、托管费率和每月费用估算，请参阅[站点用量与费用](sites/usage-and-cost.md)。

<a name="section-15"></a>

### 语音功能如何收费？

桌面端语音按每分钟 0.05 美元计费，从您现有的 Codex 用量预算中扣除。

GPT-Live 负责实时语音对话。处理任务的模型按其适用的 Token 费率单独计费。语音和任务共用您套餐的用量上限。

对于按额度计费的 Business、Edu 和 Enterprise 工作空间，桌面端语音每分钟消耗 1.25 个额度。Plus 和 Pro 用户使用额外额度时也适用此费率。使用 API 密钥无法访问桌面端的 ChatGPT 语音。

<a name="section-16"></a>

### 达到用量上限后会怎样？

如果在与 Codex 的某一轮交互中达到用量上限，请查看[用量面板](https://chatgpt.com/codex/settings/usage)，了解该上限何时重置。如果您用完了 Plus、Pro 或 Business 套餐的共享用量，仍可以在 ChatGPT 中使用“即时”模式发起文本聊天。

如果您使用 Plus 或 Pro 套餐，在达到套餐内含用量上限后继续使用 Codex，符合条件的请求可以自动使用[您已有的额度](https://help.openai.com/en/articles/12642688)。您也可以购买更多额度，无需更换套餐。

采用[灵活定价](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)的 Business、Edu 和 Enterprise 套餐可购买额外的工作空间额度，以便继续工作。

所有用户也可以使用 API 密钥继续在本地聊天，用量按[标准 API 费率](https://platform.openai.com/docs/pricing)计费。

<a name="section-17"></a>

### 图像生成如何计入用量上限？

Codex 内置的图像生成功能与本地消息和云端聊天共用同一用量上限。生成一张图像所消耗的套餐内含用量平均是不生成图像的类似一轮交互的 3 至 5 倍，具体取决于图像质量和尺寸。达到套餐内含用量上限后，如果您的套餐符合条件，就可以使用[额度](pricing.md#credits-overview)。

免费版不包含 Codex 内置的图像生成功能。您仍可以[在 ChatGPT 中创建图像](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)，该功能有单独的用量上限。

如果您通过 API 密钥使用 Codex，则按 [API 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)计费，不计入 ChatGPT 的用量上限。

<a name="section-18"></a>

### 在哪里可以查看当前用量上限？

您可以在[用量面板](https://chatgpt.com/codex/settings/usage)中查看当前上限。在 Codex CLI 会话期间，您可以使用 `/status` 查看剩余可用量。

建议每隔一两周查看一次面板，了解用量消耗速度和剩余可用量。如果用量高于预期，可以考虑改用较小的模型或缩小任务范围，看看是否仍能获得所需结果。

<a name="section-19"></a>

### 哪些操作计入代码审查用量？

只有 Codex 通过 GitHub 执行的审查才计入代码审查用量。例如，您在 pull request 中提及 `@Codex` 请求审查，或在代码仓库中启用自动审查。在本地或 GitHub 以外运行的审查计入总体用量上限。

<a name="section-20"></a>

### 如何更有效地利用套餐内含用量？

上文列出的本地消息数是估算值，Token 费率表列出的是每百万 Token 所需的额度。要在相同用量下完成更多工作，可以尝试以下做法。

- 控制提示词长度。 给智能体的指令要明确，并删去不必要的上下文。 
- 限制参考资料范围。 只提供相关文件，并尽可能缩小资料来源或日期范围。 
- 按实际需要确定输出要求。 明确受众、格式和长度，并区分必须完成的工作和可选的改进。 
- 精简 AGENTS.md。 对于较大的项目，您可以[在代码仓库的不同层级放置 AGENTS.md 文件](agent-configuration/agents-md.md#layer-project-instructions)，以控制通过这些文件引入的上下文量。 
- 限制使用的 MCP 服务器数量。 每个 [MCP](extend/mcp.md) 服务器都会为消息添加上下文，消耗更多可用量。不需要时，请停用相应的 MCP 服务器。 

有关如何选择任务并界定任务范围，请参阅[高效使用 ChatGPT](prompting.md#use-work-efficiently)。

<a name="section-21"></a>

## 功能可用性

Plus、Pro、Business、Enterprise 和 Edu 用户可在 ChatGPT 的网页端、移动端和桌面端，以及 Codex 应用和 CLI 中使用 GPT-6.3 Astra 和 GPT-6.2 Sol。GPT-6.3 Astra 正在逐步推出，您可以查看模型选择器，或在 Codex CLI 中使用 `/model`，了解当前可用的模型。

在受管理的工作空间中，访问权限取决于[工作空间模型设置](enterprise/workspace-model-availability.md)。使用 API 密钥时，可访问的模型取决于 [API 模型的可用性](https://developers.openai.com/zh-Hans/api/docs/models)。

Plus、Pro、Business、Enterprise 和 Edu 用户可在 ChatGPT 和 Codex 中使用 [GPT-6.1 Terra](models.md#app-gpt-61-terra) 执行该模型支持的任务。该模型不支持阿联酋地区的推理驻留。您可以选择哪些模型取决于您的工作空间和管理员的设置。

| 功能 | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Edu | API 密钥 |
| --- | --- | --- | --- | --- | --- |
| 访问方式与使用平台 |
| [Codex 云端](cloud.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [网页版 ChatGPT 中的多步骤任务](use-chatgpt-for-work.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [在 ChatGPT 桌面应用中进行本地聊天](app.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [Codex CLI](codex/cli.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [IDE 扩展程序](codex/ide.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [Codex SDK、`codex exec` 和可通过脚本运行的工作流](codex-sdk.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [用于可信自动化的 Codex 访问令牌](enterprise/access-tokens.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [ChatGPT for Excel](https://help.openai.com/articles/20001063) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| 模型与多模态功能 |
| [GPT-6.3 Astra 和 GPT-6.2 Sol](models.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [GPT-6.1 Terra](models.md#app-gpt-61-terra) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [GPT-6 Sol 和 GPT-6 Luna](models.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [快速模式](agent-configuration/speed.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [超快速模式（适用于符合条件的 Pro、Enterprise 和 Edu 套餐）](agent-configuration/speed.md#ultrafast-mode) | ChatGPT Plus · 不可用 | ChatGPT Pro · 可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [图像生成与编辑](image-generation.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [语音听写](prompting.md#use-voice-dictation) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [ChatGPT 语音](features/voice.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [网页搜索](web-search.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| 本地功能 |
| [编辑器输入预测（测试版）](features/composer-predictions.md) | ChatGPT Plus · 不可用 | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | ChatGPT Business · 不可用 | Enterprise / Edu · 不可用 | API 密钥 · 不可用 |
| [使用 `/review` 进行本地代码审查](prompting.md#do-a-local-code-review) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [自动审查审批请求](sandboxing/auto-review.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [沙盒与权限控制](permissions.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [项目计划任务和独立计划任务](automations.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [计划任务](automations.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [工作树与内置 Git 工具](environments/git-worktrees.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [本地环境与可重复执行的操作](environments/local-environment.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [应用快照](appshots.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 不可用 | API 密钥 · 可用 |
| 浏览器与远程控制 |
| [在内置浏览器中预览和评论](browser.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [浏览器中的计算机使用功能](browser.md#app-computer-use-in-the-browser) | [ChatGPT Plus · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Business · 受限*](pricing.md#codex-plan-region-limits) | [Enterprise / Edu · 受限*](pricing.md#codex-plan-region-limits) | [API 密钥 · 受限*](pricing.md#codex-plan-region-limits) |
| [使用 ChatGPT 控制 Chrome](chrome-extension.md) | [ChatGPT Plus · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Business · 受限*](pricing.md#codex-plan-region-limits) | [Enterprise / Edu · 受限*](pricing.md#codex-plan-region-limits) | [API 密钥 · 受限*](pricing.md#codex-plan-region-limits) |
| [计算机使用](computer-use.md) | [ChatGPT Plus · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Business · 受限*](pricing.md#codex-plan-region-limits) | [Enterprise / Edu · 受限*](pricing.md#codex-plan-region-limits) | [API 密钥 · 受限*](pricing.md#codex-plan-region-limits) |
| [录制与回放（macOS）](extend/record-and-replay.md) | [ChatGPT Plus · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Business · 受限*](pricing.md#codex-plan-region-limits) | [Enterprise / Edu · 受限*](pricing.md#codex-plan-region-limits) | [API 密钥 · 受限*](pricing.md#codex-plan-region-limits) |
| [SSH 远程连接](remote-connections.md#connect-to-an-ssh-host) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [移动端远程控制](remote-connections.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [ChatGPT Web 中的浏览器](browser.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| 自定义与扩展 |
| [使用 `AGENTS.md` 自定义指令](agent-configuration/agents-md.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [技能](build-skills.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [插件](plugins.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | [API 密钥 · 受限†](pricing.md#codex-plan-plugin-limits) |
| [共享插件](https://developers.openai.com/zh-Hans/plugins/build/plugins#share-a-local-plugin-with-your-workspace) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [连接器](plugins.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [MCP](extend/mcp.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [子智能体与自定义智能体](agent-configuration/subagents.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [记忆](customization/memories.md) | [ChatGPT Plus · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Pro · 受限*](pricing.md#codex-plan-region-limits) | [ChatGPT Business · 受限*](pricing.md#codex-plan-region-limits) | [Enterprise / Edu · 受限*](pricing.md#codex-plan-region-limits) | [API 密钥 · 受限*](pricing.md#codex-plan-region-limits) |
| [计算机使用记录](customization/computer-history.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| 云端功能与集成 |
| [Codex 云端聊天](cloud.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [云端环境与设置脚本](environments/cloud-environment.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [控制云端智能体的互联网访问权限](cloud/internet-access.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [站点](sites.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [GitHub 代码审查与 PR 自动审查](third-party/github.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [Slack 云端集成](third-party/slack.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [Linear 云端集成](third-party/linear.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| 管理、安全与分析 |
| [SAML SSO、MFA 与工作空间用户管理](enterprise/admin-setup.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [通过 `requirements.toml` 统一管理配置](enterprise/managed-configuration.md) | ChatGPT Plus · 可用 | ChatGPT Pro · 可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [在云端管理配置策略](enterprise/managed-configuration.md#cloud-managed-requirements) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [ChatGPT 工作空间的 RBAC 与自定义角色](enterprise/roles-and-workspace-permissions.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [SCIM、EKM 与域名验证](enterprise/admin-setup.md#enterprise-grade-security-and-privacy) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [Enterprise 数据保留和数据驻留控制](enterprise/admin-setup.md#enterprise-grade-security-and-privacy) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [默认不使用 API 数据或业务数据进行训练](https://openai.com/business-data/) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 可用 | Enterprise / Edu · 可用 | API 密钥 · 可用 |
| [分析面板](enterprise/workspace-analytics.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [分析 API](enterprise/analytics-api.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [合规 API 与审计日志](enterprise/compliance-api.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |
| [对已连接的 GitHub 代码仓库使用 Codex Security](security.md) | ChatGPT Plus · 不可用 | ChatGPT Pro · 不可用 | ChatGPT Business · 不可用 | Enterprise / Edu · 可用 | API 密钥 · 不可用 |

<a name="section-22"></a>

#### 访问方式与使用平台

[Codex 云端](cloud.md)ChatGPT Plus · 可用[网页版 ChatGPT 中的多步骤任务](use-chatgpt-for-work.md)ChatGPT Plus · 可用[在 ChatGPT 桌面应用中进行本地聊天](app.md)ChatGPT Plus · 可用[Codex CLI](codex/cli.md)ChatGPT Plus · 可用[IDE 扩展程序](codex/ide.md)ChatGPT Plus · 可用[Codex SDK 与脚本](codex-sdk.md)ChatGPT Plus · 可用[自动化访问令牌](enterprise/access-tokens.md)ChatGPT Plus · 不可用[ChatGPT for Excel](https://help.openai.com/articles/20001063)ChatGPT Plus · 可用

<a name="section-23"></a>

#### 模型与多模态功能

[GPT-6.3 Astra 和 GPT-6.2 Sol](models.md)ChatGPT Plus · 可用[GPT-6.1 Terra](models.md#app-gpt-61-terra)ChatGPT Plus · 可用[GPT-6 Sol 和 GPT-6 Luna](models.md)ChatGPT Plus · 可用[快速模式](agent-configuration/speed.md)ChatGPT Plus · 可用[超快速模式（适用于符合条件的 Pro、Enterprise 和 Edu 套餐）](agent-configuration/speed.md#ultrafast-mode)ChatGPT Plus · 不可用[图像生成与编辑](image-generation.md)ChatGPT Plus · 可用[语音听写](prompting.md#use-voice-dictation)ChatGPT Plus · 可用[ChatGPT 语音](features/voice.md)ChatGPT Plus · 可用[网页搜索](web-search.md)ChatGPT Plus · 可用

<a name="section-24"></a>

#### 本地功能

[编辑器输入预测（测试版）](features/composer-predictions.md)ChatGPT Plus · 不可用[本地代码审查](prompting.md#do-a-local-code-review)ChatGPT Plus · 可用[自动审查审批请求](sandboxing/auto-review.md)ChatGPT Plus · 可用[沙盒与权限控制](permissions.md)ChatGPT Plus · 可用[计划任务](automations.md)ChatGPT Plus · 可用[计划任务](automations.md)ChatGPT Plus · 可用[内置 Git 工具](environments/git-worktrees.md)ChatGPT Plus · 可用[可重复执行的操作](environments/local-environment.md)ChatGPT Plus · 可用[应用快照](appshots.md)ChatGPT Plus · 可用

<a name="section-25"></a>

#### 浏览器与远程控制

[内置浏览器](browser.md)ChatGPT Plus · 可用[浏览器中的计算机使用功能](browser.md#app-computer-use-in-the-browser)ChatGPT Plus · [受限*](pricing.md#codex-plan-region-limits)[Chrome 浏览器控制](chrome-extension.md)ChatGPT Plus · [受限*](pricing.md#codex-plan-region-limits)[计算机使用](computer-use.md)ChatGPT Plus · [受限*](pricing.md#codex-plan-region-limits)[录制与回放](extend/record-and-replay.md)ChatGPT Plus · [受限*](pricing.md#codex-plan-region-limits)[SSH 远程连接](remote-connections.md#connect-to-an-ssh-host)ChatGPT Plus · 可用[移动端远程控制](remote-connections.md)ChatGPT Plus · 可用[ChatGPT Web 中的浏览器](browser.md)ChatGPT Plus · 可用

<a name="section-26"></a>

#### 自定义与扩展

[自定义指令](agent-configuration/agents-md.md)ChatGPT Plus · 可用[技能](build-skills.md)ChatGPT Plus · 可用[插件](plugins.md)ChatGPT Plus · 可用[共享插件](https://developers.openai.com/zh-Hans/plugins/build/plugins#share-a-local-plugin-with-your-workspace)ChatGPT Plus · 可用[连接器](plugins.md)ChatGPT Plus · 可用[MCP](extend/mcp.md)ChatGPT Plus · 可用[子智能体](agent-configuration/subagents.md)ChatGPT Plus · 可用[记忆](customization/memories.md)ChatGPT Plus · [受限*](pricing.md#codex-plan-region-limits)[计算机使用记录](customization/computer-history.md)ChatGPT Plus · 不可用

<a name="section-27"></a>

#### 云端功能与集成

[云端聊天](cloud.md)ChatGPT Plus · 可用[云端环境](environments/cloud-environment.md)ChatGPT Plus · 可用[互联网访问控制](cloud/internet-access.md)ChatGPT Plus · 可用[站点](sites.md)ChatGPT Plus · 可用[GitHub PR 审查](third-party/github.md)ChatGPT Plus · 可用[Slack 集成](third-party/slack.md)ChatGPT Plus · 可用[Linear 集成](third-party/linear.md)ChatGPT Plus · 可用

<a name="section-28"></a>

#### 管理、安全与分析

[工作空间管理](enterprise/admin-setup.md)ChatGPT Plus · 不可用[`requirements.toml` 配置](enterprise/managed-configuration.md)ChatGPT Plus · 可用[云端管理的策略](enterprise/managed-configuration.md#cloud-managed-requirements)ChatGPT Plus · 不可用[RBAC 与角色](enterprise/roles-and-workspace-permissions.md)ChatGPT Plus · 不可用[SCIM、EKM 与域名](enterprise/admin-setup.md#enterprise-grade-security-and-privacy)ChatGPT Plus · 不可用[数据保留与驻留](enterprise/admin-setup.md#enterprise-grade-security-and-privacy)ChatGPT Plus · 不可用[默认不用于训练](https://openai.com/business-data/)ChatGPT Plus · 不可用[分析面板](enterprise/workspace-analytics.md)ChatGPT Plus · 不可用[分析 API](enterprise/analytics-api.md)ChatGPT Plus · 不可用[合规与审计日志](enterprise/compliance-api.md)ChatGPT Plus · 不可用[Codex Security](security.md)ChatGPT Plus · 不可用

* 此功能目前仅在部分地区可用。有关地区限制的详情，请查看相应功能的文档。

† 部分第一方插件不可用。

---

[全书目录](../CATALOG.md) · [上一章 · 模型一览](models.md) · [下一章 · 术语表](glossary.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/pricing)
