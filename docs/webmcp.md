# WebMCP 站点工具

[全书目录](../CATALOG.md) · [上一章 · Hooks 钩子](hooks.md) · [下一章 · 浏览器批注扩展](annotations-extensibility.md)

<details>
<summary>本章目录</summary>

- [WebMCP 与 MCP 的区别](#section-1)
- [站点工具在浏览器中的工作方式](#section-2)
- [示例：查阅 OpenAI 文档](#section-3)
- [安全与用户控制](#section-4)
- [限制](#section-5)
- [为您的网站添加 WebMCP 支持](#section-6)

</details>

站点工具是 ChatGPT 对 [WebMCP 标准提案](https://webmachinelearning.github.io/webmcp/)的实现。通过 WebMCP，网站可以在保留现有用户界面的同时，直接向 AI 智能体提供可执行的操作。您和智能体可以在同一登录会话中操作同一个实时页面。

如果网站提供这些工具，ChatGPT 和 Codex 就可以在 ChatGPT 桌面应用的[内置浏览器](browser.md)中发现并使用它们。

使用站点工具需要满足两个条件：模型支持站点工具，且当前页面提供工具。您的账户或托管工作空间的浏览器策略可以授予访问权限。您的浏览器设置和站点权限仍然适用。

<a name="section-1"></a>

## WebMCP 与 MCP 的区别

[模型上下文协议（MCP）](https://modelcontextprotocol.io/docs/learn/architecture)将 AI 应用连接到本地或远程服务器。MCP 工具无需打开网页即可运行，例如在某项服务中搜索内容，或通过 API 管理记录。

通过 [WebMCP](https://github.com/webmachinelearning/webmcp)，网站可以将自身功能以一组预定义工具的形式提供给智能体。智能体访问网站时即可发现这些工具，用户无需另行安装 MCP 服务器或配置其他连接就能使用这些功能。

当您和智能体需要查看相同的内容时，例如一起编辑画布或查看仪表板，这种方式尤其方便。[配备 MCP 服务器的插件](https://developers.openai.com/zh-Hans/plugins/build/mcp-server)可以提供无需打开网页即可使用的集成功能。网站可以同时支持这两种方式。

<a name="section-2"></a>

## 站点工具在浏览器中的工作方式

在内置浏览器中打开网站，然后请 ChatGPT 或 Codex 协助您完成任务。如果页面提供站点工具，智能体就可以在您正在查看的网站上发现并执行相关操作。例如，文档编辑器可以让智能体查找某个章节，或留下评论供您审阅。

在浏览器地址栏中选择**站点工具**，即可查看网站提供了哪些工具。选择**可用的站点工具**可查看各个工具的详情。网站执行操作前，浏览器会检查每个请求。智能体可以查看页面，了解发生了哪些变化。如果有近期活动记录，请选择**最近使用**，打开**来源**并查看相应的工具调用记录。

在本例中，展开**可用的站点工具**即可查看 [Margin](https://margin-local-docs.openai.chatgpt.site) 提供的工具。

> Illustration: ChatGPT 内置浏览器显示 Margin 的站点工具菜单，其中有 10 个可用工具。

工具属于提供它们的页面。关闭或离开页面后，该页面的工具可能不再可用。如果没有合适的工具，智能体仍有可能通过常规浏览器功能完成操作。

<a name="section-3"></a>

## 示例：查阅 OpenAI 文档

ChatGPT Learn 和 OpenAI Developers 提供用于查找和阅读文档的站点工具。在编辑器中选择**在 ChatGPT 中打开**，即可在桌面应用的浏览器中打开 Learn。旁边会显示一个新聊天，其中已填好以下提示词，您可以直接发送。

**Prompt:**

```text
请查找介绍如何构建可复用技能的文档，打开相关页面，并说明我应该在什么情况下将技能做成插件。
```

智能体可以使用以下工具搜索、阅读并打开相关页面：

| 工具 | 用途 |
| ----------------------- | ------------------------------------------------------------------------ |
| `search_openai_docs` | 搜索 OpenAI 文档。 |
| `lookup_page` | 根据路径或 URL 读取文档页面。 |
| `lookup_context` | 读取当前文档页面的路由和选中的文本。 |
| `navigate_to_page` | 在当前文档站点上打开匹配的页面。 |
| `generate_custom_guide` | 开始生成定制的构建指南或学习指南，并返回生成状态和指南链接。 |

Docs Agent 会异步生成定制指南。收到链接时，指南可能仍在生成中。

<a name="section-4"></a>

## 安全与用户控制

网站提供的工具定义和结果均属于不可信内容。仅凭工具名称或工具的只读声明，无法确定它实际会执行哪些操作。网站中的指令不能授权智能体分享无关信息或执行敏感操作。

在内置浏览器中，每次工具调用在执行前都会经过安全审查。常规的网站访问和操作确认策略仍然适用，包括发送消息、购物、删除数据或更改权限等可能产生重大影响的操作。浏览器会将每次调用与发起调用的页面及对应工具的注册信息关联起来。这些检查可以降低风险，但无法保证网站或其输出内容可信。

您可以关闭**启用站点工具**开关，该开关位于**设置 > 浏览器 > 权限**中。在分享敏感信息或依据某项更改采取行动前，请先检查网站、请求执行的操作及其结果。

请通过 OpenAI 的[安全漏洞赏金计划](https://bugcrowd.com/engagements/openai)报告安全漏洞。如需报告 AI 安全风险，请参阅 [AI 安全漏洞赏金计划](https://openai.com/index/safety-bug-bounty/)。请遵循相应计划的受理范围和提交说明。

<a name="section-5"></a>

## 限制

站点工具目前只能在 ChatGPT 桌面应用的内置浏览器中运行。

<a name="section-6"></a>

## 为您的网站添加 WebMCP 支持

您可以请 Codex 为您正在开发的 Web 应用或[站点](sites.md)添加 WebMCP 支持。请说明智能体应能执行哪些操作，并要求 Codex 复用应用现有的逻辑和权限设置。

使用 JavaScript 注册工具，或为 HTML 表单添加 WebMCP 属性。内置浏览器可以发现顶层页面中的工具，也可以发现同源和跨源 iframe 中的工具。每个框架都必须使用安全上下文。浏览器会针对提供工具的源检查访问权限。即使省略 `exposedTo`，智能体也能发现工具。

先选择一项应用已经支持的操作，例如：

- 在仪表板中，让智能体设置日期范围并查看图表所依据的数据。
- 在文档编辑器中，让智能体查找章节、提出修改建议或留下评论供您审阅。
- 在旅行规划应用中，让智能体在您查看地图时比较方案并更新行程。

您也可以自行编写代码。在页面的 JavaScript 模块中，先检查浏览器是否支持工具注册，再注册工具。以下示例注册了一个只读工具，用于返回当前页面的标题：

```typescript
if (typeof document.modelContext?.registerTool === "function") {
  await document.modelContext.registerTool({
    name: "get_page_title",
    description: "Read the title of the current page.",
    inputSchema: {
      type: "object",
      properties: {},
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true },
    execute: async () => ({ title: document.title }),
  });
}
```

兼容的智能体可以发现 `get_page_title` 并获取页面的当前标题。如果工具接受参数，请在输入模式中描述这些参数，并在 `execute` 处理函数中使用它们来调用应用的现有逻辑。

请限制工具接受的输入范围，说明操作可能产生的副作用，并返回足够的信息以便验证结果。沿用应用现有的身份验证、授权和输入验证机制。保留常规界面，以便用户和不支持 WebMCP 的浏览器继续使用。

有关 API 的详细信息和示例，请参阅 [WebMCP 规范](https://webmachinelearning.github.io/webmcp/)和 [Chrome 开发者指南](https://developer.chrome.com/docs/ai/webmcp)。

---

[全书目录](../CATALOG.md) · [上一章 · Hooks 钩子](hooks.md) · [下一章 · 浏览器批注扩展](annotations-extensibility.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/webmcp)
