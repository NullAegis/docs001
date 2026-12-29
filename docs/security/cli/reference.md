# CLI 参考

[全书目录](../../../CATALOG.md) · [上一章 · CLI 入门](../cli.md) · [下一章 · CLI 常见问题](faq.md)

<details>
<summary>本章目录</summary>

- [命令概览](#section-1)
- [`codex-security scan`](#section-3)
- [`codex-security scan import`](#section-20)
- [`codex-security import continuum`](#section-21)
- [`codex-security import github`](#section-22)
- [`codex-security install-hook`](#section-23)
- [`codex-security policy`](#section-24)
- [`codex-security scan-components`](#section-25)
- [`codex-security bulk-scan`](#section-26)
- [`codex-security scans`](#section-27)
- [`codex-security findings`](#section-32)
- [`codex-security export`](#section-33)
- [`codex-security publish scan`](#section-37)
- [`codex-security publish findings`](#section-41)
- [发现项审查命令](#section-44)
- [`codex-security feedback`](#section-45)
- [`codex-security validate` 和 `codex-security patch`](#section-46)
- [`codex-security login`、`logout` 和 `info`](#section-50)
- [阅读扫描输出](#section-51)
- [扫描产物](#section-55)
- [退出码和信号](#section-57)
- [本地扫描权限](#section-58)
- [身份验证和前提条件](#section-59)

</details>

在此查阅 `codex-security` 的命令、标志、输出格式和退出行为。首次扫描请参阅 [CLI 快速入门](../cli.md)。

扫描使用您的本地权限，不会暂停等待审批。部分网络安全请求和受保护的发现项需要获得 
  [Trusted Access for Cyber](https://chatgpt.com/cyber)
  访问权限。请参阅[本地扫描权限](reference.md#section-58)。

使用 `npx @openai/codex-security` 运行 CLI。安装的软件包还提供 `cs` 别名。

<a name="section-1"></a>

## 命令概览

```text
usage: codex-security [--version] <command> [options]
```

CLI 提供以下命令：

| 命令 | 用途 |
| --- | --- |
| `codex-security scan` | 运行 Codex Security 扫描。 |
| `codex-security scan import` | [将 CSV 或 JSON 格式的发现项保存为一次扫描](reference.md#section-20)。 |
| `codex-security import continuum` | [收集 AWS Continuum 发现项](reference.md#section-21)。 |
| `codex-security import github` | [读取 GitHub 代码扫描警报](reference.md#section-22)。 |
| `codex-security policy` | 起草或更新代码仓库的安全策略。 |
| `codex-security init` | 创建 YAML 或 JSON 格式的项目配置。 |
| `codex-security install-hook` | 安装 Git 提交前安全扫描钩子。 |
| `codex-security bulk-scan` | 查找代码仓库并运行可恢复的批量扫描。 |
| `codex-security scan-components` | 分别扫描各个项目组件。 |
| `codex-security scans` | 列出、查看和比较已保存的扫描，并读取扫描日志。 |
| `codex-security findings` | 审查和更新已保存的安全发现项。 |
| `codex-security export` | 导出发现项或保留的威胁模型。 |
| `codex-security publish` | 检查或发布已保存的扫描，或导入外部发现项。 |
| `codex-security classify-severity` | 按严重程度评定标准为已保存的发现项分级。 |
| `codex-security suggest-owners` | 根据 CODEOWNERS 和 Git 历史记录推荐发现项负责人。 |
| `codex-security dedupe` | 对已保存的发现项去重。 |
| `codex-security validate` | 检查一个或多个候选安全发现项。 |
| `codex-security patch` | 修复一个或多个安全问题。 |
| `codex-security verify-fix` | 检查已报告的问题是否已修复。 |
| `codex-security feedback` | 向 OpenAI 发送反馈并返回反馈 ID。 |
| `codex-security login` | 登录、存储凭据或检查登录状态。 |
| `codex-security logout` | 清除已保存的登录信息。 |
| `codex-security info` | 显示 SDK 和内置插件的只读元数据。 |

CLI 还提供以下集成命令：

| 命令 | 用途 |
| --- | --- |
| `codex-security completions` | 生成 shell 自动补全脚本。 |
| `codex-security mcp` | 将 CLI 注册为 MCP 服务器。 |
| `codex-security skills` | 将 Codex Security 技能同步到智能体。 |

列出所有可用命令：

```bash
npx @openai/codex-security --help
```

在命令后添加 `--help` 可查看其参数和选项：

```bash
npx @openai/codex-security scan --help
```

`codex-security --version` 打印已安装的版本后退出。`codex-security info --json` 显示 SDK 和内置插件的版本。这两个命令都不需要 Python。使用 `codex-security --update` 更新已安装的 CLI。

<a name="section-2"></a>

### 查找命令并连接智能体

打印智能体可读取的命令清单：

```bash
npx @openai/codex-security --llms
```

以 JSON 格式查看扫描参数模式：

```bash
npx @openai/codex-security scan --schema --format json
```

生成 Bash 的自动补全脚本：

```bash
npx @openai/codex-security completions bash
```

如果使用 Zsh 或 Fish，请将 `bash` 替换为 `zsh` 或 `fish`。

扫描结果支持 `--format toon|json|yaml|jsonl` 和 `--full-output`。`--export-format` 用于选择从已完成的扫描中导出的产物格式。全局命令帮助中还列出了 `md`，但扫描结果不支持 Markdown 输出。

将 CLI 注册为 MCP 服务器：

```bash
npx @openai/codex-security mcp add
```

将 Codex Security 技能同步到您的智能体：

```bash
npx @openai/codex-security skills add
```

CLI 的 MCP 服务器仅提供只读元数据命令 `info`。扫描、导出、发布、身份验证、验证发现项和修复问题等操作只能通过 CLI 执行。

<a name="section-3"></a>

## `codex-security scan`

扫描代码仓库、指定路径、已提交的更改或工作树。

```text
usage: codex-security scan [-h] [--auth {auto,chatgpt,api-key}]
                           [--config FILE]
                           [--cyber-access-program PROGRAM]
                           [--provider {openai,openrouter,fireworks,amazon-bedrock}]
                           [--path PATH | --diff BASE | --working-tree]
                           [--exclude-path PATH]
                           [--head HEAD] [--base BASE]
                           [--knowledge-base PATH] [--scan-prompt-file FILE]
                           [--validation-prompt-file FILE] [--rubric FILE]
                           [--post-scan-prompt-file FILE]
                           [--mode {standard,deep}] [--workers N]
                           [--subagents N] [--stop-after-no-new N]
                           [--max-discovery-runs N] [--max-time MINUTES]
                           [--model MODEL]
                           [--effort EFFORT]
                           [--output-dir DIR]
                           [--archive-existing]
                           [--plugin-path PATH] [--python PATH]
                           [--codex KEY=VALUE] [--fail-on-severity LEVEL]
                           [--validate] [--patch] [--patch-severity {critical,high,medium,low}]
                           [--create-pr]
                           [--max-cost USD] [--show-cost] [--dry-run] [--mock]
                           [--workflow-id ID] [--safety-identifier ID]
                           [--headless] [--verbose]
                           [--json] [--format {toon,json,yaml,jsonl}]
                           [--full-output] [repository]
```

`repository` 默认为当前目录。

<a name="section-4"></a>

### 加载项目配置

创建初始配置并显式指定该配置：

```bash
npx @openai/codex-security init codex-security.yaml
npx @openai/codex-security scan . --config codex-security.yaml
```

`init` 不会覆盖现有文件。可以使用 `-c FILE` 简写 `--config FILE`，也可以设置 `CODEX_SECURITY_PROJECT_CONFIG`。显式指定的标志优先于环境变量。CLI 不会自动查找项目配置文件。

仅选择由您控制的配置。配置与 CLI 选项具有同等权限：原生 Codex 设置可以启动 MCP 服务器进程，并指定模型请求发往哪个服务。不要选择由不可信的代码仓库或 pull request 控制的文件。在 CI 中，请将扫描器配置放在待评估的检出目录之外。有关设置和优先级，请参阅[项目配置指南](https://github.com/openai/codex-security/blob/main/docs/project-configuration.md)。

<a name="section-5"></a>

### 选择扫描身份验证方式

默认选项 `--auth auto` 会自动选择凭据。如果既有 ChatGPT 登录凭据，又设置了 `OPENAI_API_KEY` 或 `CODEX_API_KEY`，采用文本输出的交互式扫描会询问您要使用哪种凭据。CI 扫描、JSON 和 JSONL 扫描，以及其他没有交互式终端的扫描均使用环境变量中的 API 密钥。试运行不会询问或加载凭据。

要使用已保存的凭据，请传入 `--auth chatgpt`：

```bash
npx @openai/codex-security scan . --auth chatgpt
```

要使用环境变量中的 API 密钥，请传入 `--auth api-key`：

```bash
npx @openai/codex-security scan . --auth api-key
```

要使用 Daybreak Blue 扫描，请使用已启用 Daybreak Blue 的项目的 API 密钥，并在命令中添加 `--model gpt-5.6-sol --cyber-access-program daybreak_blue`。如需使用其他模型，请参阅[模型与访问计划对照表](https://developers.openai.com/zh-Hans/api/docs/guides/daybreak#choose-the-model-and-access-program)。

要让 CLI 默认自动选择已保存的凭据，请运行 `unset OPENAI_API_KEY CODEX_API_KEY`。

<a name="section-6"></a>

### 将扫描关联到最终用户

代表用户运行扫描时，如果采用 API 密钥身份验证，可以通过 `--safety-identifier ID` 传入稳定的哈希标识符。标识符长度须为 1 至 64 个字符，不能包含 NUL 字符或电子邮件地址等个人数据。

要转发该标识符，请使用 `CODEX_CLI_PATH` 选择支持此选项的 Codex 构建版本，并选择能将标识符传递给工作进程的插件。内置 Codex 运行时不支持此选项。

<a name="section-7"></a>

### 使用 OpenRouter 或 Fireworks

要使用 OpenRouter，请设置其 API 密钥并显式指定模型：

```bash
export OPENROUTER_API_KEY="your-openrouter-api-key"
npx @openai/codex-security scan . \
  --provider openrouter \
  --model anthropic/claude-sonnet-4.5
```

要使用 Fireworks，请设置其 API 密钥并显式指定模型：

```bash
export FIREWORKS_API_KEY="your-fireworks-api-key"
npx @openai/codex-security scan . \
  --provider fireworks \
  --model accounts/fireworks/models/qwen3-235b-a22b
```

这两个提供商也支持 `bulk-scan`。

<a name="section-8"></a>

### 使用 Amazon Bedrock

将 `--provider amazon-bedrock` 和 Bedrock 模型 ID 一并传给 `scan` 或 `bulk-scan`。Bedrock 扫描使用 AWS 凭据，无需指定 `--auth`、登录 OpenAI 或提供 OpenAI API 密钥。

<a name="section-9"></a>

#### Daybreak Blue 和 Daybreak Red

要申请 Daybreak 访问权限，请联系您的 OpenAI 客户团队，或提交[企业访问申请](https://openai.com/form/enterprise-trusted-access-for-cyber/)。[Daybreak Red 的批准范围](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access-for-cyber-overview)包括 GPT-5.6 Cyber。OpenAI 批准申请后，请联系您的 AWS 客户团队，让其在您用于扫描的 AWS 账户中开通相应模型。

| 访问计划 | Bedrock 模型 ID | AWS 区域 |
| --- | --- | --- |
| Daybreak Blue | `openai.gpt-daybreak-blue-5.6-sol` | `us-east-2` |
| Daybreak Red | `openai.gpt-5.6-cyber` | `us-east-2` |

有关可用性，请查看 [Daybreak Blue](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/model-card-openai-gpt-daybreak-blue-56-sol.html) 和 [Daybreak Red](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/model-card-openai-gpt-56-cyber.html) 的 AWS 模型卡。

请选择有权访问相应模型的 AWS 配置档。对于 Daybreak Blue，请运行：

```bash
export AWS_PROFILE="<aws-profile-name>"
export AWS_REGION="us-east-2"
npx @openai/codex-security scan . \
  --provider amazon-bedrock \
  --model openai.gpt-daybreak-blue-5.6-sol --effort high
```

对于 Daybreak Red，请运行：

```bash
export AWS_PROFILE="<aws-profile-name>"
export AWS_REGION="us-east-2"
npx @openai/codex-security scan . \
  --provider amazon-bedrock \
  --model openai.gpt-5.6-cyber --effort high
```

您也可以使用 `AWS_BEARER_TOKEN_BEDROCK` 或标准 AWS 凭据链进行身份验证。使用临时访问密钥时必须设置 `AWS_SESSION_TOKEN`。请在运行扫描的同一 shell 或 CI 作业中设置凭据和 `AWS_REGION`。

<a name="section-10"></a>

#### 本地结果和访问权限检查

查看已保存的本地报告、运行 `scans show` 和 `export` 都无需云端凭据。

`info` 和 `scan --dry-run` 不会测试 AWS 凭据或模型访问权限。请实际运行扫描来检查访问权限。如果出现 AWS 身份验证错误或访问被拒绝，请检查您的凭据、区域和模型权限。

<a name="section-11"></a>

#### Bedrock 费用估算

对于上表中的 Daybreak Blue 和 Daybreak Red 模型 ID，CLI 支持费用估算和 `--max-cost`。估算采用 AWS 标准价格，其中包含 AWS 费用。费用限制以 `estimatedUsd` 为依据，该值按短上下文基准价格估算。已在执行的请求可能使估算值超过限制。按长上下文计价时，报告的 `estimatedUsdRange` 也可能超过限制。此限制不代表实际账单的金额上限。

<a name="section-12"></a>

### 选择扫描目标

每次扫描请选择一种目标类型。

| 参数 | 说明 |
| --- | --- |
| `--path PATH` | 扫描相对于代码仓库的路径。可重复指定此标志以扫描多个路径。 |
| `--exclude-path PATH` | 按相对于代码仓库根目录的路径排除文件或目录。路径按字面值匹配。要排除多个路径，可重复指定此标志。 |
| `--diff BASE` | 扫描从 `BASE` 到 `--head` 的已提交更改。终点版本默认为 `HEAD`。 |
| `--head HEAD` | 设置 `--diff` 的终点版本。 |
| `--working-tree` | 相对于 `--base` 扫描已暂存和未暂存的更改。基准版本默认为 `HEAD`。 |
| `--base BASE` | 设置 `--working-tree` 的基准版本。 |
| `--mode {standard,deep}` | 选择扫描模式。默认为 `standard`。 |

`--path`、`--diff` 和 `--working-tree` 互斥。`--head` 需要与 `--diff` 配合使用，`--base` 需要与 `--working-tree` 配合使用。深度模式支持以代码仓库和路径为目标。

要将某个目录及其全部内容排除在审查范围之外，请传入 `--exclude-path examples/`。要将此排除项保存到项目配置中，请添加 `exclude_paths: [examples/]`，将其放在 `scan` 下。命令行中指定的排除路径会替换项目配置中的整个排除列表。

排除项适用于标准扫描、深度扫描和提交差异扫描，优先于 `--path`。扫描器仍可读取已排除的文件以获取上下文。只有当某个发现项的所有位置均位于排除路径下时，扫描器才会过滤掉该发现项。

扫描提交差异或工作树时，代码仓库参数必须指向 Git 工作树根目录。所选引用必须存在于该检出副本中。

扫描整个代码仓库：

```bash
npx @openai/codex-security scan .
```

扫描指定路径：

```bash
npx @openai/codex-security scan . --path src --path tests
```

扫描已提交的更改：

```bash
npx @openai/codex-security scan . --diff origin/main --head HEAD
```

扫描已暂存和未暂存的更改：

```bash
npx @openai/codex-security scan . --working-tree --base HEAD
```

深入审查代码仓库：

```bash
npx @openai/codex-security scan . --mode deep
```

<a name="section-13"></a>

### 配置深度扫描

将以下选项与 `--mode deep` 配合使用，控制问题发现阶段：

| 参数 | 说明 |
| --- | --- |
| `--workers N` | 同时运行的标准审查数上限。默认为 `4`。 |
| `--subagents N` | 每个工作进程可使用的子智能体数。默认为 `3`。设为 `0` 可禁用子智能体。 |
| `--stop-after-no-new N` | 如果工作进程连续完成 `N` 次扫描都没有发现新问题，则停止发现。默认为 `4`。 |
| `--max-discovery-runs N` | 可启动的审查总数上限，失败的尝试也计入总数。默认为 `40`。 |
| `--max-time MINUTES` | 问题发现阶段的时限，以分钟为单位，允许输入正小数。默认值和最大值均为 5,760 分钟。 |

例如，使用两个工作进程，最多运行十次扫描，并在 90 分钟后停止发现：

```bash
npx @openai/codex-security scan . \
  --mode deep \
  --workers 2 \
  --subagents 0 \
  --stop-after-no-new 3 \
  --max-discovery-runs 10 \
  --max-time 90
```

要重复使用这些限制，请将其保存到[项目配置文件](reference.md#load-project-configuration)中：

```yaml
scan:
  mode: deep
  max_time_minutes: 90
  deep:
    workers: 2
    subagents_per_worker: 0
    stop_after_no_new: 3
    max_discovery_runs: 10
```

命令行选项优先于项目配置。使用 `scan.deep.stop_after_consecutive_errors` 可设置工作进程连续出错多少次后停止发现，默认为 `3`。对于 `bulk-scan`，`--workers` 控制同时扫描的代码仓库数。

<a name="section-14"></a>

### 添加安全上下文

使用 `--knowledge-base PATH` 提供架构文档、威胁模型或安全策略。可重复指定此选项以添加多个文件或目录：

```bash
npx @openai/codex-security scan . \
  --knowledge-base /path/to/architecture.md \
  --knowledge-base /path/to/security-policies
```

支持的文档类型包括 UTF-8 文本文件（含 JSON 和 SARIF）、PDF 和 DOCX。CLI 会递归搜索目录，拒绝包含链接的输入路径，并跳过目录中的链接条目。为支持恢复扫描，CLI 会将提取的文档保存到扫描产物旁的私有文件 `.scan-knowledge.json` 中。请随扫描目录一并保留此文件。正式报告不包含文档正文。

<a name="section-15"></a>

### 添加扫描指令

要添加扫描指令，请通过 `--scan-prompt-file` 提供文本或 Markdown 文件。使用 `--post-scan-prompt-file` 可在扫描成功或返回错误后，在同一已通过身份验证的会话中执行后续指令：

```bash
npx @openai/codex-security scan . \
  --scan-prompt-file security-focus.md \
  --post-scan-prompt-file follow-up.md
```

例如，您可以在扫描提示词中要求重点检查授权边界，并在后续指令中要求在扫描目录内新建 `post-scan-summary.md`。如果后续指令执行失败，CLI 会报告警告并保留已完成的扫描。扫描取消或达到费用限制后不会执行后续指令。执行后续指令产生的费用不计入扫描费用，也不受 `--max-cost` 限制。

<a name="section-16"></a>

### 在您的环境中验证发现项

使用 `--validation-prompt-file FILE` 可用您自己的测试流程替换最终验证步骤。Codex 会先审查源代码，如果没有找到候选发现项，就会跳过验证。请将提示词和测试脚本放在检出目录之外由您控制的目录中：

```bash
npx @openai/codex-security scan . \
  --validation-prompt-file /path/to/security-tests/validation.md
```

例如，如果本地测试服务器正在运行，请将以下指令写入 `validation.md`：

```text
运行 /path/to/security-tests/validate.sh，测试目标为 http://localhost:3000。
报告哪些发现项可以复现，并附上相关测试输出。
```

此标志适用于标准模式下的代码仓库、路径、提交差异或工作树扫描。对于标准组件扫描，请设置 `scan.validation_file`，具体设置位置见[项目配置](reference.md#load-project-configuration)。深度扫描不接受自定义验证。

在新的扫描命令中添加 `--validate`，可仅依据源代码单独评估每个报告的发现项。如果扫描报告了发现项，CLI 会将评估结果写入扫描目录中的报告。这些评估不会改变发现项或严重程度策略的判定结果。`--validate` 不能与 `--dry-run`、`--mock` 或通过命令行或项目配置设置的扫描费用限制一起使用。

<a name="section-17"></a>

### 选择严重程度评定标准

标准扫描和深度扫描默认使用内置的严重程度评定标准。要使用自己的 Markdown 策略文件，请传入 `--rubric FILE`。

<a name="section-18"></a>

### 设置输出和策略选项

使用以下选项保留产物、保存先前的结果或生成机器可读的结果。

| 参数 | 说明 |
| --- | --- |
| `--output-dir DIR` | 将扫描产物写入所在 Git 工作树之外的私有目录。默认保存在 Codex Security 的持久化状态目录中。 |
| `--archive-existing` | 将现有结果移至同级目录，并显示归档路径。需要 `--output-dir`。 |
| `--fail-on-severity LEVEL` | 如果已完成的扫描报告了达到或超过指定严重程度的发现项，则返回退出码 `1`。可选阈值为 `critical`、`high`、`medium` 或 `low`。 |
| `--patch` | 扫描完成后修复并验证选定的发现项。 |
| `--patch-severity LEVEL` | 修复严重程度达到或超过指定阈值的发现项。可选阈值为 `critical`、`high`、`medium` 或 `low`。默认为 `low`。 |
| `--create-pr` | 提交已验证的补丁文件，并创建草稿形式的 GitHub pull request 或 GitLab 合并请求。需要 `--patch`。 |
| `--max-cost USD` | 当模型费用估算值超过指定美元金额时停止扫描。 |
| `--show-cost` | 在进度和完成输出中显示估算费用。 |
| `--mock` | 保存模拟生成的标准扫描发现项，无需调用模型。 |
| `--workflow-id ID` | 复用指定本地发现项工作流中已完成的工作。 |
| `--dry-run` | 检查代码仓库、目标、知识库、输出目录和 Codex 配置，不启动扫描。 |
| `--headless` | 以纯文本显示进度，替代交互式扫描仪表板。 |
| `--verbose` | 将额外的生命周期、身份验证、进度和费用诊断信息打印到标准错误。 |
| `--json` | 将清单、发现项、审查排除项、路径和轮次元数据打印为一个 JSON 文档。 |
| `--format FORMAT` | 以 `toon`、`json`、`yaml` 或 `jsonl` 格式打印完整扫描结果。 |
| `--full-output` | 使用默认结构化输出格式打印完整结果。 |

模拟模式支持标准模式下的代码仓库、路径和提交差异扫描。不能与 `--dry-run`、`--patch`、深度模式、自定义验证或扫描后提示词一起使用。扫描提示词和知识库不会改变模拟生成的发现项。请使用单独的 `CODEX_SECURITY_STATE_DIR`，以免模拟结果进入您的扫描历史记录。

费用限制以 `estimatedUsd` 为依据，该值按短上下文基准价格估算。已在执行的请求可能使估算值超过限制。按长上下文计价时，`estimatedUsdRange` 也可能超过限制。此限制不代表实际账单的金额上限。

如果深度扫描在问题发现阶段结束后达到费用限制，CLI 可以封存已完成的结果，并附上预算警告。查看清单中的 `scan.scope.limitations` 可确认扫描是否推迟了验证。扫描完成后返回 `0`，如果发现项达到配置的严重程度阈值，则返回 `1`。如果 CLI 无法生成最终结果，则返回 `2`，并保留所有可用输出。

省略 `--output-dir` 时，结果会持久保存在 `$CODEX_HOME/state/plugins/codex-security/scans/<repository>` 下。`CODEX_HOME` 默认为 `~/.codex`。设置 `CODEX_SECURITY_STATE_DIR` 可改为将结果保存在 `$CODEX_SECURITY_STATE_DIR/scans/<repository>` 下。这些目录可能包含源代码片段和漏洞详情，请相应管理其访问权限和保留期限。

工作台将扫描历史记录保存在 `$CODEX_HOME/state/plugins/codex-security/workbench.sqlite3` 中。设置 `CODEX_SECURITY_STATE_DIR` 也会改变工作台数据库的位置。

输出目录必须位于被扫描的目录以及包含该目录的所有 Git 工作树之外。重复使用输出目录前，可通过 `--archive-existing` 保留先前的结果：

```bash
npx @openai/codex-security scan . \
  --output-dir /path/outside/repository/results \
  --archive-existing
```

扫描默认只报告结果。添加 `--fail-on-severity` 可在 CI 中按严重程度策略判定扫描是否通过：

```bash
npx @openai/codex-security scan . \
  --diff origin/main \
  --output-dir /path/outside/repository/results \
  --json \
  --fail-on-severity high \
  > /path/outside/repository/codex-security.json
```

试运行会检查本地输入，包括知识库文档，但不会加载凭据、启动 Codex 或探测插件的 Python 解释器：

```bash
npx @openai/codex-security scan . \
  --output-dir /path/outside/repository/results \
  --dry-run
```

<a name="section-19"></a>

### 配置运行时

使用运行时选项选择模型、解释器、插件或 Codex 配置值。

| 参数 | 说明 |
| --- | --- |
| `--auth {auto,chatgpt,api-key}` | 选择扫描凭据。默认为 `auto`。 |
| `--provider {openai,openrouter,fireworks,amazon-bedrock}` | 选择推理服务提供商。默认为 `openai`。 |
| `--cyber-access-program PROGRAM` | 使用 OpenAI 作为推理服务提供商时，可选择 `standard`、`daybreak_blue` 或 `daybreak_red`。 |
| `--model MODEL` | 选择模型。默认为 `gpt-5.6-sol`。使用 OpenRouter、Fireworks 或 Amazon Bedrock 时必须指定。 |
| `--effort EFFORT` | 选择模型的推理强度。默认为 `xhigh`，支持的值取决于模型和提供商。 |
| `--plugin-path PATH` | 使用 Codex Security 插件目录或 ZIP 文件替代内置插件。 |
| `--python PATH` | 选择插件运行时使用的 Python 解释器。 |
| `--codex KEY=VALUE` | 覆盖隔离的 Codex 配置中的一个值。值采用 TOML 语法。可重复指定此标志以覆盖多个值。 |

Codex Security 接受字符串形式的模型 ID 和推理强度值。支持的组合取决于模型、提供商、Codex 版本和您的凭据。

要复用 Codex 配置档，请将其中的设置写入 `$CODEX_HOME/review.config.toml`（默认路径为 `~/.codex/review.config.toml`）。使用 `--codex "profile='review'"` 选择该配置档，或在项目配置中将 `codex.profile` 设为 `review`。显式指定的扫描设置优先于配置档中的值，配置档中的值优先于扫描器默认值。在扫描命令中添加 `--dry-run --verbose`，可在开始扫描前查看最终生效的模型和推理强度。

要指定模型和推理强度，请选择您的账户可以使用的 [Codex 模型](../../models.md)：

```bash
npx @openai/codex-security scan . --model gpt-6.1-sol --effort medium
```

通过 `--codex` 传入字符串值时，请为值加上引号，以便 TOML 解析器将其识别为字符串：

```bash
npx @openai/codex-security scan . --codex 'model="gpt-6.1-sol"'
```

模型和推理强度值会原样传递给 Codex。如果组合不受支持，将返回 Codex 或提供商的错误，不会改用其他模型或推理强度。

<a name="section-20"></a>

## `codex-security scan import`

将现有发现项作为一次已完成的扫描保存到本地历史记录中，无需执行安全分析或调用模型。导入不需要模型身份验证。

```text
usage: codex-security scan import (--csv FILE | --json FILE)
                                  [--output-dir DIR] [--archive-existing]
                                  [--dry-run] [--format json]
```

必须且只能提供一个输入。CSV 使用 Codex Security 导出格式的列。JSON 接受完整的 `codex-security.findings` 文档，或包含符合发现项模式的 `findings` 数组的对象。任意扫描器的 JSON 输出和原始 GitHub 警报数组不能直接作为发现项保存。

将以下模拟示例保存为 `findings.csv`：

```csv
occurrence_id,finding_id,title,summary,severity,confidence,status,close_reason,note,remediation,path,start_line,end_line
occ_000000000000000000000001,csf_000000000000000000000001,Missing authorization check,The route reads a record without checking ownership,high,high,open,,,Check record ownership before returning data,src/routes.ts,18,18
```

先验证文件，再导入：

```bash
npx @openai/codex-security scan import --csv findings.csv --dry-run --format json
npx @openai/codex-security scan import --csv findings.csv --format json
```

试运行会报告 `dryRun: true` 和 `findingCount: 1`，不会保存扫描。实际导入后会返回已保存的扫描 ID 和结果路径。要改为导入 JSON，请运行：

```bash
npx @openai/codex-security scan import --json findings.json --format json
```

在此命令中，`--json FILE` 用于选择输入文件。要输出 JSON，请使用 `--format json`。

| 选项 | 行为 |
| --- | --- |
| `--csv FILE` | 读取 Codex Security CSV 导出格式的发现项。 |
| `--json FILE` | 读取发现项文档或包含 `findings` 数组的对象。 |
| `--dry-run` | 验证输入，不保存扫描。 |
| `--output-dir DIR` | 选择产物目录。默认为 Codex Security 的持久化状态目录。 |
| `--archive-existing` | 导入前归档现有结果。此选项需要 `--output-dir`。 |

请使用普通文件作为输入，路径中不得包含符号链接或目录联接点。每次导入都会保留发现项的每条实例记录，包括重复记录，并将输入保存在 `artifacts/import/` 下。原始标识符保存在 `extensions.import` 中。扫描状态为已完成仅表示导入已结束，不代表源代码已接受审查。`scans rerun SCAN_ID` 会重新导入保留的输入。

要扫描名为 `import` 的代码仓库，请使用 `scan ./import`。

<a name="section-21"></a>

## `codex-security import continuum`

使用 AWS CLI v2.38.5 或更高版本，登录 Continuum 环境所属的 AWS 账户，并选择该环境所在的区域。使用环境的短 ID 运行 `codex-security import continuum ENVIRONMENT_ID --format json`，并将输出保存到检出目录之外。此命令收集代码问题、关联的发现项和支持证据。运行此命令需要配置一个 Git 代码仓库。如果环境中还有 S3 数据源，请在导入报告前确认代码来自哪个代码仓库。

**从 `collect_continuum.py` 迁移。** 要收集单个发现项及其对应的验证证据和补丁，请在上述命令中添加 `--finding-id FINDING_ID` 和 `--source-root /absolute/path/to/checkout`。请使用发现项的短 ID。如果环境中有多个 Git 代码仓库或任何 S3 数据源，还需通过 `--repository-name` 传入 AWS 数据源名称。您仍可导入已保存的发现项导出文件和补丁采集记录。

要在本地预览，请将报告传给 [`publish findings`](reference.md#section-41)，并指定 `--provider continuum --to local --dry-run`。将 `--repository` 设为对应的检出目录，并为该环境与代码仓库的组合使用稳定的 `--source-key`。对于单个发现项的采集记录，还需通过 `--source-repository-url` 传入已核实的 Git URL。有关 AWS 权限和采集命令，请参阅 [Continuum 导入指南](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/continuum.md)。

<a name="section-22"></a>

## `codex-security import github`

读取 GitHub 代码扫描警报，无需修改 GitHub 上的数据或检出代码：

```bash
npx @openai/codex-security import github example/repository --format json > /path/outside/repository/alerts.json
npx @openai/codex-security import github example/repository \
  --github-alert 12 --github-alert 18 --format json
```

将 `example/repository` 替换为您的代码仓库。请使用具有代码扫描读取权限的 GitHub CLI 凭据进行身份验证。默认情况下，导入会读取默认分支上未关闭的警报，包括第三方上传的 SARIF 中的警报。

| 选项 | 行为 |
| --- | --- |
| `--github-alert NUMBER` | 按编号选择警报，不限状态。可重复指定以选择多个警报。 |
| `--github-ref REF` | 选择 Git 引用，替代默认分支。 |
| `--github-state STATE` | 按 `open`、`closed`、`dismissed`、`fixed` 或 `all` 列出警报，默认为 `open`。 |

指定警报编号时，不要同时指定 `open` 以外的状态。此命令返回上游警报数组，不会保存为扫描。请在对应的本地代码仓库中运行 `codex-security validate /path/outside/repository/alerts.json` 以评估这些警报。保存验证输入时，请保留完整 JSON，不要设置输出过滤条件或 Token 限制。对于已符合 Codex Security 模式的发现项，请使用 [`scan import`](reference.md#section-20)。要导入 Dependabot 警报，请使用 [`publish findings`](reference.md#section-41)。

<a name="section-23"></a>

## `codex-security install-hook`

在代码仓库之外安装 CLI，检查代码仓库现有的提交前钩子，然后从检出目录之外运行已安装的 CLI：

```bash
git -C /path/to/repository rev-parse --git-path hooks/pre-commit
codex-security install-hook /path/to/repository
```

此检查会在每次提交前扫描已暂存和未暂存的更改，如果发现高危或严重问题，或扫描出错，则阻止提交。本地钩子是可选的，如需强制执行检查，请在 CI 中将其设为必需检查。自定义、通过链接引用或共享的钩子及钩子目录应由其所有者管理。安装程序不会替换无关的提交前脚本。需要时可设置其他严重程度阈值：

```bash
codex-security install-hook /path/to/repository --fail-on-severity medium
```

<a name="section-24"></a>

## `codex-security policy`

起草 `SECURITY.md` 策略，说明项目的安全边界，以及哪些问题应列为发现项：

```bash
npx @openai/codex-security policy .
npx @openai/codex-security policy . --headless --json
```

此命令将草稿保存在代码仓库之外，不修改现有文件。请审查草稿、差异和审查备注，然后仅将审查过的 `SECURITY.md` 复制到显示的策略目标路径。在无头模式下，未回答的问题会保留在审查备注中。生成策略是可选步骤，扫描可以使用现有策略，也可以在没有策略的情况下运行。有关路径范围和选项，请参阅[策略指南](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#generate-a-security-policy)。

<a name="section-25"></a>

## `codex-security scan-components`

使用 `scan-components` 分别扫描同一代码仓库中的各个服务或软件包。每次运行都需要在所在 Git 工作树之外使用新的或空的输出目录，即使只生成计划也一样。可通过 `--output-dir` 或项目配置中的 `output.directory` 设置该目录。

例如，并行扫描两个服务：

```bash
npx @openai/codex-security scan-components . \
  --component apps/api --component apps/web \
  --output-dir /path/outside/repository/manual-components
```

与 `scan --path` 不同，此命令为每个组件单独运行一次扫描，再汇总并匹配发现项。默认最多同时运行四次组件扫描。设置 `--workers N` 可更改此上限。`--max-cost USD` 限制每次组件扫描的费用，不包括自动规划和跨组件匹配的费用。

要让 Codex 建议如何划分组件，请先保存计划以便在扫描前审查：

```bash
npx @openai/codex-security scan-components . --auto --plan-only \
  --output-dir /path/outside/repository/component-plan
```

检查 `components.json` 中的组件名称和路径，然后使用新的输出目录运行已保存的计划：

```bash
npx @openai/codex-security scan-components . \
  --components-file /path/outside/repository/component-plan/components.json \
  --output-dir /path/outside/repository/components
```

打开输出目录中的 `report.md` 查看汇总后的发现项。如果某个组件扫描失败，可使用已保存的重试计划仅重新扫描失败的组件：

```bash
npx @openai/codex-security scan-components . \
  --components-file /path/outside/repository/components/retry-components.json \
  --output-dir /path/outside/repository/retry-results
```

重试报告仅涵盖重新扫描的组件。请保留原始报告，以便查看首次运行时已完成扫描的组件的发现项。

扫描或匹配失败时返回 `2`。违反严重程度策略时返回 `1`。有关计划语法和重试，请参阅[组件扫描指南](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#scan-project-components)。

<a name="section-26"></a>

## `codex-security bulk-scan`

查找并扫描 GitHub 代码仓库，或根据代码仓库 CSV 清单运行可恢复的扫描。

有关 GitHub 代码仓库发现、CSV 清单、批量扫描结果和容器化扫描，请参阅[运行批量安全扫描](bulk-scans.md)。

```text
usage: codex-security bulk-scan [input] [--output-dir DIR]
                                [--workers N] [--mode {standard,deep}]
                                [--provider {openai,openrouter,fireworks,amazon-bedrock}]
                                [--model MODEL]
                                [--effort EFFORT]
                                [--knowledge-base PATH]
                                [--scan-prompt-file FILE]
                                [--post-scan-prompt-file FILE]
                                [--max-attempts N] [--plugin-path PATH]
                                [--python PATH] [--codex KEY=VALUE]
```

不带参数运行 `npx @openai/codex-security bulk-scan`，即可以交互方式选择代码仓库。此流程需要先登录 GitHub CLI。

以交互方式查找代码仓库时，请选择您的账户可以使用的 [Codex 模型](../../models.md)：

```bash
npx @openai/codex-security bulk-scan --model gpt-6.1-sol --effort medium
```

如果已经准备好代码仓库列表，请提供 CSV 文件并指定 `--output-dir`：

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

CSV 必须包含 `id`、`repository` 和 `revision` 列。版本必须使用完整的提交哈希。可通过可选的 `scope`、`mode` 和 `prompt` 列分别配置各代码仓库：

```csv
id,repository,revision,scope,mode,prompt
service,https://github.com/example/service.git,0123456789abcdef0123456789abcdef01234567,src,standard,审查授权边界。
```

使用 `--knowledge-base PATH` 可让所有代码仓库共用安全文档。使用 `--scan-prompt-file FILE` 添加共享扫描指令，CSV 的 `prompt` 列可在共享提示词之后追加特定代码仓库的指令。`--post-scan-prompt-file FILE` 会在每次扫描后执行后续指令，包括返回错误的扫描。扫描取消或达到费用限制后不会执行后续指令。

`--workers` 限制同时扫描的代码仓库数，默认为 `4`。`--mode` 默认为 `standard`。每次运行时，`--max-attempts` 限制每个未完成的 CSV 行最多可尝试多少次，默认为 `1`。有关分两次运行的示例，请参阅[代码仓库出错后重试](bulk-scans.md#retry-repository-errors)。排除项和后续备注不会触发对已完成扫描的重试。如果仍有执行失败的任务，则返回 `2`。如果已完成的扫描违反严重程度策略，则返回 `1`。

再次运行同一命令即可从已有输出目录恢复扫描。CLI 会跳过已完成的扫描。使用 `--recover` 可在匹配的批量扫描任务中重试失败或中断的扫描。

有关容器化批量扫描任务，请参阅[在 Docker 中运行批量扫描](bulk-scans.md#run-bulk-scans-in-docker)。

<a name="section-27"></a>

## `codex-security scans`

<a name="section-28"></a>

### 查找已保存的扫描

列出当前目录已保存的扫描：

```bash
npx @openai/codex-security scans
```

列出其他代码仓库的扫描：

```bash
npx @openai/codex-security scans list /path/to/repository
```

查找保存在指定输出目录下的扫描：

```bash
npx @openai/codex-security scans list --scan-root /path/outside/repository/results
```

<a name="section-29"></a>

### 查看或重新运行扫描

显示已保存扫描的结果和配置：

```bash
npx @openai/codex-security scans show SCAN_ID
```

添加 `--show-linked-findings` 可显示与先前扫描发现项的关联。

重新运行已保存的扫描：

```bash
npx @openai/codex-security scans rerun SCAN_ID
```

重新运行时，会使用已保存的设置和身份验证方式，以及当前检出副本和当前上下文文件创建一次新扫描。不会重新加载项目配置文件或复用已保存的凭据。如果原扫描使用了扫描提示词或自定义验证提示词，请通过 `--scan-prompt-file` 和 `--validation-prompt-file` 再次提供相应文件。

重新运行要求使用原扫描记录的插件版本。如果已安装的版本不同，运行将停止。

<a name="section-30"></a>

### 查看已保存的扫描日志

读取扫描及其工作进程已保存的完整会话事件。这些日志未经脱敏，可能包含源代码或凭据，请在分享前检查：

```bash
npx @openai/codex-security scans logs SCAN_ID
```

添加 `--json` 可获取结构化输出。

<a name="section-31"></a>

### 匹配和比较发现项

比较两次扫描，识别新增、持续存在、重新打开、未观察到、已解决和状态未知的发现项：

```bash
npx @openai/codex-security scans compare PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

比较时会自动匹配根因相同的发现项，并复用已保存的匹配关系。要显式保存匹配关系，请使用 `scans match`：

```bash
npx @openai/codex-security scans match PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

如果标准扫描和深度扫描是在相互关联的 Git 工作树中运行的，并且两次扫描记录的代码仓库代次、修订版本和快照摘要均相同，Codex 就可以利用已保存的证据，在两个工作树的对应路径之间匹配发现项。

如果发现项的路径被排除或匹配关系不确定，则其状态为未知。如果后一次扫描在所扫描的代码中没有找到该发现项，则标记为未观察到。只有明确以“已修复”为由关闭的发现项才算已解决。需要重新计算现有匹配关系时，请添加 `--force` 选项重新运行 `match` 命令。

要匹配当前代码仓库所有已完成扫描的发现项，包括其他检出副本中的扫描，请运行：

```bash
npx @openai/codex-security scans match --all
```

即使使用相同配置重新运行扫描，结果也可能不同。匹配和比较用于跟踪变化，不能保证结果完全一致，也不能证明漏洞已不存在。对于关系到安全的关键发现项，请使用 `validate` 根据当前代码重新检查。

<a name="section-32"></a>

## `codex-security findings`

列出当前代码仓库各次扫描中尚未关闭的发现项：

```bash
npx @openai/codex-security findings list
```

传入代码仓库路径可查看其他检出副本：

```bash
npx @openai/codex-security findings list /path/to/repository
```

添加 `--json` 可获取结构化输出。列表会区分最近一次扫描中观察到的发现项，以及该次扫描未确认的先前发现项。

先前的发现项在解决或驳回之前会一直保持打开状态。最近一次扫描未报告这些发现项，并不能证明问题已修复。

要将已审查的发现项记录为误报，请使用：

```text
usage: codex-security findings false-positive OCCURRENCE_ID
                       --reason REASON
```

查看已保存的扫描，确定发现项的具体实例：

```bash
npx @openai/codex-security scans show SCAN_ID
```

记录判定为误报的具体原因：

```bash
npx @openai/codex-security findings false-positive FINDING_OCCURRENCE_ID \
  --reason "The framework escapes this input before it reaches the query"
```

原因不能为空。Codex Security 会为该代码仓库保存判定结果，并在后续扫描中将其作为上下文。每次扫描都会独立复查当前源代码、防护措施和可达性。先前的判定不会让扫描忽略某条规则、某个路径或某类漏洞。

<a name="section-33"></a>

## `codex-security export`

导出已保存的发现项或威胁模型，无需启动 Codex 或加载凭据。只有已完成并封存的扫描才能将发现项导出为 CSV、JSON、SARIF 或 ServiceNow AVIT CSV。威胁模型使用 Markdown 格式。

```text
usage: codex-security export [scan_dir | --scan SCAN_ID]
                             [--artifact {findings,threat-model}]
                             [--export-format {csv,json,sarif,md,servicenow-avit}]
                             [--avit-template FILE]
                             [--output FILE|-] [--source-root PATH]
                             [--python PATH]
```

省略 `scan_dir` 和 `--scan` 时，将使用当前代码仓库最近一次已完成的扫描。也可以提供已保存的结果目录，或按 ID 或至少八个字符的唯一前缀通过 `--scan` 选择扫描。这些选择方式不能同时使用。

| 参数 | 说明 |
| --- | --- |
| `--artifact {findings,threat-model}` | 选择已保存的产物。默认为 `findings`。 |
| `--scan SCAN_ID` | 使用 ID、至少八个字符的唯一前缀或 `latest` 选择已保存的扫描。 |
| `--export-format FORMAT` | 选择 `csv`、`json`、`sarif`、`md` 或 `servicenow-avit`。发现项默认为 `sarif`，威胁模型仅支持 `md`。 |
| `--avit-template FILE` | 提供 `servicenow-avit` 所需的 CSV 模板。仅此格式接受模板。 |
| `--output FILE\|-` | 将所选格式的数据写入文件或标准输出。默认写入当前目录中的文件。 |
| `--source-root PATH` | 使用代码仓库的检出副本向 SARIF 添加源代码行指纹。 |
| `--python PATH` | 选择内置导出工具使用的 Python 解释器。 |

`--source-root` 仅适用于以 SARIF 格式导出发现项。JSON 保留封存的发现项文档。CSV 包含便于跨系统使用的发现项列，不包含本地工作台中的分类处置状态。

未指定 `--output` 时，CLI 在当前工作目录中将 SARIF 写入 `results.sarif`，JSON 写入 `findings.json`，CSV 写入 `findings.csv`，ServiceNow AVIT CSV 写入 `servicenow-avit.csv`，Markdown 写入 `threatmodel.md`。导出内容可能包含源代码片段和漏洞详情。请通过 `--output` 指定检出目录之外的私有路径。如果在代码仓库之外运行，还需指定结果目录或 `--scan`。

<a name="section-34"></a>

### 导出发现项

将 SARIF 写入文件：

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format sarif \
  --source-root /path/to/repository \
  --output /path/outside/repository/exports/results.sarif
```

将 SARIF 写入标准输出：

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format sarif \
  --source-root . \
  --output -
```

将发现项导出为 JSON：

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format json \
  --output /path/outside/repository/exports/findings.json
```

将发现项导出为 CSV：

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format csv \
  --output /path/outside/repository/exports/findings.csv
```

<a name="section-35"></a>

### 为 ServiceNow 导出发现项

ServiceNow 要求您具有 **Ethical Hacker** 角色（`sn_vul.app_pen_tester`）。打开 **All** > **Manual AVIT Ingestion** > **Upload File UI**，下载 CSV 模板。保留原始表头，数据行只保留一行。填写应用名称时，必须与 ServiceNow 中的名称完全一致。填写用途、敏感数据类型、合规计划、技术栈、应用团队和待测试的 URL。设置 **Requested by**、**Assigned to** 和 **Assignment group**。发现项字段留空。将模板以 `app.csv` 为名保存到被扫描代码仓库之外的私有目录。扫描同一应用时可复用该模板。

在被扫描的代码仓库中使用该模板导出最新发现项。输出也应保存在私有目录中：

```bash
npx @openai/codex-security export --scan latest \
  --export-format servicenow-avit \
  --avit-template /path/outside/repository/exports/app.csv \
  --output /path/outside/repository/exports/findings-avit.csv
```

CLI 为每个发现项写入一行。如果有已记录的攻击路径，还会据此填写 **Steps to reproduce**。请检查这些步骤，并补全导出 CSV 中的空白字段。返回 **Upload File UI**，选择 **Import File**，上传 CSV，然后选择 **Submit**。每次上传都会为该应用创建一份新的渗透测试表单。请参阅 [ServiceNow 上传说明](https://www.servicenow.com/docs/r/security-management/application-vulnerability-response/ingest-vulnerabilities-manually-avr.html)。

<a name="section-36"></a>

### 导出已保存的威胁模型

将最近一次已完成扫描保存的威胁模型导出到标准输出，无需再次调用模型：

```bash
npx @openai/codex-security export --artifact threat-model --output -
```

也可以选择一次扫描并将其威胁模型保存到文件：

```bash
npx @openai/codex-security export --scan SCAN_ID \
  --artifact threat-model \
  --output /path/outside/repository/exports/threatmodel.md
```

如果按 ID 或目录选择扫描，也可以导出未完成或失败的扫描中已保存的威胁模型。如果没有保存模型，命令会返回错误。复用前，请审查文档中标为临时或已恢复的内容。

如果某条路由出现在测试或已删除的代码中，Codex Security 会先检查应用是否仍处理该路由的请求，确认后才将其列为入口点。

要将导出的模型用作另一次扫描的上下文，请将其路径传给 [`--knowledge-base`](reference.md#add-security-context)。

<a name="section-37"></a>

## `codex-security publish scan`

将已完成扫描中选定的发现项发布到 Linear 或自定义发现项服务。以下选项适用于发布到 Linear：

```text
usage: codex-security publish scan [SCAN_DIR] --to linear
                                   [--linear-team TEAM_ID]
                                   [--project PROJECT_ID]
                                   [--linear-api-key KEY]
                                   [--linear-assignee EMAIL_OR_USER_ID]
                                   [--dry-run] [--json]
```

`SCAN_DIR` 必须包含已完成并封存的扫描。在交互式终端中省略该参数，可从本地扫描历史记录中选择已完成的扫描。创建工单还要求扫描及其发现项存在于本地扫描历史记录中。试运行会验证已封存的产物，但不检查它们是否已写入本地历史记录。

使用 `--scan SCAN_ID` 或 `--scan latest` 可直接选择已保存的扫描，无需指定目录。重复指定 `--finding-id ID` 可仅选择部分发现项发布到 Linear。将 `publish check SCAN_DIR` 与 Linear 目标选项配合使用，可验证产物和已有发布记录。如果提供 API 密钥，还会检查身份验证和目标访问权限。已连接应用的访问权限会报告为 `not-checked`。

| 参数 | 说明 |
| --- | --- |
| `--to linear` | 发布到 Linear。此参数为必填项。 |
| `--linear-team TEAM_ID` | 选择 Linear 团队。省略时使用 `CODEX_SECURITY_LINEAR_TEAM`，两者至少须设置一个。 |
| `--project PROJECT_ID` | 选择 Linear 项目。省略时使用 `CODEX_SECURITY_LINEAR_PROJECT`。如果两者均未设置，则直接在团队中创建工单。 |
| `--linear-api-key KEY` | 使用 Linear 个人 API 密钥直接发布。省略时使用 `CODEX_SECURITY_LINEAR_API_KEY`。 |
| `--linear-assignee EMAIL_OR_USER_ID` | 按电子邮件地址或 Linear 用户 ID 分派创建的工单。需要 `--linear-api-key` 或 `CODEX_SECURITY_LINEAR_API_KEY`。省略时不分派工单。 |
| `--dry-run` | 准备工单数据，不启动 Codex、联系 Linear、创建工单或写入发布状态。 |
| `--skip-existing` | 如果同一发现项实例已有发布到同一 Linear 团队和项目的成功记录，则跳过该项。需要本地历史记录。 |
| `--json` | 将结构化发布结果写入标准输出。进度仍写入标准错误。 |

Linear 工单描述和试运行输出可能包含源代码片段和漏洞详情。发布前请确认哪些人可以查看目标团队或项目。

除试运行外，每次调用都会尝试为每个选定的发现项创建新工单，除非 `--skip-existing` 找到该实例在相应团队和项目中的发布成功记录。此选项不会检查远程工单，也无法识别未记录或正在并发执行的发布。如果部分发现项发布失败，命令会保留已成功创建的工单，并返回退出码 `2`。使用 `--json` 时，重试前请检查 `created` 和 `failed` 结果，以免创建重复工单。

发布前预览将要提交的工单数据：

```bash
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --dry-run \
  --json
```

<a name="section-38"></a>

### 通过已连接的 Linear 应用发布

未提供 Linear API 密钥时，命令会使用您现有的配置和已连接的 Linear 应用启动 Codex。发布前，请先登录并将 Linear 连接到您的 Codex 账户：

```bash
npx @openai/codex-security login
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --project PROJECT_ID
```

<a name="section-39"></a>

### 使用 Linear API 密钥发布

提供 `--linear-api-key` 或 `CODEX_SECURITY_LINEAR_API_KEY` 后，命令会直接通过 Linear API 发布，不启动 Codex。直接发布时，除非您指定负责人，否则工单将保持未分派状态：

```bash
export CODEX_SECURITY_LINEAR_API_KEY=YOUR_LINEAR_PERSONAL_API_KEY
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --linear-assignee teammate@example.com
```

命令行值优先于对应的环境变量。对于 API 密钥，建议使用 `CODEX_SECURITY_LINEAR_API_KEY`，避免使用 `--linear-api-key`，因为命令行参数可能出现在 shell 历史记录和进程列表中。

<a name="section-40"></a>

### 发布到自定义发现项服务

如果已有发现项服务，请显式指定其 URL：

```bash
npx @openai/codex-security publish scan --scan latest \
  --to custom --findings-url http://localhost:3000
```

发布时会发送完整的已封存发现项和代码仓库目标 ID。发现项可能包含源代码片段、证据和漏洞详情。对于本机之外的服务，请使用 HTTPS，并添加 `--dry-run --json` 在发送前检查数据。

CLI 不会向自定义服务发送模型凭据。如果服务需要身份验证，请在 CLI 之外处理。有关部署和协议的详细信息，请参阅[发现项服务指南](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/findings-service.md)。

<a name="section-41"></a>

## `codex-security publish findings`

您可以将扫描器报告的发现项保存在本地，也可以将其发布到 Daybreak。

<a name="section-42"></a>

### 预览并保存本地报告

例如，先将 [Dependabot 警报](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/github-dependabot.md#export-repository-alerts)导出到检出目录之外的私有文件中。通过 `--repository` 指定对应的检出副本，并为 `--source-key` 设置稳定的值，以便重复导入时更新同一批警报。如果检出副本配置了网络远程仓库，其中至少一个必须与警报所属的代码仓库匹配。

```bash
npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot --dry-run --format json

npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot

npx @openai/codex-security findings imported ./project --format json
```

导入的发现项初始状态为 `not_assessed`。重复导入会更新匹配的记录，并保留新报告未列出的现有发现项。如果只有部分记录被排除，预览会返回 `0`，实际导入会保存被接受的记录并返回 `1`。如果报告有效且不含任何发现项，退出码为 `0`。如果所有记录均被排除，预览和实际导入都会返回 `2`。

要导入 CrowdStrike Falcon Cloud Security 的基础设施即代码扫描报告，请使用 FCS CLI 4.x 中 `fcs scan iac` 的 JSON 输出。将报告传给 `publish findings` 并指定 `--provider crowdstrike --to local`。将 `--repository` 设为运行 FCS 时所在的目录，以便正确解析报告中的路径。导入工具会根据记录的哈希值核对文件。如果文件已更改，请使用扫描时的修订版本，或生成新报告。CrowdStrike 报告仅支持本地导入。有关如何生成报告和读取已保存的发现项，请参阅 [CrowdStrike 导入指南](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/crowdstrike.md)。

<a name="section-43"></a>

### 将报告发布到云端

如果提供商支持云端发布，请沿用本地预览时使用的文件、提供商和来源键。设置 `--to cloud`，通过 `--repository` 传入已连接代码仓库的 URL 或云端 ID，然后使用 `--dry-run --format json` 再次预览。要发布报告，请移除 `--dry-run`，重新运行命令并确认。

| 预览中的目标 | 如何验证导入结果 |
| --- | --- |
| `privateImport` | 发现项会发送到您的私人收件箱，指定的代码仓库是建议的评估目标。确认 `privateJob.status` 为 `completed`，并检查错误数和未处理的行数。 |
| `requests` | 检查每个请求的目标环境。重试前，请查看回执，确认哪些记录已验证、哪些尚未收到确认、哪些已失败。 |

如果 CLI 返回 `savedSubmission`，请保留检查点，并按[云端导入恢复步骤](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#resume-interrupted-imports)操作。

<a name="section-44"></a>

## 发现项审查命令

以下命令用于处理现有发现项：

| 命令 | 示例 | 行为 |
| --- | --- | --- |
| `classify-severity` | `codex-security classify-severity --scan latest --rubric policy.md --json` | 使用内置评定标准或通过 `--rubric` 提供的策略重新评估严重程度，并保留原始发现项。 |
| `suggest-owners` | `codex-security suggest-owners findings.json --source-root /path/to/repository --json` | 读取已提交的源代码、CODEOWNERS、逐行修改记录和 Git 历史记录，以推荐负责人。不会分派工单。 |
| `dedupe` | `codex-security dedupe --scan SCAN_ID --json` | 识别本地 SQLite 数据库中的重复发现项。如果嵌入向量缺失或过期，需要嵌入模型的 API 密钥。重新审查需要模型访问权限。 |
| `verify-fix` | `codex-security verify-fix --scan SCAN_ID --json` | 在只读沙盒中检查现有修复。接受发现项 ID、描述和 Linear 选择条件。 |

`verify-fix` 返回 `2` 表示至少一项检查无法得出结论或执行失败。否则，如果仍有发现项未修复，则返回 `1`，如果所有发现项均已修复，则返回 `0`。使用各命令的 `--help` 可查看选择条件、模型设置和输出选项。

使用 `classify-severity --records` 的主机可以主动启用诊断记录，以便在发起审查请求时以及返回最终结果或错误时获取相应记录。每条记录都注明事件及其发生时间。有关启用诊断记录所需的 Node.js 条件和记录格式，请参阅[主机协议指南](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/classify-severity-records.md#cli-diagnostic-records)。

<a name="section-45"></a>

## `codex-security feedback`

向 OpenAI 发送问题描述，并获取可提供给支持团队的反馈 ID：

```bash
npx @openai/codex-security feedback SCAN_ID \
  --reason "The scan stopped before it finished" --json
```

如果不提供扫描 ID，命令会选择当前代码仓库中最近启动的扫描，包括仍在运行或已失败的扫描。如果没有扫描，则发送通用报告。报告包含问题描述、版本以及选定的扫描和会话 ID。默认不包含日志。仅当您可以与 OpenAI 分享日志中的源代码、提示词、发现项和工具输出时，才添加 `--include-logs`。

<a name="section-46"></a>

## `codex-security validate` 和 `codex-security patch`

根据当前代码仓库的源代码评估候选发现项：

```bash
npx @openai/codex-security validate findings.json \
  "Possible SQL injection in src/query.ts:42"
```

使用内置修复技能生成补丁：

```bash
npx @openai/codex-security patch findings.json \
  "Missing authorization check in src/routes.ts:18"
```

每个位置参数都接受文本字面值或文件路径。这些输入以当前目录为基准。`validate` 使用只读沙盒评估源代码证据，不构建目标、执行应用代码、运行测试或概念验证，也不联系服务。标准扫描、深度扫描和提交差异扫描各自保留原有验证流程。`patch` 仍会修复并验证发现项。

使用 `validate` 可在修复问题后，或后续扫描不再报告某个发现项时，重新评估该发现项。仅比较扫描结果无法证明修复有效。如需运行时证据，请另行执行复现步骤。

命令将评估结果打印到标准输出，不保存报告。要保留评估结果，请重定向标准输出：

```bash
npx @openai/codex-security validate findings.json > /path/outside/repository/assessment.md
```

添加 `--context TEXT`、`--context-file FILE` 或重复指定 `--knowledge-base PATH` 可提供安全上下文。如需结构化输出，请通过 `--output-schema FILE` 提供模型和提供商支持的自包含 JSON Schema。CLI 会在写入标准输出前检查生成的 JSON 是否符合该模式。如果输出无效，CLI 会以退出码 `2` 退出，不写入评估结果。`validate` 不接受 `--json`。

这两个命令都可以使用 `--effort` 选择推理强度：

```bash
npx @openai/codex-security validate "Possible SQL injection" --effort high
```

<a name="section-47"></a>

### 在扫描后修复发现项

使用 `scan --patch` 可在扫描完成后修复发现项。默认严重程度阈值为 `low`。以下命令会选择高危和严重发现项：

```bash
npx @openai/codex-security scan . --patch --patch-severity high --json
```

已验证修复的发现项和原本就已修复的发现项不会触发 `--fail-on-severity`。

<a name="section-48"></a>

### 修复已保存的发现项

传入发现项或实例 ID 可在原代码仓库中修复该问题，也可以从已保存的扫描中选择发现项：

```bash
npx @openai/codex-security patch OCCURRENCE_ID
npx @openai/codex-security patch --scan SCAN_ID --severity high --json
npx @openai/codex-security patch --scan latest --severity medium
```

`--scan latest` 选择当前代码仓库最近一次已完成的扫描。处理已保存的发现项、文本字面值或文件输入时，`patch` 都支持使用 `--json` 输出结果。

添加 `--create-pr` 可仅提交已验证的补丁文件，并使用相应的 CLI 创建草稿形式的 GitHub pull request 或 GitLab 合并请求：

```bash
npx @openai/codex-security patch --scan SCAN_ID --severity high --create-pr
```

如果推送或创建 pull request 失败，请在同一代码仓库中运行输出中显示的 `patch --resume-pr BRANCH` 命令重试。

<a name="section-49"></a>

### 修复 Linear 工单中的问题

要使用个人 API 密钥，请设置 `CODEX_SECURITY_LINEAR_API_KEY` 或 `LINEAR_API_KEY`。要使用 OAuth 令牌，请设置 `LINEAR_ACCESS_TOKEN`。建议使用环境变量，避免通过 `--linear-api-key KEY` 传入密钥，以免密钥出现在 shell 历史记录中。

按 ID 或 URL 导入工单。重复指定 `--linear-issue` 可选择多个工单：

```bash
npx @openai/codex-security patch --linear-issue SEC-123 --linear-issue SEC-124
```

使用 `--linear-project` 选择项目中尚未关闭的工单。添加 `--linear-filter` 可缩小选择范围：

```bash
npx @openai/codex-security patch --linear-project "Security backlog" \
  --linear-filter '{"labels":{"name":{"eq":"security"}}}'
```

除非过滤条件设置了 `state`，否则 CLI 会排除已完成和已取消的工单。CLI 不会更改 Linear 工单。

<a name="section-50"></a>

## `codex-security login`、`logout` 和 `info`

以交互方式登录：

```bash
npx @openai/codex-security login
```

在远程或无头机器上使用设备身份验证：

```bash
npx @openai/codex-security login --device-auth
```

检查当前登录状态：

```bash
npx @openai/codex-security login status
```

清除已保存的登录信息：

```bash
npx @openai/codex-security logout
```

通过标准输入传入并保存 API 密钥：

```bash
printenv OPENAI_API_KEY | npx @openai/codex-security login --with-api-key
```

保存企业访问令牌：

```bash
printenv CODEX_ACCESS_TOKEN | npx @openai/codex-security login --with-access-token
```

查看 SDK 和内置插件的只读元数据：

```bash
npx @openai/codex-security info --json
```

<a name="section-51"></a>

## 阅读扫描输出

默认情况下，扫描将进度、完成摘要和错误写入标准错误，不会将完整扫描结果写入标准输出。指定 `--json`、`--format` 或 `--full-output` 可将结构化扫描结果写入标准输出。

交互式终端会显示实时仪表板，其中包括当前扫描阶段、文件清单、活动、Token 用量和估算费用。CI 和重定向输出以纯文本显示进度。添加 `--headless` 可在交互式终端中以纯文本显示进度：

```bash
npx @openai/codex-security scan . --headless
```

仪表板还会实时显示会话详情。这些内容未经脱敏，可能包含源代码或凭据。请在分享前检查。

<a name="section-52"></a>

### 详细诊断信息

添加 `--verbose` 可将生命周期、身份验证、进度和费用诊断信息打印到标准错误：

```bash
npx @openai/codex-security scan . --verbose
```

设置 `CODEX_SECURITY_LOG_LEVEL=debug` 后，无需该标志即可启用相同的诊断信息。设置 `LOG_LEVEL=debug` 也可启用诊断信息，前提是 `CODEX_SECURITY_LOG_LEVEL` 未设置或为空。

Codex Security 会原样保留诊断文本。诊断信息可能包含源代码或凭据，请在分享前检查。

<a name="section-53"></a>

### 完成摘要

扫描完成后，会将代码仓库中尚未关闭的发现项数量、各严重程度的数量、耗时、报告路径和结果目录写入标准错误。如果有 Token 用量数据，也会一并报告。设置 `--show-cost` 或 `--max-cost` 时还会报告估算费用。例如：

```text
  REPORT    /path/to/scan/report.md

  FINDINGS  4 (3 confirmed this scan; 1 previously found; 1 critical, 2 high, 1 informational)
  SCOPE     repository: .
  ELAPSED   1s
  RESULTS   /path/to/scan
```

提示性发现项计入摘要总数。严重程度策略仅评估当前扫描中的 `critical`、`high`、`medium` 和 `low` 发现项，不评估计入代码仓库总数的先前发现项。

<a name="section-54"></a>

### JSON 输出

`scan --json` 会向标准输出写入一个 JSON 文档。通过 `manifest.scan` 查看状态和范围，通过 `findings` 查看当前扫描的发现项。如果提供了 `repositoryFindings`，其中包括这些发现项以及先前尚未关闭的发现项。`review.excludedPaths` 列出扫描记录为排除审查的路径模式。`scanDir`、`reportPath` 和 `artifactsDir` 指向已保存的结果。

`threatModel` 以结构化数据或 Markdown 形式包含已保存的威胁模型。`threatModelPath` 指向已保存的模型文档。这两个字段均可能为 `null`。即使写入文档失败，仍可导出已保存的模型。

执行[修复操作](reference.md#section-47)时，JSON 输出还包含修复结果和已创建的 pull request。

进度、完成摘要、归档通知和诊断信息仍写入标准错误。即使严重程度策略导致退出码为 `1`，已完成的扫描仍会打印 JSON 结果。

即使 JSON 解析成功，也务必检查进程退出码。如果执行失败且未返回扫描结果，CLI 会生成包含 `status`、`code` 和 `message` 的结构化错误，前提是使用了 `--json`、`--format json` 或 `--format jsonl`。如果保留了有效的扫描结果，例如扫描目标发生变化后，输出也可能包含正常扫描结果和 `warnings`。使用 `--json`、`--format json` 或 `--format jsonl` 时，添加 `--full-output` 可获取带有 `ok: false` 的封装对象，其中 `error` 包含错误，`data` 包含保留下来的有效封存结果。其他格式即使使用 `--full-output`，也只会在标准错误中报告失败。这些规则也适用于 `scans rerun` 和 `scans resume`。

`codex-security scan --json` 输出一个 JSON 文档。`codex exec --json` 输出 JSON Lines 事件流。

<a name="section-55"></a>

## 扫描产物

扫描完成后，可读报告和结构化产物会保存在一起。封存的清单记录了产物的哈希值，供后续读取时检查文件是否发生变化：

```text
<scan-directory>/
├── scan-manifest.json
├── findings.json
├── report.md
├── threatmodel.md          # when available
├── artifacts/
└── exports/
    └── results.sarif       # when produced
```

各文件的用途如下：

| 文件 | 内容 |
| --- | --- |
| `scan-manifest.json` | 扫描标识、状态、目标、范围、生成方和已封存的产物记录。 |
| `findings.json` | 发现项标识符、严重程度、置信度、分类、位置、证据、验证情况、数据流、可达性和修复措施。 |
| `report.md` | 便于阅读的扫描报告。 |
| `threatmodel.md` | 已保存的威胁模型（如有）。 |
| `artifacts/` | 扫描的辅助产物。 |
| `exports/results.sarif` | 扫描期间生成的 SARIF（如有）。 |

<a name="section-56"></a>

### 完成状态和审查覆盖范围

查看 `scan.status`（位于 `scan-manifest.json` 中）可确认扫描是否完成。查看 `scan.scope` 可了解配置的范围，查看 `scan.review.excludedPaths` 可了解扫描在审查过程中记录的排除项。比较扫描时也会使用这些排除项。即使扫描已完成，范围内仍可能有文件未经审查。

对于尚未完成的工作，可使用 `scans show SCAN_ID` 和 `scans logs SCAN_ID` 查看已有证据。符合恢复条件的深度扫描中断后，可通过 `scans resume SCAN_ID` 继续。如果有可复用的启动配置，可使用 `scans rerun SCAN_ID` 按已保存的设置开始新的审查。插件扫描可能没有可复用的启动配置，此时请指定所需路径和上下文，启动新的扫描。

<a name="section-57"></a>

## 退出码和信号

CLI 使用以下退出码：

| 退出码 | 条件 |
| --- | --- |
| `0` | 扫描或批量扫描任务已完成并通过严重程度策略检查，发布已完成且没有失败项，或其他命令执行成功。 |
| `1` | 扫描或批量扫描任务报告了严重程度达到或超过阈值的发现项，或 `verify-fix` 报告仍有发现项未修复且所有检查均有明确结论。确认导入后，如果本地导入排除了部分记录，或云端导入只返回部分结果，也会使用此退出码。 |
| `2` | 输入、执行、结果完整性、必需输出或导出环节出错，或 `publish scan` 发布一个或多个发现项失败，或 `verify-fix` 报告有检查无法得出结论。 |
| `130` | Ctrl-C 中断了扫描或发布。 |
| `143` | SIGTERM 终止了扫描或发布。 |

覆盖范围存在缺口不会改变已完成扫描的退出码，也不会绕过严重程度策略。退出码 `0` 不代表每个文件都已接受审查。请求结构化输出时，已完成的扫描和仅部分成功的发布仍会将已有结果写入标准输出。中断或发生运行时错误后，CLI 会打印已生成的部分输出的位置。

<a name="section-58"></a>

## 本地扫描权限

CLI 和 SDK 扫描使用您在本地操作系统中的权限运行。扫描配置允许读取本地文件系统，并向工作空间根目录写入数据。执行操作所需的审批请求会经过自动审查，具体操作可能因此获得额外权限。要拒绝权限请求，请使用 `--codex 'approval_policy="never"'`，或在 SDK 中设置 `codexOverrides.approval_policy: "never"`。主机和网络限制仍然适用。

扫描进程和工作台进程可能继承您的环境，包括与扫描无关的 API 令牌和云端凭据。开始扫描前，请移除无关凭据。

<a name="section-59"></a>

## 身份验证和前提条件

设置 `OPENAI_API_KEY` 或 `CODEX_API_KEY`，使用 `npx @openai/codex-security login` 登录，或使用 Codex 已保存在文件中的登录信息。对于 OpenRouter 或 Fireworks，请设置提供商的 API 密钥并选择模型。对于 Amazon Bedrock，请改用 Bedrock API 密钥或标准 AWS 凭据链。

有关凭据选择，请参阅[选择扫描身份验证方式](reference.md#section-5)。

在 CI 中，请将 API 密钥的可用范围限制在扫描步骤内，并使用可信的工作流。

CLI 需要 Node.js 24、Node.js 26，或 22.13.0 及以上的 Node.js 22 版本。扫描、批量扫描、导出、扫描历史记录和已保存的发现项还需要 Python 3.10 或更高版本。Python 3.10 还需要 `tomli`。可使用 `--python` 为 `scan`、`bulk-scan` 或 `export` 指定解释器，也可以为任何依赖 Python 的命令设置 `PYTHON`。

接下来可参阅 [CLI 快速入门](../cli.md)、[批量扫描指南](bulk-scans.md)、[CLI 常见问题](faq.md)、[CI 指南](ci.md)或 [TypeScript SDK 指南](../sdk.md)。

<a name="section-60"></a>

### Plain-text aliases

- --output FILE|-

---

[全书目录](../../../CATALOG.md) · [上一章 · CLI 入门](../cli.md) · [下一章 · CLI 常见问题](faq.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli/reference)
