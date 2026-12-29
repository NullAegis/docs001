# 应用更新

[全书目录](../../CATALOG.md) · [上一章 · Windows 部署](windows-deployment.md) · [下一章 · 浏览器策略](desktop-browser-policies.md)

<details>
<summary>本章目录</summary>

- [开始前的准备](#section-9)
- [关闭应用内更新](#section-10)
- [验证托管设置](#section-11)
- [部署已批准的应用版本](#section-12)
- [重新启用应用内更新](#section-13)
- [了解安全和支持责任](#section-14)
- [排查常见问题](#section-15)
- [相关文档](#section-16)

</details>

ChatGPT 桌面应用通常会自动检查并安装更新。如果您的组织需要先审核新版本，再向用户推送更新，您可以关闭应用的内置更新程序，通过设备管理平台部署已批准的版本。

应用的内置更新程序默认启用。关闭后，Microsoft Store、Microsoft Intune、移动设备管理（MDM）平台、包管理器和其他外部部署工具仍可安装更新。

<a name="开始前的准备"></a>

<a name="section-9"></a>

## 开始前的准备

请确认您具备以下条件：

- 拥有工作空间的 Codex 管理员权限，可以访问[托管配置](https://chatgpt.com/codex/settings/managed-configs) 。 
- 有适用于 macOS 或 Windows 的 ChatGPT 桌面应用版本，且该版本支持由组织管理更新。 
- 有可在受管设备上安装已批准应用包的 MDM 平台或软件部署平台。 
- 已建立测试新版本、部署安全更新和跟踪已安装应用版本的流程。 

如果您尚未在 Windows 上部署应用，请先参阅[部署 Windows 应用](windows-deployment.md) 。

<a name="关闭应用内更新"></a>

<a name="section-10"></a>

## 关闭应用内更新

关闭应用内更新后，您的组织负责及时部署应用的新版本和安全修复。延迟更新可能使应用及其随附组件面临已知安全漏洞带来的风险。旧版应用不会获得单独的安全补丁或延长支持。

创建一项托管策略，禁用桌面应用的内置更新程序：

1. 打开[托管配置](https://chatgpt.com/codex/settings/managed-configs) 。

1. 选择添加策略，或打开适用于您要管理的用户、组或平台的现有策略。

1. 在目标下选择添加目标，将策略分配给特定的组、用户或平台。条件允许时，请先选一个小组试点。

1. 打开原始 TOML，找到 requirements.toml 编辑器。

1. 添加以下策略：

````
[features]
in_app_updates = false
````

如果策略中已有 `[features]` 表，请将 `in_app_updates = false` 添加到该表中。请勿添加第二个 `[features]` 表，也不要将此设置写入 config.toml。

1. 选择保存更改。

1. 请受策略影响的用户完全退出 ChatGPT 桌面应用，然后重新打开。仅关闭应用窗口有时不足以重启应用。

部分工作空间显示的是策略列表编辑器，而非原始 TOML 选项卡。在该界面中，将相同的 TOML 代码块直接添加到适用的策略中。如果有组选项，请用它分配策略。最后选择保存。

有关托管策略的下发方式和优先级，请参阅[托管配置](managed-configuration.md) 。

<a name="验证托管设置"></a>

<a name="section-11"></a>

## 验证托管设置

应用重启后，请在受策略影响的用户设备上验证策略：

1. 使用策略覆盖的账号登录 ChatGPT 桌面应用。 
1. 打开设置 > 通用。 
1. 找到应用内更新，确认该项显示已托管，并提示“您的组织已关闭应用内更新。” 
1. 确认您的设备管理平台仍能部署已批准的应用版本。 

即使策略已阻止应用内更新，菜单中仍可能显示检查更新选项。验证策略时，请以已托管标记为准。仅凭该菜单选项是否显示，无法判断策略是否生效。

如果首次重启后未出现该标记，应用可能仍在使用缓存的策略。请等待策略刷新，然后再次完全退出并重新打开应用。在出现已托管标记之前，请勿依赖此策略限制更新。

<a name="部署已批准的应用版本"></a>

<a name="section-12"></a>

## 部署已批准的应用版本

关闭应用内更新后，请按现有的设备管理流程分发新版本：

1. 选择您的组织计划部署的应用版本。 
1. 根据所管理设备的操作系统和硬件架构，分别获取受支持的安装包。 
1. 请一小组有代表性的用户测试新版本。 
1. 通过 Microsoft Intune、您的 MDM 平台或其他软件部署工具部署已批准的安装包。 
1. 查看设备清单，确认平台已安装预期版本，然后再向其他组部署。 

如何分阶段部署、如何选择版本，以及部署未完成时如何恢复，都取决于您的管理平台。即使平台允许回滚，恢复到旧版本也不会延长该版本的支持期限，也无法保证它与服务兼容。

对于 macOS，请下载 [ChatGPT 桌面应用安装程序](https://persistent.oaistatic.com/codex-app-prod/ChatGPT.dmg) 。有关 Windows 安装方法以及适用于不同架构的安装包，请参阅[部署 Windows 应用](windows-deployment.md) 。

<a name="重新启用应用内更新"></a>

<a name="section-13"></a>

## 重新启用应用内更新

要恢复应用的正常更新行为，请按以下步骤操作：

1. 找出为受影响用户关闭更新的托管策略、系统 `requirements.toml` 文件和 MDM 配置描述文件。 
1. 删除 `in_app_updates = false` 设置，确保每个适用的 `[features]` 表都已移除该设置。 
1. 保存策略更改。如果修改了通过设备管理平台下发的要求配置，请重新部署这些配置。 
1. 请受影响的用户完全退出 ChatGPT 桌面应用，然后重新打开。 
1. 打开设置 > 通用，确认页面上已不再显示应用内更新这一托管设置项。 

如果适用的策略均未设置 `in_app_updates = false`，应用的内置更新程序就会正常运行。如果仍显示已托管标记，请检查其他工作空间策略、MDM 配置描述文件和系统 `requirements.toml` 文件。有关各托管配置来源的生效顺序，请参阅[位置和优先级](managed-configuration.md) 。

<a name="了解安全和支持责任"></a>

<a name="section-14"></a>

## 了解安全和支持责任

桌面应用收到并应用托管更新策略后，该策略的作用范围如下：

- 阻止桌面应用通过内置更新程序检查、下载或安装更新。 
- 不提供由 OpenAI 管理的版本锁定功能或单独的发布渠道，也不保证旧版本与服务兼容。 
- 适用于受支持的 macOS 和 Windows 版 ChatGPT 桌面应用。该策略不管理移动应用、Codex CLI 或 IDE 扩展程序的更新。 

<a name="排查常见问题"></a>

<a name="section-15"></a>

## 排查常见问题

如果身份验证问题、连接问题或超时导致应用无法获取或应用托管策略，内置更新程序可能仍处于启用状态。只有出现已托管标记时，才能确认应用已阻止应用内更新。

如果未出现已托管标记，请逐项确认：

- 受影响的用户已选择预期的工作空间。 
- 策略适用于该用户、组或平台。 
- 设备上运行的是受支持的应用版本。 
- 应用可以连接到下发托管策略的服务。 
- 设置写在 requirements.toml 中，而非 config.toml 中。 
- 您保存策略后，用户已完全退出并重新打开应用。 

如果您无法打开托管配置或保存策略，请确认您拥有该工作空间的 Codex 管理员权限。

如果禁用应用内更新后应用版本仍发生变化，请检查是否由 Microsoft Store、Intune、MDM 平台、包管理器或其他部署系统安装了更新。该策略仅控制应用的内置更新程序。

<a name="相关文档"></a>

<a name="section-16"></a>

## 相关文档

- [托管配置](managed-configuration.md)  
- [部署 Windows 应用](windows-deployment.md)  
- [`requirements.toml` 配置参考](../config-file/config-reference.md#requirementstoml)  
- [管理员部署指南](admin-setup.md)

---

[全书目录](../../CATALOG.md) · [上一章 · Windows 部署](windows-deployment.md) · [下一章 · 浏览器策略](desktop-browser-policies.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/manage-app-updates)
