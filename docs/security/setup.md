# Daybreak 设置

[全书目录](../../CATALOG.md) · [上一章 · 安全审查](security-review.md) · [下一章 · Daybreak 常见问题](faq.md)

<details>
<summary>本章目录</summary>

- [打开 Daybreak 并连接 GitHub](#section-11)
- [运行首次扫描](#section-12)
- [选择代码仓库的扫描方式](#section-13)
- [扫描本地检出的代码](#section-14)

</details>

使用 Daybreak Defense Factory 扫描已连接的 GitHub 代码仓库或其中的文件夹，并与团队分享扫描发现的问题。您还可以监控新提交或设置定期扫描。

Daybreak新建扫描欢迎概览修复发现的问题代码仓库扫描红队设置欢迎使用 Daybreak配置您的防御工厂配置 PR 审查在合并前发现有风险的更改。运行智能体扫描使用我们的 Cyber 模型查找漏洞。连接您的工具导入 Snyk、Endor Labs 或 Wiz 发现的安全问题。  

<a name="before-you-start"></a>

<a name="1-install-and-open-the-plugin"></a>

<a name="2-connect-github"></a>

<a name="打开-daybreak-并连接-github"></a>

<a name="section-11"></a>

## 打开 Daybreak 并连接 GitHub

1. 在 ChatGPT 网页版或桌面应用中，进入有权访问 Daybreak 的工作空间，打开插件。搜索 Daybreak Defense Factory (Preview)，然后安装并启用该插件。 
1. 在侧边栏中打开 Daybreak。在欢迎界面选择运行智能体扫描。 
1. 如果出现提示，请选择连接 GitHub，然后使用有权访问目标代码仓库的账号登录。 
[在插件市场中打开 Daybreak （在新标签页中打开）](https://chatgpt.com/plugins/plugin_connector_1p_6317a32dbf5c81919acd66de6722daf5)   

云端扫描在 [Codex 云端](../cloud.md) 运行。每位发起扫描的用户都需要建立自己的 GitHub 连接。Daybreak Defense Factory 不支持工作空间级别的连接。如果找不到目标代码仓库，请在配置访问权限中查看 GitHub 应用可以访问哪些代码仓库。必要时，请让 GitHub 管理员添加该代码仓库。

<a name="3-start-a-repository-scan"></a>

<a name="运行首次扫描"></a>

<a name="section-12"></a>

## 运行首次扫描

1. 在配置扫描页面选择一个代码仓库。 
1. 选择整个代码仓库可扫描默认分支，也可以选择指定文件夹或文件来缩小扫描范围。输入相对于代码仓库根目录的路径，每行一个。例如，输入 `src/` 即可仅扫描该文件夹中的应用代码。 
1. 选择开始扫描。看到首次扫描已加入队列后，选择查看扫描。核对扫描记录中的代码仓库和路径。之后，您可以从扫描页面再次打开这条记录。 
运行智能体扫描配置扫描选择要执行一次性扫描的代码仓库和扫描范围。代码仓库reporting-apireporting-api环境：无扫描范围整个代码仓库指定文件夹或文件src/每行输入一个相对于代码仓库根目录的路径。返回开始扫描  

<a name="4-review-findings-and-available-fixes"></a>

扫描完成后，打开其中一条问题记录，查看受影响的代码，以及攻击者可能通过哪些路径访问这段代码。如果扫描失败或提前停止，请先确认实际扫描了哪些内容，再解读结果。请参阅[审查发现的问题和修复方案](findings-and-fixes.md) 。

<a name="5-monitor-new-commits"></a>

<a name="选择代码仓库的扫描方式"></a>

<a name="section-13"></a>

## 选择代码仓库的扫描方式

在新建扫描中选择云端，然后选择代码仓库，并检查 Daybreak 将使用的[云端环境](../environments/cloud-environment.md) 。

| 扫描方式 | 适用场景 |
| --- | --- |
| 代码仓库扫描 | 对当前代码进行一次检查，查找已有问题，包括涉及多次提交的缺陷。 |
| 持续监控 | 检查默认分支上的新提交。如果还想审查近期的提交记录，可以选择回溯到何时开始检查。 |
| 定时扫描 | 按计划重复扫描代码仓库，适合定期审查默认分支。 |

新建扫描与团队分享在已连接的代码仓库中发现的问题。云端 · 推荐本地代码仓库identity-platform环境：身份环境（预览版）扫描方式代码仓库扫描扫描代码仓库的整个默认分支，查找安全问题。持续监控查找新提交引入的安全问题。定时扫描设置定时扫描计划，扫描代码仓库的整个默认分支。扫描范围整个代码仓库指定文件夹或文件取消开始扫描  

如需调整或暂停监控，请打开代码仓库，选择目标代码仓库，然后打开持续扫描设置。所有者、有编辑权限的用户和 Daybreak Defense Factory 管理员都可以更改这些设置，更改对整个团队生效。您还可以[编辑代码仓库的威胁模型](threat-model.md) ，更新后续扫描使用的上下文。

您可以[启用 pull request 审查](security-review.md) ，在合并前检查变更。通过[工作空间通知](notifications.md) ，您可以将扫描事件发送到自己控制的服务。

<a name="扫描本地检出的代码"></a>

<a name="section-14"></a>

## 扫描本地检出的代码

在桌面应用中选择新建扫描，然后选择本地。选择代码库可扫描本地检出的代码，选择变更可审查尚未提交的更改。扫描代码库时，您可以将范围限定在一个文件夹内。如果需要进行多轮扫描，并且可以投入更多时间和 Token，请开启深度扫描。

本地扫描发现的问题会显示在当前设备的概览中。本地扫描可能会将相关代码和提示发送给已配置的模型提供商。使用 Daybreak Blue 进行本地扫描需要具备受信任的访问权限。如果看到申请使用 Daybreak，请选择该选项以申请访问权限。

---

[全书目录](../../CATALOG.md) · [上一章 · 安全审查](security-review.md) · [下一章 · Daybreak 常见问题](faq.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/setup)
