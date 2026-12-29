# 规则

[全书目录](../../CATALOG.md) · [上一章 · 用 AGENTS.md 编写项目指令](agents-md.md) · [下一章 · 子智能体](subagents.md)

<details>
<summary>本章目录</summary>

- [创建规则文件](#section-1)
- [了解规则字段](#section-2)
- [Shell 包装器和复合命令](#section-3)
- [测试规则文件](#section-6)
- [了解规则语言](#section-7)

</details>

使用规则控制 Codex 可以在沙盒外运行哪些命令。

规则是一项实验性功能，后续可能会有变动。

<a name="section-1"></a>

## 创建规则文件

如果您通过工作云端访问本地计算机，请在智能体安全设置中使用 TOML 字段 `rules` 配置受支持的托管命令规则。这些规则适用于本地执行器。工作云端容器使用现有的工作云端策略。

以下关于本地 `.rules` 文件的说明适用于 Codex。请勿假定通过工作云端访问本地计算机时，工作云端会读取本地规则文件。有关“工作”模式的托管配置要求，请参阅[托管配置](../enterprise/managed-configuration.md)和[配置参考](../config-file/config-reference.md)。

1. 创建一个 `.rules` 文件，将其放在与已启用的配置层同级的 `rules/` 文件夹中（例如 `~/.codex/rules/default.rules`）。
2. 添加一条规则。以下示例会在允许 `gh pr view` 在沙盒外运行之前请求审批。

```python snippet=configuration reason="Starlark policy configuration interpreted by Codex"
   # Prompt before running commands with the prefix `gh pr view` outside the sandbox.
   prefix_rule(
       # The prefix to match.
       pattern = ["gh", "pr", "view"],

       # The action to take when Codex requests to run a matching command.
       decision = "prompt",

       # Optional rationale for why this rule exists.
       justification = "Viewing PRs is allowed with approval",

       # `match` and `not_match` are optional "inline unit tests" where you can
       # provide examples of commands that should (or should not) match this rule.
       match = [
           "gh pr view 7888",
           "gh pr view --repo openai/codex",
           "gh pr view 7888 --json title,body,comments",
       ],
       not_match = [
           # Does not match because the `pattern` must be an exact prefix.
           "gh pr --repo openai/codex view 7888",
       ],
   )
```

3. 重启 Codex。

Codex 启动时会扫描每个已启用配置层下的 `rules/` 目录，包括[团队配置](../enterprise/admin-setup.md#step-4-standardize-local-configuration-with-team-config)中的规则目录，以及用户配置层中的 `~/.codex/rules/`。对于 `<repo>/.codex/rules/` 下的项目本地规则，Codex 仅在项目的 `.codex/` 配置层受信任时才会加载。

当您在文本用户界面（TUI）中将命令添加到允许列表时，Codex 会将规则写入用户配置层的 `~/.codex/rules/default.rules` 文件，以便今后运行该命令时跳过审批提示。

启用智能审批（默认设置）后，Codex 在请求提升权限时可能会向您建议一条 `prefix_rule`。请在接受之前仔细检查建议的前缀。

管理员也可以通过 `prefix_rule` 条目强制实施限制。相关条目在 [`requirements.toml`](../enterprise/managed-configuration.md#admin-enforced-requirements-requirementstoml) 中配置。

<a name="section-2"></a>

## 了解规则字段

`prefix_rule()` 支持以下字段：

- `pattern` **（必填）**：非空列表，用于定义要匹配的命令前缀。每个元素可以是以下两种形式之一：
  - 字符串字面量（例如 `"pr"`）。
  - 一组可选的字面量（例如 `["view", "list"]`），该位置的参数只要匹配其中一个值即可。
- `decision` **（默认为 `"allow"`）**：规则匹配时采取的操作。如果命令匹配多条规则，Codex 会采用限制最严格的决定（`forbidden` > `prompt` > `allow`）。
  - `allow`：在沙盒外运行命令，无需请求审批。
  - `prompt`：每次调用匹配的命令前都请求审批。
  - `forbidden`：直接阻止请求，无需请求审批。
- `justification` **（可选）**：用易于理解的文字说明设置该规则的原因，内容不能为空。Codex 可能会在审批提示或拒绝消息中显示这段说明。使用 `forbidden` 时，可酌情在说明中给出建议的替代方案（例如 `"Use \`rg\` instead of \`grep\`."`）。
- `match` 和 `not_match` **（默认为 `[]`）**：供 Codex 在加载规则时验证的命令示例。您可以用这些示例在规则生效前发现错误。

Codex 在判断是否运行某条命令时，会将该命令的参数列表与 `pattern` 进行比较。在内部，Codex 将命令视为参数列表，类似于 `execvp(3)` 接收的参数列表。

<a name="section-3"></a>

## Shell 包装器和复合命令

有些工具会将多条 shell 命令封装为一次调用，例如：

```text
["bash", "-lc", "git add . && rm -rf /"]
```

这类命令可能将多个操作隐藏在一个字符串中，因此 Codex 会对 `bash -lc`、`bash -c` 以及 `zsh` 和 `sh` 中的等效形式进行特殊处理。

<a name="section-4"></a>

### Codex 可以安全拆分脚本的情况

如果 shell 脚本由依次连接的命令组成，且满足以下两个条件：

- 命令中只有普通词项（不涉及变量展开，也不包含 `VAR=...`、`$FOO`、`*` 等）
- 命令之间仅使用安全的运算符（`&&`、`||`、`;` 或 `|`）连接

Codex 就会使用 tree-sitter 解析脚本，并在应用规则之前将其拆分为单独的命令。

上面的脚本会被视为两条独立的命令：

- `["git", "add", "."]`
- `["rm", "-rf", "/"]`

然后，Codex 会根据您的规则逐条评估命令，并采用限制最严格的结果。

即使您允许 `pattern=["git", "add"]` 匹配的命令，Codex 也不会自动允许 `git add . && rm -rf /`，因为它会单独评估 `rm -rf /`。

这样可以防止危险命令夹在安全命令中绕过规则检查。

<a name="section-5"></a>

### Codex 不会拆分脚本的情况

如果脚本使用了更复杂的 shell 功能，例如：

- 重定向（`>`、`>>`、`<`）
- 替换（`$(...)`、`...`）
- 环境变量（`FOO=bar`）
- 通配符模式（`*`、`?`）
- 控制流（`if`、`for`、与赋值结合使用的 `&&` 等）

Codex 就不会尝试解释或拆分脚本。

在这些情况下，Codex 会将整个调用视为：

```text
["bash", "-lc", "<full script>"]
```

并将您的规则应用于这**一次**调用。

采用这种处理方式，Codex 可以在能够安全拆分脚本时逐条检查命令，而在无法安全拆分时采取保守的处理方式。

<a name="section-6"></a>

## 测试规则文件

使用 `codex execpolicy check` 测试规则对某条命令的处理结果：

```shell
codex execpolicy check --pretty \
  --rules ~/.codex/rules/default.rules \
  -- gh pr view 7888 --json title,body,comments
```

该命令以 JSON 格式输出限制最严格的决定和所有匹配的规则，并列出这些规则中设置的 `justification` 值。您可以多次指定 `--rules` 来组合多个规则文件，并添加 `--pretty` 来格式化输出。

<a name="section-7"></a>

## 了解规则语言

`.rules` 文件格式使用 `Starlark`（请参阅[语言规范](https://github.com/bazelbuild/starlark/blob/master/spec.md)）。它的语法与 Python 类似，设计上支持安全执行。规则引擎可以执行规则而不会产生访问文件系统之类的副作用。

---

[全书目录](../../CATALOG.md) · [上一章 · 用 AGENTS.md 编写项目指令](agents-md.md) · [下一章 · 子智能体](subagents.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/rules)
