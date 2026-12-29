# Hooks 钩子

[全书目录](../CATALOG.md) · [上一章 · MCP 协议](extend/mcp.md) · [下一章 · WebMCP 站点工具](webmcp.md)

<details>
<summary>本章目录</summary>

- [Codex 在哪里查找钩子](#section-1)
- [审查并信任钩子](#section-2)
- [配置结构](#section-3)
- [MCP 工具钩子](#section-4)
- [关闭钩子](#section-8)
- [来自 `requirements.toml` 的托管钩子](#section-9)
- [插件随附的钩子](#section-12)
- [匹配器模式](#section-13)
- [通用输入字段](#section-15)
- [通用输出字段](#section-16)
- [在后台运行钩子](#section-18)
- [钩子](#section-22)
- [模式](#section-37)

</details>

钩子是 Codex 的扩展框架。通过钩子，您可以在智能体的运行循环中执行脚本或调用 MCP 工具，例如：

- 将聊天内容发送到自定义日志或分析引擎
- 扫描团队成员的提示词，拦截误粘贴了 API 密钥的提示词
- 总结聊天内容，自动创建持久记忆
- 在一轮聊天停止时运行自定义校验，确保符合规范
- 根据当前所在目录定制提示词

钩子的运行规则如下：

- 来自不同文件的钩子只要匹配，都会运行。
- 同一事件匹配多个命令钩子时，这些钩子会并发启动，因此一个钩子无法阻止其他匹配的钩子启动。
- 非托管钩子必须经过审查并被设为受信任后才能运行。

钩子可以在对话的不同阶段运行：

| 时机 | 钩子 |
| --- | --- |
| 在一轮对话期间 | `PreToolUse`、`PermissionRequest`、`PostToolUse`、`PreCompact`、`PostCompact`、`UserPromptSubmit`、`SubagentStop`、`Stop` |
| 每次尝试向模型发出请求时 | `PreModelRequest`、`PostModelRequest` |
| 当您中断正在进行的轮次时 | `Interrupt`（不针对子智能体运行） |
| 当会话或子智能体启动时 | `SessionStart`、`SubagentStart` |
| 当主线程结束时 | `SessionEnd`（不针对子智能体运行） |

<a name="section-1"></a>

## Codex 在哪里查找钩子

本地运行的 Codex 会在下列位置查找 `hooks.json`。在每个目录中，您也可以在 `config.toml` 的 `[hooks]` 下以内联方式声明钩子。

| 作用范围 | `hooks.json` 的位置 |
| --- | --- |
| 系统（macOS 和 Linux） | `/etc/codex/hooks.json` |
| 系统（Windows） | `%ProgramData%\OpenAI\Codex\hooks.json` |
| 用户 | `$CODEX_HOME/hooks.json` |
| 受信任的项目 | `.codex/hooks.json` |

如果未设置 `CODEX_HOME`，macOS 和 Linux 上的用户钩子文件为 `~/.codex/hooks.json`，Windows 上则为 `%USERPROFILE%\.codex\hooks.json`。

即使同一目录中没有 `config.toml`，且 `requirements.toml` 中也没有引用，Codex 仍能发现独立的 `hooks.json`。如果移动或删除系统级文件，Codex 会在下次加载钩子时跳过该来源。可以通过文件和目录权限控制谁能编辑或移动该文件。管理员也可以直接在 [`requirements.toml`](hooks.md#managed-hooks-in-local-codex) 中声明钩子。

Codex 会检查从项目根目录到当前工作目录沿途的 `.codex` 目录，只从受信任的项目配置层加载钩子。在链接的 Git 工作树中，项目配置层可以从主工作树中的对应目录读取钩子。在不受信任的项目中，用户钩子和系统钩子仍可加载。

已启用的插件也可以通过插件清单提供[随附的钩子](hooks.md#section-12)，默认使用插件根目录下的 `hooks/hooks.json`。有关插件打包规则，请参阅[构建插件](https://developers.openai.com/zh-Hans/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks)。

Codex 会汇集各个来源中匹配的钩子。如果两个文件为同一事件注册了相同的命令，该事件发生时，Codex 可能会运行该命令两次。如果同一配置层同时在 `hooks.json` 和 `config.toml` 中声明了钩子，Codex 会加载两者，并在启动时发出警告。建议每个配置层只使用一种格式。

<a name="section-2"></a>

## 审查并信任钩子

Codex 会先列出已配置的钩子，再确定哪些可以运行。对于非托管钩子，Codex 要求您先审查其具体定义并将其设为受信任。Codex 根据钩子当前的哈希值记录信任状态，因此新增或修改过的钩子都会标记为待审查，并在获得信任前跳过。

在 CLI 中使用 `/hooks` 可以查看钩子来源、审查新增或修改过的钩子、将钩子设为受信任，或单独禁用某个非托管钩子。如果启动时有钩子待审查，Codex 会显示警告，提示您打开 `/hooks`。

来自系统、MDM、云端或 `requirements.toml` 的托管钩子会标记为托管，并根据策略被设为受信任。用户无法在钩子浏览界面中禁用它们。

如果一次性自动化任务已在 Codex 外部审查钩子来源，您可以传入 `--dangerously-bypass-hook-trust`，这样本次调用就能运行已启用的钩子，无需事先保存钩子的信任记录。

<a name="section-3"></a>

## 配置结构

钩子配置分为三个层级：

- 钩子事件，例如 `PreToolUse`、`PostToolUse`、`PreCompact`、`SubagentStart` 或 `Stop`
- 匹配器组，用于确定该事件在什么条件下匹配
- 一个或多个钩子处理程序，在满足匹配器组的条件时运行

```json
{
  "description": "Optional lifecycle hooks for this workspace.",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/session_start.py",
            "statusMessage": "Loading session notes",
            "additionalContextLimit": 5000
          }
        ]
      }
    ],
    "SessionEnd": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/session_end.py",
            "timeout": 3
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py\"",
            "statusMessage": "Checking Bash command"
          }
        ]
      }
    ],
    "PermissionRequest": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/permission_request.py\"",
            "statusMessage": "Checking approval request"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/post_tool_use_review.py\"",
            "statusMessage": "Reviewing Bash output"
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/user_prompt_submit_data_flywheel.py\""
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/stop_continue.py\"",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

配置说明：

- `description` 是 `hooks.json` 文件中可选的顶层元数据，不影响哪些钩子会运行。
- `timeout` 的单位为秒。
- 如果省略 `timeout`，大多数钩子的默认超时时间为 `600` 秒。
  - `SessionEnd` 和 `Interrupt` 的默认超时时间为 `1` 秒，最长支持 `3` 秒。
- `statusMessage` 为可选字段。
- `additionalContextLimit` 限制命令钩子可以通过 `additionalContext` 向模型发送的内容量。超过该限制时，Codex 会将全文保存到磁盘，并向模型发送较短的预览。请参阅[处理过长的钩子输出](hooks.md#large-hook-output)。
- `commandWindows` 为可选字段，用于仅在 Windows 上替换要执行的命令。在 TOML 中可以使用 `command_windows` 或 `commandWindows`。
- 将 `async` 设为 `true` 即可[在后台运行命令钩子](hooks.md#run-hooks-in-the-background)。
- 支持 `command` 和 `mcp_tool` 处理程序。Codex 会解析 `prompt` 和 `agent` 处理程序，但会跳过执行。
- 命令使用会话的 `cwd` 作为工作目录。
- 对于代码仓库本地的钩子，建议从 Git 根目录解析路径，避免使用 `.codex/hooks/...` 之类的相对路径。Codex 可能从子目录启动，而从 Git 根目录解析路径可以确保始终找到同一位置的钩子。

在 `config.toml` 中，等效的内联 TOML 写法如下：

```toml
[[hooks.SessionStart]]
matcher = "^compact$"

[[hooks.SessionStart.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/session_start.py"'
additionalContextLimit = 5000

[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py"'
timeout = 30
statusMessage = "Checking Bash command"

[[hooks.PostToolUse]]
matcher = "^Bash$"

[[hooks.PostToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/post_tool_use_review.py"'
timeout = 30
statusMessage = "Reviewing Bash output"
```

<a name="section-4"></a>

## MCP 工具钩子

MCP 工具钩子可以在生命周期事件发生时调用已连接的 MCP 服务器上的工具。它将结构化参数直接发送给工具，采用与命令钩子相同的信任审查流程和输出约定。

<a name="section-5"></a>

### 配置 MCP 工具钩子

以下钩子会在 Codex 写入或编辑文件后，请求 `scanner` MCP 服务器扫描每个补丁：

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "mcp_tool",
            "server": "scanner",
            "tool": "scan_patch",
            "input": { "patch": "${tool_input.command}" },
            "timeout": 30,
            "statusMessage": "Scanning edited files"
          }
        ]
      }
    ]
  }
}
```

| 字段 | 含义 |
| --- | --- |
| `type` | 必须为 `mcp_tool`。 |
| `server` | 必填，已连接的 MCP 服务器名称。 |
| `tool` | 必填，该服务器提供的工具名称。 |
| `input` | 可选，包含参数模板的 JSON 对象。默认为 `{}`。 |
| `timeout` | 可选，实际执行的超时时间，以秒为单位。默认为 `600`。 |
| `statusMessage` | 可选，钩子运行时显示的消息。 |

<a name="section-6"></a>

### 从钩子事件展开参数

使用 `${field.nested}` 可以按点分隔的路径读取钩子事件中的字段。如果整个值都是一个占位符，展开后会保留原值的 JSON 类型。如果占位符只是字符串的一部分，则会展开为文本。Codex 会递归展开对象和数组。

对于包含 `{"tool_input":{"file_path":"src/main.rs","count":3}}` 的事件，使用以下参数模板：

```json
{
  "path": "${tool_input.file_path}",
  "count": "${tool_input.count}",
  "message": "Scanning ${tool_input.file_path}"
}
```

展开结果如下：

```json
{
  "path": "src/main.rs",
  "count": 3,
  "message": "Scanning src/main.rs"
}
```

<a name="section-7"></a>

### 执行与生命周期

- 钩子使用已有的 MCP 连接，不会启动或重新连接服务器。
- 如果工具返回阻止操作的决定，钩子可以阻止该操作。发生错误、找不到服务器或工具不可用时，操作不会被阻止。
- MCP 工具钩子同步运行。它们不会请求工具审批，也不会触发其他钩子。
- 钩子与服务器各自的超时时间以较短者为准。等待 MCP 信息征询请求得到响应的时间不计入超时时间。
- `SessionStart` 钩子可能会在 MCP 服务器就绪之前运行。这种情况下，钩子不会阻止会话启动。
- `SessionEnd` 不支持 MCP 工具钩子。

<a name="section-8"></a>

## 关闭钩子

钩子默认启用。要关闭钩子，请在 `config.toml` 中设置：

```toml
[features]
hooks = false
```

请使用 `hooks` 作为功能键。`codex_hooks` 是已弃用的别名，但仍然有效。管理员也可以采用相同方式，在 `requirements.toml` 中设置 `[features].hooks = false` 来强制关闭钩子。

<a name="section-9"></a>

## 来自 `requirements.toml` 的托管钩子

请根据负责任务编排的环境选择钩子。

<a name="section-10"></a>

### 云端编排中的钩子

在已启用托管策略和远程钩子的工作空间中，具有本地计算机访问权限的云端 Work 模式以及 dot 都可以在受支持的任务事件和工具事件发生时调用 MCP 服务。这些调用使用工作空间管理员在[智能体安全](enterprise/agent-security.md#hooks-in-local-computer-access-with-work-cloud)中配置的 `mcp_tool` 处理程序。没有本地计算机访问权限的云端 Work 模式和个人账户不会使用这些企业钩子。

云端编排仅支持全局 MCP 钩子，即使工具在已连接的计算机上运行也是如此。云端编排不支持命令、提示词或智能体处理程序，也不支持来自本地配置、插件或本地目录的钩子、限定于特定环境的钩子以及 `SessionEnd` MCP 钩子。如果编排和执行都在本地进行，仅在本地运行的 Work 模式线程和 Codex 线程仍支持原有的钩子。

受支持的钩子可以通过明确返回拒绝决定来阻止操作。如果 `PreToolUse` 出错、超时或返回的响应格式有误，工具仍有可能运行。MCP 钩子只能提供部分审计记录。有关上线检查和审计覆盖范围，请参阅[检查钩子和网络兼容性](enterprise/cloud-local-access.md#check-hooks-and-network-compatibility)。

<a name="section-11"></a>

### 本地 Codex 中的托管钩子

在 `requirements.toml` 的 `[hooks]` 下定义本地 Codex 钩子。若要对已在本地禁用钩子的用户也强制启用托管钩子，请将 `[features].hooks = true` 固定在 `requirements.toml` 中，与 `[hooks]` 一同配置。若要忽略用户、项目、会话和插件钩子，同时允许管理员管理的钩子，请设置 `allow_managed_hooks_only = true`。

```toml
allow_managed_hooks_only = true

[features]
hooks = true

[hooks]
managed_dir = "/enterprise/hooks"
windows_managed_dir = 'C:\enterprise\hooks'

[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = "python3 /enterprise/hooks/pre_tool_use_policy.py"
command_windows = 'py -3 C:\enterprise\hooks\pre_tool_use_policy.py'
timeout = 30
statusMessage = "Checking managed Bash command"
```

托管钩子配置说明：

- `managed_dir`（macOS 和 Linux）和 `windows_managed_dir`（Windows）指定 `requirements.toml` 中声明的钩子所用脚本的安装目录。设置这两个目录中的任意一个都不会增加 `hooks.json` 的查找位置。
- Codex 不会分发 `managed_dir` 中的脚本，您的企业管理工具必须单独安装和更新这些脚本。
- 托管钩子命令应使用脚本的绝对路径，且脚本应位于配置的托管目录下。
- `allow_managed_hooks_only = true` 会跳过来自用户、项目、会话和插件的钩子，但仍会加载来自 `requirements.toml` 和其他托管配置层的托管钩子。

<a name="section-12"></a>

## 插件随附的钩子

启用插件后，Codex 可以加载该插件随附的生命周期钩子，并与用户钩子、项目钩子和托管钩子一起使用。

默认情况下，Codex 会在插件根目录中查找 `hooks/hooks.json`。插件清单可以通过 `hooks` 条目覆盖这一默认配置，该条目位于 `.codex-plugin/plugin.json` 中。清单条目可以是以 `./` 开头的路径、由多个以 `./` 开头的路径组成的数组、内联的钩子对象，或由多个内联钩子对象组成的数组。

```json
{
  "name": "repo-policy",
  "hooks": "./hooks/hooks.json"
}
```

清单中的钩子路径相对于插件根目录解析，解析后的路径必须位于该根目录内。如果清单定义了 `hooks`，Codex 就会使用清单中的条目，取代默认的 `hooks/hooks.json`。

插件钩子命令可以读取以下环境变量：

- `PLUGIN_ROOT` 是 Codex 特有的扩展变量，指向已安装插件的根目录。
- `PLUGIN_DATA` 是 Codex 特有的扩展变量，指向插件可写的数据目录。
- 为兼容现有插件钩子，Codex 还会设置 `CLAUDE_PLUGIN_ROOT` 和 `CLAUDE_PLUGIN_DATA`。

插件钩子与其他钩子使用相同的事件模式。您需要先审查这些钩子并将其设为受信任，它们才能运行。在 CLI 中，打开 `/hooks`。在桌面应用中，选择编辑器中的**审查钩子**，或打开**设置 > 钩子**。如果插件更新修改了随附的脚本，即使钩子定义没有变化，Codex 也会要求您重新审查。

<a name="section-13"></a>

## 匹配器模式

`matcher` 字段是一个正则表达式字符串，用于筛选触发钩子的条件。使用 `"*"`、`""` 或完全省略 `matcher`，即可在受支持的事件每次发生时匹配。

目前只有部分 Codex 事件会使用 `matcher`：

| 事件 | `matcher` 的筛选依据 | 说明 |
| --- | --- | --- |
| `PermissionRequest` | 工具名称 | 支持 `Bash`、`apply_patch`\* 和 MCP 工具名称 |
| `PostToolUse` | 工具名称 | 请参阅[支持的工具](hooks.md#tool-coverage) |
| `PostCompact` | 压缩触发方式 | 值为 `manual` 或 `auto` |
| `PreModelRequest`、`PostModelRequest` | 不支持 | 每次尝试向模型发出请求时，这两个事件都会触发 |
| `PreCompact` | 压缩触发方式 | 值为 `manual` 或 `auto` |
| `PreToolUse` | 工具名称 | 请参阅[支持的工具](hooks.md#tool-coverage) |
| `SessionEnd` | 结束原因 | 目前只有 `other` |
| `SessionStart` | 启动来源 | 值为 `startup`、`resume`、`clear`、`compact` 或 `fork` |
| `SubagentStart` | 子智能体类型 | 取决于启动的子智能体 |
| `SubagentStop` | 子智能体类型 | 取决于停止的子智能体 |
| `UserPromptSubmit` | 不支持 | 此事件会忽略配置的 `matcher` |
| `Stop` | 不支持 | 此事件会忽略配置的 `matcher` |
| `Interrupt` | 不支持 | 此事件会忽略配置的 `matcher` |

\*对于 `apply_patch`，`matcher` 的值也可以是 `Edit` 或 `Write`。

示例：

- `Bash`
- `^apply_patch$`
- `Edit|Write`
- `mcp__filesystem__read_file`
- `mcp__filesystem__.*`
- `startup|resume|clear|compact|fork`
- `manual|auto`

<a name="section-14"></a>

### 支持的工具

`PreToolUse` 和 `PostToolUse` 除了监测 shell 和 MCP 调用，还可以监测其他工具调用。大多数本地函数工具都使用同一套钩子机制，因此您可以匹配工具名称、检查 JSON 参数，并通过 `PreToolUse` 阻止或改写调用。

| 工具调用方式 | `PreToolUse` | `PostToolUse` | 说明 |
| --- | --- | --- | --- |
| Shell 命令 | 支持 | 支持 | 按 `Bash` 匹配。 |
| 统一执行接口（`exec_command`） | 支持 | 支持 | 原命令按 `Bash` 匹配。后续的 `write_stdin` 轮询可以在原命令完成时传递该命令的 `PostToolUse` 事件。 |
| `apply_patch` | 支持 | 支持 | 按 `apply_patch`、`Edit` 或 `Write` 匹配。 |
| 模型调用的 MCP 工具 | 支持 | 支持 | 包括[在代码模式中发起的调用](hooks.md#section-29)。按工具名称匹配，例如 `mcp__filesystem__read_file`。 |
| MCP 应用直接发起的调用 | 不支持 | 不支持 | 例如，您点击按钮时，小组件会发送 `tools/call`。 |
| 其他本地函数工具 | 支持 | 支持 | 按函数工具名称匹配，例如 `update_plan`。`spawn_agent` 也匹配 `Agent`。 |
| 托管工具，例如 `WebSearch` | 不支持 | 不支持 | 这些工具不使用本地函数工具的钩子机制。 |

`write_stdin` 用于与现有的统一执行会话通信。如果命令已经通过 `PreToolUse`，向该命令发送输入或轮询该命令时都不会再次运行 `PreToolUse`。

某些专用工具调用可以绕过默认的钩子机制。工具钩子可以为操作提供保护，但无法强制约束所有工具调用。

<a name="section-15"></a>

## 通用输入字段

每个命令钩子都会通过 `stdin` 接收一个 JSON 对象。

常用的通用字段如下：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `session_id` | `string` | 当前 Codex 会话的 ID。子智能体钩子使用父会话的 ID。 |
| `transcript_path` | `string \| null` | 会话记录文件的路径（如果有） |
| `cwd` | `string` | 会话的工作目录 |
| `hook_event_name` | `string` | 当前钩子事件的名称 |
| `model` | `string` | Codex 特有的扩展字段，表示当前模型的 Slug |

对于作用于单个轮次的钩子，各事件的字段表中还列出了 Codex 特有的扩展字段 `turn_id`。

`SessionStart`、`PreToolUse`、`PermissionRequest`、`PostToolUse`、`UserPromptSubmit`、`SubagentStart`、`SubagentStop`、`Stop` 和 `Interrupt` 还包含 `permission_mode`，用于说明当前权限模式。其值为 `default`、`acceptEdits`、`plan`、`dontAsk` 或 `bypassPermissions`。

`transcript_path` 指向聊天记录，方便查阅。钩子不应依赖聊天记录的格式，因为该格式可能随版本变化。

有关完整的传输格式，请参阅[模式](hooks.md#section-37)。

<a name="section-16"></a>

## 通用输出字段

`SessionStart`、`PreCompact`、`PostCompact`、`UserPromptSubmit`、`SubagentStop` 和 `Stop` 支持以下通用 JSON 字段。`SubagentStart` 接受相同格式的 `systemMessage` 和钩子专用上下文，但 `continue: false` 不会停止子智能体。

```json
{
  "continue": true,
  "stopReason": "optional",
  "systemMessage": "optional",
  "suppressOutput": false
}
```

| 字段 | 作用 |
| --- | --- |
| `continue` | 如果为 `false`，则将本次钩子运行标记为已停止 |
| `stopReason` | 记录为停止原因 |
| `systemMessage` | 在界面或事件流中作为警告显示 |
| `suppressOutput` | 目前会解析该字段，但尚未实现相应功能 |

如果钩子以退出码 `0` 退出且没有输出，Codex 会视为成功并继续运行。

`PreToolUse` 和 `PermissionRequest` 支持 `systemMessage`，但这两个事件目前不支持 `continue`、`stopReason` 和 `suppressOutput`。如果 `PreToolUse` 钩子返回其中一个不支持的字段，Codex 会将本次钩子运行标记为失败，报告错误，然后继续调用工具。

`PostToolUse` 支持 `systemMessage`、`continue: false` 和 `stopReason`。对于此事件，Codex 会解析 `suppressOutput`，但目前不支持相应功能。

<a name="section-17"></a>

### 处理过长的钩子输出

默认情况下，Codex 将模型可见的每条钩子输出消息限制在约 2,500 个 Token 以内。如果钩子返回的内容超过限制，Codex 会将全文保存到 `<temp_dir>/hook_outputs/<session_id>/<uuid>.txt`，并向模型提供包含文本开头、结尾和文件路径的预览。这种行为称为**溢写**，即将过长的输出保存到磁盘，并用较短的预览替代模型收到的完整输出。如果无法写入文件，模型仍会收到截断后的预览。

请让钩子和插件提供的上下文保持简洁。多个钩子和插件的上下文会累积，可能导致模型表现变差。提高 `additionalContextLimit` 会增加这种风险。除非钩子本身严格限制输出量，否则请避免将限制设为 `0`，以免单个钩子占满整个上下文窗口。

对于会返回 `additionalContext` 的命令钩子，可以在处理程序上设置 `additionalContextLimit`，自定义以 Token 数量估算的阈值：

```json
{
  "type": "command",
  "command": "python3 ~/.codex/hooks/session_start.py",
  "additionalContextLimit": 5000
}
```

省略 `additionalContextLimit` 即可使用默认阈值 `2500` 个 Token。使用正整数可以指定其他阈值，设为 `0` 则会将处理程序的完整附加上下文直接传给模型。Codex 会分别评估每个匹配的处理程序。如果事件无法生成附加上下文，Codex 会忽略 `additionalContextLimit` 并报告配置警告。

此设置仅适用于 `additionalContext`。工具反馈和用于继续执行的提示词仍使用默认限制。

由于过长的输出可能会写入磁盘，请避免在钩子输出中返回密钥或其他敏感数据。

<a name="section-18"></a>

## 在后台运行钩子

默认情况下，Codex 会等待命令钩子运行完毕，然后继续触发该钩子的操作。将 `async` 设为 `true`，即可让命令钩子在后台运行，同时让 Codex 继续执行。

<a name="section-19"></a>

### 配置后台钩子

将 `"async": true` 添加到 `hooks.json` 中的命令处理程序：

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/post_tool_use.py",
            "async": true,
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

对于 `config.toml` 中的内联钩子，请设置 `async = true`：

```toml
[[hooks.PostToolUse]]
matcher = "Bash"

[[hooks.PostToolUse.hooks]]
type = "command"
command = "python3 ~/.codex/hooks/post_tool_use.py"
async = true
timeout = 120
```

后台钩子与同步命令钩子使用相同的输入、匹配器、信任审查流程、超时规则和[过长输出处理机制](hooks.md#large-hook-output)。与其他命令钩子一样，`timeout` 以秒为单位，默认为 `600`。`Interrupt` 钩子的默认超时时间为 1 秒，最长为 3 秒，在后台运行时也是如此。

<a name="section-20"></a>

### 后台钩子如何运行

后台钩子完成后，Codex 会在对话中下一个可以安全传递结果的时机，传递受支持的信息类输出：

- 如果当前有轮次正在进行，Codex 会等待当前的模型请求和工具调用完成，然后将输出提供给该轮次中的下一次模型请求。
- 如果没有正在进行的轮次，Codex 会等到用户发起下一轮对话。后台钩子完成本身不会启动新轮次。

请使用与同步钩子相同的事件专用 JSON 输出格式。Codex 会将 `additionalContext` 添加到模型上下文中，并将 `systemMessage` 显示为警告。

后台钩子无法阻止、批准、改写或以其他方式控制触发它的操作。要执行工具策略、决定是否授予权限、拒绝提示词或让当前轮次继续，请使用同步钩子。

<a name="section-21"></a>

### 限制

- 每个会话最多可同时运行 8 个后台钩子。其余钩子会等到某个正在运行的钩子完成后再运行。
- 每次匹配触发的调用独立运行，后台钩子的完成顺序可能与启动顺序不同。
- 会话结束时，Codex 会取消尚未完成的后台钩子，并丢弃尚未传递的输出。
- `SessionEnd` 钩子始终同步运行。

<a name="section-22"></a>

## 钩子

<a name="section-23"></a>

### SessionStart

对于此事件，`matcher` 根据 `source` 进行匹配。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `source` | `string` | 会话的启动方式：`startup`、`resume`、`clear`、`compact` 或 `fork` |

派生的线程使用 `source: "fork"`。使用提供的历史记录恢复线程时，仍使用 `source: "resume"`。

写入 `stdout` 的纯文本会作为附加的开发者上下文传给模型。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)和以下钩子专用结构：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Load the workspace conventions before editing."
  }
}
```

`additionalContext` 中的文本会作为附加的开发者上下文传给模型。

Codex 压缩根会话后，`SessionStart` 钩子只要匹配 `source: "compact"`，就会在下一次模型请求之前运行。在一个轮次中途发生自动压缩时，这条规则同样适用。Codex 会在继续当前轮次时立即将钩子的附加上下文传给模型，无需等到用户发起后续轮次。如果钩子返回 `continue: false`，Codex 会结束当前轮次，不再发送模型请求。

<a name="section-24"></a>

### SessionEnd

`SessionEnd` 可用于在会话结束时运行命令，例如保存最终笔记或清理文件。如果您归档或删除仍打开的对话，或 Codex 正常关闭，主线程都会运行此钩子。如果对话连续 30 分钟处于空闲状态，且在这段时间内未在任何已连接的客户端中打开，主线程也会运行此钩子。子智能体不会运行此钩子。

切换到其他对话或调用 `thread/unsubscribe` 不会立刻结束会话，因此也不会立即运行 `SessionEnd`。钩子运行期间仍可以读取会话记录。

`matcher` 根据此事件的 `reason` 进行筛选。目前，`reason` 始终为 `other`。您可以省略 `matcher`，也可以使用 `other`，使钩子在每次 `SessionEnd` 事件发生时运行。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `reason` | `string` | 会话结束的原因：`other` |

例如，`SessionEnd` 命令会收到以下输入：

```json
{
  "session_id": "thr_123",
  "transcript_path": "/workspace/.codex/rollout.jsonl",
  "cwd": "/workspace",
  "hook_event_name": "SessionEnd",
  "reason": "other"
}
```

`SessionEnd` 钩子始终同步运行，即使 `async` 为 `true` 也是如此。此类钩子仅提供参考信息，其输出不会引导 Codex 后续执行，也无法让线程保持打开。如果命令超时或因错误退出，Codex 会将其报告为钩子运行失败。

<a name="section-25"></a>

### SubagentStart

对于此事件，`matcher` 根据 `agent_type` 进行匹配。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `agent_id` | `string` | 子智能体的标识符 |
| `agent_type` | `string` | 子智能体的类型或配置档案 |
| `permission_mode` | `string` | 当前权限模式 |

写入 `stdout` 的纯文本会作为附加的开发者上下文传给子智能体。

写入 `stdout` 的 JSON 支持 `systemMessage` 和以下钩子专用结构：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SubagentStart",
    "additionalContext": "Review the repository test conventions first."
  }
}
```

`additionalContext` 中的文本会作为附加的开发者上下文传给子智能体。为保持兼容，Codex 会解析 `continue: false`，但它不会阻止子智能体启动。

<a name="section-26"></a>

### PreToolUse

`PreToolUse` 可以拦截 Bash 调用、通过 `apply_patch` 进行的文件编辑、MCP 工具调用以及其他本地函数工具调用。有关支持的调用方式和例外情况，请参阅[支持的工具](hooks.md#tool-coverage)。

`matcher` 根据 `tool_name` 和匹配器别名进行匹配。对于通过 `apply_patch` 进行的文件编辑，`matcher` 的值可以是 `apply_patch`、`Edit` 或 `Write`，但钩子输入中仍会报告 `tool_name: "apply_patch"`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `tool_name` | `string` | 钩子使用的规范工具名称，例如 `Bash`、`apply_patch` 或 `mcp__fs__read` 这样的 MCP 工具名称 |
| `tool_use_id` | `string` | 本次工具调用的 ID |
| `tool_input` | `JSON value` | 工具专用输入。`Bash` 和 `apply_patch` 使用 `tool_input.command`。MCP 工具和其他本地函数工具会发送各自的参数。 |

Codex 会忽略写入 `stdout` 的纯文本。

写入 `stdout` 的 JSON 可以使用 `systemMessage`。要拒绝受支持的工具调用，请返回以下钩子专用结构：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by hook."
  }
}
```

Codex 也接受以下旧版阻止格式：

```json
{
  "decision": "block",
  "reason": "Destructive command blocked by hook."
}
```

您也可以使用退出码 `2`，并将阻止原因写入 `stderr`。

要添加模型可见的上下文，同时允许调用继续，请返回 `hookSpecificOutput.additionalContext`：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "additionalContext": "The pending command touches generated files."
  }
}
```

要改写受支持的工具调用并允许其继续，请返回 `permissionDecision: "allow"`，同时提供 `updatedInput`：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "updatedInput": {
      "command": "echo rewritten"
    }
  }
}
```

对于 Bash 命令和 `apply_patch`，`updatedInput` 必须包含字符串类型的 `command` 字段。对于 MCP 工具和其他本地函数工具，`updatedInput` 是替换原参数的对象。返回 `updatedInput` 时必须同时返回 `permissionDecision: "allow"`。以其他形式返回 `updatedInput` 会报错。

Codex 会解析 `permissionDecision: "ask"`、旧版 `decision: "approve"`、`continue: false`、`stopReason` 和 `suppressOutput`，但尚不支持这些用法。Codex 会将本次钩子运行标记为失败，报告错误，然后继续调用工具。

<a name="section-27"></a>

### PermissionRequest

`PermissionRequest` 在 Codex 即将请求审批时运行，例如 shell 命令请求在沙盒外运行，或请求访问受管网络时。它可以批准请求、拒绝请求，也可以不作决定，让 Codex 照常显示审批提示。对于无需审批的命令，此钩子不会运行。

`matcher` 根据 `tool_name` 和匹配器别名进行匹配。目前的规范值包括 `Bash`、`apply_patch` 和 `mcp__server__tool` 这样的 MCP 工具名称。`apply_patch` 还匹配 `Edit` 和 `Write`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `tool_name` | `string` | 钩子使用的规范工具名称，例如 `Bash`、`apply_patch` 或 `mcp__fs__read` 这样的 MCP 工具名称 |
| `tool_input` | `JSON value` | 工具专用输入。`Bash` 和 `apply_patch` 使用 `tool_input.command`，MCP 工具则会发送所有参数。 |
| `tool_input.description` | `string \| null` | 供人阅读的审批原因（如果 Codex 能提供） |

Codex 会忽略写入 `stdout` 的纯文本。

某些工具的输入可能包含供人阅读的说明，但并非每种工具都提供 `tool_input.description` 字段。

要批准请求，请返回：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "allow"
    }
  }
}
```

要拒绝请求，请返回：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "deny",
      "message": "Blocked by repository policy."
    }
  }
}
```

如果多个匹配的钩子都返回了决定，只要其中一个返回 `deny`，请求就会被拒绝。否则，只要有钩子返回 `allow`，请求就会继续，无需显示审批提示。如果匹配的钩子都未作决定，Codex 会使用正常的审批流程。

请勿返回 `updatedInput`、`updatedPermissions` 或 `interrupt` 来处理 `PermissionRequest`。这些字段为将来的功能保留，目前返回它们会导致请求被拒绝。

<a name="section-28"></a>

### PostToolUse

`PostToolUse` 在受支持的工具产生输出后运行，适用于 Bash、`apply_patch`、MCP 工具调用和其他本地函数工具。对于 Bash，即使命令以非零状态码退出，此钩子也会运行。它无法撤销已经运行的工具产生的副作用。有关支持的调用方式和例外情况，请参阅[支持的工具](hooks.md#tool-coverage)。

`matcher` 根据 `tool_name` 和匹配器别名进行匹配。对于通过 `apply_patch` 进行的文件编辑，`matcher` 的值可以是 `apply_patch`、`Edit` 或 `Write`，但钩子输入中仍会报告 `tool_name: "apply_patch"`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `tool_name` | `string` | 钩子使用的规范工具名称，例如 `Bash`、`apply_patch` 或 `mcp__fs__read` 这样的 MCP 工具名称 |
| `tool_use_id` | `string` | 本次工具调用的 ID |
| `tool_input` | `JSON value` | 工具专用输入。`Bash` 和 `apply_patch` 使用 `tool_input.command`。MCP 工具和其他本地函数工具会发送各自的参数。 |
| `tool_response` | `JSON value` | 工具专用输出。MCP 工具会发送 MCP 调用结果。其他本地函数工具通常发送提供给模型的输出。 |

Codex 会忽略写入 `stdout` 的纯文本。

写入 `stdout` 的 JSON 可以使用 `systemMessage` 和以下钩子专用结构：

```json
{
  "decision": "block",
  "reason": "The Bash output needs review before continuing.",
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "The command updated generated files."
  }
}
```

`additionalContext` 中的文本会作为附加的开发者上下文传给模型。

对于此事件，`decision: "block"` 不会撤销已经完成的 Bash 命令。Codex 会记录钩子反馈，用它替换工具结果，并让模型根据钩子提供的消息继续运行。

您也可以使用退出码 `2`，并将反馈原因写入 `stderr`。

如果命令已经运行，要停止对原始工具结果的正常处理，请返回 `continue: false`。Codex 会用您的反馈或停止说明替换工具结果，然后据此继续运行。

Codex 会解析 `updatedMCPToolOutput` 和 `suppressOutput`，但尚不支持这两个字段。Codex 会将本次钩子运行标记为失败，报告错误，然后继续正常处理工具结果。

<a name="section-29"></a>

#### 在代码模式中调用工具

当模型在代码模式下通过 JavaScript 调用工具时，钩子的决定适用于该嵌套调用。`PreToolUse` 可以在工具运行前阻止调用或改写输入。`PostToolUse` 即使返回阻止决定，也无法撤销工具产生的副作用，但可以阻止正在运行的脚本收到原始结果。

| 钩子结果 | 代码模式下的行为 |
| --- | --- |
| `PreToolUse` 阻止调用 | 工具尚未运行，调用的 Promise 就会被拒绝。 |
| `PreToolUse` 返回 `updatedInput` | 工具使用改写后的输入运行，调用的 Promise 会以该运行结果兑现。 |
| `PostToolUse` 返回 `decision: "block"` 或以退出码 `2` 退出 | 工具会先运行，随后 Promise 会被拒绝，并给出钩子提供的原因。 |
| `PostToolUse` 返回 `continue: false` | Codex 会将钩子反馈用作模型可见的结果，但不会拒绝嵌套工具调用的 Promise。 |

<a name="section-30"></a>

### PreModelRequest 和 PostModelRequest

使用这两个钩子可以记录每次模型请求，包括同一轮次内的重试。`PreModelRequest` 在每次尝试前运行，`PostModelRequest` 报告本次尝试的结果。两个钩子都会收到所用模型和 `turn_id`，如果有 `agent_id` 和 `agent_type`，也会一并收到。钩子输出仅用于诊断，无法更改模型上下文或阻止请求。

`PostModelRequest` 还包含以下三个字段：

| 字段 | 含义 |
| --- | --- |
| `status` | `completed`、`failed` 或 `cancelled`。 |
| `error` | 错误消息（如果有），否则为 `null`。 |
| `token_usage` | 本次尝试的 Token 计数（如果可用），否则为 `null`。 |

<a name="section-31"></a>

### PreCompact

`PreCompact` 在 Codex 压缩聊天上下文之前运行。`matcher` 根据 `trigger` 进行匹配，其值为 `manual` 或 `auto`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `trigger` | `string` | 压缩的触发方式：`manual` 或 `auto` |

Codex 会忽略写入 `stdout` 的纯文本。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)。如果匹配的 `PreCompact` 钩子返回 `continue: false`，Codex 会在压缩前停止。

<a name="section-32"></a>

### PostCompact

`PostCompact` 在 Codex 压缩聊天上下文之后运行。`matcher` 根据 `trigger` 进行匹配，其值为 `manual` 或 `auto`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `trigger` | `string` | 压缩的触发方式：`manual` 或 `auto` |

Codex 会忽略写入 `stdout` 的纯文本。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)。如果匹配的 `PostCompact` 钩子返回 `continue: false`，Codex 会在压缩后停止。

<a name="section-33"></a>

### UserPromptSubmit

此事件目前不使用 `matcher`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `prompt` | `string` | 即将发送的用户提示词 |

写入 `stdout` 的纯文本会作为附加的开发者上下文传给模型。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)和以下钩子专用结构：

```json
{
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "Ask for a clearer reproduction before editing files."
  }
}
```

`additionalContext` 中的文本会作为附加的开发者上下文传给模型。

要阻止提交提示词，请返回：

```json
{
  "decision": "block",
  "reason": "Ask for confirmation before doing that."
}
```

您也可以使用退出码 `2`，并将阻止原因写入 `stderr`。

<a name="section-34"></a>

### SubagentStop

对于此事件，`matcher` 根据 `agent_type` 进行匹配。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `agent_id` | `string` | 子智能体的标识符 |
| `agent_type` | `string` | 子智能体的类型或配置档案 |
| `agent_transcript_path` | `string \| null` | 子智能体会话记录文件的路径（如果有） |
| `stop_hook_active` | `boolean` | 此子智能体是否已被要求继续运行过 |
| `last_assistant_message` | `string \| null` | 子智能体最近一条助手消息（如果有） |

对于 `SubagentStop`，退出码为 `0` 时，必须向 `stdout` 输出 JSON。此事件不接受纯文本输出。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)。要让 Codex 继续执行子智能体的流程，请返回：

```json
{
  "decision": "block",
  "reason": "Run one more focused pass inside the subagent."
}
```

您也可以使用退出码 `2`，并将继续运行的原因写入 `stderr`。

如果任一匹配的 `SubagentStop` 钩子返回 `continue: false`，该结果优先于其他匹配的 `SubagentStop` 钩子要求继续运行的决定。

<a name="section-35"></a>

### Stop

此事件目前不使用 `matcher`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含以下字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `turn_id` | `string` | Codex 特有的扩展字段，表示当前 Codex 轮次的 ID |
| `stop_hook_active` | `boolean` | `Stop` 是否已让本轮对话继续执行过 |
| `last_assistant_message` | `string \| null` | 最近一条助手消息的文本（如果有） |

对于 `Stop`，退出码为 `0` 时，必须向 `stdout` 输出 JSON。此事件不接受纯文本输出。

写入 `stdout` 的 JSON 支持[通用输出字段](hooks.md#common-output-fields)。要让 Codex 继续运行，请返回：

```json
{
  "decision": "block",
  "reason": "Run one more pass over the failing tests."
}
```

您也可以使用退出码 `2`，并将继续运行的原因写入 `stderr`。

对于此事件，`decision: "block"` 不会拒绝当前轮次，而是让 Codex 继续运行。Codex 会以您提供的 `reason` 为文本自动生成一条续接提示词，其作用与新的用户提示词相同。

如果任一匹配的 `Stop` 钩子返回 `continue: false`，该结果优先于其他匹配的 `Stop` 钩子要求继续运行的决定。

<a name="section-36"></a>

### Interrupt

当您中断主线程中正在进行的轮次时，`Interrupt` 会运行。您可以用它记录中断，或清理钩子启动的工作。它不会针对空闲线程或子智能体运行，并且会忽略配置的 `matcher`。

除[通用输入字段](hooks.md#common-input-fields)外，此事件还包含 `turn_id`（被中断轮次的 ID）和 `permission_mode`。

命令钩子的默认超时时间为 1 秒，可配置范围为 1 至 3 秒。钩子输出无法阻止中断或重新启动该轮次。您可以使用退出码 `0` 退出且不输出任何内容，也可以返回 JSON，并通过可选的 `systemMessage` 字段显示警告。此事件不接受纯文本输出。

```json
{ "systemMessage": "Saved the interrupted turn to the local audit log." }
```

<a name="section-37"></a>

## 模式

链接指向的 `main` 分支中的模式可能包含当前发布版本尚未提供的钩子字段。请以本页说明为准，了解已发布版本的行为。

如果您需要当前确切的传输格式，请查看 [Codex GitHub 代码仓库](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated)中生成的模式。

<a name="section-38"></a>

### Plain-text aliases

- string | null

---

[全书目录](../CATALOG.md) · [上一章 · MCP 协议](extend/mcp.md) · [下一章 · WebMCP 站点工具](webmcp.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/hooks)
