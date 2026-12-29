# 技能管控

[全书目录](../../CATALOG.md) · [上一章 · 从 GitHub 同步插件](plugin-management.md) · [下一章 · 用量和费用](chatgpt-work-usage-and-cost.md)

<details>
<summary>本章目录</summary>

- [技能的分发与管理](#section-1)
- [各项功能的管理方式](#section-2)
- [相关文档](#section-3)

</details>

技能是由指令和配套资源组成的可复用工作流。ChatGPT 工作空间技能、本地文件系统技能以及打包技能的插件，各有独立的生命周期和访问控制机制。本文所述的本地文件系统技能供 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序中的相关本地功能使用。

有关完整的管理模型，请参阅[角色与工作空间权限](roles-and-workspace-permissions.md)。

<a id="distinguish-the-distribution-models"></a>

<a name="section-1"></a>

## 技能的分发与管理

| 分发方式 | 用途 | 管理范围 |
| ----------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| ChatGPT 工作空间技能 | 通过 ChatGPT 工作空间支持的功能共享或安装已获批准的工作流 | ChatGPT 工作空间中的技能权限和生命周期管理 |
| 本地文件系统技能 | 从代码仓库、用户目录、管理员目录或存放系统内置技能的位置加载已安装的工作流 | 技能的文件系统分发方式、本地客户端配置和运行时权限 |
| 插件 | 打包一个或多个技能，也可包含连接器、MCP 服务器、钩子以及控制展示方式的元数据 | 插件的可用性和安装，以及插件所含各项功能的独立控制机制 |

在 ChatGPT 工作空间中分发技能、在本地文件系统中安装技能，以及在各个使用界面中安装插件，是三个独立的流程。移动技能时，ChatGPT 工作空间中的所有权、共享设置和角色分配，以及插件安装状态和连接器授权都不会随之转移。

ChatGPT 网页版、桌面版和移动版均支持插件。您也可以在 ChatGPT 桌面应用的 Codex 中使用插件，或通过 Codex CLI 的插件浏览器使用插件。IDE 扩展程序不支持插件。在这些支持插件的界面中，公开插件均来自 ChatGPT 和 Codex 共用的同一个目录。

<a name="section-2"></a>

## 各项功能的管理方式

有关技能在文件系统中的存放位置和编写方法，请参阅[构建技能](../build-skills.md)。有关当前的工作空间操作流程，请参阅 [ChatGPT 中的技能](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。有关插件的打包方法，请参阅[构建插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)。

ChatGPT 工作空间的管理功能不会安装本地文件系统技能或插件。通过文件系统分发技能不会分配 ChatGPT 工作空间中的所有权或角色。安装插件不会授予对连接器、MCP 服务器或已连接服务的访问权限。请在各项功能对应的管理界面中分别进行配置。

<a name="section-3"></a>

## 相关文档

- [技能与插件](../skills-and-plugins.md)
- [插件](../plugins.md)
- [构建技能](../build-skills.md)
- [构建插件](https://developers.openai.com/zh-Hans/plugins/build/plugins)
- [管理员部署指南](admin-setup.md)
- [插件管理](apps-and-connectors.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 从 GitHub 同步插件](plugin-management.md) · [下一章 · 用量和费用](chatgpt-work-usage-and-cost.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/skills)
