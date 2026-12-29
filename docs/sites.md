# 认识 Sites

[全书目录](../CATALOG.md) · [上一章 · 在 Slack 使用 ChatGPT](third-party/slack.md) · [下一章 · 创建网站](sites/creating-a-site.md)

<details>
<summary>本章目录</summary>

- [快速入门](#section-1)
- [探索站点的用途](#section-2)
- [了解限制和不支持的用途](#section-10)

</details>

在 ChatGPT 或 Codex 中描述您想要的网站、Web 应用或游戏，然后使用站点功能发布它。您可以从一个想法入手，使用 Remix 在同事的站点基础上创建自己的版本，也可以使用自己已构建的兼容项目。

<a name="section-1"></a>

## 快速入门

- 使用提示词[创建站点](sites/creating-a-site.md)，或[使用 Remix 从现有站点开始构建](sites/creating-a-site.md#start-from-an-existing-site-with-remix)。 
- [添加数据和连接](sites/data-and-connections.md)，以便保存记录、连接应用或让访客登录。 
- [发布站点并分享给目标受众](sites/publishing-and-sharing.md)，或邀请他人编辑站点。 
- [管理站点](sites/managing-a-site.md)，查看分析数据、更改域名或检查已保存的版本。 
- 参阅[用量与费用](sites/usage-and-cost.md)，了解您的托管额度、费率和预计每月费用。 

<a name="section-2"></a>

## 探索站点的用途

 第 1 个示例，共 6 个 

<a name="section-3"></a>

###  资源中心 

 资源中心可以按主题整理文档和链接，并提供搜索功能和简短说明，方便访客找到所需资源。每条搜索结果都可以链接到原始文档或页面。 

 应用场景示例 

- 新员工入职门户
- 团队规章制度与办事流程库
- 产品发布资源中心
- 客户培训与支持中心 
![员工资源中心示意图，展示搜索框、按主题分组的资源、文档卡片和欢迎指南。](images/386e3390d96707f1461ce65f.webp) ![员工资源中心示意图，展示搜索框、按主题分组的资源、文档卡片和欢迎指南。](images/386e3390d96707f1461ce65f.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

<a name="section-4"></a>

####  如何搭建 

1.  提供哪些材料 提供文档或链接，并为每项资源注明标题、简介和类别。说明谁会使用资源中心，以及哪些资源需要重点展示。 
1.  提出哪些要求 要求用卡片展示资源，支持在标题和简介中搜索，也支持按类别筛选。说明每张卡片展示哪些信息，点击后打开原始链接还是资源中心内的页面，以及资源列表应如何更新。指定搜索无结果时访客应看到的内容。 
1.  检查哪些内容 搜索一项已知资源，再为搜索添加筛选条件，并尝试一次没有匹配结果的搜索。确认目标访客能打开链接指向的资源，也能用手机浏览资源中心。  

<a name="section-5"></a>

###  仪表板 

 仪表板可以在同一视图中展示汇总数据、图表和表格。用户可以按日期范围、团队或类别筛选数据并比较结果。 

 应用场景示例 

- 营销活动成效
- 销售商机进展与销售预测
- 客服请求量与响应时间
- 产品采用情况与用户参与度 
![营销仪表板示意图，展示时间范围筛选器、成效概览、渠道对比和营销活动明细表。](images/217210ce299d3b1fef914d3f.webp) ![营销仪表板示意图，展示时间范围筛选器、成效概览、渠道对比和营销活动明细表。](images/217210ce299d3b1fef914d3f.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

####  如何搭建 

1.  提供哪些材料 提供电子表格或数据样本。说明每行和每列代表什么，并给出各项指标的定义和单位。 
1.  提出哪些要求 要求展示汇总数据、图表和明细表，并支持按日期或类别筛选。指定哪些视图应同步更新，以及如何添加或刷新数据。说明筛选无结果时应显示什么。区分缺失值和零。如果计算比率时分母为零，应将该比率显示为“不可用”。 
1.  检查哪些内容 在筛选前后分别对照原始数据，核对合计值和计算结果。测试筛选无结果、数值缺失和计算比率时分母为零这三种情况，确认每种情况都按您指定的规则处理。  

<a name="section-6"></a>

###  跟踪表 

 跟踪表可以列出任务或事项，并标明负责人、日期和状态。用户可以筛选要查看的内容，也可以更新自己有权修改的事项。 

 应用场景示例 

- 产品发布任务
- 项目里程碑与依赖关系
- 编辑排期与内容审核
- 新客户入门进度 
![产品发布跟踪表示意图，表中列出任务、负责人、截止日期、状态和阻碍进展的问题。](images/8a35de080f52aa2b625504bc.webp) ![产品发布跟踪表示意图，表中列出任务、负责人、截止日期、状态和阻碍进展的问题。](images/8a35de080f52aa2b625504bc.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

####  如何搭建 

1.  提供哪些材料 提供示例事项，列出名称、负责人、日期和状态等字段。说明各状态标签的含义，以及事项之间有哪些依赖关系。 
1.  提出哪些要求 要求用表格或看板展示事项，支持按负责人和状态筛选，并能添加或编辑事项。说明何时应将事项标记为“逾期”或“受阻”。指定更新后的内容应保存在哪里，以及谁可以查看或修改这些内容。 
1.  检查哪些内容 添加或编辑一个事项，然后重新加载页面，确认更改已保存。逐一测试各个状态，并将截止日期设为过去的某一天。如果权限因人而异，请使用不同账号核对谁可以查看事项、谁可以编辑事项。  

<a name="section-7"></a>

###  申请表 

 申请表可以通过输入字段、选项和附件收集信息。您可以要求表单检查必填项，保存提交内容供审核人员查看，并在提交后显示确认消息，说明后续流程。 

 应用场景示例 

- 创意简报与设计需求
- 活动与工作坊支持申请
- IT 资源与软件访问权限申请
- 提交客户反馈 
![创意需求申请表示意图，包含项目名称、需求简述、交付物、截止日期、附件和提交按钮。](images/015e0668e36756fc19710787.webp) ![创意需求申请表示意图，包含项目名称、需求简述、交付物、截止日期、附件和提交按钮。](images/015e0668e36756fc19710787.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

####  如何搭建 

1.  提供哪些材料 提供表单模板，或列出要收集的信息。标明必填字段，列出可选答案和允许上传的附件。 
1.  提出哪些要求 要求表单检查必填项是否已填写、输入格式是否符合要求，并提示哪些内容需要修改。指定哪些答案会触发后续问题。说明提交内容和附件应保存在哪里、谁可以审核，以及确认消息应告知提交者哪些信息。 
1.  检查哪些内容 提交一份填写完整的表单，确认指定的审核人员能查看已保存的申请。测试必填项留空和输入内容无效这两种情况，检查表单是否提示需要修改的地方。如果表单支持上传文件，请确认审核人员能打开已保存的附件。  

<a name="section-8"></a>

###  计算器 

 计算器可以按您提供的公式，根据用户输入的数值进行估算。用户可以调整数值、比较不同方案，并在每个结果旁查看单位和假设条件。 

 应用场景示例 

- 活动预算方案
- 团队人员配置与工作量估算
- 工作坊时长与每组人数
- 项目工期估算 
![团队产能规划工具示意图，展示团队人数和工作量输入项、产能估算、假设条件和方案对比。](images/98a723764924d305762f711d.webp) ![团队产能规划工具示意图，展示团队人数和工作量输入项、产能估算、假设条件和方案对比。](images/98a723764924d305762f711d.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

####  如何搭建 

1.  提供哪些材料 提供公式、单位和假设条件，并附上一个包含计算过程和预期结果的算例。说明用户可以调整哪些输入值，以及哪些数值应保持固定。 
1.  提出哪些要求 要求使用带标签的输入框或滑块，并设置初始值和允许范围。在结果旁显示单位和假设条件。说明输入值为零、留空或超出范围时应如何处理，包括何时提示错误、何时显示结果不可用。如果用户需要比较方案，请指定哪些结果应并排展示。 
1.  检查哪些内容 输入算例中的数值，将计算结果与预期结果对照。更改一个输入值，检查结果是否正确更新。分别测试零值、空值和超出范围的数值，确认每种情况下计算器都按您的要求响应。  

<a name="section-9"></a>

###  分步引导流程 

 分步引导流程可以将任务拆成几个步骤，并根据用户之前的回答调整后续问题。用户可以返回上一步，按需保存进度，并在完成流程后获得简报、清单或您指定的其他成果。 

 应用场景示例 

- 员工入职清单
- 项目启动规划
- 编写营销活动简报
- 供应商审核与审批流程 
![项目启动指南示意图，展示带编号的步骤、针对当前步骤的规划问题、进度指示器和“下一步”按钮。](images/7639a4429925f6c382ea1916.webp) ![项目启动指南示意图，展示带编号的步骤、针对当前步骤的规划问题、进度指示器和“下一步”按钮。](images/7639a4429925f6c382ea1916.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

####  如何搭建 

1.  提供哪些材料 提供流程清单或提纲。按顺序列出步骤，标明必答问题，并说明在哪些步骤中，不同选择会引出不同的后续问题。附上最终成果的示例。 
1.  提出哪些要求 要求每次只显示一个步骤，标明当前进度，并在用户返回上一步时保留已填答案。指定最终要生成的内容，说明必答问题留空时如何处理，以及不再适用的答案应删除还是标记。如果需要保存进度，请说明保存位置，以及谁可以从上次停下的地方继续。 
1.  检查哪些内容 测试主流程和每个分支。将一个必答问题留空，然后更改之前的选择。检查后续问题和最终生成的内容是否随之更新，以及不再适用的答案是否已删除或标记。如果您要求保存进度，请重新加载页面，确认能从上次停下的地方继续。  

示例配有插图，内容均为虚构。

<a name="section-10"></a>

## 了解限制和不支持的用途

站点功能在其支持的运行环境中托管 Web 内容。部分框架、专用网络、数据库、后台服务和托管方式不受支持。

站点支持 HTTP、HTTPS 和 WebSocket 协议，不支持原始 TCP 入站和出站连接。

| 资源 | 每个站点的存储上限 |
| --- | --- |
| D1 数据库 | 10 GB |
| R2 对象存储 | 无固定存储上限 |

如需了解目前支持的数据驻留地区及工作空间要求，请参阅帮助中心的[管理工作空间的 ChatGPT 站点](https://help.openai.com/en/articles/20001338-managing-chatgpt-sites-for-your-workspace)。

您可以销售商品或服务，并通过第三方支付服务商收款。只有该服务商可以收集和处理支付卡数据，您的站点和 OpenAI 均不得收集或处理这些数据。其他金融交易仍属禁止范围。您负责支付服务的集成、订单履约、退款、客户支持及适用税费。具体要求请参阅[站点条款](https://openai.com/policies/chatgpt-sites-terms/)。

不得使用站点处理受保护的健康信息、分发恶意软件、为网络钓鱼提供便利、冒充他人或组织，或以其他方式违反 OpenAI 政策。

如果您的站点或其内容以未满 13 岁或未达到适用数字同意年龄的儿童为目标受众，或主要为这些儿童设计，您必须将站点保持为私密状态，且仅可将其用于个人非商业用途。

如需了解开放范围和使用限制，请参阅帮助中心的[创建和管理 ChatGPT 站点](https://help.openai.com/en/articles/20001339)。

[](sites/usage-and-cost.md)[](sites/usage-and-cost.md#monthly-hosting-allowances)[](sites/usage-and-cost.md#hosting-usage-rates)[](sites/usage-and-cost.md#estimate-your-monthly-cost)[](sites/creating-a-site.md#guided-projects)[](sites/creating-a-site.md#get-started-with-sites)[](sites/creating-a-site.md#build-on-and-edit-your-site)[](sites/creating-a-site.md#tips-for-building-your-site)[](sites/creating-a-site.md#example-prompts)[](sites/creating-a-site.md#tips-for-building-your-site)[](sites/creating-a-site.md#describe-your-site)[](sites/creating-a-site.md#save-records-and-progress)[](sites/data-and-connections.md#bring-user-data-to-your-site-with-plugins)[](sites/data-and-connections.md#build-a-site-with-connected-data)[](sites/data-and-connections.md#data-loading)[](sites/data-and-connections.md#write-to-an-app)[](sites/data-and-connections.md#let-visitors-choose-their-connections)[](sites/data-and-connections.md#add-sign-in-with-chatgpt)[](sites/data-and-connections.md#choose-storage-and-sign-in-features)[](sites/data-and-connections.md#load-visitor-data-via-plugins)[](sites/data-and-connections.md#choose-a-supported-site-shape)[](sites/publishing-and-sharing.md#review-before-you-share)[](sites/publishing-and-sharing.md#review-before-you-share)[](sites/publishing-and-sharing.md#review-before-you-share)[](sites/publishing-and-sharing.md#review-before-you-share)[](sites/publishing-and-sharing.md#publish-an-update)[](sites/publishing-and-sharing.md#choose-who-can-visit)[](sites/publishing-and-sharing.md#invite-people-outside-your-workspace)[](sites/publishing-and-sharing.md#collaborate-on-a-site)[](sites/publishing-and-sharing.md#review-and-share-your-site)[](sites/publishing-and-sharing.md#control-access-and-secrets)[](sites/publishing-and-sharing.md#update-your-site)[](sites/managing-a-site.md#review-site-analytics)[](sites/managing-a-site.md#change-a-site-url)[](sites/managing-a-site.md#connect-a-custom-domain)[](sites/managing-a-site.md#configure-runtime-environment-values)[](sites/managing-a-site.md#take-down-or-delete-a-site)[](sites/managing-a-site.md#understand-projects-versions-and-deployments)[](sites/data-and-connections.md)

---

[全书目录](../CATALOG.md) · [上一章 · 在 Slack 使用 ChatGPT](third-party/slack.md) · [下一章 · 创建网站](sites/creating-a-site.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/sites)
