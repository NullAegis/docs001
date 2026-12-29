# 网络搜索

[全书目录](../CATALOG.md) · [上一章 · 数据可视化](visualizations.md) · [下一章 · 浏览器](browser.md)

<details>
<summary>本章目录</summary>

- [使用深度研究探索某个主题](#section-3)
- [使用深度研究探索某个主题](#section-4)
- [配置本地网页搜索](#section-5)

</details>

ChatGPT 内置第一方网页搜索工具。请将所有网页搜索结果视为不可信输入。

**app**

在 ChatGPT 桌面应用中，您可以在聊天时询问最新信息。ChatGPT 会将搜索活动与其他工具调用一并记入聊天记录。

<a id="app-research-a-topic-in-work"></a>

<a name="section-3"></a>

## 使用深度研究探索某个主题

使用桌面应用中的深度研究插件，可以让 ChatGPT 参考多个来源开展研究，并生成一份可供您审阅的报告。

1. 在 ChatGPT 中打开[**插件**](plugins.md)。
2. 选择**深度研究**。如有需要，请先安装或启用该插件，然后选择**立即试用**以开始聊天。
3. 说明您要研究的问题、研究范围以及需要什么样的结果。附上相关文件或提供已连接应用中的上下文信息。
4. 审阅报告并查看其引用的来源，然后在聊天中继续提问。

插件是否可用取决于您的账号和工作空间设置。

**web**

在 ChatGPT 网页版中，您可以询问最新信息或要求提供来源。ChatGPT 使用网页搜索时，聊天中会显示搜索结果及引用来源。工作空间设置可能会限制网页搜索的使用。

<a id="web-research-a-topic-in-work"></a>

<a name="section-4"></a>

## 使用深度研究探索某个主题

如果您需要参考多个来源研究某个问题，并希望获得一份可供审阅的报告，可以使用深度研究。

1. 在 ChatGPT 中开始聊天。
2. 打开 **+** 菜单。如果您的账号和工作空间支持深度研究，请选择**深度研究**。
3. 说明您要研究的问题、研究范围以及需要什么样的结果。附上相关文件或提供已连接应用中的上下文信息。
4. 审阅报告并查看其引用的来源，然后在聊天中继续提问。

例如：“研究三种减少办公场所食堂食物浪费的方法。比较支持各方法的证据、所需成本和实施条件。”

**cli**

在 CLI 中，传入 `--search` 参数即可在本次运行中获取实时搜索结果：

```bash
codex --search "Summarize the latest release notes for this dependency"
```

每次搜索都会以 `web_search` 条目的形式出现在交互记录和 `codex exec --json` 的输出中。

**ide**

在编辑器中工作时，您可以通过 IDE 扩展程序让 Codex 执行搜索。扩展程序使用所连接的 Codex 主机的搜索模式。搜索活动会显示在聊天记录中。

**app,cli,ide**

<a name="section-5"></a>

## 配置本地网页搜索

在本地 Codex 聊天中，Codex 默认启用缓存搜索。缓存模式使用 OpenAI 维护的索引，无需实时抓取任意网页。这能降低提示词注入风险，但无法完全消除风险。

网页搜索是一项托管工具，与沙盒中本地命令的网络访问相互独立。它不使用权限配置中的网络代理或域名允许列表，即使禁用了命令的网络访问，网页搜索仍可能可用。请根据需要使用 `web_search`、`tools.web_search.allowed_domains` 和由管理员管理的 `allowed_web_search_modes` 配置搜索。搜索域名过滤规则不会限制本地命令的网络流量，也不会限制应用、连接器或 MCP 服务器。

如果您的任务依赖最新信息，请使用实时搜索。将 `web_search = "live"` 写入 `config.toml` 即可启用实时搜索。要关闭网页搜索工具，请设置 `web_search = "disabled"`。在 `"indexed"` 模式下，只有经搜索索引放行的请求才能访问外部网页。当 Codex 以完全访问权限运行时，网页搜索默认返回实时结果。有关配置文件的位置和优先级，请参阅[配置基础](config-file/config-basic.md)。

<a name="section-6"></a>

### 使用自定义模型提供商进行搜索

如果自定义模型提供商支持兼容的搜索端点，可以按以下方式声明该提供商支持独立网页搜索：

```toml
model_provider = "custom"
web_search = "live"

[model_providers.custom]
name = "Custom Responses provider"
base_url = "https://example.com/v1"
env_key = "CUSTOM_RESPONSES_API_KEY"
supports_standalone_web_search = true
```

自定义提供商的默认设置为 `supports_standalone_web_search = false`。独立网页搜索仍在开发中，默认关闭。仅设置此提供商能力并不会启用该功能。提供商、所选模型和运行时都必须支持独立搜索。工作空间的搜索限制和由管理员设置的搜索限制仍然适用。

**app,cli,ide**

有关 Codex 云端环境的网络访问范围，请参阅[互联网访问](cloud/internet-access.md)。

---

[全书目录](../CATALOG.md) · [上一章 · 数据可视化](visualizations.md) · [下一章 · 浏览器](browser.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/web-search)
