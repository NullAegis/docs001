# 完整更新日志（4/5）

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-3.md) · [下一章 · 完整更新日志](changelog--part-5.md)

<details>
<summary>本章目录</summary>

- [新功能](#section-297)
- [更新日志](#section-298)
- [新功能](#section-304)
- [错误修复](#section-305)
- [文档](#section-306)
- [维护](#section-307)
- [变更日志](#section-308)
- [问题修复](#section-313)
- [更新日志](#section-314)
- [新功能](#section-318)
- [错误修复](#section-319)
- [维护](#section-320)
- [更新日志](#section-321)
- [新功能](#section-331)
- [问题修复](#section-332)
- [文档](#section-333)
- [维护](#section-334)
- [更新日志](#section-335)
- [错误修复](#section-344)
- [更新日志](#section-345)
- [新功能](#section-347)
- [错误修复](#section-348)
- [更新日志](#section-349)
- [问题修复](#section-351)
- [更新日志](#section-352)
- [新功能](#section-354)
- [更新日志](#section-355)
- [新功能](#section-357)
- [错误修复](#section-358)
- [配置和 API 更新](#section-359)
- [更新日志](#section-360)
- [错误修复](#section-367)
- [新功能](#section-369)
- [问题修复](#section-370)
- [维护工作](#section-371)
- [更新日志](#section-372)
- [2026年8月](#section-373)
- [新功能](#section-377)
- [错误修复](#section-378)
- [维护工作](#section-379)
- [更新日志](#section-380)
- [错误修复](#section-384)
- [更新日志](#section-385)
- [新功能](#section-390)
- [问题修复](#section-391)
- [更新日志](#section-392)

</details>

<a name="section-297"></a>

## 新功能

  - 现在可以在模型选择器中选择 GPT-6 Sol 或 GPT-6 Luna。达到速率限制时，系统现在会提示您切换模型，并推荐 GPT-6 Luna。（[#47405](https://github.com/openai/codex/pull/47405) ） 

<a name="更新日志"></a>

<a name="section-298"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.156.1](https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.156.1) 

  - [#47405](https://github.com/openai/codex/pull/47405)  [0.156.0 热修复] 将 GPT-6 Sol 和 Luna 添加到模型目录中 ([#47332](https://github.com/openai/codex/pull/47332) ) [@imac-oai](https://github.com/imac-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.156.1)  

-    2026-09-22  

<a name="section-299"></a>

###   Codex App  26.917   

<a name="新功能"></a>

<a name="section-300"></a>

### 新功能

  - 新增通知音效设置，适用于任务完成、权限请求和提问。您可以选择默认、经典或无。在 macOS 上，您还可以选择系统音效或导入音频文件。 

<a name="性能改进与问题修复"></a>

<a name="section-301"></a>

### 性能改进与问题修复

  - 新增登录恢复对话框。当会话错误导致应用无法启动时，您可以通过该对话框恢复登录。 
  - 工作树设置完成后，重命名对话框现在会保留聊天标题。 

-    2026-09-22  

<a name="section-302"></a>

###   GPT-6 Sol 和 Luna 在 Codex 和 ChatGPT 工作中陆续上线   

GPT-6 Sol 和 GPT-6 Luna 正在 Codex 和 ChatGPT 工作中陆续上线，Token 单价均低于上一代 GPT-5.6 模型。对于复杂的编程任务和智能体工作流，请使用 Sol。需要批量处理目标明确的任务时，请使用 Luna。

这两款模型正陆续向 Plus、Pro、Business、Enterprise 和 Edu 用户开放。免费版和 Go 用户可以在桌面应用中使用 Luna。模型是否可用取决于推出进度和工作空间设置。Enterprise 管理员必须启用新模型，其工作空间的用户才能使用。在 ChatGPT 中，您可以在“工作”模式和 Codex 中使用这两款模型，但“聊天”模式不支持这两款模型。

模型可用后，您可以在模型选择器中选择所需模型。在 CLI 中，您可以使用 `/model` 选择模型，也可以使用 `codex --model gpt-6-sol` 或 `codex --model gpt-6-luna` 启动任务。

有关模型选择和迁移的指南，请参阅[模型](models.md) 。有关额度费率和用量的信息，请参阅[定价](pricing.md) 。要了解管理员如何控制模型访问权限，请参阅[工作空间中的模型可用性](enterprise/workspace-model-availability.md) 。

-    2026-09-22  

<a name="section-303"></a>

###   Codex CLI 0.156.0   

````
$ npm install -g @openai/codex@0.156.0
````

查看详情  

<a name="新功能"></a>

<a name="section-304"></a>

## 新功能

  - 使用 `/tui` 可选择在下次启动时进入全屏界面，支持搜索对话记录、用鼠标选择文本以及右键复制。（[#46732](https://github.com/openai/codex/pull/46732) 、[#46734](https://github.com/openai/codex/pull/46734) 、[#46883](https://github.com/openai/codex/pull/46883) 、[#46895](https://github.com/openai/codex/pull/46895) ） 
  - 语音对话现已默认启用。可按 F8 开启或关闭语音对话，使用 `/voice settings` 选择声音。Linux 和 Windows 版本均内置音频运行时。（[#44921](https://github.com/openai/codex/pull/44921) 、[#46071](https://github.com/openai/codex/pull/46071) 、[#44622](https://github.com/openai/codex/pull/44622) 、[#44714](https://github.com/openai/codex/pull/44714) 、[#44922](https://github.com/openai/codex/pull/44922) ） 
  - 在 `/usage` 分析面板中查看账号用量、Token 总数以及插件和技能的使用情况。（[#45764](https://github.com/openai/codex/pull/45764) 、[#45769](https://github.com/openai/codex/pull/45769) ） 
  - 在智能体指挥中心按状态筛选任务并创建工作树会话。工作树支持现已默认启用。（[#46839](https://github.com/openai/codex/pull/46839) 、[#45276](https://github.com/openai/codex/pull/45276) 、[#44870](https://github.com/openai/codex/pull/44870) ） 
  - 使用六款新主题自定义终端外观，并直接在回复中查看受支持的 Mermaid 图表和独立成行的公式。（[#46504](https://github.com/openai/codex/pull/46504) 、[#46054](https://github.com/openai/codex/pull/46054) 、[#45612](https://github.com/openai/codex/pull/45612) ） 
  - 通过 `/daemon` 更新本地后台服务器，或使用 `--no-daemon` 绕过该服务器。（[#45854](https://github.com/openai/codex/pull/45854) 、[#46088](https://github.com/openai/codex/pull/46088) ） 

<a name="错误修复"></a>

<a name="section-305"></a>

## 错误修复

  - 当轮次失败、中断或收到子智能体完成事件时，保留已流式输出的回答和计划。（[#45549](https://github.com/openai/codex/pull/45549) 、[#46867](https://github.com/openai/codex/pull/46867) ） 
  - 修复 tmux 和 SSH 会话中的剪贴板转发问题，并在终端以逐键输入的形式发送粘贴文本时保留制表符缩进。（[#45457](https://github.com/openai/codex/pull/45457) 、[#45454](https://github.com/openai/codex/pull/45454) ） 
  - 恢复会话时还原规划模式，编辑先前的提示词时保留原线程的标识和设置。（[#45519](https://github.com/openai/codex/pull/45519) 、[#45845](https://github.com/openai/codex/pull/45845) ） 
  - 修复通过系统代理登录的问题，并在 OAuth 元数据发现返回 503 错误时刷新 MCP 凭据。（[#46562](https://github.com/openai/codex/pull/46562) 、[#44636](https://github.com/openai/codex/pull/44636) ） 
  - 防止播放暂停或短时间内收到大量音频时丢失语音。（[#46880](https://github.com/openai/codex/pull/46880) ） 
  - 修复沙盒隔离漏洞，涉及 Windows 入站连接、Linux/macOS 特权套接字以及通过 macOS 只读文件句柄写入数据。（[#44639](https://github.com/openai/codex/pull/44639) 、[#45984](https://github.com/openai/codex/pull/45984) 、[#46500](https://github.com/openai/codex/pull/46500) ） 

<a name="文档"></a>

<a name="section-306"></a>

## 文档

  - 明确说明已弃用的 `friendly` 和 `pragmatic` 个性设置不再决定回复风格。（[#45809](https://github.com/openai/codex/pull/45809) ） 
  - 说明在网络代理的允许和拒绝模式中，`?` 如何匹配单个字符。（[#46027](https://github.com/openai/codex/pull/46027) ） 

<a name="维护"></a>

<a name="section-307"></a>

## 维护

  - 更新随包提供的 TLS 依赖项，其中 Linux musl 构建使用 OpenSSL 3.6.4。（[#45149](https://github.com/openai/codex/pull/45149) 、[#45489](https://github.com/openai/codex/pull/45489) ） 

<a name="变更日志"></a>

<a name="section-308"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.156.0](https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.156.0) 

  - [#44606](https://github.com/openai/codex/pull/44606)  保留完整的诊断附件，并报告未完成的上传 [@chess-oai](https://github.com/chess-oai)  
  - [#44611](https://github.com/openai/codex/pull/44611)  在轮次开始事件中保留根轮次的归属信息 [@owenlin0](https://github.com/owenlin0)  
  - [#44613](https://github.com/openai/codex/pull/44613)  为本地 Codex 桌面端会话启用用户验证 [@riley-oai](https://github.com/riley-oai)  
  - [#44615](https://github.com/openai/codex/pull/44615)  在 `codex doctor` 中将非交互式哑终端作为警告处理 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44616](https://github.com/openai/codex/pull/44616)  简化企业 OAuth 登录辅助函数，并扩充回调测试 [@nicksteele-oai](https://github.com/nicksteele-oai)  
  - [#44617](https://github.com/openai/codex/pull/44617)  对于未经评分的权限扩大操作，使 Guardian 缓存的审批结果失效 [@jif-oai](https://github.com/jif-oai)  
  - [#44619](https://github.com/openai/codex/pull/44619)  允许垃圾回收器回收已丢弃的代码模式工具响应 [@jif-oai](https://github.com/jif-oai)  
  - [#44620](https://github.com/openai/codex/pull/44620)  在 MXC 中支持临时和最小范围的文件系统授权 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#44622](https://github.com/openai/codex/pull/44622)  添加 `/voice settings`，用于为后续对话选择声音 [@bc-openai](https://github.com/bc-openai)  
  - [#44626](https://github.com/openai/codex/pull/44626)  为 MXC 启动请求添加有界的环境信息传输机制 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#44628](https://github.com/openai/codex/pull/44628)  在 Responses 的轮次元数据中提供会话分析状态 [@marksteinbrick-oai](https://github.com/marksteinbrick-oai)  
  - [#44629](https://github.com/openai/codex/pull/44629)  在 MCP OAuth 登录流程中支持手动输入回调信息 [@willwang-openai](https://github.com/willwang-openai)  
  - [#44631](https://github.com/openai/codex/pull/44631)  重新打开智能体指挥中心时，将焦点移至任务列表 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44636](https://github.com/openai/codex/pull/44636)  OAuth 元数据发现收到 503 响应时，通过 OIDC 恢复发现流程 [@malsamiri-oai](https://github.com/malsamiri-oai)  
  - [#44639](https://github.com/openai/codex/pull/44639)  阻止非回环入站流量进入 Windows 离线沙盒 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#44646](https://github.com/openai/codex/pull/44646)  使用共享客户端时也遵循各线程停用分析的设置 [@priyanshusingh-de](https://github.com/priyanshusingh-de)  
  - [#44650](https://github.com/openai/codex/pull/44650)  强制执行托管配置指定的模型提供方选择和定义 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#44651](https://github.com/openai/codex/pull/44651)  让指挥中心持续显示错误，并保留草稿 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44654](https://github.com/openai/codex/pull/44654)  在 Codex Doctor 中保留有关缺失环境变量的诊断信息 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44655](https://github.com/openai/codex/pull/44655)  让各项运行时能力均遵循线程级插件排除设置 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#44656](https://github.com/openai/codex/pull/44656)  将轮次指标归入该轮次实际使用的模型 [@eternal-openai](https://github.com/eternal-openai)  
  - [#44658](https://github.com/openai/codex/pull/44658)  辅助进程退出后，保持 Windows 沙盒的专用桌面运行 [@chess-oai](https://github.com/chess-oai)  
  - [#44659](https://github.com/openai/codex/pull/44659)  在委派给智能体的工作中保留轮次触发来源 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai)  
  - [#44661](https://github.com/openai/codex/pull/44661)  跟踪工具调用的接收、结果就绪和代码模式分派 [@anp-oai](https://github.com/anp-oai)  
  - [#44666](https://github.com/openai/codex/pull/44666)  让 TUI 遵循系统的减少动态效果偏好 [@imac-oai](https://github.com/imac-oai)  
  - [#44669](https://github.com/openai/codex/pull/44669)  使用明确的路径上下文解析文件系统访问拒绝规则 [@seanh-oai](https://github.com/seanh-oai)  
  - [#44670](https://github.com/openai/codex/pull/44670)  将登录设置的重定向限制在已知的平台来源内 [@hintz-openai](https://github.com/hintz-openai)  
  - [#44671](https://github.com/openai/codex/pull/44671)  在静音或音频积压期间保持语音会话运行 [@bc-openai](https://github.com/bc-openai)  
  - [#44675](https://github.com/openai/codex/pull/44675)  在模型请求的边界处刷新全局指令 [@vkg-oai](https://github.com/vkg-oai)  
  - [#44676](https://github.com/openai/codex/pull/44676)  使用明确的执行主机路径上下文解析权限配置文件 [@seanh-oai](https://github.com/seanh-oai)  
  - [#44691](https://github.com/openai/codex/pull/44691)  对被忽略的配置项发出警告 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#44693](https://github.com/openai/codex/pull/44693)  让所选配置文件的设置优先于新线程的托管默认设置 [@alexr-oai](https://github.com/alexr-oai)  
  - [#44694](https://github.com/openai/codex/pull/44694)  在发布产物中包含 Windows 沙盒服务 [@johnl-oai](https://github.com/johnl-oai)  
  - [#44701](https://github.com/openai/codex/pull/44701)  添加线程级指令提供方 [@vkg-oai](https://github.com/vkg-oai)  
  - [#44711](https://github.com/openai/codex/pull/44711)  取消或删除会话后返回指挥中心 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44714](https://github.com/openai/codex/pull/44714)  为 Linux 版本内置语音运行时，并提高音频可靠性 [@bc-openai](https://github.com/bc-openai)  
  - [#44732](https://github.com/openai/codex/pull/44732)  明确文件夹信任提示，并支持受限界面组件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44742](https://github.com/openai/codex/pull/44742)  新建会话或切换线程时保留编辑器中已复制的文本 [@bc-openai](https://github.com/bc-openai)  
  - [#44744](https://github.com/openai/codex/pull/44744)  让归档确认界面的数字快捷键立即生效 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44746](https://github.com/openai/codex/pull/44746)  解析启动目标后检查文件夹信任状态 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44747](https://github.com/openai/codex/pull/44747)  更新 `quinn-proto`，并允许使用已锁定版本的 H3 Git 源 [@richardopenai](https://github.com/richardopenai)  
  - [#44749](https://github.com/openai/codex/pull/44749)  回放 TUI 历史记录时保留语音字幕的顺序 [@bc-openai](https://github.com/bc-openai)  
  - [#44752](https://github.com/openai/codex/pull/44752)  在智能体概览的任务详情中渲染 Markdown [@etraut-openai](https://github.com/etraut-openai)  
  - [#44755](https://github.com/openai/codex/pull/44755)  创建或恢复 TUI 任务前，检查用户是否已同意访问文件夹 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44814](https://github.com/openai/codex/pull/44814)  测试禁用托管统一执行功能时运行已获批准的命令 [@jif-oai](https://github.com/jif-oai)  
  - [#44826](https://github.com/openai/codex/pull/44826)  在状态响应中提供 MCP 服务器声明的能力 [@gpeal](https://github.com/gpeal)  
  - [#44832](https://github.com/openai/codex/pull/44832)  添加受信任的企业 MCP 身份验证配置 [@nicksteele-oai](https://github.com/nicksteele-oai)  
  - [#44857](https://github.com/openai/codex/pull/44857)  在整个 TUI 中按主题统一线程配色 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44862](https://github.com/openai/codex/pull/44862)  让临时派生线程保留父线程的缓存亲和性 [@jif-oai](https://github.com/jif-oai)  
  - [#44865](https://github.com/openai/codex/pull/44865)  将代码模式回调委托的作用域限定为单次执行 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#44866](https://github.com/openai/codex/pull/44866)  为已让出执行权的代码模式工具调用保留其原始上下文 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#44867](https://github.com/openai/codex/pull/44867)  为代码模式通知保留其来源对应的预算 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#44870](https://github.com/openai/codex/pull/44870)  默认启用工作树，并明确本地守护进程的错误提示 [@bc-openai](https://github.com/bc-openai)  
  - [#44872](https://github.com/openai/codex/pull/44872)  在 Windows MXC 沙盒中支持托管网络策略 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#44877](https://github.com/openai/codex/pull/44877)  注册用户验证时返回公钥元数据 [@riley-oai](https://github.com/riley-oai)  
  - [#44879](https://github.com/openai/codex/pull/44879)  让 Astra 编辑器中的星星淡出，并使光标重绘更稳定 [@imac-oai](https://github.com/imac-oai)  
  - [#44883](https://github.com/openai/codex/pull/44883)  如果起始模型不受支持，拒绝有关 Token 预算的历史备注 [@jif-oai](https://github.com/jif-oai)  
  - [#44893](https://github.com/openai/codex/pull/44893)  在模型发现结果中提供可用的访问计划 [@faizan-oai](https://github.com/faizan-oai)  
  - [#44903](https://github.com/openai/codex/pull/44903)  接入 Windows 原生 MXC 辅助程序入口 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#44905](https://github.com/openai/codex/pull/44905)  在 App Server API 中提供已禁用插件的设置 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#44915](https://github.com/openai/codex/pull/44915)  移除已弃用的 `thread/rollback` API [@owenlin0](https://github.com/owenlin0)  
  - [#44921](https://github.com/openai/codex/pull/44921)  默认启用 TUI 语音对话 [@bc-openai](https://github.com/bc-openai)  
  - [#44922](https://github.com/openai/codex/pull/44922)  在 Windows 发行版中内置原生语音运行时 [@bc-openai](https://github.com/bc-openai)  
  - [#44924](https://github.com/openai/codex/pull/44924)  重新启动语音输出时刷新扬声器格式 [@bc-openai](https://github.com/bc-openai)  
  - [#44925](https://github.com/openai/codex/pull/44925)  在安静的轮次中，允许先于字幕接收语音回复音频 [@bc-openai](https://github.com/bc-openai)  
  - [#44928](https://github.com/openai/codex/pull/44928)  收到低音量采样时保留语音电平表的历史记录 [@bc-openai](https://github.com/bc-openai)  
  - [#44930](https://github.com/openai/codex/pull/44930)  在随包提供的 GPT-5.4 和 GPT-5.5 中嵌入友好风格指令 [@rhan-oai](https://github.com/rhan-oai)  
  - [#44931](https://github.com/openai/codex/pull/44931)  停止在托管代理环境中设置 `YARN_NO_PROXY` [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#44932](https://github.com/openai/codex/pull/44932)  统一上下文快照，并按窗口对请求分组 [@pakrym-oai](https://github.com/pakrym-oai)  
  - [#44933](https://github.com/openai/codex/pull/44933)  从 TUI 中移除 Windows 上针对所有用户均可写位置的扫描和警告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44934](https://github.com/openai/codex/pull/44934)  为远程压缩和代码模式工具添加场景快照 [@pakrym-oai](https://github.com/pakrym-oai)  
  - [#44935](https://github.com/openai/codex/pull/44935)  从 TUI 中移除个性选择功能 [@rhan-oai](https://github.com/rhan-oai)  
  - [#44938](https://github.com/openai/codex/pull/44938)  在没有安装 URL 时也能检测连接器身份验证失败 [@priyanshusingh-de](https://github.com/priyanshusingh-de)  
  - [#44939](https://github.com/openai/codex/pull/44939)  设置 Windows 沙盒时遵循执行主机配置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44942](https://github.com/openai/codex/pull/44942)  明确语音包有关 Windows Visual C++ 运行时的提示 [@bc-openai](https://github.com/bc-openai)  
  - [#44944](https://github.com/openai/codex/pull/44944)  对已有的 App Server 线程强制执行托管提供方要求 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#44945](https://github.com/openai/codex/pull/44945)  通过 App Server 处理 TUI 中的 Windows 沙盒设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44946](https://github.com/openai/codex/pull/44946)  移除“友好”和“务实”两种个性的选择功能 [@rhan-oai](https://github.com/rhan-oai)  
  - [#44948](https://github.com/openai/codex/pull/44948)  为异步提问和插件刷新添加上下文快照 [@pakrym-oai](https://github.com/pakrym-oai)  
  - [#44952](https://github.com/openai/codex/pull/44952)  在扬声器更新和历史记录交接时保持语音字幕可见 [@bc-openai](https://github.com/bc-openai)  
  - [#44957](https://github.com/openai/codex/pull/44957)  在智能体指挥中心支持按模型分组 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44969](https://github.com/openai/codex/pull/44969)  在指挥中心以只读历史记录形式打开由其他位置管理的任务 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44970](https://github.com/openai/codex/pull/44970)  在智能体指挥中心显示任务的 Token 数和用量估算 [@etraut-openai](https://github.com/etraut-openai)  
  - [#44976](https://github.com/openai/codex/pull/44976)  统一上下文快照文本的渲染方式 [@pakrym-oai](https://github.com/pakrym-oai)  
  - [#45035](https://github.com/openai/codex/pull/45035)  直接在 Ubuntu 运行器上执行 DotSlash 发布 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45039](https://github.com/openai/codex/pull/45039)  对 Codex 软件包归档使用 gzip 压缩级别 6 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45051](https://github.com/openai/codex/pull/45051)  整合 Rust 发布产物的下载流程 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45089](https://github.com/openai/codex/pull/45089)  延后自动生成回顾摘要，并使摘要在 TUI 中的布局更紧凑 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45090](https://github.com/openai/codex/pull/45090)  在回顾摘要中保留对话上下文，并单独列出后续操作 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45094](https://github.com/openai/codex/pull/45094)  改为根据实际内容而非序列化封装估算历史记录的 Token 数 [@won-openai](https://github.com/won-openai)  
  - [#45108](https://github.com/openai/codex/pull/45108)  手动重命名线程后，取消尚未完成的标题生成任务 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45112](https://github.com/openai/codex/pull/45112)  在实时后台智能体的测试夹具中使用 blueberry [@anp-oai](https://github.com/anp-oai)  
  - [#45116](https://github.com/openai/codex/pull/45116)  防止多行报告备注被提前提交 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45124](https://github.com/openai/codex/pull/45124)  为异步用户消息添加功能开关 [@alishobeiri-oai](https://github.com/alishobeiri-oai)  
  - [#45135](https://github.com/openai/codex/pull/45135)  让 TUI 在收到换行符前即可预览流式文本 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45137](https://github.com/openai/codex/pull/45137)  从 TUI 编辑器中移除 Astra 闪烁动画 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45149](https://github.com/openai/codex/pull/45149)  在 musl 构建中使用 OpenSSL 3.6.4 [@zm-oai](https://github.com/zm-oai)  
  - [#45169](https://github.com/openai/codex/pull/45169)  将 Windows 沙盒设置和安装存储逻辑提取到库中 [@zm-oai](https://github.com/zm-oai)  
  - [#45176](https://github.com/openai/codex/pull/45176)  将 Windows MXC 沙盒接入命令执行流程 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45178](https://github.com/openai/codex/pull/45178)  将 Windows 沙盒清理拆分为准备和完成两个阶段 [@zm-oai](https://github.com/zm-oai)  
  - [#45180](https://github.com/openai/codex/pull/45180)  提取共享的网络配置和环境策略辅助函数 [@seanh-oai](https://github.com/seanh-oai)  
  - [#45182](https://github.com/openai/codex/pull/45182)  复制 SID 前验证 Windows 沙盒的访问令牌组 [@zm-oai](https://github.com/zm-oai)  
  - [#45185](https://github.com/openai/codex/pull/45185)  将直接工具调用的元数据绑定到相应调用的输出 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#45224](https://github.com/openai/codex/pull/45224)  设置沙盒前登记 Windows 桌面端的卸载归属信息 [@chess-oai](https://github.com/chess-oai)  
  - [#45248](https://github.com/openai/codex/pull/45248)  在请求元数据和工具钩子中使用已捕获的步骤设置 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#45255](https://github.com/openai/codex/pull/45255)  直接从指挥中心打开新会话 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45262](https://github.com/openai/codex/pull/45262)  将粘贴的内容插入当前历史搜索查询 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45271](https://github.com/openai/codex/pull/45271)  扩大 TUI 视口时保留终端回滚缓冲区的内容 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45276](https://github.com/openai/codex/pull/45276)  在智能体概览中支持创建工作树会话 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45312](https://github.com/openai/codex/pull/45312)  将 Windows 沙盒配置的准备逻辑提取为辅助函数 [@seanh-oai](https://github.com/seanh-oai)  
  - [#45345](https://github.com/openai/codex/pull/45345)  随 Rust 发行版发布可由用户主动选用的预配置 macOS 软件包 [@riley-oai](https://github.com/riley-oai)  
  - [#45399](https://github.com/openai/codex/pull/45399)  清除定时器或单元执行完毕时取消代码模式的定时任务 [@jif-oai](https://github.com/jif-oai)  
  - [#45409](https://github.com/openai/codex/pull/45409)  在 MCP 请求元数据中添加会话 ID 和来源窗口 ID [@jif-oai](https://github.com/jif-oai)  
  - [#45413](https://github.com/openai/codex/pull/45413)  重置父线程历史记录后，使 Guardian 审核会话失效 [@jif-oai](https://github.com/jif-oai)  
  - [#45417](https://github.com/openai/codex/pull/45417)  将 Guardian 对话记录的选择逻辑提取到 `guardian-context` [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45418](https://github.com/openai/codex/pull/45418)  将 Guardian 对话状态的记录逻辑提取到审核器 crate 中 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45420](https://github.com/openai/codex/pull/45420)  将 Guardian 采样器的执行逻辑提取到专用模块中 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45428](https://github.com/openai/codex/pull/45428)  避免克隆 MCP 服务器状态快照数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45439](https://github.com/openai/codex/pull/45439)  共享工具输出模式，并延迟构建 MCP 消息封装 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45440](https://github.com/openai/codex/pull/45440)  共享应用工具目录，同时避免保留未使用的快照 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45441](https://github.com/openai/codex/pull/45441)  在多次采样请求之间保留 Guardian 的父响应 ID [@jif-oai](https://github.com/jif-oai)  
  - [#45445](https://github.com/openai/codex/pull/45445)  将命令和插件的分析数据归入发起调用的模型 [@jwang-openai](https://github.com/jwang-openai)  
  - [#45454](https://github.com/openai/codex/pull/45454)  在未使用括号粘贴模式的连续粘贴输入中保留制表符 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45455](https://github.com/openai/codex/pull/45455)  重构 Windows 沙盒设置和服务辅助函数 [@zm-oai](https://github.com/zm-oai)  
  - [#45457](https://github.com/openai/codex/pull/45457)  修复 tmux 和 SSH 会话的剪贴板路由 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45459](https://github.com/openai/codex/pull/45459)  在目录中解析由企业管理的 MCP 注册项 [@nicksteele-oai](https://github.com/nicksteele-oai)  
  - [#45461](https://github.com/openai/codex/pull/45461)  按阶段和 I/O 错误类型标记运行记录压缩失败事件 [@jif-oai](https://github.com/jif-oai)  
  - [#45463](https://github.com/openai/codex/pull/45463)  允许为托管网络代理使用专用监听器 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45475](https://github.com/openai/codex/pull/45475)  修复 Unicode 字符转为小写后展开为多个字符时的模糊匹配评分 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45487](https://github.com/openai/codex/pull/45487)  取消会话时保持线程持久化资源的获取流程 [@jif-oai](https://github.com/jif-oai)  
  - [#45489](https://github.com/openai/codex/pull/45489)  在 Cargo 和 Bazel 锁文件中更新 `rustls` 和 AWS-LC 依赖项 [@zm-oai](https://github.com/zm-oai)  
  - [#45491](https://github.com/openai/codex/pull/45491)  移除 Guardian 中用于启动子智能体的底层连接逻辑 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45492](https://github.com/openai/codex/pull/45492)  将 Guardian V2 异步评分拆分为职责明确的模块 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45493](https://github.com/openai/codex/pull/45493)  将 Guardian 的截止时间取消辅助函数限制为 crate 内可见 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45495](https://github.com/openai/codex/pull/45495)  在配置要求中提供实际生效的登录方式 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#45496](https://github.com/openai/codex/pull/45496)  跟踪全局用户指令的加载过程 [@vkg-oai](https://github.com/vkg-oai)  
  - [#45499](https://github.com/openai/codex/pull/45499)  将本地 TUI 图像作为可移植附件发送到远程 App Server [@etraut-openai](https://github.com/etraut-openai)  
  - [#45501](https://github.com/openai/codex/pull/45501)  在 TUI 中将行内 TeX 数学表达式渲染为 Unicode [@etraut-openai](https://github.com/etraut-openai)  
  - [#45502](https://github.com/openai/codex/pull/45502)  添加托管线程生命周期，确保启动过程可安全取消 [@jif-oai](https://github.com/jif-oai)  
  - [#45503](https://github.com/openai/codex/pull/45503)  为 HTTP 客户端添加可撤销的网络策略原语 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#45504](https://github.com/openai/codex/pull/45504)  允许 ConPTY 输出在最后一个控制台客户端退出后关闭 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45505](https://github.com/openai/codex/pull/45505)  为统一执行功能添加生命周期跟踪 [@anp-oai](https://github.com/anp-oai)  
  - [#45506](https://github.com/openai/codex/pull/45506)  允许在后台持久化用于调整任务方向的用户输入 [@bryanashley](https://github.com/bryanashley)  
  - [#45509](https://github.com/openai/codex/pull/45509)  在选定搜索结果前共享 MCP 工具规范 [@owenlin0](https://github.com/owenlin0)  
  - [#45513](https://github.com/openai/codex/pull/45513)  允许在启动线程时设置 `daybreakEnabled` [@faizan-oai](https://github.com/faizan-oai)  
  - [#45515](https://github.com/openai/codex/pull/45515)  按事件类型筛选插件安装测试的分析数据 [@zm-oai](https://github.com/zm-oai)  
  - [#45516](https://github.com/openai/codex/pull/45516)  允许配置 Guardian 提示词模板 [@won-openai](https://github.com/won-openai)  
  - [#45517](https://github.com/openai/codex/pull/45517)  在提供方约束测试中使用专用模拟服务器 [@zm-oai](https://github.com/zm-oai)  
  - [#45518](https://github.com/openai/codex/pull/45518)  对于内联父线程，通过 ThreadManager 路由 Guardian 审核器 [@jif-oai](https://github.com/jif-oai)  
  - [#45519](https://github.com/openai/codex/pull/45519)  恢复线程时还原协作模式 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45520](https://github.com/openai/codex/pull/45520)  为 Windows 沙盒服务添加依赖项 [@zm-oai](https://github.com/zm-oai)  
  - [#45521](https://github.com/openai/codex/pull/45521)  将 Guardian 审核器的启动逻辑移入审核器池 [@jif-oai](https://github.com/jif-oai)  
  - [#45524](https://github.com/openai/codex/pull/45524)  在执行服务器中启用 MXC TTY 启动和托管网络 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45526](https://github.com/openai/codex/pull/45526)  直接从软件包目录准备 Python 运行时 wheel 包 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45528](https://github.com/openai/codex/pull/45528)  优先压缩较大的 Windows 发布产物 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45529](https://github.com/openai/codex/pull/45529)  在 App Server 读取账号信息时提供所选工作空间的路由信息 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#45533](https://github.com/openai/codex/pull/45533)  加固并共享 Windows 沙盒身份辅助函数 [@zm-oai](https://github.com/zm-oai)  
  - [#45534](https://github.com/openai/codex/pull/45534)  在 Linux 托管沙盒中遵循显式 Unix 套接字授权 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#45535](https://github.com/openai/codex/pull/45535)  按调用来源对工具分析事件进行分类 [@eddie-openai](https://github.com/eddie-openai)  
  - [#45537](https://github.com/openai/codex/pull/45537)  将 Guardian 审核器的生命周期管理移入扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#45542](https://github.com/openai/codex/pull/45542)  为 Windows 沙盒账号添加由服务管理的软件包注册功能 [@zm-oai](https://github.com/zm-oai)  
  - [#45543](https://github.com/openai/codex/pull/45543)  重构图像内容，使其使用共享的 `ImageReference` 类型 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#45544](https://github.com/openai/codex/pull/45544)  建议避免将完整的图像生成结果写入日志 [@Gan-Tu](https://github.com/Gan-Tu)  
  - [#45546](https://github.com/openai/codex/pull/45546)  将守护进程软件包移出独立 CLI 安装包 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45548](https://github.com/openai/codex/pull/45548)  在 Seatbelt 中遵循预先准备的 Unix 套接字权限 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#45549](https://github.com/openai/codex/pull/45549)  轮次终止时保留已流式输出的回答和计划 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45550](https://github.com/openai/codex/pull/45550)  允许用户主动启用在 Windows 沙盒中执行已注册软件包的功能 [@zm-oai](https://github.com/zm-oai)  
  - [#45554](https://github.com/openai/codex/pull/45554)  在 SDK CI 中使用共享的 Bazel 缓存准备流程 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#45556](https://github.com/openai/codex/pull/45556)  添加附件上传和解析 API，并将存储实例传入会话 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#45558](https://github.com/openai/codex/pull/45558)  缺少守护进程时，从完整的本地 CLI 软件包初始化安装 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45559](https://github.com/openai/codex/pull/45559)  服务重启后继续刷新 Windows 沙盒注册信息 [@zm-oai](https://github.com/zm-oai)  
  - [#45579](https://github.com/openai/codex/pull/45579)  将当前线程的附件复制到非临时派生线程 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai)  
  - [#45580](https://github.com/openai/codex/pull/45580)  支持通过 CLI 显式替换守护进程软件包 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45602](https://github.com/openai/codex/pull/45602)  修复限流和配额错误的重试分类 [@sdcoffey](https://github.com/sdcoffey)  
  - [#45612](https://github.com/openai/codex/pull/45612)  在 TUI 中渲染独立成行的数学公式 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45649](https://github.com/openai/codex/pull/45649)  在应用和 MCP 分析中支持对引导式提取进行分类 [@priyanshusingh-de](https://github.com/priyanshusingh-de)  
  - [#45669](https://github.com/openai/codex/pull/45669)  在智能体模块中集中管理子智能体配置 [@jif-oai](https://github.com/jif-oai)  
  - [#45670](https://github.com/openai/codex/pull/45670)  将 V2 智能体消息投递逻辑移入 `AgentControl` [@jif-oai](https://github.com/jif-oai)  
  - [#45672](https://github.com/openai/codex/pull/45672)  统一管理 Guardian 审核器的生命周期 [@jif-oai](https://github.com/jif-oai)  
  - [#45676](https://github.com/openai/codex/pull/45676)  将已启动智能体的中断规则移入 `AgentControl` [@jif-oai](https://github.com/jif-oai)  
  - [#45677](https://github.com/openai/codex/pull/45677)  将 Guardian 审核报告和拒绝统计移入扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#45679](https://github.com/openai/codex/pull/45679)  停用未使用的 Guardian 扩展原型 API [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45680](https://github.com/openai/codex/pull/45680)  限制 Guardian 评估解析逻辑和熔断器的可见范围 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45683](https://github.com/openai/codex/pull/45683)  在 `guardian-context` 中整合 Guardian 对话记录测试 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45684](https://github.com/openai/codex/pull/45684)  在 Guardian 审核会话中传递 `ReviewModel` [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45693](https://github.com/openai/codex/pull/45693)  将 Guardian 审批请求的路由逻辑移入审核器扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#45711](https://github.com/openai/codex/pull/45711)  为线程添加启动时的工具允许列表 [@jif-oai](https://github.com/jif-oai)  
  - [#45716](https://github.com/openai/codex/pull/45716)  在分析中对 MCP 身份验证和审批结果进行分类 [@priyanshusingh-de](https://github.com/priyanshusingh-de)  
  - [#45729](https://github.com/openai/codex/pull/45729)  将 Guardian 审核器配置移入扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#45730](https://github.com/openai/codex/pull/45730)  将执行器沙盒的选择与 Windows 沙盒级别分开 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45736](https://github.com/openai/codex/pull/45736)  通过 `/responses` 路由 Guardian 请求，并附上标识请求来源的请求头 [@jif-oai](https://github.com/jif-oai)  
  - [#45737](https://github.com/openai/codex/pull/45737)  将 Windows 沙盒实现与旧版设置模式分开 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45739](https://github.com/openai/codex/pull/45739)  为后端客户端添加具有明确类型的账号分析报告 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45740](https://github.com/openai/codex/pull/45740)  在 TUI 中添加账号分析数据的规范化处理 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45741](https://github.com/openai/codex/pull/45741)  为分析功能添加 Token 历史记录和额度格式化辅助函数 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45742](https://github.com/openai/codex/pull/45742)  为分析请求添加与账号绑定的身份验证 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45746](https://github.com/openai/codex/pull/45746)  明确要求发布成功后才执行 DotSlash 发布 [@chess-oai](https://github.com/chess-oai)  
  - [#45749](https://github.com/openai/codex/pull/45749)  提取可复用的 Bash 和 Zsh 启动脚本 [@jif-oai](https://github.com/jif-oai)  
  - [#45755](https://github.com/openai/codex/pull/45755)  让共享连接器遵循插件的规范禁用设置 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#45757](https://github.com/openai/codex/pull/45757)  将 Windows 沙盒的选择接入托管代理路由 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#45760](https://github.com/openai/codex/pull/45760)  禁用受数组排序错误影响的 V8 优化路径 [@kliu128](https://github.com/kliu128)  
  - [#45762](https://github.com/openai/codex/pull/45762)  根据服务端套餐信息加载分析报告，并检查账号身份 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45763](https://github.com/openai/codex/pull/45763)  为账号分析添加堆叠图表基础组件 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45764](https://github.com/openai/codex/pull/45764)  在 `/usage` 中添加账号分析面板 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45765](https://github.com/openai/codex/pull/45765)  在用量分析中添加用量排名靠前的对话 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45766](https://github.com/openai/codex/pull/45766)  在 TUI 分析中添加受开关控制的套餐用量历史记录 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45768](https://github.com/openai/codex/pull/45768)  为个人用户添加用量排名靠前的对话分析 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45769](https://github.com/openai/codex/pull/45769)  在分析面板中添加账号概览标签页 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45770](https://github.com/openai/codex/pull/45770)  改进分析图表的可读性和导航 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45772](https://github.com/openai/codex/pull/45772)  提供实验性的套餐历史分析，并改进导航 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#45779](https://github.com/openai/codex/pull/45779)  对通过 PID 管理的守护进程使用原生进程标识 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45780](https://github.com/openai/codex/pull/45780)  允许守护进程更新将锁定版本的软件包恢复到最新稳定版 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45781](https://github.com/openai/codex/pull/45781)  统一图像准备阶段断开连接时所生成快照中的项目符号 [@jgershen-oai](https://github.com/jgershen-oai)  
  - [#45782](https://github.com/openai/codex/pull/45782)  迁移检查点时保留 Guardian 授权依据 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45789](https://github.com/openai/codex/pull/45789)  迁移检查点时保留 Guardian 的审核依据 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45794](https://github.com/openai/codex/pull/45794)  在输入和工具输出中支持通过文件 ID 引用图像 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#45796](https://github.com/openai/codex/pull/45796)  在 Python SDK 中保留 `ImageUserInput` [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#45799](https://github.com/openai/codex/pull/45799)  完善 Windows 沙盒卸载后的清理 [@chess-oai](https://github.com/chess-oai)  
  - [#45805](https://github.com/openai/codex/pull/45805)  在工具调用事件和历史记录中保留 MCP App 的界面元数据 [@victor-openai](https://github.com/victor-openai)  
  - [#45806](https://github.com/openai/codex/pull/45806)  只允许根线程发出插件安装请求 [@rennie-openai](https://github.com/rennie-openai)  
  - [#45807](https://github.com/openai/codex/pull/45807)  在托管守护进程的恢复快照中记录已中断的轮次 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45809](https://github.com/openai/codex/pull/45809)  停用个性功能开关，并在文档中说明已弃用的设置 [@rhan-oai](https://github.com/rhan-oai)  
  - [#45811](https://github.com/openai/codex/pull/45811)  为 WSL 终端检测设置上限，并安全处理无法得出结论的探测结果 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45812](https://github.com/openai/codex/pull/45812)  为 Responses 请求添加工作空间路由支持 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#45813](https://github.com/openai/codex/pull/45813)  在 TUI 中跟踪 Windows 沙盒策略及各线程的执行器主机 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45817](https://github.com/openai/codex/pull/45817)  添加有资源上限的 Mermaid 文本渲染器 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45820](https://github.com/openai/codex/pull/45820)  托管守护进程重启后继续已中断的工作 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45821](https://github.com/openai/codex/pull/45821)  根据 App Server 状态在 TUI 中作出 Windows 沙盒相关决策 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45822](https://github.com/openai/codex/pull/45822)  在 HTTP 传输层支持按需启用响应体大小限制 [@sergio-oai](https://github.com/sergio-oai)  
  - [#45823](https://github.com/openai/codex/pull/45823)  发布所依赖的任务成功后执行 R2 发布 [@dkumar-oai](https://github.com/dkumar-oai)  
  - [#45825](https://github.com/openai/codex/pull/45825)  允许主动启用非致命错误处理，以便在时钟读取失败后继续运行 [@vivi](https://github.com/vivi)  
  - [#45830](https://github.com/openai/codex/pull/45830)  在 TUI 中使用 App Server 配置确定 Windows 沙盒状态 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45831](https://github.com/openai/codex/pull/45831)  允许在 TUI 中仅为当前会话选择模型和推理设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45837](https://github.com/openai/codex/pull/45837)  在受限 Linux 沙盒中隐藏 WSLg 重复的根目录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45845](https://github.com/openai/codex/pull/45845)  在 TUI 中编辑先前的提示词时回退当前线程 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45849](https://github.com/openai/codex/pull/45849)  在多次循环迭代之间保留等待 App Server 关闭信号的 future [@jgershen-oai](https://github.com/jgershen-oai)  
  - [#45852](https://github.com/openai/codex/pull/45852)  在权限摘要中保留执行器的路径约定 [@seanh-oai](https://github.com/seanh-oai)  
  - [#45854](https://github.com/openai/codex/pull/45854)  添加 `/daemon` 菜单，用于更新本地后台服务器 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45863](https://github.com/openai/codex/pull/45863)  在权限配置文件的工作空间根目录中保留执行器路径 URI [@seanh-oai](https://github.com/seanh-oai)  
  - [#45865](https://github.com/openai/codex/pull/45865)  拒绝在项目文档的备用文件名中包含路径 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45900](https://github.com/openai/codex/pull/45900)  添加隐藏的 HTTP/3 TCP 隧道命令 [@richardopenai](https://github.com/richardopenai)  
  - [#45915](https://github.com/openai/codex/pull/45915)  让 Guardian 模型策略可以透过代码模式包装器作用于底层调用 [@jif-oai](https://github.com/jif-oai)  
  - [#45928](https://github.com/openai/codex/pull/45928)  限制模型目录解码错误的输出，并对请求超时进行分类 [@jif-oai](https://github.com/jif-oai)  
  - [#45933](https://github.com/openai/codex/pull/45933)  复用 Guardian 审核器时避免重复查询模型目录 [@jif-oai](https://github.com/jif-oai)  
  - [#45956](https://github.com/openai/codex/pull/45956)  成功整合记忆后记录其存储大小 [@jif-oai](https://github.com/jif-oai)  
  - [#45957](https://github.com/openai/codex/pull/45957)  在配置和协议中集中处理 Guardian 策略解析 [@jif-oai](https://github.com/jif-oai)  
  - [#45960](https://github.com/openai/codex/pull/45960)  为记忆用量遥测数据标注记忆版本 [@jif-oai](https://github.com/jif-oai)  
  - [#45964](https://github.com/openai/codex/pull/45964)  在运行记录压缩指标中反映部分完成的情况 [@jif-oai](https://github.com/jif-oai)  
  - [#45966](https://github.com/openai/codex/pull/45966)  测量运行记录的读取和物化耗时 [@jif-oai](https://github.com/jif-oai)  
  - [#45978](https://github.com/openai/codex/pull/45978)  在智能体概览中隐藏任务后，将选中项移至相邻任务 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45980](https://github.com/openai/codex/pull/45980)  对只读对话回退使用历史摘要 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45981](https://github.com/openai/codex/pull/45981)  切换线程权限配置文件时保留会话配置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45982](https://github.com/openai/codex/pull/45982)  在 macOS 上为网络代理使用原生 DNS 解析 [@jdkula-openai](https://github.com/jdkula-openai)  
  - [#45983](https://github.com/openai/codex/pull/45983)  从智能体概览打开任务时显示加载提示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45984](https://github.com/openai/codex/pull/45984)  将 App Server 的 Unix 套接字与文件系统访问受限的命令隔离 [@etraut-openai](https://github.com/etraut-openai)  
  - [#45985](https://github.com/openai/codex/pull/45985)  将 Guardian 审核结果的元组替换为具名结构体 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#45987](https://github.com/openai/codex/pull/45987)  集中处理 Guardian 在审核前对操作的准备工作 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46002](https://github.com/openai/codex/pull/46002)  将按路由执行 HTTP 请求的逻辑提取到独立模块中 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#46004](https://github.com/openai/codex/pull/46004)  未指定控制器策略时保留附件的 Unix 套接字授权 [@open-matt](https://github.com/open-matt)  
  - [#46006](https://github.com/openai/codex/pull/46006)  时钟恢复后，若再次出现故障则重新报告 [@anp-oai](https://github.com/anp-oai)  
  - [#46008](https://github.com/openai/codex/pull/46008)  通过 App Server 处理内置权限选项 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46009](https://github.com/openai/codex/pull/46009)  集中处理压缩检查点的选择和验证 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46010](https://github.com/openai/codex/pull/46010)  启用应用工具结果元数据，并提供分析控制选项 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#46011](https://github.com/openai/codex/pull/46011)  创建 API 提供方时强制执行托管数据驻留要求 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#46013](https://github.com/openai/codex/pull/46013)  通过共享选择流程处理权限快捷操作 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46015](https://github.com/openai/codex/pull/46015)  允许调用方按环境禁用执行器技能 [@vkg-oai](https://github.com/vkg-oai)  
  - [#46019](https://github.com/openai/codex/pull/46019)  允许托管应用提供的 MCP 扩展项覆盖协议模式 [@teddywyly-oai](https://github.com/teddywyly-oai)  
  - [#46020](https://github.com/openai/codex/pull/46020)  添加实验性的运行记录压缩端点 [@jif-oai](https://github.com/jif-oai)  
  - [#46026](https://github.com/openai/codex/pull/46026)  在 `codex-prompts` 中集中处理模型消息的解析和渲染 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46027](https://github.com/openai/codex/pull/46027)  在文档中说明网络代理域名模式中 `?` 通配符的用法，并添加相应测试 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#46029](https://github.com/openai/codex/pull/46029)  允许在中断时运行浏览器应用的清理钩子 [@syuan-oai](https://github.com/syuan-oai)  
  - [#46031](https://github.com/openai/codex/pull/46031)  多次握手失败后仍保持 Noise 中继流运行 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#46032](https://github.com/openai/codex/pull/46032)  要求托管配置使用 macOS 强制偏好设置 [@joeflorencio-openai](https://github.com/joeflorencio-openai)  
  - [#46033](https://github.com/openai/codex/pull/46033)  更新 MCP 运行时时保留编排器的技能缓存 [@hlevy-openai](https://github.com/hlevy-openai)  
  - [#46035](https://github.com/openai/codex/pull/46035)  支持按应用配置对外提供的工具 [@ptiet-oai](https://github.com/ptiet-oai)  
  - [#46036](https://github.com/openai/codex/pull/46036)  保存审批审核器设置时保留配置错误的原因 [@darius-oai](https://github.com/darius-oai)  
  - [#46038](https://github.com/openai/codex/pull/46038)  测试 Windows 沙盒 bin 目录的 DACL 修改权限 [@zm-oai](https://github.com/zm-oai)  
  - [#46040](https://github.com/openai/codex/pull/46040)  检测到屏幕阅读器时默认关闭 TUI 动画 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46041](https://github.com/openai/codex/pull/46041)  在 Guardian 审批测试中更严格地处理请求 [@jgershen-oai](https://github.com/jgershen-oai)  
  - [#46042](https://github.com/openai/codex/pull/46042)  为 MCP 工具请求添加只读策略支持 [@rennie-openai](https://github.com/rennie-openai)  
  - [#46043](https://github.com/openai/codex/pull/46043)  设置 Windows 沙盒时修复已过期的沙盒账号密码 [@zm-oai](https://github.com/zm-oai)  
  - [#46044](https://github.com/openai/codex/pull/46044)  在压缩提示词中包含代码模式工具的元数据 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#46047](https://github.com/openai/codex/pull/46047)  按触发来源标记运行记录压缩指标 [@jif-oai](https://github.com/jif-oai)  
  - [#46051](https://github.com/openai/codex/pull/46051)  跟踪 WebSocket 续接模式以及发送完整输入的原因 [@vkg-oai](https://github.com/vkg-oai)  
  - [#46054](https://github.com/openai/codex/pull/46054)  在 TUI 中将 Mermaid 代码块渲染为图表 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46058](https://github.com/openai/codex/pull/46058)  将分析事件归入相应的实时语音会话 [@chrisdong-oai](https://github.com/chrisdong-oai)  
  - [#46063](https://github.com/openai/codex/pull/46063)  精简 Guardian 测试，并加强对请求结构的断言 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46064](https://github.com/openai/codex/pull/46064)  在共享策略和上下文的边界处整合 Guardian 测试 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46065](https://github.com/openai/codex/pull/46065)  通过附件存储处理已准备好的图像 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#46066](https://github.com/openai/codex/pull/46066)  将 MCP 用户交互保留在根线程上 [@rennie-openai](https://github.com/rennie-openai)  
  - [#46067](https://github.com/openai/codex/pull/46067)  从 TUI 完成时间戳中移除 `done` 前缀 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46069](https://github.com/openai/codex/pull/46069)  对行内代码和文件路径使用语法主题配色 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46070](https://github.com/openai/codex/pull/46070)  缩短技能描述时不再显示警告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46071](https://github.com/openai/codex/pull/46071)  为语音对话添加可配置的 F8 快捷键 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46072](https://github.com/openai/codex/pull/46072)  在上下文预算和 Guardian 审核中计入来自文件的图像 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#46073](https://github.com/openai/codex/pull/46073)  对跨多个结果块的代码模式输出预览设置总量上限 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46075](https://github.com/openai/codex/pull/46075)  启动子智能体时使用已捕获的步骤设置 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46077](https://github.com/openai/codex/pull/46077)  在指挥中心创建会话期间保持编辑器可响应 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46081](https://github.com/openai/codex/pull/46081)  将已生成完毕但为空的代码模式工具清单标记为完成 [@nf-openai](https://github.com/nf-openai)  
  - [#46088](https://github.com/openai/codex/pull/46088)  添加 `--no-daemon` 以绕过共享后台服务器 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46096](https://github.com/openai/codex/pull/46096)  为新建 Astra 任务的编辑器添加仅显示一次的星空效果 [@imac-oai](https://github.com/imac-oai)  
  - [#46104](https://github.com/openai/codex/pull/46104)  在智能体概览回归测试中暂停 TUI 事件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46107](https://github.com/openai/codex/pull/46107)  将 App Server 请求处理器的 future 装箱以减少栈使用量 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46108](https://github.com/openai/codex/pull/46108)  用运行时兼容性检查替代站点迁移状态 [@jiwon-oai](https://github.com/jiwon-oai)  
  - [#46112](https://github.com/openai/codex/pull/46112)  当前工作目录消失时保留文件系统沙盒策略上下文 [@anp-oai](https://github.com/anp-oai)  
  - [#46116](https://github.com/openai/codex/pull/46116)  让 TUI 中的网页和图像活动摘要更紧凑，描述更清晰 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46117](https://github.com/openai/codex/pull/46117)  允许用户主动启用后台服务器自动启动功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46122](https://github.com/openai/codex/pull/46122)  分别根据读取权限和写入权限路由沙盒中的文件系统操作 [@anp-oai](https://github.com/anp-oai)  
  - [#46123](https://github.com/openai/codex/pull/46123)  允许模型目录覆盖 V2 `spawn_agent` 的描述 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46125](https://github.com/openai/codex/pull/46125)  修复对私有 tmp 挂载点的守护进程套接字隔离检查 [@open-matt](https://github.com/open-matt)  
  - [#46126](https://github.com/openai/codex/pull/46126)  根据用户同意情况记录守护进程启动和更新的遥测数据 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46179](https://github.com/openai/codex/pull/46179)  在 Guardian 委派审核中包含发送方的用户消息 [@jif-oai](https://github.com/jif-oai)  
  - [#46230](https://github.com/openai/codex/pull/46230)  即使目录或快速模式不提供支持，也保留已配置的 Flex 层级 [@sdcoffey](https://github.com/sdcoffey)  
  - [#46237](https://github.com/openai/codex/pull/46237)  改进 Windows 沙盒的错误详情和注册表清理 [@chess-oai](https://github.com/chess-oai)  
  - [#46239](https://github.com/openai/codex/pull/46239)  自动设置 Windows 沙盒时优先使用预配服务 [@zm-oai](https://github.com/zm-oai)  
  - [#46241](https://github.com/openai/codex/pull/46241)  修复 Windows 沙盒对现有运行时子项的访问 [@chess-oai](https://github.com/chess-oai)  
  - [#46245](https://github.com/openai/codex/pull/46245)  以原子操作发布 Guardian 缓存的评分和覆盖范围 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46258](https://github.com/openai/codex/pull/46258)  在用户消息的显示历史中保留已上传图像的文件 ID [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#46264](https://github.com/openai/codex/pull/46264)  放宽 v2 `spawn_agent` 描述中的委派指导 [@surajs-oai](https://github.com/surajs-oai)  
  - [#46266](https://github.com/openai/codex/pull/46266)  扩展 Unicode 数学渲染，支持重音记号、数学符号和定界符 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46268](https://github.com/openai/codex/pull/46268)  添加与环境权限绑定的文件系统访问器 [@anp-oai](https://github.com/anp-oai)  
  - [#46271](https://github.com/openai/codex/pull/46271)  支持通过 Windows 沙盒配置选择 MXC [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#46278](https://github.com/openai/codex/pull/46278)  降低 R2 发布上传的并发量，并启用标准重试机制 [@anp-oai](https://github.com/anp-oai)  
  - [#46279](https://github.com/openai/codex/pull/46279)  在多个审批请求之间保留 Guardian 可复用的历史前缀 [@jif-oai](https://github.com/jif-oai)  
  - [#46281](https://github.com/openai/codex/pull/46281)  将 App Server 的工作空间发现接入模型请求路由 [@acrognale-oai](https://github.com/acrognale-oai)  
  - [#46288](https://github.com/openai/codex/pull/46288)  允许主动启用计时，在代码模式响应中报告额外开销所用的时间 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#46291](https://github.com/openai/codex/pull/46291)  禁用推理覆盖设置时，从请求中过滤掉已保存的覆盖值 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46292](https://github.com/openai/codex/pull/46292)  为同步 Guardian 审核保留所选的推理强度 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46293](https://github.com/openai/codex/pull/46293)  通过 `EnvironmentAccess` 发现和加载技能 [@anp-oai](https://github.com/anp-oai)  
  - [#46294](https://github.com/openai/codex/pull/46294)  将线程启动元数据与回放历史记录分开 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46297](https://github.com/openai/codex/pull/46297)  允许所有多智能体 V2 工具使用目录中的描述 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46300](https://github.com/openai/codex/pull/46300)  集中处理 OAuth 登录和刷新，并改进诊断信息的安全性 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#46302](https://github.com/openai/codex/pull/46302)  根据执行器的操作系统验证网络套接字策略 [@seanh-oai](https://github.com/seanh-oai)  
  - [#46303](https://github.com/openai/codex/pull/46303)  串行上传发布资源以避免触发次级速率限制 [@imac-oai](https://github.com/imac-oai)  
  - [#46305](https://github.com/openai/codex/pull/46305)  在 App Server 中查询活动轮次时避免克隆轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46306](https://github.com/openai/codex/pull/46306)  将生物安全策略错误保留为单独的不可重试错误类型 [@rennie-openai](https://github.com/rennie-openai)  
  - [#46309](https://github.com/openai/codex/pull/46309)  刷新显示元数据时保留插件缓存 [@vkg-oai](https://github.com/vkg-oai)  
  - [#46310](https://github.com/openai/codex/pull/46310)  将环境选择的变更推迟到下一轮生效 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46318](https://github.com/openai/codex/pull/46318)  为模型提供方网关添加 OAuth 凭据管理 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#46319](https://github.com/openai/codex/pull/46319)  在 exec 的 JSON 输出中保留网页搜索操作及结果 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46322](https://github.com/openai/codex/pull/46322)  在待生效环境的测试中设置 Windows 沙盒类型 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46323](https://github.com/openai/codex/pull/46323)  在轮次分析中记录活跃插件清单 [@marksteinbrick-oai](https://github.com/marksteinbrick-oai)  
  - [#46324](https://github.com/openai/codex/pull/46324)  扩展压缩回退机制，使其可使用当前模型 [@aibrahim-oai](https://github.com/aibrahim-oai)  
  - [#46328](https://github.com/openai/codex/pull/46328)  避免为不属于项目的目录持久化项目信任状态 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#46330](https://github.com/openai/codex/pull/46330)  将重试退避逻辑移入 `codex-async-utils` [@bolinfest](https://github.com/bolinfest)  
  - [#46331](https://github.com/openai/codex/pull/46331)  在组合环境网络策略后再对其进行验证 [@seanh-oai](https://github.com/seanh-oai)  
  - [#46332](https://github.com/openai/codex/pull/46332)  在 TUI 中降低对话回顾摘要的显示亮度 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46333](https://github.com/openai/codex/pull/46333)  在清理过程中处理已禁用的 Windows 沙盒账号 [@chess-oai](https://github.com/chess-oai)  
  - [#46334](https://github.com/openai/codex/pull/46334)  在路径、网络和沙盒配置之间共享平台标识 [@seanh-oai](https://github.com/seanh-oai)  
  - [#46335](https://github.com/openai/codex/pull/46335)  让 MCP 策略评估与轮次环境保持一致 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46482](https://github.com/openai/codex/pull/46482)  处理未知的错误分类，并支持配置网关 OAuth [@etraut-openai](https://github.com/etraut-openai)  
  - [#46486](https://github.com/openai/codex/pull/46486)  让 TUI 中对异步问题的回复与桌面端兼容 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46487](https://github.com/openai/codex/pull/46487)  即使中间出现推理或非零退出码，也保持 TUI 中探索活动的分组 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46488](https://github.com/openai/codex/pull/46488)  将分析测试拆分为职责明确的测试套件 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46490](https://github.com/openai/codex/pull/46490)  将网关 OAuth 与主要提供方的身份验证组合使用 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#46492](https://github.com/openai/codex/pull/46492)  统一 TUI 工具输出预览，并将其限制为三行 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46493](https://github.com/openai/codex/pull/46493)  允许在 MCP 启动期间使用 `/review` [@etraut-openai](https://github.com/etraut-openai)  
  - [#46494](https://github.com/openai/codex/pull/46494)  让远程工作空间根目录始终由服务器控制 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46495](https://github.com/openai/codex/pull/46495)  保留预配置 macOS CLI 的代码签名身份 [@riley-oai](https://github.com/riley-oai)  
  - [#46498](https://github.com/openai/codex/pull/46498)  允许工作树会话使用现有的本地守护进程 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46499](https://github.com/openai/codex/pull/46499)  在网络策略由环境管理时允许执行已获批准的提权操作 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46500](https://github.com/openai/codex/pull/46500)  在受限的 macOS Seatbelt 策略中阻止会修改状态的 fcntl 操作 [@nornagon-openai](https://github.com/nornagon-openai)  
  - [#46501](https://github.com/openai/codex/pull/46501)  在报告元数据中添加配置和功能诊断信息 [@pakrym-oai](https://github.com/pakrym-oai)  
  - [#46503](https://github.com/openai/codex/pull/46503)  在整个 TUI 中使用目录中的模型显示名称 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46504](https://github.com/openai/codex/pull/46504)  添加六款内置 TUI 主题，以及随主题调整的强调色 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46505](https://github.com/openai/codex/pull/46505)  允许多智能体 V2 工具使用目录中的参数模式 [@rhan-oai](https://github.com/rhan-oai)  
  - [#46506](https://github.com/openai/codex/pull/46506)  在 HTTP 和 WebSocket 传输之间共享 ChatGPT Cookie [@jif-oai](https://github.com/jif-oai)  
  - [#46507](https://github.com/openai/codex/pull/46507)  在本地运行 Windows 沙盒测试时采用独占执行方式 [@jif-oai](https://github.com/jif-oai)  
  - [#46508](https://github.com/openai/codex/pull/46508)  身份验证信息发生变化后，在轮次开始前刷新模型目录 [@jif-oai](https://github.com/jif-oai)  
  - [#46509](https://github.com/openai/codex/pull/46509)  投递决定前，先写出已完成的 Guardian 审核结果 [@jif-oai](https://github.com/jif-oai)  
  - [#46510](https://github.com/openai/codex/pull/46510)  仅恢复线程元数据时避免克隆活动轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46511](https://github.com/openai/codex/pull/46511)  恢复线程时避免克隆已排除的轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46512](https://github.com/openai/codex/pull/46512)  从实时上下文中捕获 Guardian 审核检查点 [@jif-oai](https://github.com/jif-oai)  
  - [#46513](https://github.com/openai/codex/pull/46513)  将 `AgentControl` 重命名为 `LocalAgentControl` [@jif-oai](https://github.com/jif-oai)  
  - [#46514](https://github.com/openai/codex/pull/46514)  在测试中将 Guardian 检查点回放到新会话中 [@jif-oai](https://github.com/jif-oai)  
  - [#46516](https://github.com/openai/codex/pull/46516)  在多智能体恢复测试中处理完成时序 [@jif-oai](https://github.com/jif-oai)  
  - [#46517](https://github.com/openai/codex/pull/46517)  提高 TUI 退出中断测试的稳定性 [@jif-oai](https://github.com/jif-oai)  
  - [#46518](https://github.com/openai/codex/pull/46518)  在 Guardian 网络审批测试中处理进程延迟启动的情况 [@jif-oai](https://github.com/jif-oai)  
  - [#46519](https://github.com/openai/codex/pull/46519)  在采样器和模型目录超时测试中使用暂停的时钟 [@jif-oai](https://github.com/jif-oai)  
  - [#46521](https://github.com/openai/codex/pull/46521)  在共享的进程组终止辅助函数中为 macOS 使用按成员终止的回退方式 [@jif-oai](https://github.com/jif-oai)  
  - [#46522](https://github.com/openai/codex/pull/46522)  默认允许 Guardian 复用父线程的压缩结果 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46523](https://github.com/openai/codex/pull/46523)  在 MXC 托管网络中将本地绑定默认设为 true [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#46524](https://github.com/openai/codex/pull/46524)  在打包的守护进程测试中，可执行文件繁忙时重试启动 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46527](https://github.com/openai/codex/pull/46527)  在发布工作流中锁定 WinGet 发布依赖项的版本 [@imac-oai](https://github.com/imac-oai)  
  - [#46528](https://github.com/openai/codex/pull/46528)  将执行器的插件度量值绑定到受信任的插件版本 [@papayo-oai](https://github.com/papayo-oai)  
  - [#46529](https://github.com/openai/codex/pull/46529)  启动共享守护进程时允许兼容的功能覆盖设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46530](https://github.com/openai/codex/pull/46530)  仅在模型明确支持时允许更新推理强度 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46531](https://github.com/openai/codex/pull/46531)  为记忆和标题工作进程保留请求级推理强度 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#46532](https://github.com/openai/codex/pull/46532)  从 Seatbelt 平台默认设置中移除 `com.apple.runningboard` [@nornagon-openai](https://github.com/nornagon-openai)  
  - [#46533](https://github.com/openai/codex/pull/46533)  默认对新 TUI 线程禁用推理摘要 [@celia-oai](https://github.com/celia-oai)  
  - [#46534](https://github.com/openai/codex/pull/46534)  添加对 `env_inherit` 的支持，以便在 `workspace_root_test` 中使用此设置 [@bolinfest](https://github.com/bolinfest)  
  - [#46535](https://github.com/openai/codex/pull/46535)  在 Linux 沙盒套接字检查中允许无关的命名空间挂载 [@pash-openai](https://github.com/pash-openai)  
  - [#46539](https://github.com/openai/codex/pull/46539)  为工具生命周期扩展添加命令启动回调 [@papayo-oai](https://github.com/papayo-oai)  
  - [#46540](https://github.com/openai/codex/pull/46540)  在 `CodexErr` 中集中管理重试决策和延迟 [@anp-oai](https://github.com/anp-oai)  
  - [#46541](https://github.com/openai/codex/pull/46541)  允许用户主动启用最终回复后的上下文压缩 [@hlevy-openai](https://github.com/hlevy-openai)  
  - [#46542](https://github.com/openai/codex/pull/46542)  添加经过身份验证的远程插件度量引用 [@papayo-oai](https://github.com/papayo-oai)  
  - [#46543](https://github.com/openai/codex/pull/46543)  为 `codex doctor` 添加有输出上限的文件系统路径诊断 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46544](https://github.com/openai/codex/pull/46544)  在插件详情中提供已声明的入门技能 [@victor-openai](https://github.com/victor-openai)  
  - [#46546](https://github.com/openai/codex/pull/46546)  向已初始化的线程注入条目时跳过技能发现 [@hlevy-openai](https://github.com/hlevy-openai)  
  - [#46547](https://github.com/openai/codex/pull/46547)  提供与后端无关的智能体控制接口约定 [@jif-oai](https://github.com/jif-oai)  
  - [#46548](https://github.com/openai/codex/pull/46548)  公布控制套接字的 WebSocket 消息大小上限 [@konsti-openai](https://github.com/konsti-openai)  
  - [#46551](https://github.com/openai/codex/pull/46551)  添加用于构建 Codex 软件包并进行冒烟测试的组合操作 [@anp-oai](https://github.com/anp-oai)  
  - [#46552](https://github.com/openai/codex/pull/46552)  将子智能体完成事件的路由逻辑移入智能体控制器 [@jif-oai](https://github.com/jif-oai)  
  - [#46553](https://github.com/openai/codex/pull/46553)  列出智能体时返回 `LiveAgent` 记录 [@jif-oai](https://github.com/jif-oai)  
  - [#46554](https://github.com/openai/codex/pull/46554)  始终为旧版 Windows 沙盒使用专用桌面 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#46555](https://github.com/openai/codex/pull/46555)  在连接刷新和恢复过程中跟踪执行器注册信息 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#46556](https://github.com/openai/codex/pull/46556)  让步骤设置与审批环境保持一致 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46557](https://github.com/openai/codex/pull/46557)  修复当前活动轮次的环境选择查询 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46558](https://github.com/openai/codex/pull/46558)  添加共享的插件目录发现 API [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#46559](https://github.com/openai/codex/pull/46559)  在 `LocalAgentControl` 中封装运行记录预算的核算逻辑 [@jif-oai](https://github.com/jif-oai)  
  - [#46560](https://github.com/openai/codex/pull/46560)  修复网络审批测试中环境配置过时的问题 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46561](https://github.com/openai/codex/pull/46561)  支持显式指定提供方模型目录的 URL [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#46562](https://github.com/openai/codex/pull/46562)  为登录和启动请求添加回退到系统代理的机制 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#46564](https://github.com/openai/codex/pull/46564)  重命名插件的 MCP 和应用扩展 API [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#46565](https://github.com/openai/codex/pull/46565)  在 TUI 活动分组中保留推理顺序 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46566](https://github.com/openai/codex/pull/46566)  当前线程不可用时允许使用恢复命令 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46567](https://github.com/openai/codex/pull/46567)  将列出插件目录与解析软件包的操作分开 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#46568](https://github.com/openai/codex/pull/46568)  使用已捕获的环境状态处理权限和守护进程恢复 [@sayan-oai](https://github.com/sayan-oai)  
  - [#46569](https://github.com/openai/codex/pull/46569)  为 exec 和 TUI 请求显式设置轮次触发来源 [@eddie-openai](https://github.com/eddie-openai)  
  - [#46570](https://github.com/openai/codex/pull/46570)  按身份验证模式标记获取远程模型信息的耗时 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#46571](https://github.com/openai/codex/pull/46571)  在临时工作目录中保留 macOS Seatbelt 排除项 [@nornagon-openai](https://github.com/nornagon-openai)  
  - [#46572](https://github.com/openai/codex/pull/46572)  在 MCP 扩展中添加轮次开始时发现云端插件的功能 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#46573](https://github.com/openai/codex/pull/46573)  添加使用 JSON 配置的独立网络代理可执行文件 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#46574](https://github.com/openai/codex/pull/46574)  在 TUI 收到异步问题时通知用户 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46575](https://github.com/openai/codex/pull/46575)  为沙盒内的后代进程保留 Windows 软件包标识 [@zm-oai](https://github.com/zm-oai)  
  - [#46577](https://github.com/openai/codex/pull/46577)  允许线程指令提供方与子智能体共享更新 [@vinh-gpt](https://github.com/vinh-gpt)  
  - [#46578](https://github.com/openai/codex/pull/46578)  修复独立网络代理的策略初始化 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46579](https://github.com/openai/codex/pull/46579)  启动时智能体指挥中心最多列出最近 10 个会话 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46580](https://github.com/openai/codex/pull/46580)  让 Guardian 审核始终使用实际应用的指令快照 [@jif-oai](https://github.com/jif-oai)  
  - [#46583](https://github.com/openai/codex/pull/46583)  在 macOS Seatbelt 配置文件中拒绝 XPC 服务查找 [@nornagon-openai](https://github.com/nornagon-openai)  
  - [#46659](https://github.com/openai/codex/pull/46659)  将本地子进程的启动逻辑移入 `codex-utils-pty` [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46660](https://github.com/openai/codex/pull/46660)  显式指定本地子进程的启动设置 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46661](https://github.com/openai/codex/pull/46661)  启动 macOS 文件系统辅助程序时避免使用 fork [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46673](https://github.com/openai/codex/pull/46673)  向预发布版和本地客户端也提供服务器版本提示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46680](https://github.com/openai/codex/pull/46680)  改进 TUI 的对比度、键盘提示和选择器布局 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46691](https://github.com/openai/codex/pull/46691)  统一 TUI 选择器的呈现方式，并修复换行边界问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46692](https://github.com/openai/codex/pull/46692)  统一 TUI 选择器样式，并改进紧凑布局 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46694](https://github.com/openai/codex/pull/46694)  统一 TUI 补全弹窗样式，并保留结果标识 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46695](https://github.com/openai/codex/pull/46695)  为 TUI 提示界面统一采用共享的选择器样式和布局 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46697](https://github.com/openai/codex/pull/46697)  统一 TUI 选择器样式，并改进紧凑的会话布局 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46708](https://github.com/openai/codex/pull/46708)  在 TUI 自动换行时保留逻辑上的原始文本及其样式 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46709](https://github.com/openai/codex/pull/46709)  以紧凑布局渲染活动，并保留对话记录的原始文本 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46710](https://github.com/openai/codex/pull/46710)  在持久化的 TUI 对话记录中恢复详细的工具信息 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46711](https://github.com/openai/codex/pull/46711)  让持久化的 TUI 活动分组和推理内容与实时输出一致 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46712](https://github.com/openai/codex/pull/46712)  记录器容量紧张时恢复已执行工具调用的元数据 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#46714](https://github.com/openai/codex/pull/46714)  在外部队列生命周期测试中跳过轮询延迟 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46715](https://github.com/openai/codex/pull/46715)  将 shell 快照凭据测试拆分为各有侧重的测试用例 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#46719](https://github.com/openai/codex/pull/46719)  将 TUI 对话记录浮层提取到独立模块 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46720](https://github.com/openai/codex/pull/46720)  在测量和渲染阶段之间缓存对话记录布局 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46721](https://github.com/openai/codex/pull/46721)  将对话记录的滚动位置锚定到条目，并限制视口渲染范围 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46722](https://github.com/openai/codex/pull/46722)  后续导航时取消对话记录中尚未执行的 Home 键跳转 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46731](https://github.com/openai/codex/pull/46731)  渲染动态工具活动，并保留 TUI 历史记录的顺序 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46732](https://github.com/openai/codex/pull/46732)  在对话记录查看器中添加选择和复制功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46733](https://github.com/openai/codex/pull/46733)  将交互式对话记录集成到使用备用屏幕的 TUI 中 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46734](https://github.com/openai/codex/pull/46734)  支持搜索对话记录，并可分别控制各项活动的详情显示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46739](https://github.com/openai/codex/pull/46739)  在 TUI 中支持紧凑浏览对话记录，以及在提示词之间导航 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46749](https://github.com/openai/codex/pull/46749)  提高 TUI 中对话记录与编辑器交互的稳定性 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46750](https://github.com/openai/codex/pull/46750)  保留启动时的草稿，并在会话就绪后提交 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46751](https://github.com/openai/codex/pull/46751)  在 TUI 中添加底部警告栏和专用警告查看器 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46752](https://github.com/openai/codex/pull/46752)  在新对话和入门引导中添加动态 Codex 标志 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46832](https://github.com/openai/codex/pull/46832)  为 TUI 视觉效果添加独立控制选项 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46835](https://github.com/openai/codex/pull/46835)  让语音界面遵循减少动态效果的设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46837](https://github.com/openai/codex/pull/46837)  改进智能体指挥中心的列表行和翻页导航 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46838](https://github.com/openai/codex/pull/46838)  改进智能体指挥中心的布局和元数据编辑功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#46839](https://github.com/openai/codex/pull/46839)  为智能体指挥中心添加按状态筛选的标签页 [@etraut-openai](https://github.com/etraut-openai)  
  - #46840 简化智能体指挥中心的提示和返回导航 [@etraut-openai](https://github.com/etraut-openai)  
  - #46844 为临时结构化线程选择只读权限 [@etraut-openai](https://github.com/etraut-openai)  
  - #46845 让 TUI 完成时间戳遵循系统的时钟格式偏好 [@etraut-openai](https://github.com/etraut-openai)  
  - #46849 将全屏对话记录的控制选项移至 TUI 配置 [@etraut-openai](https://github.com/etraut-openai)  
  - #46855 将默认终端探测超时时间从 100 毫秒增加到 250 毫秒 [@etraut-openai](https://github.com/etraut-openai)  
  - #46856 在终端 Mermaid 图表中支持体育场形节点 [@etraut-openai](https://github.com/etraut-openai)  
  - #46857 提取 TUI 共享的文本选择辅助函数 [@etraut-openai](https://github.com/etraut-openai)  
  - #46858 在全屏编辑器中添加鼠标选择和编辑功能 [@etraut-openai](https://github.com/etraut-openai)  
  - #46859 仅在入门引导中播放欢迎标志动画 [@etraut-openai](https://github.com/etraut-openai)  
  - #46861 移除 TUI 分析界面的快照 [@etraut-openai](https://github.com/etraut-openai)  
  - #46862 身份变更时刷新分析数据，并精简用量菜单 [@etraut-openai](https://github.com/etraut-openai)  
  - #46863 提高用量面板导航的稳定性，并添加键盘操作帮助 [@etraut-openai](https://github.com/etraut-openai)  
  - #46864 改进用量报告布局，并保留阅读位置 [@etraut-openai](https://github.com/etraut-openai)  
  - #46866 在 TUI 用量视图中启用鼠标导航 [@etraut-openai](https://github.com/etraut-openai)  
  - #46867 子智能体完成任务时保留已流式输出的回答 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46877 允许子智能体通过 MCP 引导式提取请求用户输入 [@rennie-openai](https://github.com/rennie-openai)  
  - #46879 按全屏对话记录配置统计 TUI 启动次数 [@etraut-openai](https://github.com/etraut-openai)  
  - #46880 在暂停或短时间内收到大量数据包时保留待播放的语音 [@etraut-openai](https://github.com/etraut-openai)  
  - #46882 简化智能体指挥中心的快捷操作和布局 [@etraut-openai](https://github.com/etraut-openai)  
  - #46883 添加 `/tui`，用于选择下次启动时的终端界面模式 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46884 支持直接单击对话记录中的链接，并为纯文本 URL 设置样式 [@etraut-openai](https://github.com/etraut-openai)  
  - #46895 支持右键复制对话记录和编辑器中的选中文本 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46897 让活动图表遵循终端实际生效的色彩级别 [@etraut-openai](https://github.com/etraut-openai)  
  - #46899 在流式输出结束后统一对话记录列表的间距 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46902 当前对话记录的末尾可见时隐藏“返回底部”按钮 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46905 在 `/status` 中标识本地后台服务器 [@etraut-openai](https://github.com/etraut-openai)  
  - #46910 打开设置选择器时保留对话记录的浏览位置 [@etraut-openai](https://github.com/etraut-openai)  
  - #46912 让 TUI 持续显示配额警告 [@fcoury-oai](https://github.com/fcoury-oai)  
  - #46917 对模型目录强制执行当前的提供方要求 [@alexsong-oai](https://github.com/alexsong-oai)  
  - #46922 修复实时 V3 在交接时核对并合并对话记录的问题 [@etraut-openai](https://github.com/etraut-openai)  
  - #46929 移除 `Error` 前缀，该前缀原本显示在 TUI 的 `config.toml` 加载错误中 [@etraut-openai](https://github.com/etraut-openai)  
  - #46931 在全屏编辑器中使用根据按键映射调整的共享提示 [@etraut-openai](https://github.com/etraut-openai)  
  - #46938 为 TUI 中的 Mermaid、数学公式和表格渲染分别添加开关 [@etraut-openai](https://github.com/etraut-openai)  
  - #46946 使用后台工具响应填充智能体概览 [@etraut-openai](https://github.com/etraut-openai)  
  - #46952 在原生用户验证请求中保留元数据 [@teddywyly-oai](https://github.com/teddywyly-oai)  
  - #46959 为智能体留言板添加共享扩展接口 [@jif-oai](https://github.com/jif-oai)  
  - #46962 避免在 `codex doctor` 错误信息中暴露配置值 [@jif-oai](https://github.com/jif-oai)  
  - #46966 为本地智能体留言板添加 SQLite 存储 [@jif-oai](https://github.com/jif-oai)  
  - #46978 实现本地智能体留言板的分页查询 [@jif-oai](https://github.com/jif-oai)  
  - #46979 按时间戳为频道帖子建立索引，以便查询最新消息 [@jif-oai](https://github.com/jif-oai)  
  - #46981 在 doctor 配置测试中将工作空间信任键转换为规范形式 [@jif-oai](https://github.com/jif-oai)  
  - #46985 为智能体留言板添加协作工具 [@jif-oai](https://github.com/jif-oai)  
  - #46989 扩大智能体留言板工具的集成测试覆盖范围 [@jif-oai](https://github.com/jif-oai)  
  - #46993 明确 Bazel 锁文件验证失败的原因 [@jif-oai](https://github.com/jif-oai)  
  - #46994 通过已捕获的发送请求路由智能体消息 [@jif-oai](https://github.com/jif-oai)  
  - #46999 使用 `ToolPolicy` 将工具限制与会话身份解耦 [@felixxia-oai](https://github.com/felixxia-oai)  
  - #47010 支持在不恢复已卸载运行时的情况下检查智能体 [@jif-oai](https://github.com/jif-oai)  
  - #47017 将智能体留言板接入持久化的多智能体运行时 [@jif-oai](https://github.com/jif-oai)  
  - #47026 为运行记录压缩元数据故障添加诊断信息 [@jif-oai](https://github.com/jif-oai)  
  - #47028 使留言板工具与多智能体命名空间保持一致 [@jif-oai](https://github.com/jif-oai)  
  - #47029 删除根线程时一并删除其持久化留言板 [@jif-oai](https://github.com/jif-oai)  
  - #47030 在 Guardian 审核中保留助手上下文的顺序 [@felixxia-oai](https://github.com/felixxia-oai)  
  - #47035 将扩展工具历史记录的物化推迟到首次访问时 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - #47036 使用 `Arc` 在代码模式单元之间共享已存储的 JSON 载荷 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - #47038 为用户代理和遥测缓存操作系统探测结果 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - #47039 工具执行后的钩子失败时保留已投递的消息 [@felixxia-oai](https://github.com/felixxia-oai)  
  - #47042 删除线程时恢复损坏的留言板存储 [@jif-oai](https://github.com/jif-oai)  
  - #47049 在本地智能体留言板句柄之间共享 SQLite 连接池 [@jif-oai](https://github.com/jif-oai)  
  - #47050 批量读取留言板订阅者数据，并合并为一个 SQLite 结果集 [@jif-oai](https://github.com/jif-oai)  
  - #47055 通过一次查询获取本地留言板的线程摘要 [@jif-oai](https://github.com/jif-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.156.0)  

-    2026-09-18  

<a name="section-309"></a>

###   ChatGPT iOS 版  1.2026.251   

<a name="新功能"></a>

<a name="section-310"></a>

### 新功能

  - 现在可以直接在文件选择器中创建文件夹。 
  - 新增对写作块的支持，可查看备选草稿并复制内容。 

<a name="改进与问题修复"></a>

<a name="section-311"></a>

### 改进与问题修复

  - 新建任务时，会沿用您上次为该项目选择的工作树模式和设置环境。 
  - 队列中较长的提示会以简短预览形式显示，轻点即可展开。 
  - 修复了重新打开任务后，队列中的提示消失或仍显示旧内容的问题。 
  - 设置完成后，工作树任务卡片现在可以正常打开。 
  - 恢复了仅包含工作树任务的项目中的新建任务按钮。 
  - 提高了连接短暂中断时语音通话的稳定性。 
  - 改进了 iPad 上项目、环境和 Git 控件的对齐方式。 
  - 修复了启动新任务时思考计时器重置的问题。 

-    2026-09-18  

<a name="section-312"></a>

###   Codex CLI 0.155.1   

````
$ npm install -g @openai/codex@0.155.1
````

查看详情  

<a name="问题修复"></a>

<a name="section-313"></a>

## 问题修复

  - 新建的本地 TUI 会话现在默认关闭推理摘要，避免不支持推理摘要的提供商因此拒绝请求。显式指定的推理摘要设置仍然有效。([#46467](https://github.com/openai/codex/pull/46467) ) 

<a name="更新日志"></a>

<a name="section-314"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.155.1](https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.155.1) 

  - [#46467](https://github.com/openai/codex/pull/46467)  将 TUI 推理摘要的默认值恢复为 none ([@celia-oai](https://github.com/celia-oai) ) 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.155.1)  

-    2026-09-17  

<a name="section-315"></a>

###   Codex App  26.915   

<a name="性能改进与问题修复"></a>

<a name="section-316"></a>

### 性能改进与问题修复

  - 修复了 WSL 终端在错误的 Linux 发行版或项目文件夹中启动的问题。 
  - 修复了添加 WSL 项目文件夹时出现的问题，包括添加映射驱动器上的文件夹时遇到的问题。 
  - 更新了登录界面，现在仅显示您所在组织的策略允许的登录方式。 

-    2026-09-17  

<a name="section-317"></a>

###   Codex CLI 0.155.0   

````
$ npm install -g @openai/codex@0.155.0
````

查看详情  

<a name="新功能"></a>

<a name="section-318"></a>

## 新功能

  - 在支持此功能的构建版本中，实验性 `/voice` 语音对话提供实时转写和麦克风控制，可通过 `/experimental` 启用。（[#43581](https://github.com/openai/codex/pull/43581) 、[#43651](https://github.com/openai/codex/pull/43651) 、[#44331](https://github.com/openai/codex/pull/44331) ） 
  - TUI 现在会在状态行实时显示推理摘要，并在每轮成功结束后显示完成时间。（[#43558](https://github.com/openai/codex/pull/43558) 、[#43921](https://github.com/openai/codex/pull/43921) ） 
  - 现在可以在智能体概览中隐藏、归档和删除任务。还可以查看工作树的所有者信息，并在确认后删除没有未提交更改的托管工作树。（[#43942](https://github.com/openai/codex/pull/43942) 、[#44424](https://github.com/openai/codex/pull/44424) 、[#44433](https://github.com/openai/codex/pull/44433) ） 
  - 在支持此功能的 Mac 上，本地 TUI 会话现在可使用 Touch ID 验证 MCP 请求。（[#43624](https://github.com/openai/codex/pull/43624) 、[#43712](https://github.com/openai/codex/pull/43712) 、[#43715](https://github.com/openai/codex/pull/43715) ） 
  - 现在可以配置守护进程的更新计划，也可以通过 `codex app-server daemon update` 手动更新。守护进程重启后，可恢复已保存的线程和进行中的目标。（[#43542](https://github.com/openai/codex/pull/43542) 、[#43562](https://github.com/openai/codex/pull/43562) 、[#44314](https://github.com/openai/codex/pull/44314) ） 
  - Amazon Bedrock 现在可以通过配置的命令获取 AWS 凭据，并支持缓存凭据、按到期时间刷新凭据以及在身份验证失败后恢复。（[#44028](https://github.com/openai/codex/pull/44028) ） 

<a name="错误修复"></a>

<a name="section-319"></a>

## 错误修复

  - 即使在轮次开始前压缩失败，已接受的提示词也会保存。（[#44487](https://github.com/openai/codex/pull/44487) ） 
  - 修复了 TUI 遗漏 tmux 窗口大小变更、对话记录的可视区域未正确恢复，以及切换线程后仍显示旧记录的问题。（[#43603](https://github.com/openai/codex/pull/43603) 、[#43889](https://github.com/openai/codex/pull/43889) 、[#43994](https://github.com/openai/codex/pull/43994) ） 
  - MCP 服务器现在能准确报告 OAuth 凭据已过期，并在令牌刷新失败时提供重新连接指引。（[#43947](https://github.com/openai/codex/pull/43947) 、[#44359](https://github.com/openai/codex/pull/44359) ） 
  - 自动审批审查现在能更可靠地保留完整的操作和授权依据，遇到暂时性故障时会重试，并能区分审查本身失败和审查发现操作不安全这两种情况。（[#44482](https://github.com/openai/codex/pull/44482) 、[#44569](https://github.com/openai/codex/pull/44569) 、[#44570](https://github.com/openai/codex/pull/44570) ） 
  - 切换账户后，属于先前身份的远程控制会话、缓存的 WebSocket 状态和模型目录都会失效。（[#43906](https://github.com/openai/codex/pull/43906) 、[#44341](https://github.com/openai/codex/pull/44341) 、[#44489](https://github.com/openai/codex/pull/44489) ） 
  - 阻止了通过 Windows 进程逃逸受限 WSL 沙盒的行为，并加强了对使用凭据代理的 shell 快照的保护，以防凭据泄露。（[#44286](https://github.com/openai/codex/pull/44286) 、[#43909](https://github.com/openai/codex/pull/43909) 、[#44040](https://github.com/openai/codex/pull/44040) ） 

<a name="维护"></a>

<a name="section-320"></a>

## 维护

  - Python SDK 和运行时现在配合 CLI 稳定版发布，使用与 CLI 一致的版本号，并在发布 SDK 前验证运行时资源。（[#44067](https://github.com/openai/codex/pull/44067) ） 

<a name="更新日志"></a>

<a name="section-321"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.154.0...rust-v0.155.0](https://github.com/openai/codex/compare/rust-v0.154.0...rust-v0.155.0) 

  - [#43521](https://github.com/openai/codex/pull/43521)  更新守护进程时保留独立发行版的版本锁定设置 [@copyberry](https://github.com/copyberry)  
  - [#43524](https://github.com/openai/codex/pull/43524)  限制 MCP 用户验证的范围，并添加仅在对应工作空间内有效的身份 [@copyberry](https://github.com/copyberry)  
  - [#43527](https://github.com/openai/codex/pull/43527)  计算 Guardian 评分滞后时，排除审批请求自身的代码模式包装层 [@copyberry](https://github.com/copyberry)  
  - [#43529](https://github.com/openai/codex/pull/43529)  确保托管守护进程启动时运行独立更新程序 [@copyberry](https://github.com/copyberry)  
  - [#43533](https://github.com/openai/codex/pull/43533)  修复 Bazel musl 构建使用的 jemalloc 工具和编译器标志 [@copyberry](https://github.com/copyberry)  
  - [#43534](https://github.com/openai/codex/pull/43534)  保留 Guardian 上下文章节，并复用计划操作的渲染逻辑 [@copyberry](https://github.com/copyberry)  
  - [#43538](https://github.com/openai/codex/pull/43538)  将 Guardian 权限上下文移入共享章节注册表 [@copyberry](https://github.com/copyberry)  
  - [#43540](https://github.com/openai/codex/pull/43540)  在轮次截止点派生线程时保留多智能体版本 [@copyberry](https://github.com/copyberry)  
  - [#43542](https://github.com/openai/codex/pull/43542)  支持配置 app-server 守护进程的自动更新 [@copyberry](https://github.com/copyberry)  
  - [#43545](https://github.com/openai/codex/pull/43545)  无需加载完整模型上下文即可保留派生线程的运行时版本 [@copyberry](https://github.com/copyberry)  
  - [#43547](https://github.com/openai/codex/pull/43547)  添加用户验证提供方的抽象接口和 RPC 适配器 [@copyberry](https://github.com/copyberry)  
  - [#43552](https://github.com/openai/codex/pull/43552)  在 PID 文件中记录已启动的 app-server 可执行文件的标识信息 [@copyberry](https://github.com/copyberry)  
  - [#43558](https://github.com/openai/codex/pull/43558)  在 TUI 中显示成功轮次的完成时间 [@copyberry](https://github.com/copyberry)  
  - [#43562](https://github.com/openai/codex/pull/43562)  添加用于显式更新 app-server 守护进程的命令 [@copyberry](https://github.com/copyberry)  
  - [#43568](https://github.com/openai/codex/pull/43568)  将 app-server 用户验证 RPC 接入原生验证提供方 [@copyberry](https://github.com/copyberry)  
  - [#43570](https://github.com/openai/codex/pull/43570)  通过线程管理器管理同步 Guardian 审查器 [@copyberry](https://github.com/copyberry)  
  - [#43572](https://github.com/openai/codex/pull/43572)  支持配置托管 app-server 的关闭宽限期 [@copyberry](https://github.com/copyberry)  
  - [#43576](https://github.com/openai/codex/pull/43576)  在 TUI 中将相邻的计算机操作分组 [@copyberry](https://github.com/copyberry)  
  - [#43581](https://github.com/openai/codex/pull/43581)  在 TUI 中添加基于 WebRTC 的实时语音对话 [@copyberry](https://github.com/copyberry)  
  - [#43584](https://github.com/openai/codex/pull/43584)  移除 TUI 中对已废弃对话记录字段的赋值 [@copyberry](https://github.com/copyberry)  
  - [#43595](https://github.com/openai/codex/pull/43595)  在 guardian-context 中集中管理有大小限制的 Guardian 审查依据 [@copyberry](https://github.com/copyberry)  
  - [#43597](https://github.com/openai/codex/pull/43597)  将可信工具元数据移入共享 Guardian 上下文 [@copyberry](https://github.com/copyberry)  
  - [#43599](https://github.com/openai/codex/pull/43599)  将可信技能依据移入 Guardian 上下文注册表 [@copyberry](https://github.com/copyberry)  
  - [#43601](https://github.com/openai/codex/pull/43601)  将 Guardian 图像选择逻辑移入共享上下文章节 [@copyberry](https://github.com/copyberry)  
  - [#43602](https://github.com/openai/codex/pull/43602)  将 Guardian 的 REPL 依据渲染逻辑移入共享上下文注册表 [@copyberry](https://github.com/copyberry)  
  - [#43603](https://github.com/openai/codex/pull/43603)  在 TUI 中补处理遗漏的 tmux 窗口大小变更通知 [@copyberry](https://github.com/copyberry)  
  - [#43604](https://github.com/openai/codex/pull/43604)  从随附的模型目录中排除基础指令 [@copyberry](https://github.com/copyberry)  
  - [#43619](https://github.com/openai/codex/pull/43619)  添加用于稳定比较 TUI 和 app-server 版本的辅助函数 [@copyberry](https://github.com/copyberry)  
  - [#43621](https://github.com/openai/codex/pull/43621)  在线程遥测数据中添加工作树分类 [@copyberry](https://github.com/copyberry)  
  - [#43622](https://github.com/openai/codex/pull/43622)  当连接的 Codex 服务版本低于 CLI 版本时发出警告 [@copyberry](https://github.com/copyberry)  
  - [#43624](https://github.com/openai/codex/pull/43624)  添加使用安全隔区签名的 macOS 用户验证 [@copyberry](https://github.com/copyberry)  
  - [#43645](https://github.com/openai/codex/pull/43645)  扩大 TUI 实时语音对话的回归测试覆盖范围 [@copyberry](https://github.com/copyberry)  
  - [#43651](https://github.com/openai/codex/pull/43651)  添加语音静音快捷键和录音活动指示器 [@copyberry](https://github.com/copyberry)  
  - [#43656](https://github.com/openai/codex/pull/43656)  为实时语音转写添加翻牌动画 [@copyberry](https://github.com/copyberry)  
  - [#43676](https://github.com/openai/codex/pull/43676)  设置口述提示词的显示样式，并在语音转写中为工作空间文件添加链接 [@copyberry](https://github.com/copyberry)  
  - [#43683](https://github.com/openai/codex/pull/43683)  将语音控件移到编辑器的专用工具栏 [@copyberry](https://github.com/copyberry)  
  - [#43690](https://github.com/openai/codex/pull/43690)  支持在 TUI 中配置语音静音快捷键 [@copyberry](https://github.com/copyberry)  
  - [#43695](https://github.com/openai/codex/pull/43695)  使实时语音电平表在重绘时保持稳定采样 [@copyberry](https://github.com/copyberry)  
  - [#43698](https://github.com/openai/codex/pull/43698)  支持在 TUI 中配置有关 app-server 版本过旧的提示 [@copyberry](https://github.com/copyberry)  
  - [#43699](https://github.com/openai/codex/pull/43699)  滚动语音转写文本时保留翻牌动画状态 [@copyberry](https://github.com/copyberry)  
  - [#43702](https://github.com/openai/codex/pull/43702)  添加 TUI 用户验证提示组件 [@copyberry](https://github.com/copyberry)  
  - [#43704](https://github.com/openai/codex/pull/43704)  在语音音频输出端禁用时钟同步 [@copyberry](https://github.com/copyberry)  
  - [#43708](https://github.com/openai/codex/pull/43708)  在 TUI 中添加用户验证请求跟踪 [@copyberry](https://github.com/copyberry)  
  - [#43712](https://github.com/openai/codex/pull/43712)  在 TUI 中启用 MCP 用户验证 [@copyberry](https://github.com/copyberry)  
  - [#43715](https://github.com/openai/codex/pull/43715)  在支持的设备上为随附的 TUI 启用用户验证 [@copyberry](https://github.com/copyberry)  
  - [#43790](https://github.com/openai/codex/pull/43790)  将 app-server 的存储指标限定在会话目录内 [@copyberry](https://github.com/copyberry)  
  - [#43795](https://github.com/openai/codex/pull/43795)  在配置覆盖生效期间固定请求的推理强度 [@copyberry](https://github.com/copyberry)  
  - [#43796](https://github.com/openai/codex/pull/43796)  在压缩期间保留推理强度，并在压缩成功后将其重置 [@copyberry](https://github.com/copyberry)  
  - [#43797](https://github.com/openai/codex/pull/43797)  支持配置记忆版本，并为各版本提供隔离存储 [@copyberry](https://github.com/copyberry)  
  - [#43798](https://github.com/openai/codex/pull/43798)  批量移除非用户历史记录，以保留 Guardian 对话记录的增量内容 [@copyberry](https://github.com/copyberry)  
  - [#43799](https://github.com/openai/codex/pull/43799)  在记忆 v2 提取过程中优先采用来自用户的依据 [@copyberry](https://github.com/copyberry)  
  - [#43800](https://github.com/openai/codex/pull/43800)  为记忆 v2 添加仅提取摘要的模式 [@copyberry](https://github.com/copyberry)  
  - [#43805](https://github.com/openai/codex/pull/43805)  集中管理 Guardian 上下文的组装逻辑 [@copyberry](https://github.com/copyberry)  
  - [#43806](https://github.com/openai/codex/pull/43806)  在上下文配置中集中管理 Guardian 对话记录策略 [@copyberry](https://github.com/copyberry)  
  - [#43808](https://github.com/openai/codex/pull/43808)  将 v2 提取时的分块逻辑移入记忆写入器 [@copyberry](https://github.com/copyberry)  
  - [#43813](https://github.com/openai/codex/pull/43813)  添加记忆 v2 专用的整合和读取提示词 [@copyberry](https://github.com/copyberry)  
  - [#43827](https://github.com/openai/codex/pull/43827)  支持同时写入两个记忆版本，并报告 v2 的就绪状态 [@copyberry](https://github.com/copyberry)  
  - [#43842](https://github.com/openai/codex/pull/43842)  在 Guardian 派生测试中等待父线程空闲后再回滚 [@copyberry](https://github.com/copyberry)  
  - [#43844](https://github.com/openai/codex/pull/43844)  添加分阶段的企业 OIDC 登录和协调登出机制 [@copyberry](https://github.com/copyberry)  
  - [#43846](https://github.com/openai/codex/pull/43846)  在 `/copy` 选择器中包含已完成的进度说明 [@copyberry](https://github.com/copyberry)  
  - [#43848](https://github.com/openai/codex/pull/43848)  恢复线程时保留运行时的工作空间根目录 [@copyberry](https://github.com/copyberry)  
  - [#43853](https://github.com/openai/codex/pull/43853)  为 MXC 执行请求添加标准权限转换逻辑 [@copyberry](https://github.com/copyberry)  
  - [#43870](https://github.com/openai/codex/pull/43870)  在客户端清理时关闭 MCP 标准错误流读取器 [@copyberry](https://github.com/copyberry)  
  - [#43873](https://github.com/openai/codex/pull/43873)  在代码模式下先处理未定义值，再进行 JSON 序列化 [@copyberry](https://github.com/copyberry)  
  - [#43876](https://github.com/openai/codex/pull/43876)  让 Unix 钩子命令脱离控制终端 [@copyberry](https://github.com/copyberry)  
  - [#43884](https://github.com/openai/codex/pull/43884)  在清理时关闭活动的网络代理连接 [@copyberry](https://github.com/copyberry)  
  - [#43889](https://github.com/openai/codex/pull/43889)  修复对话记录查看器的状态恢复和半页滚动 [@copyberry](https://github.com/copyberry)  
  - [#43894](https://github.com/openai/codex/pull/43894)  在代码模式的工具调度跟踪记录中保留线程标识 [@copyberry](https://github.com/copyberry)  
  - [#43895](https://github.com/openai/codex/pull/43895)  在 ChatGPT HTTP 客户端中保留 `__oailb` 路由 Cookie [@copyberry](https://github.com/copyberry)  
  - [#43897](https://github.com/openai/codex/pull/43897)  缓存模型目录时一并保存提供方和认证身份信息 [@copyberry](https://github.com/copyberry)  
  - [#43900](https://github.com/openai/codex/pull/43900)  将应用工具的刷新结果同步到现有线程 [@copyberry](https://github.com/copyberry)  
  - [#43903](https://github.com/openai/codex/pull/43903)  将 Windows 拒绝读取规则的通配符扫描规划逻辑提取到协议层 [@copyberry](https://github.com/copyberry)  
  - [#43906](https://github.com/openai/codex/pull/43906)  按当前提供方和认证身份限定模型目录缓存的范围 [@copyberry](https://github.com/copyberry)  
  - [#43907](https://github.com/openai/codex/pull/43907)  在过滤和回放过程中保留 shell 快照中完整的导出内容 [@copyberry](https://github.com/copyberry)  
  - [#43909](https://github.com/openai/codex/pull/43909)  在启用凭据代理时保护 shell 快照 [@copyberry](https://github.com/copyberry)  
  - [#43912](https://github.com/openai/codex/pull/43912)  让 Guardian 审查器继续使用基于摘要的压缩 [@copyberry](https://github.com/copyberry)  
  - [#43913](https://github.com/openai/codex/pull/43913)  为项目指令和文件系统沙盒操作添加跟踪 [@copyberry](https://github.com/copyberry)  
  - [#43915](https://github.com/openai/codex/pull/43915)  移除代码仓库的开发容器配置 [@copyberry](https://github.com/copyberry)  
  - [#43918](https://github.com/openai/codex/pull/43918)  通过 `CodexThread` 提供队列中的事件数量 [@copyberry](https://github.com/copyberry)  
  - [#43921](https://github.com/openai/codex/pull/43921)  在 TUI 状态行中流式显示推理摘要 [@copyberry](https://github.com/copyberry)  
  - [#43925](https://github.com/openai/codex/pull/43925)  支持取消原生用户验证 RPC [@copyberry](https://github.com/copyberry)  
  - [#43927](https://github.com/openai/codex/pull/43927)  将状态数据库中的线程产物重命名为附件 [@copyberry](https://github.com/copyberry)  
  - [#43930](https://github.com/openai/codex/pull/43930)  避免因无关的代理端口变更而配置 Windows 沙盒 [@copyberry](https://github.com/copyberry)  
  - [#43934](https://github.com/openai/codex/pull/43934)  在 TUI 中跟踪语音会话生命周期指标 [@copyberry](https://github.com/copyberry)  
  - [#43936](https://github.com/openai/codex/pull/43936)  提高子智能体和统一执行测试夹具的稳定性 [@copyberry](https://github.com/copyberry)  
  - [#43937](https://github.com/openai/codex/pull/43937)  为 TUI 启动指标添加终端和多路复用器类别标签 [@copyberry](https://github.com/copyberry)  
  - [#43939](https://github.com/openai/codex/pull/43939)  添加用于处理执行器上下文中文件系统权限的辅助函数 [@copyberry](https://github.com/copyberry)  
  - [#43942](https://github.com/openai/codex/pull/43942)  显示工作树所有者信息，并支持确认后删除工作树 [@copyberry](https://github.com/copyberry)  
  - [#43943](https://github.com/openai/codex/pull/43943)  根据主机关闭期间的准入状态决定是否接受新轮次 [@copyberry](https://github.com/copyberry)  
  - [#43947](https://github.com/openai/codex/pull/43947)  在过期的 OAuth 令牌无法刷新时提示需要重新连接 MCP [@copyberry](https://github.com/copyberry)  
  - [#43948](https://github.com/openai/codex/pull/43948)  在 doctor 中显示已配置的 app-server 更新程序设置 [@copyberry](https://github.com/copyberry)  
  - [#43949](https://github.com/openai/codex/pull/43949)  在状态运行时中支持以事务方式修改线程附件 [@copyberry](https://github.com/copyberry)  
  - [#43950](https://github.com/openai/codex/pull/43950)  让 app-server 线程 RPC 保持活动状态，直到委派的工作完成 [@copyberry](https://github.com/copyberry)  
  - [#43953](https://github.com/openai/codex/pull/43953)  在图像生成分析数据中保留每张图像的生成 ID [@copyberry](https://github.com/copyberry)  
  - [#43954](https://github.com/openai/codex/pull/43954)  缓存受保护的 shell 快照，并加强快照采集后的清理 [@copyberry](https://github.com/copyberry)  
  - [#43956](https://github.com/openai/codex/pull/43956)  将 TUI 线程能力测试的栈大小增至 12 MiB [@copyberry](https://github.com/copyberry)  
  - [#43959](https://github.com/openai/codex/pull/43959)  在平滑关闭期间限制 app-server 接受新任务 [@copyberry](https://github.com/copyberry)  
  - [#43961](https://github.com/openai/codex/pull/43961)  在协议错误消息中使用弯撇号 [@copyberry](https://github.com/copyberry)  
  - [#43966](https://github.com/openai/codex/pull/43966)  在旧版历史记录测试中，为恢复操作的 Future 在堆上分配内存 [@copyberry](https://github.com/copyberry)  
  - [#43983](https://github.com/openai/codex/pull/43983)  在 macOS 发行版中打包已签名的语音资源 [@copyberry](https://github.com/copyberry)  
  - [#43994](https://github.com/openai/codex/pull/43994)  切换线程时清除过时的对话记录 [@copyberry](https://github.com/copyberry)  
  - [#44002](https://github.com/openai/codex/pull/44002)  封装已执行工具调用的元数据记录逻辑 [@copyberry](https://github.com/copyberry)  
  - [#44025](https://github.com/openai/codex/pull/44025)  在构建支持语音的 macOS 发行版之前刷新工作空间锁文件 [@copyberry](https://github.com/copyberry)  
  - [#44027](https://github.com/openai/codex/pull/44027)  在智能体概览的后台任务中支持图像附件 [@copyberry](https://github.com/copyberry)  
  - [#44028](https://github.com/openai/codex/pull/44028)  为 Amazon Bedrock 添加 AWS 凭据导出命令 [@copyberry](https://github.com/copyberry)  
  - [#44032](https://github.com/openai/codex/pull/44032)  根据代码仓库中的 app-server 模式定义生成 Python SDK 类型 [@copyberry](https://github.com/copyberry)  
  - [#44038](https://github.com/openai/codex/pull/44038)  在凭据代理和 shell 快照中处理复制的凭据 [@copyberry](https://github.com/copyberry)  
  - [#44040](https://github.com/openai/codex/pull/44040)  加强 shell 快照及其回放过程中的凭据保护 [@copyberry](https://github.com/copyberry)  
  - [#44043](https://github.com/openai/codex/pull/44043)  在线程派生 API 中统一使用 `StartThreadOptions` [@copyberry](https://github.com/copyberry)  
  - [#44049](https://github.com/openai/codex/pull/44049)  提取凭据代理的环境和注册表辅助函数 [@copyberry](https://github.com/copyberry)  
  - [#44053](https://github.com/openai/codex/pull/44053)  使用构建出的 CLI 和已安装的运行时测试 Python SDK [@copyberry](https://github.com/copyberry)  
  - [#44055](https://github.com/openai/codex/pull/44055)  仅在运行时可用时发布 Python SDK，并验证 PyPI 文件 [@copyberry](https://github.com/copyberry)  
  - [#44056](https://github.com/openai/codex/pull/44056)  为网络代理添加可配置的凭据提供方 [@copyberry](https://github.com/copyberry)  
  - [#44060](https://github.com/openai/codex/pull/44060)  将 Guardian 的操作审查上限提高到 200,000 字节 [@copyberry](https://github.com/copyberry)  
  - [#44061](https://github.com/openai/codex/pull/44061)  在发布运行时之前构建 Python SDK 产物 [@copyberry](https://github.com/copyberry)  
  - [#44062](https://github.com/openai/codex/pull/44062)  修复语音运行时发行版的构建和打包 [@copyberry](https://github.com/copyberry)  
  - [#44066](https://github.com/openai/codex/pull/44066)  将已配置的凭据代理机制扩展到嵌入式别名 [@copyberry](https://github.com/copyberry)  
  - [#44067](https://github.com/openai/codex/pull/44067)  在 CLI 稳定版发布后发布 Python 软件包 [@copyberry](https://github.com/copyberry)  
  - [#44068](https://github.com/openai/codex/pull/44068)  在过滤环境变量时保留凭据代理的目标地址 [@copyberry](https://github.com/copyberry)  
  - [#44070](https://github.com/openai/codex/pull/44070)  拒绝音频载荷为空的数据 URL [@copyberry](https://github.com/copyberry)  
  - [#44072](https://github.com/openai/codex/pull/44072)  在 shell 快照中支持已配置的凭据提供方 [@copyberry](https://github.com/copyberry)  
  - [#44077](https://github.com/openai/codex/pull/44077)  重构凭据代理的隧道协议检测逻辑 [@copyberry](https://github.com/copyberry)  
  - [#44080](https://github.com/openai/codex/pull/44080)  在打包前将暂存的 macOS 语音运行时设为可写 [@copyberry](https://github.com/copyberry)  
  - [#44084](https://github.com/openai/codex/pull/44084)  在 Python SDK 中提供历史记录选择和逐轮选项 [@copyberry](https://github.com/copyberry)  
  - [#44086](https://github.com/openai/codex/pull/44086)  在 Python SDK 中添加对不受信任的外部消息的支持 [@copyberry](https://github.com/copyberry)  
  - [#44089](https://github.com/openai/codex/pull/44089)  支持在明文 HTTP 隧道中使用凭据代理 [@copyberry](https://github.com/copyberry)  
  - [#44101](https://github.com/openai/codex/pull/44101)  在 macOS 发行版打包过程中处理空的语音参数 [@copyberry](https://github.com/copyberry)  
  - [#44121](https://github.com/openai/codex/pull/44121)  在缓存的服务器保持休眠时复用 MCP 绑定 [@copyberry](https://github.com/copyberry)  
  - [#44138](https://github.com/openai/codex/pull/44138)  在线程写入器处于活动状态时协调会话日志压缩 [@copyberry](https://github.com/copyberry)  
  - [#44164](https://github.com/openai/codex/pull/44164)  添加 Guardian 上下文开销和请求 Token 数量的遥测数据 [@copyberry](https://github.com/copyberry)  
  - [#44166](https://github.com/openai/codex/pull/44166)  对 Guardian 上下文实施总预算限制 [@copyberry](https://github.com/copyberry)  
  - [#44175](https://github.com/openai/codex/pull/44175)  以 JSONL 格式将压缩的会话日志附加到诊断报告 [@copyberry](https://github.com/copyberry)  
  - [#44176](https://github.com/openai/codex/pull/44176)  减少 TUI 在会话切换期间的栈空间用量 [@copyberry](https://github.com/copyberry)  
  - [#44181](https://github.com/openai/codex/pull/44181)  为 Guardian 上下文指标显式设置直方图分桶 [@copyberry](https://github.com/copyberry)  
  - [#44183](https://github.com/openai/codex/pull/44183)  在会话启动被取消时释放持久化写入器 [@copyberry](https://github.com/copyberry)  
  - [#44198](https://github.com/openai/codex/pull/44198)  在编辑器显示闪烁特效时保留语音指示器的样式 [@copyberry](https://github.com/copyberry)  
  - [#44200](https://github.com/openai/codex/pull/44200)  在构建模型上下文时使用已记录的步骤设置 [@copyberry](https://github.com/copyberry)  
  - [#44202](https://github.com/openai/codex/pull/44202)  在扩展程序的上下文中使用为该步骤记录的模型设置 [@copyberry](https://github.com/copyberry)  
  - [#44207](https://github.com/openai/codex/pull/44207)  测量 exec-server 请求的总耗时，包括排队时间 [@copyberry](https://github.com/copyberry)  
  - [#44226](https://github.com/openai/codex/pull/44226)  遇到无法搜索的压缩会话日志时继续搜索其他日志 [@copyberry](https://github.com/copyberry)  
  - [#44227](https://github.com/openai/codex/pull/44227)  将 Guardian 审查策略提取到专用 crate [@copyberry](https://github.com/copyberry)  
  - [#44238](https://github.com/openai/codex/pull/44238)  修复 MCP 引导式提取的取消逻辑，并在重新连接时重置状态 [@copyberry](https://github.com/copyberry)  
  - [#44241](https://github.com/openai/codex/pull/44241)  处理不同配置层之间的凭据提供方来源重映射 [@copyberry](https://github.com/copyberry)  
  - [#44242](https://github.com/openai/codex/pull/44242)  在规划和执行工具调用时使用已记录的步骤设置 [@copyberry](https://github.com/copyberry)  
  - [#44243](https://github.com/openai/codex/pull/44243)  记录对话历史时使用发起该轮对话的模型 [@copyberry](https://github.com/copyberry)  
  - [#44248](https://github.com/openai/codex/pull/44248)  在恢复和派生线程时保留工具输出的截断预算 [@copyberry](https://github.com/copyberry)  
  - [#44249](https://github.com/openai/codex/pull/44249)  根据接收图像的模型规范化图像细节级别 [@copyberry](https://github.com/copyberry)  
  - [#44250](https://github.com/openai/codex/pull/44250)  移除已停用模型的条目，并保留迁移提示 [@copyberry](https://github.com/copyberry)  
  - [#44252](https://github.com/openai/codex/pull/44252)  将 Guardian 的同步调度逻辑移入审查器扩展程序 [@copyberry](https://github.com/copyberry)  
  - [#44255](https://github.com/openai/codex/pull/44255)  对支持流式远程压缩的提供方始终使用该方式 [@copyberry](https://github.com/copyberry)  
  - [#44259](https://github.com/openai/codex/pull/44259)  移除 Windows 上的 `/sandbox-add-read-dir` 斜杠命令 [@copyberry](https://github.com/copyberry)  
  - [#44273](https://github.com/openai/codex/pull/44273)  移除已不再使用的旧版远程压缩实现 [@copyberry](https://github.com/copyberry)  
  - [#44276](https://github.com/openai/codex/pull/44276)  避免在轮次恢复期间重复更新推理强度 [@copyberry](https://github.com/copyberry)  
  - [#44277](https://github.com/openai/codex/pull/44277)  向模型提供环境启动失败的原因 [@copyberry](https://github.com/copyberry)  
  - [#44281](https://github.com/openai/codex/pull/44281)  对 Guardian 审查的完整请求实施预算限制 [@copyberry](https://github.com/copyberry)  
  - [#44283](https://github.com/openai/codex/pull/44283)  在托管守护进程关闭前持久化已加载的线程 [@copyberry](https://github.com/copyberry)  
  - [#44284](https://github.com/openai/codex/pull/44284)  为 Windows 系统配置命名空间添加遥测 [@copyberry](https://github.com/copyberry)  
  - [#44285](https://github.com/openai/codex/pull/44285)  在回放和早期回滚时保留预热阶段的推理强度 [@copyberry](https://github.com/copyberry)  
  - [#44286](https://github.com/openai/codex/pull/44286)  阻止通过 WSL 互操作机制逃逸受限文件系统沙盒 [@copyberry](https://github.com/copyberry)  
  - [#44288](https://github.com/openai/codex/pull/44288)  防止命令钩子因标准输入阻塞而挂起 [@copyberry](https://github.com/copyberry)  
  - [#44289](https://github.com/openai/codex/pull/44289)  扩展 MXC 卷授权并解析拒绝规则中的通配符模式 [@copyberry](https://github.com/copyberry)  
  - [#44290](https://github.com/openai/codex/pull/44290)  允许通过 `update_goal` 按用户要求暂停目标 [@copyberry](https://github.com/copyberry)  
  - [#44293](https://github.com/openai/codex/pull/44293)  对异步 Guardian 分类器的完整输入实施预算限制 [@copyberry](https://github.com/copyberry)  
  - [#44297](https://github.com/openai/codex/pull/44297)  将钩子管道 I/O 超时测试与 shell 启动文件隔离 [@copyberry](https://github.com/copyberry)  
  - [#44298](https://github.com/openai/codex/pull/44298)  为 Guardian 和记忆请求设置轮次触发条件 [@copyberry](https://github.com/copyberry)  
  - [#44299](https://github.com/openai/codex/pull/44299)  在托管守护进程关闭时记录可供恢复的候选线程 [@copyberry](https://github.com/copyberry)  
  - [#44307](https://github.com/openai/codex/pull/44307)  提供预先配置的 macOS CLI 候选发行版，供用户主动启用 [@copyberry](https://github.com/copyberry)  
  - [#44311](https://github.com/openai/codex/pull/44311)  远程控制遵循共享的 Retry-After 重试时间 [@copyberry](https://github.com/copyberry)  
  - [#44314](https://github.com/openai/codex/pull/44314)  在托管守护进程重启时恢复已保存的线程 [@copyberry](https://github.com/copyberry)  
  - [#44318](https://github.com/openai/codex/pull/44318)  允许托管的 Codex Apps 独立选择启用 MCP 协议 [@copyberry](https://github.com/copyberry)  
  - [#44320](https://github.com/openai/codex/pull/44320)  连续三个自动继续执行的轮次均为空时，将目标标记为受阻 [@copyberry](https://github.com/copyberry)  
  - [#44325](https://github.com/openai/codex/pull/44325)  在上传响应中返回提示词的哈希值 [@copyberry](https://github.com/copyberry)  
  - [#44327](https://github.com/openai/codex/pull/44327)  防止在 Windows 沙盒中对文件系统根目录设置拒绝读取规则 [@copyberry](https://github.com/copyberry)  
  - [#44328](https://github.com/openai/codex/pull/44328)  接受新提示词时清除 TUI 中待回答的问题 [@copyberry](https://github.com/copyberry)  
  - [#44330](https://github.com/openai/codex/pull/44330)  在状态运行时中支持分页列出线程附件 [@copyberry](https://github.com/copyberry)  
  - [#44331](https://github.com/openai/codex/pull/44331)  在实验性功能中提供语音对话选项 [@copyberry](https://github.com/copyberry)  
  - [#44332](https://github.com/openai/codex/pull/44332)  在线程设置中持久化已禁用插件的 ID [@copyberry](https://github.com/copyberry)  
  - [#44336](https://github.com/openai/codex/pull/44336)  支持为已执行的工具调用记录有大小上限的工具结果元数据 [@copyberry](https://github.com/copyberry)  
  - [#44337](https://github.com/openai/codex/pull/44337)  在共享服务器上归档任务后返回智能体指挥中心 [@copyberry](https://github.com/copyberry)  
  - [#44341](https://github.com/openai/codex/pull/44341)  将远程控制会话绑定到建立会话时的认证身份 [@copyberry](https://github.com/copyberry)  
  - [#44344](https://github.com/openai/codex/pull/44344)  在智能体概览中按向右方向键打开任务 [@copyberry](https://github.com/copyberry)  
  - [#44346](https://github.com/openai/codex/pull/44346)  在 MCP 工具调用的后续处理中支持原生验证 [@copyberry](https://github.com/copyberry)  
  - [#44349](https://github.com/openai/codex/pull/44349)  在会话启动钩子中区分派生会话 [@copyberry](https://github.com/copyberry)  
  - [#44350](https://github.com/openai/codex/pull/44350)  添加线程附件操作，并协调相关的删除操作 [@copyberry](https://github.com/copyberry)  
  - [#44352](https://github.com/openai/codex/pull/44352)  从 Guardian 审查分析数据中移除含路径的字段 [@copyberry](https://github.com/copyberry)  
  - [#44354](https://github.com/openai/codex/pull/44354)  提取 TUI 中共用的底部提示换行逻辑 [@copyberry](https://github.com/copyberry)  
  - [#44359](https://github.com/openai/codex/pull/44359)  在 MCP 状态快照中报告 OAuth 身份验证失败 [@copyberry](https://github.com/copyberry)  
  - [#44360](https://github.com/openai/codex/pull/44360)  按 Escape 键时将焦点移回智能体概览的编辑器 [@copyberry](https://github.com/copyberry)  
  - [#44377](https://github.com/openai/codex/pull/44377)  更新派生线程的钩子测试，使其使用 `StartThreadOptions` [@copyberry](https://github.com/copyberry)  
  - [#44392](https://github.com/openai/codex/pull/44392)  支持用户为 OpenAI API 密钥主动启用模型发现功能 [@copyberry](https://github.com/copyberry)  
  - [#44400](https://github.com/openai/codex/pull/44400)  让 Python SDK 的轮次订阅从订阅接入时开始接收事件 [@copyberry](https://github.com/copyberry)  
  - [#44424](https://github.com/openai/codex/pull/44424)  在智能体概览中添加隐藏任务的快捷键 [@copyberry](https://github.com/copyberry)  
  - [#44433](https://github.com/openai/codex/pull/44433)  在智能体概览中添加归档和删除操作 [@copyberry](https://github.com/copyberry)  
  - [#44472](https://github.com/openai/codex/pull/44472)  改进代码模式对工具调用完整性的跟踪 [@copyberry](https://github.com/copyberry)  
  - [#44482](https://github.com/openai/codex/pull/44482)  改进 Guardian 的重试机制和审查失败报告 [@copyberry](https://github.com/copyberry)  
  - [#44487](https://github.com/openai/codex/pull/44487)  在轮次开始前压缩失败时保留收到的提示词 [@copyberry](https://github.com/copyberry)  
  - [#44489](https://github.com/openai/codex/pull/44489)  在认证身份的归属发生变化时重置缓存的 WebSocket 状态 [@copyberry](https://github.com/copyberry)  
  - [#44492](https://github.com/openai/codex/pull/44492)  区分 HTTP 配额错误和速率限制 [@copyberry](https://github.com/copyberry)  
  - [#44493](https://github.com/openai/codex/pull/44493)  分别限制 MCP 描述和 Guardian 操作 JSON 的大小 [@copyberry](https://github.com/copyberry)  
  - [#44521](https://github.com/openai/codex/pull/44521)  将会话隔离与子智能体归属判定解耦 [@copyberry](https://github.com/copyberry)  
  - [#44523](https://github.com/openai/codex/pull/44523)  限制 app-server 标准输入输出的关闭等待时间，并在 Unix 上平滑处理 SIGTERM [@copyberry](https://github.com/copyberry)  
  - [#44536](https://github.com/openai/codex/pull/44536)  将 Guardian 审查器的设置和执行逻辑移入审查器 crate [@copyberry](https://github.com/copyberry)  
  - [#44544](https://github.com/openai/codex/pull/44544)  将 Guardian 的报告和拒绝统计逻辑移入扩展程序 [@copyberry](https://github.com/copyberry)  
  - [#44548](https://github.com/openai/codex/pull/44548)  支持按 MIME 类型筛选 Codex Apps 的资源列表 [@copyberry](https://github.com/copyberry)  
  - [#44564](https://github.com/openai/codex/pull/44564)  添加用于访问已存储线程附件的 app-server API [@copyberry](https://github.com/copyberry)  
  - [#44569](https://github.com/openai/codex/pull/44569)  在 Guardian 审批审查中保留完整操作 [@copyberry](https://github.com/copyberry)  
  - [#44570](https://github.com/openai/codex/pull/44570)  在为请求分配预算之前保留 Guardian 的授权依据 [@copyberry](https://github.com/copyberry)  
  - [#44571](https://github.com/openai/codex/pull/44571)  允许扩展程序为每个 HTTP 服务器选择 MCP 协议模式 [@copyberry](https://github.com/copyberry)  
  - [#44574](https://github.com/openai/codex/pull/44574)  在 Guardian 审查中使用已记录的操作设置 [@copyberry](https://github.com/copyberry)  
  - [#44575](https://github.com/openai/codex/pull/44575)  将网络审批审查关联到发起请求的执行过程 [@copyberry](https://github.com/copyberry)  
  - [#44580](https://github.com/openai/codex/pull/44580)  在 MXC 中支持使用符号 `:root` 的文件系统策略 [@copyberry](https://github.com/copyberry)  
  - [#44586](https://github.com/openai/codex/pull/44586)  从技能调用分析事件中移除 `repo_url` [@copyberry](https://github.com/copyberry)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.155.0)  

-    2026-09-16  

<a name="section-322"></a>

###   Codex App  26.911   

<a name="性能改进与问题修复"></a>

<a name="section-323"></a>

### 性能改进与问题修复

  - 修复了使用返回功能时会卡在设置页和聊天页之间的问题。 
  - 应用启动或窗口重新加载后，配置警告会继续显示。 
  - 改进了回答 Codex 提问时输入框的焦点处理和对齐方式。 

-    2026-09-14  

<a name="section-324"></a>

###   GPT-5.3-Codex-Spark 已弃用   

GPT-5.3-Codex-Spark 已于 2026 年 9 月 14 日弃用。ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序均已停止提供该模型的研究预览版。

请改用[推荐模型](models.md) 中的一款，并更新所有指定了 `gpt-5.3-codex-spark` 的已保存配置、自定义智能体和脚本。

如果您希望在使用受支持的模型时获得更快的响应，请参阅[快速模式](agent-configuration/speed.md) 。

-    2026-09-14  

<a name="section-325"></a>

###   ChatGPT、ChatGPT 工作和 Codex 将于 10 月 14 日下线 GPT-5.5   

2026 年 10 月 14 日，ChatGPT、ChatGPT 工作和 Codex 将下线 GPT-5.5。此次下线涉及所有套餐，包括个人套餐以及 Business、Enterprise 和 Edu 套餐。OpenAI API 不受此次下线影响。

如果您使用 ChatGPT 账号登录 Codex，请根据您的套餐和客户端选择可用的替代模型。有关迁移说明，请参阅 [GPT-5.5 下线说明](models.md) 。

如果工作空间默认设置、已保存的模型设置、托管配置、自定义智能体、计划任务或脚本中仍指定了 `gpt-5.5`，请更新相应项目。

有关迁移说明，请参阅 [GPT-5.5 下线说明](models.md) 和[工作空间中的可用模型](enterprise/workspace-model-availability.md) 。

-    2026-09-11  

<a name="section-326"></a>

###   通过智能伙伴快速对话，在 Windows 上分享应用窗口快照  26.908   

<a name="工作时随时聊天"></a>

<a name="section-327"></a>

### 工作时随时聊天

在其他应用中工作时，您也可以随时与 ChatGPT 聊天。在 macOS 和 Windows 版 ChatGPT 桌面应用中，您现在可以在智能伙伴的悬浮控件中输入消息，按 Enter 发送。使用 `@` 添加上下文，使用 `$` 选择技能。选择铃铛图标可查看各个对话的进展，再选择其中一个即可打开完整对话。

在设置 > 智能伙伴中，您可以选择一个伙伴，也可以只显示控件。在 macOS 上按 Option+Space，在 Windows 上按 Windows+Alt+P，即可显示控件并将光标移到快速对话输入框。再次按下快捷键，快速对话仍会保持打开状态。要更改显示智能伙伴的快捷键，请前往设置 > 键盘快捷键。要隐藏控件，请选择隐藏智能伙伴，此选项位于命令菜单或设置 > 智能伙伴中。

在 macOS 上，您还可以将应用窗口快照发送到悬浮控件。请让 ChatGPT 主窗口保持在后台，并选择自动作为应用窗口快照发送目标。

详细了解[智能伙伴](pets.md) 。

<a name="在-windows-上分享应用窗口"></a>

<a name="section-328"></a>

### 在 Windows 上分享应用窗口

Windows 版 ChatGPT 桌面应用现已支持[应用窗口快照](appshots.md) 。同时按下左右两个 Alt 键，即可将最前方的应用窗口以快照形式分享给 ChatGPT，然后提问或描述您想做什么。快照包含该窗口的屏幕截图以及能从窗口中获取的文本。您可以在设置中自定义快捷键，并选择将快照发送到哪个聊天。

<a name="其他改进和问题修复"></a>

<a name="section-329"></a>

### 其他改进和问题修复

  - 您可以直接从对话的来源面板打开文件，也可以下载 ChatGPT 无法预览的文件。 
  - 将 [Codex Micro](features/codex-micro.md)  的某个按键设为插入文本，即可在当前提示词中插入您自己准备的常用文本，而不会发送提示词。 
  - 您可以在设置中将智能伙伴恢复为默认大小。更新自定义智能伙伴的图像时，它也会保持在原来的位置。 
  - 切换到其他聊天再返回时，您在回复文本上尚未写完的评论会保留下来。 
  - ChatGPT 听写现在会使用您保存的主要语言设置。 
  - 在完整视图和分屏视图中关闭浏览器标签页时，标签页宽度和滚动位置现在更稳定。 

-    2026-09-09  

<a name="section-330"></a>

###   Codex CLI 0.154.0   

````
$ npm install -g @openai/codex@0.154.0
````

查看详情  

<a name="新功能"></a>

<a name="section-331"></a>

## 新功能

  - GPT-6-Astra 现已加入模型选择器和 Amazon Bedrock 目录。（[#42879](https://github.com/openai/codex/pull/42879) 、[#42619](https://github.com/openai/codex/pull/42619) ） 
  - 借助实验性工作树支持，您可以使用 `--worktree` 或 `/worktree` 为新建或派生的会话创建独立的检出目录，之后还可以浏览和恢复这些会话。（[#42652](https://github.com/openai/codex/pull/42652) 、[#43069](https://github.com/openai/codex/pull/43069) 、[#43120](https://github.com/openai/codex/pull/43120) 、[#43286](https://github.com/openai/codex/pull/43286) ） 
  - 在 Codex 继续工作时，您可以直接在问题下选择建议答案或输入自己的回答，同时保留主输入框中的草稿。（[#42891](https://github.com/openai/codex/pull/42891) 、[#42894](https://github.com/openai/codex/pull/42894) 、[#42897](https://github.com/openai/codex/pull/42897) ） 
  - Windows 会话现在可以共享后台 Codex 服务器，并支持守护进程生命周期管理命令和托管更新。（[#42405](https://github.com/openai/codex/pull/42405) 、[#42392](https://github.com/openai/codex/pull/42392) ） 
  - Vim 编辑新增 `R` 替换模式，支持撤销，也可以按句点键（.）重复上一次更改。旧版终端现在也能更可靠地处理 Escape 键输入。（[#42194](https://github.com/openai/codex/pull/42194) 、[#42584](https://github.com/openai/codex/pull/42584) ） 
  - 将回复复制到富文本应用时会保留格式，`/copy` 还可以复制状态输出或单个会话字段。（[#42847](https://github.com/openai/codex/pull/42847) 、[#43055](https://github.com/openai/codex/pull/43055) ） 

<a name="问题修复"></a>

<a name="section-332"></a>

## 问题修复

  - 现有会话可以识别新安装的插件工具，并在插件通过外部进程升级或回滚后刷新技能和钩子。（[#42284](https://github.com/openai/codex/pull/42284) 、[#42593](https://github.com/openai/codex/pull/42593) 、[#42990](https://github.com/openai/codex/pull/42990) ） 
  - MCP 连接会协调 OAuth 令牌的刷新。刷新失败时会显示登录验证请求，不会自动重放被拒绝的工具调用。（[#42413](https://github.com/openai/codex/pull/42413) 、[#42552](https://github.com/openai/codex/pull/42552) ） 
  - 启动时，只有在工作空间获得信任后才允许运行由它控制的辅助程序。macOS 沙盒会阻止终端输入注入。（[#42324](https://github.com/openai/codex/pull/42324) 、[#42590](https://github.com/openai/codex/pull/42590) ） 
  - 远程恢复和派生操作会保留已保存的权限。除非显式覆盖，否则新建和派生的会话都会使用服务器的默认模型设置。（[#43330](https://github.com/openai/codex/pull/43330) 、[#43177](https://github.com/openai/codex/pull/43177) 、[#43355](https://github.com/openai/codex/pull/43355) ） 
  - 恢复已在其他应用中打开的对话时，现在会显示只读对话记录，并提供重试选项，同时保留您的草稿。（[#43253](https://github.com/openai/codex/pull/43253) ） 
  - 自动审批审查现在能在上下文压缩后更完整地保留授权信息，并拒绝因用户的新指令或回答而失效的审批。（[#42844](https://github.com/openai/codex/pull/42844) 、[#42852](https://github.com/openai/codex/pull/42852) 、[#43442](https://github.com/openai/codex/pull/43442) ） 

<a name="文档"></a>

<a name="section-333"></a>

## 文档

  - 更新了内置的 OpenAI Docs 技能，补充了 GPT-6-Astra 的迁移指南、兼容性说明和提示词编写建议。（[#42931](https://github.com/openai/codex/pull/42931) ） 

<a name="维护"></a>

<a name="section-334"></a>

## 维护

  - 已移除先前弃用的 `codex mcp-server` 入口。（[#42993](https://github.com/openai/codex/pull/42993) ） 

<a name="更新日志"></a>

<a name="section-335"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.154.0](https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.154.0) 

  - [#42188](https://github.com/openai/codex/pull/42188)  修正 npm 打包文档中的标点 [@copyberry](https://github.com/copyberry)  
  - [#42192](https://github.com/openai/codex/pull/42192)  对不带路径的 macOS MCP 命令使用原生进程启动方式 [@copyberry](https://github.com/copyberry)  
  - [#42194](https://github.com/openai/codex/pull/42194)  为 TUI 编辑器添加 Vim 替换模式 [@copyberry](https://github.com/copyberry)  
  - [#42196](https://github.com/openai/codex/pull/42196)  添加托管工作树创建功能 [@copyberry](https://github.com/copyberry)  
  - [#42199](https://github.com/openai/codex/pull/42199)  重构共享的 TUI 输入路由 [@copyberry](https://github.com/copyberry)  
  - [#42202](https://github.com/openai/codex/pull/42202)  将 TUI 偏好设置与服务器配置分离 [@copyberry](https://github.com/copyberry)  
  - [#42204](https://github.com/openai/codex/pull/42204)  添加 macOS 语音运行时投影 [@copyberry](https://github.com/copyberry)  
  - [#42207](https://github.com/openai/codex/pull/42207)  在线程关闭期间重试 TUI 重连 [@copyberry](https://github.com/copyberry)  
  - [#42208](https://github.com/openai/codex/pull/42208)  添加 GNU Linux 语音运行时准备流程 [@copyberry](https://github.com/copyberry)  
  - [#42209](https://github.com/openai/codex/pull/42209)  添加 Windows 语音运行时准备流程 [@copyberry](https://github.com/copyberry)  
  - [#42247](https://github.com/openai/codex/pull/42247)  跟踪历史笔记中的线程提示结果 [@copyberry](https://github.com/copyberry)  
  - [#42256](https://github.com/openai/codex/pull/42256)  在用户审批模式下跳过 Guardian 评分 [@copyberry](https://github.com/copyberry)  
  - [#42270](https://github.com/openai/codex/pull/42270)  在环境信息中报告 exec-server 的发布版本 [@copyberry](https://github.com/copyberry)  
  - [#42284](https://github.com/openai/codex/pull/42284)  在外部进程更改插件版本后刷新插件技能 [@copyberry](https://github.com/copyberry)  
  - [#42288](https://github.com/openai/codex/pull/42288)  从 Ubuntu 快照获取 rules_rs 的 zlib 软件包 [@copyberry](https://github.com/copyberry)  
  - [#42290](https://github.com/openai/codex/pull/42290)  扩大 Guardian 历史记录对恢复和回滚操作的覆盖范围 [@copyberry](https://github.com/copyberry)  
  - [#42293](https://github.com/openai/codex/pull/42293)  在压缩历史记录时保留已验证的回答 [@copyberry](https://github.com/copyberry)  
  - [#42298](https://github.com/openai/codex/pull/42298)  回滚引导消息时保留此前留存的回答 [@copyberry](https://github.com/copyberry)  
  - [#42306](https://github.com/openai/codex/pull/42306)  提高已分离的 exec-server 会话恢复测试的稳定性 [@copyberry](https://github.com/copyberry)  
  - [#42309](https://github.com/openai/codex/pull/42309)  将 Windows 沙盒预配与 ACL 刷新分离 [@copyberry](https://github.com/copyberry)  
  - [#42314](https://github.com/openai/codex/pull/42314)  在权限审批请求中保留目标平台原生格式的 cwd [@copyberry](https://github.com/copyberry)  
  - [#42316](https://github.com/openai/codex/pull/42316)  重构 exec-server 启动过程中的 Future [@copyberry](https://github.com/copyberry)  
  - [#42318](https://github.com/openai/codex/pull/42318)  支持打包后的托管 Codex 二进制文件路径 [@copyberry](https://github.com/copyberry)  
  - [#42319](https://github.com/openai/codex/pull/42319)  在 TUI 中实时显示上下文压缩状态 [@copyberry](https://github.com/copyberry)  
  - [#42320](https://github.com/openai/codex/pull/42320)  支持配置 app-server 的线程卸载延迟 [@copyberry](https://github.com/copyberry)  
  - [#42324](https://github.com/openai/codex/pull/42324)  在工作空间获得信任之前避免执行 PATH 中的辅助程序 [@copyberry](https://github.com/copyberry)  
  - [#42325](https://github.com/openai/codex/pull/42325)  在重放过程中直接渲染已完成的助手消息 [@copyberry](https://github.com/copyberry)  
  - [#42326](https://github.com/openai/codex/pull/42326)  加固 Windows 控制套接字的会合机制 [@copyberry](https://github.com/copyberry)  
  - [#42328](https://github.com/openai/codex/pull/42328)  支持持久保存推理配置的更新 [@copyberry](https://github.com/copyberry)  
  - [#42330](https://github.com/openai/codex/pull/42330)  防止 Windows 沙盒二进制文件因权限继承而变得可写 [@copyberry](https://github.com/copyberry)  
  - [#42332](https://github.com/openai/codex/pull/42332)  将准备好的运行时与语音宿主程序一起打包 [@copyberry](https://github.com/copyberry)  
  - [#42334](https://github.com/openai/codex/pull/42334)  添加 Windows 沙盒预配协议 [@copyberry](https://github.com/copyberry)  
  - [#42337](https://github.com/openai/codex/pull/42337)  添加支持身份验证的 Windows 沙盒预配客户端 [@copyberry](https://github.com/copyberry)  
  - [#42341](https://github.com/openai/codex/pull/42341)  添加 Windows 沙盒服务生命周期管理的基础框架 [@copyberry](https://github.com/copyberry)  
  - [#42342](https://github.com/openai/codex/pull/42342)  加强 Windows 沙盒预配流程中的文件处理安全性 [@copyberry](https://github.com/copyberry)  
  - [#42344](https://github.com/openai/codex/pull/42344)  为 Windows 沙盒预配准备托管策略验证 [@copyberry](https://github.com/copyberry)  
  - [#42348](https://github.com/openai/codex/pull/42348)  添加 Windows 沙盒客户端身份验证 [@copyberry](https://github.com/copyberry)  
  - [#42351](https://github.com/openai/codex/pull/42351)  启用带身份验证的 Windows 沙盒预配 [@copyberry](https://github.com/copyberry)  
  - [#42353](https://github.com/openai/codex/pull/42353)  添加实验性 Windows 沙盒服务预配功能 [@copyberry](https://github.com/copyberry)  
  - [#42354](https://github.com/openai/codex/pull/42354)  支持用户异步发送自由格式的消息 [@copyberry](https://github.com/copyberry)  
  - [#42356](https://github.com/openai/codex/pull/42356)  初始化缓冲重放测试消息中的问题 [@copyberry](https://github.com/copyberry)  
  - [#42358](https://github.com/openai/codex/pull/42358)  读取速率限制时一并返回用量功能信息 [@copyberry](https://github.com/copyberry)  
  - [#42364](https://github.com/openai/codex/pull/42364)  支持在 Windows 上平稳关闭守护进程 [@copyberry](https://github.com/copyberry)  
  - [#42366](https://github.com/openai/codex/pull/42366)  列出代码仓库的托管工作树 [@copyberry](https://github.com/copyberry)  
  - [#42369](https://github.com/openai/codex/pull/42369)  让 SQLite 历史记录投影在遇到无效记录后仍能继续处理后续记录 [@copyberry](https://github.com/copyberry)  
  - [#42370](https://github.com/openai/codex/pull/42370)  改进 MCP 服务器启动错误的日志记录 [@copyberry](https://github.com/copyberry)  
  - [#42372](https://github.com/openai/codex/pull/42372)  为 TUI 添加 Luna Reserve 用量的回退机制 [@copyberry](https://github.com/copyberry)  
  - [#42373](https://github.com/openai/codex/pull/42373)  添加带归因信息的 exec 进程生命周期遥测 [@copyberry](https://github.com/copyberry)  
  - [#42374](https://github.com/openai/codex/pull/42374)  将 PID 启动逻辑提取到专用模块 [@copyberry](https://github.com/copyberry)  
  - [#42375](https://github.com/openai/codex/pull/42375)  在卸载应用时清理 Windows 沙盒资源 [@copyberry](https://github.com/copyberry)  
  - [#42377](https://github.com/openai/codex/pull/42377)  使 app-server 实时会话始终可用 [@copyberry](https://github.com/copyberry)  
  - [#42378](https://github.com/openai/codex/pull/42378)  通过统一的 JSON 解码器读取 rollout [@copyberry](https://github.com/copyberry)  
  - [#42380](https://github.com/openai/codex/pull/42380)  要求对因安全机制而暂缓的重试进行确认 [@copyberry](https://github.com/copyberry)  
  - [#42381](https://github.com/openai/codex/pull/42381)  支持在 Windows 上管理 app-server 生命周期 [@copyberry](https://github.com/copyberry)  
  - [#42383](https://github.com/openai/codex/pull/42383)  将 rmcp 更新至 3.2.0 [@copyberry](https://github.com/copyberry)  
  - [#42384](https://github.com/openai/codex/pull/42384)  添加 RMCP OAuth 凭据存储适配器 [@copyberry](https://github.com/copyberry)  
  - [#42385](https://github.com/openai/codex/pull/42385)  支持启用实验性上下文管理功能 [@copyberry](https://github.com/copyberry)  
  - [#42386](https://github.com/openai/codex/pull/42386)  在 app-server 响应中提供已加载的线程环境 [@copyberry](https://github.com/copyberry)  
  - [#42388](https://github.com/openai/codex/pull/42388)  在预配失败后恢复延后处理的环境 [@copyberry](https://github.com/copyberry)  
  - [#42391](https://github.com/openai/codex/pull/42391)  在执行器路径上下文中授权 `apply_patch` [@copyberry](https://github.com/copyberry)  
  - [#42392](https://github.com/openai/codex/pull/42392)  支持在 Windows 上管理守护进程更新 [@copyberry](https://github.com/copyberry)  
  - [#42395](https://github.com/openai/codex/pull/42395)  向命令和轮次元数据提供 Codex 版本 [@copyberry](https://github.com/copyberry)  
  - [#42397](https://github.com/openai/codex/pull/42397)  将职责明确的 TUI 逻辑提取到子模块 [@copyberry](https://github.com/copyberry)  
  - [#42399](https://github.com/openai/codex/pull/42399)  在解决偏离意图错误后保留已恢复的输入 [@copyberry](https://github.com/copyberry)  
  - [#42401](https://github.com/openai/codex/pull/42401)  从 App Server 获取 TUI 支持的协作模式 [@copyberry](https://github.com/copyberry)  
  - [#42403](https://github.com/openai/codex/pull/42403)  提供最近一次被接受的环境就绪报告 [@copyberry](https://github.com/copyberry)  
  - [#42404](https://github.com/openai/codex/pull/42404)  读取语音辅助程序的数据帧时不依赖管道分块边界 [@copyberry](https://github.com/copyberry)  
  - [#42405](https://github.com/openai/codex/pull/42405)  在 Windows 上支持 app-server 守护进程 [@copyberry](https://github.com/copyberry)  
  - [#42406](https://github.com/openai/codex/pull/42406)  MCP 启动时遵循用户对插件的明确指定 [@copyberry](https://github.com/copyberry)  
  - [#42408](https://github.com/openai/codex/pull/42408)  增强嵌入式编辑器输入处理的稳健性 [@copyberry](https://github.com/copyberry)  
  - [#42410](https://github.com/openai/codex/pull/42410)  允许审查并继续因偏离意图而暂停的聊天 [@copyberry](https://github.com/copyberry)  
  - [#42413](https://github.com/openai/codex/pull/42413)  启用 MCP 连接之间的 OAuth 令牌协调刷新机制 [@copyberry](https://github.com/copyberry)  
  - [#42417](https://github.com/openai/codex/pull/42417)  提供托管应用的网络要求 [@copyberry](https://github.com/copyberry)  
  - [#42419](https://github.com/openai/codex/pull/42419)  为智能体指挥中心添加会话恢复功能 [@copyberry](https://github.com/copyberry)  
  - [#42422](https://github.com/openai/codex/pull/42422)  在 Guardian 计算机使用评分中遵循模型要求 [@copyberry](https://github.com/copyberry)  
  - [#42425](https://github.com/openai/codex/pull/42425)  从服务器获取 TUI 支持的实验性功能 [@copyberry](https://github.com/copyberry)  
  - [#42428](https://github.com/openai/codex/pull/42428)  在智能体指挥中心使用共享编辑器 [@copyberry](https://github.com/copyberry)  
  - [#42432](https://github.com/openai/codex/pull/42432)  将 TUI 会话恢复选择器的 Future 装箱 [@copyberry](https://github.com/copyberry)  
  - [#42445](https://github.com/openai/codex/pull/42445)  在插件测量分析中包含发起方信息 [@copyberry](https://github.com/copyberry)  
  - [#42451](https://github.com/openai/codex/pull/42451)  按提交 ID 确认待处理的 TUI 引导消息 [@copyberry](https://github.com/copyberry)  
  - [#42453](https://github.com/openai/codex/pull/42453)  从 App Server 获取可用的权限配置方案 [@copyberry](https://github.com/copyberry)  
  - [#42455](https://github.com/openai/codex/pull/42455)  在智能体指挥中心显示实时任务详情 [@copyberry](https://github.com/copyberry)  
  - [#42458](https://github.com/openai/codex/pull/42458)  通过 app-server API 提供线程发起方信息 [@copyberry](https://github.com/copyberry)  
  - [#42529](https://github.com/openai/codex/pull/42529)  注册 Guardian 线程上下文功能标志 [@copyberry](https://github.com/copyberry)  
  - [#42552](https://github.com/openai/codex/pull/42552)  保留工具调用中的 MCP 身份验证质询 [@copyberry](https://github.com/copyberry)  
  - [#42577](https://github.com/openai/codex/pull/42577)  在命令审批中保留目标平台原生路径 [@copyberry](https://github.com/copyberry)  
  - [#42579](https://github.com/openai/codex/pull/42579)  在 Guardian 线程上下文中持久保存已验证的用户回答 [@copyberry](https://github.com/copyberry)  
  - [#42584](https://github.com/openai/codex/pull/42584)  恢复旧版终端对 Vim Escape 键输入的处理 [@copyberry](https://github.com/copyberry)  
  - [#42588](https://github.com/openai/codex/pull/42588)  要求对不兼容的压缩检查点进行 Guardian 审查 [@copyberry](https://github.com/copyberry)  
  - [#42590](https://github.com/openai/codex/pull/42590)  加强 macOS 沙盒对终端输入注入的防护 [@copyberry](https://github.com/copyberry)  
  - [#42593](https://github.com/openai/codex/pull/42593)  在本地安装插件后重新加载用户配置 [@copyberry](https://github.com/copyberry)  
  - [#42596](https://github.com/openai/codex/pull/42596)  记录 Windows 沙盒专用桌面的使用情况 [@copyberry](https://github.com/copyberry)  
  - [#42598](https://github.com/openai/codex/pull/42598)  在服务器状态中报告 MCP 工具发现错误 [@copyberry](https://github.com/copyberry)  
  - [#42602](https://github.com/openai/codex/pull/42602)  弃用分离式审查交付 [@copyberry](https://github.com/copyberry)  
  - [#42603](https://github.com/openai/codex/pull/42603)  在 `codex-otel` 中提供全局指标安装接口 [@copyberry](https://github.com/copyberry)  
  - [#42606](https://github.com/openai/codex/pull/42606)  为远程 exec WebSocket 连接添加对受信任请求头的支持 [@copyberry](https://github.com/copyberry)  
  - [#42607](https://github.com/openai/codex/pull/42607)  将 GPT-6-Astra 添加到内置模型目录 [@copyberry](https://github.com/copyberry)  
  - [#42609](https://github.com/openai/codex/pull/42609)  精简 TUI 启动警告 [@copyberry](https://github.com/copyberry)  
  - [#42619](https://github.com/openai/codex/pull/42619)  将 GPT-6-Astra 添加到 Amazon Bedrock 目录 [@copyberry](https://github.com/copyberry)  
  - [#42623](https://github.com/openai/codex/pull/42623)  使用 exec 服务器的初始化超时限制 Noise 握手时长 [@copyberry](https://github.com/copyberry)  
  - [#42624](https://github.com/openai/codex/pull/42624)  集中管理提示词中的图像细节模式 [@copyberry](https://github.com/copyberry)  
  - [#42631](https://github.com/openai/codex/pull/42631)  在语音宿主程序中初始化随包提供的 GStreamer 运行时 [@copyberry](https://github.com/copyberry)  
  - [#42634](https://github.com/openai/codex/pull/42634)  为 ThreadManager 添加可注入的附件存储 [@copyberry](https://github.com/copyberry)  
  - [#42638](https://github.com/openai/codex/pull/42638)  更新 GPT-6-Astra 快速层级的速度说明 [@copyberry](https://github.com/copyberry)  
  - [#42639](https://github.com/openai/codex/pull/42639)  在已保存的模型默认设置被覆盖时发出警告 [@copyberry](https://github.com/copyberry)  
  - [#42640](https://github.com/openai/codex/pull/42640)  提高 TUI 解析助手消息标记的可靠性 [@copyberry](https://github.com/copyberry)  
  - [#42641](https://github.com/openai/codex/pull/42641)  在全屏覆盖层关闭后恢复内联 TUI [@copyberry](https://github.com/copyberry)  
  - [#42650](https://github.com/openai/codex/pull/42650)  将助手的文件引用渲染为本地链接 [@copyberry](https://github.com/copyberry)  
  - [#42652](https://github.com/openai/codex/pull/42652)  为 `codex exec` 添加托管工作树支持 [@copyberry](https://github.com/copyberry)  
  - [#42654](https://github.com/openai/codex/pull/42654)  将稳定版 exec-server 测试更新为使用 Codex 0.153.1 [@copyberry](https://github.com/copyberry)  
  - [#42657](https://github.com/openai/codex/pull/42657)  在状态测试中使用通用的回退模型名称 [@copyberry](https://github.com/copyberry)  
  - [#42667](https://github.com/openai/codex/pull/42667)  根据 Daybreak 使用资格调整 TUI 中的网络安全请求拒绝提示 [@copyberry](https://github.com/copyberry)  
  - [#42668](https://github.com/openai/codex/pull/42668)  在 stdio 关闭时取消远程控制注册 [@copyberry](https://github.com/copyberry)  
  - [#42671](https://github.com/openai/codex/pull/42671)  在启动替代线程时保留 TUI 会话 [@copyberry](https://github.com/copyberry)  
  - [#42674](https://github.com/openai/codex/pull/42674)  在 TUI 中持久保存服务器公布的实验性功能 [@copyberry](https://github.com/copyberry)  
  - [#42676](https://github.com/openai/codex/pull/42676)  为语音宿主程序添加 WebRTC 协商支持 [@copyberry](https://github.com/copyberry)  
  - [#42677](https://github.com/openai/codex/pull/42677)  缩小异步用户消息指导的适用范围 [@copyberry](https://github.com/copyberry)  
  - [#42682](https://github.com/openai/codex/pull/42682)  修复工作树实验性功能的测试夹具 [@copyberry](https://github.com/copyberry)  
  - [#42716](https://github.com/openai/codex/pull/42716)  在 macOS 上允许 CODEX_HOME 下的受信任符号链接 [@copyberry](https://github.com/copyberry)  
  - [#42718](https://github.com/openai/codex/pull/42718)  通过功能标志控制统一执行的 TTY 支持 [@copyberry](https://github.com/copyberry)  
  - [#42741](https://github.com/openai/codex/pull/42741)  使 TUI 符号链接启动测试兼容 Bazel [@copyberry](https://github.com/copyberry)  
  - [#42744](https://github.com/openai/codex/pull/42744)  遵循模型提供的 Guardian 审查策略 [@copyberry](https://github.com/copyberry)  
  - [#42746](https://github.com/openai/codex/pull/42746)  在进程结束后处理待完成的网络审查 [@copyberry](https://github.com/copyberry)  
  - [#42749](https://github.com/openai/codex/pull/42749)  改进 TUI 中的线程自动命名 [@copyberry](https://github.com/copyberry)  
  - [#42752](https://github.com/openai/codex/pull/42752)  为快速发生的协作者工具事件保留响应 ID [@copyberry](https://github.com/copyberry)  
  - [#42755](https://github.com/openai/codex/pull/42755)  提高交互式 tmux 启动安全测试的稳定性 [@copyberry](https://github.com/copyberry)  
  - [#42758](https://github.com/openai/codex/pull/42758)  将响应票据传递给 Guardian 审查 [@copyberry](https://github.com/copyberry)  
  - [#42762](https://github.com/openai/codex/pull/42762)  在 Guardian 线程上下文中保留用户指令 [@copyberry](https://github.com/copyberry)  
  - [#42767](https://github.com/openai/codex/pull/42767)  避免流式 HTTP 测试中的端口竞争 [@copyberry](https://github.com/copyberry)  
  - [#42770](https://github.com/openai/codex/pull/42770)  在保留的线程上下文中维持原有的接受顺序 [@copyberry](https://github.com/copyberry)  
  - [#42773](https://github.com/openai/codex/pull/42773)  避免在冷恢复加载配置期间持有元数据许可 [@copyberry](https://github.com/copyberry)  
  - [#42781](https://github.com/openai/codex/pull/42781)  为 exec-server 添加直接 SigV4 传输支持 [@copyberry](https://github.com/copyberry)  
  - [#42791](https://github.com/openai/codex/pull/42791)  保持 TUI 提示词历史记录与本地设置关联 [@copyberry](https://github.com/copyberry)  
  - [#42792](https://github.com/openai/codex/pull/42792)  将备注输入视图提取到独立模块中 [@copyberry](https://github.com/copyberry)  
  - [#42798](https://github.com/openai/codex/pull/42798)  在用户报告对话框中添加数据使用说明 [@copyberry](https://github.com/copyberry)  
  - [#42801](https://github.com/openai/codex/pull/42801)  使 Windows 沙盒命令运行器保持隐藏 [@copyberry](https://github.com/copyberry)  
  - [#42807](https://github.com/openai/codex/pull/42807)  将 Guardian 审批决定的作用范围限定为单个请求 [@copyberry](https://github.com/copyberry)  
  - [#42811](https://github.com/openai/codex/pull/42811)  允许在打包构建中覆盖预发布环境的登录签发方 [@copyberry](https://github.com/copyberry)  
  - [#42814](https://github.com/openai/codex/pull/42814)  支持自定义报告事件标题 [@copyberry](https://github.com/copyberry)  
  - [#42819](https://github.com/openai/codex/pull/42819)  将 Guardian 审批路由与异步评分分开处理 [@copyberry](https://github.com/copyberry)  
  - [#42821](https://github.com/openai/codex/pull/42821)  在 `codex doctor` 中报告托管文件系统策略 [@copyberry](https://github.com/copyberry)  
  - [#42823](https://github.com/openai/codex/pull/42823)  通过 App Server 提供托管 WebMCP 策略 [@copyberry](https://github.com/copyberry)  
  - [#42824](https://github.com/openai/codex/pull/42824)  改进 GPT-6 的用户输入指导 [@copyberry](https://github.com/copyberry)  
  - [#42832](https://github.com/openai/codex/pull/42832)  在 Guardian 审查中保留根级授权上下文 [@copyberry](https://github.com/copyberry)  
  - [#42833](https://github.com/openai/codex/pull/42833)  在设置 Windows 沙盒封装程序时保留 SystemRoot [@copyberry](https://github.com/copyberry)  
  - [#42835](https://github.com/openai/codex/pull/42835)  在沙盒 CLI 中保留 Windows 托管策略中的读取拒绝规则 [@copyberry](https://github.com/copyberry)  
  - [#42836](https://github.com/openai/codex/pull/42836)  为 GPT-6-Astra 的用户输入指导添加适用条件 [@copyberry](https://github.com/copyberry)  
  - [#42838](https://github.com/openai/codex/pull/42838)  在 Guardian 审批审查中保留执行器路径 [@copyberry](https://github.com/copyberry)  
  - [#42841](https://github.com/openai/codex/pull/42841)  添加原生 Windows MXC 沙盒适配器 [@copyberry](https://github.com/copyberry)  
  - [#42842](https://github.com/openai/codex/pull/42842)  为 TUI 编辑器添加 Astra 闪光效果 [@copyberry](https://github.com/copyberry)  
  - [#42844](https://github.com/openai/codex/pull/42844)  在 Guardian 上下文中保留用户指令 [@copyberry](https://github.com/copyberry)  
  - [#42847](https://github.com/openai/codex/pull/42847)  复制 TUI 回复时保留 Markdown 格式 [@copyberry](https://github.com/copyberry)  
  - [#42850](https://github.com/openai/codex/pull/42850)  为 Linux musl 二进制文件使用 jemalloc [@copyberry](https://github.com/copyberry)  
  - [#42852](https://github.com/openai/codex/pull/42852)  提高上下文压缩后 Guardian 审查的可靠性 [@copyberry](https://github.com/copyberry)  
  - [#42854](https://github.com/openai/codex/pull/42854)  将 Daybreak 偏好设置持久保存到线程元数据中 [@copyberry](https://github.com/copyberry)  
  - [#42863](https://github.com/openai/codex/pull/42863)  保留功能要求各别名之间的优先级 [@copyberry](https://github.com/copyberry)  
  - [#42870](https://github.com/openai/codex/pull/42870)  避免重复解析文件系统沙盒路径 [@copyberry](https://github.com/copyberry)  
  - [#42879](https://github.com/openai/codex/pull/42879)  在模型选择器中列出 GPT-6-Astra [@copyberry](https://github.com/copyberry)  
  - [#42883](https://github.com/openai/codex/pull/42883)  在客户端记录 exec-server RPC 调用尝试的指标 [@copyberry](https://github.com/copyberry)  
  - [#42889](https://github.com/openai/codex/pull/42889)  添加用于内联编辑异步问题的 TUI 基础组件 [@copyberry](https://github.com/copyberry)  
  - [#42891](https://github.com/openai/codex/pull/42891)  将异步问题集成到 TUI 中 [@copyberry](https://github.com/copyberry)  
  - [#42894](https://github.com/openai/codex/pull/42894)  支持在 TUI 中选择答案来回答异步问题 [@copyberry](https://github.com/copyberry)  
  - [#42897](https://github.com/openai/codex/pull/42897)  为异步问题添加可就地填写答案的“其他”选项 [@copyberry](https://github.com/copyberry)  
  - [#42900](https://github.com/openai/codex/pull/42900)  为独立任务和记忆请求建立根轮次标识 [@copyberry](https://github.com/copyberry)  
  - [#42903](https://github.com/openai/codex/pull/42903)  保留 TUI 问题状态，并整合历史记录和队列的导航功能 [@copyberry](https://github.com/copyberry)  
  - [#42904](https://github.com/openai/codex/pull/42904)  为默认协作模式使用静态指令 [@copyberry](https://github.com/copyberry)  
  - [#42931](https://github.com/openai/codex/pull/42931)  更新 OpenAI Docs 技能中针对 GPT-6 Astra 的指导 [@copyberry](https://github.com/copyberry)  
  - [#42933](https://github.com/openai/codex/pull/42933)  在关闭 Guardian v2 测试前等待轮次分析完成 [@copyberry](https://github.com/copyberry)  
  - [#42990](https://github.com/openai/codex/pull/42990)  在外部更新插件后刷新会话钩子 [@copyberry](https://github.com/copyberry)  
  - [#42993](https://github.com/openai/codex/pull/42993)  移除已弃用的 `codex mcp-server` 命令 [@copyberry](https://github.com/copyberry)  
  - [#43000](https://github.com/openai/codex/pull/43000)  在还原线程时保留已解析的多智能体版本 [@copyberry](https://github.com/copyberry)  
  - [#43002](https://github.com/openai/codex/pull/43002)  用父响应 ID 替换 Guardian 票据 [@copyberry](https://github.com/copyberry)  
  - [#43005](https://github.com/openai/codex/pull/43005)  添加 Guardian V2 失败原因和连接耗时指标 [@copyberry](https://github.com/copyberry)  
  - [#43031](https://github.com/openai/codex/pull/43031)  将刷新后的 MCP 工具目录与对应客户端一并保留 [@copyberry](https://github.com/copyberry)  
  - [#43039](https://github.com/openai/codex/pull/43039)  通过 `app/installed` 刷新活动线程的工具 [@copyberry](https://github.com/copyberry)  
  - [#43043](https://github.com/openai/codex/pull/43043)  在初始化智能体概览时避免扫描文件系统 [@copyberry](https://github.com/copyberry)  
  - [#43055](https://github.com/openai/codex/pull/43055)  允许 `/copy` 复制状态输出和单个字段 [@copyberry](https://github.com/copyberry)  
  - [#43069](https://github.com/openai/codex/pull/43069)  为交互式会话及其派生会话提供托管工作树支持 [@copyberry](https://github.com/copyberry)  
  - [#43070](https://github.com/openai/codex/pull/43070)  改进 CI 设置和 Rust 工作流程中的注释，使其更清晰 [@copyberry](https://github.com/copyberry)  
  - [#43074](https://github.com/openai/codex/pull/43074)  在应用弹窗加载失败时显示错误提示并允许重试 [@copyberry](https://github.com/copyberry)  
  - [#43079](https://github.com/openai/codex/pull/43079)  为语音辅助程序添加需要用户主动启用的本地音频设备支持 [@copyberry](https://github.com/copyberry)  
  - [#43083](https://github.com/openai/codex/pull/43083)  使用 Bazel 管理的 CMake 和 Ninja 构建随包提供的 Opus [@copyberry](https://github.com/copyberry)  
  - [#43090](https://github.com/openai/codex/pull/43090)  在 voice-host 中通过 RTP 发送处理后的麦克风音频 [@copyberry](https://github.com/copyberry)  
  - [#43097](https://github.com/openai/codex/pull/43097)  添加由辅助程序支持的实时 WebRTC 会话 API [@copyberry](https://github.com/copyberry)  
  - [#43099](https://github.com/openai/codex/pull/43099)  添加经过回执验证的原生语音 SDK 导出功能 [@copyberry](https://github.com/copyberry)  
  - [#43100](https://github.com/openai/codex/pull/43100)  为语音宿主程序添加有界处理机制，用于接收 Opus RTP 数据 [@copyberry](https://github.com/copyberry)  
  - [#43102](https://github.com/openai/codex/pull/43102)  在语音 SDK 和原生运行时中包含 GIO [@copyberry](https://github.com/copyberry)  
  - [#43104](https://github.com/openai/codex/pull/43104)  将 Guardian 线程上下文移入 `guardianv2` 配置 [@copyberry](https://github.com/copyberry)  
  - [#43109](https://github.com/openai/codex/pull/43109)  为原生语音构建添加显式工具链输入 [@copyberry](https://github.com/copyberry)  
  - [#43110](https://github.com/openai/codex/pull/43110)  添加功能标志，启用后会在对话历史中记录推理强度的变化 [@copyberry](https://github.com/copyberry)  
  - [#43111](https://github.com/openai/codex/pull/43111)  为原生语音依赖项添加 Bazel 目标 [@copyberry](https://github.com/copyberry)  
  - [#43113](https://github.com/openai/codex/pull/43113)  通过 App Server 保存用户主动启用子智能体和记忆功能的设置 [@copyberry](https://github.com/copyberry)  
  - [#43114](https://github.com/openai/codex/pull/43114)  添加使用 Bazel 准备原生语音运行时的流程 [@copyberry](https://github.com/copyberry)  
  - [#43117](https://github.com/openai/codex/pull/43117)  将 Unix Bazel 绑定链接到已准备好的语音运行时 [@copyberry](https://github.com/copyberry)  
  - [#43120](https://github.com/openai/codex/pull/43120)  为 TUI 会话命令添加托管工作树创建功能 [@copyberry](https://github.com/copyberry)  
  - [#43121](https://github.com/openai/codex/pull/43121)  要求在组装语音辅助程序包时使用已准备好的运行时 [@copyberry](https://github.com/copyberry)  
  - [#43125](https://github.com/openai/codex/pull/43125)  支持为原生语音构建显式选择 Windows 工具 [@copyberry](https://github.com/copyberry)  
  - [#43126](https://github.com/openai/codex/pull/43126)  通过 Bazel 目标提供原生 Windows 构建工具 [@copyberry](https://github.com/copyberry)  
  - [#43144](https://github.com/openai/codex/pull/43144)  为原生语音库添加 Windows MSVC Bazel 目标 [@copyberry](https://github.com/copyberry)  
  - [#43147](https://github.com/openai/codex/pull/43147)  在会话启动时根据模型能力决定是否启用实验性上下文功能 [@copyberry](https://github.com/copyberry)  
  - [#43177](https://github.com/openai/codex/pull/43177)  在全新启动 TUI 时使用服务器的模型默认设置 [@copyberry](https://github.com/copyberry)  
  - [#43178](https://github.com/openai/codex/pull/43178)  在启用后台迁移时允许通过受保护的旧版流程恢复会话 [@copyberry](https://github.com/copyberry)  
  - [#43244](https://github.com/openai/codex/pull/43244)  为语音宿主程序添加有界 GStreamer 播放组件 [@copyberry](https://github.com/copyberry)  
  - [#43248](https://github.com/openai/codex/pull/43248)  将 voice-host 的 RTP 音频接入扬声器播放流程 [@copyberry](https://github.com/copyberry)  
  - [#43253](https://github.com/openai/codex/pull/43253)  恢复会话时，如果已有进程在写入，则以只读方式显示对话 [@copyberry](https://github.com/copyberry)  
  - [#43261](https://github.com/openai/codex/pull/43261)  在启动 TUI 后台任务时使用服务器默认设置 [@copyberry](https://github.com/copyberry)  
  - [#43265](https://github.com/openai/codex/pull/43265)  添加实验性用户验证 API 契约 [@copyberry](https://github.com/copyberry)  
  - [#43279](https://github.com/openai/codex/pull/43279)  在 TUI 查找会话时纳入关联工作树 [@copyberry](https://github.com/copyberry)  
  - [#43281](https://github.com/openai/codex/pull/43281)  将 npm 包暂存步骤移至发布工作流程中的独立作业 [@copyberry](https://github.com/copyberry)  
  - [#43282](https://github.com/openai/codex/pull/43282)  允许用户主动启用 Bazel 的二进制文件构建信息嵌入功能，默认关闭 [@copyberry](https://github.com/copyberry)  
  - [#43286](https://github.com/openai/codex/pull/43286)  为 TUI 添加托管工作树浏览器 [@copyberry](https://github.com/copyberry)  
  - [#43289](https://github.com/openai/codex/pull/43289)  支持处理 MCP 用户验证请求，并根据能力声明决定是否启用 [@copyberry](https://github.com/copyberry)  
  - [#43298](https://github.com/openai/codex/pull/43298)  将托管工作树的切换推迟到新一轮 TUI 循环中执行 [@copyberry](https://github.com/copyberry)  
  - [#43304](https://github.com/openai/codex/pull/43304)  将 Bazel 构建的提交元数据与 Rust 编译输入隔离 [@copyberry](https://github.com/copyberry)  
  - [#43308](https://github.com/openai/codex/pull/43308)  在 Windows 上改用套接字请求关闭 app-server，取代原来的关闭文件 [@copyberry](https://github.com/copyberry)  
  - [#43315](https://github.com/openai/codex/pull/43315)  在执行操作前确保会话标签解析到唯一会话 [@copyberry](https://github.com/copyberry)  
  - [#43325](https://github.com/openai/codex/pull/43325)  对 JSON 模式的对象键排序，确保 Cargo 和 Bazel 输出一致 [@copyberry](https://github.com/copyberry)  
  - [#43330](https://github.com/openai/codex/pull/43330)  在恢复或派生远程任务时保留已保存的权限 [@copyberry](https://github.com/copyberry)  
  - [#43340](https://github.com/openai/codex/pull/43340)  支持在 TUI 中选择远程命名权限配置方案 [@copyberry](https://github.com/copyberry)  
  - [#43352](https://github.com/openai/codex/pull/43352)  添加需要主动启用的 MCP 用户验证传输功能 [@copyberry](https://github.com/copyberry)  
  - [#43355](https://github.com/openai/codex/pull/43355)  让 App Server 为 CLI 派生会话解析隐式模型设置 [@copyberry](https://github.com/copyberry)  
  - [#43359](https://github.com/openai/codex/pull/43359)  在 TUI 状态中显示服务器的模型提供商 ID [@copyberry](https://github.com/copyberry)  
  - [#43360](https://github.com/openai/codex/pull/43360)  使用 app-server 元数据恢复 TUI 会话 [@copyberry](https://github.com/copyberry)  
  - [#43376](https://github.com/openai/codex/pull/43376)  将打开会话恢复选择器和更改目录的操作推迟到新的 TUI 调用栈中执行 [@copyberry](https://github.com/copyberry)  
  - [#43408](https://github.com/openai/codex/pull/43408)  在 Guardian v2 分类过程中避免等待 WebSocket 连接 [@copyberry](https://github.com/copyberry)  
  - [#43419](https://github.com/openai/codex/pull/43419)  在 TUI 恢复和派生会话的测试夹具中初始化 `cwd` [@copyberry](https://github.com/copyberry)  
  - [#43421](https://github.com/openai/codex/pull/43421)  移除 app-server 的 README 及贡献者指南中对它的引用 [@copyberry](https://github.com/copyberry)  
  - [#43423](https://github.com/openai/codex/pull/43423)  从 `AGENTS.md` 中移除更新 app-server 文档的要求 [@copyberry](https://github.com/copyberry)  
  - [#43426](https://github.com/openai/codex/pull/43426)  在 Guardian 历史记录测试中处理 Luna HTTP 请求 [@copyberry](https://github.com/copyberry)  
  - [#43428](https://github.com/openai/codex/pull/43428)  将身份验证变更通知主动启用此功能的 stdio MCP 服务器 [@copyberry](https://github.com/copyberry)  
  - [#43432](https://github.com/openai/codex/pull/43432)  通过扩展程序决策 API 处理审批 [@copyberry](https://github.com/copyberry)  
  - [#43442](https://github.com/openai/codex/pull/43442)  保持 Guardian 审查证据一致，并拒绝已失效的审批 [@copyberry](https://github.com/copyberry)  
  - [#43444](https://github.com/openai/codex/pull/43444)  固定 V8 发布清单，并防止替换已发布的版本 [@copyberry](https://github.com/copyberry)  
  - [#43447](https://github.com/openai/codex/pull/43447)  通过共享的审批决策路径处理 MCP 引导式提取请求 [@copyberry](https://github.com/copyberry)  
  - [#43454](https://github.com/openai/codex/pull/43454)  为 shell 快照捕获指标添加诊断标签 [@copyberry](https://github.com/copyberry)  
  - [#43456](https://github.com/openai/codex/pull/43456)  在模型切换测试中，等待线程空闲后再回滚 [@copyberry](https://github.com/copyberry)  
  - [#43458](https://github.com/openai/codex/pull/43458)  集中管理 Guardian 上下文模式和检查点策略 [@copyberry](https://github.com/copyberry)  
  - [#43462](https://github.com/openai/codex/pull/43462)  移除旧版 Guardian 审批审查路径 [@copyberry](https://github.com/copyberry)  
  - [#43472](https://github.com/openai/codex/pull/43472)  按接受顺序恢复缺失的 Guardian 根指令 [@copyberry](https://github.com/copyberry)  
  - [#43478](https://github.com/openai/codex/pull/43478)  在独立派生会话中保留继承的 Guardian 指令 [@copyberry](https://github.com/copyberry)  
  - [#43490](https://github.com/openai/codex/pull/43490)  通过 `guardian_review` 提供共享的 Guardian 审查器辅助函数 [@copyberry](https://github.com/copyberry)  
  - [#43491](https://github.com/openai/codex/pull/43491)  在多智能体 v2 环境上下文中纳入已卸载的子智能体 [@copyberry](https://github.com/copyberry)  
  - [#43494](https://github.com/openai/codex/pull/43494)  读取归档运行记录时只读取所请求线程的记录 [@copyberry](https://github.com/copyberry)  
  - [#43495](https://github.com/openai/codex/pull/43495)  允许内部会话从选定的历史记录派生 [@copyberry](https://github.com/copyberry)  
  - [#43504](https://github.com/openai/codex/pull/43504)  在 Unix PID 后端中将僵尸进程视为非活动进程 [@copyberry](https://github.com/copyberry)  
  - [#43513](https://github.com/openai/codex/pull/43513)  在环境元数据中提供稳定的执行器构建标识 [@copyberry](https://github.com/copyberry)  
  - [#43519](https://github.com/openai/codex/pull/43519)  将 app-server、exec 和 TUI 的 `recursion_limit` 设为 256 [@copyberry](https://github.com/copyberry)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.154.0)  

-    2026-09-08  

<a name="section-336"></a>

###   Codex App  26.903   

<a name="新功能"></a>

<a name="section-337"></a>

### 新功能

  - 您现在可以自定义快捷键，用默认浏览器打开网页链接。 
  - 文件差异视图新增了打开方式 > 新标签页选项，您可以在应用中打开源文件并跳转到所选行。 

<a name="性能改进和问题修复"></a>

<a name="section-338"></a>

### 性能改进和问题修复

  - 重新打开聊天或在聊天恢复期间发送消息时，聊天恢复更可靠，应用响应也更快。 
  - 修复了聊天记录恢复后，后续消息重复显示的问题。 

-    2026-09-08  

<a name="section-339"></a>

###   ChatGPT iOS 版  1.2026.244   

<a name="新功能"></a>

<a name="section-340"></a>

### 新功能

  - 在编辑器中使用 `@` 提及即可直接引用其他任务。 
  - 您可以实时回答 Codex 提出的问题。Codex 会继续工作，您的草稿也会保留。 
  - 浏览文件时，您可以返回上一页、打开最近查看的文件，也可以从上次阅读的位置继续。 
  - 创建工作树时，您可以选择起始分支，也可以将当前的本地更改包含在新工作树中。 
  - 在 iOS 26 上，工作树设置现在可以在后台继续，您可以通过实时活动查看进度。 

<a name="改进和问题修复"></a>

<a name="section-341"></a>

### 改进和问题修复

  - 语音功能现在会使用您选择的模型和推理强度。 
  - 恢复了委派任务中缺失的消息，并修复了在关联任务之间跳转时出现的问题。 
  - 代码审查现在能更稳定地完成，不会再出现活动重复或审查一直停留在运行状态的问题。 
  - 修复了从排队发送消息切换为引导当前任务时应用崩溃或旧消息滞留在队列中的问题。 
  - 提高了重新连接的可靠性，服务暂时中断时也会保留设备配对关系。 
  - 修复了插件技能在编辑器建议中重复出现的问题。 

-    2026-09-05  

<a name="section-342"></a>

###   Codex MCP 服务器已移除   

`codex mcp-server` 命令和独立的 `codex-mcp-server` 可执行文件于 2026 年 8 月 24 日被标记为弃用，现已移除。如果您的集成会调用其中任意一项，请先更新集成，再升级 Codex。

开发集成时，请使用 [Codex App Server](app-server.md) 。app-server 命令仍处于实验阶段，尚不支持生产工作负载。

详情请参阅[迁移指南](mcp-server.md) 。Codex 仍支持[连接到外部 MCP 服务器](extend/mcp.md) ，您可以使用 `codex mcp` 建立连接。

-    2026-09-04  

<a name="section-343"></a>

###   Codex CLI 0.153.4   

````
$ npm install -g @openai/codex@0.153.4
````

查看详情  

<a name="错误修复"></a>

<a name="section-344"></a>

## 错误修复

  - 修复了内置模型选择器不显示 Astra 的问题。未显式配置模型时，内置默认模型现为 Astra。（[#42874](https://github.com/openai/codex/pull/42874) ） 
  - 更新了 Astra 的指导说明，明确要求仅在当前会话中可使用相应工具时才进行异步提问。（[#42878](https://github.com/openai/codex/pull/42878) ） 

<a name="更新日志"></a>

<a name="section-345"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.3...rust-v0.153.4](https://github.com/openai/codex/compare/rust-v0.153.3...rust-v0.153.4) 

  - [#42874](https://github.com/openai/codex/pull/42874)  [0.153 热修复] 在内置模型选择器中显示 Astra [@rhan-oai](https://github.com/rhan-oai)  
  - [#42878](https://github.com/openai/codex/pull/42878)  [0.153 热修复] 在 Astra 的指导说明中明确异步提问的前提是相应工具可用 [@rhan-oai](https://github.com/rhan-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.153.4)  

-    2026-09-04  

<a name="section-346"></a>

###   Codex CLI 0.153.3   

````
$ npm install -g @openai/codex@0.153.3
````

查看详情  

<a name="新功能"></a>

<a name="section-347"></a>

## 新功能

  - 使用 Mantle 和 Runtime 的全球或美国路由时，现在可以在 Amazon Bedrock 模型选择器中选择 GPT-6-Astra。（[#42805](https://github.com/openai/codex/pull/42805) ） 

<a name="错误修复"></a>

<a name="section-348"></a>

## 错误修复

  - 修正了 GPT-6-Astra 关于异步提出澄清问题的指引，明确应使用受支持的工具，并说明该工具仅接受文本。（[#42809](https://github.com/openai/codex/pull/42809) ） 

<a name="更新日志"></a>

<a name="section-349"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.2...rust-v0.153.3](https://github.com/openai/codex/compare/rust-v0.153.2...rust-v0.153.3) 

  - [#42805](https://github.com/openai/codex/pull/42805)  [0.153 热修复] 将 GPT-6-Astra 添加到 Amazon Bedrock 模型目录 [@celia-oai](https://github.com/celia-oai)  
  - [#42809](https://github.com/openai/codex/pull/42809)  [0.153 热修复] 更新 Astra 的异步提问指引 [@rhan-oai](https://github.com/rhan-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.153.3)  

-    2026-09-03  

<a name="section-350"></a>

###   Codex CLI 0.153.2   

````
$ npm install -g @openai/codex@0.153.2
````

查看详情  

<a name="问题修复"></a>

<a name="section-351"></a>

## 问题修复

  - 修正了 GPT-6-Astra Fast 档位的说明，将“1.5 倍”改为“2 倍速度，用量增加”。此更改仅涉及显示文本，不影响请求的实际运行方式。（[#42632](https://github.com/openai/codex/pull/42632) ） 

<a name="更新日志"></a>

<a name="section-352"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.1...rust-v0.153.2](https://github.com/openai/codex/compare/rust-v0.153.1...rust-v0.153.2) 

  - [#42632](https://github.com/openai/codex/pull/42632)  修正 0.153.2 中 GPT-6-Astra Fast 档位的说明 [@anp-oai](https://github.com/anp-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.153.2)  

-    2026-09-03  

<a name="section-353"></a>

###   Codex CLI 0.153.1   

````
$ npm install -g @openai/codex@0.153.1
````

查看详情  

<a name="新功能"></a>

<a name="section-354"></a>

## 新功能

  - 现可通过 API 配置 GPT-6-Astra。这不会更改默认模型，GPT-6-Astra 也不会出现在模型选择器中。（[#42605](https://github.com/openai/codex/pull/42605) ） 

<a name="更新日志"></a>

<a name="section-355"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.153.1](https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.153.1) 

  - [#42605](https://github.com/openai/codex/pull/42605)  将 GPT-6-Astra 模型目录回移至 0.153 [@anp-oai](https://github.com/anp-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.153.1)  

-    2026-09-03  

<a name="section-356"></a>

###   Codex CLI 0.153.0   

````
$ npm install -g @openai/codex@0.153.0
````

查看详情  

<a name="新功能"></a>

<a name="section-357"></a>

## 新功能

  - Vim 模式现支持使用 `u` 撤销、使用 `Ctrl+R` 重做，并保留完整草稿，包括粘贴的内容和附件。（[#41941](https://github.com/openai/codex/pull/41941) 、[#42140](https://github.com/openai/codex/pull/42140) ） 
  - 插件 CLI 支持列出、安装和移除来自远程市场的插件。（[#42150](https://github.com/openai/codex/pull/42150) ） 
  - 设置 `tui.auto_recap = false` 可禁用自动回顾，同时仍可手动使用 `/recap`。（[#42101](https://github.com/openai/codex/pull/42101) ） 
  - TUI 历史记录会显示完整补丁、发送到后台终端的输入，并逐条显示已完成的命令。（[#41893](https://github.com/openai/codex/pull/41893) 、[#42107](https://github.com/openai/codex/pull/42107) ） 
  - 在约 5 小时的用量窗口内，当剩余额度不足一半时，Plus 和 Team 用户会比以往更早收到提醒。（[#42142](https://github.com/openai/codex/pull/42142) ） 

<a name="错误修复"></a>

<a name="section-358"></a>

## 错误修复

  - 与外部 App Server 的连接断开后，TUI 会话会自动重新连接，并保留草稿和对话记录。状态不确定或仍在队列中的提交会继续暂停，等待审查。（[#41911](https://github.com/openai/codex/pull/41911) 、[#41916](https://github.com/openai/codex/pull/41916) 、[#41918](https://github.com/openai/codex/pull/41918) ） 
  - 在完全访问权限下，仅需确认的操作会跳过 Guardian 审查。用户审批模式会跳过 Guardian 的后台评分和预热。敏感操作检查和用户输入请求仍按原有方式处理。（[#42147](https://github.com/openai/codex/pull/42147) 、[#42256](https://github.com/openai/codex/pull/42256) ） 
  - 压缩上下文或重启后，Guardian 审查历史记录仍会保留。用户派生线程时也会保留这些记录。历史记录的保留遵循回滚边界，子智能体的历史记录单独保存。（[#41879](https://github.com/openai/codex/pull/41879) 、[#42065](https://github.com/openai/codex/pull/42065) ） 
  - 已记住的 MCP 工具审批仅适用于所选应用账户。在 macOS 上，通过相对路径启动 MCP 可执行文件也更加可靠。（[#42133](https://github.com/openai/codex/pull/42133) 、[#42117](https://github.com/openai/codex/pull/42117) ） 
  - 压缩运行记录时会一并压缩共享历史记录。使用 `codex exec resume` 按工作目录选择运行记录时，也可处理已压缩的记录。通过符号链接访问会话根目录时，也可正常派生线程。（[#42039](https://github.com/openai/codex/pull/42039) 、[#42135](https://github.com/openai/codex/pull/42135) ） 

<a name="配置和-api-更新"></a>

<a name="section-359"></a>

## 配置和 API 更新

  - App Server 线程元数据包含可为空的 `model` 和 `reasoningEffort` 字段。如果模型目录启用了相应功能，可通过 `request_user_input_async` 异步提出结构化问题。（[#42151](https://github.com/openai/codex/pull/42151) 、[#42178](https://github.com/openai/codex/pull/42178) ） 
  - `tui.disable_paste_burst` 取代了原有的顶层设置。未指定新设置时，仍可使用原有设置。（[#41976](https://github.com/openai/codex/pull/41976) ） 
  - 新增 `features.context_management.experimental_mode` 配置，默认禁用。对于使用 Codex 后端且符合条件的 ChatGPT Plus、Pro 或 Pro Lite 会话，启用此配置后即可使用 Token 预算上下文、历史笔记和 `new_context` 工具。此配置仍不适用于使用 API 密钥的会话、自定义提供商和临时结构化线程。（[#42385](https://github.com/openai/codex/pull/42385) ） 

<a name="更新日志"></a>

<a name="section-360"></a>

## 更新日志

[完整更新日志](https://github.com/openai/codex/compare/rust-v0.152.1...rust-v0.153.0) 

  - [#41870](https://github.com/openai/codex/pull/41870)  在 Guardian 审查中使用共享的对话记录收集逻辑 
  - [#41879](https://github.com/openai/codex/pull/41879)  在上下文压缩前后保留 Guardian 审查证据 
  - [#41884](https://github.com/openai/codex/pull/41884)  新增准备固定版本原生语音源码的流程 
  - [#41890](https://github.com/openai/codex/pull/41890)  新增原生语音依赖项的构建规则 
  - [#41892](https://github.com/openai/codex/pull/41892)  为事件流保留 MCP 客户端 
  - [#41893](https://github.com/openai/codex/pull/41893)  逐条显示成功执行的 TUI 命令 
  - [#41894](https://github.com/openai/codex/pull/41894)  修复 Windows 原生语音依赖项的构建问题 
  - [#41897](https://github.com/openai/codex/pull/41897)  为管理语音辅助程序的生命周期提供基础支持 
  - [#41899](https://github.com/openai/codex/pull/41899)  在任务卸载后保持 MCP 事件订阅有效 
  - [#41901](https://github.com/openai/codex/pull/41901)  在空唤醒轮次后加载限定范围的上下文 
  - [#41902](https://github.com/openai/codex/pull/41902)  支持管理已安装语音主机的生命周期 
  - [#41906](https://github.com/openai/codex/pull/41906)  新增 MCP 事件流管理器 
  - [#41908](https://github.com/openai/codex/pull/41908)  归档线程时避免扫描已归档的运行记录 
  - [#41909](https://github.com/openai/codex/pull/41909)  转换权限时考虑执行器的路径上下文 
  - [#41911](https://github.com/openai/codex/pull/41911)  在 App Server 断开连接后保留 TUI 草稿 
  - [#41912](https://github.com/openai/codex/pull/41912)  在运行历史记录中持久保存响应的 Token 用量 
  - [#41913](https://github.com/openai/codex/pull/41913)  状态行隐藏时保留 TUI 状态计时 
  - [#41915](https://github.com/openai/codex/pull/41915)  将配置模式生成器移至专用 crate 
  - [#41916](https://github.com/openai/codex/pull/41916)  自动重新连接 TUI 的 App Server 会话 
  - [#41917](https://github.com/openai/codex/pull/41917)  从空白编辑器打开智能体概览 
  - [#41918](https://github.com/openai/codex/pull/41918)  在 TUI 重新连接后恢复智能体导航 
  - [#41923](https://github.com/openai/codex/pull/41923)  允许为每个现有实时通话单独设置旁路端点 
  - [#41924](https://github.com/openai/codex/pull/41924)  在 Core 中记录实时对话历史 
  - [#41925](https://github.com/openai/codex/pull/41925)  测试在整个代码仓库中查找 Rust 格式化工具的机制 
  - [#41928](https://github.com/openai/codex/pull/41928)  在权限预审批中使用执行器的路径上下文 
  - [#41929](https://github.com/openai/codex/pull/41929)  在重新连接测试中直接打开智能体概览 
  - [#41933](https://github.com/openai/codex/pull/41933)  统一已配置沙盒策略的报告方式 
  - [#41934](https://github.com/openai/codex/pull/41934)  在代码模式中省略过小的 WAV 输出 
  - [#41936](https://github.com/openai/codex/pull/41936)  将失败的 Guardian 审查附加到诊断报告中 
  - [#41937](https://github.com/openai/codex/pull/41937)  限制后台终端输入的预览范围 
  - [#41938](https://github.com/openai/codex/pull/41938)  在退出摘要中更清楚地说明如何恢复会话 
  - [#41940](https://github.com/openai/codex/pull/41940)  在选择回溯位置时保留对话记录的布局缓存 
  - [#41941](https://github.com/openai/codex/pull/41941)  为 TUI 编辑器新增 Vim 撤销功能 
  - [#41944](https://github.com/openai/codex/pull/41944)  上报 ChatGPT 会话每轮的成本遥测数据 
  - [#41946](https://github.com/openai/codex/pull/41946)  扩大扩展程序权限的回归测试覆盖范围 
  - [#41949](https://github.com/openai/codex/pull/41949)  新增用于协调插件状态的 App Server API 
  - [#41950](https://github.com/openai/codex/pull/41950)  改进嵌套工具调用和 exec 进程的追踪 
  - [#41953](https://github.com/openai/codex/pull/41953)  对精选插件强制执行市场来源策略 
  - [#41974](https://github.com/openai/codex/pull/41974)  按 App Server 模式跟踪 TUI 启动情况 
  - [#41976](https://github.com/openai/codex/pull/41976)  将 `disable_paste_burst` 移至 `[tui]` 下 
  - [#41980](https://github.com/openai/codex/pull/41980)  保留响应的原始用量元数据 
  - [#42003](https://github.com/openai/codex/pull/42003)  在轮次分析中报告轮次的触发因素和来源 
  - [#42031](https://github.com/openai/codex/pull/42031)  共用 Guardian 用户消息保留逻辑 
  - [#42033](https://github.com/openai/codex/pull/42033)  改进 Guardian 报告的诊断信息 
  - [#42039](https://github.com/openai/codex/pull/42039)  压缩运行记录时一并压缩共享历史记录 
  - [#42043](https://github.com/openai/codex/pull/42043)  为 Codex 主目录大小指标添加压缩状态标签 
  - [#42047](https://github.com/openai/codex/pull/42047)  为应用添加按账户配置的审批设置 
  - [#42054](https://github.com/openai/codex/pull/42054)  调用应用工具时使用显式指定的账户选择器 
  - [#42056](https://github.com/openai/codex/pull/42056)  在 MCP 工具审批中遵循应用关联设置 
  - [#42065](https://github.com/openai/codex/pull/42065)  在线程重建时保留 Guardian 历史记录 
  - [#42066](https://github.com/openai/codex/pull/42066)  移除部分核心测试用例 
  - [#42068](https://github.com/openai/codex/pull/42068)  通过 macOS CLI 捆绑包识别独立安装的版本 
  - [#42069](https://github.com/openai/codex/pull/42069)  移除重复覆盖相同功能的测试 
  - [#42071](https://github.com/openai/codex/pull/42071)  识别由 Vite+ 管理的 Codex 安装 
  - [#42076](https://github.com/openai/codex/pull/42076)  统一 Guardian 上下文各部分的收集逻辑 
  - [#42082](https://github.com/openai/codex/pull/42082)  将嵌套 REPL 审查关联到对应的工具调用 
  - [#42085](https://github.com/openai/codex/pull/42085)  集中处理 Guardian 上下文的组装逻辑 
  - [#42086](https://github.com/openai/codex/pull/42086)  将 Guardian 审查关联到对应的 OpenAI 应用工具 
  - [#42094](https://github.com/openai/codex/pull/42094)  记录 Windows MXC 的可用性 
  - [#42096](https://github.com/openai/codex/pull/42096)  提高慢速网络下诊断报告上传的可靠性 
  - [#42100](https://github.com/openai/codex/pull/42100)  在远程站点和捆绑插件之间，优先使用远程站点 
  - [#42101](https://github.com/openai/codex/pull/42101)  添加用于禁用自动回顾的 TUI 设置 
  - [#42102](https://github.com/openai/codex/pull/42102)  将用于 OTEL 追踪的 WebSocket 提取到可复用的 crate 中 
  - [#42104](https://github.com/openai/codex/pull/42104)  在智能体指挥中心显示最近的会话 
  - [#42107](https://github.com/openai/codex/pull/42107)  在 TUI 历史记录中显示完整补丁和终端输入 
  - [#42109](https://github.com/openai/codex/pull/42109)  格式化整个代码仓库中的 Python 脚本 
  - [#42110](https://github.com/openai/codex/pull/42110)  将捆绑的清理钩子视为内置钩子 
  - [#42113](https://github.com/openai/codex/pull/42113)  在 exec 安全检查中应用远程平台语义 
  - [#42114](https://github.com/openai/codex/pull/42114)  在 `PluginsManager` 中集中处理远程插件变更 
  - [#42117](https://github.com/openai/codex/pull/42117)  修复 macOS 上通过相对路径启动 MCP 服务器的问题 
  - [#42118](https://github.com/openai/codex/pull/42118)  改进 TUI 中钩子活动的显示方式 
  - [#42121](https://github.com/openai/codex/pull/42121)  支持在轮次进行期间更改负责审批的审查者 
  - [#42123](https://github.com/openai/codex/pull/42123)  保留本地文件链接的描述性标签 
  - [#42126](https://github.com/openai/codex/pull/42126)  在插件目录测试辅助程序中忽略非 JSON 文件 
  - [#42128](https://github.com/openai/codex/pull/42128)  为在多个 MCP 连接间协调 OAuth 刷新做好准备 
  - [#42132](https://github.com/openai/codex/pull/42132)  在补充元数据时限制 Git 根目录的查找范围 
  - [#42133](https://github.com/openai/codex/pull/42133)  将会话中的 MCP 审批限定在对应的应用账户关联范围内 
  - [#42134](https://github.com/openai/codex/pull/42134)  在 MCP 审批的引导式提取请求中包含应用关联元数据 
  - [#42135](https://github.com/openai/codex/pull/42135)  支持从通过符号链接访问的会话根目录派生线程 
  - [#42137](https://github.com/openai/codex/pull/42137)  为符合条件的轮次预热 shell 快照 
  - [#42140](https://github.com/openai/codex/pull/42140)  为 Vim 编辑器历史记录添加重做支持 
  - [#42142](https://github.com/openai/codex/pull/42142)  为 Plus 和 Team 套餐提前发出速率限制提醒 
  - [#42144](https://github.com/openai/codex/pull/42144)  添加 Guardian V2 分析事件 
  - [#42146](https://github.com/openai/codex/pull/42146)  在执行器上下文中处理权限请求 
  - [#42147](https://github.com/openai/codex/pull/42147)  在完全访问权限下跳过 Guardian 审查 
  - [#42149](https://github.com/openai/codex/pull/42149)  根据合并后的配置升级 Git 市场 
  - [#42150](https://github.com/openai/codex/pull/42150)  在插件 CLI 中支持远程市场 
  - [#42151](https://github.com/openai/codex/pull/42151)  在 App Server 线程元数据中提供模型设置 
  - [#42161](https://github.com/openai/codex/pull/42161)  将工具的 JSON Schema 代码拆分为职责明确的模块 
  - [#42164](https://github.com/openai/codex/pull/42164)  在应用工具分析中记录结果来源 
  - [#42173](https://github.com/openai/codex/pull/42173)  在网络要求中支持标头注入 
  - [#42174](https://github.com/openai/codex/pull/42174)  添加可缓存的 Bazel App Server 模式包 
  - [#42178](https://github.com/openai/codex/pull/42178)  添加结构化异步用户输入请求 
  - [#42256](https://github.com/openai/codex/pull/42256)  在用户审批模式下跳过 Guardian 评分 
  - [#42385](https://github.com/openai/codex/pull/42385)  支持启用实验性上下文管理功能 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.153.0)  

-    2026-09-02  

<a name="section-361"></a>

###   Codex App  26.901   

包含截至 2026 年 9 月 5 日的更新。

<a name="性能改进和问题修复"></a>

<a name="section-362"></a>

### 性能改进和问题修复

  - 修复了刷新设置时模型选择器意外关闭的问题。 
  - 现在会分别提示反馈提交成功和诊断数据上传失败这两种状态。 
  - 修复了主机变更后重新打开远程聊天时聊天卡住的问题。 
  - 应用重启后会保留自动连接 SSH 主机的偏好设置。 

-    2026-09-01  

<a name="section-363"></a>

###   ChatGPT iOS 版  1.2026.237   

<a name="新功能"></a>

<a name="section-364"></a>

### 新功能

  - 现在，所有已连接的主机（包括 Windows 和 Linux 主机）都支持附件，您也可以从照片图库中添加视频。 
  - 长按附件按钮即可添加最近的照片。 
  - 新增的“优先”视图会在任务列表顶部显示正在运行的任务、未读更新以及等待您回复的任务。 
  - 排队中的提示现在会与已连接的主机同步。您仍可编辑这些提示，即使应用在后台运行，这些提示也会照常发送。 
  - 对于长时间运行的任务，您现在可以实时查看任务已运行多久。 
  - 现在可以从任务菜单复制线程 ID。 

<a name="改进和问题修复"></a>

<a name="section-365"></a>

### 改进和问题修复

  - 任务列表的加载和整理更快、更可靠。按日期分组更简单，列表卡顿或项目消失的情况也更少了。 
  - 重新连接现在更可靠，修复了发送状态卡住、审批请求缺失以及任务动态未及时刷新的问题。 
  - 长回复逐步显示时，画面更连贯。 
  - 即使侧边聊天已无法重新连接，您仍可查看其中的消息，直到您主动关闭这些消息。 

-    2026-09-01  

<a name="section-366"></a>

###   Codex CLI 0.152.1   

````
$ npm install -g @openai/codex@0.152.1
````

查看详情  

<a name="错误修复"></a>

<a name="section-367"></a>

## 错误修复

  - Guardian 在审查审批请求时，现会遵循通过模型元数据提供的 Node REPL 策略。 

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.152.0...rust-v0.152.1](https://github.com/openai/codex/compare/rust-v0.152.0...rust-v0.152.1) 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.152.1)  

-    2026-09-01  

<a name="section-368"></a>

###   Codex CLI 0.152.0   

````
$ npm install -g @openai/codex@0.152.0
````

查看详情  

<a name="新功能"></a>

<a name="section-369"></a>

## 新功能

  - 在 Vim 模式下，可使用 `/` 和 `?` 在草稿中搜索。匹配项会高亮显示，可使用 `n` 和 `N` 继续在匹配项之间跳转。（[#41586](https://github.com/openai/codex/pull/41586) ） 
  - 速率限制横幅提供查看用量、管理额度、重置限制和管理套餐的操作选项。（[#41742](https://github.com/openai/codex/pull/41742) ） 
  - 终端界面和 `codex exec` 会显示凭据刷新进度，包括 Amazon Bedrock 的重新身份验证进度。（[#41239](https://github.com/openai/codex/pull/41239) ） 
  - MCP 服务器名称可以包含 `:`、`@`、`/` 和 `.`，因此在 CLI 命令和身份验证流程中均可使用包名格式的名称。（[#41700](https://github.com/openai/codex/pull/41700) ） 
  - 每个 MCP 工具都支持单独配置 `output_token_limit`，恢复会话前后的截断行为保持一致。（[#41421](https://github.com/openai/codex/pull/41421) ） 
  - App Server 客户端可以配置 `thread/shellCommand` 的超时时间，也可以将其设为超过一小时。（[#41384](https://github.com/openai/codex/pull/41384) ） 

<a name="问题修复"></a>

<a name="section-370"></a>

## 问题修复

  - 启用 Vim 的编辑器现在会以插入模式开始新草稿，提交消息或发出斜杠命令后也是如此。（[#41921](https://github.com/openai/codex/pull/41921) ）

  - 自动审批审查可以保留更长的消息和更长的对话记录。（[#41931](https://github.com/openai/codex/pull/41931) ）

  - 自动审批审查在历史记录压缩后仍会保留用户指令、回答和有效授权。（[#41660](https://github.com/openai/codex/pull/41660) 、[#41846](https://github.com/openai/codex/pull/41846) 、[#41852](https://github.com/openai/codex/pull/41852) ）

  - 恢复线程时，如果未提供工作目录，则使用该线程已保存的工作目录。更新客户端元数据时会保留文件系统权限。（[#41567](https://github.com/openai/codex/pull/41567) 、[#41464](https://github.com/openai/codex/pull/41464) ）

  - 刷新缓存或远程插件发生变更时，MCP 工具仍然可用。重试身份验证时会使用辅助程序提供的最新请求头。（[#41336](https://github.com/openai/codex/pull/41336) 、[#41344](https://github.com/openai/codex/pull/41344) 、[#41396](https://github.com/openai/codex/pull/41396) 、[#41400](https://github.com/openai/codex/pull/41400) ）

  - 打开模型选择器时，会刷新可用模型列表，同时保留当前高亮的选项。（[#41467](https://github.com/openai/codex/pull/41467) ）

  - 修复了使用 Microsoft Store 版 PowerShell 时的 Windows 沙盒执行问题、子进程因终端查询而挂起的问题，以及旧版 JediTerm 终端中与光标相关的显示异常。（[#41227](https://github.com/openai/codex/pull/41227) 、[#41436](https://github.com/openai/codex/pull/41436) 、[#41673](https://github.com/openai/codex/pull/41673) ）

  - 云任务请求会拒绝不受信任的后端 URL 并禁用重定向，以保护已保存的凭据。（[#41403](https://github.com/openai/codex/pull/41403) ）

<a name="维护工作"></a>

<a name="section-371"></a>

## 维护工作

  - 计划工具默认禁用。要启用该工具，请设置 `tools.update_plan.enabled = true`。（[#41744](https://github.com/openai/codex/pull/41744) ） 
  - 插件推荐在启动期间就开始加载，减少了首轮交互前的等待时间。（[#41375](https://github.com/openai/codex/pull/41375) ） 

<a name="更新日志"></a>

<a name="section-372"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.151.0...rust-v0.152.0](https://github.com/openai/codex/compare/rust-v0.151.0...rust-v0.152.0) 

  - [#41210](https://github.com/openai/codex/pull/41210)  根据模型元数据启用时钟工具 [@copyberry](https://github.com/copyberry)  
  - [#41215](https://github.com/openai/codex/pull/41215)  在后续审查前轮换 Guardian 上下文 [@copyberry](https://github.com/copyberry)  
  - [#41218](https://github.com/openai/codex/pull/41218)  在 TUI 中复用带链接的工具提及解析逻辑 [@copyberry](https://github.com/copyberry)  
  - [#41219](https://github.com/openai/codex/pull/41219)  在确认远程注册冲突后重试 [@copyberry](https://github.com/copyberry)  
  - [#41221](https://github.com/openai/codex/pull/41221)  在 Guardian 审查上下文轮换时遵循每轮的 Token 预算 [@copyberry](https://github.com/copyberry)  
  - [#41223](https://github.com/openai/codex/pull/41223)  为 `project/list` 添加按时间由近及远排序的功能 [@copyberry](https://github.com/copyberry)  
  - [#41226](https://github.com/openai/codex/pull/41226)  将 Guardian 审查会话测试移至单独的文件 [@copyberry](https://github.com/copyberry)  
  - [#41227](https://github.com/openai/codex/pull/41227)  使用兼容的 PowerShell 执行需要提升权限的 Windows 沙盒命令 [@copyberry](https://github.com/copyberry)  
  - [#41230](https://github.com/openai/codex/pull/41230)  对未经身份验证的插件读取操作实施应用路由策略 [@copyberry](https://github.com/copyberry)  
  - [#41231](https://github.com/openai/codex/pull/41231)  为已加载的插件缓存添加监测 [@copyberry](https://github.com/copyberry)  
  - [#41232](https://github.com/openai/codex/pull/41232)  在环境上下文中提供 PowerShell 版本 [@copyberry](https://github.com/copyberry)  
  - [#41235](https://github.com/openai/codex/pull/41235)  对历史备注后端返回的错误信息进行安全处理 [@copyberry](https://github.com/copyberry)  
  - [#41239](https://github.com/openai/codex/pull/41239)  显示模型提供商的身份验证恢复进度 [@copyberry](https://github.com/copyberry)  
  - [#41243](https://github.com/openai/codex/pull/41243)  为 sleep 工具添加可配置的启用条件 [@copyberry](https://github.com/copyberry)  
  - [#41250](https://github.com/openai/codex/pull/41250)  在实时连接元数据中包含线程来源 [@copyberry](https://github.com/copyberry)  
  - [#41260](https://github.com/openai/codex/pull/41260)  由历史记录后端强制实施工具输出预算限制 [@copyberry](https://github.com/copyberry)  
  - [#41285](https://github.com/openai/codex/pull/41285)  根据操作注册表检查按键映射冲突 [@copyberry](https://github.com/copyberry)  
  - [#41292](https://github.com/openai/codex/pull/41292)  将历史备注中的图像传递给模型 [@copyberry](https://github.com/copyberry)  
  - [#41308](https://github.com/openai/codex/pull/41308)  让子智能体沿用根智能体的服务层级 [@copyberry](https://github.com/copyberry)  
  - [#41309](https://github.com/openai/codex/pull/41309)  复用 Guardian 评分时仍执行必需的审查 [@copyberry](https://github.com/copyberry)  
  - [#41313](https://github.com/openai/codex/pull/41313)  将 HTTP 重试退避与过载集成测试解耦 [@copyberry](https://github.com/copyberry)  
  - [#41322](https://github.com/openai/codex/pull/41322)  将要求使用指定模型的 Guardian 审批测试单独列出 [@copyberry](https://github.com/copyberry)  
  - [#41328](https://github.com/openai/codex/pull/41328)  依据保留的权限审查终端输入 [@copyberry](https://github.com/copyberry)  
  - [#41331](https://github.com/openai/codex/pull/41331)  将时钟工具归类为内置控制工具 [@copyberry](https://github.com/copyberry)  
  - [#41336](https://github.com/openai/codex/pull/41336)  捕获绑定时保留缓存的 MCP 工具 [@copyberry](https://github.com/copyberry)  
  - [#41344](https://github.com/openai/codex/pull/41344)  捕获绑定时使用刷新后的 MCP 工具缓存 [@copyberry](https://github.com/copyberry)  
  - [#41349](https://github.com/openai/codex/pull/41349)  为生成的 Responses 输入项分配稳定的 ID [@copyberry](https://github.com/copyberry)  
  - [#41354](https://github.com/openai/codex/pull/41354)  在终端输入审查中拒绝 NUL 字节 [@copyberry](https://github.com/copyberry)  
  - [#41357](https://github.com/openai/codex/pull/41357)  支持压缩共享运行记录的衍生链 [@copyberry](https://github.com/copyberry)  
  - [#41360](https://github.com/openai/codex/pull/41360)  在 App Server 启动时统计 Codex 主目录的空间占用 [@copyberry](https://github.com/copyberry)  
  - [#41364](https://github.com/openai/codex/pull/41364)  测试已压缩共享运行记录的恢复 [@copyberry](https://github.com/copyberry)  
  - [#41365](https://github.com/openai/codex/pull/41365)  将发给用户的异步消息限定为提问 [@copyberry](https://github.com/copyberry)  
  - [#41368](https://github.com/openai/codex/pull/41368)  使 Windows shell 指引与执行器平台保持一致 [@copyberry](https://github.com/copyberry)  
  - [#41375](https://github.com/openai/codex/pull/41375)  在会话启动时预加载插件推荐 [@copyberry](https://github.com/copyberry)  
  - [#41380](https://github.com/openai/codex/pull/41380)  明确主动进行多智能体任务委派的指引 [@copyberry](https://github.com/copyberry)  
  - [#41384](https://github.com/openai/codex/pull/41384)  支持为线程中的 shell 命令配置超时时间 [@copyberry](https://github.com/copyberry)  
  - [#41385](https://github.com/openai/codex/pull/41385)  为 Guardian 的每次分类分配独立的轮次标识 [@copyberry](https://github.com/copyberry)  
  - [#41392](https://github.com/openai/codex/pull/41392)  添加共享的 Guardian 上下文原语 [@copyberry](https://github.com/copyberry)  
  - [#41393](https://github.com/openai/codex/pull/41393)  禁用 unified exec 时仍支持单次 exec 执行 [@copyberry](https://github.com/copyberry)  
  - [#41396](https://github.com/openai/codex/pull/41396)  在远程插件状态变化时刷新运行时 [@copyberry](https://github.com/copyberry)  
  - [#41400](https://github.com/openai/codex/pull/41400)  授权失败后刷新 MCP HTTP 辅助程序提供的请求头 [@copyberry](https://github.com/copyberry)  
  - [#41403](https://github.com/openai/codex/pull/41403)  将云任务凭据的使用范围限制为受信任的源 [@copyberry](https://github.com/copyberry)  
  - [#41413](https://github.com/openai/codex/pull/41413)  优化历史记录条目查找 [@copyberry](https://github.com/copyberry)  
  - [#41416](https://github.com/openai/codex/pull/41416)  为 App Server 通知添加媒体过滤功能 [@copyberry](https://github.com/copyberry)  
  - [#41421](https://github.com/openai/codex/pull/41421)  支持为每个 MCP 工具单独设置输出限制 [@copyberry](https://github.com/copyberry)  
  - [#41422](https://github.com/openai/codex/pull/41422)  添加共用的 Guardian 对话记录收集功能 [@copyberry](https://github.com/copyberry)  
  - [#41424](https://github.com/openai/codex/pull/41424)  在嵌套智能体派生过程中保留上下文基线 [@copyberry](https://github.com/copyberry)  
  - [#41427](https://github.com/openai/codex/pull/41427)  从函数调用输出通知中过滤掉媒体内容 [@copyberry](https://github.com/copyberry)  
  - [#41429](https://github.com/openai/codex/pull/41429)  保留每个轮次最后选定的步骤上下文 [@copyberry](https://github.com/copyberry)  
  - [#41432](https://github.com/openai/codex/pull/41432)  为中断的轮次运行执行器钩子 [@copyberry](https://github.com/copyberry)  
  - [#41435](https://github.com/openai/codex/pull/41435)  允许在子智能体停止时运行内置浏览器清理钩子 [@copyberry](https://github.com/copyberry)  
  - [#41436](https://github.com/openai/codex/pull/41436)  响应 TTY 子进程发出的终端查询 [@copyberry](https://github.com/copyberry)  
  - [#41447](https://github.com/openai/codex/pull/41447)  支持 `openai/elicitation` 表单请求 [@copyberry](https://github.com/copyberry)  
  - [#41448](https://github.com/openai/codex/pull/41448)  明确默认协作模式下的问题处理方式 [@copyberry](https://github.com/copyberry)  
  - [#41449](https://github.com/openai/codex/pull/41449)  重命名 Seatbelt 的只读平台默认策略 [@copyberry](https://github.com/copyberry)  
  - [#41452](https://github.com/openai/codex/pull/41452)  报告代码模式主机请求的耗时 [@copyberry](https://github.com/copyberry)  
  - [#41454](https://github.com/openai/codex/pull/41454)  在执行主机反复发生故障后将目标标记为受阻 [@copyberry](https://github.com/copyberry)  
  - [#41456](https://github.com/openai/codex/pull/41456)  在执行器插件钩子中支持应用目标 [@copyberry](https://github.com/copyberry)  
  - [#41457](https://github.com/openai/codex/pull/41457)  从模型目录获取主动使用多智能体的指令 [@copyberry](https://github.com/copyberry)  
  - [#41461](https://github.com/openai/codex/pull/41461)  从模型目录获取异步用户消息的描述 [@copyberry](https://github.com/copyberry)  
  - [#41464](https://github.com/openai/codex/pull/41464)  更新会话元数据时保留权限 [@copyberry](https://github.com/copyberry)  
  - [#41467](https://github.com/openai/codex/pull/41467)  使用 App Server 提供的模型列表刷新 TUI 模型选择器 [@copyberry](https://github.com/copyberry)  
  - [#41476](https://github.com/openai/codex/pull/41476)  为发布版二进制文件使用 rules_rs 平台 [@copyberry](https://github.com/copyberry)  
  - [#41477](https://github.com/openai/codex/pull/41477)  将内置 Rust 资源整理到资源目录下 [@copyberry](https://github.com/copyberry)  
  - [#41562](https://github.com/openai/codex/pull/41562)  在继续执行目标时保留各轮次之间的承接关系 [@copyberry](https://github.com/copyberry)  
  - [#41567](https://github.com/openai/codex/pull/41567)  从线程持有的设置快照中恢复其工作目录 [@copyberry](https://github.com/copyberry)  
  - [#41569](https://github.com/openai/codex/pull/41569)  加固诊断报告上传机制 [@copyberry](https://github.com/copyberry)  
  - [#41570](https://github.com/openai/codex/pull/41570)  修正主动使用多智能体的指令中的语法错误 [@copyberry](https://github.com/copyberry)  
  - [#41586](https://github.com/openai/codex/pull/41586)  为编辑器添加 Vim 搜索跳转功能 [@copyberry](https://github.com/copyberry)  
  - [#41613](https://github.com/openai/codex/pull/41613)  将 Vim 历史记录测试移至历史记录搜索模块 [@copyberry](https://github.com/copyberry)  
  - [#41630](https://github.com/openai/codex/pull/41630)  更新测试以适配默认启用的 update_plan [@copyberry](https://github.com/copyberry)  
  - [#41660](https://github.com/openai/codex/pull/41660)  在历史记录压缩过程中保留 Guardian 授权 [@copyberry](https://github.com/copyberry)  
  - [#41666](https://github.com/openai/codex/pull/41666)  无需等待 Guardian 即可批准首次 Node REPL 执行 [@copyberry](https://github.com/copyberry)  
  - [#41673](https://github.com/openai/codex/pull/41673)  修复旧版 JediTerm 终端上的光标样式渲染问题 [@copyberry](https://github.com/copyberry)  
  - [#41683](https://github.com/openai/codex/pull/41683)  为环境 MCP 测试设置工作目录 [@copyberry](https://github.com/copyberry)  
  - [#41700](https://github.com/openai/codex/pull/41700)  支持采用包名格式的 MCP 服务器名称 [@copyberry](https://github.com/copyberry)  
  - [#41742](https://github.com/openai/codex/pull/41742)  在 TUI 的速率限制横幅中提供操作选项 [@copyberry](https://github.com/copyberry)  
  - [#41743](https://github.com/openai/codex/pull/41743)  在轮次元数据中标记历史记录摄取请求 [@copyberry](https://github.com/copyberry)  
  - [#41744](https://github.com/openai/codex/pull/41744)  将 update_plan 工具改为由用户主动启用 [@copyberry](https://github.com/copyberry)  
  - [#41803](https://github.com/openai/codex/pull/41803)  允许模型默认启用 Token 预算 [@copyberry](https://github.com/copyberry)  
  - [#41840](https://github.com/openai/codex/pull/41840)  在审批审查中使用异步栈预算 [@copyberry](https://github.com/copyberry)  
  - [#41846](https://github.com/openai/codex/pull/41846)  在压缩过程中保留 Guardian 审查证据 [@copyberry](https://github.com/copyberry)  
  - [#41852](https://github.com/openai/codex/pull/41852)  在压缩过程中保留用户对 Guardian 的回答 [@copyberry](https://github.com/copyberry)  
  - [#41853](https://github.com/openai/codex/pull/41853)  在 API 边界处对会话启动所用的 future 进行装箱 [@copyberry](https://github.com/copyberry)  
  - [#41857](https://github.com/openai/codex/pull/41857)  保留当前历史记录中用户对 Guardian 的回答 [@copyberry](https://github.com/copyberry)  
  - [#41858](https://github.com/openai/codex/pull/41858)  在 Guardian 从历史记录中丢弃过大的图像时保留用户文本 [@copyberry](https://github.com/copyberry)  
  - [#41861](https://github.com/openai/codex/pull/41861)  从 Guardian 审查中排除历史记录扩展工具 [@copyberry](https://github.com/copyberry)  
  - [#41921](https://github.com/openai/codex/pull/41921)  以插入模式开始新的 Vim 草稿 
  - [#41931](https://github.com/openai/codex/pull/41931)  提高 Guardian 对单条消息和对话记录的长度限制 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.152.0)  

<a name="month-2026-08-section"></a>

<a name="month-2026-08"></a>

<a name="section-373"></a>

##  2026年8月 

-    2026-08-31  

<a name="section-374"></a>

###   Codex App  26.831   

<a name="性能改进与问题修复"></a>

<a name="section-375"></a>

### 性能改进与问题修复

  - 修复了在新聊天中粘贴大量文本后聊天会卡住的问题。 
  - 改进了 Windows 上的启动恢复机制，重新连接后会清除已失效的启动错误提示。 
  - 修复了应用窗口隐藏时回复的流式输出会停滞的问题。 

-    2026-08-29  

<a name="section-376"></a>

###   Codex CLI 0.151.0   

````
$ npm install -g @openai/codex@0.151.0
````

查看详情  

<a name="新功能"></a>

<a name="section-377"></a>

## 新功能

  - 现在可以配置从可选 MCP 服务器发现工具时的宽限期（[#41199](https://github.com/openai/codex/pull/41199) ）。 
  - 扩展程序现在可以在 MCP 工具结果传递给模型之前检查或替换这些结果（[#41202](https://github.com/openai/codex/pull/41202) ）。 
  - 插件目录现在会整合各代码仓库的配置，并在报告无效的项目市场时继续显示有效插件（[#41208](https://github.com/openai/codex/pull/41208) ）。 

<a name="错误修复"></a>

<a name="section-378"></a>

## 错误修复

  - 在 TUI 的后续轮次中保留已恢复的权限配置方案，并防止 `/cd` 削弱沙盒限制（[#41192](https://github.com/openai/codex/pull/41192) ）。 
  - 切换模型或回退到其他模型时，现在会根据所用模型正确设置可用工具和推理强度（[#41195](https://github.com/openai/codex/pull/41195) 、[#41206](https://github.com/openai/codex/pull/41206) ）。 
  - 远程沙盒现在会根据执行器实际使用的主目录、操作系统和路径约定来实施限制（[#41196](https://github.com/openai/codex/pull/41196) 、[#41204](https://github.com/openai/codex/pull/41204) 、[#41207](https://github.com/openai/codex/pull/41207) 、[#41209](https://github.com/openai/codex/pull/41209) ）。 
  - 在 app-server 响应中保留 MCP 工具和资源错误的结构化信息（[#41196](https://github.com/openai/codex/pull/41196) ）。 
  - 将嵌套子智能体的 Token 用量计入根目标的预算（[#41183](https://github.com/openai/codex/pull/41183) ）。 
  - 防止在权限状态变化后使用过期的 Guardian 分类结果授权操作（[#41196](https://github.com/openai/codex/pull/41196) ）。 

<a name="维护工作"></a>

<a name="section-379"></a>

## 维护工作

  - 新增了两项遥测，分别用于跟踪升级处理的 stdin 审查和远程执行器的 MCP 发现过程（[#41189](https://github.com/openai/codex/pull/41189) 、[#41205](https://github.com/openai/codex/pull/41205) ）。 
  - 提高了 Guardian WebSocket 测试和核心夹具测试在运行缓慢或并发度高的 CI 环境中的稳定性（[#41191](https://github.com/openai/codex/pull/41191) 、[#41194](https://github.com/openai/codex/pull/41194) ）。 

<a name="更新日志"></a>

<a name="section-380"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.151.0](https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.151.0) 

  - [#41183](https://github.com/openai/codex/pull/41183)  将子智能体的 Token 用量计入根目标的预算 [@copyberry](https://github.com/copyberry)  
  - [#41189](https://github.com/openai/codex/pull/41189)  为 stdin 审查中的大小检查添加遥测 [@copyberry](https://github.com/copyberry)  
  - [#41191](https://github.com/openai/codex/pull/41191)  提高 Guardian WebSocket 测试的稳定性 [@copyberry](https://github.com/copyberry)  
  - [#41192](https://github.com/openai/codex/pull/41192)  在 TUI 会话中保留已恢复的权限配置方案 [@copyberry](https://github.com/copyberry)  
  - [#41193](https://github.com/openai/codex/pull/41193)  报告受远程插件同步影响的能力 [@copyberry](https://github.com/copyberry)  
  - [#41194](https://github.com/openai/codex/pull/41194)  加强核心测试夹具的启动断言 [@copyberry](https://github.com/copyberry)  
  - [#41195](https://github.com/openai/codex/pull/41195)  在 `ToolRouter` 中确定各模型最终使用的工具计划 [@copyberry](https://github.com/copyberry)  
  - [#41196](https://github.com/openai/codex/pull/41196)  改进沙盒、MCP 错误处理和审批结果缓存 [@copyberry](https://github.com/copyberry)  
  - [#41199](https://github.com/openai/codex/pull/41199)  支持配置可选 MCP 服务器的启动宽限期 [@copyberry](https://github.com/copyberry)  
  - [#41202](https://github.com/openai/codex/pull/41202)  允许扩展程序处理 MCP 工具结果 [@copyberry](https://github.com/copyberry)  
  - [#41204](https://github.com/openai/codex/pull/41204)  将执行器的主目录传递到沙盒上下文 [@copyberry](https://github.com/copyberry)  
  - [#41205](https://github.com/openai/codex/pull/41205)  跟踪执行器 MCP 发现过程的遥测数据 [@copyberry](https://github.com/copyberry)  
  - [#41206](https://github.com/openai/codex/pull/41206)  根据模型调整 Ultra 推理的回退逻辑 [@copyberry](https://github.com/copyberry)  
  - [#41207](https://github.com/openai/codex/pull/41207)  将执行器的操作系统信息传递到轮次环境 [@copyberry](https://github.com/copyberry)  
  - [#41208](https://github.com/openai/codex/pull/41208)  在目录请求中遵循各代码仓库的插件配置 [@copyberry](https://github.com/copyberry)  
  - [#41209](https://github.com/openai/codex/pull/41209)  按照执行器的路径语义匹配拒绝读取规则 [@copyberry](https://github.com/copyberry)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.151.0)  

-    2026-08-27  

<a name="section-381"></a>

###   Codex App  26.825   

<a name="性能改进和问题修复"></a>

<a name="section-382"></a>

### 性能改进和问题修复

  - 重命名 SSH 连接时，现在会保留已保存的聊天和项目。 

-    2026-08-27  

<a name="section-383"></a>

###   Codex CLI 0.150.1   

````
$ npm install -g @openai/codex@0.150.1
````

查看详情  

<a name="错误修复"></a>

<a name="section-384"></a>

## 错误修复

  - 远程压缩现在默认将保留的图像计入 Token 预算，并根据需要移除较早的图像。（[#41003](https://github.com/openai/codex/pull/41003) ） 

<a name="更新日志"></a>

<a name="section-385"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.150.1](https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.150.1) 

  - [#41003](https://github.com/openai/codex/pull/41003)  将保留图像计入压缩预算的改动向后移植到 0.150 [@rhan-oai](https://github.com/rhan-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.150.1)  

-    2026-08-26  

<a name="section-386"></a>

###   ChatGPT iOS 版  1.2026.230   

<a name="新功能"></a>

<a name="section-387"></a>

### 新功能

  - 现在可以按任务标题和对话内容搜索已连接主机上的任务。 
  - 编辑器中新增了小型指示器，可用于查看和调整推理强度。 
  - 新增全屏编辑器，方便编写较长的提示词。 
  - 现在可以为 ChatGPT、工作模式和 Codex 远程配置主屏幕快捷方式。 
  - 现在可以按需为选中的回复批注添加评论。 

<a name="改进和问题修复"></a>

<a name="section-388"></a>

### 改进和问题修复

  - 优化了长对话的加载方式，较早的消息会按需加载。 
  - 调整了任务列表的布局、排序和置顶方式，使其与桌面版更一致。 
  - 内嵌可视化内容现在会遵循 iOS 的外观和强调色设置。 

-    2026-08-26  

<a name="section-389"></a>

###   Codex CLI 0.150.0   

````
$ npm install -g @openai/codex@0.150.0
````

查看详情  

<a name="新功能"></a>

<a name="section-390"></a>

## 新功能

  - 在终端中，可使用 `@` 提及其他 Codex 任务，也可让智能体读取任务、创建任务或向任务发送消息。（[#40308](https://github.com/openai/codex/pull/40308) 、[#40315](https://github.com/openai/codex/pull/40315) ） 
  - 使用 `/copy` 时，现在可以选择复制完整回复、单个代码块或块引用。（[#39997](https://github.com/openai/codex/pull/39997) ） 
  - 未命名的终端任务会自动获得能概括内容的标题，`/rename` 则会根据对话推荐一个可编辑的标题。（[#40492](https://github.com/openai/codex/pull/40492) 、[#40495](https://github.com/openai/codex/pull/40495) ） 
  - Markdown 链接在支持的终端中显示为可点击的标签，在其他环境中仍会显示 URL。（[#40471](https://github.com/openai/codex/pull/40471) ） 
  - 可绑定快捷键来循环切换权限模式。在 Vim 模式中，按 `.` 可重复上一次编辑操作。（[#39873](https://github.com/openai/codex/pull/39873) 、[#40521](https://github.com/openai/codex/pull/40521) ） 
  - 正在执行的顶层轮次被中断时，新增的 `Interrupt` 钩子可运行命令或 MCP 处理程序。（[#40511](https://github.com/openai/codex/pull/40511) ） 

<a name="问题修复"></a>

<a name="section-391"></a>

## 问题修复

  - 不再从不受信任的项目加载项目级 `AGENTS.md` 指令。权限更改后，受管的拒绝读取规则仍会强制执行。（[#39837](https://github.com/openai/codex/pull/39837) 、[#40004](https://github.com/openai/codex/pull/40004) ） 
  - 改进了 app-server 诊断信息中的凭据脱敏，涵盖提供商、身份验证刷新和证明相关字段。（[#39993](https://github.com/openai/codex/pull/39993) ） 
  - 修复了远程 MCP 的持有者令牌查找问题和必需 MCP 服务器的启动问题，同时保留对旧版执行器的兼容性。（[#39926](https://github.com/openai/codex/pull/39926) 、[#39952](https://github.com/openai/codex/pull/39952) 、[#39979](https://github.com/openai/codex/pull/39979) ） 
  - 修复了以提升的权限设置 Windows 沙盒时的问题，以及用户路径包含 Unicode 字符时的启动别名问题。（[#39971](https://github.com/openai/codex/pull/39971) 、[#40570](https://github.com/openai/codex/pull/40570) ） 
  - 修复了 Unix 上分离进程仍占用终端或终端输出缓冲区已满时，运行时在关闭过程中卡住的问题。（[#40460](https://github.com/openai/codex/pull/40460) ） 
  - 修复了 Amazon Bedrock 模型的对话压缩和多智能体兼容性问题。（[#39804](https://github.com/openai/codex/pull/39804) 、[#39825](https://github.com/openai/codex/pull/39825) ） 

<a name="更新日志"></a>

<a name="section-392"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.149.0...rust-v0.150.0](https://github.com/openai/codex/compare/rust-v0.149.0...rust-v0.150.0) 

  - [#39667](https://github.com/openai/codex/pull/39667)  跟踪 MCP 运行时刷新协调过程 [@copyberry](https://github.com/copyberry)  
  - [#39691](https://github.com/openai/codex/pull/39691)  支持配置 Guardian v2 复用父级压缩结果的行为 [@copyberry](https://github.com/copyberry)  
  - [#39700](https://github.com/openai/codex/pull/39700)  在配置或 sed 解析不安全时拒绝继续执行 [@copyberry](https://github.com/copyberry)  
  - [#39702](https://github.com/openai/codex/pull/39702)  在多智能体恢复测试中等待轮次完成事件 [@copyberry](https://github.com/copyberry)  
  - [#39703](https://github.com/openai/codex/pull/39703)  将全局作用域检查移至代码模式运行时 [@copyberry](https://github.com/copyberry)  
  - [#39706](https://github.com/openai/codex/pull/39706)  强化 Seatbelt 可写根目录的路径绑定 [@copyberry](https://github.com/copyberry)  
  - [#39707](https://github.com/openai/codex/pull/39707)  移除代码模式中多余的图像辅助函数测试 [@copyberry](https://github.com/copyberry)  
  - [#39709](https://github.com/openai/codex/pull/39709)  记录 TUI 应用事件的变体，但不记录其载荷 [@copyberry](https://github.com/copyberry)  
  - [#39712](https://github.com/openai/codex/pull/39712)  减少 unified exec 输出缓冲区的内存分配次数 [@copyberry](https://github.com/copyberry)  
  - [#39717](https://github.com/openai/codex/pull/39717)  通过环境变量传递 CI 工作流输入 [@copyberry](https://github.com/copyberry)  
  - [#39719](https://github.com/openai/codex/pull/39719)  停止在 V8 工作流中持久化检出凭据 [@copyberry](https://github.com/copyberry)  
  - [#39720](https://github.com/openai/codex/pull/39720)  提供浏览器设置导入的受管策略 [@copyberry](https://github.com/copyberry)  
  - [#39722](https://github.com/openai/codex/pull/39722)  在分析数据中跟踪多智能体 v2 创建智能体的调用 [@copyberry](https://github.com/copyberry)  
  - [#39726](https://github.com/openai/codex/pull/39726)  将用于建立 WebSocket 连接的 future 装箱 [@copyberry](https://github.com/copyberry)  
  - [#39731](https://github.com/openai/codex/pull/39731)  避免为已配置的 TUI 会话读取会话记录 [@copyberry](https://github.com/copyberry)  
  - [#39736](https://github.com/openai/codex/pull/39736)  移除执行器私有目录的创建逻辑 [@copyberry](https://github.com/copyberry)  
  - [#39738](https://github.com/openai/codex/pull/39738)  遵循模型默认值中的 Guardian 运行时设置 [@copyberry](https://github.com/copyberry)  
  - [#39741](https://github.com/openai/codex/pull/39741)  根据模型使用相应的自动审查结果指令 [@copyberry](https://github.com/copyberry)  
  - [#39744](https://github.com/openai/codex/pull/39744)  跳过对编辑器中较短输入的后处理 [@copyberry](https://github.com/copyberry)  
  - [#39746](https://github.com/openai/codex/pull/39746)  使用执行器信息刷新已恢复线程的能力根目录 [@copyberry](https://github.com/copyberry)  
  - [#39749](https://github.com/openai/codex/pull/39749)  要求文件系统后端实现目录遍历 [@copyberry](https://github.com/copyberry)  
  - [#39752](https://github.com/openai/codex/pull/39752)  支持选择未编译的权限配置方案 [@copyberry](https://github.com/copyberry)  
  - [#39755](https://github.com/openai/codex/pull/39755)  将受管开发者指令纳入要求 [@copyberry](https://github.com/copyberry)  
  - [#39756](https://github.com/openai/codex/pull/39756)  在 exec 服务器中缓存 shell 快照 [@copyberry](https://github.com/copyberry)  
  - [#39757](https://github.com/openai/codex/pull/39757)  统一使用 unified exec 执行 shell 命令 [@copyberry](https://github.com/copyberry)  
  - [#39761](https://github.com/openai/codex/pull/39761)  为 app-server 添加 MCP 事件流支持 [@copyberry](https://github.com/copyberry)  
  - [#39765](https://github.com/openai/codex/pull/39765)  在插件安装元数据中包含建议 ID [@copyberry](https://github.com/copyberry)  
  - [#39770](https://github.com/openai/codex/pull/39770)  更新内置的模型定义 [@copyberry](https://github.com/copyberry)  
  - [#39772](https://github.com/openai/codex/pull/39772)  统一使用 unified exec 执行 shell 命令 [@copyberry](https://github.com/copyberry)  
  - [#39776](https://github.com/openai/codex/pull/39776)  在启动或安装前验证 Codex App 的签名 [@copyberry](https://github.com/copyberry)  
  - [#39777](https://github.com/openai/codex/pull/39777)  首次建立 exec 连接时，遇到注册表临时故障会重试 [@copyberry](https://github.com/copyberry)  
  - [#39779](https://github.com/openai/codex/pull/39779)  支持配置工具结果遥测的限制 [@copyberry](https://github.com/copyberry)  
  - [#39782](https://github.com/openai/codex/pull/39782)  支持独立的具名函数调用输出 [@copyberry](https://github.com/copyberry)  
  - [#39784](https://github.com/openai/codex/pull/39784)  对会话记录迁移失败进行分类 [@copyberry](https://github.com/copyberry)  
  - [#39785](https://github.com/openai/codex/pull/39785)  支持自定义模型提供商的轮次成本遥测 [@copyberry](https://github.com/copyberry)  
  - [#39786](https://github.com/openai/codex/pull/39786)  支持由主机接受的 exec-server WebSocket 连接 [@copyberry](https://github.com/copyberry)  
  - [#39790](https://github.com/openai/codex/pull/39790)  移除 zsh 进程派生测试中重复的准备步骤 [@copyberry](https://github.com/copyberry)  
  - [#39791](https://github.com/openai/codex/pull/39791)  将独立的工具输出作为外部上下文处理 [@copyberry](https://github.com/copyberry)  
  - [#39792](https://github.com/openai/codex/pull/39792)  拒绝更新归父智能体所有的子智能体的设置 [@copyberry](https://github.com/copyberry)  
  - [#39794](https://github.com/openai/codex/pull/39794)  在完整的 Rust CI 流程中安装构建工具 [@copyberry](https://github.com/copyberry)  
  - [#39795](https://github.com/openai/codex/pull/39795)  在可配置的 TUI 状态行中添加主机名 [@copyberry](https://github.com/copyberry)  
  - [#39797](https://github.com/openai/codex/pull/39797)  在线程归档分析数据中加入线程上下文 [@copyberry](https://github.com/copyberry)  
  - [#39798](https://github.com/openai/codex/pull/39798)  将 rmcp 更新至 3.1.3 [@copyberry](https://github.com/copyberry)  
  - [#39802](https://github.com/openai/codex/pull/39802)  优化线程历史记录中不区分大小写的匹配 [@copyberry](https://github.com/copyberry)  
  - [#39804](https://github.com/openai/codex/pull/39804)  为 Amazon Bedrock 模型使用多智能体 V1 [@copyberry](https://github.com/copyberry)  
  - [#39807](https://github.com/openai/codex/pull/39807)  使用创建上下文完成预留的 PDF 上传 [@copyberry](https://github.com/copyberry)  
  - [#39809](https://github.com/openai/codex/pull/39809)  在核心 Windows shell 环境中保留 WINDIR [@copyberry](https://github.com/copyberry)  
  - [#39811](https://github.com/openai/codex/pull/39811)  仅在全磁盘策略下允许读取 macOS 偏好设置 [@copyberry](https://github.com/copyberry)  
  - [#39812](https://github.com/openai/codex/pull/39812)  检查路径是否存在时，避免生成可写根目录的例外项 [@copyberry](https://github.com/copyberry)  
  - [#39813](https://github.com/openai/codex/pull/39813)  推迟旧版文件系统策略的映射 [@copyberry](https://github.com/copyberry)  
  - [#39822](https://github.com/openai/codex/pull/39822)  保留未截断的 Guardian 分类器指令 [@copyberry](https://github.com/copyberry)  
  - [#39825](https://github.com/openai/codex/pull/39825)  为 Amazon Bedrock 使用 Responses 压缩 [@copyberry](https://github.com/copyberry)  
  - [#39827](https://github.com/openai/codex/pull/39827)  为设有 Token 预算的会话添加历史记录和笔记工具 [@copyberry](https://github.com/copyberry)  
  - [#39830](https://github.com/openai/codex/pull/39830)  重命名历史记录笔记扩展程序的配置选项 [@copyberry](https://github.com/copyberry)  
  - [#39837](https://github.com/openai/codex/pull/39837)  忽略不受信任项目中的项目指令 [@copyberry](https://github.com/copyberry)  
  - [#39847](https://github.com/openai/codex/pull/39847)  在响应元数据中包含上下文窗口 ID [@copyberry](https://github.com/copyberry)  
  - [#39852](https://github.com/openai/codex/pull/39852)  刷新 Noise 包时重置注册表重试状态 [@copyberry](https://github.com/copyberry)  
  - [#39864](https://github.com/openai/codex/pull/39864)  限制待处理输入预览的换行处理量 [@copyberry](https://github.com/copyberry)  
  - [#39870](https://github.com/openai/codex/pull/39870)  允许通过 `codex agents` 配置会话 [@copyberry](https://github.com/copyberry)  
  - [#39873](https://github.com/openai/codex/pull/39873)  添加用于循环切换 TUI 权限模式的快捷键 [@copyberry](https://github.com/copyberry)  
  - [#39876](https://github.com/openai/codex/pull/39876)  支持接入现有实时通话 [@copyberry](https://github.com/copyberry)  
  - [#39917](https://github.com/openai/codex/pull/39917)  在 exec-server 的 shell 快照中使用请求中的 PATH [@copyberry](https://github.com/copyberry)  
  - [#39926](https://github.com/openai/codex/pull/39926)  在执行器环境中解析 HTTP MCP 持有者令牌 [@copyberry](https://github.com/copyberry)  
  - [#39930](https://github.com/openai/codex/pull/39930)  跟踪远程 MCP 请求头使用的环境变量 [@copyberry](https://github.com/copyberry)  
  - [#39935](https://github.com/openai/codex/pull/39935)  对 MCP OAuth 端点强制执行颁发者绑定 [@copyberry](https://github.com/copyberry)  
  - [#39937](https://github.com/openai/codex/pull/39937)  限制 unified exec 输出增量帧的大小 [@copyberry](https://github.com/copyberry)  
  - [#39940](https://github.com/openai/codex/pull/39940)  为本地代码模式主机的启动预留更多时间 [@copyberry](https://github.com/copyberry)  
  - [#39941](https://github.com/openai/codex/pull/39941)  从选定的执行器中发现 HTTP MCP 服务器 [@copyberry](https://github.com/copyberry)  
  - [#39952](https://github.com/openai/codex/pull/39952)  遵循选定执行器对必需 MCP 服务器的要求 [@copyberry](https://github.com/copyberry)  
  - [#39953](https://github.com/openai/codex/pull/39953)  支持适配语音功能的配置和存在版本差异的构建 [@copyberry](https://github.com/copyberry)  
  - [#39957](https://github.com/openai/codex/pull/39957)  为 unified exec 添加内存中的 shell 快照 [@copyberry](https://github.com/copyberry)  
  - [#39958](https://github.com/openai/codex/pull/39958)  本地 exec 服务器不再通告 shell 快照 [@copyberry](https://github.com/copyberry)  
  - [#39961](https://github.com/openai/codex/pull/39961)  通过执行器的 WebSocket 连接测试浏览器 MCP 持有者令牌 [@copyberry](https://github.com/copyberry)  
  - [#39962](https://github.com/openai/codex/pull/39962)  保持 Guardian 审查与执行器 MCP 服务器隔离 [@copyberry](https://github.com/copyberry)  
  - [#39967](https://github.com/openai/codex/pull/39967)  将 pnpm 升级至 10.34.5 [@copyberry](https://github.com/copyberry)  
  - [#39969](https://github.com/openai/codex/pull/39969)  整合代码模式输出辅助函数的测试 [@copyberry](https://github.com/copyberry)  
  - [#39971](https://github.com/openai/codex/pull/39971)  修复以提升的权限设置 Windows 沙盒时的激活问题 [@copyberry](https://github.com/copyberry)  
  - [#39975](https://github.com/openai/codex/pull/39975)  在子智能体的 Guardian 审查中保留顶层用户授权 [@copyberry](https://github.com/copyberry)  
  - [#39976](https://github.com/openai/codex/pull/39976)  允许在 macOS 沙盒中查询信号量上限 [@copyberry](https://github.com/copyberry)  
  - [#39979](https://github.com/openai/codex/pull/39979)  保持 MCP 与旧版执行器的兼容性 [@copyberry](https://github.com/copyberry)  
  - [#39980](https://github.com/openai/codex/pull/39980)  在远程执行中强制执行环境网络策略 [@copyberry](https://github.com/copyberry)  
  - [#39981](https://github.com/openai/codex/pull/39981)  对需要自动审查的模型跳过风险评分 [@copyberry](https://github.com/copyberry)  
  - [#39985](https://github.com/openai/codex/pull/39985)  渲染策略后再截断 Guardian 指令 [@copyberry](https://github.com/copyberry)  
  - [#39991](https://github.com/openai/codex/pull/39991)  处理活动线程的剩余事件时保持 TUI 事件顺序 [@copyberry](https://github.com/copyberry)  
  - [#39992](https://github.com/openai/codex/pull/39992)  在导航时保持按键映射的操作描述一致 [@copyberry](https://github.com/copyberry)  
  - [#39993](https://github.com/openai/codex/pull/39993)  防止凭据写入 app-server 日志 [@copyberry](https://github.com/copyberry)  
  - [#39994](https://github.com/openai/codex/pull/39994)  添加对 Guardian 内部会话的支持 [@copyberry](https://github.com/copyberry)  
  - [#39995](https://github.com/openai/codex/pull/39995)  扩展浏览器和计算机使用的要求 [@copyberry](https://github.com/copyberry)  
  - [#39997](https://github.com/openai/codex/pull/39997)  为 `/copy` 添加选择器，以选择要复制的回复内容 [@copyberry](https://github.com/copyberry)  
  - [#39999](https://github.com/openai/codex/pull/39999)  对不受支持的模型隐藏快速模式状态 [@copyberry](https://github.com/copyberry)  
  - [#40000](https://github.com/openai/codex/pull/40000)  通过 app-server 提供浏览器和计算机使用的要求 [@copyberry](https://github.com/copyberry)  
  - [#40004](https://github.com/openai/codex/pull/40004)  权限更新后仍保留受管的拒绝读取规则 [@copyberry](https://github.com/copyberry)  
  - [#40005](https://github.com/openai/codex/pull/40005)  将申请提升权限的命令交由 Guardian 同步审查 [@copyberry](https://github.com/copyberry)  
  - [#40006](https://github.com/openai/codex/pull/40006)  显式同步 Git 信息补充功能的测试 [@copyberry](https://github.com/copyberry)  
  - [#40007](https://github.com/openai/codex/pull/40007)  在 App Server 中实现 Amazon Bedrock 设置 [@copyberry](https://github.com/copyberry)  
  - [#40009](https://github.com/openai/codex/pull/40009)  运行允许列表中的执行器插件停止钩子 [@copyberry](https://github.com/copyberry)  
  - [#40011](https://github.com/openai/codex/pull/40011)  显式同步 Git 信息补充功能的并发测试 [@copyberry](https://github.com/copyberry)  
  - [#40012](https://github.com/openai/codex/pull/40012)  为 MCP 停止钩子保留执行器上下文 [@copyberry](https://github.com/copyberry)  
  - [#40013](https://github.com/openai/codex/pull/40013)  在异步风险评分中复用 Guardian 审查结果 [@copyberry](https://github.com/copyberry)  
  - [#40015](https://github.com/openai/codex/pull/40015)  强化远程已安装插件的缓存一致性处理 [@copyberry](https://github.com/copyberry)  
  - [#40017](https://github.com/openai/codex/pull/40017)  跟踪轮次上下文创建和实时状态检查 [@copyberry](https://github.com/copyberry)  
  - [#40018](https://github.com/openai/codex/pull/40018)  添加浏览器和计算机使用配置 [@copyberry](https://github.com/copyberry)  
  - [#40020](https://github.com/openai/codex/pull/40020)  为执行器 Stop 钩子添加端到端测试 [@copyberry](https://github.com/copyberry)  
  - [#40021](https://github.com/openai/codex/pull/40021)  在取消工具调用时同时取消对应的 Guardian 审查 [@copyberry](https://github.com/copyberry)  
  - [#40024](https://github.com/openai/codex/pull/40024)  在 unified exec 中遵循细粒度沙盒审批结果 [@copyberry](https://github.com/copyberry)  
  - [#40028](https://github.com/openai/codex/pull/40028)  记录 Guardian V2 分类结果 [@copyberry](https://github.com/copyberry)  
  - [#40031](https://github.com/openai/codex/pull/40031)  保留 MCP 自动审查中的严格判定结果 [@copyberry](https://github.com/copyberry)  
  - [#40038](https://github.com/openai/codex/pull/40038)  支持挂起未完成的根轮次 [@copyberry](https://github.com/copyberry)  
  - [#40068](https://github.com/openai/codex/pull/40068)  报告运行时 MCP 连接状态 [@copyberry](https://github.com/copyberry)  
  - [#40150](https://github.com/openai/codex/pull/40150)  在 Guardian 分类器中使用线程来源元数据 [@copyberry](https://github.com/copyberry)  
  - [#40161](https://github.com/openai/codex/pull/40161)  允许 exec 调用方对新线程进行分类 [@copyberry](https://github.com/copyberry)  
  - [#40166](https://github.com/openai/codex/pull/40166)  在显示 TUI 光标前先移动光标 [@copyberry](https://github.com/copyberry)  
  - [#40169](https://github.com/openai/codex/pull/40169)  为补丁审批的分页功能添加回归测试 [@copyberry](https://github.com/copyberry)  
  - [#40174](https://github.com/openai/codex/pull/40174)  在消息元数据中保留内容项类型 [@copyberry](https://github.com/copyberry)  
  - [#40177](https://github.com/openai/codex/pull/40177)  要求扩展程序的提示词片段指定内容类型 [@copyberry](https://github.com/copyberry)  
  - [#40179](https://github.com/openai/codex/pull/40179)  归档线程树时关闭已恢复运行的后代线程 [@copyberry](https://github.com/copyberry)  
  - [#40180](https://github.com/openai/codex/pull/40180)  按内容类型对上下文片段进行分类 [@copyberry](https://github.com/copyberry)  
  - [#40184](https://github.com/openai/codex/pull/40184)  在合并后的消息中保留上下文标注 [@copyberry](https://github.com/copyberry)  
  - [#40186](https://github.com/openai/codex/pull/40186)  将独立运行的记忆请求标识为记忆整合 [@copyberry](https://github.com/copyberry)  
  - [#40196](https://github.com/openai/codex/pull/40196)  为用户输入和上下文片段标注内容类型 [@copyberry](https://github.com/copyberry)  
  - [#40200](https://github.com/openai/codex/pull/40200)  移除编辑器中的规划模式提醒 [@copyberry](https://github.com/copyberry)  
  - [#40221](https://github.com/openai/codex/pull/40221)  区分 Guardian 审查线程和子智能体 [@copyberry](https://github.com/copyberry)  
  - [#40257](https://github.com/openai/codex/pull/40257)  支持将 `cua_repl` 用作基于 Node REPL 的 MCP 服务器 [@copyberry](https://github.com/copyberry)  
  - [#40264](https://github.com/openai/codex/pull/40264)  截断消息时保留内容元数据 [@copyberry](https://github.com/copyberry)  
  - [#40266](https://github.com/openai/codex/pull/40266)  筛选派生智能体的历史记录时保留内容标注 [@copyberry](https://github.com/copyberry)  
  - [#40271](https://github.com/openai/codex/pull/40271)  回滚模型切换时保留内容标注 [@copyberry](https://github.com/copyberry)  
  - [#40273](https://github.com/openai/codex/pull/40273)  规范化压缩后的用户消息标注 [@copyberry](https://github.com/copyberry)  
  - [#40275](https://github.com/openai/codex/pull/40275)  对更多生成的上下文片段进行分类 [@copyberry](https://github.com/copyberry)  
  - [#40277](https://github.com/openai/codex/pull/40277)  省略不支持的媒体时保留标注 [@copyberry](https://github.com/copyberry)  
  - [#40280](https://github.com/openai/codex/pull/40280)  在远程压缩时为保留的图像分配预算 [@copyberry](https://github.com/copyberry)  
  - [#40281](https://github.com/openai/codex/pull/40281)  在图像准备过程中保留内容类型 [@copyberry](https://github.com/copyberry)  
  - [#40292](https://github.com/openai/codex/pull/40292)  为组装后的 Codex 软件包添加冒烟测试 [@copyberry](https://github.com/copyberry)  
  - [#40294](https://github.com/openai/codex/pull/40294)  按来源对模型内部上下文进行分类 [@copyberry](https://github.com/copyberry)  
  - [#40295](https://github.com/openai/codex/pull/40295)  将权限指令归类到 permissions 命名空间下 [@copyberry](https://github.com/copyberry)  
  - [#40296](https://github.com/openai/codex/pull/40296)  为 Responses Lite 基础指令添加标注 [@copyberry](https://github.com/copyberry)  
  - [#40297](https://github.com/openai/codex/pull/40297)  在派生子智能体时保留开发者指令标注 [@copyberry](https://github.com/copyberry)  
  - [#40301](https://github.com/openai/codex/pull/40301)  将 Business Pro Lite 套餐标记为 Business Premium [@copyberry](https://github.com/copyberry)  
  - [#40302](https://github.com/openai/codex/pull/40302)  加强 bubblewrap 合成挂载注册表的隔离 [@copyberry](https://github.com/copyberry)  
  - [#40308](https://github.com/openai/codex/pull/40308)  添加用于管理 Codex 任务的 TUI 工具 [@copyberry](https://github.com/copyberry)  
  - [#40315](https://github.com/openai/codex/pull/40315)  为 TUI 编辑器添加任务提及功能 [@copyberry](https://github.com/copyberry)  
  - [#40321](https://github.com/openai/codex/pull/40321)  更新无帧实时模式的默认模型 [@copyberry](https://github.com/copyberry)  
  - [#40343](https://github.com/openai/codex/pull/40343)  缓存初始化时获取的执行器元数据 [@copyberry](https://github.com/copyberry)  
  - [#40363](https://github.com/openai/codex/pull/40363)  将本地环境变量转发到智能体插件 MCP 服务器 [@copyberry](https://github.com/copyberry)  
  - [#40368](https://github.com/openai/codex/pull/40368)  使用快照中的会话来源进行 MCP 投影 [@copyberry](https://github.com/copyberry)  
  - [#40376](https://github.com/openai/codex/pull/40376)  在 Unix 上声明支持 shell 快照 v2 [@copyberry](https://github.com/copyberry)  
  - [#40381](https://github.com/openai/codex/pull/40381)  在会话初始化过程中保留沙盒错误 [@copyberry](https://github.com/copyberry)  
  - [#40382](https://github.com/openai/codex/pull/40382)  向扩展程序工具提供调用来源 [@copyberry](https://github.com/copyberry)  
  - [#40393](https://github.com/openai/codex/pull/40393)  使用单个 Token 进行 Guardian V2 风险分类 [@copyberry](https://github.com/copyberry)  
  - [#40398](https://github.com/openai/codex/pull/40398)  提高执行器不匹配场景下 Stop 钩子测试的稳定性 [@copyberry](https://github.com/copyberry)  
  - [#40403](https://github.com/openai/codex/pull/40403)  预热更多 Guardian 采样 WebSocket 连接 [@copyberry](https://github.com/copyberry)  
  - [#40410](https://github.com/openai/codex/pull/40410)  加强智能体插件 MCP 环境覆盖层测试 [@copyberry](https://github.com/copyberry)  
  - [#40413](https://github.com/openai/codex/pull/40413)  列出技能时遵守响应预算 [@copyberry](https://github.com/copyberry)  
  - [#40420](https://github.com/openai/codex/pull/40420)  将 Guardian 策略表示为上下文片段 [@copyberry](https://github.com/copyberry)  
  - [#40422](https://github.com/openai/codex/pull/40422)  加强 Windows 更新程序命令执行的安全性 [@copyberry](https://github.com/copyberry)  
  - [#40423](https://github.com/openai/codex/pull/40423)  加强 Windows 文件 URI 转换的安全性 [@copyberry](https://github.com/copyberry)  
  - [#40431](https://github.com/openai/codex/pull/40431)  渲染 Guardian 审查证据时采用异步评分器的截断逻辑 [@copyberry](https://github.com/copyberry)  
  - [#40436](https://github.com/openai/codex/pull/40436)  为应用内本地自动化添加受管的控制开关 [@copyberry](https://github.com/copyberry)  
  - [#40437](https://github.com/openai/codex/pull/40437)  在父级轮次中报告已完成的子智能体活动 [@copyberry](https://github.com/copyberry)  
  - [#40438](https://github.com/openai/codex/pull/40438)  在 Bazel 的 Windows MSVC Rust 链接步骤中使用 rust-lld [@copyberry](https://github.com/copyberry)  
  - [#40441](https://github.com/openai/codex/pull/40441)  应用拒绝读取规则时，保留对 Windows 根目录的读取权限 [@copyberry](https://github.com/copyberry)  
  - [#40443](https://github.com/openai/codex/pull/40443)  在沙盒中批量发现能力根目录 [@copyberry](https://github.com/copyberry)  
  - [#40447](https://github.com/openai/codex/pull/40447)  重试失败的 shell 快照捕获操作 [@copyberry](https://github.com/copyberry)  
  - [#40449](https://github.com/openai/codex/pull/40449)  将同级智能体的完成事件发送到发起任务的轮次 [@copyberry](https://github.com/copyberry)  
  - [#40450](https://github.com/openai/codex/pull/40450)  通过功能标志控制是否启用内容项类型 [@copyberry](https://github.com/copyberry)  
  - [#40460](https://github.com/openai/codex/pull/40460)  防止 Unix PTY I/O 阻塞运行时关闭 [@copyberry](https://github.com/copyberry)  
  - [#40464](https://github.com/openai/codex/pull/40464)  在所有 app-server 输入中强制执行子智能体归属约束 [@copyberry](https://github.com/copyberry)  
  - [#40465](https://github.com/openai/codex/pull/40465)  记录 Guardian 分类器输入截断指标 [@copyberry](https://github.com/copyberry)  
  - [#40466](https://github.com/openai/codex/pull/40466)  在网络代理功能配置中添加凭据代理支持 [@copyberry](https://github.com/copyberry)  
  - [#40471](https://github.com/openai/codex/pull/40471)  在支持的终端中将 Markdown 链接渲染为可点击的标签 [@copyberry](https://github.com/copyberry)  
  - [#40472](https://github.com/openai/codex/pull/40472)  为扩展程序添加结构化的完整审批审查支持 [@copyberry](https://github.com/copyberry)  
  - [#40475](https://github.com/openai/codex/pull/40475)  更新 Windows 沙盒 ACL 时请求读取控制权限 [@copyberry](https://github.com/copyberry)  
  - [#40477](https://github.com/openai/codex/pull/40477)  通过父智能体重新加载多智能体 V2 的子智能体 [@copyberry](https://github.com/copyberry)  
  - [#40480](https://github.com/openai/codex/pull/40480)  添加仅限计算机使用的 Guardian v2 审查范围 [@copyberry](https://github.com/copyberry)  
  - [#40481](https://github.com/openai/codex/pull/40481)  支持为 Amazon Bedrock 使用受管的 AWS 访问密钥 [@copyberry](https://github.com/copyberry)  
  - [#40484](https://github.com/openai/codex/pull/40484)  在子环境中代理凭据别名 [@copyberry](https://github.com/copyberry)  
  - [#40486](https://github.com/openai/codex/pull/40486)  在轮次和工具分析数据中添加根轮次 ID [@copyberry](https://github.com/copyberry)  
  - [#40487](https://github.com/openai/codex/pull/40487)  将智能体角色加载逻辑提取到专用 crate 中 [@copyberry](https://github.com/copyberry)  
  - [#40488](https://github.com/openai/codex/pull/40488)  将轮次成本导出为 OTEL 指标 [@copyberry](https://github.com/copyberry)  
  - [#40489](https://github.com/openai/codex/pull/40489)  遵循受管网络配置的禁用设置 [@copyberry](https://github.com/copyberry)  
  - [#40490](https://github.com/openai/codex/pull/40490)  在启用凭据代理时加强项目配置的安全性 [@copyberry](https://github.com/copyberry)  
  - [#40491](https://github.com/openai/codex/pull/40491)  读取技能资源时遵守响应预算限制 [@copyberry](https://github.com/copyberry)  
  - [#40492](https://github.com/openai/codex/pull/40492)  为 TUI 线程生成能概括内容的标题 [@copyberry](https://github.com/copyberry)  
  - [#40494](https://github.com/openai/codex/pull/40494)  在 TUI 路由中隐藏临时系统线程 [@copyberry](https://github.com/copyberry)  
  - [#40495](https://github.com/openai/codex/pull/40495)  在 `/rename` 中根据对话内容推荐线程标题 [@copyberry](https://github.com/copyberry)  
  - [#40496](https://github.com/openai/codex/pull/40496)  将历史记录、笔记和异步消息作为控制工具进行跟踪 [@copyberry](https://github.com/copyberry)  
  - [#40497](https://github.com/openai/codex/pull/40497)  加强 Guardian 内部会话的隔离 [@copyberry](https://github.com/copyberry)  
  - [#40498](https://github.com/openai/codex/pull/40498)  延长 app-server 的模型刷新间隔 [@copyberry](https://github.com/copyberry)  
  - [#40499](https://github.com/openai/codex/pull/40499)  防止并发更新干扰启动时的会话记录迁移 [@copyberry](https://github.com/copyberry)  
  - [#40501](https://github.com/openai/codex/pull/40501)  在统一提及功能中移除重复的插件技能 [@copyberry](https://github.com/copyberry)  
  - [#40502](https://github.com/openai/codex/pull/40502)  在 AGENTS.md 状态摘要中简写主目录路径 [@copyberry](https://github.com/copyberry)  
  - [#40504](https://github.com/openai/codex/pull/40504)  根据套餐类型将网络安全 Trusted Access 链接指向相应目标 [@copyberry](https://github.com/copyberry)  
  - [#40508](https://github.com/openai/codex/pull/40508)  在线程时间线中持久化保存实时事件 [@copyberry](https://github.com/copyberry)  
  - [#40509](https://github.com/openai/codex/pull/40509)  新增线程产物的持久化模型 [@copyberry](https://github.com/copyberry)  
  - [#40511](https://github.com/openai/codex/pull/40511)  为被中断的轮次添加钩子 [@copyberry](https://github.com/copyberry)  
  - [#40521](https://github.com/openai/codex/pull/40521)  在 Vim 模式中支持按点号键重复上一次编辑操作 [@copyberry](https://github.com/copyberry)  
  - [#40523](https://github.com/openai/codex/pull/40523)  在首次失败后重试提供商身份验证命令 [@copyberry](https://github.com/copyberry)  
  - [#40528](https://github.com/openai/codex/pull/40528)  在审批审查中呈现终端输入 [@copyberry](https://github.com/copyberry)  
  - [#40533](https://github.com/openai/codex/pull/40533)  将扩展程序提示传入上下文窗口元数据 [@copyberry](https://github.com/copyberry)  
  - [#40539](https://github.com/openai/codex/pull/40539)  向上下文窗口注入历史记录笔记的相关提示 [@copyberry](https://github.com/copyberry)  
  - [#40544](https://github.com/openai/codex/pull/40544)  在图像生成分析数据中包含透明背景信息 [@copyberry](https://github.com/copyberry)  
  - [#40551](https://github.com/openai/codex/pull/40551)  根据轮次环境推导沙盒上下文 [@copyberry](https://github.com/copyberry)  
  - [#40554](https://github.com/openai/codex/pull/40554)  注册对话记录 v2 功能标志 [@copyberry](https://github.com/copyberry)  
  - [#40570](https://github.com/openai/codex/pull/40570)  在 Windows 批处理别名中保留 Unicode 路径 [@copyberry](https://github.com/copyberry)  
  - [#40585](https://github.com/openai/codex/pull/40585)  在分析数据中跟踪其余多智能体 v2 工具 [@copyberry](https://github.com/copyberry)  
  - [#40587](https://github.com/openai/codex/pull/40587)  限定记忆整合所用停止钩子的作用范围 [@copyberry](https://github.com/copyberry)  
  - [#40594](https://github.com/openai/codex/pull/40594)  在 Guardian 对话记录中保留对话上下文 [@copyberry](https://github.com/copyberry)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.150.0)  

-    2026-08-25  

<a name="section-393"></a>

###   浏览器扩展程序、站点工具和云端浏览器登录  26.820   

  - 支持更多浏览器： 除 Chrome 外，您现在还可以在 Microsoft Edge、Brave、Opera 和 Vivaldi 中使用 [ChatGPT 浏览器扩展程序](chrome-extension.md) 。请在 ChatGPT 桌面应用中打开设置 > 计算机使用，配置您的浏览器。这五款浏览器都支持在聊天中提及标签页，也都支持浏览器控制。Opera 不支持侧边栏聊天。

  - 站点工具（WebMCP）： 在桌面应用的内置浏览器中，ChatGPT 工作和 Codex 可以使用[网站提供的工具](webmcp.md) 与网页交互。请使用 GPT-5.6 Sol 或 GPT-5.6 Terra，并将桌面应用更新至最新版本。GPT-5.6 Luna 不支持站点工具，Enterprise 和 Edu 工作空间也无法使用此功能。

  - 云端浏览器登录： 如果您的套餐支持此功能，在网页版、iOS 版或 Android 版中使用 ChatGPT 工作时，您可能会收到提示，请您通过云端浏览器[登录受支持的网站](browser.md) 。请在登录过程中填写登录信息，切勿在聊天中输入。云端浏览器会话与您的本地浏览器会话相互独立。Enterprise 和 Edu 工作空间无法使用网站登录功能。

这些功能是否可用取决于推出进度和工作空间设置。有关网站访问和操作确认的要求仍然适用。

<a name="性能改进和错误修复"></a>

<a name="section-394"></a>

### 性能改进和错误修复

  - 修复了从首页发起聊天时浏览器标签页提及信息丢失的问题。 
  - 改进了从右向左书写的聊天标题的显示效果，也改进了在编辑器中使用 Command 键配合方向键导航的体验。 

-    2026-08-25  

<a name="section-395"></a>

###   通过 Gmail、Slack 和 GitHub 事件触发计划任务   

现在，当 Gmail、Slack 或 GitHub 中发生受支持的事件时，ChatGPT 计划任务即可运行。您可以按发件人或主题筛选 Gmail 邮件，监控选定的 Slack 频道，或响应 pull request 的审查、评论、提交更新和合并等活动。

使用符合条件的套餐时，您可以在 ChatGPT 网页版和移动版中使用事件触发的任务。创建任务前，请先连接相应的应用，并授予其请求的访问权限。 Slack 上的 ChatGPT 应用必须加入每个受监控的频道，已连接的 GitHub 应用也必须有权访问每个受监控的代码仓库。

由事件触发的任务无法同时设置为定时运行。如果短时间内收到多个符合条件的事件，ChatGPT 可能会在一次运行中一并处理这些事件。 打开计划任务查看待处理的事件，或选择立即运行。

[了解如何通过应用事件触发计划任务](automations.md) 。

-    2026-08-24  

<a name="section-396"></a>

###   Codex MCP 服务器命令已弃用   

`codex mcp-server` 命令现已弃用。请改用 [Codex App Server](app-server.md) 。

2026 年 9 月 5 日更新： 该命令和独立的 `codex-mcp-server` 可执行文件均已移除。请参阅[迁移指南](mcp-server.md) 。

-    2026-08-20  

<a name="section-397"></a>

###   Codex 和 ChatGPT 更新   

<a name="新功能"></a>

<a name="section-398"></a>

### 新功能

  - Apple 信息： 使用 [Apple 信息插件](plugins.md) ，您可以在 Mac 上阅读和搜索“信息”中的聊天记录，也可以起草或发送消息。macOS 版 ChatGPT 桌面应用的所有套餐均支持此插件。您可以在 ChatGPT 工作和 Codex 中使用此插件。默认情况下，ChatGPT 只有在您批准消息内容和收件人后才会发送消息。有关持续授权的风险、撤销授权的步骤，以及任务禁用审批提示时存在的已知问题，请参阅插件指南。

  - 协作编辑站点： 在支持站点协作的情况下，所有者可以[邀请同一工作空间的活跃成员担任编辑者](sites.md) 。编辑者可以读取站点数据库中的实时数据、更新站点并保存版本。所有者首次发布站点后，编辑者还可以发布更改。站点的访问范围、设置、数据分析、所有权、版本恢复和编辑者访问权限仍由所有者管理。

  - 可编辑的站点网址： 在支持编辑网址的情况下，所有者可以[更改现有站点由 ChatGPT 托管的网址](sites.md) ，无需创建新的部署。旧网址会重定向到新网址。自定义域名是已有的独立功能，不受此设置影响。

  - 计算机历史记录在欧洲上线： 欧洲经济区、瑞士和英国的 ChatGPT Pro、Business 和 Enterprise 用户现可在 macOS 版 ChatGPT 桌面应用中使用[计算机历史记录](customization/computer-history.md) 。此功能默认关闭，使用前需启用记忆功能。Business 和 Enterprise 管理员必须先开放访问权限，工作空间成员才能自行决定是否开启此功能。

  - 分享会话快照： 所有 Codex 套餐的用户都可以从 macOS 版 ChatGPT 桌面应用[分享本地 Codex 会话的只读快照](get-started-with-chatgpt.md) 。原会话发生变化时，快照不会随之更新。任何获得个人账户分享链接的人都可以打开链接。工作空间账户分享的链接仅限该工作空间的成员打开。Codex 会遮盖符合已知模式的机密信息，但快照中可能仍有敏感内容，请检查您分享的内容。要查看或撤销链接，请打开 [ChatGPT 数据控件](https://chatgpt.com/#settings/DataControls) ，进入共享链接。

  - 同步置顶会话： 您在 ChatGPT 桌面应用和 iOS 版应用中可以看到相同的[置顶聊天](projects.md) 。

-    2026-08-19  

<a name="section-399"></a>

###   Codex App  26.818   

包含截至 2026 年 8 月 23 日的更新。

<a name="性能改进和问题修复"></a>

<a name="section-400"></a>

### 性能改进和问题修复

  - 因应用更新而中断的本地聊天，只要符合条件，现在就会在应用重启后自动恢复。 
  - 切换聊天时，现在会保留草稿中的格式和提及内容。 
  - 修复了 Windows 虚拟桌面上编辑器背景显示为蓝色的问题。 

-    2026-08-19  

<a name="section-401"></a>

###   Codex 云端支持 GitLab（测试版）   

所有 ChatGPT 套餐均可试用 GitLab 集成。您可以将 GitLab 项目连接到 Codex 云端，为项目创建环境，然后在议题或合并请求中使用 `@codex` 启动任务。您还可以请求 Codex 对合并请求进行一次性审查或自动审查。

该集成在 Codex 云端运行。受管理工作空间的管理员可以禁用此连接器。要从 GitLab 触发活动，您必须有权配置相应的 webhook。如果您使用 GitLab Self-Managed 或 GitLab Dedicated，则必须由工作空间管理员配置连接，且通过 webhook 触发活动需要 GitLab 19.0 或更高版本。

如果 GitLab 省略了已折叠或过大的代码差异，Codex 就无法完成审查。

了解如何[将 Codex 与 GitLab 配合使用](third-party/gitlab.md) 。

-    2026-08-18  

<a name="section-402"></a>

###   iOS 版 ChatGPT  1.2026.223   

<a name="新功能"></a>

<a name="section-403"></a>

### 新功能

  - 新增一项设置，可让 ChatGPT 在启动时直接进入 Codex 远程模式。 
  - 现已支持标准 MCP 表单和可编辑的消息审批请求。 
  - 已关联的文件夹现在会直接在文件面板中打开。 

<a name="改进和问题修复"></a>

<a name="section-404"></a>

### 改进和问题修复

  - 新建对话时，项目选择器现在会显示所选主机上的当前项目。 
  - 现在可以直接在现有任务的编辑器中使用语音功能。语音连接更加可靠，任务操作也能在后台继续执行。 
  - 查看代码差异时更加稳定、流畅，在大型工作空间中尤其明显。 
  - 任务消息加载失败时，现在可以选择“重试”。 
  - 修复了内容较多的任务回复无法加载的问题。 
  - 修复了任务在闲置一段时间、重新连接或返回任务列表后消失或一直无法访问的问题。 
  - 提高了主机配对的可靠性，并修复了注册状态检查导致应用卡死的问题。 
  - 改进了回复中的注释。任务完成后，仍会保留执行期间实时显示的活动记录。 
  - 现在，取消或编辑用于调整任务方向的消息后，原消息就不会发出。 

-    2026-08-17  

<a name="section-405"></a>

###   将公开插件目录导出为 CSV 文件   

符合条件的 ChatGPT Enterprise 工作空间所有者和管理员可以下载 CSV 文件，查看其工作空间可见的公开插件。文件中包含插件、应用和聊天技能的名称和描述，以及开发者、版本、添加日期（UTC）和 OpenAI 验证元数据。

打开[管理 > 插件](https://chatgpt.com/admin/plugins) ，选择公开，然后选择下载图标（导出 CSV）。导出数据来自公开目录的快照，该快照最多可能滞后 48 小时。导出文件不包含专为该工作空间创建的插件。 FedRAMP 工作空间不支持此导出功能。

详细了解[插件管理设置](enterprise/apps-and-connectors.md) 。

-    2026-08-17  

<a name="section-406"></a>

###   Codex App  26.814   

<a name="性能改进与问题修复"></a>

<a name="section-407"></a>

### 性能改进与问题修复

  - 聊天活动发生变化时，侧边栏中的项目仍按已保存的顺序排列。 

-    2026-08-13  

<a name="section-408"></a>

###   计算机历史记录  26.810   

[计算机历史记录](customization/computer-history.md) 是 macOS 版 ChatGPT 桌面应用中的一项需要用户主动启用的功能。它会根据您在不同应用和网站上的活动生成记忆和时间线，供 ChatGPT 和 Codex 使用。您可以选择记录哪些应用和网站上的活动，也可以暂停收集，并随时查看或删除历史记录。

计算机历史记录面向 ChatGPT Pro、Business 和 Enterprise 用户开放。Business 和 Enterprise 工作空间的管理员必须先开放访问权限，成员才能启用这项功能。首批开放地区不包括欧洲经济区（EEA）、瑞士和英国。

<a name="性能改进和问题修复"></a>

<a name="section-409"></a>

### 性能改进和问题修复

  - 切换聊天时，Markdown 编辑器现在会保留撤销和重做记录。 
  - 修复了刷新 pull request 评论时会出现重复评论的问题。 

-    2026-08-11  

<a name="section-410"></a>

###   Linux 桌面应用预览版与智能体配置导入   

<a name="在-linux-上安装-chatgpt-桌面应用"></a>

<a name="section-411"></a>

### 在 Linux 上安装 ChatGPT 桌面应用

[Linux 版 ChatGPT 桌面应用](linux/linux-app.md) 现已推出预览版，适用于搭载 x64 或 ARM64 处理器且运行受支持的 Ubuntu、Debian 或 Fedora 桌面发行版的设备。请下载与您的发行版对应的 `.deb` 或 `.rpm` 安装包，然后登录，即可处理项目和本地文件，并使用 Codex。

<a name="从其他智能体导入配置和近期工作内容"></a>

<a name="section-412"></a>

### 从其他智能体导入配置和近期工作内容

桌面应用支持 Claude Code、Claude Cowork 和 Cursor。您可以[导入指令、设置、技能、插件、项目和近期工作内容](import.md) ，然后在设置 > 导入中开启自动更新，让已导入的内容保持同步。

在 Codex CLI 中，您也可以使用 `/import` 从 Claude Code 和 Cursor 导入受支持的配置和近期聊天记录。

-    2026-08-10  

<a name="section-413"></a>

###   推出 Daybreak Blue 和 Daybreak Red   

Daybreak 现为获批的安全防御人员提供两个访问级别：Daybreak Blue 和 Daybreak Red。在获得明确授权的安全工作中，您可以使用它们发现安全问题、实施修复并验证修复效果。

对于大多数安全防御工作，请先使用 Daybreak Blue。您可以通过它访问 GPT-5.6 Sol 等通用模型，用于漏洞发现、代码安全审查、检测工程、事件响应、恶意软件分析和补丁验证。

Daybreak Red 需单独审批。获批后，您可以访问 GPT-5.6 Cyber 等经过专项训练的模型，在授权范围内开展漏洞复现、漏洞利用验证、渗透测试、红队测试和复杂系统分析。

您必须通过[网络安全可信访问计划](cyber-safety.md) 的审批才能获得访问权限。访问权限仅适用于获批的身份、工作空间或 API 组织及其项目，并且仅限于获批的模型和产品界面。Daybreak Red 需要单独审批和开通。即使您已有 Daybreak Blue 访问权限，也不会自动获得 Daybreak Red 访问权限。

请在隔离环境中工作，明确本次工作的范围，并使用遵循最小权限原则的[权限配置文件](permissions.md) 。对于符合条件的操作，请配置[自动审查](sandboxing/auto-review.md) ，以便在操作跨越沙盒边界前进行审查。

如需了解更多信息，请参阅[网络安全](cyber-safety.md) 、[Codex 额度费率](pricing.md) 和 [API Token 价格](https://developers.openai.com/zh-Hans/api/docs/pricing) 。

-    2026-08-07  

<a name="section-414"></a>

###   ChatGPT iOS 版  1.2026.209   

<a name="改进与问题修复"></a>

<a name="section-415"></a>

### 改进与问题修复

  - 任务重新连接时，现在可以看到重连进度。检查连接期间，您仍可继续使用现有任务。 
  - 新任务在启动时会保留第一条提示词和附件，避免生成无法重新打开的空任务。 
  - 提升了编辑长提示词时的性能。 
  - 语音对话现在会按您的“后台对话”设置运行。 
  - 重新连接后，审批请求和需要用户输入的请求现在都能可靠恢复。对话记录中的审批详情也更清晰。 
  - 修复了完成目标后使用 `/goal` 发送后续提示词时出现的问题。 
  - 修复了任务列表卡死、任务标题消失、思考摘要闪烁以及对话记录崩溃的问题。 

-    2026-08-06  

<a name="section-416"></a>

###   Codex App  26.803   

<a name="性能改进与问题修复"></a>

<a name="section-417"></a>

### 性能改进与问题修复

  - 修复了在查找框中输入文字时可能意外修改当前打开的代码文件的问题。 
  - 将聊天移至工作树时，现在会保留所选的模型和思考级别。 
  - 搜索 @ 提及时，现在不区分大小写。 

-    2026-08-04  

<a name="section-418"></a>

###   Codex App  26.730   

<a name="新功能"></a>

<a name="section-419"></a>

### 新功能

  - 对于包含多个文件夹的项目，终端现在提供源文件夹的快捷方式。 

<a name="性能改进和问题修复"></a>

<a name="section-420"></a>

### 性能改进和问题修复

  - 修复了置顶聊天在侧边栏中重复显示的问题。 
  - 修复工作树配置时，其他项目文件夹仍可正常使用。 

<a name="month-2026-07-section"></a>

<a name="month-2026-07"></a>

---

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-3.md) · [下一章 · 完整更新日志](changelog--part-5.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/changelog)
