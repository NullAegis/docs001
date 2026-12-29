# 安全加固

[全书目录](../../../CATALOG.md) · [上一章 · 变更审查](code-changes.md) · [下一章 · 修复与验证](fix-findings.md)

<details>
<summary>本章目录</summary>

- [准备证据](#section-1)
- [运行工作流](#section-2)
- [选择方案](#section-3)
- [使用扫描生成的加固指南](#section-4)

</details>

针对已发现的安全问题或反复出现的漏洞模式，您可以使用 `$codex-security:propose-security-hardening` 比较结构或架构层面的改动方案。分析可以从已完成的扫描结果、您提供的问题清单、漏洞披露报告或安全事件报告、评估文档或源代码入手。Codex 会比较不同方案，并说明各自涉及的工程权衡。只有在您选定方案并要求 Codex 实施后，Codex 才会修改代码仓库。

<a name="section-1"></a>

## 准备证据

请向工作流提供以下材料：

- 扫描目录，或收集到的问题清单和报告。
- 目标源码树，以及可提供的修订版本或快照。
- 能够佐证所发现问题的概念验证（PoC）、跟踪记录、事件证据或评估材料。
- 对性能、内存、兼容性、可靠性、运维、交付时间或改动范围的限制。

例如，如果多个问题都涉及缺少授权检查，可以比较两种做法：让各处理程序共用一个授权检查，或在每个处理程序中分别执行授权检查。

<a name="section-2"></a>

## 运行工作流

您可以发送类似下面的提示词：

```text
请使用 $codex-security:propose-security-hardening，将 [scan directory or finding paths] 中的材料与 [source tree and revision] 对照分析。根据证据提出多种结构层面的加固方案，说明各方案在工程上的权衡，并提供改动前后的对比图、迁移计划和实施交接说明。请勿修改代码仓库。
```

<a name="section-3"></a>

## 选择方案

在选择方案之前，请检查提案是否满足以下要求：

- 说明每项建议改动与已发现问题的关系，并指出源代码和威胁模型中的相应依据。
- 描述当前设计，并说明新设计应维持哪些安全不变量。
- 比较不同方案，涵盖剩余风险、性能、可靠性、运维、兼容性和迁移成本。
- 用证据支持推荐方案，并列出假设和尚待解答的问题。
- 提供上线、验证、回滚和实施指导。
- 明确区分已观察到的事实、据此作出的推断，以及拟议设计应具备的特性。

<a name="section-4"></a>

## 使用扫描生成的加固指南

如果标准扫描、深度扫描或变更扫描发现了可报告的问题，您可以要求 Codex 汇总加固方案。Codex 会将方案汇总写入 `hardening/hardening.md`，将结构化分析写入 `hardening/hardening.json`，并将配套提案或示意图保存在 `hardening/` 目录下。扫描生成的 `report.md` 中包含指向方案汇总的链接。

请完整保留扫描目录及其结构，以确保这些链接仍然可用。如需查看加固方案所依据的各份报告，请参阅[编写漏洞报告](vulnerability-reports.md)。

---

[全书目录](../../../CATALOG.md) · [上一章 · 变更审查](code-changes.md) · [下一章 · 修复与验证](fix-findings.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/plugin/security-hardening)
