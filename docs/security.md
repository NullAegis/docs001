# Codex Security 概览

[全书目录](../CATALOG.md) · [上一章 · 推荐配置](cyber-safety/recommended-configuration.md) · [下一章 · 安全审查](security/security-review.md)

<details>
<summary>本章目录</summary>

- [选择运行方式](#section-1)
- [选择下一项任务](#section-2)

</details>

Codex Security 扫描代码以查找漏洞，并在报告中列出发现的安全问题及相应证据。您可以在 Daybreak Defense Factory 或 Codex 中运行扫描，也可以从终端或通过 SDK 运行扫描。

在 Daybreak Defense Factory 的**概览**页面中，您可以查看建议的修复方案，并跟踪各个代码仓库中[尚未解决和已修复的安全问题](security/findings-and-fixes.md)。

> Illustration: Daybreak 概览页面展示了三个代码仓库的修复建议、按严重程度划分的未解决安全问题，以及每天新增和已修复的安全问题数量的变化趋势。

<a name="section-1"></a>

## 选择运行方式

| 工具 | 适用场景 | 入门指南 |
| ------------------------ | --------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Daybreak Defense Factory | 扫描 GitHub 代码仓库，审查其他工具发现的安全问题，并与团队一起提出修复方案。 | [设置 Daybreak](security/setup.md) |
| Daybreak Red Team | 使用 Codex 测试正在运行的服务是否存在安全问题。 | [扫描主机](security/daybreak-red-team.md) |
| Codex Security 插件 | 在 Codex 中扫描本地代码仓库，并以交互方式逐一处理发现的安全问题。 | [运行首次本地扫描](security/plugin.md) |
| Codex Security CLI | 在终端中运行可重复执行的扫描，或在 CI 中添加检查。 | [CLI 快速入门](security/cli.md) |
| Codex Security SDK | 在应用或开发者工具中运行扫描并处理结果。 | [SDK 指南](security/sdk.md) |

<a name="section-2"></a>

## 选择下一项任务

| 任务 | 指南 |
| ----------------------------------------------------- | ------------------------------------------------------------------- |
| 针对某个服务进行扫描，或补充安全相关的上下文 | [运行安全扫描](security/plugin/scans.md) |
| 多次审查同一个代码仓库或文件夹 | [运行深度扫描](security/plugin/deep-scans.md) |
| 检查 pull request、提交或本地代码差异 | [审查代码变更](security/plugin/code-changes.md) |
| 评估其他扫描工具或问题跟踪系统中记录的安全问题 | [对积压问题进行分类和优先级排序](security/plugin/triage-backlog.md) |
| 生成补丁并检查它是否修复了问题 | [修复安全问题并验证修复效果](security/plugin/fix-findings.md) |
| 分享结果或分派修复任务 | [导出并跟踪安全问题](security/plugin/export-findings.md) |

如需自动运行扫描，请按照 CLI 指南[批量扫描代码仓库](security/cli/bulk-scans.md)或[在 CI 中运行扫描](security/cli/ci.md)。您可以在 [CLI 参考](security/cli/reference.md)中查阅命令和默认值。

Codex Security 扫描的是应用代码。有关 Codex 自身的权限和沙盒控制，请参阅[智能体审批与安全](agent-approvals-security.md)。

---

[全书目录](../CATALOG.md) · [上一章 · 推荐配置](cyber-safety/recommended-configuration.md) · [下一章 · 安全审查](security/security-review.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security)
