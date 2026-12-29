# CI/CD 概览

[全书目录](../../../CATALOG.md) · [上一章 · 批量任务](bulk-scans.md) · [下一章 · GitHub Actions 集成](ci/github.md)

<details>
<summary>本章目录</summary>

- [准备工作流](#section-1)
- [选择集成方式](#section-3)
- [选择严重性策略](#section-7)

</details>

在 CI 中运行 Codex Security，可以审查 Pull Request 或合并请求、扫描默认分支，并保存扫描发现的问题和扫描覆盖情况报告。

<a name="section-1"></a>

## 准备工作流

运行扫描需要 Codex Security 访问权限。请在 CI 提供商的密钥存储中将 OpenAI API 密钥保存为 `CODEX_SECURITY_API_KEY`，然后将其映射到扫描进程的 `OPENAI_API_KEY` 环境变量。

请只扫描您信任的代码仓库和更改。扫描会使用运行器的本地权限，且不会暂停等待审批。请将与扫描无关的凭据和部署步骤放在其他作业中。

<a name="section-2"></a>

### 使用已获批准的 Daybreak 模型

如果您通过[网络安全可信访问计划](../../cyber-safety.md#trusted-access-for-cyber)访问 Daybreak Blue，请将 GitHub Action 的 `model` 输入参数设为 `gpt-5.6-sol`，并将 `cyber-access-program` 设为 `daybreak_blue`。如果直接使用 CLI 运行扫描，请使用 `--model gpt-5.6-sol` 和 `--cyber-access-program daybreak_blue`。

请选择已启用 Daybreak Blue 且有权访问所选模型的项目，并使用该项目的 API 密钥。仅设置模型或计划并不能获得访问权限。有关 GitHub Action 的设置，请参阅[配置可选的 Daybreak 访问权限](ci/github.md#configure-optional-daybreak-access)。

<a name="section-3"></a>

## 选择集成方式

<a name="section-4"></a>

### 添加 GitHub Actions 工作流

请按照 [GitHub Actions 指南](ci/github.md)配置 Pull Request 检查和代码仓库定时扫描。Codex Security Action 会安装 CLI、保存报告，并添加作业摘要和源代码注释。

<a name="section-5"></a>

### 添加 GitLab CI/CD 流水线

请按照 [GitLab CI/CD 指南](ci/gitlab.md)配置合并请求扫描、默认分支扫描和定时扫描。先设置仅运行扫描的流水线，再添加报告处理和策略执行步骤，也可以选择修复问题并验证修复结果。

<a name="section-6"></a>

### 使用其他 CI 系统

安装公开发布的 `@openai/codex-security` 软件包，然后直接运行 CLI。使用 `--auth api-key` 进行身份验证，选择扫描代码仓库或代码差异，并将输出保存到 Git 工作树之外的私有目录中。您的运行器必须提供 [CLI 快速入门](../cli.md#check-the-prerequisites)中列出的依赖项。

有关扫描选项、差异扫描要比较的版本、报告格式、状态目录、输出目录和重试行为，请参阅 [CLI 参考文档](reference.md)。

<a name="section-7"></a>

## 选择严重性策略

起初仅将扫描结果作为参考。评估扫描发现的典型问题、扫描覆盖情况、成本和运行时间后，再决定在哪些情况下阻止合并。

严重性策略只评估本次扫描发现且严重性达到或超过所设阈值的问题。以往扫描发现但尚未解决的问题不会影响本次策略判定。请单独检查扫描的完整性，因为即使扫描不完整，也可能没有报告任何问题。

请按照 [GitHub Actions 指南](ci/github.md#choose-a-severity-policy)或 [GitLab CI/CD 指南](ci/gitlab.md#separate-reporting-from-policy-enforcement)配置策略执行方式。如果直接集成 CLI，请参阅[严重性策略的执行方式和退出码](reference.md#exit-codes-and-signals)。

---

[全书目录](../../../CATALOG.md) · [上一章 · 批量任务](bulk-scans.md) · [下一章 · GitHub Actions 集成](ci/github.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli/ci)
