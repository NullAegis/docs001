# 在 Linear 使用 Codex

[全书目录](../../CATALOG.md) · [上一章 · GitLab 合并请求](gitlab.md) · [下一章 · 开源项目](../open-source.md)

<details>
<summary>本章目录</summary>

- [设置 Linear 集成](#section-2)
- [将工作委派给 Codex](#section-3)
- [自动将议题分配给 Codex](#section-7)
- [数据使用、隐私与安全](#section-8)
- [使用提示与故障排查](#section-9)
- [连接 Linear 以在本地处理议题（MCP）](#section-10)

</details>

您可以在 Linear 议题中将工作委派给 Codex。将议题分配给 Codex，或在评论中提及 `@Codex`，Codex 就会创建云端聊天，并在议题中回复，告知您进度和结果。

付费套餐支持在 Linear 中使用 Codex（参见[定价](../pricing.md)）。

如果您使用的是 Enterprise 套餐，请让 ChatGPT 工作空间管理员在[工作空间设置](https://chatgpt.com/admin/settings)中开启 Codex 云端聊天，并启用 **Codex for Linear**（可在[连接器设置](https://chatgpt.com/admin/ca)中操作）。

<a name="section-2"></a>

## 设置 Linear 集成

1. 要设置 [Codex 云端聊天](../cloud.md)，请在 [Codex](https://chatgpt.com/codex) 中连接 GitHub，并为您希望 Codex 处理的代码仓库创建[环境](../environments/cloud-environment.md)。
2. 前往 [Codex 设置](https://chatgpt.com/codex/settings/connectors)，为您的工作空间安装 **Codex for Linear**。
3. 在 Linear 议题的评论串中提及 `@Codex`，以关联您的 Linear 账户。

<a name="section-3"></a>

## 将工作委派给 Codex

您可以通过以下两种方式委派工作：

<a name="section-4"></a>

### 将议题分配给 Codex

安装集成后，您可以像向团队成员分配议题一样，将议题分配给 Codex。Codex 会开始处理，并在议题中发布进度更新。

> Illustration: 将 Linear 议题分配给 Codex

<a name="section-5"></a>

### 在评论中提及 `@Codex`

您也可以在评论串中提及 `@Codex` 来委派工作或提问。Codex 回复后，您可以在同一评论串中继续这次聊天。

> Illustration: 在 Linear 议题的评论中提及 Codex

Codex 开始处理议题后，会[选择工作所用的环境和代码仓库](linear.md#section-6)。
如果您要指定代码仓库，请在评论中写明仓库名称，例如：`@Codex 请在 openai/codex 中修复这个问题`。

您可以通过以下方式跟踪进度：

- 打开议题中的**活动**，查看进度更新。
- 打开聊天链接，查看更详细的进展。

Codex 完成工作后，会发布摘要并附上该次聊天的链接，方便您创建 pull request。

<a name="section-6"></a>

### Codex 如何选择环境和代码仓库

- Linear 会根据议题的上下文推荐代码仓库。Codex 会选择与推荐的代码仓库最匹配的环境。如果请求不够明确，Codex 会使用您上次使用的环境。
- 聊天会在该环境的代码仓库映射中所列第一个代码仓库的默认分支上运行。如果您想更换默认代码仓库或添加更多代码仓库，请在 Codex 中更新代码仓库映射。
- 如果没有合适的环境或代码仓库可用，Codex 会在 Linear 中回复，说明如何解决问题，以便您重试。

<a name="section-7"></a>

## 自动将议题分配给 Codex

您可以通过分流规则自动将议题分配给 Codex：

1. 在 Linear 中打开**设置**。
2. 在**您的团队**下选择您的团队。
3. 在工作流设置中打开**分流**并启用该功能。
4. 在**分流规则**中创建规则，选择**委派** > **Codex**，并按需设置其他属性。

Linear 会自动将进入分流流程的新议题分配给 Codex。
使用分流规则时，Codex 会使用议题创建者的账户运行聊天。

> Illustration: Linear 分流规则自动将议题分配给 Codex

<a name="section-8"></a>

## 数据使用、隐私与安全

当您提及 `@Codex` 或将议题分配给 Codex 时，Codex 会接收议题内容，以了解您的请求并创建聊天。
数据处理遵循 OpenAI 的[隐私政策](https://openai.com/privacy)、[使用条款](https://openai.com/terms/)及其他适用的[政策](https://openai.com/policies)。
有关安全性的更多信息，请参阅 [Codex 安全文档](../agent-approvals-security.md)。

Codex 使用的大语言模型可能会出错。请务必审查回答和代码差异。

<a name="section-9"></a>

## 使用提示与故障排查

- **尚未连接**：如果 Codex 无法确认您的 Linear 连接，会在议题中回复并提供链接，供您连接账户。
- **所选环境不符合预期**：请在评论串中回复，指明您希望使用的环境（例如 `@Codex 请在 openai/codex 中运行此任务`）。
- **处理了错误的代码位置**：请在议题中补充上下文，或在提及 `@Codex` 的评论中给出明确指令。
- **更多帮助**：请参阅 [OpenAI 帮助中心](https://help.openai.com/)。

<a id="connect-linear-for-local-tasks-mcp"></a>

<a name="section-10"></a>

## 连接 Linear 以在本地处理议题（MCP）

如果您使用 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序，并希望所用工具能在本地访问 Linear 议题，请配置 Linear 模型上下文协议（MCP）服务器。

如需了解详情，请[查阅 Linear MCP 文档](https://linear.app/integrations/codex-mcp)。

IDE 扩展程序和 CLI 共用同一份配置，因此两者设置 MCP 服务器的步骤相同。

<a name="section-11"></a>

### 使用 CLI（推荐）

如果您已安装 CLI，请运行：

```bash
codex mcp add linear --url https://mcp.linear.app/mcp
```

系统会提示您登录 Linear 账户，并将其连接到 Codex。

<a name="section-12"></a>

### 手动配置

1. 在编辑器中打开 `~/.codex/config.toml`。
2. 添加以下内容：

```toml
[mcp_servers.linear]
url = "https://mcp.linear.app/mcp"
```

3. 运行 `codex mcp login linear` 登录。

---

[全书目录](../../CATALOG.md) · [上一章 · GitLab 合并请求](gitlab.md) · [下一章 · 开源项目](../open-source.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/third-party/linear)
