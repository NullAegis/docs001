# 非交互模式

[全书目录](../CATALOG.md) · [上一章 · Codex MCP 服务移除说明](mcp-server.md) · [下一章 · Codex GitHub Action](github-action.md)

<details>
<summary>本章目录</summary>

- [何时使用 `codex exec`](#section-1)
- [基本用法](#section-2)
- [权限与安全](#section-3)
- [生成机器可读的输出](#section-4)
- [使用模式生成结构化输出](#section-5)
- [在自动化环境中进行身份验证](#section-6)
- [恢复非交互式会话](#section-8)
- [必须在 Git 代码仓库中运行](#section-9)
- [常见自动化用法](#section-10)
- [stdin 管道的进阶用法](#section-12)

</details>

在非交互模式下，您可以通过脚本运行 Codex，例如在持续集成（CI）作业中运行，无需打开交互式终端界面（TUI）。
使用 `codex exec` 即可启动此模式。

有关各个命令行选项的详细说明，请参阅 [`codex exec`](developer-commands--cli.md#cli-codex-exec)。

<a name="section-1"></a>

## 何时使用 `codex exec`

如果您希望 Codex 执行以下操作，可以使用 `codex exec`：

- 在流水线中运行，例如执行 CI 作业、合并前检查或定时作业。
- 生成可通过管道传给其他工具的输出，例如用于生成发行说明或摘要。
- 在 CLI 工作流中接收其他命令的输出，再将 Codex 的输出传给其他工具。
- 按预先明确指定的沙盒和审批设置运行。

<a name="section-2"></a>

## 基本用法

将任务提示词作为单个参数传入：

```bash
codex exec "概述代码仓库的结构，并列出风险最高的 5 个部分"
```

运行 `codex exec` 时，Codex 会将进度实时写入 `stderr`，只将智能体的最终消息写入 `stdout`。这样，您就可以直接重定向最终结果，或通过管道将其传给其他工具：

```bash
codex exec "根据最近 10 次提交生成发行说明" | tee release-notes.md
```

如果您不希望将会话运行记录文件保存到磁盘，请使用 `--ephemeral`：

```bash
codex exec --ephemeral "检查这个代码仓库，判断哪些问题需要优先处理，并建议下一步该怎么做"
```

如果工作节点的主目录通过网络挂载，请参阅[如何将作业状态保存在本地并保留会话运行记录](environments/network-file-systems.md#run-independent-batch-jobs)。

如果您通过管道向 stdin 传入内容，同时提供提示词参数，Codex 会将提示词作为指令，将管道传入的内容作为补充上下文。

这样，您就可以用一条命令生成输入，并将其直接传给 Codex：

```bash
curl -s https://jsonplaceholder.typicode.com/comments \
  | codex exec "将前 20 项整理成 Markdown 表格" \
  > table.md
```

有关 stdin 管道的更多用法，请参阅 [stdin 管道的进阶用法](non-interactive-mode.md#section-12)。

<a name="section-3"></a>

## 权限与安全

默认情况下，`codex exec` 在只读沙盒中运行。在自动化环境中，请仅授予工作流所需的最低权限：

- 允许编辑：`codex exec --sandbox workspace-write "<task>"`
- 允许更广泛的访问：`codex exec --sandbox danger-full-access "<task>"`

请仅在受控环境（例如隔离的 CI 运行器或容器）中使用 `danger-full-access`。

`--full-auto` 已不再受支持。请更新脚本，改用 `--sandbox workspace-write`，或使用 `--approve-for-me` 在 workspace-write 沙盒中运行，并将审批请求交由系统自动审查。

在本地运行 `codex exec` 或 `codex review` 时，只有项目受信任，Codex 才会加载项目配置和项目定义的 MCP 服务器，即使在可写沙盒中也是如此。传入 `--trust` 可将项目标记为受信任，并为当前及后续聊天保存此设置。项目定义的 MCP 服务器可以在沙盒外运行命令。

即使使用 `--ephemeral`，项目的信任设置也会保留。如果您之前已将项目标记为不受信任，请先更改该设置。`--trust` 不能与 `--ignore-user-config` 同时使用。

使用 `--ignore-user-config` 可在本次运行中跳过 `$CODEX_HOME/config.toml` 的加载。在受控自动化环境中，使用 `--ignore-rules` 可跳过用户和项目的 execpolicy `.rules` 文件。

如果您为已启用的 MCP 服务器设置了 `required = true`，而该服务器初始化失败，`codex exec` 会报错并退出，不会在缺少该服务器的情况下继续运行。

<a name="section-4"></a>

## 生成机器可读的输出

要在脚本中处理 Codex 的输出，请使用 JSON Lines 格式：

```bash
codex exec --json "概述代码仓库的结构" | jq
```

启用 `--json` 后，`stdout` 会输出 JSON Lines（JSONL）数据流，您可以捕获 Codex 在运行期间发出的每个事件。事件类型包括 `thread.started`、`turn.started`、`turn.completed`、`turn.failed`、`item.*` 和 `error`。

条目类型包括智能体消息、推理、命令执行、文件更改、MCP 工具调用、网页搜索和计划更新。

JSON 数据流示例（每行都是一个 JSON 对象）：

```jsonl
{"type":"thread.started","thread_id":"0199a213-81c0-7800-8aa1-bbab2a035a53"}
{"type":"turn.started"}
{"type":"item.started","item":{"id":"item_1","type":"command_execution","command":"bash -lc ls","status":"in_progress"}}
{"type":"item.completed","item":{"id":"item_3","type":"agent_message","text":"Repo contains docs, sdk, and examples directories."}}
{"type":"turn.completed","usage":{"input_tokens":24763,"cached_input_tokens":24448,"output_tokens":122,"reasoning_output_tokens":0}}
```

如果您只需要最终消息，可以使用 `-o <path>` 或 `--output-last-message <path>` 将其写入文件。Codex 会将最终消息写入指定文件，同时仍将其输出到 `stdout`（详见 [`codex exec`](developer-commands--cli.md#cli-codex-exec)）。

<a name="section-5"></a>

## 使用模式生成结构化输出

如果后续步骤需要结构化数据，请使用 `--output-schema` 要求最终响应符合指定的 JSON 模式。
这适用于需要固定字段的自动化工作流，例如生成作业摘要、风险报告或发行元数据。

`schema.json`

```json
{
  "type": "object",
  "properties": {
    "project_name": { "type": "string" },
    "programming_languages": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": ["project_name", "programming_languages"],
  "additionalProperties": false
}
```

使用该模式运行 Codex，并将最终的 JSON 响应写入磁盘：

```bash
codex exec "提取项目元数据" \
  --output-schema ./schema.json \
  -o ./project-metadata.json
```

最终输出示例（stdout）：

```json
{
  "project_name": "Codex CLI",
  "programming_languages": ["Rust", "TypeScript", "Shell"]
}
```

<a name="section-6"></a>

## 在自动化环境中进行身份验证

默认情况下，`codex exec` 会复用已保存的 CLI 身份验证信息。在 CI 中，通常会显式提供凭据。

<a name="section-7"></a>

### 使用 API 密钥进行身份验证

在 GitHub Actions 中，请使用 [Codex GitHub Action](github-action.md)，无需自行安装 CLI 并进行身份验证。该 Action 会安装 Codex、启动 Responses API 代理，并按照可配置的安全策略运行 Codex，以降低 API 密钥暴露的风险。

如果工作流会检出或运行由代码仓库控制的代码，请勿将 `OPENAI_API_KEY` 或 `CODEX_API_KEY` 设置为作业级环境变量。同一作业中的构建脚本、测试、依赖项的生命周期钩子或遭到入侵的 Action 都可以读取这些环境变量。

在其他自动化环境中，仅为需要密钥的那次 Codex 调用设置 `CODEX_API_KEY`，并确保同一进程环境中没有不受信任的代码运行。

如果您需要为某次运行使用不同的 API 密钥，请在命令前直接设置 `CODEX_API_KEY`：

```bash
CODEX_API_KEY=<api-key> codex exec --json "对尚未关闭的缺陷报告进行分类并确定优先级"
```

您可以将 `CODEX_API_KEY` 用于 `codex exec`、`codex review`、TypeScript SDK 和 `codex exec-server --remote`。

**在 CI/CD 中使用由 ChatGPT 管理的身份验证（进阶）**
如果您需要使用 Codex 用户账号代替 API 密钥运行 CI/CD 作业，请阅读本节。例如，企业团队可能需要在受信任的运行器上使用由 ChatGPT 管理的 Codex 访问权限，或者您需要让这些作业适用 ChatGPT/Codex 的速率限制，而不计入 API 密钥用量。

API 密钥更容易配置和轮换，因此是自动化场景的默认选择。仅在明确需要以您的 Codex 账号身份运行时使用此方式。

请像保护密码一样保护 `~/.codex/auth.json`，因为其中包含访问令牌。请勿将其提交到代码仓库、粘贴到工单或分享到聊天中。

请勿在公开或开源的代码仓库中使用此工作流。如果无法在运行器上使用 `codex login`，请从安全存储中取出 `auth.json` 并将其放到运行器上，再在该运行器上运行 Codex，让 Codex 就地刷新文件。请保留更新后的文件，供后续运行使用。

请参阅[在 CI/CD 中维护 Codex 账号的身份验证信息（进阶）](https://learn.chatgpt.com/zh-Hans/docs/auth/ci-cd-auth)。

<a name="section-8"></a>

## 恢复非交互式会话

如果您需要接着上一次运行继续执行任务（例如在两阶段流水线中），请使用 `resume` 子命令：

```bash
codex exec "检查这次更改是否存在竞态条件"
codex exec resume --last "修复你发现的竞态条件"
```

您也可以使用 `codex exec resume <SESSION_ID>` 按 ID 恢复指定会话。
Codex 会沿用该会话的工作目录、工作空间根目录和沙盒权限。如需覆盖工作目录或沙盒设置，请分别将 `-C` 或 `--sandbox` 放在 `resume` 之前。如需在已保存的工作空间根目录列表中添加一个根目录，请将 `--add-dir` 放在 `resume` 之前。

<a name="section-9"></a>

## 必须在 Git 代码仓库中运行

为防止破坏性更改，Codex 要求在 Git 代码仓库中运行命令。如果您确定环境安全，可以使用 `codex exec --skip-git-repo-check` 跳过此检查。

<a name="section-10"></a>

## 常见自动化用法

<a name="section-11"></a>

### 示例：在 GitHub Actions 中自动修复 CI 故障

在 GitHub Actions 工作流中，请使用 [`openai/codex-action`](https://github.com/openai/codex-action)，无需自行安装 Codex 并将 API 密钥传给 shell 步骤。该 Action 会为 OpenAI API 密钥启动安全代理。

您可以让 Codex 在 CI 工作流失败时自动提出修复方案。具体流程如下：

1. 当主 CI 工作流因出错而结束时，触发后续工作流。
2. 仅使用代码仓库的读取权限，检出未通过 CI 的提交。
3. 在运行 Codex 前执行环境准备命令，并确保这些步骤无法访问您的 OpenAI API 密钥。
4. 运行 Codex GitHub Action。
5. 将 Codex 的本地更改保存为补丁制品。
6. 在单独的作业中应用补丁并创建 pull request。

以下示例中的 Codex 作业只有 `contents: read` 权限。Codex 运行结束后，该作业仅将差异保存为制品。`open_pr` 作业拥有代码仓库的写入权限，但无法访问 `OPENAI_API_KEY`。

本示例假设您使用的是 Node.js 项目。请根据您的技术栈调整环境准备和测试命令。

如需更详细的安全检查清单，请参阅 [Codex GitHub Action 安全指南](https://github.com/openai/codex-action/blob/main/docs/security.md)。

```yaml
name: Codex auto-fix on CI failure

on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]

jobs:
  generate_fix:
    if: ${{ github.event.workflow_run.conclusion == 'failure' }}
    runs-on: ubuntu-latest
    permissions:
      contents: read
    outputs:
      has_patch: ${{ steps.diff.outputs.has_patch }}
    steps:
      - uses: actions/checkout@v5
        with:
          ref: ${{ github.event.workflow_run.head_sha }}
          fetch-depth: 0
          persist-credentials: false

      - uses: actions/setup-node@v4
        with:
          node-version: "20"

      - name: Install dependencies
        run: |
          if [ -f package-lock.json ]; then npm ci; fi

      - name: Run Codex
        uses: openai/codex-action@v1
        with:
          openai-api-key: ${{ secrets.OPENAI_API_KEY }}
          prompt: |
            CI 工作流“${{ github.event.workflow_run.name }}”在检查提交 ${{ github.event.workflow_run.head_sha }} 时失败。

            运行 `npm test --silent` 复现故障。找出使测试通过所需的最小改动，只实施这项改动，然后再次运行 `npm test --silent`。

            请勿重构无关文件。

      - name: Create patch artifact
        id: diff
        run: |
          git add -N .
          git diff --binary HEAD > codex.patch
          if [ -s codex.patch ]; then
            echo "has_patch=true" >> "$GITHUB_OUTPUT"
          else
            echo "has_patch=false" >> "$GITHUB_OUTPUT"
          fi

      - name: Upload patch artifact
        if: steps.diff.outputs.has_patch == 'true'
        uses: actions/upload-artifact@v4
        with:
          name: codex-fix-patch
          path: codex.patch
          if-no-files-found: error

  open_pr:
    runs-on: ubuntu-latest
    needs: generate_fix
    if: needs.generate_fix.outputs.has_patch == 'true'
    permissions:
      contents: write
      pull-requests: write
    steps:
      - uses: actions/checkout@v5
        with:
          ref: ${{ github.event.workflow_run.head_sha }}
          fetch-depth: 0

      - uses: actions/download-artifact@v4
        with:
          name: codex-fix-patch

      - name: Apply Codex patch
        run: git apply --index codex.patch

      - name: Open pull request
        env:
          GH_TOKEN: ${{ github.token }}
          FAILED_HEAD_BRANCH: ${{ github.event.workflow_run.head_branch }}
          FAILED_HEAD_SHA: ${{ github.event.workflow_run.head_sha }}
          RUN_ID: ${{ github.event.workflow_run.run_id }}
        run: |
          branch="codex/auto-fix-$RUN_ID"

          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git switch -c "$branch"
          git commit -m "Auto-fix failing CI via Codex"
          git push origin "$branch"

          {
            echo "Codex generated this patch after CI failed for \`$FAILED_HEAD_SHA\`."
            echo
            echo "Review the changes before merging."
          } > pr-body.md

          gh pr create \
            --base "$FAILED_HEAD_BRANCH" \
            --head "$branch" \
            --title "Auto-fix failing CI via Codex" \
            --body-file pr-body.md
```

<a name="section-12"></a>

## stdin 管道的进阶用法

当其他命令为 Codex 生成输入时，请根据指令的来源选择 stdin 的用法。如果您已经知道要给 Codex 什么指令，并希望将管道传入的输出作为上下文，请同时使用提示词参数和 stdin。如果 stdin 中的内容就是完整提示词，请使用 `codex exec -`。

<a name="section-13"></a>

### 同时使用提示词参数和 stdin

如果其他命令已经生成了您希望 Codex 检查的数据，您可以同时使用提示词参数和 stdin。在这种模式下，您自行编写指令，并通过管道将命令输出作为上下文传入。因此，这种用法很适合处理命令输出、日志和生成数据的 CLI 工作流。

```bash
npm test 2>&1 \
  | codex exec "汇总未通过的测试，并提出最有可能解决问题的最小改动" \
  | tee test-summary.md
```

**更多同时使用提示词参数和 stdin 的示例**

<a name="section-14"></a>

### 汇总日志

```bash
tail -n 200 app.log \
  | codex exec "找出最可能的根因，引用最关键的错误信息，并给出接下来的 3 个调试步骤" \
  > log-triage.md
```

<a name="section-15"></a>

### 排查 TLS 或 HTTP 问题

```bash
curl -vv https://api.example.com/health 2>&1 \
  | codex exec "解释 TLS 或 HTTP 故障的原因，并给出最有可能解决问题的修复方案" \
  > tls-debug.md
```

<a name="section-16"></a>

### 编写可直接发到 Slack 的进展说明

```bash
gh run view 123456 --log \
  | codex exec "写一段可直接发到 Slack 的简短说明，介绍这次 CI 故障、可能的原因和下一步行动" \
  | pbcopy
```

<a name="section-17"></a>

### 根据 CI 日志起草 pull request 评论

```bash
gh run view 123456 --log \
  | codex exec "用 5 个要点概述此次故障，供发布到 pull request 的讨论中" \
  | gh pr comment 789 --body-file -
```

<a name="section-18"></a>

### 当 stdin 提供完整提示词时，使用 `codex exec -`

如果您省略提示词参数，Codex 会从 stdin 读取提示词。如果您希望明确指定这一行为，请使用 `codex exec -`。

当其他命令或脚本动态生成完整提示词时，可以用 `-` 指定从 stdin 读取提示词。这适用于以下情况：您将提示词保存在文件中，使用 shell 脚本拼接提示词，或先将实时命令输出与指令合并，再把完整提示词传给 Codex。

```bash
cat prompt.txt | codex exec -
```

```bash
printf "用 3 个要点概括这份错误日志：\n\n%s\n" "$(tail -n 200 app.log)" \
  | codex exec -
```

```bash
generate_prompt.sh | codex exec - --json > result.jsonl
```

---

[全书目录](../CATALOG.md) · [上一章 · Codex MCP 服务移除说明](mcp-server.md) · [下一章 · Codex GitHub Action](github-action.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/non-interactive-mode)
