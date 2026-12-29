# 模型一览

[全书目录](../CATALOG.md) · [上一章 · 长时间任务](long-running-work.md) · [下一章 · 价格](pricing.md)

<details>
<summary>本章目录</summary>

- [选择模型](#section-20)
- [选择模型](#section-21)
- [选择模型](#section-22)
- [选择模型](#section-23)
- [推荐模型](#section-24)
- [如何选择模型](#section-26)
- [GPT-5.6 Sol 和 Terra 停用](#section-31)
- [GPT-5.5 停用](#section-32)
- [其他模型](#section-33)
- [已弃用的 Codex 模型](#section-34)
- [配置默认本地模型](#section-35)

</details>

选择模型时，需要根据任务权衡速度、成本和能力。有时，您只需要快速写出初稿。有时，复杂的问题需要更缜密的推理。本指南介绍最新模型及其各自擅长的任务，帮助您决定先试用哪个模型。

查看 [GPT-5.6 Sol 和 Terra](models.md)  以及 [GPT-5.5](models.md)  停用后的替代模型。

 ChatGPT desktop app  

<a name="选择模型"></a>

<a name="section-20"></a>

## 选择模型

在桌面应用中，选择 ChatGPT，然后打开消息输入框中的模型控件。移动滑块即可调整 ChatGPT 用于推理的时间。

询问 ChatGPT 

如果您在桌面应用中使用 Codex，请打开编辑器下方的模型与推理控件。如果界面显示性能滑块，请打开高级选项来选择具体模型或推理强度。

在 Codex 中，Ultra 模式使用[子智能体](agent-configuration/subagents.md) 并行处理任务的不同部分。使用 GPT-6.3 Astra 时，如果希望 Codex 自主完成任务的多个阶段，请使用 [Persistent 模式](long-running-work.md) 。

 ChatGPT web  

<a name="选择模型-1"></a>

<a name="section-21"></a>

## 选择模型

在网页版中，打开消息输入框中的模型或推理控件。

询问 ChatGPT      Codex CLI  

<a name="选择模型-2"></a>

<a name="section-22"></a>

## 选择模型

GPT-6.1 Terra 需要 Codex CLI 0.159.0 或更高版本。要使用该模型，请运行 `codex -m gpt-6.1-terra`。

在交互式 CLI 会话中，使用 `/model` 可以切换模型或调整推理强度。如果列表中有 GPT-6.3 Astra，您可以运行 `codex -m gpt-6.3-astra` 启动会话。要在启动 Codex 时使用 Sol，请使用 `--model` 或其简写 `-m`。

````
codex --model gpt-6.2-sol
````

同一选项也适用于非交互式运行。以下命令会让模型审查当前更改。

````
codex exec -m gpt-6.2-sol "Review the current changes"
````

推理强度决定模型处理请求时投入多少精力进行推理。提高推理强度有助于改善复杂任务的结果，但也会延长处理时间并消耗更多 Token。建议先使用默认强度，在任务需要更深入的规划或分析时再提高强度。

Ultra 模式可以让多个智能体协同工作。它通过[子智能体](agent-configuration/subagents.md) 加快复杂任务的处理速度，适合可拆分给多个子智能体的大型任务。

 Codex IDE extension  

<a name="选择模型-3"></a>

<a name="section-23"></a>

## 选择模型

使用编辑器下方的模型切换器选择可用模型和推理强度。

推理强度决定模型处理请求时投入多少精力进行推理。提高推理强度有助于改善复杂任务的结果，但也会延长处理时间并消耗更多 Token。建议先使用默认强度，在任务需要更深入的规划或分析时再提高强度。

Ultra 模式可以让多个智能体协同工作。它通过[子智能体](agent-configuration/subagents.md) 加快复杂任务的处理速度，适合可拆分给多个子智能体的大型任务。

<a name="_r36R_0H4_"></a>

Selections in this preview don't change your ChatGPT settings.

<a name="_r36R_0H1_"></a>

6 Sol Light, 2 of 6.

<a name="_r36R_0H2_"></a>

Use Left and Right arrow keys to adjust power.     ChatGPT desktop app / ChatGPT web  

选择即时可快速获得回复。对于较复杂的请求，ChatGPT 可能会提高推理强度。您也可以在发送消息前自行选择设置。

如果选定了多个模型，移动滑块时，模型和推理强度都可能随之改变。如果想固定使用一个模型，请点击选择器中的模型名称，然后选择一个可用模型。滑块随即会显示该模型支持的推理强度。重新选择原来的模型范围，即可再次通过滑块切换模型。

示例中的 Pro 账户可为 GPT-6.3 Astra 选择轻度、中和 Pro。Plus 套餐提供的 Astra 选项为轻度和中。您能看到的模型和设置取决于您的套餐、工作空间和功能推出进度。在发送后续消息前，您可以再次调整推理强度。

 ChatGPT desktop app / ChatGPT web / Codex CLI / Codex IDE extension  

<a name="推荐模型"></a>

<a name="section-24"></a>

## 推荐模型

如果模型选择器中有 [GPT-6.3 Astra](whats-new/gpt-63-astra.md) ，请用它处理涉及代码、应用或研究的高难度任务。您可以在 Codex 中使用 Astra 跨服务追踪并修复缺陷，然后测试修改。

日常编程、写作或综合多份资料时，可以选择 GPT-6.2 Sol。GPT-6.1 Terra 速度快、效率高，适合写作、视觉理解和计算机使用。Luna 适合目标明确、需要反复执行的任务。

要进一步了解哪些模型可用，请参阅帮助中心的[《ChatGPT 中的模型》](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) 。

![GPT-6.3 Astra](images/832a1ccc369ae1038375b000.webp)GPT-6.3 Astra

根据设计稿实现界面，调整动画使其与分镜脚本一致，或对照研究数据检验研究假设。

codex -m gpt-6.3-astraChatGPT网页版、移动版和桌面版CodexApp 和 CLICodex 默认上下文窗口272,000 个 Token![GPT-6.2 Sol](images/fc6bdde350ff7729cc508f82.webp)GPT-6.2 Sol

GPT-6.2 Sol 适合日常任务，例如编辑代码、起草报告或根据项目笔记制订计划。

codex -m gpt-6.2-solChatGPT网页版、移动版和桌面版CodexApp 和 CLICodex 默认上下文窗口500,000 个 Token       ChatGPT desktop app / ChatGPT web / Codex CLI / Codex IDE extension  

<a name="更多模型"></a>

<a name="section-25"></a>

### 更多模型

![GPT-6.2 Astra](images/01403153e48baeff0ef1f39d.webp)GPT-6.2 Astra

较早推出的 Astra 模型，适合复杂的编程和研究任务。

codex -m gpt-6.2-astraChatGPT网页版、移动版和桌面版CodexApp 和 CLICodex 默认上下文窗口272,000 个 Token![GPT-6 Astra](images/ee360bda19f3c44d82c0a087.webp)GPT-6 Astra

结合推理和计算机使用能力，处理涉及代码、应用和研究的复杂任务。

codex -m gpt-6-astra能力速度ChatGPT 桌面应用ChatGPT 网页版Codex CLICodex IDE 扩展程序ChatGPT 额度API 访问![GPT-6.1 Sol](images/d97030a48ec1edf4db340994.webp)GPT-6.1 Sol

较早推出的 Sol 模型，在 Codex 和 ChatGPT 中的默认上下文窗口为 500,000 个 Token。

codex -m gpt-6.1-sol能力速度桌面应用中的 ChatGPT 和 CodexChatGPT 网页版Codex CLICodex IDE 扩展程序ChatGPT 额度API 访问![GPT-6.1 Terra](images/ba9e0b6bc65c1eda156e7547.webp)GPT-6.1 Terra

这款模型快速高效，适合撰写条理清晰的文字，也擅长视觉理解和计算机使用。您可以用它起草提案、解读图表或处理应用中的信息。

codex -m gpt-6.1-terra能力速度桌面应用中的 ChatGPT 和 CodexChatGPT 网页版Codex CLIChatGPT 额度API 访问![6 Luna](images/0c67e063b38e798db0d50ec8.webp)6 Luna

对于目标明确、需要批量处理的任务，这是我们效率最高的模型，适合生成摘要、提取信息和完成范围明确的编程任务。

codex -m gpt-6-luna能力速度桌面应用中的 ChatGPT 和 CodexChatGPT 网页版Codex CLICodex IDE 扩展程序ChatGPT 额度API 访问   

要在 Codex 中增大 GPT-6.3 Astra 或 GPT-6.2 Sol 的上下文窗口，请设置 `model_context_window`，该配置项位于 [`config.toml`](config-file/config-advanced.md)  中。对于这两款模型，此设置均支持最多 872,000 个 Token。

请参阅[受支持的套餐和客户端](pricing.md) 、[额度费率](pricing.md) 以及帮助中心的[《ChatGPT 和 Codex》](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) 。

 ChatGPT desktop app / ChatGPT web / Codex CLI / Codex IDE extension  

<a name="如何选择模型"></a>

<a name="section-26"></a>

## 如何选择模型

先用您熟悉的任务试一试，看看结果是否符合预期。选择时，请考虑您愿意等待多久、完成任务所需的用量，以及任务对细节和判断力的要求。您可以随着工作内容的变化切换模型。

<a name="各模型擅长的任务"></a>

<a name="section-27"></a>

### 各模型擅长的任务

- GPT-6.3 Astra 适合最复杂的端到端任务。 如果涉及代码、应用或研究的任务需要持续推理，请选择 Astra。请提供源材料，说明结果必须满足哪些约束、通过哪些检查。 
- GPT-6.2 Sol 适合日常工作。 您可以用 Sol 编辑代码、起草文档，或综合多份资料制订计划。 
- GPT-6.1 Terra 适合日常写作和视觉任务。 如果需要清晰表达、解读图像和屏幕内容，或跨多个受支持的应用完成任务，请选择 Terra。您可以用它起草提案、审阅视觉材料，或根据源文档填写表单。 
- Luna 适合要求明确、可重复执行的任务。 如果您清楚什么样的结果才算合格，可以选择 Luna 来批量处理具体任务，例如提取、分类、转换信息或生成结构化摘要。 

<a name="试用示例"></a>

<a name="section-28"></a>

### 试用示例

将您自己的材料与以下提示词搭配使用，并告诉 ChatGPT 结果应包含哪些内容才能满足您的需要。

| 模型 | 任务 | 示例提示词 |
| --- | --- | --- |
| GPT-6.3 Astra | 分析复杂的决策问题。 | “对照我们的要求，比较这三份供应商提案。推荐一个方案，引用相关证据，并说明哪些假设发生变化可能会影响你的推荐。” |
| GPT-6.2 Sol | 根据多份材料起草工作文档。 | “根据这份项目简报、会议记录和时间表起草实施计划。指出各项工作的依赖关系，标出材料中相互矛盾的细节，并列出我们还需要做出的决定。” |
| GPT-6.1 Terra | 解读视觉信息。 | “查看这些仪表板截图，总结主要变化。引用图表中的标签和数值，并标出没有把握辨认清楚的内容。” |
| Luna | 按统一格式整理信息。 | “将这些会议记录整理成表格，列出待办事项、负责人和截止日期。如果缺少负责人或截止日期，请在相应位置标注‘未指定’。” |

请对照源材料核查结果，尤其要核对名称、数字和从图像中提取的细节。如果任务需要在网站或桌面应用中执行，请先查看[浏览器](browser.md) 和[计算机使用](computer-use.md) 的设置要求。

<a name="选择推理强度"></a>

<a name="section-29"></a>

### 选择推理强度

例如，改写一封简短的电子邮件时可以使用较低的强度。如果需要比较多个提案并权衡相互冲突的要求，可以提高强度。

使用 GPT-6.3 Astra 时，可以先选择轻度（配置值为 `low`），快速完成初步处理。如果想在保持推理强度不变的情况下加快 Token 生成速度，请从标准模式切换到[快速模式](agent-configuration/speed.md) 。

使用 GPT-6.2 Sol 时，建议先使用客户端选定的推理强度，再根据任务调整。对于 Luna，建议先选择高。对于 GPT-6 Astra，建议先选择轻度（配置值为 `low`）。如果任务需要更充分的规划、分析或核查，可以提高推理强度。

- 轻度（ChatGPT 桌面应用、ChatGPT 网页版和 IDE 扩展程序）或Low（CLI）适合范围明确、可以快速完成的任务。 
- 中兼顾速度和推理深度，适合需要较多规划的任务。 
- 高和极高适合步骤较多、涉及多个信息来源或需要权衡多种因素的复杂任务。 
[查看模型选择指南](model-selection.md) 

<a name="何时使用-max-或-ultra"></a>

<a name="section-30"></a>

### 何时使用 Max 或 Ultra

Max 让所选模型有更多时间针对单项任务进行推理。处理最复杂的问题时，如果推理深度比速度或用量更重要，可以选择 Max。如果您在桌面应用中使用 Codex 时看不到 Max，请检查应用设置。

Ultra 使用[子智能体](agent-configuration/subagents.md) 并行处理复杂任务的不同部分。如果您能将任务拆分成几项各有明确目标的工作，可以选择 Ultra。大多数任务无需使用 Max 或 Ultra。

GPT-6 Luna 支持的推理强度最高为 Max，不支持 Ultra。

在 CLI 中，使用 `/model` 选择模型，然后选择More reasoning…，即可查看该模型支持的 Max 或 Ultra 选项。

在 Codex 中，如果模型支持 Ultra，但桌面应用的模型滑块中未显示该选项，请前往设置 > 配置，然后开启在模型选择器滑块中显示 Ultra。

<a name="gpt-56-sol-和-terra-停用"></a>

<a name="section-31"></a>

## GPT-5.6 Sol 和 Terra 停用

2026 年 12 月 2 日，Codex 已从大多数用户的模型选择器中移除 GPT-5.6 Sol 和 GPT-5.6 Terra。自 12 月 23 日起，当您下次在受影响的对话中发送消息时，Codex 将自动切换到相应的替代模型。

- GPT-5.6 Sol → GPT-6.2 Sol 
- GPT-5.6 Terra → GPT-6.1 Terra 

[《模型发行说明》](https://help.openai.com/en/articles/9624314-model-release-notes) 列出了适用于 Daybreak Blue 以及将推理驻留地区设为阿联酋的工作空间的例外情况。

<a name="gpt-55-停用"></a>

<a name="section-32"></a>

## GPT-5.5 停用

自 2026 年 10 月 14 日太平洋夏令时间中午 12 点（UTC 19:00）起，通过 ChatGPT 登录 Codex 的用户无法再使用 GPT-5.5。OpenAI API 和使用 API 密钥进行身份验证的 Codex 会话不受影响。

如果您通过 ChatGPT 登录 Codex，请按套餐选择可用的替代模型。

- 对于 Plus、Pro、Business、Enterprise 和 Edu 套餐，如果 GPT-6.2 Sol（`gpt-6.2-sol`）可用，请选择该模型。 
- 对于免费版和 Go 套餐，如果桌面应用中提供 GPT-6 Luna（`gpt-6-luna`），请选择该模型。 

请将工作空间默认设置、已保存的模型设置、托管配置、自定义智能体、计划任务以及指定模型的脚本中的 `gpt-5.5` 替换为可用模型。

有关管理员操作指南，请参阅[工作空间中的可用模型](enterprise/workspace-model-availability.md) 。

 ChatGPT desktop app / Codex CLI / Codex IDE extension  

<a name="其他模型"></a>

<a name="section-33"></a>

## 其他模型

使用 API 密钥进行身份验证时，可用模型取决于您的 API 组织和项目。您仍可通过 OpenAI API 使用 GPT-5.5，也可以在使用 API 密钥进行身份验证的 Codex 会话中使用它。请参阅 [API 模型目录](https://developers.openai.com/zh-Hans/api/docs/models) 。

如果使用自定义模型提供商或网关，请使用与 Responses API 兼容的端点。有关配置方法，请参阅[自定义模型提供商](config-file/config-advanced.md) 。有关流式传输、工具和对话的要求，请参阅[网关兼容性](enterprise/gateway-compatibility.md) 。当前版本的 Codex 不支持 `wire_api = "chat"`，也不支持仅兼容 Chat Completions API 的端点。

<a name="已弃用的-codex-模型"></a>

<a name="section-34"></a>

## 已弃用的 Codex 模型

GPT-5.3-Codex-Spark 已于 2026 年 9 月 14 日停用，ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序均不再提供该模型。如果已保存的配置、自定义智能体或脚本指定了 `gpt-5.3-codex-spark`，请将其更新为[可用模型](models.md) 。请参阅 [Spark 停用公告](changelog.md) 。

对于通过 ChatGPT 登录 Codex 的用户，GPT-5.5 已于 2026 年 10 月 14 日太平洋夏令时间中午 12 点（UTC 19:00）停用。请将 `gpt-5.5` 替换为您的账户和客户端可用的模型。使用 API 密钥的会话不受影响。有关各套餐的替代模型和迁移清单，请参阅 [GPT-5.5 停用](models.md) 。

对于通过 ChatGPT 登录 Codex 的用户，`gpt-5.4` 和 `gpt-5.4-mini` 已于 2026 年 8 月 31 日停用。如果您的套餐和客户端提供相应的替代模型，请将 `gpt-5.4` 替换为 `gpt-6-sol`，将 `gpt-5.4-mini` 替换为 `gpt-6-luna`。对于 Enterprise 和 Edu 套餐，管理员必须先启用 Luna。请更新工作空间默认设置、已保存的模型设置、托管配置、自定义智能体和计划任务，改用可用的替代模型。

对于通过 ChatGPT 登录 Codex 的用户，`gpt-5.2` 和 `gpt-5.3-codex` 均已弃用。请更新仍引用这些模型的脚本、配置文件和 `codex exec --model` 命令。

GPT-5.4 停用不影响 OpenAI API，也不影响使用您自己的 API 密钥进行身份验证的 Codex 会话。要了解当前可用的 API 模型，请参阅 [API 模型页面](https://developers.openai.com/zh-Hans/api/docs/models) 。

<a name="配置默认本地模型"></a>

<a name="section-35"></a>

## 配置默认本地模型

ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序使用同一个 `config.toml` [配置文件](config-file/config-basic.md) 。要指定模型，请在配置文件中添加 `model` 条目。如果您未指定模型，ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序会使用推荐模型。以下示例在应用或 CLI 中选择 GPT-6.2 Sol。如果要与 IDE 扩展程序共用此文件，请选择您使用的所有客户端均支持的模型。

````
model = "gpt-6.2-sol"
````

---

[全书目录](../CATALOG.md) · [上一章 · 长时间任务](long-running-work.md) · [下一章 · 价格](pricing.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/models)
