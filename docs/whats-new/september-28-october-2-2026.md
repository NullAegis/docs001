# 9 月 28 日至 10 月 2 日

[全书目录](../../CATALOG.md) · [上一章 · 10 月 5 日至 9 日](october-5-9-2026.md) · [下一章 · Codex 手册（Markdown）](../codex-manual.md)

<details>
<summary>本章目录</summary>

- [选择 GPT-6.1 Sol 处理复杂任务](#section-1)
- [将需要持续跟进的工作交给 dot](#section-2)
- [使用 GPT-6 Astra 超快模式](#section-3)
- [准备可重复使用的 Codex 云端环境](#section-4)
- [使用 Codex Security 云端扫描代码仓库](#section-5)
- [跨设备继续处理工作模式中的任务](#section-6)
- [在 ChatGPT 资料空间中协作](#section-7)
- [设置团队共享工作流](#section-8)
- [使用 ChatGPT 登录应用](#section-9)
- [扩展插件界面](#section-10)
- [响应 MCP 事件](#section-11)
- [自定义网站批注](#section-12)

</details>

[返回最新动态](../whats-new.md#september-28october-2-2026)

<a name="section-1"></a>

## 选择 GPT-6.1 Sol 处理复杂任务

[GPT-6.1 Sol](../models.md#gpt-61-sol) 的性能接近 Astra，成本也比 Astra 更低。如果您需要反复执行涉及代码、应用和文档的长时间任务，可以考虑使用它。您能否使用该模型取决于您的套餐、客户端和工作空间设置。详情请参阅[发布公告](../changelog.md#codex-2026-09-29-gpt-61-sol)和[定价说明](../pricing.md)。

<a name="section-2"></a>

## 将需要持续跟进的工作交给 dot

[dot](../dots.md) 是 ChatGPT 中始终在线的智能体，可以长期负责一项工作。您可以为 dot 设定目标，例如准备会前简报或跟踪项目进展，并指定它可以自行执行哪些操作。即使在两次对话之间，它也会继续推进工作，使用已连接的应用、创建文件，并将任务委派给 ChatGPT 工作或 Codex。

您可以先从一个 dot 开始，为它取名，并按自己的需要进行设置。您的 dot 有自己的云端计算机和浏览器。它会将结果交给您审阅，遇到需要您做决定的事项时，会通过支持的联系方式与您联系。您可以随时查看它的工作或调整方向。dot 正在逐步推出。有关支持的套餐、地区和设置要求，请参阅[可用范围](../dots.md#access)。

<a name="section-3"></a>

## 使用 GPT-6 Astra 超快模式

如果您使用每月 500 美元的 Pro 套餐，或符合条件的 Enterprise 或 Edu 套餐，即可在 Codex 和 ChatGPT 工作中使用[超快模式](../agent-configuration/speed.md#ultrafast-mode)。使用 Pro 套餐时，该模式会消耗套餐内用量或可用额度。Enterprise 的用量按工作空间协议结算，具体方式为扣除额度或按实际用量以美元计费。

Enterprise 工作空间默认关闭此功能。工作空间所有者可以为指定用户或整个工作空间启用它。如果工作空间要求在美国境外执行推理，则无法使用超快模式。

<a name="section-4"></a>

## 准备可重复使用的 Codex 云端环境

描述您的开发环境，让 Codex 安装依赖项、准备工具并测试工作流。[发布环境](../environments/cloud-environments.md)后，即可重复使用已准备好的文件系统。每个新任务都有独立的隔离工作空间。您能否使用此功能取决于您的套餐和工作空间设置。

<a name="section-5"></a>

## 使用 Codex Security 云端扫描代码仓库

[Codex Security 云端](../security/setup.md)已在网页版和桌面应用中推出研究预览版。如果您的工作空间已获得访问权限，请安装插件，以扫描已连接的 GitHub 代码仓库或监控新提交。创建 pull request 草稿前，请查看扫描结果、验证依据和可用补丁。

<a name="section-6"></a>

## 跨设备继续处理工作模式中的任务

如果您的工作空间已允许工作模式的云端任务访问本地计算机，您可以在桌面端启动新的 ChatGPT 工作任务，然后在网页端或移动端继续对话。任务可以使用已连接计算机上获准使用的文件和工具。执行需要使用该计算机的步骤时，请让计算机保持在线。现有任务会继续使用原来的模式。

请参阅[跨设备使用工作模式](../use-chatgpt-for-work.md#continue-work-across-devices)和[管理员设置指南](../enterprise/cloud-local-access.md)。

<a name="section-7"></a>

## 在 ChatGPT 资料空间中协作

如果您可以使用 [ChatGPT 资料空间](../space.md)，就可以在其中集中查看页面和已保存的文件。您可以请 ChatGPT 起草或修改页面，也可以直接编辑页面并与协作者共享。在页面中，您可以使用 `@ChatGPT` 或 `@dot` 请求帮助，也可以使用斜杠命令生成文本、图像和可视化内容。共享前，请查看可设置的权限。

请先阅读 [ChatGPT 资料空间入门指南](../space/getting-started.md)，或了解如何[协作编辑页面](../space/collaboration.md)。

<a name="section-8"></a>

## 设置团队共享工作流

- **在 Slack 和 Microsoft Teams 中使用 ChatGPT：** 您可以在获准使用的对话中提出任务请求，让 ChatGPT 使用当前部署已连接的工具执行任务。工作空间管理员可以[配置部署和访问权限](../enterprise/chatgpt-slack-and-teams.md)。
- **团队任务：** 使用团队的服务账号和获准使用的连接，运行[定时或由事件触发的任务](../enterprise/teams.md)，例如生成项目摘要。
- **工作空间连接：** 管理员可以为符合条件的团队和工作流[连接由公司管理的账号](../enterprise/shared-connections.md)。每个连接使用对应账号的权限。

功能是否可用以及支持哪些管理选项，取决于您的工作空间和功能推出进度。

<a name="section-9"></a>

## 使用 ChatGPT 登录应用

[使用 ChatGPT 登录](https://developers.openai.com/siwc/quickstart?translationFallback=zh-Hans)可让用户登录您的应用。符合条件的用户还可以使用其 ChatGPT 套餐发送 AI 请求。符合条件的 Plus 和 Pro 用户可以在参与计划的应用中使用套餐内用量。

商业应用登录功能目前仅面向部分合作伙伴试点开放。开源合作伙伴和部分非公开客户端可以使用 ChatGPT 套餐内用量。请从[开源集成指南](https://developers.openai.com/siwc/token-sharing-open-source?translationFallback=zh-Hans)开始。

<a name="section-10"></a>

## 扩展插件界面

开发者可以使用[插件扩展程序](https://developers.openai.com/zh-Hans/plugins/build/extensions)为 ChatGPT 添加侧边栏应用、对话面板、文件查看器和编辑器，以及表单。只有桌面应用支持在编辑器中使用 @ 提及。网页版扩展程序即将向免费版和 Go 用户开放。

<a name="section-11"></a>

## 响应 MCP 事件

通过 [MCP 事件](https://developers.openai.com/zh-Hans/plugins/build/mcp-events)，用户可以让 ChatGPT 监控来自您服务器的更新，并在收到符合条件的事件时采取行动。例如，用户可以让 ChatGPT 汇总新消息或回复针对文档的反馈。

ChatGPT 支持 MCP 事件规范草案中的 webhook 投递方式，目前不支持轮询和流式传输。

<a name="section-12"></a>

## 自定义网站批注

通过[批注扩展功能](../annotations-extensibility.md)，您可以指定用户能在您的网站上选中哪些内容，附加相关上下文，并提供控件，让用户在向 ChatGPT 发送反馈前预览更改。受支持版本的桌面应用在其内置浏览器中提供 Browser Annotation API。

---

[全书目录](../../CATALOG.md) · [上一章 · 10 月 5 日至 9 日](october-5-9-2026.md) · [下一章 · Codex 手册（Markdown）](../codex-manual.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/whats-new/september-28-october-2-2026)
