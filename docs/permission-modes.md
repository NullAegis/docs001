# 选择权限模式

[全书目录](../CATALOG.md) · [上一章 · 操作电脑](computer-use.md) · [下一章 · 认识 dots](dots.md)

<details>
<summary>本章目录</summary>

- [权限模式](#section-1)
- [选择模式](#section-2)
- [权限的工作原理](#section-3)

</details>

<a name="section-1"></a>

## 权限模式

权限设置决定桌面应用中的 ChatGPT 和 CLI 或 IDE 中的 Codex 如何执行本地操作，例如编辑文件、运行命令和访问互联网。您选择的模式决定 ChatGPT 可以自行执行哪些操作，以及哪些操作需要审查。

在 ChatGPT 桌面应用中，如果您尚未选择审批设置，且没有适用于您的工作空间审批策略，Codex 默认使用**替我审批**模式。

<a name="section-2"></a>

## 选择模式

打开编辑器下方的权限控件，查看或更改当前聊天的权限模式。

- 选择**替我审批**，即可将符合条件的请求提交给[自动审查](sandboxing/auto-review.md)。对于每个请求，独立的 AI 审查员都会检查相应操作是否符合您的指令和工作空间策略。
- 选择**请求审批**，即可自行审查请求。

> Illustration: 交互式权限模式示例。初始状态下，“替我审批”已选中，“完全访问权限”已启用。

可用模式取决于您的应用版本、执行环境、本地配置以及您所在组织的要求。不可用的模式可能会被禁用或隐藏。组织的管理要求也可能限制**请求审批**模式。

如果找不到**替我审批**，或该选项已被禁用，请参阅[权限故障排查](reference/troubleshooting.md#approve-for-me-is-missing-or-disabled)。

<a name="section-3"></a>

## 权限的工作原理

以下两项设置共同控制 ChatGPT 的操作：

- **沙盒**限定 ChatGPT 可以访问哪些文件和网络资源。
- **审批**设置决定 ChatGPT 何时在执行操作前暂停，或将请求提交给自动审查。

在标准工作空间设置下，**替我审批**和**请求审批**使用相同的沙盒。如果您使用自定义权限配置文件，请查看其中的文件和网络访问规则，了解智能体可以访问哪些资源。

在 ChatGPT 桌面应用或 IDE 扩展程序中，请使用编辑器下方的权限控件。

在 CLI 中，请输入 `/permissions`。有关技术细节，请参阅[沙盒](sandboxing.md)、[自动审查](sandboxing/auto-review.md)或[权限配置文件](permissions.md)。

---

[全书目录](../CATALOG.md) · [上一章 · 操作电脑](computer-use.md) · [下一章 · 认识 dots](dots.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/permission-modes)
