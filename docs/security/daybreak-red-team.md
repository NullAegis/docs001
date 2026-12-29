# Daybreak Red Team 产品介绍

[全书目录](../../CATALOG.md) · [上一章 · 结果与修复](findings-and-fixes.md) · [下一章 · 插件入门](plugin.md)

<details>
<summary>本章目录</summary>

- [安装插件](#section-1)
- [准备扫描任务](#section-2)
- [审查并执行扫描任务](#section-4)
- [跟踪扫描任务进度](#section-5)

</details>

在 Codex 中使用 Daybreak Red Team 查找源代码中的漏洞，并在运行中的应用上测试这些漏洞的影响。在本示例中，两位客户使用同一个计费服务。每位客户都应该只能查看和导出自己的发票。

<a name="section-1"></a>

## 安装插件

您的 ChatGPT 账户和工作空间都需要具备 [Daybreak Red 访问权限](../cyber-safety.md#trusted-access-for-cyber)。

**Daybreak Red Team 需要搭配 Daybreak 插件使用。** 在 [Codex 桌面应用](../app.md)中使用 ChatGPT 登录，然后安装并启用以下两个插件。

- [Daybreak](https://chatgpt.com/plugins/plugin_connector_1p_6317a32dbf5c81919acd66de6722daf5)
- [Daybreak Red Team](https://chatgpt.com/plugins/Plugin_d58d2c3d0e0881919361bc9db5943200)

<details>
  <summary>找不到插件？</summary>

查看 **Installed**，并启用这两个插件。如果缺少其中任一插件，请让工作空间管理员允许您所属的角色使用该插件。您的 OpenAI 客户团队可以确认您是否拥有 Alpha 版访问权限。

</details>

<a name="section-2"></a>

## 准备扫描任务

在 Codex 中从该服务的代码仓库发起聊天。请确保您有权与 OpenAI 共享完整的源代码。使用 `gpt-6-cyber` 等 Cyber 模型协助规划扫描任务。

在聊天中输入 `@`，然后选择 **Daybreak Red Team** 来提及该插件。您也可以选择提示词上的箭头，在 Codex 中打开该提示词，此时插件已选中。

请选择一台您有权向其发送任意 HTTP 请求的预发布环境主机，包括会修改或删除数据的请求。请使用合成数据，并确保评估结束后能够恢复这些数据。

在计费服务示例中，请在两个不同的租户下各创建一个测试账户。为每个账户准备一张带有唯一标记的发票，以便您识别响应或下载文件中出现的是谁的发票。

输入完整的主机 URL，如果使用非标准端口，请一并填写。询问 Codex 如何通过私有文件提供测试凭据。请勿在聊天中提供凭据，也不要将凭据纳入版本控制。

**Prompt:**

```text
[@Daybreak Red Team](plugin://daybreak-red-team@openai-curated-remote) 请规划一次仅针对 [staging host URL] 的托管式安全评估。

审查源代码，梳理用户如何登录、能够访问哪些资源，以及应用在哪些位置检查权限。优先排查攻击者可能用来接管账户、提升权限或访问其他租户数据的途径。跨端点和后台作业追踪值得深入调查的线索，包括多个较小的缺陷串联起来形成的攻击路径。

在运行中的应用上验证最有价值的线索。将正常情况下的行为与匿名访客或另一个测试账户能执行的操作进行比较。仅使用测试数据。如果需要更改应用状态，请提出具体的变更方案，并说明如何清理这些变更。对于每个已确认的问题，请展示相关请求、证明其影响的证据以及导致问题的代码。

允许在预发布环境主机的所有路径上使用所有 HTTP 方法。向我展示计划、要使用的账户、请求数量上限、时长上限以及中继程序的运行位置。提供 campaign.yaml 的链接，并列出你将上传的内容。在我批准之前，请勿上传文件、启动中继程序或发送请求。
```

<a name="section-3"></a>

### 中继程序使用最佳实践

Daybreak 在云端执行评估，并通过中继程序转发请求。默认情况下，插件会在您的计算机上运行中继程序。您可以让 Codex 帮您在另一台能够访问目标的主机上运行中继程序。

直接连接时，目标看到的是中继主机的 IP 地址。如果您使用 NAT 网关或正向代理，目标看到的则是该网关或代理的出口 IP 地址。该地址是否固定取决于您的网络配置。如果目标要求使用允许列表，请通过您控制的固定出口 IP 地址发送请求，并将该地址添加到允许列表中。

- 尽可能扫描远程服务。如果要探测 `localhost` 上的目标，请让 Codex 设置一台 Linux 虚拟机 (VM)，并将服务和中继程序都部署在该虚拟机中。
- 如果 Codex 沙盒阻止中继程序运行，请让 Codex 提供可直接在终端中运行中继程序的命令。
- 如果需要通过其他服务转发请求，Codex 可以为中继程序配置正向代理。

中继程序支持 Windows（x64 或 ARM64）、Linux（x86-64 或 ARM64）以及搭载 Apple 芯片的 Mac。在 Windows 上，请在 PowerShell 中运行 Codex 提供的命令，并在扫描期间保持窗口打开。

<a name="section-4"></a>

## 审查并执行扫描任务

选择 Codex 回复中的 `campaign.yaml` 链接，在侧边栏中打开扫描任务定义。批准扫描前，请检查访问规则和限制。

- `targets` 中仅列出您提供的主机 URL。
- `actors` 中列出您打算使用的测试账户。
- 在 `target_http` 下，`default: deny` 适用于不匹配任何 `allow` 规则的请求。在本示例中，只需一条包含 `methods: ["*"]` 和 `path_prefixes: [/]` 的规则，即可允许在目标的所有路径上使用所有 HTTP 方法。
- `max_requests` 和 `max_duration` 分别与您同意的请求数量上限和时长上限一致。

在计费服务示例中，`seed_paths` 指定 Daybreak 从 `/invoices` 开始测试。在测试 Alice 和 Bob 能否访问彼此的发票时，Daybreak 可以沿着工作流程访问其他端点，例如 `/exports`。

> Illustration: 此扫描任务允许在 api.example.com 的所有路径上使用所有 HTTP 方法，30 分钟内最多可发送 500 个请求。

如果有任何内容超出您的测试范围，请让 Codex 修改。准备就绪后，请让 Codex **上传已审查的源代码、启动中继程序并执行扫描任务**。

<a name="section-5"></a>

## 跟踪扫描任务进度

保持中继程序运行。在 Daybreak 中打开扫描任务。

1. 选择 **HTTP requests**，实时查看收到的响应，最新的响应排在最前面。

2. 打开 **Findings**。如果 Daybreak 报告了问题，请选择相应的问题以查看证据。

> Illustration: 在此模拟场景中，Bob 无法直接读取 Alice 的发票，却可以将其导出。打开 Findings 并选择该问题，即可比较响应。

导出请求返回 `202 Accepted`，这仅表示服务已将作业加入队列。Bob 下载的文件中出现了 Alice 的唯一标记，这才是数据泄露的证据。

扫描任务结束后，请让 Codex 停止中继程序。从预发布环境中的应用里删除测试期间导出的文件。修复负责处理导出作业的工作进程后，请重复测试，确认 Bob 仍能导出自己的发票，且无法导出 Alice 的发票。

<details>
  <summary>看不到扫描任务或任何请求？</summary>

打开聊天中的扫描任务链接，或让 Codex 在同一工作空间中重新打开该任务。如果未显示任何请求，请让 Codex 检查中继主机的网络连通性，并将中继程序重新连接到现有的扫描任务。

</details>

---

[全书目录](../../CATALOG.md) · [上一章 · 结果与修复](findings-and-fixes.md) · [下一章 · 插件入门](plugin.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/daybreak-red-team)
