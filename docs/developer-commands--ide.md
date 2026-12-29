# IDE 命令

[全书目录](../CATALOG.md) · [上一章 · 自定义 CLI](cli-customization.md) · [下一章 · IDE 设置](developer-settings--ide.md)

<details>
<summary>本章目录</summary>

- [绑定快捷键](#section-1)
- [扩展程序命令](#section-2)
- [使用斜杠命令](#section-3)
- [可用的斜杠命令](#section-4)

</details>

使用以下命令可从 VS Code 命令面板控制 Codex。您也可以为这些命令绑定快捷键。

<a name="section-1"></a>

## 绑定快捷键

按以下步骤为 Codex 命令设置或更改快捷键。

1. 打开命令面板（macOS 上按 **Cmd+Shift+P**，Windows/Linux 上按 **Ctrl+Shift+P**）。
2. 运行**首选项：打开键盘快捷方式**。
3. 搜索 `Codex` 或命令 ID（例如 `chatgpt.newChat`）。
4. 选择铅笔图标，然后输入所需的快捷键。

<a name="section-2"></a>

## 扩展程序命令

| 命令 | 默认快捷键 | 说明 |
| --- | --- | --- |
| `chatgpt.addToThread` | - | 将选中的文本作为上下文添加到当前聊天 |
| `chatgpt.addFileToThread` | - | 将整个文件作为上下文添加到当前聊天 |
| `chatgpt.newChat` | macOS：`Cmd+N`<br />Windows/Linux：`Ctrl+N` | 创建新聊天 |
| `chatgpt.newCodexPanel` | - | 创建新的 Codex 面板 |
| `chatgpt.openCommandMenu` | - | 打开 Codex 命令菜单 |
| `chatgpt.openSidebar` | - | 打开 Codex 侧边栏面板 |

通过斜杠命令，您可以直接在编辑器中控制 Codex，例如查看状态、在本地模式和云端模式之间切换，或发送反馈。

<a name="section-3"></a>

## 使用斜杠命令

1. 在 Codex 编辑器中输入 `/`。
2. 从列表中选择命令，或继续输入以筛选命令（例如 `/status`）。
3. 按 **Enter**。

<a name="section-4"></a>

## 可用的斜杠命令

| 斜杠命令 | 说明 |
| --- | --- |
| `/approve` | 在自动审查已启用时，批准重试一次最近被自动审查拒绝的操作。 |
| `/cloud` | 在云端执行可用时，在云端运行聊天。 |
| `/cloud-environment` | 选择聊天使用的云端环境。 |
| `/compact` | 压缩当前聊天的上下文。 |
| `/fast` | 在模型目录提供快速服务层级时，开启或关闭该层级。 |
| `/feedback` | 打开反馈对话框以提交反馈，可选择附上日志。 |
| `/fork` | 将本地聊天复制为新的本地聊天。 |
| `/goal` | 设定持续有效的目标，让 Codex 朝该目标工作。 |
| `/ide-context` | 开启或关闭自动添加 IDE 上下文的功能。 |
| `/init` | 为当前项目生成 `AGENTS.md` 模板。 |
| `/local` | 在本地工作空间中运行聊天。 |
| `/mcp` | 打开 MCP 状态界面以查看已连接的服务器。 |
| `/memories` | 在记忆功能可用时，配置聊天是否可以使用或生成记忆。 |
| `/model` | 选择当前聊天使用的模型。 |
| `/plan` | 开启或关闭计划模式，以便规划多步骤任务。 |
| `/project` | 为新聊天选择项目。 |
| `/reasoning` | 选择当前聊天的推理强度。 |
| `/review` | 启动代码审查模式，以审查未提交的更改或与基准分支进行比较。 |
| `/side` | 开始临时的旁支聊天，无需中断主聊天。 |
| `/status` | 显示聊天 ID、上下文用量和速率限制。 |
| `/worktree` | 在新的 Git 工作树中运行聊天。 |

---

[全书目录](../CATALOG.md) · [上一章 · 自定义 CLI](cli-customization.md) · [下一章 · IDE 设置](developer-settings--ide.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/developer-commands?surface=ide)
