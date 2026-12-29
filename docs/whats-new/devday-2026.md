# DevDay 2026

[全书目录](../../CATALOG.md) · [上一章 · Chat 与 Work 整合](chat-and-work.md) · [下一章 · GPT-6.3 Astra](gpt-63-astra.md)

<details>
<summary>本章目录</summary>

- [ChatGPT](#section-1)
- [Codex](#section-5)
- [站点和插件](#section-9)
- [API](#section-15)
- [企业版](#section-18)

</details>

[返回最新动态](../whats-new.md#devday-2026)

2026 年 9 月 29 日

<a name="section-1"></a>

## ChatGPT

<a name="section-2"></a>

### 认识您的 dot

dot 是始终在线的智能体，可以长期负责您交给它的工作。您可以为 dot 设定目标，并明确它能自行处理哪些事项。它会在自己的计算机上使用已连接的应用，在两次对话之间继续推进任务，并将结果交给您审阅。遇到需要您判断的事情时，它会主动联系您。dot 正逐步向符合条件的账户开放。

[认识您的 dot](../dots.md)
[开放范围](../dots.md#access)
[管理员指南](../enterprise/dots-admin-guide.md)

<a name="section-3"></a>

### 跨设备继续任务

在桌面端的 ChatGPT 工作模式中新建同步任务，然后在网页端或移动端继续处理。已连接的计算机只要保持在线，就能执行需要使用其本地文件和工具的步骤。现有任务会保留原有模式。

[跨设备继续聊天](../use-chatgpt-for-work.md#continue-work-across-devices)
[设置同步](../enterprise/cloud-local-access.md)

<a name="section-4"></a>

### ChatGPT 资料空间

将文件和页面集中在一处。您可以与 ChatGPT 一起起草和修改内容，也可以直接编辑自己的作品，并邀请协作者查看、评论或编辑。

[开始使用](../space/getting-started.md)
[页面](../space/pages.md)
[与智能体协作](../space/agents.md)
[多人协作](../space/collaboration.md)
[管理员指南](../enterprise/chatgpt-space.md)

<a name="section-5"></a>

## Codex

<a name="section-6"></a>

### 在 Codex 中使用 Astra Ultrafast

使用每月 500 美元的 Pro 套餐，或符合条件的 Enterprise 或 Edu 套餐，即可在 Codex 和 ChatGPT 工作模式中使用 GPT-6 Astra Ultrafast。Enterprise 工作空间的所有者可以控制访问权限。要求推理在美国境外进行的工作空间无法使用此功能。

[超快模式](../agent-configuration/speed.md#ultrafast-mode)
[套餐和用量](../pricing.md)

<a name="section-7"></a>

### 可复用的云端环境

描述您的开发环境，让 Codex 完成配置和测试，然后发布环境。新任务会在隔离的工作空间中启动，使用预先准备好的文件系统。即使您的计算机处于睡眠状态，您也可以从网页端、移动端或桌面端继续处理云任务。

[云端环境](../environments/cloud-environments.md)

<a name="section-8"></a>

### Codex Security 云端版

使用现已开放研究预览的 Security 云端版插件，扫描已连接的 GitHub 代码仓库或监控新提交。创建 pull request 草稿前，请先审查发现的问题、验证依据和补丁。

[设置 Security 云端版](../security/setup.md)
[威胁模型](../security/threat-model.md)

<a name="section-9"></a>

## 站点和插件

<a name="section-10"></a>

### 使用 ChatGPT 登录

让用户使用 ChatGPT 登录您的应用。符合条件的 Plus 和 Pro 用户还可以使用自己的 ChatGPT 套餐在应用中发起 AI 请求。商业应用的登录功能目前仅面向部分合作伙伴试点开放。开源合作伙伴和部分非公开客户端可使用 ChatGPT 套餐处理请求。

[快速入门](https://developers.openai.com/siwc/quickstart?translationFallback=zh-Hans)
[开源应用](https://developers.openai.com/siwc/token-sharing-open-source?translationFallback=zh-Hans)

<a name="section-11"></a>

### 在站点中使用已连接的数据

构建站点，让站点使用每位访客自己已连接的应用。仅限工作空间内部访问的私有站点可在启用插件功能后使用插件。访客自行选择账户并授权访问。

[使用插件构建站点](../sites.md#load-visitor-data-via-plugins)
[共享和访问权限](../sites.md#control-access-and-secrets)

<a name="section-12"></a>

### 插件扩展程序

为 ChatGPT 添加侧边栏应用、对话面板、文件查看器和编辑器，以及表单。只有桌面应用支持在编辑器中使用提及功能。面向免费版和 Go 用户的网页端扩展程序即将推出。将界面与插件的工具和技能一起打包。

[构建扩展程序](https://developers.openai.com/zh-Hans/plugins/build/extensions)
[打包插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)

<a name="section-13"></a>

### MCP 事件

用户可以让 ChatGPT 监控来自您的 MCP 服务器的更新，并在收到符合条件的事件时采取行动。ChatGPT 支持 MCP 事件规范草案中定义的 webhook 投递方式。

[构建事件订阅](https://developers.openai.com/zh-Hans/plugins/build/mcp-events)

<a name="section-14"></a>

### 网站批注

指定用户可以选择哪些内容，附上相关上下文，并添加控件，让用户在向 ChatGPT 发送反馈前预览更改。浏览器批注 API 可在受支持的桌面应用内浏览器中使用。

[扩展批注功能](../annotations-extensibility.md)

<a name="section-15"></a>

## API

<a name="section-16"></a>

### GPT-6.1 Sol

在复杂编程任务和专业工作中，GPT-6.1 Sol 以更低的成本提供接近 Astra 的性能。您可以在已开放该模型的 API 和 Codex 中使用它。该模型支持 Responses 的多智能体功能（测试版），并支持在标准、弹性和批处理模式下将数据驻留在欧盟。

[API 模型](https://developers.openai.com/zh-Hans/api/docs/models/gpt-6.1-sol)
[Codex 开放范围](../models.md#gpt-61-sol)
[多智能体功能（测试版）](https://developers.openai.com/zh-Hans/api/docs/guides/responses-multi-agent)

<a name="section-17"></a>

### 在 API 中使用 Astra Ultrafast

在 Responses API 中使用 GPT-6 Astra Ultrafast，可以缩短生成相邻输出 Token 的时间间隔。此功能受速率限制，支持全球处理和美国数据驻留。

[超快模式指南](https://developers.openai.com/zh-Hans/api/docs/guides/ultrafast-mode)
[定价](https://developers.openai.com/zh-Hans/api/docs/pricing?latest-pricing=ultrafast)

<a name="section-18"></a>

## 企业版

<a name="section-19"></a>

### 在 Slack 和 Teams 中使用 ChatGPT

将 ChatGPT 引入已获批准的对话，让它使用部署中已连接的工具。您可以为每个部署指定哪些用户可以使用它，以及它可以访问哪些频道。

[Slack 和 Teams 指南](../enterprise/chatgpt-slack-and-teams.md)

<a name="section-20"></a>

### 团队任务

使用团队的服务账户和已获批准的连接，运行计划任务或由事件触发的任务。

[设置团队任务](../enterprise/teams.md)

<a name="section-21"></a>

### 工作空间连接

为受支持的团队和工作流连接由公司管理的账户。每个连接使用对应账户的权限。

[管理共享连接](../enterprise/shared-connections.md)

<a name="section-22"></a>

### 智能体安全

控制智能体可以使用哪些工具，以及如何访问文件和网络。您可以设置工作空间策略，管理任务在本地和 Codex 云端的执行方式。工作模式的云端执行有单独的控制设置。

[智能体安全](../enterprise/agent-security.md)
[托管配置](../enterprise/managed-configuration.md)
[工作模式同步](../enterprise/cloud-local-access.md)

---

[全书目录](../../CATALOG.md) · [上一章 · Chat 与 Work 整合](chat-and-work.md) · [下一章 · GPT-6.3 Astra](gpt-63-astra.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/whats-new/devday-2026)
