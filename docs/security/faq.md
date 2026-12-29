# Daybreak 常见问题

[全书目录](../../CATALOG.md) · [上一章 · Daybreak 设置](setup.md) · [下一章 · 通知](notifications.md)

<details>
<summary>本章目录</summary>

- [计费](#section-1)
- [扫描](#section-4)
- [扫描发现与验证](#section-11)
- [修复](#section-15)

</details>

按照[设置 Daybreak Defense Factory](setup.md) 中的步骤，即可完成首次云端扫描。如需在本地扫描，请根据您使用的工具参阅[插件指南](plugin.md)或 [CLI 指南](cli.md)。

<a name="section-1"></a>

## 计费

<a name="section-2"></a>

### 云端扫描如何计费？

代码仓库扫描和持续监控按 Token 用量和您套餐的费率计费，以额度或美元结算。您套餐自带的用量额度不适用于这些扫描。

代码仓库扫描和持续监控共用同一份额度。在工作空间中，所有成员共享这份额度。免费扫描额度不会过期。免费额度用完后，后续扫描将按您套餐的费率计费。

<a name="section-3"></a>

### 在哪里可以查看扫描费用？

打开**用量**，即可比较指定日期范围内各代码仓库的费用。**扫描费用**显示额度抵扣和费用减免前的金额。**剩余应付金额**显示额度抵扣和费用减免后仍需支付的金额。

<a name="section-4"></a>

## 扫描

<a name="section-5"></a>

### 扫描前需要构建项目吗？

即使项目未能成功构建，Daybreak 也可以分析源代码。验证时可能需要安装依赖项或构建出可运行的项目，才能复现问题。请在 [Codex 云端环境](../environments/cloud-environment.md)中配置这些前提条件。

<a name="section-6"></a>

### 支持哪些语言？

Daybreak 可以分析多种语言的源代码。分析结果取决于模型对相应语言和框架的推理能力，以及可用的代码仓库上下文。不同语言和组件的扫描覆盖程度可能有所不同，请查看报告，了解实际审查的范围。

<a name="section-7"></a>

### 应该使用哪种扫描方式？

要查找代码中已有的问题，请使用代码仓库扫描。要检查默认分支上的新提交，请使用持续监控。要定期审查代码仓库，请使用定时扫描。您还可以通过 [PR 审查](security-review.md#enable-pr-reviews-in-daybreak)在合并前检查更改。

<a name="section-8"></a>

### 可以暂停提交监控吗？

可以。打开**代码仓库**，选择相应的代码仓库，然后打开**持续扫描设置**。关闭**持续监控**并保存更改。您可以在同一处设置中重新启用监控。

<a name="section-9"></a>

### 可以编辑威胁模型吗？

可以。当架构、部署方式或安全假设发生变化时，请在受监控的代码仓库中打开**威胁模型**并更新其内容。更改将应用于后续扫描。[威胁模型指南](threat-model.md)说明了应包含哪些内容。

<a name="section-10"></a>

### 可以扫描托管在 GitLab 上的代码吗？

云端扫描使用已连接的 GitHub 代码仓库。对于托管在 GitLab 上的代码，您可以扫描[检出到本地的代码](setup.md#scan-your-local-checkout)，也可以[在 GitLab CI/CD 中运行 Codex Security CLI](cli/ci/gitlab.md)。

<a name="section-11"></a>

## 扫描发现与验证

<a name="section-12"></a>

### 验证能确认什么？

通过分析源代码，可以确认某条代码路径存在漏洞。如果复现用例或测试成功触发了问题，就能表明该问题确实会在运行时出现。请查看这项扫描发现所附的证据和问题出现的前提条件，判断您的系统是否受影响。如果无法运行验证，请明确哪些结论仍取决于系统在运行或部署时的实际行为。

<a name="section-13"></a>

### 验证失败后该怎么办？

请查看已尝试的验证步骤和可用日志。您的系统可能不受该问题影响，也可能是验证环境或测试未能触发该问题。在排除这项扫描发现之前，请先查明原因。

<a name="section-14"></a>

### 如果扫描没有报告任何发现，该怎么办？

请确认扫描已针对预期的代码仓库和修订版本完成，并查看扫描覆盖范围有哪些限制、哪些工作尚未完成。即使报告没有列出任何发现，也不能排除存在漏洞的可能。

<a name="section-15"></a>

## 修复

<a name="section-16"></a>

### Daybreak 会自动应用补丁吗？

Daybreak 会保存建议的补丁，供您审查。选择**使用 Codex 修复**，可以与 Codex 讨论或改进补丁。选择**创建 PR**，即可在 GitHub 上创建草稿 pull request。请参阅[审查建议的修复方案](findings-and-fixes.md#review-a-proposed-fix)。

<a name="section-17"></a>

### 如何判断补丁是否修复了问题？

请检查原问题是否仍可复现，以及正常功能是否仍能按预期工作。如果验证尚未完成，请记录哪些内容尚未测试。仅凭补丁、pull request 或状态变更，无法确认问题已修复。

---

[全书目录](../../CATALOG.md) · [上一章 · Daybreak 设置](setup.md) · [下一章 · 通知](notifications.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/faq)
