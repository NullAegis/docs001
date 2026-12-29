# 待办事项分类

[全书目录](../../../CATALOG.md) · [上一章 · 深度扫描](deep-scans.md) · [下一章 · 变更审查](code-changes.md)

<details>
<summary>本章目录</summary>

- [选择要分诊的安全发现](#section-1)
- [运行只读分诊](#section-2)
- [审查结果](#section-3)
- [后续步骤](#section-4)

</details>

使用 `$codex-security:triage-finding` 对照当前代码仓库审查已有的安全发现。此工作流执行只读静态分析：Codex 将每项发现视为有待证实的说法，通过检查代码仓库中的证据来判断其是否成立，整个过程不会执行代码。

请在以目标代码仓库为范围的 Codex 项目中运行此工作流。Codex 必须能够读取该代码仓库的源代码。Jira 和 Linear 连接器可以提供安全发现的数据，而获取 GitHub 上的安全发现需要经过身份验证的 GitHub REST 访问权限。无论从哪个来源获取发现，Codex 都需要能够读取源代码。

积压问题分诊以已有的安全发现为起点。要在代码仓库中查找新的漏洞，请[运行安全扫描](scans.md)。分诊不会修改代码仓库或实施修复。

<a name="section-1"></a>

## 选择要分诊的安全发现

您可以从以下来源提供一项或多项安全发现：

| 来源 | 需要提供的内容 | 要求 |
| --- | --- | --- |
| 粘贴的或保存在本地的安全发现 | SARIF 结果、CVE 或 GHSA 条目、安全公告、扫描工具生成的工单、漏洞赏金报告、Codex Security 生成的安全发现文件，或用自然语言描述的疑似漏洞。 | 无需连接器。 |
| Jira 或 Linear | 安全或漏洞工单的确切 URL 或标识符、Jira JQL 查询，或 Linear 团队、项目或搜索词。Codex 会在分诊前获取所选工单的内容。 | 需要对[通过 Atlassian Rovo 连接的 Jira](codex://plugins/plugin_connector_692de805e3ec8191834719067174a384) 或 [Linear](codex://plugins/plugin_asdk_app_69a089a326dc8191b32a3f2553f5be2c) 具有读取权限。 |
| GitHub | 指定代码仓库，并选择安全发现的来源：代码扫描、`Dependabot` 检出的漏洞和恶意软件、安全公告和私密漏洞报告，或所有来源。如果您未指定代码仓库，且当前 Codex 项目已关联 GitHub 代码仓库，Codex 会使用该代码仓库。默认不包含 GitHub 议题。如需纳入议题，请提供具体议题或明确要求包含 GitHub 议题。 | 需要通过 `gh auth token`、`GH_TOKEN` 或 `GITHUB_TOKEN` 等方式获得经过身份验证的 GitHub REST 访问权限，并有权读取所选代码仓库及相应类型的安全发现。 |

Codex 按输入顺序为每项安全发现保留一条结果，方便您追溯到原始记录。即使发现看起来重复，Codex 也不会合并或丢弃。

<a name="section-2"></a>

## 运行只读分诊

对于粘贴的安全发现或本地文件，您可以发送类似以下内容的提示词：

```text
请使用 $codex-security:triage-finding 对照当前代码仓库分诊以下已有的安全发现：

[Paste the findings or provide the artifact path.]
```

对于 Jira 或 Linear 工单，请指明要处理的工单，并要求仅以只读方式访问来源系统：

```text
请使用 $codex-security:triage-finding 从 [Jira or Linear issue URLs, identifiers, or query] 导入安全发现，并对照当前代码仓库进行分诊。
请勿修改原始工单。
```

对于 GitHub 上的安全发现，请指定代码仓库和发现来源：

```text
请使用 $codex-security:triage-finding 导入安全发现，并对照当前代码仓库进行分诊。发现来源为 [code scanning, Dependabot vulnerabilities and malware, security advisories and private vulnerability reports, or all]，请从 GitHub 代码仓库 [owner/repository] 获取这些发现。
```

要使用当前 Codex 项目关联的 GitHub 代码仓库，只需指定安全发现的来源：

```text
请使用 $codex-security:triage-finding 从 GitHub 导入安全发现，并对照当前代码仓库进行分诊。发现来源为 [code scanning, Dependabot vulnerabilities and malware, security advisories and private vulnerability reports, or all]。请使用当前 Codex 项目关联的 GitHub 代码仓库。
```

Codex 会检查当前源代码以及适用的 `SECURITY.md` 策略，然后为每项输入的安全发现给出判定。它会记录支持和反驳该发现的证据，以及尚未解决的问题。

<a name="section-3"></a>

## 审查结果

| 判定 | 含义 |
| --- | --- |
| `confirmed` | 代码仓库中的证据表明，在所述前提条件下，存在漏洞的代码路径可达，且会跨越受支持的安全边界。 |
| `not_actionable` | 代码仓库中的证据表明该发现不成立。例如，所用版本不受影响、相关代码路径不可达、防护措施有效，或受影响的功能未随产品发布。 |
| `needs_review` | 代码仓库中的证据不足以作出判断，因为所需信息缺失、含义不明确，或取决于运行时行为、环境或策略。 |

Codex 将 `confirmed` 和 `needs_review` 两类发现分别排序。在按优先级采取行动前，请审查判定理由、受影响的代码以及攻击者需要满足的前提条件。`confirmed` 判定基于静态证据，并不表示已在运行时复现问题。只有在您要求 Codex 更新原始工单时，它才会修改这些工单。

<a name="section-4"></a>

## 后续步骤

- `confirmed`：经人工确认需要修复后，使用 [`$codex-security:fix-finding`](fix-findings.md) 修复问题并验证修复效果。分诊会准备交接材料，但不会自动调用该技能。
- `needs_review`：如果运行代码可以补足缺失的证据，请使用 `$codex-security:validation` 在代码运行时检验该发现。请提供分诊结果中的问题描述、受影响的位置、前提条件、静态证据以及仍需证实的事项：

```text
  请使用 $codex-security:validation 对积压问题分诊结果中标识符为 [triage item ID or source ID] 的安全发现进行动态验证。请复现该问题或证明该发现不成立，记录测试内容，并列出仍不确定的事项。
```

  验证可能会构建或运行代码、创建测试或概念验证，也可能会调用实际接口。有关如何控制代码执行，请参阅 [Codex 审批与安全策略](../../agent-approvals-security.md)。

- `needs_review`：如果该发现是否成立取决于产品策略或部署情况，请先回答列出的待解决问题，再修改代码。
- `not_actionable`：请将证据与分诊记录一并保存。Codex 不会自动关闭或更新原始工单。
- 要查找所提供的积压问题之外的漏洞，请[运行安全扫描](scans.md)。

---

[全书目录](../../../CATALOG.md) · [上一章 · 深度扫描](deep-scans.md) · [下一章 · 变更审查](code-changes.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/plugin/triage-backlog)
