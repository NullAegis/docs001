# CLI 常见问题

[全书目录](../../../CATALOG.md) · [上一章 · CLI 参考](reference.md) · [下一章 · 批量任务](bulk-scans.md)

<details>
<summary>本章目录</summary>

- [代码仓库扫描](#section-1)
- [安全问题与覆盖范围](#section-4)
- [自动化与费用](#section-12)

</details>

如需安装 CLI 并运行首次扫描，请参阅 [CLI 快速入门](../cli.md)。

<a name="section-1"></a>

## 代码仓库扫描

<a name="section-2"></a>

### 为什么登录后扫描仍会使用 API 密钥？

如果您的环境中设置了 `OPENAI_API_KEY` 或 `CODEX_API_KEY`，即使您已通过 ChatGPT 或访问令牌成功登录，在没有交互式终端的情况下运行扫描，或以 JSON 或 JSONL 格式输出扫描结果时，扫描仍会默认使用环境变量中的 API 密钥。如果同时可以使用 ChatGPT 登录凭据，以文本格式输出结果的交互式扫描会提示您选择身份验证方式。试运行不会提示您选择，也不会加载凭据。

要使用已保存的凭据进行扫描，请明确指定身份验证方式：

```bash
npx @openai/codex-security scan . --auth chatgpt
```

要强制使用 `OPENAI_API_KEY` 或 `CODEX_API_KEY` 中的 API 密钥，请运行：

```bash
npx @openai/codex-security scan . --auth api-key
```

要让扫描默认使用已保存的凭据，请运行 `unset OPENAI_API_KEY CODEX_API_KEY`。有关所有支持的身份验证模式，请参阅 [CLI 参考](reference.md#select-scan-authentication)。

<a name="section-3"></a>

### 批量扫描中断后可以继续吗？

可以。使用原来的 CSV 文件和输出目录，再次运行同一条批量扫描命令。Codex Security 会跳过已完成扫描的代码仓库。

添加 `--max-attempts 3` 可在代码仓库或扫描出现临时错误时重试：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --max-attempts 3
```

即使仍有未覆盖的部分，已完成的扫描也会保留结果，不会重试。覆盖不完整不会导致批量扫描以退出码 `2` 结束。

<a name="section-4"></a>

## 安全问题与覆盖范围

<a name="section-5"></a>

### 团队在哪里可以查看以往的扫描结果？

列出代码仓库已保存的扫描记录：

```bash
npx @openai/codex-security scans list /path/to/repository
```

使用列表中的扫描 ID 查看该次扫描发现的安全问题：

```bash
npx @openai/codex-security scans show SCAN_ID
```

每次扫描完成后，报告、安全问题、清单和相关产物都会保存在一起。有关完整的目录结构，请参阅[扫描产物](reference.md#scan-artifacts)。

要查看已保存的扫描事件和工作进程事件，请运行 `scans logs SCAN_ID`。这些日志未经脱敏，可能包含源代码或凭据。

<a name="section-6"></a>

### 如果 CLI 无法保存扫描历史记录，该怎么办？

Codex Security 将扫描历史记录保存在工作台数据库中。如果默认状态目录不可写，请在代码仓库之外选择一个私有目录：

```bash
export CODEX_SECURITY_STATE_DIR=/path/outside/repository/codex-security-state
```

<a name="section-7"></a>

### 如何区分新发现的问题和已知问题？

列出代码仓库历次扫描发现的所有未关闭问题：

```bash
npx @openai/codex-security findings list /path/to/repository
```

列表会标明哪些问题在最近一次扫描中得到确认，哪些是之前发现、仍未关闭但本次扫描未确认的问题。

要比较两次扫描发现的问题，请运行：

```bash
npx @openai/codex-security scans compare PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

比较时，CLI 会按根因自动匹配问题，复用已保存的匹配关系，并区分新发现、持续存在、重新打开、未观察到、已解决和状态未知的问题。如果后续扫描在其检查的代码中没有发现之前的问题，该问题的状态为“未观察到”。只有明确以“已修复”为由关闭问题后，该问题才算已解决。对于路径被排除或匹配关系不确定的问题，其状态仍为未知。

<a name="section-8"></a>

### 如何反馈误报？

查看已保存的扫描结果，找到该问题在此次扫描中的记录 ID：

```bash
npx @openai/codex-security scans show SCAN_ID
```

记录该问题不适用的原因：

```bash
npx @openai/codex-security findings false-positive FINDING_OCCURRENCE_ID \
  --reason "The framework escapes this input before it reaches the query"
```

后续扫描同一代码仓库时，这段说明会作为上下文提供。每次扫描仍会独立检查当前源代码、防护措施和漏洞路径的可达性。将某个问题标记为误报不会屏蔽相应的规则、路径或漏洞类别。

有关命令的详细说明，请参阅[安全问题命令参考](reference.md#section-32)。

<a name="section-9"></a>

### 为什么重复扫描可能发现不同的问题？

即使扫描配置相同，AI 辅助扫描也可能得出不同的结果。请先重新运行基线扫描：

```bash
npx @openai/codex-security scans rerun BASELINE_SCAN_ID
```

重新运行时会沿用原扫描配置，并要求使用相同版本的插件。如果当前安装的插件版本已发生变化，命令会停止执行。

将基线扫描与新扫描进行比较：

```bash
npx @openai/codex-security scans compare BASELINE_SCAN_ID REPEAT_SCAN_ID
```

如果差异可能源于缺少上下文，请为各次扫描提供共用的架构和安全指南。匹配可以识别不同扫描中根因相同的问题，但无法保证每次扫描都得出相同结果。如果某个重要问题未在后续扫描中出现，请直接复查该问题。

<a name="section-10"></a>

### 团队如何确认修复是否生效？

在已检出修改后代码的工作目录中复查原先发现的问题。从该目录运行以下命令，传入原扫描报告并说明要验证的问题：

```bash
npx @openai/codex-security validate /path/to/original/findings.json \
  "Recheck the SQL injection in src/orders.ts:42 against the current code"
```

检查相关证据，确认漏洞利用路径已被阻断，且正常功能仍可使用。如果有原先用于复现问题的程序或回归测试，请运行它。如果无法执行检查，请在结果中注明仍有哪些不确定之处。

[扫描比较](reference.md#match-and-compare-findings)可以显示问题的变化，但仅凭某个问题未再次出现，无法确认修复已生效。

<a name="section-11"></a>

### 覆盖不完整意味着什么？

即使还有文件未经审查，扫描也可能以退出码 `0` 结束。要了解已记录的覆盖缺口，请查看 `scan.scope.limitations` 字段，该字段位于 `scan-manifest.json` 中。如果您要复查之前发现的问题，请确认新扫描覆盖了最初发现该问题的路径。

<a name="section-12"></a>

## 自动化与费用

<a name="section-13"></a>

### 深度扫描的时限如何生效？

启动深度扫描时，可设置工作进程的运行时限：

```bash
npx @openai/codex-security scan . --mode deep --max-time 90
```

默认时限和最长时限均为 5,760 分钟（96 小时）。分钟数可以是小数。达到时限时，扫描会停止发现新问题，报告会汇总已完成的审查结果。查看报告可了解已审查的区域和暂缓执行的工作。

要重复使用同一时限，请设置 `scan.max_time_minutes`，详见[项目配置](reference.md#configure-deep-scans)。批量扫描中的每次扫描尝试都会使用此时限。

<a name="section-14"></a>

### 扫描费用限额如何生效？

启动扫描前，可设置以美元计的预估费用限额：

```bash
npx @openai/codex-security scan . --max-cost 5
```

限额按预估费用计算，实际支出可能更高。正在处理的请求完成后，总费用可能超过限额。如果 Codex Security 汇总已完成的工作进程结果后，深度扫描达到限额，CLI 可以保存标记为已完成的扫描报告，并附上预算警告。此时 CLI 返回 `0`，如果发现的问题达到配置的严重程度阈值，则返回 `1`。如果无法生成有效的已完成扫描结果，CLI 会返回 `2` 并保留已有输出。

要在 CI 中运行扫描，请参阅 [CI/CD 概览](ci.md)。
要在每次提交前运行检查，请使用 [`install-hook`](reference.md#section-23)。

---

[全书目录](../../../CATALOG.md) · [上一章 · CLI 参考](reference.md) · [下一章 · 批量任务](bulk-scans.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli/faq)
