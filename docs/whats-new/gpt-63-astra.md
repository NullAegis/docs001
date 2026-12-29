# GPT-6.3 Astra

[全书目录](../../CATALOG.md) · [上一章 · DevDay 2026](devday-2026.md) · [下一章 · GPT-6.2](gpt-62-astra-sol.md)

<details>
<summary>本章目录</summary>

- [ChatGPT、Codex 和 API 中的 GPT-6.3 Astra](#section-1)
- [音频和视频理解](#section-2)
- [Persistent 模式](#section-3)
- [GPT-6.3 Astra 擅长的领域](#section-4)

</details>

[返回最新动态](../whats-new.md#december-11-2026)

2026 年 12 月 11 日

<a name="section-1"></a>

## ChatGPT、Codex 和 API 中的 GPT-6.3 Astra

GPT-6.3 Astra 是我们迄今为止在编程、视觉设计和分析方面能力最强的模型。从今天起，GPT-6.3 Astra 将在 ChatGPT、Codex 和 API 中逐步推出。

Astra 可以从初步设计入手，将您的想法变成可运行的软件。它会遵循项目的既有规范，并测试自己所做的更改。现在，Astra 可以直接理解音频和视频，因此还能查看自己制作的内容、聆听其中的声音，并据此改进作品。

在 ChatGPT 桌面应用中，在消息输入框下方[选择 GPT-6.3 Astra](../models.md#app-gpt-63-astra)。如果看到 Power 滑块，请打开 **Advanced**。在 Codex 中，可使用应用内的模型选择器，或在 CLI 中使用 [`/model`](../developer-commands--cli.md#set-the-active-model-with-model)。在 Responses API 中，将模型设置为 [`gpt-6.3-astra`](https://developers.openai.com/zh-Hans/api/docs/models/gpt-6.3-astra)。

<a name="section-2"></a>

## 音频和视频理解

GPT-6.3 Astra 可以直接分析录音中的语音、音乐和背景声音。它能捕捉到转写文本中遗漏的细节，例如语气的变化或两个人同时说话的情况。分析视频时，Astra 能跨帧跟踪动作，并将听到的声音与画面中发生的事情对应起来。

使用 Responses API，您可以[分析通话录音](https://developers.openai.com/zh-Hans/api/docs/guides/audio-perception)，找出语音智能体打断来电者的时刻，也可以[查看产品演示视频](https://developers.openai.com/zh-Hans/api/docs/guides/tools-video-perception)，检查解说是否与每一步操作相符。Astra 可以重放一小段对话，或以更高的帧率仔细查看几秒钟的视频，捕捉转瞬即逝的动作。

<a name="section-3"></a>

## Persistent 模式

GPT-6.3 Astra 可以连续数小时处理同一个请求，期间会自行检查进度、尝试不同的方法，无需等待您再次输入提示词。例如，如果您正在开发游戏，Astra 可以逐一试玩各个关卡，调整难度骤增的地方，让难度过渡更平缓。如果您正在制作动画，它可以多次渲染同一个场景，每次都进一步优化光照效果。当您有明确的目标时，就可以用这种方式把反复试错的工作交给 Astra。

要[在 Codex 中开启 Persistent 模式](../long-running-work.md#app-use-persistent-mode)，请在 ChatGPT 桌面应用中选择 **GPT-6.3 Astra**，然后选择推理滑块旁的无穷大按钮（∞）。开启 Persistent 模式后，Token 用量可能会大幅增加。

Responses API 中的[持续推理](https://developers.openai.com/zh-Hans/api/docs/guides/persistent-reasoning)功能现已开放 Beta 测试，Astra 最多可用 24 小时处理一个请求。

<a name="section-4"></a>

## GPT-6.3 Astra 擅长的领域

<a name="section-5"></a>

### 网页设计

Astra 设计的网站更具视觉特色。从手机屏幕到桌面显示器，网页布局都能更自然地适应不同的屏幕尺寸。

<a name="section-6"></a>

### 软件工程

Astra 会遵循您团队编写和测试代码的惯例。它更善于独立解决问题，也更能判断何时需要征求您的意见。

<a name="section-7"></a>

### 视频和动画

动作看起来更自然，场景也更贴合您的分镜脚本。您可以更精细地控制场景节奏和每个镜头的细节。

<a name="section-8"></a>

### 3D 设计与工程

Astra 能更好地理解复杂装配体中各个零件的配合关系。它可以根据仿真结果优化设计，提升性能。

<a name="section-9"></a>

### 财务分析

Astra 在处理复杂的财务建模任务时表现得更可靠。它更善于找出影响公司业绩的关键因素，并解释这些因素对投资者意味着什么。

<a name="section-10"></a>

### 研究与报告撰写

Astra 可以利用文档、图像和录音录像中的证据。如果有更多时间探究尚无定论的问题，它可以权衡不同的解释，并重新审视自己的假设。

---

[全书目录](../../CATALOG.md) · [上一章 · DevDay 2026](devday-2026.md) · [下一章 · GPT-6.2](gpt-62-astra-sol.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/whats-new/gpt-63-astra)
