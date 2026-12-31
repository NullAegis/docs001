# 变更审查

[全书目录](../../../CATALOG.md) · [上一章 · 待办事项分类](triage-backlog.md) · [下一章 · 安全加固](security-hardening.md)

<details>
<summary>本章目录</summary>

- [手动运行审查](#section-6)
- [在设置扫描时确认变更范围](#section-7)
- [处理发现的问题](#section-8)
- [在 CI/CD 中自动运行审查](#section-9)

</details>

您可以对一组 Git 变更进行安全审查，检查是否引入了安全回归问题。Codex 会审查每个发生变更的源码类文件，以及直接为其提供支持的代码。审查范围仅限于这组变更，不会扩展为对整个代码仓库的审计。

如果您要扫描整个代码仓库，请参阅[运行安全扫描](scans.md) 。

<a name="手动运行审查"></a>

<a name="section-6"></a>

## 手动运行审查

在桌面应用中，打开安全，选择扫描，再选择 + 扫描。选择代码仓库，然后选择变更。您可以审查未提交的变更、单次提交，或基准版本与目标版本之间的变更。变更扫描不支持深度扫描。

您也可以在对话中请 Codex 审查未提交的变更：

````
Use $codex-security:security-diff-scan to review my current uncommitted changes for security regressions.
````

如果要审查一段提交历史或分支上的一系列变更，请根据需要指定起止版本：

````
Use $codex-security:security-diff-scan to review the changes from origin/main to HEAD for security regressions. Focus on authentication, authorization, input handling, filesystem access, network requests, and secrets.
````

如果本地检出的代码仓库中已有某个 Pull Request 的基准版本和目标版本，您也可以直接指定该 Pull Request。

<a name="在设置扫描时确认变更范围"></a>

<a name="section-7"></a>

## 在设置扫描时确认变更范围

1. 选择变更。 
1. 确认已检出的代码仓库、当前分支和最新提交。 
1. 在要审查的变更下，按审查范围选择相应选项： 

  - 要审查当前工作树中的未提交变更，请选择 `Uncommitted changes`。 
  - 要审查单次提交，请选择最新提交。 
  - 要审查分支或 Pull Request 中的一系列变更，请选择基准版本和目标版本。 

1. 确认摘要所述的变更与您要审查的变更一致。 
1. 选择开始扫描。 

Codex 不会检出其他分支，也不会切换所选的工作树。如果本地没有所需版本，请在审查前获取该版本，或指定本地已有的基准版本和目标版本。

<a name="处理发现的问题"></a>

<a name="section-8"></a>

## 处理发现的问题

查看扫描结果后，您可以[修复并验证已接受的问题](fix-findings.md) ，或[导出并跟踪发现的问题](export-findings.md) 。

<a name="在-cicd-中自动运行审查"></a>

<a name="section-9"></a>

## 在 CI/CD 中自动运行审查

如果您使用独立 CLI，请参阅[在 CI 中运行 Codex Security](../cli/ci.md) ，了解如何获取结构化 JSON 输出、设置严重程度策略以及上传 SARIF 文件。如果您要通过 `codex exec` 调用已安装的插件技能，请继续阅读本节。

如果运行器能够以非交互方式调用 Codex CLI，您就可以在 CI 中运行 `$codex-security:security-diff-scan`。先安装 CLI，确保安装过程无法访问扫描凭据：

````
npm install --global @openai/codex
````

在 CLI 中安装 Codex Security 插件：

````
codex plugin add codex-security@openai-curated
````

安装命令使用 Codex CLI 的公开插件市场。各版本的具体要求请参阅[插件更新日志](changelog.md) 。

接下来，将 CI 密钥存储中的 OpenAI API 密钥传入 `CODEX_SECURITY_API_KEY`。仅在扫描时提供该凭据：

````
CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
  --sandbox workspace-write \
  "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
````

可写沙盒允许扫描过程创建临时文件。提示词仍要求 Codex 保持检出的源代码不变。

扫描结果会写入 `$TMPDIR/codex-security-scans/<repository>/<scan-id>/`：

| 文件 | 内容 |
| --- | --- |
| `report.md` | 供读者查阅的主报告，可从这里浏览整个扫描目录。 |
| `findings/<slug>/` | 按需生成的详细漏洞报告及配套的概念验证文件。 |
| `hardening/` | 按需生成的结构性安全加固指南及配套方案。 |
| `findings.json` | 记录每个问题的稳定标识符、严重程度、置信度、源代码位置和修复措施。您可以在安全工作流或下游工具中使用这些字段。 |
| `scan-manifest.json` | 已封存的扫描回执，记录审查目标、版本和产物哈希值。 |
| `coverage.json` | 记录已审查和暂缓审查的范围、排除项以及扫描覆盖的完整程度。 |

有关字段定义，请参阅[扫描发现的数据模式](https://github.com/openai/plugins/blob/main/plugins/codex-security/schemas/findings.schema.json) 。使用 `findingId` 标识问题，使用 `occurrenceId` 标识该问题在本次扫描中的出现记录。

例如，以下命令为每个问题输出一行，字段之间用制表符分隔：

````
jq -r '
  .findings[] |
  [.findingId, .severity.level, .confidence.level, .locations[0].path, .locations[0].startLine, .title] |
  @tsv
' findings.json
````

以下示例假设您使用受信任的 Linux 运行器，且已安装 Node.js 和 `npm`、Git、Python 3、`jq` 以及 CI 提供商的命令行工具。`npm` 的全局包安装前缀目录必须可写。

扫描结果可能包含敏感的漏洞详情。请将扫描产物设为私有，并在发布发现的问题之前检查发布位置和内容。请选择与您的 CI 提供商对应的示例：

<a name="codex-security-ci-examples-label"></a>

 Choose an option         

````
name: Codex Security review

on:
  pull_request:

jobs:
  security-review:
    if: github.event.pull_request.head.repo.full_name == github.repository
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v5
        with:
          ref: ${{ github.event.pull_request.head.sha }}
          fetch-depth: 0
          persist-credentials: false

      - name: Install Codex Security
        env:
          CODEX_HOME: ${{ runner.temp }}/codex-home
        run: |
          npm install --global @openai/codex
          codex plugin add codex-security@openai-curated

      - name: Review code changes
        env:
          CODEX_SECURITY_API_KEY: ${{ secrets.CODEX_SECURITY_API_KEY }}
          CODEX_HOME: ${{ runner.temp }}/codex-home
          TMPDIR: ${{ runner.temp }}/codex-security
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_REVISION: ${{ github.event.pull_request.head.sha }}
        run: |
          BASE_REVISION="$(git merge-base "$BASE_SHA" "$HEAD_REVISION")"
          CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
            --sandbox workspace-write \
            "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."

      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: codex-security-review
          path: ${{ runner.temp }}/codex-security/codex-security-scans
````

在 CI/CD 中创建名为 `CODEX_SECURITY_API_KEY` 的掩码变量，并在分享发现的问题之前私下审查扫描产物。

````
codex-security-review:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event" && $CI_MERGE_REQUEST_SOURCE_PROJECT_ID == $CI_PROJECT_ID'
  variables:
    GIT_DEPTH: "0"
  script:
    - |
      codex_security_api_key="$CODEX_SECURITY_API_KEY"
      unset CODEX_SECURITY_API_KEY
      export CODEX_HOME="/tmp/codex-home-$CI_JOB_ID"
      export TMPDIR="/tmp/codex-security-$CI_JOB_ID"
      export BASE_REVISION="$CI_MERGE_REQUEST_DIFF_BASE_SHA"
      export HEAD_REVISION="${CI_MERGE_REQUEST_SOURCE_BRANCH_SHA:-$CI_COMMIT_SHA}"
      npm install --global @openai/codex
      codex plugin add codex-security@openai-curated
      CODEX_API_KEY="$codex_security_api_key" codex exec \
        --sandbox workspace-write \
        "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
  after_script:
    - |
      unset CODEX_SECURITY_API_KEY
      scan_root="/tmp/codex-security-$CI_JOB_ID/codex-security-scans"
      if [ -d "$scan_root" ]; then
        tar -czf codex-security-artifacts.tar.gz -C "$scan_root" .
      fi
  artifacts:
    when: always
    paths:
      - codex-security-artifacts.tar.gz
````

````
trigger: none

pool:
  vmImage: ubuntu-latest

steps:
  - checkout: self
    fetchDepth: 0

  - bash: |
      set -euo pipefail
      export CODEX_HOME="$AGENT_TEMPDIRECTORY/codex-home"
      npm install --global @openai/codex
      codex plugin add codex-security@openai-curated
    displayName: Install Codex Security

  - bash: |
      set -euo pipefail
      export CODEX_HOME="$AGENT_TEMPDIRECTORY/codex-home"
      export TMPDIR="$AGENT_TEMPDIRECTORY/codex-security"
      export HEAD_REVISION="$SYSTEM_PULLREQUEST_SOURCECOMMITID"
      export BASE_REVISION="$(git merge-base HEAD^1 "$HEAD_REVISION")"
      CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
        --sandbox workspace-write \
        "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
    displayName: Review code changes
    condition: and(succeeded(), ne(variables['System.PullRequest.IsFork'], 'True'))
    env:
      CODEX_SECURITY_API_KEY: $(CODEX_SECURITY_API_KEY)

  - publish: $(Agent.TempDirectory)/codex-security/codex-security-scans
    artifact: codex-security-review
    condition: always()
````

如果您使用 Azure Repos，请配置生成验证分支策略，使流水线在有 Pull Request 时运行。

````
pipeline {
  agent { label 'linux' }
  stages {
    stage('Codex Security review') {
      when {
        allOf {
          changeRequest()
          expression { !env.CHANGE_FORK?.trim() }
        }
      }
      steps {
        sh '''#!/usr/bin/env bash
          set -euo pipefail
          export CODEX_HOME="/tmp/codex-home-$BUILD_TAG"
          export TMPDIR="/tmp/codex-security-$BUILD_TAG"
          mkdir -p "$TMPDIR"
          git fetch --no-tags origin "$CHANGE_TARGET"
          target="$(git rev-parse FETCH_HEAD)"
          git fetch --no-tags origin "$CHANGE_BRANCH"
          git rev-parse FETCH_HEAD > "$TMPDIR/head"
          git merge-base "$target" "$(cat "$TMPDIR/head")" > "$TMPDIR/base"
          npm install --global @openai/codex
          codex plugin add codex-security@openai-curated
        '''
        withCredentials([string(credentialsId: 'codex-security-api-key', variable: 'CODEX_SECURITY_API_KEY')]) {
          sh '''#!/usr/bin/env bash
            set +x
            set -euo pipefail
            export CODEX_HOME="/tmp/codex-home-$BUILD_TAG"
            export TMPDIR="/tmp/codex-security-$BUILD_TAG"
            export HEAD_REVISION="$(cat "$TMPDIR/head")"
            export BASE_REVISION="$(cat "$TMPDIR/base")"
            CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
              --sandbox workspace-write \
              "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
          '''
        }
      }
      post {
        always {
          sh '''#!/usr/bin/env bash
            set -euo pipefail
            scan_root="/tmp/codex-security-$BUILD_TAG/codex-security-scans"
            if [ -d "$scan_root" ]; then
              tar -czf codex-security-artifacts.tar.gz -C "$scan_root" .
            fi
          '''
          archiveArtifacts artifacts: 'codex-security-artifacts.tar.gz', allowEmptyArchive: true
        }
      }
    }
  }
}
````

这些示例会跳过来自派生代码仓库的 Pull Request。使用扫描凭据的作业必须由受保护的流水线定义启动，并且只能为您信任其使用该凭据的贡献者运行。请归档 `codex-security-scans`，将结构化问题记录、清单、覆盖情况和 `report.md` 保存在一起，同时保留按需生成的 `findings/` 或 `hardening/` 输出。起初仅将结果用作参考。在将此作业设为必需检查之前，请评估扫描覆盖范围和运行时间。

有关 API 密钥的处理方式和沙盒控制，请参阅[非交互模式](../../non-interactive-mode.md) 。如果您的组织允许使用 [Codex GitHub Action](../../github-action.md) ，该操作可以在运行时安装 CLI，但您仍须先安装插件，并将该操作的 `codex-home` 输入设为同一个 `CODEX_HOME` 路径。

---

[全书目录](../../../CATALOG.md) · [上一章 · 待办事项分类](triage-backlog.md) · [下一章 · 安全加固](security-hardening.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/plugin/code-changes)
