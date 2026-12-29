# 环境变量

[全书目录](../../CATALOG.md) · [上一章 · 高级配置](config-advanced.md) · [下一章 · 配置项参考](config-reference.md)

<details>
<summary>本章目录</summary>

- [核心存储位置](#section-1)
- [安装程序变量](#section-2)
- [身份验证与网络](#section-3)
- [诊断](#section-4)

</details>

Codex 使用 `config.toml` 保存长期设置。您可以使用环境变量在当前 shell 中临时覆盖设置、为自动化任务提供凭据、调整安装程序的行为或进行诊断。

本页列出 Codex 直接读取的稳定、公开的环境变量。内部开发变量、测试变量，以及您通过 [`env_key`](config-advanced.md#custom-model-providers) 为特定提供商自行指定的凭据变量名均未列出。

<a name="section-1"></a>

## 核心存储位置

| 变量 | 使用方 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `CODEX_HOME` | CLI、IDE 扩展程序、app-server、安装程序 | `~/.codex` | 设置 Codex 存储状态的根目录，其中包括配置、身份验证信息、日志、会话、技能和独立软件包的元数据。如果您设置此变量，指定的目录必须已经存在。 |
| `CODEX_SQLITE_HOME` | CLI 和 app-server 的状态存储 | `CODEX_HOME` | 设置 SQLite 状态数据的存储位置。配置项 `sqlite_home` 优先。相对路径以当前工作目录为基准解析。 |

有关 `CODEX_HOME` 下存储的文件，请参阅[配置和状态的存储位置](config-advanced.md#config-and-state-locations)。如果多台 Linux 主机打开同一组数据库，请参阅[使用 NFS 主目录运行 Codex](../environments/network-file-systems.md)。

<a name="section-2"></a>

## 安装程序变量

这些变量适用于从 `https://chatgpt.com/codex/install.sh` 和 `https://chatgpt.com/codex/install.ps1` 下载的独立安装脚本。

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `CODEX_NON_INTERACTIVE` | `false` | 设置为 `1`、`true` 或 `yes` 可跳过安装程序的交互提示。安装程序会对每个提示采用默认回答，因此该设置适用于通过脚本执行安装和更新，不适用于首次运行时的设置。 |
| `CODEX_INSTALL_DIR` | macOS 和 Linux 上为 `~/.local/bin`，Windows 上为 `%LOCALAPPDATA%\Programs\OpenAI\Codex\bin` | 更改供用户调用的 `codex` 命令的安装位置。独立软件包的缓存仍位于 `CODEX_HOME/packages/standalone` 下。 |

如需无人值守安装，请在运行所下载安装脚本的 shell 中设置 `CODEX_NON_INTERACTIVE=1`：

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | CODEX_NON_INTERACTIVE=1 sh
```

```powershell
$env:CODEX_NON_INTERACTIVE=1; irm https://chatgpt.com/codex/install.ps1 | iex
```

<a name="section-3"></a>

## 身份验证与网络

| 变量 | 使用方 | 说明 |
| --- | --- | --- |
| `CODEX_API_KEY` | 执行、代码审查、TypeScript SDK、远程 exec-server | 为非交互式 Codex 进程提供 API 密钥。运行由代码仓库控制的代码时，请仅在启动该进程的命令中设置此变量，避免将密钥暴露给整个作业。 |
| `CODEX_ACCESS_TOKEN` | CLI、app-server、可信自动化任务 | 为可信自动化任务提供 ChatGPT 或 Codex 访问令牌。如需保存登录状态，请通过管道将令牌传给 `codex login --with-access-token`。 |
| `OPENAI_FEDERATION_RULE_ID` | 工作负载身份 | 选择为该工作负载配置的联合身份规则。 |
| `OPENAI_IDENTITY_TOKEN_FILE` | 工作负载身份 | 指向包含当前 OIDC 令牌或 SPIFFE JWT-SVID 的文件，必须使用绝对路径。 |
| `OPENAI_WORKLOAD_IDENTITY_CONTEXT` | 工作负载身份 | 可选，用于提供有大小限制的 JSON 标识符，供客户端上报审计归属信息。此变量不影响身份验证或授权。 |
| `CODEX_CA_CERTIFICATE` | HTTPS、登录和 WebSocket 客户端 | 指向 PEM 格式的 CA 证书包，适用于企业拦截 TLS 流量或使用私有根证书的环境。此变量优先于 `SSL_CERT_FILE`。 |
| `SSL_CERT_FILE` | HTTPS、登录和 WebSocket 客户端 | 未设置 `CODEX_CA_CERTIFICATE` 时使用的备用 PEM 格式 CA 证书包路径。 |

如需使用提供商的 API 密钥，请在模型提供商配置中设置 [`env_key`](config-advanced.md#custom-model-providers)。Codex 会读取该配置项指定的变量，因此变量名由您指定，并非 Codex 预定义的环境变量名。

有关如何在自动化任务中处理凭据，请参阅[使用 API 密钥进行身份验证](../non-interactive-mode.md#use-api-key-auth)。有关如何设置访问令牌，请参阅[访问令牌](../enterprise/access-tokens.md)。

<a name="section-4"></a>

## 诊断

| 变量 | 使用方 | 说明 |
| --- | --- | --- |
| `RUST_LOG` | CLI 和 app-server | 控制 Rust 日志的筛选条件和详细程度。`codex exec` 默认仅输出 `error` 级别的日志，除非您设置了更详细的日志级别。 |

`RUST_LOG` 接受 `error`、`warn`、`info`、`debug` 和 `trace` 等值。它也支持针对特定模块的 Rust 日志筛选条件，例如 `codex_core=debug,codex_tui=debug`。

交互式 CLI 默认在有容量上限的本地存储中记录诊断信息。写入纯文本日志文件 `codex-tui.log` 需要您主动启用。如需使用纯文本日志排查问题，请显式设置 `log_dir`：

```bash
RUST_LOG=debug codex -c log_dir=./.codex-log
tail -F ./.codex-log/codex-tui.log
```

在非交互模式下，`codex exec` 直接输出消息，不会将消息写入单独的 TUI 日志文件。

---

[全书目录](../../CATALOG.md) · [上一章 · 高级配置](config-advanced.md) · [下一章 · 配置项参考](config-reference.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/config-file/environment-variables)
