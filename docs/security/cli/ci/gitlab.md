# GitLab CI/CD 集成

[全书目录](../../../../CATALOG.md) · [上一章 · GitHub Actions 集成](github.md) · [下一章 · TypeScript SDK](../../sdk.md)

<details>
<summary>本章目录</summary>

- [准备工作](#section-1)
- [从仅扫描的流水线开始](#section-2)
- [采用生产流水线](#section-3)
- [运行扫描并审查发现的问题](#section-4)
- [选择扫描配置](#section-5)
- [将报告发布与策略执行分开](#section-6)
- [启用经过验证的自动修复](#section-7)
- [发布合并请求草稿](#section-8)
- [配置可选变量](#section-9)
- [调整策略检查与费用预算](#section-10)

</details>

在 GitLab CI/CD 中运行 Codex Security，可以扫描已提交的更改和受保护分支，将发现的问题发布到 GitLab Security，还可以通过合并请求草稿提出经过验证的修复。

工作流将扫描凭据与代码仓库写入权限分开。生成的更改必须经过人工审查才能合并。

请先仅启用扫描报告。检查项目的运行器、扫描发现的问题以及各项凭据的可用范围后，再启用修复功能。

<a name="section-1"></a>

## 准备工作

您需要满足以下条件：

- GitLab 项目配有可信的运行器，且该运行器支持 Codex 沙盒使用的用户命名空间。
- 您在 GitLab 项目中具有维护者或所有者角色，以便配置[项目 CI/CD 变量](https://docs.gitlab.com/ci/variables/)和受保护资源。
- 您拥有可以访问 Codex Security 的 OpenAI API 密钥。使用 OpenAI 平台 API 密钥的组织可以[申请 Trusted Access for Cyber](https://openai.com/form/enterprise-trusted-access-for-cyber/)。使用 ChatGPT 身份验证的个人可以通过[个人 Trusted Access 申请流程](https://chatgpt.com/cyber)申请访问权限。部分账号或代码仓库需要此权限才能扫描整个代码仓库。
- 使用 GitLab Ultimate 19.2 或更高版本，以支持[导入 SARIF 2.1.0 报告](https://docs.gitlab.com/user/application_security/detect/sarif/)。
- 提供完整的 Git 历史记录，以便合并请求作业计算合并基点。

流水线镜像会安装 Node.js 26、Python 3、Git、`rg` 和固定版本的 Codex Security CLI。自动修复还需要一项现有的回归测试，以及一个能够在没有受保护凭据的情况下执行代码仓库所定义命令的运行器。

<a name="section-2"></a>

## 从仅扫描的流水线开始

创建名为 `CODEX_SECURITY_API_KEY` 的 GitLab CI/CD 变量，并将其设为掩码、隐藏且受保护。变量值使用可以访问 Codex Security 的 OpenAI 平台 API 密钥，并将其环境范围设为 `codex-security/openai`。请参阅[按环境限定 CI/CD 变量的范围](https://docs.gitlab.com/ci/environments/#limit-the-environment-scope-of-a-cicd-variable)。

请先将以下流水线添加到测试项目。它会扫描符合条件的受保护合并请求中已提交的更改，通过成功完成的报告作业发布 SARIF 报告，再由单独的策略检查作业返回扫描器的退出状态：

```yaml
stages:
  - security_scan
  - security_gate

.codex-security-merge-request:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event" && $CI_MERGE_REQUEST_SOURCE_PROJECT_ID == $CI_PROJECT_ID && $CI_MERGE_REQUEST_SOURCE_BRANCH_PROTECTED == "true" && $CI_MERGE_REQUEST_TARGET_BRANCH_PROTECTED == "true"'

codex-security:
  extends: .codex-security-merge-request
  stage: security_scan
  image: node:26-bookworm-slim
  environment:
    name: codex-security/openai
    action: access
  variables:
    GIT_DEPTH: "0"
  before_script:
    - apt-get update -qq
    - apt-get install -y -qq --no-install-recommends ca-certificates git python3 ripgrep
    - npm install --prefix /tmp/codex-security-cli --ignore-scripts --no-audit --no-fund @openai/codex-security@0.8.1
  script:
    - |
      set -eu
      test -n "${CODEX_SECURITY_API_KEY:-}"

      CODEX_SECURITY_BIN="/tmp/codex-security-cli/node_modules/.bin/codex-security"
      RESULTS_DIR="/tmp/codex-security-results-$CI_JOB_ID"
      ARTIFACT_DIR="codex-security-artifacts"
      BASE_REVISION="$(git merge-base \
        "$CI_MERGE_REQUEST_DIFF_BASE_SHA" "$CI_COMMIT_SHA")"
      install -d -m 700 "$RESULTS_DIR" "$ARTIFACT_DIR/results"

      codex_security_api_key="$CODEX_SECURITY_API_KEY"
      unset CODEX_SECURITY_API_KEY
      set +e
      OPENAI_API_KEY="$codex_security_api_key" \
        "$CODEX_SECURITY_BIN" scan . \
          --diff "$BASE_REVISION" \
          --head "$CI_COMMIT_SHA" \
          --auth api-key \
          --output-dir "$RESULTS_DIR" \
          --fail-on-severity high \
          --json
      scan_exit="$?"
      set -e
      unset codex_security_api_key

      case "$scan_exit" in
        0|1) ;;
        *) exit "$scan_exit" ;;
      esac

      "$CODEX_SECURITY_BIN" export "$RESULTS_DIR" \
        --export-format sarif \
        --source-root "$CI_PROJECT_DIR" \
        --output "$ARTIFACT_DIR/results.sarif"
      test -s "$ARTIFACT_DIR/results.sarif"
      cp -R "$RESULTS_DIR"/. "$ARTIFACT_DIR/results/"
      printf '%s\n' "$scan_exit" > "$ARTIFACT_DIR/scan-exit-code.txt"
      exit 0
  artifacts:
    when: always
    access: maintainer
    expire_in: 7 days
    paths:
      - codex-security-artifacts/
    reports:
      sarif: codex-security-artifacts/results.sarif

codex-security-gate:
  extends: .codex-security-merge-request
  stage: security_gate
  image: alpine:3.20
  needs:
    - job: codex-security
      artifacts: true
  script:
    - exit "$(cat codex-security-artifacts/scan-exit-code.txt)"
```

> Illustration: GitLab 流水线扫描已提交的代码差异，发布 SARIF 报告，并在策略检查作业中返回扫描结果

在运行可访问机密信息的作业之前，请审查对 `.gitlab-ci.yml` 的每一项更改。本示例未包含全量扫描和修复。

<a name="section-3"></a>

## 采用生产流水线

1. [下载完整的 GitLab 流水线配置](https://learn.chatgpt.com/docs/security/cli/ci/gitlab.yml)，并将其保存为代码仓库根目录下的 `.gitlab-ci.yml`。如果代码仓库已有流水线，请将示例中的阶段、隐藏模板和作业合并到现有文件中。
2. 保留现有的构建、测试和部署阶段。如果项目使用 `workflow: rules`，请确认规则允许您希望扫描的事件触发流水线。

本示例新增了 `security_scan`、`security_remediation`、`security_publish` 和 `security_gate` 阶段。如果只需要扫描报告，只需配置 `CODEX_SECURITY_API_KEY`。

默认情况下，扫描作业仅针对同一项目中受保护分支之间的合并请求运行。设置 `CODEX_SECURITY_FULL_SCAN_DEFAULT_BRANCH=true`，即可在推送到受保护默认分支或手动运行该分支的流水线时进行扫描。要在受保护默认分支上启用定时深度扫描，请设置 `CODEX_SECURITY_SCHEDULED_DEEP_SCAN=true`，并明确指定时间和费用预算。

只有同时满足以下条件，合并请求流水线才能访问受保护变量和运行器：

- 源分支和目标分支属于同一项目，且您已将两者都设为受保护分支。
- 项目[允许合并请求流水线访问受保护变量和运行器](https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/#control-access-to-protected-variables-and-runners)。
- 启动流水线的用户有权向目标分支推送或合并更改。

派生项目的流水线和不受保护的合并请求不会获得扫描凭据。在运行可访问机密信息的作业之前，请审查对 `.gitlab-ci.yml` 的每一项更改。即使为变量设置了掩码并将其隐藏，运行不可信的 CI 代码仍不安全。

<a name="section-4"></a>

## 运行扫描并审查发现的问题

创建符合条件的受保护合并请求，或在受保护默认分支上运行流水线。在付费扫描整个代码仓库之前，请先扫描一组较小的代码更改。

打开 `codex-security` 作业，确认其制品包含以下文件：

- `results/scan-manifest.json`
- `results/findings.json`
- `results/report.md`
- `results.sarif`
- `scan-exit-code.txt`

然后打开流水线的**安全**选项卡，查看导入警告，并核对每个问题的标识符、严重级别和源码位置。默认分支扫描还会创建项目漏洞记录。合并请求扫描发现的问题会显示在流水线的安全选项卡或合并请求的安全组件中，但不会生成项目级漏洞记录。

请限制对制品的访问，因为扫描结果可能包含存在漏洞的源码片段、相关证据和修复细节。

<a name="section-5"></a>

## 选择扫描配置

流水线会根据触发方式选择扫描配置：

| 触发方式 | 扫描目标 | 模式 | 推理强度 |
| ---------------------------------------------- | --------------- | ---------- | ------- |
| 同一项目中受保护分支之间的合并请求 | 已提交的代码差异 | `standard` | `low` |
| 推送到受保护默认分支或手动运行该分支的流水线（需主动启用） | 整个代码仓库 | `standard` | `high` |
| 在受保护默认分支上定时运行（需主动启用） | 整个代码仓库 | `deep` | `xhigh` |

合并请求扫描针对已提交的更改提供反馈。默认分支扫描检查更改集成后的整个代码仓库。定时深度扫描会定期检查更广的范围。一次差异扫描的结果仅适用于本次更改，无法据此判定整个代码仓库没有安全问题。

工作流在代码仓库外安装 CLI，并通过绝对路径运行它。模拟运行预检会使用仅限该进程使用的 API 密钥，但不会启动付费扫描，也不会检查 API 身份验证能否成功、是否具有 Codex Security 访问权限、配额是否充足或模型是否可用。

工作流将扫描状态和结果写入工作树之外，并将 `OPENAI_API_KEY` 的作用范围限定为扫描进程。CLI 只会收到明确指定的少量环境变量，不会继承所有 GitLab 变量。对于差异扫描，工作流会计算合并基点，并将扫描限定在本次审查的基准提交与头部提交之间。

本示例将 `@openai/codex-security` 的版本固定为 `0.8.1`。更改固定版本之前，请重新测试身份验证、制品、SARIF 报告导入和策略检查。

<a name="section-6"></a>

## 将报告发布与策略执行分开

GitLab 从成功完成的报告作业中导入 SARIF 报告。流水线先发布报告，再由单独的 `codex-security-gate` 作业返回扫描器的退出状态。

只有当扫描器的退出码为 `0` 或 `1` 时，报告作业才会导出发现的问题。其他任何退出码都会导致流水线跳过 SARIF 导出并停止执行。导出失败也会阻止流水线继续执行。

报告作业会传递执行错误和中断状态。报告作业成功后，最终策略检查会返回扫描器的策略判定结果：

| 退出码 | 含义 |
| ------------- | --------------------------------------------------------------------------- |
| `0` | 扫描已完成并通过策略检查。 |
| `1` | 扫描已完成，并发现严重级别达到或超过所设阈值的问题。 |
| `2` | 扫描在输入、运行时、目标完整性或必需输出方面遇到错误。 |
| `130` / `143` | 扫描已中断或被终止。 |

本示例传入 `--fail-on-severity high`，因此发现高危或严重问题时，策略检查会失败。如果未设置严重级别阈值，扫描完成后默认以 `0` 退出。在 `results/scan-manifest.json` 中，查看 `scan.scope` 可了解配置的扫描范围，查看 `scan.review.excludedPaths` 可了解比对问题时排除的路径。请查看 `results/report.md` 了解后续需要处理的事项。

修复和发布作业会在最终策略检查之前运行。因此，即使流水线随后因策略检查失败而停止，工作流仍可能针对符合条件的问题创建包含已验证修复的合并请求草稿。

<a name="section-7"></a>

## 启用经过验证的自动修复

自动修复是一项可选功能，仅在受保护默认分支的流水线中运行。Codex 修复进程和代码仓库定义的验证命令都不会获得 GitLab 项目访问令牌或运行器注入的凭据。

工作流按以下步骤执行：

1. 检查当前修订版本是否有已完成扫描的清单，以及扫描是否发现了严重级别为 `high` 或 `critical` 的问题。这两项都是修复的前提。
2. 在应用补丁前确认配置的回归测试失败。
3. 生成补丁，并拒绝对 CI 文件、凭据文件、二进制文件或其他受保护文件的更改。
4. 在不提供 OpenAI、GitLab、软件包注册表或部署所用的凭据，也不提供作业令牌的情况下运行回归测试。
5. 运行 `verify-fix`，其返回值为 `fixed`、`still_vulnerable` 或 `inconclusive`。只有当 `verify-fix` 返回 `fixed`，且验证过程未改动补丁时，作业才会发布补丁。

要启用修复，请设置以下受保护变量：

- 将 `CODEX_SECURITY_ENABLE_REMEDIATION` 设为 `true`。
- 将 `CODEX_SECURITY_VERIFICATION_COMMAND` 设为运行现有回归测试的命令。该测试必须在修复前以 `1` 退出，修复后以 `0` 退出。
- 您还可以将 `CODEX_SECURITY_SETUP_COMMAND` 设为用于配置依赖项的非交互式命令。

请选择能够检验底层安全约束是否成立的回归测试，避免测试依赖某种特定实现。对于自动生成的测试更改和源码更改，请采用同样严格的审查标准。

<details>
  <summary>高级配置：隔离代码仓库定义的命令</summary>

`validate`、`patch` 和 `verify-fix` 命令会获得仅限各自进程使用的 `OPENAI_API_KEY`，并使用 `--auth api-key`。代码仓库定义的环境配置和测试命令会以单独的非特权用户身份，在受版本控制的源文件的可写副本中运行。副本不包含 Git 元数据、子模块内容或已下载的制品。如果配置或测试命令需要 `.git` 或子模块，必须在专门为此设计的独立作业中运行这些命令，且该作业不得包含凭据。

只有归 root 用户所有的 Codex 步骤才能访问原始检出目录或与其相邻的 GitLab 文件类型变量目录。副本使用干净的环境，仅包含 `PATH`、`HOME`、`LANG`、`CI` 和 `CI_PROJECT_DIR`。如果某条命令还需要其他非机密值，请在审查该命令后将相应变量加入允许列表。如果运行器无法切换用户，请先将验证移到单独的不含凭据的作业中，再启用修复。

</details>

<a name="section-8"></a>

## 发布合并请求草稿

创建一个[GitLab 项目访问令牌](https://docs.gitlab.com/user/project/settings/project_access_tokens/#create-a-project-access-token)，为其分配开发者角色，并授予 `api` 和 `write_repository` 权限范围。将令牌存储在受保护、设有掩码且隐藏的 `GITLAB_REMEDIATION_TOKEN` 变量中，并将其作用范围限定为 `codex-security/publish` 环境。

设置 `CODEX_SECURITY_CREATE_MR=true` 以启用发布。同时，将非机密变量 `CODEX_SECURITY_MR_TEST_COMMAND` 设为运行项目专用安全回归测试的命令。每个生成的修复分支都必须通过该测试。请勿将此变量设为受保护变量，以便为修复分支创建的不受保护的合并请求能够读取该命令。
发布工作流的行为如下：

- 获得代码仓库写入令牌，但不会获得 OpenAI 凭据。
- 创建 `codex-security/fix-<finding-hash>` 分支。
- 创建合并请求草稿。如果已有处于打开状态的相应草稿，则复用该草稿，以免重复创建。
- 以非特权用户身份运行不受保护的修复分支的回归测试。测试在仅含受版本控制文件的副本中运行，无法访问受保护凭据。
- 绝不会自动合并生成的更改。

请勿使用 `CI_JOB_TOKEN` 替代项目访问令牌。作业令牌无法执行此处所需的合并请求创建操作。合并前，请审查提议的补丁、验证证据以及扫描发现的问题。

<a name="section-9"></a>

## 配置可选变量

请只配置已启用功能所需的变量：

| 变量 | 使用场景 | 默认值或用途 |
| ----------------------------------------- | --------------------------------- | ----------------------------------------------------------- |
| `CODEX_SECURITY_API_KEY` | 每次扫描 | 受保护、设有掩码且隐藏，作用范围限定为 `codex-security/openai` |
| `CODEX_SECURITY_VERSION` | 升级 CLI | 固定为 `0.8.1`，更改前请重新测试 |
| `CODEX_SECURITY_FULL_SCAN_DEFAULT_BRANCH` | 默认分支全量扫描 | 默认关闭，需主动启用 |
| `CODEX_SECURITY_SCHEDULED_DEEP_SCAN` | 定时深度扫描 | 默认关闭，需主动启用 |
| `CODEX_SECURITY_DEEP_MAX_TIME_MINUTES` | 定时深度扫描 | 必须设置时间预算，以分钟为单位，须大于 `0` 且小于 `480` |
| `CODEX_SECURITY_DEEP_MAX_COST` | 定时深度扫描 | 必须设置预估费用阈值，以美元为单位，须大于 `0` |
| `CODEX_SECURITY_ENABLE_REMEDIATION` | 生成补丁 | 受保护，默认关闭，需主动启用 |
| `CODEX_SECURITY_VERIFICATION_COMMAND` | 生成补丁 | 受保护的回归测试命令 |
| `CODEX_SECURITY_SETUP_COMMAND` | 配置修复环境（可选） | 受保护的依赖项安装命令 |
| `CODEX_SECURITY_REMEDIATION_EFFORT` | 调整修复的推理强度（可选） | `high` |
| `CODEX_SECURITY_MAX_CHANGED_FILES` | 限制补丁大小（可选） | 默认为 `8`，允许范围为 `1` 至 `20` |
| `CODEX_SECURITY_CREATE_MR` | 创建合并请求草稿 | 受保护，默认关闭，需主动启用 |
| `GITLAB_REMEDIATION_TOKEN` | 创建合并请求草稿 | 具有开发者角色的项目令牌，作用范围限定为 `codex-security/publish` |
| `CODEX_SECURITY_GITLAB_INTERNAL_URL` | 发布到自托管实例（可选） | 运行器可访问的 GitLab 源站地址 |
| `CODEX_SECURITY_MR_TEST_COMMAND` | 发布合并请求草稿 | 必填，项目专用的非机密回归测试命令 |
| `CODEX_SECURITY_MR_SETUP_COMMAND` | 配置修复分支环境（可选） | 非机密的依赖项配置命令 |

GitLab 提供 `CI_*` 变量。流水线负责管理 `CODEX_SECURITY_BIN`、`CODEX_SECURITY_EFFORT`、`CODEX_SECURITY_MODE`、`CODEX_SECURITY_STATE_DIR` 和 `CODEX_SECURITY_TARGET`，请勿将它们配置为项目变量。对于差异扫描，CLI 根据规范化后的基准提交和头部提交确定扫描目标的规范标识。

<a name="section-10"></a>

## 调整策略检查与费用预算

使用差异扫描为合并请求提供反馈，使用标准代码仓库扫描检查默认分支，并通过定时深度扫描扩大覆盖范围。两种全量扫描配置默认均关闭。定时深度扫描还要求设置 `CODEX_SECURITY_DEEP_MAX_TIME_MINUTES` 和 `CODEX_SECURITY_DEEP_MAX_COST`。CLI 时间预算必须低于作业的八小时超时限制。采用新的 YAML 配置时，请将现有的小时数换算为分钟数。设置预算前，请先测量有代表性的扫描所需的时间和费用。`--max-cost` 用于限制预估费用，不能保证实际账单金额不超过该值。

本示例会在发现高危或严重问题时阻止流水线继续执行。如果只需扫描报告，请移除 `--fail-on-severity high`。查看有代表性的扫描所发现的问题、覆盖范围、费用和运行时间后，再选择阈值。有关严重级别策略，请参阅 [CI/CD 概览](../ci.md#choose-a-severity-policy)。有关退出码的详细信息，请参阅 [CLI 参考](../reference.md#exit-codes-and-signals)。

作业失败时，请根据具体情况排查：

- 如果缺少扫描制品，请检查配置或运行器是否存在问题。
- 如果某些路径被意外排除，请检查 `results/scan-manifest.json` 中的扫描范围和审查详情。
- 如果 GitLab 未显示扫描发现的问题，请检查 SARIF 报告作业是否成功，以及 GitLab 是否已接受该报告。
- 如果修复被跳过，请检查受保护分支、扫描清单、问题严重级别、验证命令以及用于启用修复的变量。
- 如果发布出错，请检查项目令牌的角色、权限范围和环境限制。

有关所有命令、选项和制品的详细信息，请参阅 [Codex Security CLI 参考](../reference.md)。

---

[全书目录](../../../../CATALOG.md) · [上一章 · GitHub Actions 集成](github.md) · [下一章 · TypeScript SDK](../../sdk.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli/ci/gitlab)
