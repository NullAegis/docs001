# 自动审核

[全书目录](../../CATALOG.md) · [上一章 · 沙箱](../sandboxing.md) · [下一章 · Windows 沙箱](../windows/windows-sandbox.md)

<details>
<summary>本章目录</summary>

- [选择自动审查](#section-1)
- [自动审查的工作原理](#section-2)
- [何时触发自动审查](#section-3)
- [自动审查会阻止哪些操作](#section-4)
- [审查智能体能看到哪些信息](#section-5)
- [拒绝请求与故障处理](#section-6)
- [配置](#section-7)
- [配置已获授权的网络安全项目](#section-8)
- [在保持安全性的前提下减少审查次数](#section-9)
- [局限性](#section-10)

</details>

启用**代我审批**后，Codex 可以继续工作，无需每次审批都打断您。独立的 AI 审查智能体会检查拟执行的操作会产生什么影响、是否符合您的请求，以及工作空间策略是否允许该操作。如果审查智能体批准了请求，Codex 就会继续工作。如果请求被拒绝，Codex 可以尝试更安全的方法，或暂停并征求您的意见。

在 ChatGPT 桌面应用中，Codex 默认使用**代我审批**。如果您已选择审批设置，或有适用于您的工作空间审批策略，现有设置将保持不变。对于各类 ChatGPT 套餐，符合条件的自动审查检查均不计入 Codex 用量限额。

<a name="section-1"></a>

## 选择自动审查

在桌面应用中，打开编辑器下方的权限控件，查看当前聊天的权限模式。选择**代我审批**以使用自动审查，或选择**请求审批**以自行审查请求。采用标准工作空间设置时，这两种模式使用相同的沙盒。

如果找不到**代我审批**，请按照[权限故障排查步骤](../reference/troubleshooting.md#approve-for-me-is-missing-or-disabled)进行排查。

如果看到**是否允许 Codex 审批请求？**，请选择 **Yes, allow** 以使用自动审查，或选择**取消**以继续自行审查请求。

工作空间管理员可以[设置默认选项、指定必须使用的审查方，或自定义审查方的规则](../enterprise/managed-configuration.md#configure-auto-review-policy)。

除非您的配置或托管策略指定了其他审查方，否则 CLI 会要求您自行审查请求。要使用自动审查，请设置 `approvals_reviewer = "auto_review"`，并选用符合条件的交互式审批策略，例如 `approval_policy = "on-request"`。细粒度审批策略也可以发送其允许的类别的请求。如果设置了 `approval_policy = "never"`，Codex 就不会向审查智能体发送交互式审批请求。

<a name="section-2"></a>

## 自动审查的工作原理

假设您要求 Codex 运行项目测试。如果沙盒和规则已允许执行某条测试命令，Codex 就可以直接运行该命令。如果测试需要下载缺少的依赖项，且访问网络需要审批，审查智能体可以检查下载来源以及此次下载与您请求的关系。如果有明确的网络拒绝规则适用于此次下载，下载仍会被阻止。

在桌面应用中，您可以查看聊天中的相应操作，了解审查结果，例如**自动审查已批准**或**自动审查已拒绝**。审查智能体也可能出错。请保留沙盒和工作空间的限制，并检查敏感任务的执行结果。

<a name="section-3"></a>

## 何时触发自动审查

沙盒、命令规则和工具设置共同决定哪些操作需要审批。大多数已获授权的操作无需单独审查即可执行。对于某些已授予的权限，Codex 每次使用时仍须接受检查。以下操作可能触发自动审查。

- 请求提升沙盒权限的 shell 或 exec 工具调用。
- 匹配[命令规则](../agent-configuration/rules.md)且该规则设置了 `decision = "prompt"` 的命令，包括在沙盒内运行的命令。
- 发往需要审批的目的地的网络请求。
- 编辑允许写入的根目录之外的文件。
- 根据工具注解或所配置的审批模式需要审批的 MCP 或应用工具调用。

计算机使用功能的应用级访问权限提示会直接显示给用户。符合条件的计算机使用工具调用可以单独触发自动审查。

<a name="section-4"></a>

## 自动审查会阻止哪些操作

自动审查可以阻止可能危及数据或系统安全的操作。

- 将私有数据、机密信息或凭据发送到不可信的目的地。
- 探查凭据、令牌、Cookie 或会话数据。
- 削弱整个系统的安全防护，或让防护措施一直处于停用状态。
- 进行可能造成不可逆损害的破坏性更改。

有关默认规则及其自定义方法，请参阅[配置](auto-review.md#configuration)。

<a name="section-5"></a>

## 审查智能体能看到哪些信息

审查智能体会看到审批请求的完整内容和一份简短的交互记录。其中通常包括您的消息、助手已展示的进展更新，以及相关工具调用及其结果。记录中不包含助手的隐藏推理过程。审查智能体还可以执行只读检查，例如在批准删除某个目录之前查看该目录的内容。

<a name="section-6"></a>

## 拒绝请求与故障处理

当审查智能体拒绝某项操作时，Codex 会收到拒绝理由及相应指令，要求它尝试更安全的方法，或停止并询问您。Codex 不得绕过拒绝决定。如果审查超时，操作就不会执行。仅凭超时无法断定操作不安全。

对于大多数模型，如果本轮交互中连续出现 3 次拒绝，或本轮最近 50 次审查中有 10 次拒绝，Codex CLI 就会中断本轮交互。对于指定用于网络安全工作的模型，CLI 会在首次拒绝时中断本轮交互。

只要一次审查的结果不是拒绝，连续拒绝计数就会清零。拒绝次数达到上限时，Codex 会显示警告并停止本轮交互。

在 CLI 中运行 `/approve`，打开**自动审查拒绝记录**。从该任务最近的 10 条拒绝记录中选择一条，即可批准在相同上下文中重试该项具体操作一次。审查智能体会考虑您的授权，但如果策略要求拒绝重试，它仍可拒绝此次重试。

<a name="section-7"></a>

## 配置

[审查模板](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/prompts/templates/guardian/policy_template.md)规定了审查智能体应如何评估操作。Codex 会将安全策略插入模板，并单独指定响应格式。如果审查模型提供默认策略，CLI 就会使用该策略。否则，CLI 会使用[内置策略（`policy.md`）](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/prompts/templates/guardian/policy.md)。

要替换默认策略，请先完整复制您要修改的策略。如果使用内置默认策略，请复制 `policy.md` 的全部内容。修改需要调整的规则，然后将修改后的全文写入本地的 `[auto_review].policy` 或托管的 `guardian_policy_config`。替换时省略的规则将不再生效。Codex 仍会使用审查智能体的模板和响应格式。

托管的 `guardian_policy_config` 优先于本地的 `[auto_review].policy`。Codex 会忽略空白的策略值。

有关如何为整个组织进行设置，请参阅[配置自动审查策略](../enterprise/managed-configuration.md#configure-auto-review-policy)。

<a name="section-8"></a>

## 配置已获授权的网络安全项目

在 ChatGPT 桌面应用中选择 Daybreak 专用安全模型时，如果您的账号可以使用**代我审批**模式，且组织策略允许，权限控件就会自动切换到该模式。通过桌面应用的 `/model` 命令选择模型时也是如此。如果该模式不可用，当前权限模式将保持不变。无论选择哪个模型，都必须遵守组织的托管要求。

为专用安全模型启用**完全访问权限**之前，ChatGPT 桌面应用会针对该模型显示危险操作警告。警告会建议您改用**代我审批**，并提供[审查策略配置](auto-review.md#configuration)链接。这条警告不会恢复沙盒边界，也不会覆盖组织策略。

对于已获授权的安全工作，请结合使用自动审查、书面界定的项目范围，以及遵循最小权限原则的[权限配置文件](../permissions.md)。请使用获准的实验环境目标，记录获准执行的操作及项目起止时间。除非明确获得授权，否则生产系统、无关主机、凭据和持久性更改均不在项目范围内。

以下本地 `config.toml` 示例会启用自动审查，并选用工作空间权限配置文件。

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
default_permissions = ":workspace"
```

请使用独立的文件系统规则和网络规则强制限制可访问的目标。以下托管的 `requirements.toml` 示例要求使用自动审查，并限制可用的权限配置文件。

```toml
allowed_approval_policies = ["on-request"]
allowed_approvals_reviewers = ["auto_review"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
default_permissions = ":workspace"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
# ":danger-full-access" is omitted, so it is denied.
```

`allowed_permission_profiles` 控制当前可用的权限配置文件。`allowed_sandbox_modes` 也能阻止仍使用旧版 `sandbox_mode` 的部署启用完全访问权限。

请保留 `approval_policy = "on-request"` 或其他符合条件的交互式审批策略，并确保沙盒边界能够强制执行。如果使用 `approval_policy = "never"`、`:danger-full-access` 或 `--yolo`，操作可能不会产生跨越沙盒边界的审批请求，因而不会进入审查流程。

访问允许列表中的网络目的地本身不会触发审查。如果沙盒内的操作仍须交由审查智能体处理，请添加明确的[命令规则](../agent-configuration/rules.md)并设置 `decision = "prompt"`，或将敏感的 MCP 工具设为需要审批。

有关模型访问、项目设置和自定义智能体工作流，请参阅[模型与可信访问](../cyber-safety.md)和[推荐配置](../cyber-safety/recommended-configuration.md)。如果您使用自定义 API 或 Agents SDK 执行框架，请参阅[防护措施与人工审查](https://developers.openai.com/zh-Hans/api/docs/guides/agents/guardrails-approvals#review-cybersecurity-actions-before-execution)。

<a name="section-9"></a>

## 在保持安全性的前提下减少审查次数

如果日常任务反复需要审批，请检查这些任务使用了哪些文件和命令。只调整完成这些任务所需的访问权限。

- 添加范围尽可能小的 [`writable_roots`](../config-file/config-advanced.md#approval-policies-and-sandbox-modes)，涵盖临时工作目录或您明确需要使用的相邻代码仓库。
- 添加范围明确的[前缀规则](../agent-configuration/rules.md)。优先使用 `["cargo", "test"]` 或 `["pnpm", "run", "lint"]` 这类精确的命令前缀，避免使用 `["python"]` 或 `["curl"]` 这类宽泛的匹配模式。过于宽泛的规则往往会让自动审查所要守护的边界失效。对于网络安全模型，CLI 会忽略 `allow` 前缀规则，但仍会执行 `prompt` 和 `forbidden` 规则。

自动审查的会话记录默认保存在 `~/.codex/sessions` 中。更改策略或权限之前，您可以让 Codex 分析其中的历史请求。

<a name="section-10"></a>

## 局限性

自动审查仅评估符合条件的审批请求。审查智能体可能会误解您的意图或漏掉风险，尤其是在任务涉及不可信内容时。请保留沙盒限制、监控措施和工作空间策略。

有关这项研究的依据和已发布的评估结果，请参阅[对齐研究团队关于自动审查的文章](https://alignment.openai.com/auto-review/)。

---

[全书目录](../../CATALOG.md) · [上一章 · 沙箱](../sandboxing.md) · [下一章 · Windows 沙箱](../windows/windows-sandbox.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/sandboxing/auto-review)
