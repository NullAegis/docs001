# GitHub 拉取请求

[全书目录](../../CATALOG.md) · [上一章 · 代码审查](../code-review.md) · [下一章 · GitLab 合并请求](gitlab.md)

<details>
<summary>本章目录</summary>

- [开始之前](#section-1)
- [设置 Codex 代码审查](#section-2)
- [请求 Codex 审查](#section-3)
- [启用自动审查](#section-4)
- [自定义 Codex 的审查内容](#section-5)
- [安全审查](#section-6)
- [排查代码审查问题](#section-9)

</details>

您可以使用 Codex 代码审查为 GitHub Pull Request 增加一轮有针对性的审查。Codex 会检查 Pull Request 中的代码差异，遵循代码仓库中的指引，并通过 GitHub 的标准代码审查功能发表意见，重点指出严重问题。安全审查目前处于研究预览阶段，可以更深入地检查 Pull Request 中潜在的安全问题。

[Watch: Codex 代码审查演示](https://www.youtube.com/watch?v=HwbSWVg5Ln4)

<a name="section-1"></a>

## 开始之前

请确认您已具备以下条件：

- 已将 GitHub 代码仓库连接到 Codex。如需设置旧版集成，请参阅 [Codex 云端（旧版）](../environments/cloud-environment.md)。
- 可以访问 [Codex 代码审查设置](https://chatgpt.com/settings/code-review)。
- 如果您希望 Codex 遵循该代码仓库专用的审查指引，请准备一个 `AGENTS.md` 文件。

<a name="section-2"></a>

## 设置 Codex 代码审查

要配置自动审查，您需要先将 GitHub 代码仓库连接到 Codex，并拥有该代码仓库的推送权限或管理员权限。

1. 将您的 GitHub 代码仓库连接到 Codex。
2. 打开 [Codex 设置](https://chatgpt.com/settings/code-review)。
3. 选择您的代码仓库，然后开启**自动审查**。该选项位于**审查代码**下。

> Illustration: Codex 设置页面显示代码仓库列表和个人自动审查开关

<a name="section-3"></a>

## 请求 Codex 审查

1. 在 Pull Request 的评论中输入 `@codex review`。
2. 等待 Codex 用 👀 表情回应并发表审查意见。

> Illustration: 包含 @codex review 的 Pull Request 评论

Codex 会像团队成员一样，在 Pull Request 上发表审查意见。在 GitHub 中，Codex 只标记 P0 和 P1 级别的问题，让审查意见聚焦于高优先级风险。

> Illustration: Codex 审查 Pull Request 的示例

<a name="section-4"></a>

## 启用自动审查

要为您的 Pull Request 启用自动审查，请开启**自动审查**。该选项位于**个人偏好设置**下，可在 [Codex 设置](https://chatgpt.com/settings/code-review)中找到。通过**审查触发条件**选择何时运行审查。此设置适用于已启用代码审查的代码仓库，无需发表 `@codex review` 评论。

<a name="section-5"></a>

## 自定义 Codex 的审查内容

Codex 会在您的代码仓库中查找 `AGENTS.md` 文件，并遵循适用的代码审查规则。在这些文件中，找到目录位置最接近相关代码的那个文件，并在其中添加 `## Code Review Rules` 小节。必要时，可使用 `###` 标题将相关检查归为一组。

例如，生成实验报告的服务可以使用以下规则，避免用户接触实验后的行为改变参与比较的群组：

```md
## Code Review Rules

### 实验群组

- 比较各实验组时，不要根据用户接触实验后的行为（包括转化或留存）筛选用户。
  安全做法：根据实验分配或实际曝光情况确定群组，并将转化作为实验结果报告。
```

将适用于整个代码仓库的规则写入根目录的 `AGENTS.md`，将特定服务的规则写入相应子目录中的文件，例如 `services/experiment_reporting/AGENTS.md`。对于每个发生变更的文件，Codex 都会遵循根目录中的指引以及适用于该文件的更具体的指引，因此与该服务无关的变更无需附带该服务的上下文。

先把审查人员经常需要解释的检查项写成两三条简明的规则。编写规则时可以遵循以下原则：

- **聚焦于代码仓库中特有且影响重大的行为。** 说明需要关注的兼容性约束、数据边界或不安全的副作用，以及需要关注的原因。
- **说明安全的做法或例外情况。** 提供足够的上下文，让 Codex 能区分真正的问题和预期行为。
- **明确规则的适用范围，使其长期有效。** 优先描述预期结果，避免依赖可能变化的函数名，并将指引放在靠近相关代码的位置。
- **将机械性检查留给 CI。** 格式检查、静态代码检查等结果确定的检查无需写入审查规则。

打开一个有代表性的 Pull Request，使用 `@codex review` 请求审查。根据审查结果和反馈完善规则。如果某条指引经常引发无关评论，请缩小其适用范围或将其删除。

代码审查规则为 Codex 提供指引，无法替代测试、分支保护或必要的审批。

如果您希望某次审查重点关注特定问题，请在 Pull Request 评论中写明：

`@codex review 请检查数据库迁移中是否存在问题`

<a name="section-6"></a>

## 安全审查

如果您希望特别关注 Pull Request 中的安全问题，可以使用安全审查进行额外检查。安全审查会分析 Pull Request 中的代码差异，结合代码仓库中的相关上下文以及已配置的威胁模型或安全指引，比常规代码审查更深入地检查安全风险。

常规代码审查也能发现与安全相关的问题，因此代码审查与安全审查的结果有时会重叠。

<a name="section-7"></a>

### 设置安全审查

有关更详细的设置说明和配置选项，请参阅[安全审查](../security/security-review.md)。

1. 将您的 GitHub 代码仓库连接到 Codex。
2. 打开 [Codex 设置](https://chatgpt.com/settings/code-review)。
3. 选择您的代码仓库。在**审查安全漏洞**下，开启**自动安全审查**，然后通过**审查**选项指定要审查哪些人提交的 Pull Request。将**触发条件**设为**每次运行代码审查时**，即可让安全审查与代码审查同时运行。

<a name="section-8"></a>

### 请求安全审查

要手动请求安全审查，请在 Pull Request 中发表以下评论：

`@codex security review`

Codex 会在审查期间用表情回应评论，随后直接在 Pull Request 上发布发现的安全问题。打开关联的 Codex 任务，选择**安全报告**选项卡即可查看完整报告。

<a name="section-9"></a>

## 排查代码审查问题

如果 Codex 没有回应或发表审查意见：

- 确认您已在 [Codex 设置](https://chatgpt.com/settings/code-review)中为该代码仓库启用代码审查。
- 确认该 Pull Request 所属的 GitHub 代码仓库已连接到 Codex。
- 在 Pull Request 评论中准确输入触发指令 `@codex review`。
- 对于自动审查，请检查代码仓库设置中的**自动审查**选项，以及**个人偏好设置**中的同一选项。这两处设置均可在 [Codex 设置](https://chatgpt.com/settings/code-review)中找到。确认 Pull Request 事件符合您设置的审查触发条件。

---

[全书目录](../../CATALOG.md) · [上一章 · 代码审查](../code-review.md) · [下一章 · GitLab 合并请求](gitlab.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/third-party/github)
