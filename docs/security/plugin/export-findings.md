# 导出与追踪

[全书目录](../../../CATALOG.md) · [上一章 · 修复与验证](fix-findings.md) · [下一章 · 报告](vulnerability-reports.md)

<details>
<summary>本章目录</summary>

- [导出安全发现](#section-5)
- [跟踪选定的安全发现](#section-6)
- [审核议题或安全公告](#section-7)

</details>

您可以从已完成的扫描中导出安全发现，供其他工具使用。如果需要跟踪修复进度或协调披露工作，请让 Codex 起草议题或准备一份私密的 GitHub 安全公告草稿。

<a name="export-a-portable-artifact"></a>

<a name="导出安全发现"></a>

<a name="section-5"></a>

## 导出安全发现

在桌面应用中，前往安全 > 扫描，打开一次已完成的扫描。在产物下，选择发现结果 JSON 可打开结构化的安全发现。如果扫描生成了 SARIF 报告，也可以选择 SARIF 报告。可用的产物取决于应用和插件的版本。

当 Codex 提示可以导出本次扫描的安全发现时，您可以指定 JSON、CSV 或 SARIF 格式。要从终端导出，请将已保存的扫描目录传给 [CLI 导出命令](../cli/reference.md#section-33) 。

| 格式 | 用途 |
| --- | --- |
| JSON | 原样保留已封存的结构化安全发现，供工具和脚本使用。 |
| CSV | 在电子表格中查看安全发现。 |
| SARIF | 将安全发现发送到支持 SARIF 交换格式的工具。 |

如果希望导出的文件包含最新的分诊状态、关闭原因或备注，请先完成更改，再从插件导出 CSV。打开扫描目录中的 `exports/findings.csv` 即可查看。CLI 导出的是已保存的扫描结果，不包含本地分诊更新。

![已完成的 Codex Security 扫描，显示覆盖情况、发现结果、扫描清单、Markdown 报告和 SARIF 文件](../../images/c3c4b8e9f204f85222203df9.webp) ![已完成的 Codex Security 扫描，显示覆盖情况、发现结果、扫描清单、Markdown 报告和 SARIF 文件](../../images/493ce5a3a4166604b7b6d6c6.webp)   

打开已完成的扫描，即可查看覆盖情况、发现结果、扫描清单、Markdown 报告或 SARIF 文件。

选择 Markdown 报告，即可在您配置的编辑器中打开 `report.md`。

![生成的安全报告示例，显示扫描范围、威胁模型和已验证的安全发现](../../images/c706fec160ff4e725b1fef5e.webp) ![生成的安全报告示例，显示扫描范围、威胁模型和已验证的安全发现](../../images/6c602d385f724f667de62fee.webp)   

在生成的 Markdown 报告中查看扫描范围、威胁模型、已验证的安全发现，以及指向详细报告的链接。

归档报告时，请保留整个扫描目录。跟踪安全发现需要原始的 `scan-manifest.json` 和 `findings.json`。如果需要编辑安全发现，请先复制一份 `findings.json`，再编辑副本。

<a name="跟踪选定的安全发现"></a>

<a name="section-6"></a>

## 跟踪选定的安全发现

使用 `$codex-security:track-findings` 跟踪一项或多项已验证的安全发现。这些发现必须来自同一次已完成的扫描。每次运行请选择一个跟踪目标。

| 跟踪目标 | 需要指定的信息 |
| --- | --- |
| Linear 议题 | 团队，可选填项目 |
| GitHub 议题 | 代码仓库的所有者及代码仓库 |
| Jira 议题 | Atlassian 应用中的站点、项目和议题类型 |
| 私密的 GitHub 安全公告草稿 | 一项安全发现及其在 GitHub.com 上对应的公开源代码仓库 |

````
请使用 $codex-security:track-findings，为 [team] 团队起草一个 Linear 议题，说明 [completed scan directory] 中编号为 [finding ID] 的安全发现。
````

要批量跟踪，请在请求中列出各项安全发现的 ID。要在 Jira 中跟踪安全发现，请在 Codex 中连接 Atlassian 应用，并确认谁可以查看该项目中的议题。创建议题需要浏览和创建权限。复用现有议题需要读取权限，更新议题则需要同时具备读取和编辑权限。

要起草安全公告，请使用 GitHub CLI（`gh`）登录 GitHub.com。所用账户必须对公开且非派生的源代码仓库具有管理员权限。请从以 Git 修订版本（`git_revision`）为目标的扫描中选择一项安全发现。针对提交差异的扫描不符合条件。请准备好软件包名称、所属生态系统和受影响的版本。

<a name="审核议题或安全公告"></a>

<a name="section-7"></a>

## 审核议题或安全公告

1. 核对安全发现来自哪次扫描、选中了哪些发现，以及当前登录的账户。确认跟踪目标及其可见范围。对于敏感的安全发现，请使用私密的跟踪目标。通过内部或公开的 GitHub 议题披露安全发现，必须获得明确的披露批准。 
1. 核对 Codex 提议的操作是创建、复用还是更新议题。对于安全公告，Codex 可以创建私密草稿，也可以复用匹配的草稿或已发布的公告。 
1. 阅读标题和正文，并核对源代码位置。安全公告草稿将来可能会公开。请移除凭据、非公开的证据，以及不必要的漏洞利用细节。 
1. 在 Codex 创建或更新议题或公告之前，请先在 Codex 对话中审核并批准预览内容。如果预览内容发生变化，请重新审核并批准。 

即使 Codex 无法重新打开议题，也请保存跟踪系统返回的议题 ID 或链接。对于新建的安全公告，Codex 会检查草稿是否与您批准的内容一致。

如果 Codex 无法确定自己是否已创建或更新议题或公告，就会停止批量处理。重试前，请先在跟踪系统中查找相应的议题或公告，再询问 Codex 还有哪些安全发现尚未尝试处理。

负责人接手该议题或公告并同意修复后，请继续按[修复并验证安全发现](fix-findings.md) 中的步骤操作。

---

[全书目录](../../../CATALOG.md) · [上一章 · 修复与验证](fix-findings.md) · [下一章 · 报告](vulnerability-reports.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/plugin/export-findings)
