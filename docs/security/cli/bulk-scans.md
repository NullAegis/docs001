# 批量任务

[全书目录](../../../CATALOG.md) · [上一章 · CLI 常见问题](faq.md) · [下一章 · CI/CD 概览](ci.md)

<details>
<summary>本章目录</summary>

- [选择代码仓库来源](#section-1)
- [从 GitHub 查找代码仓库](#section-2)
- [创建代码仓库 CSV 清单](#section-3)
- [使用 CSV 运行批量扫描任务](#section-4)
- [共享安全上下文和指令](#section-5)
- [选择模型和推理强度](#section-6)
- [查看批量扫描结果](#section-7)
- [恢复批量扫描任务](#section-8)
- [在代码仓库扫描出错后重试](#section-9)
- [在 Docker 中运行批量扫描](#section-10)

</details>

使用 `npx @openai/codex-security bulk-scan` 可在一次批量扫描任务中审查多个代码仓库。您可以从个人 GitHub 账户或组织中查找代码仓库，也可以提供一份 CSV 清单，为每个代码仓库指定确切的 Git 提交。

`@openai/codex-security` 是公开发布的软件包。使用 OpenAI 推理服务进行扫描需要 Codex Security 访问权限。请按照 [CLI 快速入门](../cli.md)安装 CLI，然后[为您的服务提供商选择凭据](reference.md#select-scan-authentication)。

<a name="section-1"></a>

## 选择代码仓库来源

| 来源 | 适用场景 |
| ---------------- | --------------------------------------------------------------------------------------- |
| 从 GitHub 查找 | 以交互方式从个人 GitHub 账户或组织中选择代码仓库。 |
| CSV 清单 | 针对各代码仓库的指定提交，运行可重复执行的自动化扫描任务。 |

两种方式都会保存进度并保留各代码仓库的扫描结果，方便您在任务中断后继续扫描。

<a name="section-2"></a>

## 从 GitHub 查找代码仓库

使用 GitHub CLI 登录：

```bash
gh auth login
```

启动交互式批量扫描：

```bash
npx @openai/codex-security bulk-scan
```

CLI 会引导您完成以下步骤：

1. 选择您的个人 GitHub 账户或一个组织。
2. 查看过去 90 天内活跃的代码仓库。
3. 搜索代码仓库列表，选择要扫描的代码仓库。
4. 选择保存扫描结果的目录。
5. 核对所选代码仓库并确认扫描任务。

查找范围不包括已归档的代码仓库和派生代码仓库。CLI 会将每个所选代码仓库默认分支的确切提交记录在 `<output-directory>/repositories.csv` 中。只有在您确认选择后，扫描才会开始。

要使用 GitHub Enterprise Server，请先登录您的 GitHub 主机：

```bash
gh auth login --hostname github.example.com
```

开始查找代码仓库时，请设置 `GH_HOST`：

```bash
GH_HOST=github.example.com npx @openai/codex-security bulk-scan
```

交互式查找需要终端。如果您在 CI 环境或容器中运行扫描，或者已经准备好代码仓库列表，请使用 CSV 清单。

<a name="section-3"></a>

## 创建代码仓库 CSV 清单

创建一个 CSV 文件，每行填写一个代码仓库及其指定提交：

```csv
id,repository,revision,scope,mode,prompt
payments,https://github.com/example/payments.git,0123456789abcdef0123456789abcdef01234567,services/api,standard,审查支付授权和退款流程。
identity,https://github.com/example/identity.git,fedcba9876543210fedcba9876543210fedcba98,,deep,审查会话边界和身份边界。
```

CSV 支持以下列：

| 列名 | 是否必填 | 说明 |
| ------------ | -------- | ---------------------------------------------------------------------------------------------------------- |
| `id` | 是 | 代码仓库的唯一标识符。可使用字母、数字、英文句点、连字符或下划线。 |
| `repository` | 是 | HTTPS URL、SSH URL 或本地代码仓库路径。相对路径以 CSV 文件所在目录为基准。 |
| `revision` | 是 | 完整的 Git 提交 SHA，长度为 40 或 64 个字符。不支持分支名称、标签或截短的提交哈希值。 |
| `scope` | 否 | 要扫描的目录，相对于代码仓库根目录。留空则扫描整个代码仓库。 |
| `mode` | 否 | 可选值为 `standard` 或 `deep`。留空则使用运行命令时选择的模式。 |
| `prompt` | 否 | 专用于此代码仓库的扫描指令。 |

要查看本地代码仓库当前提交的完整 SHA，请运行：

```bash
git -C /path/to/repository rev-parse HEAD
```

<a name="section-4"></a>

## 使用 CSV 运行批量扫描任务

指定 CSV 文件以及一个位于代码仓库之外的私有输出目录：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

`--workers` 控制批量扫描任务同时扫描的代码仓库数量，默认值为 `4`。

CLI 会检出每个代码仓库的指定提交，扫描所选目标，记录结果，然后删除临时检出的代码仓库副本。只有当扫描清单中的状态为 `completed` 且所需的结果文件均有效时，该代码仓库的扫描才算完成。即使扫描未覆盖全部范围，扫描也不会因此失败。

<a name="section-5"></a>

## 共享安全上下文和指令

使用 `--knowledge-base` 可为每次扫描提供架构文档、威胁模型或安全策略。要添加多个文件或目录，请多次使用此参数：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --knowledge-base /path/to/architecture.md \
  --knowledge-base /path/to/security-policies
```

要添加共享扫描指令，或在每次扫描后执行后续操作，请提供提示词文件：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --scan-prompt-file scan-instructions.md \
  --post-scan-prompt-file follow-up.md
```

CLI 会将 CSV 中各代码仓库的 `prompt` 内容追加到共享扫描指令之后。无论扫描成功还是出错，后续指令都会在同一个已通过身份验证的会话中执行。如果扫描被取消或达到费用上限，则不会执行后续指令。提示词文件的相对路径以您的当前目录为基准。

<a name="section-6"></a>

## 选择模型和推理强度

批量扫描默认使用 `gpt-5.6-sol` 模型，推理强度为 `xhigh`。要为 CSV 批量扫描任务选择其他模型和推理强度，请选择您的凭据有权访问的模型。如果您使用 ChatGPT 登录，请先确认 [GPT-6.1 Sol 是否可用](../../models.md#gpt-6.1-sol)，再运行以下示例：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --model gpt-6.1-sol \
  --effort medium
```

以交互方式查找代码仓库时也可以使用相同的选项：

```bash
npx @openai/codex-security bulk-scan --model gpt-6.1-sol --effort medium
```

请使用您的模型、服务提供商和 Codex 版本均支持的 `--effort` 值。

要使用 OpenRouter 或 Fireworks，请分别设置 `OPENROUTER_API_KEY` 或 `FIREWORKS_API_KEY`，并指定 `--provider` 和 `--model`。有关凭据和示例，请参阅 [OpenRouter 或 Fireworks 配置指南](reference.md#use-openrouter-or-fireworks)或 [Amazon Bedrock 配置指南](reference.md#use-amazon-bedrock)。

<a name="section-7"></a>

## 查看批量扫描结果

输出目录保存批量扫描任务的配置、每次尝试的记录，以及各代码仓库单独的扫描结果：

```text
security-scans/
├── manifest.json
├── results.jsonl
├── checkouts/
└── artifacts/
    ├── payments/
    │   └── attempt-1/
    │       ├── scan-manifest.json
    │       ├── findings.json
    │       └── report.md
    └── identity/
        └── attempt-1/
            ├── scan-manifest.json
            ├── findings.json
            └── report.md
```

- `manifest.json` 记录任务中的代码仓库、指定提交、扫描范围、扫描模式，以及共享指令或针对特定代码仓库的指令。
- `results.jsonl` 记录每个代码仓库的每次扫描尝试，包括状态、结果文件目录，以及可获取的费用或错误详情。
- `report.md` 提供单个代码仓库一次扫描尝试的可读报告。
- 打开 `findings.json` 查看此次扫描尝试发现的问题，打开 `scan-manifest.json` 查看为此次尝试配置的扫描范围以及排除在审查之外的内容。

如果需要可移植的结果，可以导出某个代码仓库已完成的扫描：

```bash
npx @openai/codex-security export \
  /path/outside/repositories/security-scans/artifacts/payments/attempt-1 \
  --export-format sarif \
  --output /path/outside/repositories/payments.sarif
```

结果可能包含源代码片段和漏洞详情。请将输出目录设为私有，并放在所扫描的代码仓库之外。请设置结果的保留期限。

<a name="section-8"></a>

## 恢复批量扫描任务

使用相同的 CSV 文件和输出目录，重新运行原命令：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

CLI 会恢复批量扫描任务，对符合条件且尚未完成扫描的代码仓库发起新的尝试。CLI 会跳过所有已完成的扫描，包括仍有未覆盖部分的扫描。您仍可查看这些扫描的结果。

如果要继续使用已有的输出目录，请勿更改代码仓库清单、扫描指令或后续指令。CLI 会核对先前固定的任务清单，并拒绝在该目录中运行不同的任务。如果您更改了代码仓库、提交、扫描范围、扫描模式、共享指令或针对特定代码仓库的指令，请使用新的输出目录。

<a name="section-9"></a>

## 在代码仓库扫描出错后重试

如果检出或扫描代码仓库时遇到临时错误，可使用 `--max-attempts` 设置最大尝试次数：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --max-attempts 3
```

默认情况下，每次运行命令时，CLI 会对 CSV 中每个尚未完成的行尝试一次。在上例中，如果某一行的第 1 至第 3 次尝试均失败，使用同一命令恢复任务时，CLI 最多会对该行再尝试 3 次，编号为 4 至 6。CLI 会跳过已完成的行。

每次尝试都有独立的结果记录和结果文件目录。检出出错、扫描失败、所需结果文件缺失或无效时，均可重试。对于已完成的扫描，即使有未覆盖的部分或发现的问题违反了严重程度策略，也不会因此重试。

批量扫描使用以下退出码：

| 退出码 | 含义 |
| --------- | ----------------------------------------------------------------------------------------------- |
| `0` | 所有代码仓库均已完成扫描，并通过了所有已配置的严重程度策略检查。 |
| `1` | 扫描已完成，但发现的问题达到了已配置的严重程度阈值。 |
| `2` | 某个代码仓库因输入、执行、结果完整性或必需输出方面的错误而扫描失败。 |
| `130` | Ctrl-C 中断了批量扫描任务。 |
| `143` | SIGTERM 终止了批量扫描任务。 |

<a name="section-10"></a>

## 在 Docker 中运行批量扫描

[Codex Security 代码仓库](https://github.com/openai/codex-security)提供了经过安全加固的 Compose 配置，可在 Linux Docker 主机上根据 CSV 清单自动运行批量扫描任务。主机必须允许非特权用户创建用户命名空间。

请将保存代码仓库 CSV 文件、扫描结果和登录状态的持久化目录挂载到容器中。通过环境变量或密钥管理器提供 OpenAI 凭据。对于私有 GitHub 代码仓库，请以相同方式提供 `GH_TOKEN` 或 `GITHUB_TOKEN`。

使用已挂载的 CSV 文件和输出目录运行镜像：

```bash
docker compose run --rm codex-security \
  bulk-scan /input/repositories.csv \
  --output-dir /output \
  --workers 4
```

要恢复任务，请使用同一份已挂载的 CSV 文件和同一个输出目录。如果使用 GitHub Enterprise Server，请将 `CODEX_SECURITY_GIT_HOST` 设置为您的 GitHub 主机名。

要查看所有可用参数，请参阅 [bulk-scan 命令参考](reference.md#section-26)。有关扫描覆盖范围和扫描所发现问题的常见疑问，请参阅 [CLI 常见问题解答](faq.md)。

---

[全书目录](../../../CATALOG.md) · [上一章 · CLI 常见问题](faq.md) · [下一章 · CI/CD 概览](ci.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli/bulk-scans)
