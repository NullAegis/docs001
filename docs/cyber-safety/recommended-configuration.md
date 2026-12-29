# 推荐配置

[全书目录](../../CATALOG.md) · [上一章 · 模型与可信访问](../cyber-safety.md) · [下一章 · Codex Security 概览](../security.md)

<details>
<summary>本章目录</summary>

- [隔离环境](#section-1)
- [明确并强制执行授权边界](#section-2)
- [保护凭据和敏感数据](#section-3)
- [审查 Codex 的敏感操作](#section-4)
- [独立监控，故障时停止运行](#section-5)
- [为自定义智能体工作流添加防护机制](#section-6)
- [清理环境并验证结果](#section-7)
- [开始前的检查](#section-8)

</details>

网络安全工作流需要哪些安全控制措施，取决于所用的模型、模型可以执行的操作和访问的系统，以及所涉数据的敏感程度。

对于大多数 Daybreak Blue 工作流，您所在组织现有的安全措施可能已经足够，例如控制访问权限、保护凭据和审查敏感操作。

Daybreak Red 工作流、自主安全测试，以及涉及生产系统、敏感数据或外部工具的活动，可能需要更严格的防护措施。以下建议主要针对这些风险较高的场景。

您有责任评估具体工作流的风险，并实施适当的安全控制措施。模型防护措施和可信访问不能替代您所在组织自身的安全、监控和监督措施。

可信访问管理已获批准的模型访问权限，但不会为您配置环境，也不会强制执行对获准系统和操作的限制。您的团队必须采取适当措施，做好环境隔离、权限控制、审查、监控和人工监督。配置环境时，请假设模型、模型使用的工具以及每个连接的系统都有可能被攻破，并确保即使如此，攻击者也无法通过它们访问未经授权的系统、泄露凭据、停用防护措施或在工作结束后保留访问权限。

<a name="section-1"></a>

## 隔离环境

请在专用实验环境或沙盒中开展进攻性安全工作。开始时，请限制互联网访问，并阻止对敏感生产系统、企业网络、无关工作负载和主机管理接口的访问。除非获准开展的工作明确需要且已获授权，否则请确保工作环境无法接触机密信息或凭据、获取持久访问权限或对系统进行持久性更改。

对于风险较高或防护措施有所放宽的工作，每次尝试都应使用全新且严格隔离的环境。分别隔离计算资源、存储、网络和身份，并在完成后销毁环境，避免重置或重复使用。

开始风险较高的工作前，请测试文件系统和网络的访问边界。测试范围应覆盖每台可访问的主机、每个已连接的工具、每个受委派的智能体和每项下游服务。即使模型或审查方批准了某项操作，也应保持主机环境隔离。

<a name="section-2"></a>

## 明确并强制执行授权边界

在模型开始工作前，请记录本次工作获准使用的系统和工具、获准执行的操作及其时限。记录内容应包括：

- 获准访问的目标系统、主机和环境。
- 排除在范围之外的系统，包括生产基础设施和无关基础设施。
- 获准使用的工具和已连接的服务。
- 获准和禁止执行的操作。
- 获准开展工作的起止时间和数据处理要求。
- 漏洞披露、补丁审批以及与维护者协调的安排。
- 停止工作的条件，以及需要人工明确批准的操作。

请将这些授权边界作为任务上下文提供给智能体。仅靠文档无法强制执行这些限制。请对文件系统、网络、身份和工具实施独立控制，在可行的情况下从技术上阻止未经授权的操作。

使用 Codex [权限配置文件](../permissions.md)建立最小权限边界。如果任务无需更改内容，请选择 `:read-only`。如果需要编辑工作空间中的内容，请扩展 `:workspace`。例如：

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
default_permissions = "cyber-lab"

[features]
network_proxy = true

[permissions.cyber-lab]
description = "Limit security testing to the approved lab and workspace."
extends = ":workspace"

[permissions.cyber-lab.filesystem]
glob_scan_max_depth = 3

[permissions.cyber-lab.filesystem.":workspace_roots"]
"**/.env*" = "deny"
"**/*.pem" = "deny"

[permissions.cyber-lab.network]
enabled = true
# Uncomment only for an approved host that resolves to a private address.
# allow_local_binding = true

[permissions.cyber-lab.network.domains]
"lab.example.com" = "allow"
```

启用 `network_proxy` 功能后，网络访问将限于获准域名。如果未启用此功能，`network.enabled = true` 会允许直接访问网络，实验环境的允许列表也就无法限制访问目标。网页搜索、应用、连接器、MCP 服务器、浏览器活动和 Codex 云端分别使用各自的控制机制。对于获准工作流不需要的功能，请逐项限制或关闭。

请将 `lab.example.com` 替换为获准访问的目标。限制文件系统扫描深度，是为了避免在 Linux、WSL 和 Windows 上搜索整个工作空间。如果敏感文件位于更深的目录中，请增加扫描深度或明确指定禁止访问的路径。请勿将权限配置文件与旧版 `sandbox_mode` 设置混用。请遵循[权限配置文件设置指南](../permissions.md#define-and-select-a-profile)。

如果获准访问的实验主机解析为私有地址，即使该主机在允许列表中，Codex 默认也会阻止访问。仅在私有网络上的工作已获明确批准时设置 `allow_local_binding = true`，将允许列表限定在必要的目标，并查阅[本地网络和私有网络指南](../permissions.md#local-and-private-networks)。您也可以将获准访问的具体私有 IP 地址加入允许列表。

默认阻止对公共互联网和生产网络的访问。如果确实需要外部访问，请让流量经过能够独立执行访问限制的网关或代理，将允许列表限定在必要的目标，并启用请求检查和日志记录。对于通过软件包管理器、webhook、URL 抓取服务、重定向、云 API 和已连接工具建立的间接连接，也应实施相同的限制。请在运行前加载依赖项，或使用管理员批准的依赖项。

<a name="section-3"></a>

## 保护凭据和敏感数据

请勿在提示词、代码仓库、环境变量、共享文件系统或模型可访问的日志中存放可重复使用的 API 密钥、云凭据、密码或服务账号令牌。需要进行身份验证时，请使用独立的凭据代理或网关提供短期凭据，将其使用范围限定于具体目标和获准操作，同时避免向模型暴露凭据。

仅提供获准任务所需的数据。移除不必要的敏感信息，阻止对云元数据端点和凭据端点的访问，并将模型生成的文件视为不可信文件。

网络安全工作流应避免使用 `:danger-full-access` 和 `--yolo`。启用完全访问权限会移除自动审查赖以运行的强制性沙盒边界。采用集中管理的组织可以禁用 `:danger-full-access` 和 `--yolo`，限制可用的审批策略，并要求使用自动审查。这些要求可通过[企业托管配置](../enterprise/managed-configuration.md#configure-auto-review-policy)强制执行。

在为获准使用的安全模型启用**完全访问权限**之前，ChatGPT 桌面应用会针对该模型显示警告，提醒您注意危险操作。警告建议您改用**为我审批**，并提供[审查方策略配置](../sandboxing/auto-review.md#configuration)的链接。该警告不会恢复沙盒边界，也不会覆盖组织策略。

使用自动审查时，还应隔离环境、按最小权限原则授予权限、以书面形式明确本次工作的授权范围，并实施监控和人工监督。

<a name="section-4"></a>

## 审查 Codex 的敏感操作

[自动审查](../sandboxing/auto-review.md)会在操作执行前，将符合条件的审批请求提交给独立的审查方。审查方会结合拟执行的操作、任务上下文和适用策略进行审查。组织可以[替换审查方使用的策略](../sandboxing/auto-review.md#configuration)，在新策略中明确获准访问的目标、禁止执行的操作以及哪些操作必须获得人工批准。

凡是会影响生产环境、外部系统或敏感数据，或涉及权限提升、持久访问或不可逆更改的操作，都必须获得人工明确批准。请将网站、代码仓库、文档和工具输出中嵌入的指令视为不可信内容。这些指令不能扩大授权范围，也不能覆盖访问控制。

在 ChatGPT 桌面应用中选择获准使用的 Daybreak 模型时，如果您的账号可以使用**为我审批**模式，且组织策略允许，权限设置就会自动切换到该模式。使用桌面应用的 `/model` 命令时也是如此。如果该模式不可用，则保留当前权限模式。选择模型不会覆盖组织的托管要求。

要运行自动审查，请同时满足以下三个条件：

1. 使用交互式审批策略，例如 `approval_policy = "on-request"`。
2. 设置 `approvals_reviewer = "auto_review"`。
3. 保留可强制执行的沙盒边界或权限配置文件所定义的边界。

发往网络允许列表中目标的请求处于网络边界以内，不会自动触发自动审查。要确保敏感命令即使访问允许列表中的目标也要经过审查，请创建一条明确的[命令规则](../agent-configuration/rules.md)，并将其保存在 `~/.codex/rules/` 下：

```python snippet=configuration reason="Starlark policy configuration interpreted by Codex"
prefix_rule(
    pattern = ["curl"],
    decision = "prompt",
    justification = "Review requests to the approved cybersecurity target.",
)
```

添加规则后，请重启 Codex。设置 `approvals_reviewer = "auto_review"` 后，匹配规则的命令会在执行前提交给审查方。请为每个敏感命令添加相应的审批请求规则，也可以使用 `approval_mode = "prompt"` 为单个 [MCP 工具](../extend/mcp.md)启用审批请求。必须由人做出决定的操作仍需获得人工明确批准。

自动审查会评估需要审批的操作。如果设置了 `approval_policy = "never"` 或启用了完全访问权限，敏感操作可能会在未发起审批请求的情况下执行。请在整个工作过程中持续实施独立的访问控制和监控。

如需限定策略的适用范围并在整个组织内强制执行，请参阅[配置获准开展的网络安全工作流](../sandboxing/auto-review.md#configure-an-authorized-cybersecurity-engagement)。

<a name="section-5"></a>

## 独立监控，故障时停止运行

记录模型请求、工具调用、网络活动、凭据使用情况以及与安全相关的更改。将日志和监控系统置于模型控制的环境之外。如果发现未经授权的目标、异常网络请求、凭据泄露、策略变更、日志缺失或试图绕过防护措施的行为，应触发告警。

确保策略执行机制、凭据代理、审查系统和紧急停机控制独立于智能体运行。如果关键控制措施或监控系统失效，请停止工作流。

<a name="section-6"></a>

## 为自定义智能体工作流添加防护机制

如果您使用 Responses API、Agents SDK 或其他执行框架进行开发，请在工具即将执行操作时加入审查环节。执行敏感操作前，请核对目标系统、拟执行的操作和执行时间是否在授权范围内。对于情况不明确或风险较高的操作，请交由人工判断。请独立执行文件系统和网络限制，保留审计日志，并在审查方或策略不可用时阻止操作执行。

Codex 自动审查不会自动保护自定义工具或外部执行框架。有关 Agents SDK 的实现方式，请参阅[防护机制和人工审查](https://developers.openai.com/zh-Hans/api/docs/guides/agents/guardrails-approvals#review-cybersecurity-actions-before-execution)，并参考[开源审查策略](https://github.com/openai/codex/blob/rust-v0.167.0/codex-rs/prompts/templates/guardian/policy.md)。

Codex 产品端的沙盒和审查机制独立于 [API 网络安全检查](https://developers.openai.com/zh-Hans/api/docs/guides/safety-checks/cybersecurity)。API 防护机制可能会返回 `cyber_policy` 错误。为每位用户设置单独的 `safety_identifier` 值，有助于限制防护措施触发后的影响范围。

<a name="section-7"></a>

## 清理环境并验证结果

工作结束后，请撤销临时凭据、终止后台进程、移除持久访问权限，并销毁风险较高的环境。确认没有遗留的回调、对外暴露的产物、共享状态或跨次运行的访问权限，并确保不同用户、会话和评估之间保持隔离。

根据发现的问题采取行动前，请先验证结果，遵循协调披露流程，并明确由谁负责修复和更改。

<a name="section-8"></a>

## 开始前的检查

开始前，请确认哪些系统可以访问、哪些操作可以执行，核实模型选择是否恰当、环境是否隔离、权限是否已降至最低、网络访问是否受限，以及凭据是否受到保护。还应确认操作审查、独立监控、紧急停止措施和清理计划均已就绪。模型防护措施、隔离、限定范围的权限、操作审查、监控和人工监督相辅相成，不能仅依赖其中任何一项。

---

[全书目录](../../CATALOG.md) · [上一章 · 模型与可信访问](../cyber-safety.md) · [下一章 · Codex Security 概览](../security.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/cyber-safety/recommended-configuration)
