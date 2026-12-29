# GPT-6.2

[全书目录](../../CATALOG.md) · [上一章 · GPT-6.3 Astra](gpt-63-astra.md) · [下一章 · 给 dot 发消息](dots-october-28-2026.md)

<details>
<summary>本章目录</summary>

- [更新动态](#section-1)
- [选择模型](#section-6)

</details>

[返回更新动态](../whats-new.md#november-17-2026)

2026 年 11 月 17 日

GPT-6.2 Astra 和 Sol 现已在 ChatGPT 工作、Codex 和 API 中推出。处理最棘手的项目时，选择 Astra。日常编程和写作可选择 Sol。

<a name="section-1"></a>

## 更新动态

<a name="section-2"></a>

### ChatGPT 工作

本发布说明介绍的是早期版本中的“聊天”和“工作”选项。如果您只看到一个消息输入框，请[在该输入框中选择模型](../models.md)。

Plus、Pro、Business、Enterprise 或 Edu 用户可以在网页版、桌面端或移动端的工作模式中使用 Astra 或 Sol。Enterprise 和 Edu 管理员必须先[在工作空间设置中启用这些模型](../enterprise/workspace-model-availability.md#gpt-62-astra-and-gpt-62-sol-in-enterprise-and-edu)。

在支持此功能的个人套餐中，工作模式下的新对话默认使用 Sol，推理强度为**轻度**。拥有模型访问权限的 Enterprise 工作空间默认使用 Sol，推理强度为**中**。如果界面上显示算力滑块，请打开**高级**以[选择模型和推理强度](../models.md)。

<a name="section-3"></a>

### Codex

在 Codex 应用和 CLI 中，可选择 Astra 来追踪跨服务的 bug、修复问题并测试受影响的工作流。可选择 Sol 来审查 pull request，或根据反馈修改代码。请在应用中使用模型选择器，或在 CLI 中使用 `/model`。

Codex 和工作模式共用用量额度。200 美元档的 Pro 订阅用户可为 Sol 启用 Ultrafast。500 美元档的 Pro 订阅用户可在使用任一模型时启用 Ultrafast。符合条件的 Enterprise 和 Edu 工作空间在所有者启用 Ultrafast 后，也可在使用任一模型时使用此功能。请参阅[速度选项](../agent-configuration/speed.md#gpt-62-speed-options)和[各套餐和客户端的功能可用性](../pricing.md#feature-availability)。

<a name="section-4"></a>

### 聊天

如果界面上分别显示“聊天”和“工作”两个选项，请选择**工作**以使用 GPT-6.2 Astra 或 Sol。要了解聊天模式中可选的模型，请参阅[ChatGPT 中的模型](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt)。

<a name="section-5"></a>

### Responses API

在 Responses API 中使用 `gpt-6.2-astra` 或 `gpt-6.2-sol`。两个模型从发布起均支持 Ultrafast。

在标准单智能体模式下，您可以在两次回复之间调整推理强度，或将纯文本输出切换为结构化输出。在下一条用户消息之前追加一个 `configuration_update` 项，并保持请求级设置不变。[保持先前的输入不变](https://developers.openai.com/zh-Hans/api/docs/guides/keep-prefix-unchanged)有助于在多轮对话中保留推理内容，并让这些输入继续满足提示词缓存条件。

如果您的项目使用数据驻留，两个模型在采用 Standard、Fast 和 Batch 处理时均支持美国和欧盟区域。Ultrafast 仅支持美国数据驻留。请参阅 [GPT-6.2 迁移指南](https://developers.openai.com/zh-Hans/api/docs/guides/latest-model?model=gpt-6.2-astra)和[按服务层级划分的 API 定价](https://developers.openai.com/zh-Hans/api/docs/pricing#text-tokens)。

<a name="section-6"></a>

## 选择模型

<a name="section-7"></a>

### GPT-6.2 Astra

Astra 更擅长复杂推理。它可以综合多个来源分析研究问题，再根据数据核验结论。

<a name="section-8"></a>

#### 使用示例

- **诊断跨服务的 bug。** 向 Astra 提供出错的工作流，请它追查原因、实施修复并运行受影响的测试。
- **根据报告制作演示文稿。** 向 Astra 提供报告和幻灯片模板，请它按照您团队的版式和写作风格呈现报告结果。
- **调查研究问题。** 向 Astra 提供资料来源，请它比较各来源的发现，并指出哪些证据相互矛盾。

<a name="section-9"></a>

### GPT-6.2 Sol

Sol 适合日常编程、写作和需要分多步完成的工作。与 GPT-6.1 Sol 相比，使用 GPT-6.2 Sol 可以在同一个付费套餐下完成更多任务。

#### 使用示例

- **审查 pull request。** 请 Sol 逐项检查改动，指出需要作者处理的问题。
- **根据审查意见修改代码。** 将审查者的反馈交给 Sol，请它更新实现并运行相关测试。
- **将会议记录整理成项目简报。** 请 Sol 从记录中汇总已作出的决定、后续行动和待解决的问题。

请参阅[发布公告](https://openai.com/index/introducing-gpt-6-2-astra-sol/)，了解基准测试和安全评估结果。

---

[全书目录](../../CATALOG.md) · [上一章 · GPT-6.3 Astra](gpt-63-astra.md) · [下一章 · 给 dot 发消息](dots-october-28-2026.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/whats-new/gpt-62-astra-sol)
