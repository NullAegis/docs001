# 用 AGENTS.md 编写项目指令

[全书目录](../../CATALOG.md) · [上一章 · 电脑使用历史](../customization/computer-history.md) · [下一章 · 规则](rules.md)

<details>
<summary>本章目录</summary>

- [Codex 如何查找指令](#section-1)
- [创建全局指令](#section-2)
- [分层设置项目指令](#section-3)
- [添加代码审查规则](#section-4)
- [自定义备用文件名](#section-5)
- [验证配置](#section-6)
- [排查指令查找问题](#section-7)
- [后续步骤](#section-8)

</details>

Codex 在开始工作前会读取 `AGENTS.md` 文件。您可以先设定全局指令，再按项目覆盖其中的规则。这样，无论打开哪个代码仓库，Codex 都会按约定开始每项任务。

<a name="section-1"></a>

## Codex 如何查找指令

Codex 会在启动时构建指令链，每次运行构建一次。在文本用户界面（TUI）中，这通常意味着每次启动会话时构建一次。Codex 按以下顺序查找并合并指令：

1. **全局范围：** Codex 主目录默认为 `~/.codex`，也可以通过 `CODEX_HOME` 指定。如果该目录中存在 `AGENTS.override.md`，Codex 就会读取该文件，否则会读取 `AGENTS.md`。在这一层，Codex 只使用找到的第一个非空文件。
2. **项目范围：** Codex 从项目根目录（通常是 Git 根目录）开始，沿路径逐级查找到当前工作目录。如果找不到项目根目录，Codex 只检查当前目录。对于沿途的每个目录，Codex 先查找 `AGENTS.override.md`，再查找 `AGENTS.md`，最后查找 `project_doc_fallback_filenames` 中列出的备用文件名。每个目录最多选用一个文件。
3. **合并顺序：** Codex 从根目录开始，逐级拼接文件内容，并用空行分隔。越靠近当前目录的文件，在合并后的提示词中位置越靠后，因此其中的指令会覆盖之前的指令。

Codex 会跳过空文件。当合并后的内容大小达到 `project_doc_max_bytes` 设置的上限（默认为 32 KiB）时，Codex 就会停止添加文件。有关这些配置项的详细信息，请参阅[项目指令的查找方式](../config-file/config-advanced.md#project-instructions-discovery)。达到上限时，您可以提高上限，也可以将指令拆分到不同层级的子目录中。

<a name="section-2"></a>

## 创建全局指令

在 Codex 主目录中设置长期生效的默认指令，让每个代码仓库都能继承您的工作约定。

1. 确保该目录存在：

```bash
   mkdir -p ~/.codex
```

2. 创建 `~/.codex/AGENTS.md`，写入您希望在各个项目中复用的工作约定：

```md
   # ~/.codex/AGENTS.md

   ## Working agreements

   - Always run `npm test` after modifying JavaScript files.
   - Prefer `pnpm` when installing dependencies.
   - Ask for confirmation before adding new production dependencies.
```

3. 在任意目录运行 Codex，确认它已加载该文件：

```bash
   codex --ask-for-approval never "Summarize the current instructions."
```

   预期结果：Codex 会先引用 `~/.codex/AGENTS.md` 中的约定，再提出工作建议。

如果您需要临时覆盖全局指令，又想保留原文件，可以使用 `~/.codex/AGENTS.override.md`。移除这个覆盖文件即可恢复通用指令。

<a name="section-3"></a>

## 分层设置项目指令

通过代码仓库级的指令文件，Codex 可以在继承全局默认指令的同时遵循项目规范。

1. 在代码仓库根目录中添加 `AGENTS.md`，写入项目的基本要求：

```md
   # AGENTS.md

   ## Repository expectations

   - Run `npm run lint` before opening a pull request.
   - Document public utilities in `docs/` when you change behavior.
```

2. 如果某个团队需要不同的规则，可以在相应的子目录中添加覆盖文件。例如，在 `services/payments/` 中创建 `AGENTS.override.md`：

```md
   # services/payments/AGENTS.override.md

   ## Payments service rules

   - Use `make test-payments` instead of `npm test`.
   - Never rotate API keys without notifying the security channel.
```

3. 以支付服务目录为工作目录启动 Codex：

```bash
   codex --cd services/payments --ask-for-approval never "List the instruction sources you loaded."
```

   预期结果：Codex 先列出全局文件，然后列出代码仓库根目录中的 `AGENTS.md`，最后列出支付服务的覆盖文件。

Codex 查找到当前目录就会停止，因此请将覆盖文件放在尽可能靠近相关代码的目录中。

添加全局文件和支付服务专用的覆盖文件后，示例代码仓库的结构如下：

```text
AGENTS.md  # 代码仓库规范
services/
    payments/
        AGENTS.md  # 同一目录中存在覆盖文件，因此 Codex 会忽略此文件
        AGENTS.override.md  # 支付服务规则
        README.md
    search/
        AGENTS.md
        …
```

<a name="section-4"></a>

## 添加代码审查规则

要自定义 [Codex 在 GitHub 上的代码审查](../third-party/github.md#customize-what-codex-reviews)，请将 `## Code Review Rules` 一节添加到离这些规则所适用的代码最近的 `AGENTS.md` 文件中。将适用于整个代码仓库的检查规则写在根目录的文件中，将特定服务的检查规则写在相应子目录的文件中。

```md
## Code Review Rules

### Experiment cohorts

- Do not filter treatment comparisons on post-exposure behavior, including conversion or retention.
  Safe path: build cohorts from assignment or exposure; report conversion as an outcome.
```

规则应简明扼要，说明哪些行为需要标记，以及有哪些安全做法或例外情况。格式和 lint 检查交由 CI 执行。有关设置和编写规则的说明，请参阅[自定义 Codex 的审查内容](../third-party/github.md#customize-what-codex-reviews)。

<a name="section-5"></a>

## 自定义备用文件名

如果您的代码仓库已经使用其他文件名（例如 `TEAM_GUIDE.md`），请将其加入备用文件名列表，以便 Codex 将该文件识别为指令文件。

1. 编辑 Codex 配置：

```toml
   # ~/.codex/config.toml
   project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
   project_doc_max_bytes = 65536
```

2. 重启 Codex 或运行一条新命令，以加载更新后的配置。

现在，Codex 会在每个目录中依次查找 `AGENTS.override.md`、`AGENTS.md`、`TEAM_GUIDE.md` 和 `.agents.md`。查找指令时，Codex 会忽略列表以外的文件名。提高字节数上限后，Codex 可以在截断前合并更多指令。

配置好备用文件名列表后，Codex 会将对应的文件用作指令文件：

```text
TEAM_GUIDE.md  # 通过备用文件名列表找到的指令文件
.agents.md  # 根目录中的备用文件
support/
    AGENTS.override.md  # 覆盖备用文件中的指令
    playbooks/
        …
```

如果您需要使用另一套配置，例如为特定项目的自动化用户指定专用配置，请设置 `CODEX_HOME` 环境变量：

```bash
CODEX_HOME=$(pwd)/.codex codex exec "List active instruction sources"
```

预期结果：输出会列出文件，路径以自定义的 `.codex` 目录为基准。

<a name="section-6"></a>

## 验证配置

- 在代码仓库根目录中运行 `codex --ask-for-approval never "Summarize the current instructions."`。Codex 应按优先顺序复述全局文件和项目文件中的指令。
- 运行 `codex --cd subdir --ask-for-approval never "Show which instruction files are active."`，确认子目录中的覆盖指令已取代适用范围更广的规则。
- 要核查 Codex 加载了哪些指令文件，请运行 `codex -c log_dir=./.codex-log` 启用纯文本 TUI 日志，然后查看 `./.codex-log/codex-tui.log`。如果您已启用会话日志，也可以查看最新的 `session-*.jsonl` 文件。
- 如果指令看起来还是旧版本，请在目标目录中重启 Codex。Codex 每次运行时都会重新构建指令链，在 TUI 中则会在每次会话开始时重新构建，因此无需手动清除缓存。

<a name="section-7"></a>

## 排查指令查找问题

- **未加载任何指令：** 确认您位于目标代码仓库中，并检查 `codex status` 显示的工作空间根目录是否符合预期。确保指令文件包含内容，Codex 会忽略空文件。
- **加载了错误的指令：** 检查上级目录或 Codex 主目录中是否存在 `AGENTS.override.md`。重命名或移除该覆盖文件，即可恢复使用常规指令文件。
- **Codex 忽略了备用文件名：** 确认您已在 `project_doc_fallback_filenames` 中列出这些文件名，且拼写无误，然后重启 Codex 使更新后的配置生效。
- **指令被截断：** 提高 `project_doc_max_bytes` 的值，或拆分较大的文件并将其放在不同层级的子目录中，以保留完整的关键指令。
- **使用了错误的配置：** 在启动 Codex 之前运行 `echo $CODEX_HOME`。如果您编辑的是默认主目录中的文件，而该变量指向其他目录，Codex 就会从那个目录读取全局指令。

<a name="section-8"></a>

## 后续步骤

- 访问 [AGENTS.md](https://agents.md) 官方网站，了解更多信息。
- 阅读[为 Codex 编写提示词](../prompting.md)，了解如何在对话中配合使用长期生效的指令。

---

[全书目录](../../CATALOG.md) · [上一章 · 电脑使用历史](../customization/computer-history.md) · [下一章 · 规则](rules.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/agents-md)
