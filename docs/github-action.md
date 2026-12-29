# Codex GitHub Action

[全书目录](../CATALOG.md) · [上一章 · 非交互模式](non-interactive-mode.md) · [下一章 · Codex SDK](codex-sdk.md)

<details>
<summary>本章目录</summary>

- [前置条件](#section-1)
- [工作流示例](#section-2)
- [配置 `codex exec`](#section-3)
- [管理权限](#section-4)
- [获取输出](#section-5)
- [安全检查清单](#section-6)
- [故障排查](#section-7)

</details>

使用 Codex GitHub Action（`openai/codex-action@v1`），您可以通过 GitHub Actions 工作流在 CI/CD 作业中运行 Codex、应用补丁或发布审查意见。
此操作会安装 Codex CLI，在您提供 API 密钥时启动 Responses API 代理，并按您指定的权限运行 `codex exec`。

您可以在以下场景中使用此操作：

- 让 Codex 自动为 pull requests 或版本发布提供反馈，无需自行管理 CLI。
- 在 CI 流水线中使用 Codex 执行质量检查，仅在检查通过后才允许变更进入下一阶段。
- 通过工作流文件重复执行 Codex 任务，例如代码审查、发布准备和迁移。

有关 CI 示例，请参阅[非交互模式](non-interactive-mode.md)。您也可以在 [openai/codex-action 代码仓库](https://github.com/openai/codex-action)中查看源码。

<a name="section-1"></a>

## 前置条件

- 将您的 OpenAI 密钥保存为 GitHub 机密（例如 `OPENAI_API_KEY`），并在工作流中引用它。
- 在 Linux 或 macOS 运行器上运行作业。如果使用 Windows，请设置 `safety-strategy: unsafe`。
- 在调用此操作前检出代码，以便 Codex 读取代码仓库的内容。
- 确定要使用的提示词。您可以通过 `prompt` 直接提供提示词文本，也可以使用 `prompt-file` 指定已提交到代码仓库的文件。

<a name="section-2"></a>

## 工作流示例

以下示例工作流会审查新建的 pull requests，获取 Codex 的回复，并将其作为评论发布到相应的 PR。

```yaml
name: Codex pull request review
on:
  pull_request:
    types: [opened, synchronize, reopened]

jobs:
  codex:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    outputs:
      final_message: ${{ steps.run_codex.outputs.final-message }}
    steps:
      - uses: actions/checkout@v5
        with:
          ref: refs/pull/${{ github.event.pull_request.number }}/merge
          fetch-depth: 0
          persist-credentials: false

      - name: Run Codex
        id: run_codex
        uses: openai/codex-action@v1
        with:
          openai-api-key: ${{ secrets.OPENAI_API_KEY }}
          prompt-file: .github/codex/prompts/review.md
          output-file: codex-output.md

  post_feedback:
    runs-on: ubuntu-latest
    needs: codex
    if: needs.codex.outputs.final_message != ''
    permissions:
      issues: write
      pull-requests: write
    steps:
      - name: Post Codex feedback
        uses: actions/github-script@v7
        with:
          github-token: ${{ github.token }}
          script: |
            await github.rest.issues.createComment({
              owner: context.repo.owner,
              repo: context.repo.repo,
              issue_number: context.payload.pull_request.number,
              body: process.env.CODEX_FINAL_MESSAGE,
            });
        env:
          CODEX_FINAL_MESSAGE: ${{ needs.codex.outputs.final_message }}
```

将 `.github/codex/prompts/review.md` 替换为您自己的提示词文件路径，或通过 `prompt` 输入项直接提供提示词文本。该示例还会将 Codex 的最终消息写入 `codex-output.md`，以便后续查看或作为构件上传。

<a name="section-3"></a>

## 配置 `codex exec`

您可以设置与 `codex exec` 选项对应的操作输入项，调整 Codex 的运行方式：

- `prompt` 或 `prompt-file`（二选一）：直接提供任务说明，或指定代码仓库中包含任务说明的 Markdown 文件或文本文件的路径。您可以将提示词存放在 `.github/codex/prompts/` 中。
- `codex-args`：附加 CLI 参数。您可以提供 JSON 数组（例如 `["--ephemeral"]`）或 shell 字符串（例如 `--profile ci`），以配置会话、配置方案或 MCP 设置。
- `model` 和 `effort`：选择所需的 Codex 智能体配置。留空即可使用默认设置。
- `sandbox`：根据 Codex 运行任务所需的权限选择沙盒模式（`workspace-write`、`read-only` 或 `danger-full-access`）。
- `output-file`：将 Codex 的最终消息保存到磁盘，以便后续步骤上传文件或比较差异。
- `codex-version`：固定使用某个 CLI 版本。留空即可使用最新发布的版本。
- `codex-home`：如果您希望在多个步骤中复用配置文件或 MCP 配置，请指定共享的 Codex 主目录。

<a name="section-4"></a>

## 管理权限

在 GitHub 托管的运行器上，Codex 默认拥有广泛的访问权限。您可以通过以下输入项限制访问范围：

- `safety-strategy`（默认为 `drop-sudo`）会在运行 Codex 前移除 `sudo`。此更改在当前作业中不可撤销，可保护内存中的机密。在 Windows 上，您必须设置 `safety-strategy: unsafe`。
- `unprivileged-user`：将 `safety-strategy: unprivileged-user` 与 `codex-user` 搭配使用，以指定账户的身份运行 Codex。请确保该用户可以读写检出的代码仓库文件（有关如何调整文件所有权，请参阅 [`unprivileged-user` 示例](https://github.com/openai/codex-action/blob/main/examples/unprivileged-user.yml)）。
- `read-only` 会阻止 Codex 更改文件或访问网络，但 Codex 仍以提升的权限运行。请勿仅依赖 `read-only` 来保护机密。
- `sandbox` 限制 Codex 自身对文件系统和网络的访问。请选择能完成任务的最严格选项。
- `allow-users` 和 `allow-bots` 限制哪些账户可以触发工作流。默认只有具备写入权限的用户才能运行此操作。如需允许其他受信任的账户运行，请明确列出这些账户。留空即可使用默认设置。

<a name="section-5"></a>

## 获取输出

此操作通过 `final-message` 输出项返回 Codex 的最后一条消息。您可以将其映射到作业输出（如上例所示），也可以在后续步骤中直接处理。如果您希望从运行器收集完整的交互记录，请将 `output-file` 与构件上传功能配合使用。如果您需要结构化数据，请将 `--output-schema` 作为参数传给 `codex-args`，以确保输出符合指定的 JSON 结构。

<a name="section-6"></a>

## 安全检查清单

- 限制可启动工作流的人员范围。优先使用受信任的事件或要求明确审批，避免让任何人都能针对您的代码仓库运行 Codex。
- 对来自 pull requests、提交消息或议题正文的提示词输入进行过滤，以避免提示词注入。在将这些内容提供给 Codex 之前，请检查其中的 HTML 注释或隐藏文本。
- 为保护您的 `OPENAI_API_KEY`，请将 `safety-strategy` 保持为 `drop-sudo`，或改用非特权用户运行 Codex。在多租户运行器上，切勿让此操作处于 `unsafe` 模式。
- 将运行 Codex 的步骤放在作业末尾，以免后续步骤继承意外的状态变更。
- 如果您怀疑代理日志或操作输出泄露了机密信息，请立即轮换密钥。

<a name="section-7"></a>

## 故障排查

- **同时设置了 prompt 和 prompt-file**：移除其中一个输入项，只保留一个提示词来源。
- **responses-api-proxy 未写入服务器信息**：确认已提供有效的 API 密钥。代理仅在您提供 `openai-api-key` 时才会启动。
- **预期已移除 `sudo`，但 `sudo` 仍能成功执行**：确认之前的步骤均未恢复 `sudo`，并检查运行器的操作系统是否为 Linux 或 macOS。在新作业中重新运行。
- **使用 `drop-sudo` 后出现权限错误**：在此操作运行前授予写入权限，例如运行 `chmod -R g+rwX "$GITHUB_WORKSPACE"`，或采用 unprivileged-user 配置方式。
- **未经授权的触发请求被拦截**：如果除了默认允许的具有写入权限的协作者外，还需要允许服务账户触发工作流，请调整 `allow-users` 或 `allow-bots` 输入项。

---

[全书目录](../CATALOG.md) · [上一章 · 非交互模式](non-interactive-mode.md) · [下一章 · Codex SDK](codex-sdk.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/github-action)
