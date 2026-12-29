# 安全审查

[全书目录](../../CATALOG.md) · [上一章 · Codex Security 概览](../security.md) · [下一章 · Daybreak 设置](setup.md)

<details>
<summary>本章目录</summary>

- [开始之前](#section-3)
- [在 Daybreak 中启用 PR 审查](#section-4)
- [配置 Codex Security 审查](#section-5)
- [添加威胁模型上下文](#section-6)
- [设置报告阈值](#section-7)
- [请求 Codex Security 审查](#section-8)

</details>

ChatGPT Enterprise、Business、Edu 和 Pro 客户可以使用 Codex Security 审查。Plus 套餐不支持此功能。安全审查会消耗套餐内的 Codex 用量或 ChatGPT 额度。

您可以使用安全审查检查 GitHub pull request 的代码变更及相关代码，查找安全问题。审查时，Codex 会参考已配置的威胁模型上下文或安全指南，并发布达到报告阈值的问题。

[代码审查](../third-party/github.md)在常规审查中也可能报告安全问题，因此两种审查可能会报告同一个问题。

<a name="section-3"></a>

## 开始之前

要配置 Codex Security 自动审查，您需要满足以下条件：

- 您的工作空间有权使用 Codex Security 审查
- 您已设置 [Codex 云端](../cloud.md)并连接 GitHub 代码仓库
- 您在 GitHub 上拥有配置该代码仓库所需的推送权限或管理员权限

您可以在扫描代码仓库之前启用审查。

<a name="section-4"></a>

## 在 Daybreak 中启用 PR 审查

1. 打开 **Daybreak**，在欢迎界面选择**设置 PR 审查**。
2. 如果系统提示您连接 GitHub 组织，请按提示完成连接。选择要让 Daybreak 审查的代码仓库。
3. 选择**启用 PR 审查**。此后，每当有人在这些代码仓库中创建 pull request，Daybreak 就会对其进行检查。

> Illustration: PR 审查设置界面，已选中 reporting-api 代码仓库，界面上显示“启用 PR 审查”按钮。

<a id="configure-security-review"></a>

<a name="section-5"></a>

## 配置 Codex Security 审查

代码仓库设置适用于**审查**策略涵盖的所有 pull requests。如果代码仓库遵循个人偏好设置，您的个人设置就会应用于您发起的 pull requests。

1. 前往 [Codex 设置](https://chatgpt.com/settings/code-review)，选择一个代码仓库。
2. 在**审查安全漏洞**下，开启**自动安全审查**。
3. 在**审查**中选择要对哪些 pull requests 运行 Codex Security 审查：
   - **遵循个人偏好设置**允许每位贡献者在自己的 Codex Security 审查设置中选择启用审查。
   - **所有 PR** 适用于代码仓库中的每个 pull request。
   - **团队 PR**（如可用）适用于由您的 ChatGPT 工作空间成员发起的 pull requests。成员资格以 ChatGPT 工作空间为准，与 GitHub 团队无关。
4. 在**触发条件**中选择何时运行 Codex Security 审查：
   - **创建 PR 时**会在创建 pull request 时独立运行安全审查。
   - **每次推送时**会在推送新提交后独立运行安全审查。
   - **每次运行代码审查时**要求启用代码审查，并在运行代码审查的同时运行 Codex Security 审查。

连接其他贡献者的 GitHub 账户或为其启用个人审查，都不会对您的 pull requests 额外触发一次审查。根据**触发条件**的设置，后续推送可能会再次触发审查。您也可以手动请求审查。

<a name="section-6"></a>

## 添加威胁模型上下文

您可以配置威胁模型，让 Codex 了解应用的资产、信任边界、安全假设以及该代码仓库特有的风险。如果代码仓库已有 Codex Security 扫描配置，您可以使用其中的[威胁模型](threat-model.md)。否则，请提供已提交到代码仓库的威胁模型文件的路径。如果您未指定来源，Codex 会在每次审查时重新生成威胁模型。

<a name="section-7"></a>

## 设置报告阈值

默认情况下，Codex Security 自动审查会报告严重程度为**高危**和**严重**的问题，手动请求的审查会报告严重程度为**中危**、**高危**和**严重**的问题。您可以分别设置自动审查和手动审查所报告问题的最低严重程度，也可以为特定路径设置单独的阈值。

发布到 pull request 上的问题与该 pull request 在 GitHub 上的可见范围相同。任何能查看该 pull request 的人都能看到这些问题。公开代码仓库中的 pull requests 以及工作空间以外的贡献者发起的 pull requests 也遵循这一规则。报告阈值决定 Codex 会将哪些问题发布到 GitHub。完整的 Codex Security 审查报告保存在 Codex 中。

<a id="request-a-security-review"></a>

<a name="section-8"></a>

## 请求 Codex Security 审查

要手动请求 Codex Security 审查，请在 pull request 中添加以下评论：

`@codex security review`

审查进行期间，Codex 会给这条评论添加表情回应，随后直接在 pull request 上发布达到手动审查报告阈值的问题。打开关联的 Codex 任务，选择**安全报告**选项卡，即可查看完整报告，其中包括问题的严重程度、攻击路径、支持证据、验证情况和修复建议。如果没有问题达到报告阈值，Codex 就不会在 pull request 上发布任何问题。如果评论区没有审查结果，请先查看任务状态和完整报告，再判断审查是否已完成且未发现问题。

---

[全书目录](../../CATALOG.md) · [上一章 · Codex Security 概览](../security.md) · [下一章 · Daybreak 设置](setup.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/security-review)
