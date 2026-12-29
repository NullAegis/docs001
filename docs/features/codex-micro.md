# Codex Micro

[全书目录](../../CATALOG.md) · [上一章 · 通知](../notifications.md) · [下一章 · 输入预测](composer-predictions.md)

<details>
<summary>本章目录</summary>

- [设置 Codex Micro](#section-1)
- [通过蓝牙配对](#section-2)
- [使用 Agent 键查看和切换聊天](#section-3)
- [使用和自定义命令键](#section-4)
- [使用模拟摇杆和旋钮](#section-5)
- [调整灯光](#section-6)
- [添加更多按键层](#section-7)
- [排查 Codex Micro 问题](#section-8)
- [购买兼容的 Micro](#section-12)

</details>

Codex Micro 是 Codex 与 Work Louder 联合推出的限量版键盘。配合 ChatGPT 桌面应用，您无需将手移开键盘，就能快速查看聊天进度、切换聊天、使用语音输入，或触发常用操作和技能。

> Illustration: 可交互的 Codex Micro 键盘，配有带指示灯的 Agent 键、可自定义的命令键、旋钮和模拟摇杆

<a name="section-1"></a>

## 设置 Codex Micro

1. 打开 ChatGPT 桌面应用。
2. 按一下背面的按钮，开启 Codex Micro。
3. 使用 USB-C 线缆连接设备，或[通过蓝牙配对](codex-micro.md#pair-with-bluetooth)。ChatGPT 检测到设备后，按屏幕提示完成设置。
4. 在 macOS 上，按提示授予**输入监控**权限，以便 ChatGPT 响应按键操作。
5. 打开**设置 > Codex Micro**，选择 Agent 键要跟踪的聊天或触发的操作，自定义命令键、模拟摇杆和旋钮，并调整灯光和语音控制设置。

默认情况下，按住旋钮片刻即可打开这些设置。您也可以选择 ChatGPT 底部账户名称旁的 Micro 图标。如果为旋钮的长按操作指定了其他功能，该功能将取代默认快捷操作。

ChatGPT 首次检测到受支持的 Micro 后，您随时都可以打开设备设置。Micro 与 ChatGPT 配合使用时无需安装 Work Louder Input。如果您想为其他应用自定义控件或配置更多按键层，可以使用 Work Louder Input。

<a name="section-2"></a>

## 通过蓝牙配对

Codex Micro 提供三个蓝牙通道。

1. 按一下背面的按钮，开启 Micro。
2. 按住左下边缘的触控区三秒。进入蓝牙模式后，Micro 底部的灯光会变为蓝色。
3. 轻点触控区，选择蓝牙通道 1、2 或 3。通道指示灯快速闪烁时，表示 Micro 已准备好配对。
4. 打开电脑的蓝牙设置，等 Micro 出现在设备列表中后，选择它进行连接。
5. 等待通道指示灯变为常亮，即表示配对完成。

连续五秒没有操作时，连接选择器会关闭。要切换到另一个已配对的通道，请重新打开选择器，选定通道，然后等待选择器关闭。要重新配对该通道，请按住触控区三秒，直到通道指示灯开始闪烁。

要改用 USB-C 连接，请打开连接选择器，轻点触控区，直到 Micro 底部的灯光变为白色。如果 Micro 仍处于蓝牙模式，插入 USB-C 线缆只会为设备充电，不会切换到有线连接。

有关硬件示意图，请参阅 [Work Louder 的 Codex Micro 设置指南](https://worklouder.cc/openai-micro-setup)。

<a id="read-and-switch-tasks-with-agent-keys"></a>

<a name="section-3"></a>

## 使用 Agent 键查看和切换聊天

六个磨砂 Agent 键各可跟踪一个聊天，并通过灯光显示聊天的当前状态。按一下 Agent 键即可切换到对应聊天，而不会将 ChatGPT 窗口置于前台。在 350 毫秒内连按两下，即可切换聊天并将 ChatGPT 窗口置于前台。如果您希望按一下就将焦点移至 ChatGPT，请在设备设置中开启**单击聚焦 ChatGPT**。

| 灯光 | 状态 | 含义 |
| ----- | ---------------- | ----------------------------------------- |
| 白色 | 空闲 | 聊天处于空闲状态。 |
| 蓝色 | 思考中 | ChatGPT 正在处理请求。 |
| 绿色 | 已完成 | 聊天已完成，且有未读更新。 |
| 琥珀色 | 需要输入 | ChatGPT 需要您审批或回复。 |
| 红色 | 错误 | 出现了问题。 |
| 熄灭 | 未分配聊天 | 该键未跟踪任何聊天。 |

当前选中聊天所对应的按键会以该状态的颜色缓缓明灭。

默认情况下，这些按键会跟踪最近更新的六个聊天，无论聊天是否已置顶。要更改按键的分配方式，请在设备设置中更改 **Agent 键**设置：

- **最近聊天**：跟踪最近更新的六个聊天，无论是否已置顶。
- **置顶聊天**：跟踪**已置顶**列表中的前六个聊天。
- **优先聊天**：优先跟踪等待输入、有未读消息或正在进行的聊天。
- **自定义分配**：为每个 Agent 键分配一个聊天、快捷键、实体按键操作或已启用的技能。按下尚未分配的 Agent 键可打开新聊天。您开始聊天后，ChatGPT 会将其分配给该键。

跟踪聊天的按键始终使用相同的状态配色。选择**自定义分配**后，您也可以让 Agent 键触发一项操作。

<a name="section-4"></a>

## 使用和自定义命令键

Codex Micro 的默认布局提供六项操作：

| 按键 | 默认操作 |
| :-------------------------------------------------------: | ---------------------------------------- |
| <CodexMicroTableKeycap keycapId="FAST" label="快速" /> | 开启或关闭快速模式。 |
| <CodexMicroTableKeycap keycapId="APPR" label="批准" /> | 批准当前请求。 |
| <CodexMicroTableKeycap keycapId="REJ" label="拒绝" /> | 拒绝当前请求。 |
| <CodexMicroTableKeycap keycapId="SPLIT" label="派生" /> | 在新聊天中继续当前聊天。 |
| <CodexMicroTableKeycap keycapId="MIC" label="麦克风" /> | 启动按住说话功能。 |
| <CodexMicroTableKeycap keycapId="CODEX" label="Codex" /> | 发送编辑器中的消息。 |

麦克风键使用您电脑的麦克风。Codex Micro 本身没有麦克风。默认使用**按住说话**模式：说话时按住该键，松开即可停止录音。如需在松开按键后继续录音，请在 350 毫秒内连按两下。再按一下即可停止。

录音时，蓝绿色灯光会沿键盘流动。ChatGPT 处理语音时，流动的灯光会变为白色。白灯常亮时，表示提示词已就绪。按下 Codex 键即可发送。

如果**语音聊天**出现在**麦克风键**的选项中，请选择它。此后，按下麦克风键即可开始语音聊天或切换麦克风的开关状态，长按可结束聊天。开启**使用独立麦克风键**后，您可以分别为宽麦克风键下方的两个开关分配操作。

在设备设置的**布局**预览中选择一个命令键，然后选择键帽和操作。您可以打开浏览器或终端、管理聊天、审查更改、执行 Git 和 pull request 操作、附加文件或照片、打开插件或计划任务、更改推理强度、运行已启用的技能，或分配其他快捷键。如果选择的键帽已用于其他按键，ChatGPT 会将两个键帽的位置对调，避免重复使用同一键帽。

重新分配按键后，请换上与新操作对应的实体键帽。选择**重置布局**可恢复命令键和模拟摇杆的默认分配，同时保留 Agent 键模式和自定义聊天分配。

<a name="section-5"></a>

## 使用模拟摇杆和旋钮

模拟摇杆可以向任意方向自由移动。当您将摇杆从中心向外推到足够远时，ChatGPT 会根据推动方向触发四项操作中的一项。Codex Micro 的默认分配如下表所示。

您可以在设备设置中为每个方向选择任一可用的 ChatGPT 桌面命令或已启用的技能。

| 方向 | 默认操作 |
| --------- | -------------------------- |
| 上 | 开启或关闭规划模式。 |
| 右 | 在应用浏览历史中前进。 |
| 下 | 显示或隐藏侧边栏。 |
| 左 | 在应用浏览历史中后退。 |

旋钮默认使用**编辑器导航**模式。转动旋钮可在编辑器的控件和选项之间移动焦点，按下旋钮可打开或选择当前聚焦的控件。打开编辑器控件或菜单后，紧邻旋钮右侧的 Agent 键会亮起红灯。按下该键即可取消。

您可以在设备设置中选择以下四种旋钮模式之一：

| 模式 | 功能 |
| -------------------------- | ------------------------------------------------------------------------------ |
| **编辑器导航** | 在编辑器控件之间移动焦点，并选择当前聚焦的控件。 |
| **仅调整推理** | 调整推理强度，并打开相应的滑块或高级选项。 |
| **滚动聊天** | 滚动查看当前聊天，按下旋钮可跳至最新消息。 |
| **自定义分配** | 分别为左转、右转、按下和长按分配操作或技能。 |

在**自定义分配**模式下，长按旋钮会执行分配给长按的操作。在其他模式下，长按旋钮会打开设备设置。

<a name="section-6"></a>

## 调整灯光

在设备设置中，您可以调整**亮度**，并将**自动调暗**的等待时间设为 30 秒至 1 小时，也可以关闭自动调暗功能。当您使用 Micro 或某个 Agent 键的状态发生变化时，灯光会重新亮起。默认情况下，灯光会在三分钟后熄灭。

当 Micro 报告电池状态时，您可以在设备设置中或侧边栏的 Micro 图标旁查看该状态。

<a name="section-7"></a>

## 添加更多按键层

ChatGPT 使用第 1 层。您可以使用 [Work Louder Input](https://worklouder.cc/micro-setup) 再配置最多五个按键层，为其他应用设置快捷键和操作。

<a name="section-8"></a>

## 排查 Codex Micro 问题

<a name="section-9"></a>

### 修复 macOS 上的输入监控权限问题

如果设备设置显示尚未设置输入监控，请选择**打开系统设置**，然后按以下步骤操作：

1. 打开**系统设置 > 隐私与安全性 > 输入监控**。
2. 如果列表中已有 ChatGPT，请为其开启权限。如果列表中没有 ChatGPT，请从“应用程序”将 **ChatGPT** 拖入列表，或选择**添加（+）**，再选取 **ChatGPT**。
3. 退出并重新打开 ChatGPT，然后确认 ChatGPT 能在 Micro 处于第 1 层时检测到它。

有关这项 macOS 权限的更多信息，请参阅 [Apple 的输入监控指南](https://support.apple.com/guide/mac-help/mchl4cedafb6/mac)。

<a name="section-10"></a>

### 排除连接干扰

如果 ChatGPT 检测到 Micro 却无法连接，或与 Micro 的通信中断，它会自动重试。如果问题持续存在，请重新连接 Micro，并检查是否有键盘工具或安全工具阻止访问设备。

Work Louder 指出，在 macOS 上，如果 Karabiner 或 Logitech Options+ 拥有输入监控权限，就可能干扰与 Micro 的通信。要检查是否存在干扰，请退出键盘工具或暂时关闭其输入监控权限，然后重新连接 Micro。如果您的电脑由组织管理，请联系 IT 管理员检查设备规则。

<a name="section-11"></a>

### 获取 Work Louder 的更多帮助

如需了解蓝牙、线缆、供电或重置键盘的相关信息，请参阅 [Work Louder 的 Codex Micro 设置指南](https://worklouder.cc/openai-micro-setup)。如需直接联系支持团队，请发送邮件至 [hello@worklouder.cc](mailto:hello@worklouder.cc)。

<a name="section-12"></a>

## 购买兼容的 Micro

您可以在 [OpenAI Supply Co](https://openai.com/supply/co-lab/work-louder/) 查看 Codex Micro 的供货情况。ChatGPT 桌面应用也支持 [Creator Micro 2](https://worklouder.cc/creator-micro-2)，您可以直接向 Work Louder 购买。

---

[全书目录](../../CATALOG.md) · [上一章 · 通知](../notifications.md) · [下一章 · 输入预测](composer-predictions.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/features/codex-micro)
