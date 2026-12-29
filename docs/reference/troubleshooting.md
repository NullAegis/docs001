# 故障排查

[全书目录](../../CATALOG.md) · [上一章 · 桌面宠物](../pets.md) · [下一章 · 功能总览](../features.md)

<details>
<summary>本章目录</summary>

- [常见问题](#section-1)
- [反馈和日志](#section-17)
- [聊天卡住时的恢复方法](#section-18)
- [终端问题](#section-19)
- [环境允许访问网络，但操作被阻止](#section-20)

</details>

<a name="section-1"></a>

## 常见问题

<a name="section-2"></a>

### 侧面板中出现了 Codex 未编辑的文件

如果您的项目位于 Git 代码仓库中，审查面板会根据项目的 Git 状态自动显示更改，其中也包括其他人或工具所做的更改。

在审查面板中，您可以切换查看已暂存和未暂存的更改，也可以将您的分支与 main 分支进行比较。

如果只想查看 Codex 在上一轮所做的更改，请将差异面板切换到**上一轮**视图。

[详细了解如何使用审查面板](../code-review.md)。

<a name="section-3"></a>

### 从侧边栏移除项目

将指针悬停在侧边栏中的项目名称上，点击三点按钮，然后选择**移除**。要恢复项目，请点击**添加新项目**按钮（位于**聊天**旁边）重新添加项目，也可以使用以下快捷键：

<kbd>Cmd</kbd>+<kbd>O</kbd>。

<a id="find-archived-threads"></a>
<a id="find-archived-tasks"></a>

<a name="section-4"></a>

### 查找已归档的聊天

您可以在[设置](codex://settings)中找到已归档的聊天。取消归档后，聊天会重新出现在侧边栏的原位置。

<a name="section-5"></a>

### 在另一台设备上找不到“工作”模式中的对话

- 在每台设备上使用同一账号登录 ChatGPT，进入同一工作空间，然后在 ChatGPT 历史记录中查找该对话。Codex 有单独的历史记录。
- 请工作空间所有者检查工作云端和**允许访问本地计算机**这两项设置是否已在[工作空间权限](../enterprise/cloud-local-access.md#how-to-set-up-local-computer-access)中启用。如果云端策略启用了 `enforce_residency`，就会阻止对本地计算机的访问。
- 如果任务是在启用本地计算机访问权限之前创建的，请在桌面应用中[新建云任务](../use-chatgpt-for-work.md#continue-work-across-devices)。现有任务会保留原有设置。

<a name="section-6"></a>

### 已同步的任务无法使用计算机上的文件或工具

在存有这些文件的计算机上打开 ChatGPT 桌面应用，登录同一工作空间，并让计算机保持在线且连接正常。如果您开始新一轮时计算机处于离线状态，这一轮可能正在云端容器中运行，无法访问这些文件。

<a id="a-turn-stopped-after-local-computer-access-was-turned-off"></a>

<a name="section-7"></a>

### 关闭工作云端的本地计算机访问权限后，当前轮次停止了

如果您仍有权使用“工作”模式，请在现有的云端对话中发送一条新消息。新一轮可以使用工作云端，但无法访问本地文件。

<a name="section-8"></a>

### 策略未自动更新

请使用策略 API 管理全局设置。要管理本地或 Codex 云端设置，请使用智能体安全管理界面。迁移后，现有的全局 API 工作流仍然可用。请测试您的脚本和 Terraform 集成，并确认策略的分配和顺序均未改变。

<a id="only-some-threads-appear-in-the-sidebar"></a>
<a id="only-some-tasks-appear-in-the-sidebar"></a>

<a name="section-9"></a>

### 侧边栏只显示部分聊天

您可以在侧边栏中根据项目状态筛选聊天。如果找不到某些聊天，请点击**聊天**旁的筛选图标，然后选择**按时间顺序**。如果仍然找不到，请打开[设置](codex://settings)，查看**已归档的聊天**。

<a name="section-10"></a>

### 代码无法在工作树中运行

工作树创建在单独的目录中，默认包含已提交到 Git 的文件。根据您管理项目依赖项和工具的方式，您可能需要使用[本地环境](../environments/local-environment.md)在工作树中运行设置脚本，或使用 [`.worktreeinclude`](../environments/git-worktrees.md#copy-ignored-local-files-into-managed-worktrees) 复制被 Git 忽略的设置文件。您也可以在平时使用的本地项目中检出这些更改。详情请参阅[工作树文档](../environments/git-worktrees.md)。

<a name="section-11"></a>

### 应用未识别团队成员共享的本地环境

本地环境配置必须放在项目根目录下的 `.codex` 文件夹中。如果您使用的是包含多个项目的单一代码仓库，请确保从包含 `.codex` 文件夹的目录打开项目。

<a name="section-12"></a>

### Codex 请求访问 Apple Music

根据任务需要，Codex 可能会浏览文件系统。访问 macOS 上的某些目录（包括“音乐”、“下载”和“桌面”）需要用户额外授权。如果 Codex 需要读取您的主目录，macOS 会提示您批准对这些文件夹的访问。

<a id="automations-create-many-worktrees"></a>

<a name="section-13"></a>

### 计划任务创建了大量工作树

频繁运行计划任务可能会逐渐积累大量工作树。请归档不再需要的计划任务运行记录，仅在打算保留对应工作树时才置顶运行记录。

<a name="section-14"></a>

### 选错运行目标后找回提示词

如果您开始聊天时误选了运行目标（**本地**、**工作树**或**云端**），可以取消当前运行，然后在编辑器中按向上方向键找回之前的提示词。

<a name="section-15"></a>

### 找不到“代我审批”选项或该选项已被禁用

要使用自动审查，请在编辑器下方的权限菜单中选择**代我审批**。如果找不到此模式或该模式已被禁用：

1. 更新桌面应用，然后在您想使用自动审查的聊天中查看权限菜单。本地环境和云端环境提供的选项可能不同。
2. 如果在本地运行 Codex，请检查实际生效的配置中是否明确设置了 `features.guardian_approval = false`，并核对其中指定的权限配置文件、审批策略和审批方。有关配置的优先顺序，请参阅[配置基础](../config-file/config-basic.md)。本地配置无法控制受管的云端运行环境。
3. 如果受管工作空间中缺少某个模式或该模式已被禁用，请让管理员检查允许使用的权限配置文件、沙盒模式、审批策略和审批方。组织或设备策略可能会限制这些选项，本地设置无法覆盖这些限制。

如果该模式按理应当可用，但仍无法使用，请在[反馈](troubleshooting.md#section-17)中注明应用版本、操作系统、执行环境，以及该选项是未显示还是已被禁用。

<a name="section-16"></a>

### 某项功能在 Codex CLI 中可用，但在 ChatGPT 桌面应用中不可用

ChatGPT 桌面应用和 Codex CLI 可能包含不同版本的 Codex，因此某项功能可能会先在其中一端推出。

要查看系统上的 Codex CLI 版本，请运行：

```bash
codex --version
```

要查看 ChatGPT 桌面应用内置的 Codex 版本，请使用为兼容性保留的 `Codex.app` 应用包路径：

```bash
/Applications/Codex.app/Contents/Resources/codex --version
```

<a name="section-17"></a>

## 反馈和日志

在消息输入框中输入 <kbd>/</kbd> 即可向团队提供反馈。如果您在已有聊天中发起反馈，可以选择同时分享当前会话。提交反馈后，您会收到一个会话 ID，可以将其分享给团队。

要报告问题：

1. 在 Codex 的 GitHub 代码仓库中查找[已有议题](https://github.com/openai/codex/issues)。
2. [创建新的 GitHub 议题](https://github.com/openai/codex/issues/new?template=2-bug-report.yml&steps=Uploaded%20thread%3A%20019c0d37-d2b6-74c0-918f-0e64af9b6e14)

您可以在以下位置找到更多日志：

- 应用日志（macOS）：`~/Library/Logs/com.openai.codex/YYYY/MM/DD`
- 会话记录：`$CODEX_HOME/sessions`（默认路径：`~/.codex/sessions`）
- 已归档的会话：`$CODEX_HOME/archived_sessions`（默认路径：`~/.codex/archived_sessions`）

分享日志前，请先检查日志内容，确认其中没有敏感信息。

<a name="section-18"></a>

## 聊天卡住时的恢复方法

如果聊天似乎卡住了：

1. 检查 Codex 是否正在等待审批。
2. 打开终端，运行 `git status` 等基本命令。
3. 开始新的聊天，并使用范围更小、目标更明确的提示词。

如果您误取消了工作树的创建操作，导致提示词丢失，请在编辑器中按向上方向键找回提示词。

<a name="section-19"></a>

## 终端问题

**终端似乎卡住了**

1. 关闭终端面板。
2. 按 <kbd>Ctrl</kbd>+<kbd>`</kbd> 重新打开面板。
3. 再次运行 `pwd` 或 `git status` 等基本命令。

如果命令的行为与预期不同，请先在终端中检查当前目录和分支。

如果终端仍然卡住，请等当前进行中的聊天全部完成后再重启应用。

**字体显示异常**

Codex 的审查面板、集成终端以及应用中显示的其他代码都使用同一种字体。您可以在[设置](codex://settings)面板中通过**代码字体**选项设置字体。

<a name="section-20"></a>

## 环境允许访问网络，但操作被阻止

在逐项比较设置之前，请先检查策略的优先级。高优先级策略优先于低优先级策略，即使后者更具体也是如此。在同一策略中，针对特定操作系统的环境覆盖设置优先级最高，其次是适用于所有操作系统的环境覆盖设置，最后是全局设置。

部分网络要求有各自的字段合并规则和运行时限制。云端运行环境不支持受管的 HTTP/SOCKS 监听端口，也不支持监听非回环地址的代理。是否支持套接字规则取决于执行路径。本地执行有单独的合并规则。

请比较实际生效的策略，并分别测试预期应允许和应阻止的操作。具体情况请参阅[受管配置](../enterprise/managed-configuration.md)。请勿为了绕过失败的测试而放宽全局基准策略。

---

[全书目录](../../CATALOG.md) · [上一章 · 桌面宠物](../pets.md) · [下一章 · 功能总览](../features.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/reference/troubleshooting)
