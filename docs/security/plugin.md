# 插件入门

[全书目录](../../CATALOG.md) · [上一章 · Daybreak Red Team 产品介绍](daybreak-red-team.md) · [下一章 · 工作台](plugin/workbench.md)

<details>
<summary>本章目录</summary>

- [安装插件](#section-8)
- [运行首次扫描](#section-10)
- [解读扫描结果](#section-11)
- [扫描会生成哪些文件](#section-12)
- [尝试使用更小的容器镜像](#section-13)
- [选择下一步工作流](#section-14)

</details>

安装 Codex Security 插件，对本地代码仓库运行标准扫描，然后查看扫描发现的问题。扫描不会修改源代码，并会保存一份报告，其中包含相关证据和修复建议。

本页介绍如何在桌面应用或 Codex CLI 中使用 Codex Security 插件。要在 Codex 云端扫描已连接的 GitHub 代码仓库，请从插件市场安装单独提供的 Daybreak Defense Factory (Preview) 插件。请参阅[云端设置](setup.md) 。

<a name="安装插件"></a>

<a name="section-8"></a>

## 安装插件

 ChatGPT desktop app  

1. 打开 [ChatGPT 桌面应用中的 Codex](../app.md) 。

1. 打开插件，搜索 Codex Security，或使用下方按钮：

[安装 Codex Security 插件](codex://plugins/install/codex-security?marketplace=openai-curated)   
1. 确认插件已启用，然后在侧边栏中打开安全。

如果您在受管理的工作空间中安装插件时看到“管理员已禁用”，请让工作空间所有者[检查插件访问权限](../enterprise/apps-and-connectors.md) 。 如果您使用的是个人账号，请参阅[插件和应用故障排查指南](https://help.openai.com/en/articles/20001497-troubleshooting-plugins-apps-in-chatgpt) 。

 Codex CLI  

1. 在终端中进入要评估的代码仓库，然后启动 Codex：

````
codex
````

1. 输入 `/plugins`，搜索 Codex Security，然后选择安装插件。

1. 输入 `/new`，为该代码仓库开始新的聊天。

 ChatGPT web / Codex IDE extension  

要为本地代码仓库安装 Codex Security，请使用 ChatGPT 桌面应用或 Codex CLI。

如果桌面应用的侧边栏中没有显示安全，请确认已选中 Codex 并已启用插件。必要时请更新应用和插件，并检查工作空间管理员是否允许使用该插件。

<a name="检查版本和更新"></a>

<a name="section-9"></a>

### 检查版本和更新

在开始耗时较长的扫描前，请查看[插件更新日志](plugin/changelog.md) 。您可以在桌面应用的插件中管理已安装的插件，也可以在 Codex CLI 中使用 `/plugins`。详情请参阅[插件指南](../plugins.md) 。更新插件后，请开始新的聊天以加载插件的技能和工具。在 Codex CLI 中，输入 `/new`。

Codex 和 Codex Security 插件各有自己的版本号。在 Codex CLI 中，使用以下命令检查主机版本和已安装插件的版本：

````
codex --version
codex plugin list --json
````

在 `installed` 列表中找到 Codex Security。开始扫描时，请记下主机和插件的版本号，以便在报告扫描失败时提供这两个版本号。

独立的 `@openai/codex-security` 软件包自带插件。更新该软件包不会更新 Codex 中使用的市场插件。有关软件包安装和版本检查，请参阅 [CLI 快速入门](cli.md) 。

如果使用 Amazon Bedrock，请按照 [Codex Bedrock 指南](../amazon-bedrock.md) 配置 Codex 主机。独立软件包使用单独的 [Security CLI 提供商设置](cli/reference.md) 。

<a name="运行首次扫描"></a>

<a name="section-10"></a>

## 运行首次扫描

为获得最佳扫描质量，请使用 `gpt-5.6-sol`，并将推理强度设为 `xhigh`。

 ChatGPT desktop app         ![Codex Security 原生工作台显示代码仓库扫描开始前的新扫描设置界面](../images/e60bb018bcc59255fc68f482.webp) ![Codex Security 原生工作台显示代码仓库扫描开始前的新扫描设置界面](../images/03208d29e66fa4d58ae51169.webp)   

开始新的安全扫描前，先选择代码仓库并配置扫描。

1. 打开扫描设置

在侧边栏中选择安全，打开扫描，然后选择 + 扫描。

1. 选择代码库和扫描范围

选择现有代码仓库，或使用其他文件夹。选择代码库，保持深度扫描关闭，然后选择整个代码仓库或其中一个文件夹。确认分支和修订版本对应您要扫描的代码。

1. 添加安全上下文

选择模型和推理强度。仅当您需要说明攻击途径、安全敏感区域或有助于指导审查的代码仓库细节时，才打开附加上下文。

![Codex Security 原生扫描设置界面已启用附加上下文，并显示攻击途径、重点审查区域和安全指导的示例](../images/378102572b2de035c0c02b00.webp) ![Codex Security 原生扫描设置界面已启用附加上下文，并显示攻击途径、重点审查区域和安全指导的示例](../images/402ba9e491900f47f8191d7a.webp)   

启用附加上下文后，您可以说明攻击途径、重点审查区域，并提供相关安全指导。

1. 开始扫描

选择开始扫描，在安全工作台中跟踪扫描各阶段的进度。选择查看活动可查看执行扫描的 Codex 任务。

1. 查看结果

打开已完成的扫描，查看发现的问题、扫描覆盖范围和可用的报告文件。在发现的问题中可查看多次扫描发现的问题，在代码仓库中可查看某个代码仓库的扫描历史记录。

![Codex Security 原生工作台显示已完成的扫描及其发现的问题](../images/8fa6a2ee2fad2bc8a9c8e165.webp) ![Codex Security 原生工作台显示已完成的扫描及其发现的问题](../images/0367e2b0649e31e6265b4797.webp)   

在安全工作台中查看扫描结果、发现的问题和扫描覆盖范围。

 Codex CLI   

1. 请求标准扫描

在新的聊天中发送以下提示词：

````
请使用 Codex Security 扫描当前代码仓库。
````

1. 等待扫描完成

Codex 会在终端中运行扫描，不会打开扫描设置工作空间。请保持任务运行，直到 Codex 提示扫描已完成。如果 Codex 发现配置限制，请先查看该限制以及 Codex 建议的具体改动，再决定是否批准配置更新。

1. 查看结果

先在终端中查看摘要，再打开生成的 `report.md` 查看完整结果。

 ChatGPT web / Codex IDE extension  

请在 ChatGPT 桌面应用或 Codex CLI 中运行此本地插件工作流。

<a name="解读扫描结果"></a>

<a name="section-11"></a>

## 解读扫描结果

先核对扫描目标和修订版本，再查看哪些区域已完成审查，哪些留待后续审查。即使扫描已完成，也可能有未覆盖的区域。审查未发现问题，也不代表已排除所有漏洞。

打开一项发现的问题，查看源代码中的证据、攻击者需要满足的前提条件、验证情况，以及仍不确定的事项。验证时可以通过分析源代码来核实问题，无需运行复现程序。请根据记录的验证方法和证据，判断您的系统是否受该问题影响。

<a name="扫描会生成哪些文件"></a>

<a name="section-12"></a>

## 扫描会生成哪些文件

在桌面应用中，已完成的扫描会保留在扫描中。在 Codex CLI 中，请前往聊天中给出的扫描目录。打开 `report.md` 即可阅读扫描结果。您还可以按需请求生成详细的漏洞报告和加固设计方案，分别保存在 `findings/` 和 `hardening/` 下。

该目录还包含 `scan-manifest.json`、`findings.json` 和 `coverage.json`，供工具和自动化流程使用。分享或归档结果时，请保留整个目录，以确保报告中的链接仍然有效。

<a name="尝试使用更小的容器镜像"></a>

<a name="section-13"></a>

## 尝试使用更小的容器镜像

如果您的 Codex Security 插件包含 Optimize Container Image，请在已检出的可信应用代码目录中选择该技能。这项实验性技能需要 Node.js 22 或更高版本、支持 `optimize-container` 命令的 Codex Security CLI，以及设有资源限制、用后即可丢弃的 Linux Docker 环境。批准任何构建之前，请先确认使用的是哪个 Docker 套接字。

````
请使用 $codex-security:optimize-container 优化这个 Dockerfile，减小构建出的镜像体积。
确保追踪和每月导出 PDF 的功能仍可正常使用。替换生产容器和开发容器后，验证这两项功能。
请在开发容器中保留可用的 shell。
````

如果想在没有应用代码的情况下试用此工作流，请让技能运行随附的订单演示。演示使用合成数据，其中一个构建版本在替换容器后会丢失一笔订单。演示还会检查开发容器中的 shell。实际迁移时，请在选定的两个镜像上分别验证完整的工作负载。

对于每项必需的操作，请分别在原镜像和两个目标镜像上执行，并确认结果正确。例如，检查导出的 PDF 中的文本。如果需要升级现有数据，还应先用原镜像向一次性数据卷写入数据，再用该数据卷测试新镜像。先核对一条已有记录，再写入一条新记录并将其读回。使用同一镜像替换容器无法验证这项数据升级。

检查 Dockerfile 的改动、各镜像的大小、容器运行时使用的用户账户、未通过的检查项，以及尚未测试的功能。如果某项必需功能无法测试，请保留其依赖项。该技能不会扫描漏洞、发布镜像或部署到生产环境。

<a name="选择下一步工作流"></a>

<a name="section-14"></a>

## 选择下一步工作流

- 为下次扫描[配置范围和安全上下文](plugin/scans.md) ，或[审查代码变更](plugin/code-changes.md) 。 
- 确认相关证据后，[修复发现的问题并验证修复结果](plugin/fix-findings.md) ，或[创建议题来跟踪该问题](plugin/export-findings.md) 。 

如需了解其他扫描模式和工作流，请返回 [Codex Security 概览](../security.md) 。

---

[全书目录](../../CATALOG.md) · [上一章 · Daybreak Red Team 产品介绍](daybreak-red-team.md) · [下一章 · 工作台](plugin/workbench.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/plugin)
