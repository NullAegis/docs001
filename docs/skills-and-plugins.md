# 技能与插件概览

[全书目录](../CATALOG.md) · [上一章 · 旧版云环境的网络访问](cloud/internet-access.md) · [下一章 · 构建技能](build-skills.md)

<details>
<summary>本章目录</summary>

- [使用技能处理重复性工作](#section-1)
- [创建技能](#section-2)
- [使用插件接入工具和共享工作流程](#section-3)
- [如何选择技能或插件](#section-4)

</details>

技能和插件为 ChatGPT 和 Codex 提供合适的指令、资源和工具，帮助它们完成重复性工作。这样，您就不必在每次聊天时都粘贴相同的提示词、模板、要求或流程说明。

[Watch: ChatGPT 中的插件](https://www.youtube.com/watch?v=pKwRNdDtai0)

- **技能**将特定任务或工作流程所需的指令和配套资源打包在一起。
- **插件**是一种可安装的软件包，可以包含技能和模型上下文协议（MCP）服务器。MCP 服务器提供工具，也可以包含自定义的 ChatGPT 用户界面。插件还可以包含适用于 Codex 运行时的[生命周期钩子](hooks.md)，可在 ChatGPT 和 Codex 中使用。

<a name="section-1"></a>

## 使用技能处理重复性工作

技能是一套可复用的工作流程，可指导 ChatGPT 或 Codex 执行特定任务。您可以把自己处理日常任务的方法写成技能。这样，每当遇到这项任务时，两款产品都可以按同一流程处理。

一项技能可以包含：

- 名称和描述，帮助 ChatGPT 和 Codex 判断何时适合使用该技能。
- 工作流程指令，说明具体步骤和预期结果。
- 配套资源，例如模板、示例、品牌指南、数据模式或已连接的工具。

如果一项任务需要采用固定的方法才能取得良好效果，技能就特别有用。例如，技能可以编写每日简报、审阅文档、制作演示文稿、按团队的写作规范撰稿，或每周从相同的已连接工具中收集信息。

您可以使用技能提高工作的一致性，将团队的最佳实践融入工作流程，并与团队共享标准流程，减少对未记录经验的依赖。

如果您的请求符合某项技能的用途，ChatGPT 和 Codex 可以自行选用该技能。您也可以明确指定要使用的技能。在 ChatGPT 中，您可以用 `@` 提及技能，在 Codex 中则可以用 `$` 提及技能。

<a name="section-2"></a>

## 创建技能

您可以先选一项经常执行的任务，把具体做法整理成一份供 ChatGPT 和 Codex 使用的操作指南。第一次创建技能时，可以从撰写周报、准备营销活动简报、跟进会议事项入手，也可以选择其他需要保持步骤和格式一致的任务。

您可以按以下步骤创建实用的技能：

1. **选定一项具体任务。** 记下您通常从哪些材料入手，例如文件、链接或笔记，并说明最终成果应是什么样子。
2. **描述工作流程。** 在 ChatGPT 中先输入 `@skill-creator`，在 Codex 中使用 `$skill-creator`。说明目标、要遵循的步骤、预期格式，以及技能每次都应包含或避免的内容。如果有模板或合适的示例，也请一并提供。
3. **检查并试用草稿。** 检查指令，再用一个符合实际场景的请求测试技能。如果执行时遗漏了步骤，或结果偏离了您想要的格式，请相应调整技能。
4. **安装并重复使用。** 启用技能后，ChatGPT 或 Codex 可以在处理相关请求时使用它，您也可以明确指定使用该技能。如果工作空间设置允许，您还可以与团队成员共享技能。

有关创建技能的更多细节，请参阅下面的专题指南。

[创建技能](build-skills.md)

使用 ChatGPT 和 Codex 创建、测试和共享可复用的技能。

<a name="section-3"></a>

## 使用插件接入工具和共享工作流程

插件让可复用的功能更易于安装和共享。一个插件可以将技能与 MCP 服务器组合起来，通过这些服务器获取 GitHub、Google Drive 或 Slack 等服务提供的工具和上下文。

ChatGPT 和 Codex 共用同一个插件目录。如果您想添加现成的工作流程，可以浏览这个目录，省去自行创建流程的步骤。安装插件后，您可以直接描述任务，也可以使用当前界面支持的调用语法，明确指定要使用的插件或插件内的技能。

[了解如何安装和使用插件](plugins.md)。

<a name="section-4"></a>

## 如何选择技能或插件

如果您需要一套可复用的指令来完成某项具体任务，请使用技能。如果您希望将指令与已连接的服务或其他工具组合成一个可安装的软件包，请使用插件。

要通过与 ChatGPT 对话来创建插件，请参阅[创建插件](build-plugins.md)。

需要迁移现有的自定义 GPT 工作流程？请参阅[将自定义 GPT 迁移到插件](migrate-custom-gpts.md)，了解如何准备工作空间、执行迁移、进行测试和共享成果。

您还可以使用[录制与回放](extend/record-and-replay.md)演示工作流程，该功能会将录制内容转化为可复用的技能。要打包并分发您自己的插件，请参阅[创建插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

如果您的插件需要连接到某项服务或提供 MCP 工具，请参阅[构建 MCP 服务器](https://developers.openai.com/zh-Hans/plugins/build/mcp-server)。当您的插件准备好接受公开审核时，请参阅[提交插件](https://developers.openai.com/zh-Hans/plugins/deploy/submission)。

如需查看更多可复用工作流程的示例，请参阅 [OpenAI Academy 的技能使用指南](https://openai.com/academy/skills/?utm_source=learn_website)。

---

[全书目录](../CATALOG.md) · [上一章 · 旧版云环境的网络访问](cloud/internet-access.md) · [下一章 · 构建技能](build-skills.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/skills-and-plugins)
