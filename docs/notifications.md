# 通知

[全书目录](../CATALOG.md) · [上一章 · 桌面应用设置](reference/settings.md) · [下一章 · Codex Micro](features/codex-micro.md)

<details>
<summary>本章目录</summary>

- [配置桌面通知](#section-1)
- [配置 Web 通知](#section-4)
- [配置 CLI 通知](#section-5)
- [在 IDE 中查看聊天动态](#section-6)
- [相关文档](#section-7)

</details>

有事项需要您处理时，您会收到通知。通知设置和接收渠道因您使用的界面而异。

**app**

<a name="section-1"></a>

## 配置桌面通知

打开[**设置**](codex://settings)，选择每轮交互结束时是否显示提醒：从不显示、仅在 ChatGPT 处于后台时显示，或始终显示。您可以分别开启或关闭权限请求通知和提问通知。操作系统可能会提示您允许 ChatGPT 桌面应用发送通知。

<a name="section-2"></a>

### 在活动视图中查看聊天

如果您可以使用**活动**视图，请选择侧边栏中的铃铛图标，查看未读、正在运行或等待您回复的聊天。您也可以使用快捷键打开或关闭活动视图。在 macOS 上按 <kbd>Cmd</kbd>+<kbd>Option</kbd>+<kbd>U</kbd>，在 Windows 上按 <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>U</kbd>。

您可以通过视图中的选项选择要显示的聊天。可用选项因当前界面而异，可能包括**工作**、**聊天**、**已置顶**和**计划任务**。您也可以选择**全部标记为已读**，清除所有未读标记。

<a id="follow-task-activity-with-a-pet"></a>

<a name="section-3"></a>

### 通过智能伙伴查看聊天动态

当您在其他应用中工作时，也可以通过 ChatGPT 桌面应用的悬浮智能伙伴查看聊天动态。它可以显示聊天的状态，包括**正在运行**、**需要输入**、**已就绪**或**受阻**。

如需选择智能伙伴、了解其状态或创建自己的智能伙伴，请参阅[智能伙伴](pets.md)。

**web**

<a name="section-4"></a>

## 配置 Web 通知

打开**设置 > 通知**，管理您的账户可用的通知类别和接收渠道。根据通知类别和账户的不同，您可以通过推送、电子邮件或短信接收通知。在任务通知设置中选择**管理任务**，即可打开**计划任务**。

**cli**

<a name="section-5"></a>

## 配置 CLI 通知

有关终端通知和外部通知，请参阅高级配置指南中的[通知](config-file/config-advanced.md#notifications)。您可以设置 TUI 何时发出通知，以及 Codex 是否在每轮交互结束时运行外部程序。

**ide**

<a id="follow-task-activity-in-the-ide"></a>

<a name="section-6"></a>

## 在 IDE 中查看聊天动态

IDE 扩展程序没有单独的通知设置。保持聊天窗口打开即可查看聊天动态。如需在每轮交互结束时运行外部程序，请在已连接的 Codex 主机上配置 `notify`。请参阅高级配置指南中的[通知](config-file/config-advanced.md#notifications)。

<a name="section-7"></a>

## 相关文档

- [长时间运行的任务](long-running-work.md)
- [计划任务](automations.md)
- [智能伙伴](pets.md)

---

[全书目录](../CATALOG.md) · [上一章 · 桌面应用设置](reference/settings.md) · [下一章 · Codex Micro](features/codex-micro.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/notifications)
