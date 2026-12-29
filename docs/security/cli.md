# CLI 入门

[全书目录](../../CATALOG.md) · [上一章 · 插件更新日志](plugin/changelog.md) · [下一章 · CLI 参考](cli/reference.md)

<details>
<summary>本章目录</summary>

- [检查前置条件](#section-1)
- [安装并验证 CLI](#section-2)
- [登录](#section-3)
- [准备扫描](#section-4)
- [运行首次扫描](#section-5)
- [查看扫描结果](#section-6)
- [重新查看已保存的扫描](#section-8)
- [选择下一次扫描](#section-9)

</details>

使用独立的 Codex Security CLI 对本地代码仓库执行标准扫描，并保存扫描报告。如果要在 Codex 对话中运行扫描，请使用 [Codex Security 插件](plugin.md)。

<a name="section-1"></a>

## 检查前置条件

请使用 Node.js 24 或 26。如果使用 Node.js 22，版本须为 22.13.0 或更高的 22.x 版本。您还需要 Python 3.10 或更高版本。如果使用 Python 3.10，请安装 `tomli`。处理部分网络安全请求或查看受保护的扫描发现时，需要具备 [Trusted Access for Cyber](https://chatgpt.com/cyber) 权限。

CLI 以您在操作系统中的权限运行，运行过程中不会暂停等待审批。扫描进程可能会继承您的环境变量，因此请在开始扫描前移除与扫描无关的凭据。请参阅[本地扫描权限](cli/reference.md#local-scan-permissions)。

<a name="section-2"></a>

## 安装并验证 CLI

全局安装公开发布的软件包，然后检查版本：

```bash
npm install -g @openai/codex-security
codex-security --version
```

该软件包提供 `codex-security` 命令及其别名 `cs`。如有需要，请将 npm 的全局可执行文件目录添加到 `PATH`。

如果不进行全局安装，可以使用 `npx` 运行 CLI：

```bash
npx @openai/codex-security --version
```

以下示例使用 `npx @openai/codex-security`。全局安装后，您可以改用 `codex-security`。

上述命令会输出已安装的软件包版本。使用 `info --json` 可查看软件包附带的插件版本，使用 `--help` 可列出命令。

<a name="section-3"></a>

## 登录

使用您的 ChatGPT 账户登录：

```bash
npx @openai/codex-security login
```

如果机器上没有浏览器，且您的工作空间允许设备身份验证，请添加 `--device-auth`，然后按屏幕上的说明登录。如果设备身份验证已禁用，请按照 [SSH 登录说明](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#remote-login-with-ssh-forwarding)操作。在下面的扫描命令中使用 `--auth chatgpt`，即可指定使用已登录的 ChatGPT 账户，即使环境中还配置了 API 密钥也是如此。

有关 API 密钥和其他提供商的信息，请参阅[选择扫描身份验证方式](cli/reference.md#select-scan-authentication)。如果使用 Amazon Bedrock，请使用 [AWS 凭据和模型访问权限](cli/reference.md#use-amazon-bedrock)，而非 ChatGPT 登录或 OpenAI API 密钥。

<a name="section-4"></a>

## 准备扫描

选择要扫描的代码仓库，并在其 Git 工作树之外指定一个新的结果目录：

```bash
REPOSITORY=/path/to/repository
SCAN_DIR=/path/outside/repository/codex-security-results
```

扫描结果可能包含源代码片段和漏洞详情，请选择私有目录存放。如果省略 `--output-dir`，CLI 会使用其持久化状态目录。

检查扫描目标和输出位置：

```bash
npx @openai/codex-security scan "$REPOSITORY" \
  --auth chatgpt --output-dir "$SCAN_DIR" --dry-run
```

试运行成功表示本地输入已通过检查。试运行不会启动扫描、加载凭据或检查插件使用的 Python 解释器，因此无法确认身份验证能否成功，也无法确认运行环境是否配置正确。

<a name="section-5"></a>

## 运行首次扫描

移除 `--dry-run` 即可开始扫描：

```bash
npx @openai/codex-security scan "$REPOSITORY" \
  --auth chatgpt --output-dir "$SCAN_DIR"
```

如果您在 ChatGPT 工作空间中拥有 Daybreak Blue 访问权限，请在扫描命令中添加 `--model gpt-5.6-sol --cyber-access-program daybreak_blue`。

交互式终端会显示实时仪表板，非交互式终端会逐行输出进度信息。添加 `--headless` 后，交互式终端也会逐行输出进度信息。仪表板和已保存的日志可能包含源代码或凭据，请在分享前检查其内容。

扫描结束时，标准错误输出会显示报告路径、发现的问题数量和扫描耗时。例如：

```text
  REPORT    /path/outside/repository/codex-security-results/report.md

  FINDINGS  2 (2 confirmed this scan; 0 previously found; 1 high, 1 medium)
  SCOPE     repository: .
  ELAPSED   42s
  RESULTS   /path/outside/repository/codex-security-results
```

默认情况下，扫描不会因发现问题的严重程度而失败。添加 `--json` 可让标准输出采用机器可读格式。如果希望 CI 检查在发现符合条件的问题时失败，请设置[严重程度策略](cli/ci.md#choose-a-severity-policy)。

<a name="section-6"></a>

## 查看扫描结果

打开结果目录中的 `report.md`。确认扫描目标和代码版本，然后查看发现的问题。要查看记录的扫描状态和范围，请分别查看 `scan.status` 和 `scan.scope`，这两个字段都位于 `scan-manifest.json` 中。

扫描完成时通常返回 `0`。如果发现的问题达到已配置的严重程度阈值，则返回 `1`。仅凭退出码 `0` 无法确认扫描是否审查了每个文件。如果输入或执行出错、结果完整性检查失败，或未能生成必需的输出，则返回 `2`。各退出码的含义见 [CLI 参考](cli/reference.md#exit-codes-and-signals)。

对于每项扫描发现，请检查受影响的代码、攻击者需要满足的条件、验证证据，以及仍不确定的地方。通过分析源代码发现的问题不一定已在运行时成功复现。请先确认现有证据支持所报告的问题，再决定修复该问题。

分享或归档时，请保留完整的扫描目录。除了报告和相关材料，目录中还包含 `scan-manifest.json` 和 `findings.json`。完整的目录结构见[扫描产物](cli/reference.md#scan-artifacts)。

<a name="section-7"></a>

### 导出已保存的威胁模型

标准扫描、深度扫描和差异扫描都会将威胁模型与扫描结果一同保存。您可以将威胁模型导出为 Markdown，无需登录或再次调用模型：

```bash
npx @openai/codex-security export "$SCAN_DIR" \
  --artifact threat-model --output "$SCAN_DIR/exports/threatmodel.md"
```

如果未保存威胁模型，`export` 会返回错误。有关如何选择已保存的扫描和其他输出格式，请参阅[导出命令参考](cli/reference.md#section-33)。

<a name="section-8"></a>

## 重新查看已保存的扫描

列出该代码仓库的扫描记录：

```bash
npx @openai/codex-security scans list "$REPOSITORY"
```

从结果中复制一个扫描 ID，将其填入以下命令：

```bash
npx @openai/codex-security scans show SCAN_ID
```

如果交互式扫描已完成并发现了问题，CLI 还会提供浏览这些问题的界面。请先在其中查看证据，再选择修复方案。对于已保存的扫描发现，请使用[验证和补丁命令](cli/reference.md#codex-security-validate-and-codex-security-patch)。

<a name="section-9"></a>

## 选择下一次扫描

| 目标 | 指南 |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| 扫描选定的路径或代码差异 | [选择扫描目标](cli/reference.md#select-the-scan-target) |
| 并行扫描同一代码仓库中的多个组件 | [组件扫描](cli/reference.md#section-25) |
| 使用测试脚本验证疑似问题 | [自定义验证](cli/reference.md#validate-findings-in-your-environment) |
| 使用深度扫描或限制其运行时间 | [配置深度扫描](cli/reference.md#configure-deep-scans) |
| 提供架构信息或安全策略 | [添加安全上下文](cli/reference.md#add-security-context) |
| 更改模型或推理强度 | [配置运行环境](cli/reference.md#configure-the-runtime) |
| 为预估费用设置上限 | [输出和策略选项](cli/reference.md#set-output-and-policy-options) |
| 扫描多个代码仓库 | [批量扫描](cli/bulk-scans.md) |
| 扫描 GitHub Pull Request 或定时运行扫描 | [GitHub Actions 指南](cli/ci/github.md) |
| 选择其他 CI 提供商 | [CI/CD 概览](cli/ci.md) |

如果遇到身份验证问题、重复扫描的结果存在差异，或需要反馈误报，请参阅 [CLI 常见问题](cli/faq.md)。

---

[全书目录](../../CATALOG.md) · [上一章 · 插件更新日志](plugin/changelog.md) · [下一章 · CLI 参考](cli/reference.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/cli)
