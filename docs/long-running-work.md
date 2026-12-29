# 长时间任务

[全书目录](../CATALOG.md) · [上一章 · 项目和对话](projects.md) · [下一章 · 模型一览](models.md)

<details>
<summary>本章目录</summary>

- [使用 Persistent 模式](#section-7)
- [在其他模型上使用目标模式](#section-14)
- [启动目标](#section-15)
- [明确完成标准](#section-16)
- [在目标运行期间调整任务](#section-17)
- [调整正在运行的任务](#section-18)
- [在目标运行期间调整任务](#section-19)
- [在目标运行期间调整任务](#section-20)
- [并行运行多个目标](#section-21)
- [相关文档](#section-22)
- [相关文档](#section-23)

</details>

**app**

<a name="section-7"></a>

## 使用 Persistent 模式

**Persistent 模式**让 Codex 能够持续推进任务，逐步实现您的目标。当 Codex 发现还有改进空间时，可以继续迭代，无需等待您再次发送提示词。

**对于某些任务，Persistent 模式可能会大幅增加 Token 消耗量。** 您可能会更快达到[用量上限](pricing.md)。

<a name="section-8"></a>

### 开始使用

Persistent 模式默认关闭。在 ChatGPT 桌面应用中，前往**设置 > 常规**，开启 **Persistent mode**。开启后，模型选择器中会出现无穷大按钮（∞）。

1. 返回聊天，打开提示词下方的模型选择器，选择 **GPT-6.3 Astra**。
2. 选择推理滑块旁的无穷大按钮。选择器会显示 **Persistent**。使用 Persistent 模式时，推理强度固定不变。
3. 描述您希望 Codex 完成的任务，然后发送提示词。

> Illustration: 选择推理滑块旁的无穷大按钮，为 GPT-6.3 Astra 启用 Persistent 模式。

<a name="section-9"></a>

### 长时间运行的任务

如果您希望 Codex 依次完成任务的多个阶段，无需等待您逐一启动各个阶段，可以使用 Persistent 模式。

例如，您可以让 Codex 将一个 React Native 应用重写为两个原生应用，分别用 Kotlin 开发 Android 版，用 Swift 开发 iOS 版。Codex 可以参照现有应用，逐项迁移功能。

<a name="section-10"></a>

#### `/persistent` 与 `/goal` 的区别

原来的 `/goal` 工作流依靠对话轮次之间的提醒来恢复未完成的工作。在 Persistent 模式下，Codex 可以根据您对某项功能的反馈做出调整，并在同一轮对话中继续完成其余迁移工作。

在支持 Persistent 模式的模型上，`/persistent` 和 `/goal` 都会启用 Persistent 模式。您可以像以前一样输入 `/goal`，后面接上您的请求。无需单独管理目标。

您原有的[权限和审批](sandboxing.md)设置仍然适用。

<a name="section-11"></a>

### 等待新输入

在 Persistent 模式下，Codex 可以在等待新输入时保持任务开启。请告诉 Codex 要检查什么、情况发生变化时要做什么，以及何时停止。

当应用显示 **Resting** 时，表示 Codex 正在等待下一次检查，期间不会消耗模型 Token。Codex 会自行恢复运行，使用 Token 检查是否有变化并采取相应操作。

例如，当您审阅 [ChatGPT 资料空间中的页面](space/pages.md)时，Codex 可以查看是否有新评论，按您的要求修改内容，并在每个评论串中回复。处理完评论后，Codex 会等待您提出下一条修改意见，无需您在聊天中再次发送提示词。

> Illustration: 审阅者询问有哪些可用的导出格式。Codex 在草稿中列出 CSV 和 JSON，并在评论串中回复。

<a name="section-12"></a>

### 反复改进视觉作品

制作 3D 场景时，您可以指定观众应该看到什么，把创意决策交给 Codex。改变摄像机角度后，可能会发现某个区域需要补充细节。Codex 可以检查渲染结果，调整几何形状或光照，然后重新渲染场景，查看各项改动的整体效果。

以下两个片段展示了 Codex 针对同一请求制作的两版动画，内容都是演示一个与纳维–斯托克斯方程有关的证明。Codex 在 Persistent 模式下用时约 25 分钟（左），在 Ultra 模式下用时 7 分钟（右）。

> Illustration: 演示同一证明的两版动画，左侧使用 Persistent 模式，右侧使用 Ultra 模式。

<a name="section-13"></a>

### 在 Codex 执行任务期间调整方向

Persistent 模式有助于 Codex 在长时间的对话中始终专注于您最初的目标。当您[引导 Codex 调整方向](prompting.md)时，它可以采纳您的反馈，并在同一轮对话中继续处理未完成的工作。

例如，如果您在 Codex 修复某个错误时询问错误原因，Codex 可以解释它的发现，然后继续修复，无需等待您再次发送提示词。

**web,cli,ide**

如果一项任务可能需要多个步骤，请向 ChatGPT 说明预期结果、约束条件和完成标准。在同一聊天中处理相关工作，这样 ChatGPT 就能根据同一上下文选择下一步，并判断任务何时完成。

**web**

在 ChatGPT 网页版中执行长时间运行的任务时，可以考虑调高推理强度。请在提示词中写明预期结果、约束条件和验收标准。

您可以继续在同一网页聊天中补充上下文、修改约束条件或询问进度。如果几项任务可以独立并行运行，请分别使用不同的聊天，并避免向两项任务授予同一已连接数据源的写入权限。对于相关工作，请将聊天和源文件放在同一个[项目](projects.md)中。

**cli**

在 Codex CLI 交互式会话中，输入 `/goal` 即可启动目标模式。您可以继续在同一会话中调整任务方向或询问进度。

**ide**

在 IDE 扩展程序的聊天中，输入 `/goal` 即可为当前打开的工作空间启动目标模式。在任务运行期间，您可以继续在同一聊天中调整任务方向。

**app**

<a name="section-14"></a>

## 在其他模型上使用目标模式

如果 Persistent 模式不可用，输入 `/goal` 即可启动目标模式。在 ChatGPT 执行任务期间，您可以通过目标进度栏暂停或恢复任务、编辑目标或清除目标。

> Illustration: ChatGPT 桌面应用编辑器上方的目标进度控件

<a id="start-a-goal"></a>
<a id="define-what-done-means"></a>
<a id="steer-a-running-goal"></a>
<a id="run-goals-in-parallel"></a>
<a id="related-docs"></a>

**app,cli,ide**

<a name="section-15"></a>

## 启动目标

在 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序中输入 `/goal`。您写下的目标既是任务的第一条提示词，也是判断任务是否完成的依据。

如果预期结果还不明确，请先输入 `/plan`。让 ChatGPT 向您提问，梳理约束条件，再根据您的回答拟定目标，写明可衡量的成功标准。然后输入 `/goal`，启动完善后的目标。

**app,web,cli,ide**

<a name="section-16"></a>

## 明确完成标准

写明目标，让 ChatGPT 能够自行核实进度。请根据实际情况写明以下三项内容：

| 目标要素 | 应包含的内容 |
| ---------------- | ----------------------------------------------------------------------------- |
| **预期结果** | 除了说明 ChatGPT 应执行哪些操作，还要描述您希望得到的结果。 |
| **约束条件** | 列出必须使用的工具、需要遵守的边界、兼容性要求或应避免的方法。 |
| **验证方式** | 给出能证明任务已完成的测试、衡量指标或验收标准。 |

例如：

```text
将此代码库从 JavaScript 迁移到 TypeScript，保持现有行为不变。
不要显式使用 `any` 类型。确保代码在严格模式下编译通过，并通过完整测试套件中的所有测试。
```

**app**

<a name="section-17"></a>

## 在目标运行期间调整任务

在目标模式下，您可以通过编辑器上方的进度栏暂停或恢复任务、编辑目标或清除目标。目标运行期间，您也可以发送后续消息来补充上下文或调整约束条件。

如果您想了解进度概况或获取解释，又希望主聊天继续运行，可以使用侧边聊天。如果预计网络即将断开，请提前暂停目标，等您准备好让 ChatGPT 继续时再恢复运行。

**web**

<a id="steer-a-running-task"></a>

<a name="section-18"></a>

## 调整正在运行的任务

继续在同一聊天中补充上下文、调整约束条件或请 ChatGPT 总结进度。如果另一项任务可以独立运行，请为它新建一个聊天。

**cli**

<a name="section-19"></a>

## 在目标运行期间调整任务

在同一交互式会话中发送后续消息，以补充上下文或调整约束条件。如果您希望 Codex 先总结进度再继续执行任务，可以请它汇报当前进展。

**ide**

<a name="section-20"></a>

## 在目标运行期间调整任务

继续在同一 IDE 聊天中补充上下文、调整约束条件或询问进度概况。在目标运行期间，请确保工作空间始终可用。

**app,cli,ide**

启动目标不会扩大 ChatGPT 的访问权限。ChatGPT 仍遵循相同的[沙盒和审批策略](sandboxing.md)，并会在需要您做出决定时暂停。通过[审批请求自动审查](sandboxing/auto-review.md)，独立的审查方可以在现有权限范围内评估符合条件的请求。

**app,cli,ide**

<a name="section-21"></a>

## 并行运行多个目标

每个聊天都有各自的上下文、消息、结果和目标。您可以同时运行多个聊天，但请避免让两个聊天修改相同的文件。使用[工作树](environments/git-worktrees.md)，让每个并行执行编码任务的聊天都使用单独检出的代码副本。

**app**

在本地执行任务时，请在设置中开启**运行时防止睡眠**，让 Mac 保持唤醒状态。您可以通过[智能伙伴](pets.md)或[系统通知](notifications.md)了解何时需要您在聊天中提供输入，或何时可以查看并评审结果。

**app,cli,ide**

<a name="section-22"></a>

## 相关文档

- [项目和聊天](projects.md)
- [目标模式与提示词编写](prompting.md#goal-mode)
- [Git 工作树](environments/git-worktrees.md)

**web**

<a name="section-23"></a>

## 相关文档

- [项目和聊天](projects.md)
- [计划任务](automations.md)
- [沙盒和权限](sandboxing.md)

---

[全书目录](../CATALOG.md) · [上一章 · 项目和对话](projects.md) · [下一章 · 模型一览](models.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/long-running-work)
