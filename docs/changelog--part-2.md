# 完整更新日志（2/5）

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog.md) · [下一章 · 完整更新日志](changelog--part-3.md)

<details>
<summary>本章目录</summary>

- [新功能](#section-98)
- [问题修复](#section-99)
- [文档](#section-100)
- [维护更新](#section-101)
- [变更日志](#section-102)
- [新功能](#section-107)
- [问题修复](#section-108)
- [维护更新](#section-109)
- [变更日志](#section-110)
- [新功能](#section-118)
- [问题修复](#section-119)
- [文档](#section-120)
- [变更日志](#section-121)
- [维护](#section-124)
- [变更日志](#section-125)
- [新功能](#section-127)
- [错误修复](#section-128)
- [文档](#section-129)
- [维护更新](#section-130)
- [更新日志](#section-131)
- [新功能](#section-133)
- [问题修复](#section-134)
- [文档](#section-135)
- [维护更新](#section-136)
- [更新日志](#section-137)
- [新功能](#section-142)
- [更新日志](#section-143)
- [更新日志](#section-151)
- [新功能](#section-153)
- [问题修复](#section-154)
- [文档](#section-155)
- [维护更新](#section-156)
- [更新日志](#section-157)
- [2026年10月](#section-166)
- [新功能](#section-171)
- [问题修复](#section-172)
- [维护工作](#section-173)
- [变更日志](#section-174)
- [新功能](#section-181)
- [问题修复](#section-182)
- [变更日志](#section-183)

</details>

<a name="section-98"></a>

## 新功能

  - 通过搜索结果和对话记录中的线程链接，可在终端中打开已保存的对话和嵌套智能体。（[#62332](https://github.com/openai/codex/pull/62332) ） 
  - 对于支持参数补全的斜杠命令，按 `Tab` 即可补全参数。例如，`/mcp lo` 可补全为 `/mcp login`。（[#62343](https://github.com/openai/codex/pull/62343) ） 
  - 在智能体指挥中心，使用 `Shift+Up` 和 `Shift+Down` 可在任务组之间切换。（[#62200](https://github.com/openai/codex/pull/62200) ） 
  - 对于已缓存工具列表的可选 stdio MCP 服务器，默认在首次调用其工具时启动。（[#62366](https://github.com/openai/codex/pull/62366) ） 
  - 可在 `config.toml` 中为已连接应用的各个工具分别指定审批者。（[#62360](https://github.com/openai/codex/pull/62360) ） 
  - App Server 客户端可在设置或登录时选择 Amazon Bedrock Runtime。（[#62222](https://github.com/openai/codex/pull/62222) ） 

<a name="问题修复"></a>

<a name="section-99"></a>

## 问题修复

  - 除非显式指定其他值，否则 `codex exec resume` 会恢复已保存的沙盒权限、工作目录和工作空间根目录。（[#62194](https://github.com/openai/codex/pull/62194) ） 
  - 当客户端和服务器运行在不同的操作系统上时，远程会话会保留工作目录、工作空间根目录和可写路径。（[#62375](https://github.com/openai/codex/pull/62375) 、[#62376](https://github.com/openai/codex/pull/62376) 、[#62377](https://github.com/openai/codex/pull/62377) ） 
  - Codex 现在会在响应流中收到提供方错误时立即报告，并指出已达到哪项 API 支出限额。（[#62329](https://github.com/openai/codex/pull/62329) 、[#62356](https://github.com/openai/codex/pull/62356) ） 
  - 父智能体的轮次中断后，子智能体已排队的回复会保留到下一轮。（[#62348](https://github.com/openai/codex/pull/62348) ） 
  - 如果答案选项的高度超过终端答题区域，可使用 `PageUp` 和 `PageDown` 翻页查看并提交所选答案。（[#62209](https://github.com/openai/codex/pull/62209) ） 
  - 如果云端回复在历史记录加载后才完成，终端会在原位置更新回复，保持对话记录的顺序。（[#62403](https://github.com/openai/codex/pull/62403) ） 

<a name="文档"></a>

<a name="section-100"></a>

## 文档

  - 随附的 `openai-docs` 技能现已涵盖如何迁移到 GPT-6.2 Astra 和 Sol，包括端点选择和工具调用要求。（[#62447](https://github.com/openai/codex/pull/62447) ） 

<a name="维护更新"></a>

<a name="section-101"></a>

## 维护更新

  - 代码模式的所有主机连接现在都使用 gRPC。`code_mode_host_grpc` 设置已弃用。（[#62476](https://github.com/openai/codex/pull/62476) ） 
  - 在格式化 Python 代码和生成 SDK 类型时，现在会根据代码仓库中的锁文件校验依赖项的哈希值。（[#62346](https://github.com/openai/codex/pull/62346) ） 

<a name="变更日志"></a>

<a name="section-102"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.171.0...rust-v0.172.0](https://github.com/openai/codex/compare/rust-v0.171.0...rust-v0.172.0) 

  - [#62190](https://github.com/openai/codex/pull/62190)  通过 rollout 预算策略处理轮次和响应检查点 [@anp-oai](https://github.com/anp-oai)  
  - [#62192](https://github.com/openai/codex/pull/62192)  区分 Windows 沙盒预配超时和管道关闭两种情况 [@zm-oai](https://github.com/zm-oai)  
  - [#62194](https://github.com/openai/codex/pull/62194)  恢复执行 `codex exec` 时保留已保存的沙盒权限 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62200](https://github.com/openai/codex/pull/62200)  在智能体指挥中心增加任务组导航 [@bc-openai](https://github.com/bc-openai)  
  - [#62202](https://github.com/openai/codex/pull/62202)  服务器版本未知时，在 `/status` 中省略版本信息 [@bc-openai](https://github.com/bc-openai)  
  - [#62205](https://github.com/openai/codex/pull/62205)  将沙盒准备状态随命令保留至启动时 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62206](https://github.com/openai/codex/pull/62206)  避免注入操作与首轮执行发生竞态时重复添加初始上下文 [@euroelessar](https://github.com/euroelessar)  
  - [#62209](https://github.com/openai/codex/pull/62209)  支持在异步问题中翻页查看较长的选项 [@bc-openai](https://github.com/bc-openai)  
  - [#62215](https://github.com/openai/codex/pull/62215)  在启动辅助程序之前一次性确定 Linux 沙盒模式 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62222](https://github.com/openai/codex/pull/62222)  支持在设置和登录时选择 Bedrock Runtime [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#62225](https://github.com/openai/codex/pull/62225)  为 Guardian 审查计数添加轮次来源标签 [@cazhang-oai](https://github.com/cazhang-oai)  
  - [#62245](https://github.com/openai/codex/pull/62245)  重构实时交接和历史记录访问逻辑 [@zahan-oai](https://github.com/zahan-oai)  
  - [#62251](https://github.com/openai/codex/pull/62251)  根据线程历史记录生成实时输入回执 [@zahan-oai](https://github.com/zahan-oai)  
  - [#62271](https://github.com/openai/codex/pull/62271)  仅在启用分页存储时保留本地实时帧历史记录 [@zahan-oai](https://github.com/zahan-oai)  
  - [#62274](https://github.com/openai/codex/pull/62274)  支持单独刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#62276](https://github.com/openai/codex/pull/62276)  独立于 MCP 刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#62284](https://github.com/openai/codex/pull/62284)  对内存中的 MCP 留言板使用系统时钟 [@jif-oai](https://github.com/jif-oai)  
  - [#62288](https://github.com/openai/codex/pull/62288)  在接收轮次输入前持久化实时交接信息 [@zahan-oai](https://github.com/zahan-oai)  
  - [#62292](https://github.com/openai/codex/pull/62292)  通过原生邮箱传递注入的智能体纯文本邮件 [@jif-oai](https://github.com/jif-oai)  
  - [#62299](https://github.com/openai/codex/pull/62299)  在通话结束时保留尚待处理的实时语音 [@zahan-oai](https://github.com/zahan-oai)  
  - [#62302](https://github.com/openai/codex/pull/62302)  通过响应项注入机制传递本地 MCP 留言板通知 [@jif-oai](https://github.com/jif-oai)  
  - [#62308](https://github.com/openai/codex/pull/62308)  提取 Guardian 裁决执行逻辑和待处理操作的上下文 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62309](https://github.com/openai/codex/pull/62309)  使用已关联的 Guardian 审查者处理同步审批 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62310](https://github.com/openai/codex/pull/62310)  使用 Guardian V3 留言板中的证据进行同步审批 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62314](https://github.com/openai/codex/pull/62314)  将授权证据保留在各自的派生智能体内 [@rhan-oai](https://github.com/rhan-oai)  
  - [#62317](https://github.com/openai/codex/pull/62317)  将沙盒准备工作移至各平台后端 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62320](https://github.com/openai/codex/pull/62320)  跟踪 MCP 绑定捕获和工具目录刷新过程 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#62325](https://github.com/openai/codex/pull/62325)  允许远程 exec-server 接受传入的 Noise 连接 [@richardopenai](https://github.com/richardopenai)  
  - [#62326](https://github.com/openai/codex/pull/62326)  在设置初始上下文时测量插件推荐延迟 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#62329](https://github.com/openai/codex/pull/62329)  按限额的适用范围报告 API 支出限额错误 [@apcha-oai](https://github.com/apcha-oai)  
  - [#62331](https://github.com/openai/codex/pull/62331)  将 Windows MXC 沙盒迁移到公开的 V1 SDK [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#62332](https://github.com/openai/codex/pull/62332)  在终端用户界面（TUI）中打开 Codex 线程链接 [@bc-openai](https://github.com/bc-openai)  
  - [#62335](https://github.com/openai/codex/pull/62335)  允许用户从提供方错误界面打开指挥中心 [@bc-openai](https://github.com/bc-openai)  
  - [#62337](https://github.com/openai/codex/pull/62337)  将持久化 MCP 工具审批所用的配置重新加载 Future 装箱 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62338](https://github.com/openai/codex/pull/62338)  在 Bazel 中考虑 macOS 语音组件构建的并行度 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62343](https://github.com/openai/codex/pull/62343)  为 TUI 编辑器添加斜杠命令参数补全功能 [@bc-openai](https://github.com/bc-openai)  
  - [#62346](https://github.com/openai/codex/pull/62346)  运行代码仓库中的 Python 工具时校验依赖项哈希值 [@colby-oai](https://github.com/colby-oai)  
  - [#62348](https://github.com/openai/codex/pull/62348)  父智能体的轮次中断时保留已排队的智能体消息 [@jif-oai](https://github.com/jif-oai)  
  - [#62350](https://github.com/openai/codex/pull/62350)  启动 Seatbelt 沙盒命令时支持通过管道进行输入和输出 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62353](https://github.com/openai/codex/pull/62353)  为 Linux 和 macOS 添加共用的沙盒启动器 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62354](https://github.com/openai/codex/pull/62354)  将不带状态码的生物和网络安全策略错误视为终止性错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62356](https://github.com/openai/codex/pull/62356)  收到 Responses 流错误时立即报告 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62357](https://github.com/openai/codex/pull/62357)  报告轮次关键路径采集不完整的原因 [@akak-oai](https://github.com/akak-oai)  
  - [#62358](https://github.com/openai/codex/pull/62358)  在 Codex 配置中预留凭据权限表 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62360](https://github.com/openai/codex/pull/62360)  支持为 Codex 应用的各个工具分别指定审批者 [@jameswt-oai](https://github.com/jameswt-oai)  
  - [#62362](https://github.com/openai/codex/pull/62362)  改进侧边栏文件预览的错误提示，让用户更容易采取相应措施 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62366](https://github.com/openai/codex/pull/62366)  默认按需启动 stdio MCP 服务器 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62370](https://github.com/openai/codex/pull/62370)  在多个快照之间共享配置层条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62372](https://github.com/openai/codex/pull/62372)  支持配置 Guardian V3 的路由和检索指引 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62373](https://github.com/openai/codex/pull/62373)  为 Guardian v3 添加需要主动启用的内存留言板 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62374](https://github.com/openai/codex/pull/62374)  在关联的 Guardian 审查中重新评估拒绝决定 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62375](https://github.com/openai/codex/pull/62375)  跨平台保留 App Server 线程的工作目录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62376](https://github.com/openai/codex/pull/62376)  客户端和服务器使用不同平台时保留沙盒的可写根目录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62377](https://github.com/openai/codex/pull/62377)  客户端和服务器使用不同平台时保留工作空间根目录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62378](https://github.com/openai/codex/pull/62378)  移除 `thread/sample` 对提示词的 4,000 字节限制 [@keyz](https://github.com/keyz)  
  - [#62382](https://github.com/openai/codex/pull/62382)  统一执行机制的输出关闭时，跳过对沙盒拒绝信号的等待 [@richardopenai](https://github.com/richardopenai)  
  - [#62384](https://github.com/openai/codex/pull/62384)  集中处理对话记录浮层的输入路由 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62386](https://github.com/openai/codex/pull/62386)  为每条沙盒命令一次性准备托管代理设置 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62387](https://github.com/openai/codex/pull/62387)  在 `/experimental` 中提供自定义状态行选项 [@joesavona](https://github.com/joesavona)  
  - [#62388](https://github.com/openai/codex/pull/62388)  支持在 Responses 请求中按需包含应用工具结果 [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62389](https://github.com/openai/codex/pull/62389)  暂停运行时沙盒完整性检查 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#62390](https://github.com/openai/codex/pull/62390)  在全屏 TUI 中，鼠标悬停时高亮显示可点击的链接和控件 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62392](https://github.com/openai/codex/pull/62392)  将符合条件的连接器结果透传至 ChatGPT Responses [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62400](https://github.com/openai/codex/pull/62400)  测试鼠标悬停在侧边栏选择器中已保存的聊天上时的高亮效果 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62403](https://github.com/openai/codex/pull/62403)  在 TUI 对话记录中同步更新先前未完成的云端回复 [@bc-openai](https://github.com/bc-openai)  
  - [#62407](https://github.com/openai/codex/pull/62407)  对 rollout 跟踪记录中的大型工具输出字符串去重 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#62415](https://github.com/openai/codex/pull/62415)  在 shell 快照文件系统测试中启用网络访问 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#62419](https://github.com/openai/codex/pull/62419)  在 `thread/sample` 中支持按样本覆盖模型设置 [@keyz](https://github.com/keyz)  
  - [#62420](https://github.com/openai/codex/pull/62420)  将注入响应项时返回的 Future 装箱 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62421](https://github.com/openai/codex/pull/62421)  透传连接器结果时拒绝接受提供方查询参数 [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62423](https://github.com/openai/codex/pull/62423)  在代码模式的采样请求中包含嵌套的应用工具结果 [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62430](https://github.com/openai/codex/pull/62430)  在代码模式中支持按工具预加载 JavaScript [@hlevy-openai](https://github.com/hlevy-openai)  
  - [#62432](https://github.com/openai/codex/pull/62432)  为配置服务器加载器添加需要主动启用的 OAuth 发现功能 [@vishnu-oai](https://github.com/vishnu-oai)  
  - [#62434](https://github.com/openai/codex/pull/62434)  扩大不同身份验证配置下连接器结果元数据的覆盖范围 [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62435](https://github.com/openai/codex/pull/62435)  允许扩展程序向 MCP 工具请求附加元数据 [@tepman-oai](https://github.com/tepman-oai)  
  - [#62437](https://github.com/openai/codex/pull/62437)  将 Git 工作树状态查询推迟到轮次开始时 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#62439](https://github.com/openai/codex/pull/62439)  添加 Windows MXC 沙盒启动诊断信息 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#62447](https://github.com/openai/codex/pull/62447)  更新 `openai-docs` 技能以涵盖 GPT-6.2 [@kkahadze-oai](https://github.com/kkahadze-oai)  
  - [#62474](https://github.com/openai/codex/pull/62474)  通过 Responses WebSockets 发送已获授权的连接器结果 [@ssetty-oai](https://github.com/ssetty-oai)  
  - [#62476](https://github.com/openai/codex/pull/62476)  对代码模式的所有主机连接使用 gRPC [@cconger](https://github.com/cconger)  
  - [#62477](https://github.com/openai/codex/pull/62477)  将 `spawn_thread` 中用于启动线程的 Future 装箱 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62489](https://github.com/openai/codex/pull/62489)  在关联的 Guardian 审查中遵循弹性预算设置 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62496](https://github.com/openai/codex/pull/62496)  跨 Codex 线程刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#62499](https://github.com/openai/codex/pull/62499)  在模型发现结果中显示 Daybreak 的可用性 [@igorrybalka-oai](https://github.com/igorrybalka-oai)  
  - [#62507](https://github.com/openai/codex/pull/62507)  添加用于跟踪 `exec_command` 延迟的 Statsig 计数器 [@jif-oai](https://github.com/jif-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.172.0)  

-    2026-11-23  

<a name="section-103"></a>

###   Codex App  26.1120   

<a name="新功能"></a>

<a name="section-104"></a>

### 新功能

  - 打开 CSV 文件即可按表格形式预览其内容。选择 View source 即可在同一标签页中编辑该文件。 
  - 打开另一个 Markdown 文件时，编辑器会沿用您上次使用的视图（源码或预览）。 

<a name="性能改进和问题修复"></a>

<a name="section-105"></a>

### 性能改进和问题修复

  - 在 Windows 上审查分支时，即使许多文件的路径很长，现在也能正确统计变更的文件数和行数。 
  - 修复了部分 HTML 文件因内嵌大型图片或视频而无法打开预览的问题。 
  - 自 11 月 24 日更新后，即使安全检查中断了回复，您在本地聊天中发送的引导消息也会按原顺序保持可见。 

-    2026-11-20  

<a name="section-106"></a>

###   Codex CLI 0.171.0   

````
$ npm install -g @openai/codex@0.171.0
````

查看详情  

<a name="新功能"></a>

<a name="section-107"></a>

## 新功能

  - 模型目录新增 GPT-6.2 Sol 和 Astra，默认选中 Sol。（[#62106](https://github.com/openai/codex/pull/62106) ） 
  - TUI 工作空间现已默认启用，可在主对话旁查看支持搜索的文档预览、图片预览和子智能体对话记录。（[#61352](https://github.com/openai/codex/pull/61352) 、[#61888](https://github.com/openai/codex/pull/61888) 、[#61889](https://github.com/openai/codex/pull/61889) 、[#61919](https://github.com/openai/codex/pull/61919) 、[#62157](https://github.com/openai/codex/pull/62157) ） 
  - 非 Vim 模式的提示词编辑器新增可配置的撤销和重做快捷键，也支持恢复附件和大段粘贴内容。（[#61954](https://github.com/openai/codex/pull/61954) ） 
  - 新增 `codex exec --remote <ADDR>`，可在现有 App Server 上启动或恢复非交互式会话。（[#61707](https://github.com/openai/codex/pull/61707) ） 
  - 新增 `/rc` 和 `/remote`，可在 TUI 中管理本机的远程控制功能并显示设备配对码。（[#62121](https://github.com/openai/codex/pull/62121) ） 
  - 启用 `tui_extensions_statusline` 后，可通过 `/statusline` 选择和编写自定义 MCP 状态栏。（[#61979](https://github.com/openai/codex/pull/61979) 、[#61988](https://github.com/openai/codex/pull/61988) 、[#62037](https://github.com/openai/codex/pull/62037) ） 

<a name="问题修复"></a>

<a name="section-108"></a>

## 问题修复

  - 切换或恢复会话时，草稿、排队的后续消息和被中断的输入都会保留在原线程中。（[#61216](https://github.com/openai/codex/pull/61216) ） 
  - 更改工作目录时会保留完整的权限配置文件。（[#61195](https://github.com/openai/codex/pull/61195) ） 
  - 较早轮次的完成事件即使延迟到达，也不会再取消较新轮次的审批。（[#61801](https://github.com/openai/codex/pull/61801) ） 
  - 在当前轮次执行期间追加指示时，汇总差异中会保留此前的修改。（[#61820](https://github.com/openai/codex/pull/61820) ） 
  - 修复了滚动时意外插入字符、编辑器光标跳动，以及重绘时使用旧终端尺寸的问题。（[#62139](https://github.com/openai/codex/pull/62139) 、[#62174](https://github.com/openai/codex/pull/62174) 、[#62175](https://github.com/openai/codex/pull/62175) ） 
  - 修复了企业 MCP 登录问题，现可使用仅签发 ID 令牌而不签发刷新令牌的身份提供商登录。（[#62129](https://github.com/openai/codex/pull/62129) ） 

<a name="维护更新"></a>

<a name="section-109"></a>

## 维护更新

  - 源码构建和发布工具现已使用 Rust 1.99.1。（[#61205](https://github.com/openai/codex/pull/61205) ） 
  - 更新了 XML 依赖项，并移除了已过时的安全公告例外项。（[#62068](https://github.com/openai/codex/pull/62068) ） 

<a name="变更日志"></a>

<a name="section-110"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.170.0...rust-v0.171.0](https://github.com/openai/codex/compare/rust-v0.170.0...rust-v0.171.0) 

  - [#61178](https://github.com/openai/codex/pull/61178)  支持按对话选择云端轮次的速度 [@bc-openai](https://github.com/bc-openai)  
  - [#61180](https://github.com/openai/codex/pull/61180)  回收已弃用的受信任 Git 代码仓库 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61181](https://github.com/openai/codex/pull/61181)  修复无索引线程按最近活动时间升序排列时的分页问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61182](https://github.com/openai/codex/pull/61182)  支持重命名云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#61183](https://github.com/openai/codex/pull/61183)  修复重建 TUI 会话时派生来源的元数据 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61185](https://github.com/openai/codex/pull/61185)  将 Guardian 上下文限制推迟到准备请求时应用 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61186](https://github.com/openai/codex/pull/61186)  计划项完成后仍保持其 ID 唯一 [@neerajrj-oai](https://github.com/neerajrj-oai)  
  - [#61187](https://github.com/openai/codex/pull/61187)  为 Bazel CI 和发布流程添加经过身份验证的 GCS 缓存 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#61194](https://github.com/openai/codex/pull/61194)  移除多余的旧版权限辅助函数 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61195](https://github.com/openai/codex/pull/61195)  更新工作目录时保留权限配置文件 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61196](https://github.com/openai/codex/pull/61196)  在插入历史记录可能导致内嵌图片预览滚动之前清除预览 [@dob-oai](https://github.com/dob-oai)  
  - [#61197](https://github.com/openai/codex/pull/61197)  完善远程留言板和时钟的文档说明 [@anp-oai](https://github.com/anp-oai)  
  - [#61198](https://github.com/openai/codex/pull/61198)  支持有序挂起和恢复智能体树 [@bryanashley](https://github.com/bryanashley)  
  - [#61199](https://github.com/openai/codex/pull/61199)  调整运行轨迹回放，使其符合使用同一二进制文件的约定 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#61200](https://github.com/openai/codex/pull/61200)  在 `StatusLine` 中统一缓存 TUI 状态内容和布局 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61201](https://github.com/openai/codex/pull/61201)  整理 Rust 错误处理逻辑和 OTLP 测试断言 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61205](https://github.com/openai/codex/pull/61205)  将 Rust 工具链升级至 1.99.1 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61206](https://github.com/openai/codex/pull/61206)  对 x32 系统调用强制执行 Linux seccomp 限制 [@dhavalkapil-oai](https://github.com/dhavalkapil-oai)  
  - [#61207](https://github.com/openai/codex/pull/61207)  为工作负载身份验证添加 SPIFFE JWT-SVID 支持 [@cooper-oai](https://github.com/cooper-oai)  
  - [#61210](https://github.com/openai/codex/pull/61210)  在供模型使用的线程历史记录中保留 TUI 委派提示词 [@won-openai](https://github.com/won-openai)  
  - [#61211](https://github.com/openai/codex/pull/61211)  支持配置本地状态栏提供程序 [@joesavona](https://github.com/joesavona)  
  - [#61212](https://github.com/openai/codex/pull/61212)  支持持久保存选定的状态栏提供程序 [@joesavona](https://github.com/joesavona)  
  - [#61213](https://github.com/openai/codex/pull/61213)  支持模型目录中的应用使用说明 [@goodman-oai](https://github.com/goodman-oai)  
  - [#61215](https://github.com/openai/codex/pull/61215)  根据已接受的用户输入统计听写用量 [@chrisdong-oai](https://github.com/chrisdong-oai)  
  - [#61216](https://github.com/openai/codex/pull/61216)  恢复 TUI 会话时保留线程输入 [@bc-openai](https://github.com/bc-openai)  
  - [#61218](https://github.com/openai/codex/pull/61218)  在智能体概览中隐藏已附加的线程 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61219](https://github.com/openai/codex/pull/61219)  查看只读历史记录时隐藏 TUI 状态详情 [@joesavona](https://github.com/joesavona)  
  - [#61220](https://github.com/openai/codex/pull/61220)  对应用启动时列出的重复工具进行去重 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61221](https://github.com/openai/codex/pull/61221)  通过 npm 包装程序转发重复信号 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61222](https://github.com/openai/codex/pull/61222)  将运行轨迹数据分片压缩存储 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#61224](https://github.com/openai/codex/pull/61224)  在 Windows 运行时注册错误中包含 AppX 事件 ID [@zm-oai](https://github.com/zm-oai)  
  - [#61227](https://github.com/openai/codex/pull/61227)  在 MXC 进程启动失败时提供 Win32 错误代码 [@zm-oai](https://github.com/zm-oai)  
  - [#61228](https://github.com/openai/codex/pull/61228)  补上实时通话测试辅助函数中缺失的分号 [@bc-openai](https://github.com/bc-openai)  
  - [#61248](https://github.com/openai/codex/pull/61248)  支持在 MCP 清单中列出状态栏提供程序 [@joesavona](https://github.com/joesavona)  
  - [#61249](https://github.com/openai/codex/pull/61249)  解析 MCP 状态栏提供程序并读取线程范围内的资源 [@joesavona](https://github.com/joesavona)  
  - [#61250](https://github.com/openai/codex/pull/61250)  为状态栏提供程序添加有上限的流式发现机制 [@joesavona](https://github.com/joesavona)  
  - [#61251](https://github.com/openai/codex/pull/61251)  基于后端 trait 重构历史记录和笔记工具 [@euroelessar](https://github.com/euroelessar)  
  - [#61253](https://github.com/openai/codex/pull/61253)  将运行轨迹记录移至后台工作线程 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#61254](https://github.com/openai/codex/pull/61254)  修复 bubblewrap 和语音构建中的 Bazel 工具解析问题 [@bencodes-oai](https://github.com/bencodes-oai)  
  - [#61255](https://github.com/openai/codex/pull/61255)  获取 V8 的 Python 依赖项时使用 `PIP_INDEX_URL` [@bencodes-oai](https://github.com/bencodes-oai)  
  - [#61256](https://github.com/openai/codex/pull/61256)  在 Linux 网络沙盒过滤器中阻止 `request_key` [@dhavalkapil-oai](https://github.com/dhavalkapil-oai)  
  - [#61257](https://github.com/openai/codex/pull/61257)  在各项客户端操作中保留 MCP 注册范围 [@sayan-oai](https://github.com/sayan-oai)  
  - [#61259](https://github.com/openai/codex/pull/61259)  更新实时模型并使用各提供商的默认语音设置 [@cooper-oai](https://github.com/cooper-oai)  
  - [#61260](https://github.com/openai/codex/pull/61260)  支持 ERS v1 和 v2 隧道 JWT [@dines-oai](https://github.com/dines-oai)  
  - [#61263](https://github.com/openai/codex/pull/61263)  重构会话窗口访问逻辑和异步压缩测试的初始化流程 [@maxj-oai](https://github.com/maxj-oai)  
  - [#61264](https://github.com/openai/codex/pull/61264)  在共享 HTTP 客户端中启用 gzip 和 zstd 支持 [@joeyp-openai](https://github.com/joeyp-openai)  
  - [#61272](https://github.com/openai/codex/pull/61272)  在状态栏 MCP 请求中设置环境字段 [@anp-oai](https://github.com/anp-oai)  
  - [#61276](https://github.com/openai/codex/pull/61276)  整合 Windows 文件系统辅助程序的沙盒准备流程 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61283](https://github.com/openai/codex/pull/61283)  允许为 MCP 运行时配置显式传入贡献来源的上下文 [@sayan-oai](https://github.com/sayan-oai)  
  - [#61286](https://github.com/openai/codex/pull/61286)  新增市场自动更新设置并保留该设置 [@smurching-oai](https://github.com/smurching-oai)  
  - [#61337](https://github.com/openai/codex/pull/61337)  集中管理受管网络代理的启动流程 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61338](https://github.com/openai/codex/pull/61338)  在运行轨迹中记录经主机确认的代码模式等待目标 [@tz-openai](https://github.com/tz-openai)  
  - [#61339](https://github.com/openai/codex/pull/61339)  添加会话级存储，确保模型使用的 ID 保持稳定 [@anp-oai](https://github.com/anp-oai)  
  - [#61341](https://github.com/openai/codex/pull/61341)  支持主动启用提示词图片净化处理 [@vivi](https://github.com/vivi)  
  - [#61342](https://github.com/openai/codex/pull/61342)  取消已弃用的云端线程列表请求 [@bc-openai](https://github.com/bc-openai)  
  - [#61343](https://github.com/openai/codex/pull/61343)  使用第一条直接输入为已保存的旁支对话命名 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61344](https://github.com/openai/codex/pull/61344)  支持为注入的历史记录逐项设置保留政策 [@vivi](https://github.com/vivi)  
  - [#61345](https://github.com/openai/codex/pull/61345)  支持为异步 Guardian 请求主动启用弹性预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61346](https://github.com/openai/codex/pull/61346)  对 Guardian 分类器的证据条目应用弹性上限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61347](https://github.com/openai/codex/pull/61347)  在弹性分配上下文之前为条目 ID 预留空间 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61349](https://github.com/openai/codex/pull/61349)  为 Deno 和 Google Cloud SDK 添加受管 CA 默认设置 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61350](https://github.com/openai/codex/pull/61350)  在 TUI 状态中显示已生效的云端模型选择 [@bc-openai](https://github.com/bc-openai)  
  - [#61351](https://github.com/openai/codex/pull/61351)  提供规范化的网络代理策略模式 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61352](https://github.com/openai/codex/pull/61352)  将 TUI 工作空间标记为稳定功能并默认启用 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61353](https://github.com/openai/codex/pull/61353)  集中处理 TUI 只读视图检查 [@bc-openai](https://github.com/bc-openai)  
  - [#61354](https://github.com/openai/codex/pull/61354)  避免重写未更改的 Guardian 通道说明 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61355](https://github.com/openai/codex/pull/61355)  将 Bazel rules_rs 升级至 0.2.3 [@seanh-oai](https://github.com/seanh-oai)  
  - [#61356](https://github.com/openai/codex/pull/61356)  支持将 MCP 重新投影推迟到下一个常规轮次 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#61357](https://github.com/openai/codex/pull/61357)  明确移除配置文件中的 MCP 服务器时的作用范围 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61358](https://github.com/openai/codex/pull/61358)  为 exec-server 进程启动添加结构化错误类型 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#61359](https://github.com/openai/codex/pull/61359)  以线程工作目录为基准解析排队附件的路径 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61365](https://github.com/openai/codex/pull/61365)  将 MCP 状态发现限制在请求的分页范围内 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61369](https://github.com/openai/codex/pull/61369)  在诊断和沙盒检查中使用原生权限配置文件 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61370](https://github.com/openai/codex/pull/61370)  从纳入版本控制的 Bazel 配置中移除 BuildBuddy 预设 [@hintz-openai](https://github.com/hintz-openai)  
  - [#61371](https://github.com/openai/codex/pull/61371)  支持为 macOS 发布流程主动启用 signer-service [@tarunoai](https://github.com/tarunoai)  
  - [#61372](https://github.com/openai/codex/pull/61372)  支持为 Linux 沙盒主动启用透明 TCP 路由 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61374](https://github.com/openai/codex/pull/61374)  将已安装插件的推荐过滤逻辑交由端点处理 [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#61379](https://github.com/openai/codex/pull/61379)  移除未使用的工作空间条目并简化 Rust 代码 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#61380](https://github.com/openai/codex/pull/61380)  支持在对话记录表格中用鼠标按单元格选择内容 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61381](https://github.com/openai/codex/pull/61381)  更新上下文历史记录中有关执行框架来源的注释 [@vivi](https://github.com/vivi)  
  - [#61382](https://github.com/openai/codex/pull/61382)  改为同步读取时钟并移除客户端时钟请求 [@euroelessar](https://github.com/euroelessar)  
  - [#61383](https://github.com/openai/codex/pull/61383)  打开新对话时保持编辑器可响应 [@bc-openai](https://github.com/bc-openai)  
  - [#61384](https://github.com/openai/codex/pull/61384)  对模型目录进行分区时支持 Orbit 请求发起方 [@bromano-oai](https://github.com/bromano-oai)  
  - [#61385](https://github.com/openai/codex/pull/61385)  为代码模式的 gRPC 流添加可配置的空闲心跳 [@surajs-oai](https://github.com/surajs-oai)  
  - [#61386](https://github.com/openai/codex/pull/61386)  跨轮次复用云端插件目录，直至目录失效 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#61387](https://github.com/openai/codex/pull/61387)  在工具状态更改时刷新插件推荐 [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#61388](https://github.com/openai/codex/pull/61388)  在发布构建中包含 Windows 沙盒服务 [@zm-oai](https://github.com/zm-oai)  
  - [#61389](https://github.com/openai/codex/pull/61389)  将载荷装箱以减少会话提交通道的内存占用 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61390](https://github.com/openai/codex/pull/61390)  压缩时保留当前生效的附加上下文 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#61391](https://github.com/openai/codex/pull/61391)  合并前对受管网络要求进行规范化 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61393](https://github.com/openai/codex/pull/61393)  为云端插件来源位置添加可选的发布版本 ID [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#61394](https://github.com/openai/codex/pull/61394)  支持主动启用以文件存储工具音频的功能 [@hung-oai](https://github.com/hung-oai)  
  - [#61395](https://github.com/openai/codex/pull/61395)  从配置中移除旧版沙盒策略访问器 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61397](https://github.com/openai/codex/pull/61397)  支持在 App Server 中选择默认模型提供商 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#61398](https://github.com/openai/codex/pull/61398)  恢复 Codex 应用工具的共享连接器元数据 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#61400](https://github.com/openai/codex/pull/61400)  云端目录不完整时按指数退避策略重试 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#61401](https://github.com/openai/codex/pull/61401)  在访问密钥环之前释放 MCP OAuth 读锁 [@celia-oai](https://github.com/celia-oai)  
  - [#61402](https://github.com/openai/codex/pull/61402)  更新 TUI 网络安全通知中的 Daybreak 链接 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#61403](https://github.com/openai/codex/pull/61403)  为当前显示的线程添加结构化状态栏快照 [@joesavona](https://github.com/joesavona)  
  - [#61405](https://github.com/openai/codex/pull/61405)  在 TUI 状态界面中显示主执行器的工作空间 [@joesavona](https://github.com/joesavona)  
  - [#61408](https://github.com/openai/codex/pull/61408)  在状态栏状态数据中提供 Token 总用量 [@joesavona](https://github.com/joesavona)  
  - [#61409](https://github.com/openai/codex/pull/61409)  在状态栏状态数据中提供上下文用量 [@joesavona](https://github.com/joesavona)  
  - [#61410](https://github.com/openai/codex/pull/61410)  在状态栏状态数据中提供线程费用，并拒绝读取过时的用量数据 [@joesavona](https://github.com/joesavona)  
  - [#61411](https://github.com/openai/codex/pull/61411)  忽略过时的工作空间标题请求和已归档的消息 [@joesavona](https://github.com/joesavona)  
  - [#61415](https://github.com/openai/codex/pull/61415)  在结构化状态栏数据中提供工作空间标题 [@joesavona](https://github.com/joesavona)  
  - [#61417](https://github.com/openai/codex/pull/61417)  在状态栏状态数据中提供 Codex 速率限制 [@joesavona](https://github.com/joesavona)  
  - [#61418](https://github.com/openai/codex/pull/61418)  要求使用政府工作空间才能访问政府后端 [@jackz100](https://github.com/jackz100)  
  - [#61419](https://github.com/openai/codex/pull/61419)  在 WSL 中使用 wslpath 解析粘贴的 Windows 路径 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61420](https://github.com/openai/codex/pull/61420)  在设置 GCP 时清除用户指定的端点覆盖值 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#61421](https://github.com/openai/codex/pull/61421)  查找模型时使用线程级模型目录 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#61422](https://github.com/openai/codex/pull/61422)  支持通过键盘选择对话记录中的表格内容 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61424](https://github.com/openai/codex/pull/61424)  折叠工具组后重新填满对话记录的可视区域 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61426](https://github.com/openai/codex/pull/61426)  默认为 Amazon Bedrock 启用增量工具 [@akira-oai](https://github.com/akira-oai)  
  - [#61428](https://github.com/openai/codex/pull/61428)  要求 Portals TCP 隧道提供 OAuth CONNECT 元数据 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#61429](https://github.com/openai/codex/pull/61429)  在步骤准备阶段刷新云端插件和技能目录 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#61430](https://github.com/openai/codex/pull/61430)  为 MCP OAuth 凭据存储锁添加监测 [@celia-oai](https://github.com/celia-oai)  
  - [#61434](https://github.com/openai/codex/pull/61434)  结束已弃用的工具调度跟踪并标记为已中止 [@maxj-oai](https://github.com/maxj-oai)  
  - [#61437](https://github.com/openai/codex/pull/61437)  避免为执行清理钩子而启动休眠的 REPL 服务器 [@dob-oai](https://github.com/dob-oai)  
  - [#61438](https://github.com/openai/codex/pull/61438)  在 TUI 中使用提供商的默认 RPC [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#61444](https://github.com/openai/codex/pull/61444)  为共享 MCP 服务器添加进程级启动目录 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61446](https://github.com/openai/codex/pull/61446)  为 `thread/list` 添加按线程 ID 指定包含项的过滤器 [@btraut-openai](https://github.com/btraut-openai)  
  - [#61449](https://github.com/openai/codex/pull/61449)  在接纳轮次之前显式刷新云端目录 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#61452](https://github.com/openai/codex/pull/61452)  支持选择在上下文窗口提示中呈现工具输出 [@euroelessar](https://github.com/euroelessar)  
  - [#61461](https://github.com/openai/codex/pull/61461)  重构会话邮件记录和压缩元数据采集逻辑 [@euroelessar](https://github.com/euroelessar)  
  - [#61465](https://github.com/openai/codex/pull/61465)  将 JSON 字节计数移入 `codex-utils-string` [@euroelessar](https://github.com/euroelessar)  
  - [#61473](https://github.com/openai/codex/pull/61473)  在确认完成之前持久保存带时间戳的实时帧 [@zahan-oai](https://github.com/zahan-oai)  
  - [#61480](https://github.com/openai/codex/pull/61480)  支持按快照分页读取已持久保存的实时历史记录 [@zahan-oai](https://github.com/zahan-oai)  
  - [#61481](https://github.com/openai/codex/pull/61481)  切换云端会话期间允许按 Ctrl+C 退出 [@bc-openai](https://github.com/bc-openai)  
  - [#61486](https://github.com/openai/codex/pull/61486)  已归档的线程保持只读，并支持在 TUI 中取消归档 [@bc-openai](https://github.com/bc-openai)  
  - [#61488](https://github.com/openai/codex/pull/61488)  加固 Git 远程仓库信息收集流程，并限制收集的远程 URL 元数据 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#61490](https://github.com/openai/codex/pull/61490)  在导航就绪前保留当前云任务 [@bc-openai](https://github.com/bc-openai)  
  - [#61494](https://github.com/openai/codex/pull/61494)  通过功能开关控制是否按环境说明上下文和权限 [@sayan-oai](https://github.com/sayan-oai)  
  - [#61535](https://github.com/openai/codex/pull/61535)  为 Responses 请求添加可信的请求来源国家元数据 [@goodman-oai](https://github.com/goodman-oai)  
  - [#61562](https://github.com/openai/codex/pull/61562)  统一采样和压缩过程中模型请求钩子的生命周期 [@tz-openai](https://github.com/tz-openai)  
  - [#61577](https://github.com/openai/codex/pull/61577)  在完成请求并核算用量后添加响应处理步骤 [@tz-openai](https://github.com/tz-openai)  
  - [#61578](https://github.com/openai/codex/pull/61578)  在开始执行工具前重新检查运行预算 [@tz-openai](https://github.com/tz-openai)  
  - [#61579](https://github.com/openai/codex/pull/61579)  支持非整数运行预算和可配置的上下文提醒 [@tz-openai](https://github.com/tz-openai)  
  - [#61580](https://github.com/openai/codex/pull/61580)  将同步 MCP 后置钩子的成本计入运行预算 [@tz-openai](https://github.com/tz-openai)  
  - [#61581](https://github.com/openai/codex/pull/61581)  在因运行预算而停止时记录中性的中断标记 [@tz-openai](https://github.com/tz-openai)  
  - [#61582](https://github.com/openai/codex/pull/61582)  在共享预算耗尽时阻止启动新的运行任务 [@tz-openai](https://github.com/tz-openai)  
  - [#61583](https://github.com/openai/codex/pull/61583)  重构运行预算检查和轮次完成状态 [@tz-openai](https://github.com/tz-openai)  
  - [#61587](https://github.com/openai/codex/pull/61587)  为模型请求钩子添加请求 ID 和尝试序号 [@tz-openai](https://github.com/tz-openai)  
  - [#61595](https://github.com/openai/codex/pull/61595)  将 TUI 历史条目的查找范围限制在条目所属轮次内 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61596](https://github.com/openai/codex/pull/61596)  为每个后端分别维护智能体概览的刷新状态 [@bc-openai](https://github.com/bc-openai)  
  - [#61599](https://github.com/openai/codex/pull/61599)  报告云端流恢复失败并取消已弃用的读取操作 [@bc-openai](https://github.com/bc-openai)  
  - [#61600](https://github.com/openai/codex/pull/61600)  为云端对话启用自动标题 [@bc-openai](https://github.com/bc-openai)  
  - [#61619](https://github.com/openai/codex/pull/61619)  在归档任务时返回指挥中心 [@bc-openai](https://github.com/bc-openai)  
  - [#61622](https://github.com/openai/codex/pull/61622)  在历史记录工具指南中明确如何查找窗口 ID [@euroelessar](https://github.com/euroelessar)  
  - [#61663](https://github.com/openai/codex/pull/61663)  修复使用相对工作目录时的配置读取问题 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61686](https://github.com/openai/codex/pull/61686)  将插件清单的加载推迟到选中市场条目时 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61688](https://github.com/openai/codex/pull/61688)  在 TUI 中添加关于审查职责和风险的说明 [@bc-openai](https://github.com/bc-openai)  
  - [#61690](https://github.com/openai/codex/pull/61690)  在 TUI 目标中保留内嵌的粘贴文本 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61692](https://github.com/openai/codex/pull/61692)  修复状态详情中宽 Unicode 字符的截断问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61694](https://github.com/openai/codex/pull/61694)  取消操作时丢弃对实验性功能设置所做的未保存更改 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61697](https://github.com/openai/codex/pull/61697)  恢复终端原有的备用滚动模式 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61706](https://github.com/openai/codex/pull/61706)  重构 exec，使其使用共享的 App Server 客户端 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61707](https://github.com/openai/codex/pull/61707)  在 `codex exec` 中支持远程 App Server [@etraut-openai](https://github.com/etraut-openai)  
  - [#61709](https://github.com/openai/codex/pull/61709)  避免在智能体概览中读取旧版对话记录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61710](https://github.com/openai/codex/pull/61710)  为不可用的线程启用斜杠命令补全 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61711](https://github.com/openai/codex/pull/61711)  通过已注册的 URL 处理程序打开 Windows 桌面会话 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61713](https://github.com/openai/codex/pull/61713)  从外部编辑器返回后恢复终端的原始模式 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61724](https://github.com/openai/codex/pull/61724)  在 WSL 中将单行 ASCII 文本复制到剪贴板时使用 `clip.exe` [@etraut-openai](https://github.com/etraut-openai)  
  - [#61725](https://github.com/openai/codex/pull/61725)  修复历史记录搜索中 Unicode 字素的高亮显示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61726](https://github.com/openai/codex/pull/61726)  高亮显示提及搜索的匹配项时保持字素完整 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61727](https://github.com/openai/codex/pull/61727)  使用专用索引优化默认线程和已附加线程的列表查询 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#61730](https://github.com/openai/codex/pull/61730)  修复线程列表的迁移编号和测试初始化流程 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61731](https://github.com/openai/codex/pull/61731)  播放流光动画时保持 TUI 双向文本标题稳定 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61737](https://github.com/openai/codex/pull/61737)  在云端后端保留智能体消息的阶段信息 [@bc-openai](https://github.com/bc-openai)  
  - [#61738](https://github.com/openai/codex/pull/61738)  为轻量级 MCP 状态页复用匹配的线程清单 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61742](https://github.com/openai/codex/pull/61742)  在 TUI 中用云图标标记云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#61744](https://github.com/openai/codex/pull/61744)  明确 `exec_command` 针对不同 shell 的登录说明 [@zm-oai](https://github.com/zm-oai)  
  - [#61747](https://github.com/openai/codex/pull/61747)  重构历史记录和笔记工具的注册逻辑 [@euroelessar](https://github.com/euroelessar)  
  - [#61762](https://github.com/openai/codex/pull/61762)  补上提及文本截断测试中缺失的标签样式 [@tz-openai](https://github.com/tz-openai)  
  - [#61764](https://github.com/openai/codex/pull/61764)  简化历史记录和笔记工具的注册逻辑 [@euroelessar](https://github.com/euroelessar)  
  - [#61771](https://github.com/openai/codex/pull/61771)  从项目响应中移除数字位置值 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#61784](https://github.com/openai/codex/pull/61784)  在协议层集中管理权限配置文件兼容性辅助函数 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61785](https://github.com/openai/codex/pull/61785)  加强 workspace-write 配置测试 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61795](https://github.com/openai/codex/pull/61795)  为 Guardian 例行维护添加生命周期管理 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61797](https://github.com/openai/codex/pull/61797)  将 Guardian V3 例行维护接入 App Server [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61798](https://github.com/openai/codex/pull/61798)  为 Guardian v3 维护程序添加专用推理客户端 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61799](https://github.com/openai/codex/pull/61799)  让 Guardian 通过专用采样器执行例行维护 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61800](https://github.com/openai/codex/pull/61800)  明确受管人工命令检查点的稳定性 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61801](https://github.com/openai/codex/pull/61801)  较早轮次延迟完成时保留当前轮次的审批 [@jif-oai](https://github.com/jif-oai)  
  - [#61817](https://github.com/openai/codex/pull/61817)  按轮次 ID 隔离 App Server 的轮次元数据 [@jif-oai](https://github.com/jif-oai)  
  - [#61820](https://github.com/openai/codex/pull/61820)  在轮次中追加指示时保留汇总差异 [@jif-oai](https://github.com/jif-oai)  
  - [#61833](https://github.com/openai/codex/pull/61833)  创建子线程时避免不必要地复制运行条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61837](https://github.com/openai/codex/pull/61837)  避免从存储中重复读取已加载的线程元数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61840](https://github.com/openai/codex/pull/61840)  对降序排列的历史记录分页按需解析派生关系 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61841](https://github.com/openai/codex/pull/61841)  轮次中断时关闭延迟到达的命令审批项 [@jif-oai](https://github.com/jif-oai)  
  - [#61845](https://github.com/openai/codex/pull/61845)  将代码模式工具目录的构建推迟到首次访问时 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61846](https://github.com/openai/codex/pull/61846)  在多次执行之间复用代码模式工具目录 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61851](https://github.com/openai/codex/pull/61851)  允许通过网络策略启用透明 TCP 捕获 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61852](https://github.com/openai/codex/pull/61852)  向实验性客户端广播已读状态变更 [@yiqian-oai](https://github.com/yiqian-oai)  
  - [#61854](https://github.com/openai/codex/pull/61854)  允许通过模型元数据控制代码模式中的多智能体工具 [@jif-oai](https://github.com/jif-oai)  
  - [#61860](https://github.com/openai/codex/pull/61860)  支持为上游代理主动启用工具调用归因 [@hbuyle-oai](https://github.com/hbuyle-oai)  
  - [#61865](https://github.com/openai/codex/pull/61865)  根据匹配的缓存包报告远程插件的本地版本 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61866](https://github.com/openai/codex/pull/61866)  在线程列表中保留 SQLite 行元数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61871](https://github.com/openai/codex/pull/61871)  在版本变更时保留插件技能选择器中的排序 [@bc-openai](https://github.com/bc-openai)  
  - [#61878](https://github.com/openai/codex/pull/61878)  在原生 Mermaid 流程图中支持非嵌套子图 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61880](https://github.com/openai/codex/pull/61880)  渲染对话记录时保留本地 Markdown 文档链接的目标 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61887](https://github.com/openai/codex/pull/61887)  为 App Server 添加读取文件预览的辅助函数 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61888](https://github.com/openai/codex/pull/61888)  在 TUI 侧边栏中添加只读文档预览 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61889](https://github.com/openai/codex/pull/61889)  在文档预览中支持搜索、选择内容和通过链接导航 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61890](https://github.com/openai/codex/pull/61890)  在 TUI 中打开源文件链接时跳转至指定行和列 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61894](https://github.com/openai/codex/pull/61894)  确认收到智能体消息，并明确如何唤醒空闲的接收方 [@rjmarsan](https://github.com/rjmarsan)  
  - [#61896](https://github.com/openai/codex/pull/61896)  通过可配置的存储上限限制运行轨迹采集量 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#61897](https://github.com/openai/codex/pull/61897)  支持主动启用在环境上下文中包含 UTC 日期的功能 [@sayan-oai](https://github.com/sayan-oai)  
  - [#61898](https://github.com/openai/codex/pull/61898)  让 Linux 沙盒代理网桥的生命周期与启动器一致 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61900](https://github.com/openai/codex/pull/61900)  修复 Bubblewrap 0.12 的 proc 挂载回退机制检测 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61902](https://github.com/openai/codex/pull/61902)  先筛选线程列表，再扫描运行记录预览 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61908](https://github.com/openai/codex/pull/61908)  在 TUI 实时功能启动过程中传递每次通话专属的语音会话 ID [@chrisdong-oai](https://github.com/chrisdong-oai)  
  - [#61909](https://github.com/openai/codex/pull/61909)  支持为子智能体主动启用条目边界中断 [@jif-oai](https://github.com/jif-oai)  
  - [#61910](https://github.com/openai/codex/pull/61910)  保留原生沙盒可执行文件路径和 PTY 调度名称 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61911](https://github.com/openai/codex/pull/61911)  导出 Statsig 指标时默认使用 Zstandard 压缩 [@tvh-openai](https://github.com/tvh-openai)  
  - [#61915](https://github.com/openai/codex/pull/61915)  提供程序无效时回退到内置状态栏 [@joesavona](https://github.com/joesavona)  
  - [#61916](https://github.com/openai/codex/pull/61916)  中断子智能体时保留远程压缩摘要 [@jif-oai](https://github.com/jif-oai)  
  - [#61919](https://github.com/openai/codex/pull/61919)  在侧边栏中添加图片预览，并在回答后展示生成的图片 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61920](https://github.com/openai/codex/pull/61920)  跟踪对话文件，供 TUI 侧边栏使用 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61922](https://github.com/openai/codex/pull/61922)  在 TUI 侧边栏选择器中添加对话文件 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61926](https://github.com/openai/codex/pull/61926)  支持按线程 ID 和 Git 分支搜索智能体 [@bc-openai](https://github.com/bc-openai)  
  - [#61928](https://github.com/openai/codex/pull/61928)  将 App Server 的线程列表加锁逻辑封装到 `ThreadListState` 中 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61929](https://github.com/openai/codex/pull/61929)  按有序证据的截止位置固定 Guardian 审查视图 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#61931](https://github.com/openai/codex/pull/61931)  记录 Windows MXC 展开禁止读取的 glob 模式所需的时间 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#61934](https://github.com/openai/codex/pull/61934)  允许 App Server 并行恢复彼此独立的线程 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61939](https://github.com/openai/codex/pull/61939)  获取工作树状态较慢时保留已获得的部分 Git 元数据 [@ningyi-oai](https://github.com/ningyi-oai)  
  - [#61940](https://github.com/openai/codex/pull/61940)  在云端客户端中支持列出已保存的环境 [@bc-openai](https://github.com/bc-openai)  
  - [#61941](https://github.com/openai/codex/pull/61941)  通过专用辅助函数传递轮次开始时的客户端元数据 [@chrisdong-oai](https://github.com/chrisdong-oai)  
  - [#61942](https://github.com/openai/codex/pull/61942)  在 `WrappedSandboxCommand` 中集中处理 exec-server 的启动 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61945](https://github.com/openai/codex/pull/61945)  允许由主机发起的派生会话继承根会话 ID [@rhan-oai](https://github.com/rhan-oai)  
  - [#61946](https://github.com/openai/codex/pull/61946)  在嵌套的 Guardian 审批中包含外层工具上下文 [@ankushg](https://github.com/ankushg)  
  - [#61947](https://github.com/openai/codex/pull/61947)  在 Linux 沙盒中屏蔽系统 SSH 配置片段 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61949](https://github.com/openai/codex/pull/61949)  将用户输入的准备逻辑提取到 `codex-user-input` 中 [@anp-oai](https://github.com/anp-oai)  
  - [#61951](https://github.com/openai/codex/pull/61951)  重构编辑器的撤销和重做历史记录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61954](https://github.com/openai/codex/pull/61954)  为非 Vim 模式的提示词编辑器添加撤销和重做功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#61955](https://github.com/openai/codex/pull/61955)  对分页 `read_thread` 调用设置条目加载上限 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#61956](https://github.com/openai/codex/pull/61956)  启动云端线程时支持使用已保存的环境 [@bc-openai](https://github.com/bc-openai)  
  - [#61958](https://github.com/openai/codex/pull/61958)  在主机用量核算中支持按轮次处理额度耗尽的情况 [@rhan-oai](https://github.com/rhan-oai)  
  - [#61959](https://github.com/openai/codex/pull/61959)  冷恢复时预热已恢复的文件图片 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#61962](https://github.com/openai/codex/pull/61962)  在轮次输入加入队列前获取本地附件 [@anp-oai](https://github.com/anp-oai)  
  - [#61964](https://github.com/openai/codex/pull/61964)  为 SSH 隧道添加 HTTP/2 回退机制 [@richardopenai](https://github.com/richardopenai)  
  - [#61969](https://github.com/openai/codex/pull/61969)  在历史记录恢复后的预热测试中显式设置图片细节级别 [@bc-openai](https://github.com/bc-openai)  
  - [#61973](https://github.com/openai/codex/pull/61973)  在运行轨迹中保留已接受的工具输出和本地重置操作 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#61974](https://github.com/openai/codex/pull/61974)  为新建 TUI 对话添加云端环境选择器 [@bc-openai](https://github.com/bc-openai)  
  - [#61975](https://github.com/openai/codex/pull/61975)  简化 SSH 隧道并遵循系统 HTTPS 代理设置 [@richardopenai](https://github.com/richardopenai)  
  - [#61976](https://github.com/openai/codex/pull/61976)  在 TUI 配置面板中添加鼠标滚动速度设置 [@xma-oai](https://github.com/xma-oai)  
  - [#61977](https://github.com/openai/codex/pull/61977)  按当前使用的提供商维护 TUI 配额状态 [@joesavona](https://github.com/joesavona)  
  - [#61978](https://github.com/openai/codex/pull/61978)  根据当前计费套餐计算 TUI 线程用量 [@joesavona](https://github.com/joesavona)  
  - [#61979](https://github.com/openai/codex/pull/61979)  在 TUI 底栏中显示所选 MCP 状态栏提供程序的内容 [@joesavona](https://github.com/joesavona)  
  - [#61981](https://github.com/openai/codex/pull/61981)  使用最新状态轮询 MCP 状态栏提供程序，并限制读取量 [@joesavona](https://github.com/joesavona)  
  - [#61985](https://github.com/openai/codex/pull/61985)  配置或连接更改时刷新状态栏提供程序 [@joesavona](https://github.com/joesavona)  
  - [#61986](https://github.com/openai/codex/pull/61986)  启动线程时保留所选状态栏提供程序 [@joesavona](https://github.com/joesavona)  
  - [#61988](https://github.com/openai/codex/pull/61988)  为 `/statusline` 添加状态栏提供程序选择器 [@joesavona](https://github.com/joesavona)  
  - [#61990](https://github.com/openai/codex/pull/61990)  对状态栏提供程序故障进行分类并缩短错误消息 [@joesavona](https://github.com/joesavona)  
  - [#61993](https://github.com/openai/codex/pull/61993)  显示状态栏发现失败和查找超时信息 [@joesavona](https://github.com/joesavona)  
  - [#62034](https://github.com/openai/codex/pull/62034)  为自定义状态栏提供程序添加 TypeScript 接口约定 [@joesavona](https://github.com/joesavona)  
  - [#62036](https://github.com/openai/codex/pull/62036)  新增用于编写 MCP 状态栏的内置技能 [@joesavona](https://github.com/joesavona)  
  - [#62037](https://github.com/openai/codex/pull/62037)  支持通过 `/statusline` 编写自定义状态栏 [@joesavona](https://github.com/joesavona)  
  - [#62041](https://github.com/openai/codex/pull/62041)  添加状态栏提供程序使用情况的汇总指标 [@joesavona](https://github.com/joesavona)  
  - [#62045](https://github.com/openai/codex/pull/62045)  在每次进入线程后的首条提示词处记录状态栏模式 [@joesavona](https://github.com/joesavona)  
  - [#62046](https://github.com/openai/codex/pull/62046)  记录状态栏提供程序的启动和故障情况 [@joesavona](https://github.com/joesavona)  
  - [#62047](https://github.com/openai/codex/pull/62047)  区分图片附件上传和工具音频附件上传 [@seanh-oai](https://github.com/seanh-oai)  
  - [#62048](https://github.com/openai/codex/pull/62048)  在 TUI 快捷键帮助中添加键盘示意图 [@bc-openai](https://github.com/bc-openai)  
  - [#62050](https://github.com/openai/codex/pull/62050)  集中处理沙盒网络和 shell 凭据的设置 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62051](https://github.com/openai/codex/pull/62051)  将 `spawn_agent` 可列出的模型数量上限提高至 16 [@rhan-oai](https://github.com/rhan-oai)  
  - [#62055](https://github.com/openai/codex/pull/62055)  对安装程序 PATH 条目中的 shell 元字符进行转义 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62058](https://github.com/openai/codex/pull/62058)  停止在 Linux 沙盒中屏蔽系统 SSH 配置片段 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62061](https://github.com/openai/codex/pull/62061)  在 MCP 权限钩子测试中使用 Bazel 的 Python 运行时 [@bencodes-oai](https://github.com/bencodes-oai)  
  - [#62065](https://github.com/openai/codex/pull/62065)  在恢复和派生操作中拒绝相互冲突的远程端点 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62066](https://github.com/openai/codex/pull/62066)  修复轮次中断时的回复顺序和关闭处理逻辑 [@jif-oai](https://github.com/jif-oai)  
  - [#62067](https://github.com/openai/codex/pull/62067)  更新依赖锁定信息和 RustSec 安全公告例外项 [@jif-oai](https://github.com/jif-oai)  
  - [#62068](https://github.com/openai/codex/pull/62068)  升级 XML 依赖项并移除已过时的安全公告忽略项 [@jif-oai](https://github.com/jif-oai)  
  - [#62070](https://github.com/openai/codex/pull/62070)  在提示词前缀测试中允许使用扩充后的智能体候选模型列表 [@jif-oai](https://github.com/jif-oai)  
  - [#62071](https://github.com/openai/codex/pull/62071)  测试 App Server 恢复会话后是否保留提示词前缀 [@jif-oai](https://github.com/jif-oai)  
  - [#62072](https://github.com/openai/codex/pull/62072)  创建子智能体时保留客户端归因信息 [@jif-oai](https://github.com/jif-oai)  
  - [#62074](https://github.com/openai/codex/pull/62074)  简化 Guardian 历史记录审查的前置说明 [@swastik-oai](https://github.com/swastik-oai)  
  - [#62076](https://github.com/openai/codex/pull/62076)  在多次运行记录片段搜索之间复用正则表达式 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62079](https://github.com/openai/codex/pull/62079)  支持使用设备代码登录配置服务器 [@vishnu-oai](https://github.com/vishnu-oai)  
  - [#62080](https://github.com/openai/codex/pull/62080)  为内置 App 钩子添加经过策略检查的调度机制 [@jif-oai](https://github.com/jif-oai)  
  - [#62083](https://github.com/openai/codex/pull/62083)  按策略修订版本隔离 Guardian v2 的评分缓存 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#62085](https://github.com/openai/codex/pull/62085)  刷新写入时跳过重复的历史记录物化操作 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62089](https://github.com/openai/codex/pull/62089)  避免代码模式的智能体创建测试在准入阶段发生死锁 [@jif-oai](https://github.com/jif-oai)  
  - [#62090](https://github.com/openai/codex/pull/62090)  在 Guardian JSON 指令末尾添加对话记录的来源信息 [@jif-oai](https://github.com/jif-oai)  
  - [#62092](https://github.com/openai/codex/pull/62092)  压缩时先跳过近期运行记录，再读取头部信息 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62093](https://github.com/openai/codex/pull/62093)  让 v2 `send_message` 在成功时返回空输出 [@surajs-oai](https://github.com/surajs-oai)  
  - [#62094](https://github.com/openai/codex/pull/62094)  确保 Windows 沙盒密码包含每一类字符 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62095](https://github.com/openai/codex/pull/62095)  在回放之前对 Bedrock Mantle 的过程说明进行规范化 [@adhajar-oai](https://github.com/adhajar-oai)  
  - [#62096](https://github.com/openai/codex/pull/62096)  集中处理 App Server 的轮次错误转换 [@adi-oai](https://github.com/adi-oai)  
  - [#62099](https://github.com/openai/codex/pull/62099)  完善 Guardian 授权失效时的恢复说明 [@rjmarsan](https://github.com/rjmarsan)  
  - [#62100](https://github.com/openai/codex/pull/62100)  支持在继承的 PID 命名空间中使用透明 TCP [@adaml-oai](https://github.com/adaml-oai)  
  - [#62102](https://github.com/openai/codex/pull/62102)  提高 App Server 和登录集成测试的稳定性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62103](https://github.com/openai/codex/pull/62103)  在 WebSocket 启动预热期间保留跟踪上下文 [@wiltzius-openai](https://github.com/wiltzius-openai)  
  - [#62105](https://github.com/openai/codex/pull/62105)  更新目录元数据时保留插件运行时 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62106](https://github.com/openai/codex/pull/62106)  在模型目录中添加 GPT-6.2 Sol 和 Astra [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#62107](https://github.com/openai/codex/pull/62107)  记录 macOS 用户验证注册失败的诊断信息 [@bz-openai](https://github.com/bz-openai)  
  - [#62110](https://github.com/openai/codex/pull/62110)  在本地受管要求中支持 OTel 请求头辅助程序 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#62112](https://github.com/openai/codex/pull/62112)  即使没有已保存的哈希值，也信任内置的记忆会话钩子 [@nvogt-oai](https://github.com/nvogt-oai)  
  - [#62114](https://github.com/openai/codex/pull/62114)  为现有实时通话添加基于外部请求头的身份验证 [@shuo-openai](https://github.com/shuo-openai)  
  - [#62116](https://github.com/openai/codex/pull/62116)  提高 TUI 启动测试的稳定性，并扩大守护进程恢复测试的覆盖范围 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62120](https://github.com/openai/codex/pull/62120)  修复独立安装程序对 Node 启动器的检测 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62121](https://github.com/openai/codex/pull/62121)  新增 `/rc`，可在 TUI 中管理远程控制功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62122](https://github.com/openai/codex/pull/62122)  限制对 Windows 沙盒服务的控制权限 [@chess-oai](https://github.com/chess-oai)  
  - [#62124](https://github.com/openai/codex/pull/62124)  更新核心场景快照中的工具哈希值 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#62125](https://github.com/openai/codex/pull/62125)  在 Guardian v2 分析数据中包含分类器轮次 ID [@marksteinbrick-oai](https://github.com/marksteinbrick-oai)  
  - [#62126](https://github.com/openai/codex/pull/62126)  让 TUI 状态栏和终端标题共用选择器的初始化逻辑 [@bc-openai](https://github.com/bc-openai)  
  - [#62127](https://github.com/openai/codex/pull/62127)  在支持多个后端的会话恢复选择器中使用本地会话索引 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62128](https://github.com/openai/codex/pull/62128)  主机准备子会话时保留基础指令和开发者指令 [@jif-oai](https://github.com/jif-oai)  
  - [#62129](https://github.com/openai/codex/pull/62129)  支持在没有刷新令牌的情况下登录企业 MCP [@nicksteele-oai](https://github.com/nicksteele-oai)  
  - [#62131](https://github.com/openai/codex/pull/62131)  将身份验证存储归因测试与账户切换操作隔离 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62132](https://github.com/openai/codex/pull/62132)  以流式方式返回部分线程搜索结果，并支持取消搜索 [@matthewdavis-oai](https://github.com/matthewdavis-oai)  
  - [#62133](https://github.com/openai/codex/pull/62133)  为 Guardian v3 审查程序添加实时证据检索功能 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62134](https://github.com/openai/codex/pull/62134)  为 Guardian v3 中的每个智能体添加可复用的审查对话 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62135](https://github.com/openai/codex/pull/62135)  在 Guardian 中使用实时证据检索和订阅者收件箱 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62136](https://github.com/openai/codex/pull/62136)  向空闲的 Guardian 审查程序投递其订阅的证据 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62137](https://github.com/openai/codex/pull/62137)  移除固定留言板视图和批量订阅功能 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#62138](https://github.com/openai/codex/pull/62138)  获取 TUI 分析用线程列表时优先使用状态数据库 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#62139](https://github.com/openai/codex/pull/62139)  更新 `crossterm`，修复滚动时意外插入字符的问题 [@bc-openai](https://github.com/bc-openai)  
  - [#62140](https://github.com/openai/codex/pull/62140)  暂缓处理云端回复流，直至可以刷新历史记录 [@bc-openai](https://github.com/bc-openai)  
  - [#62141](https://github.com/openai/codex/pull/62141)  修复缺失或过时的 Windows 沙盒 Core 注册信息 [@zm-oai](https://github.com/zm-oai)  
  - [#62142](https://github.com/openai/codex/pull/62142)  为后端客户端添加音频转写功能 [@ax-openai](https://github.com/ax-openai)  
  - [#62144](https://github.com/openai/codex/pull/62144)  恢复线程时保留网页搜索提供商的归属信息 [@owenlin0](https://github.com/owenlin0)  
  - [#62145](https://github.com/openai/codex/pull/62145)  在账户更新中指示工作空间路由是否就绪 [@jonluca](https://github.com/jonluca)  
  - [#62146](https://github.com/openai/codex/pull/62146)  在 TUI 中批量处理鼠标滚轮事件 [@bc-openai](https://github.com/bc-openai)  
  - [#62149](https://github.com/openai/codex/pull/62149)  在 TUI 侧边栏选择器中显示子智能体及其状态 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62150](https://github.com/openai/codex/pull/62150)  取消阻塞 TUI 导航的云端概览刷新操作 [@bc-openai](https://github.com/bc-openai)  
  - [#62151](https://github.com/openai/codex/pull/62151)  限制云端回复流反复断开后的恢复尝试 [@bc-openai](https://github.com/bc-openai)  
  - [#62153](https://github.com/openai/codex/pull/62153)  降低 CLI 集成测试的开销 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62157](https://github.com/openai/codex/pull/62157)  在 TUI 侧边栏中打开子智能体对话记录 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62159](https://github.com/openai/codex/pull/62159)  支持从 TUI 中的活动链接打开子智能体对话记录 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#62160](https://github.com/openai/codex/pull/62160)  使用 pidfd 等待系统 `bwrap` 探测完成 [@bc-openai](https://github.com/bc-openai)  
  - [#62162](https://github.com/openai/codex/pull/62162)  提高 App Server 的 `app/list` 集成测试的稳定性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62163](https://github.com/openai/codex/pull/62163)  将 App Server 套接字中继移至 Codex CLI [@bolinfest](https://github.com/bolinfest)  
  - [#62165](https://github.com/openai/codex/pull/62165)  在托管网页搜索测试中等待搜索连接器就绪 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#62171](https://github.com/openai/codex/pull/62171)  提取 TUI 线程恢复的收尾逻辑 [@bc-openai](https://github.com/bc-openai)  
  - [#62172](https://github.com/openai/codex/pull/62172)  移除 MCP 权限请求钩子测试对 Python 的依赖 [@seanh-oai](https://github.com/seanh-oai)  
  - [#62174](https://github.com/openai/codex/pull/62174)  在 TUI 编辑器中输入时保持光标位置稳定 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62175](https://github.com/openai/codex/pull/62175)  修复 TUI 立即重绘时使用旧终端尺寸的问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#62176](https://github.com/openai/codex/pull/62176)  在 App Server v2 中提供 `bioPolicy` 错误信息 [@owenlin0](https://github.com/owenlin0)  
  - [#62183](https://github.com/openai/codex/pull/62183)  在启动准备阶段选择进程沙盒 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#62186](https://github.com/openai/codex/pull/62186)  将 HTTP/2 隧道的缓冲数据写入本地 TCP 写入端 [@richardopenai](https://github.com/richardopenai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.171.0)  

-    2026-11-19  

<a name="section-111"></a>

###   Codex App  26.1117   

<a name="新功能"></a>

<a name="section-112"></a>

### 新功能

  - 在文件查看器中打开 ZIP 文件，无需解压即可浏览其中的文件夹，并预览 PDF、图片等文件。 

<a name="性能改进和问题修复"></a>

<a name="section-113"></a>

### 性能改进和问题修复

  - 11 月 20 日的更新修复了一个问题：在较长的本地聊天中，Codex 仍在处理任务时，最近的活动记录有时会消失。 

-    2026-11-18  

<a name="section-114"></a>

###   ChatGPT iOS 版  1.2026.314   

<a name="新功能"></a>

<a name="section-115"></a>

### 新功能

  - 旁支对话现在会保存在已配对且兼容的计算机上，之后可从原任务中重新打开。 
  - 开始任务时，可使用新的项目选择器选择云端，也可选择一台已配对的计算机及其上的项目。 
  - 可为任务中的每个代码块和每处差异视图单独开启或关闭自动换行。 
  - 在 iPad 上，按 Command +  N  即可开始新的 Codex 任务。 

<a name="改进和问题修复"></a>

<a name="section-116"></a>

### 改进和问题修复

  - 子智能体指示器现在只统计仍在工作或等待的子智能体。从任务菜单中打开子智能体，即可再次查看已完成工作的子智能体，以及各自使用的模型和推理级别。 
  - 打开任务搜索结果时，键盘会自动收起。在 iPhone 上，任务列表中已折叠的分组会保持折叠状态。 
  - 在 1.2026.315 版本中，刷新任务列表和编辑器建议时出现卡顿的情况有所减少。 
  - 修复了从任务完成通知打开任务后编辑器无响应的问题。 
  - 修复了重新打开任务或返回应用时对话记录的滚动位置发生跳动的问题，也修复了滚动经过或展开内嵌视频时应用崩溃的问题。 
  - 即使先前的对话轮次仍显示为进行中，后续消息也不会再卡在队列中。 
  - 返回应用时，尚未保存的批注文字会保留下来。创建工作树时，现在也会保留文件名中含有带重音符号的字母或引号的未跟踪文件。 

-    2026-11-18  

<a name="section-117"></a>

###   Codex CLI 0.170.0   

````
$ npm install -g @openai/codex@0.170.0
````

查看详情  

<a name="新功能"></a>

<a name="section-118"></a>

## 新功能

  - TUI 中的实时语音通话现已支持 WebRTC 协商。（[#61172](https://github.com/openai/codex/pull/61172) ） 
  - OpenTelemetry HTTP 导出器现在可以自动刷新身份验证请求头。（[#61028](https://github.com/openai/codex/pull/61028) ） 
  - 新增实验性支持，允许在不同环境中使用同名的 MCP 服务器。（[#60905](https://github.com/openai/codex/pull/60905) ） 

<a name="问题修复"></a>

<a name="section-119"></a>

## 问题修复

  - WebSocket 请求过大时，现在会直接回退到 HTTP，避免不必要的重试。（[#60840](https://github.com/openai/codex/pull/60840) 、[#60841](https://github.com/openai/codex/pull/60841) ） 
  - 修复了取消操作、登录和退出登录期间处理 MCP OAuth 凭据时出现的竞态问题。（[#60849](https://github.com/openai/codex/pull/60849) 、[#60981](https://github.com/openai/codex/pull/60981) ） 
  - 改进了云端对话的自动重连机制。客户端重新连接时，现在会保留正在进行的恢复轮次。（[#60969](https://github.com/openai/codex/pull/60969) 、[#61014](https://github.com/openai/codex/pull/61014) ） 
  - 修复了 Windows 上文件替换、沙盒权限保留和运行时注册恢复方面的问题。（[#60872](https://github.com/openai/codex/pull/60872) 、[#60943](https://github.com/openai/codex/pull/60943) 、[#60944](https://github.com/openai/codex/pull/60944) ） 
  - 修复了权限更新方面的问题，以及子线程丢失现有沙盒限制的问题。（[#60936](https://github.com/openai/codex/pull/60936) 、[#61134](https://github.com/openai/codex/pull/61134) ） 
  - 移除了重复的文件搜索结果，并修复了搜索词包含空白字符时线程搜索结果摘要显示有误的问题。（[#60845](https://github.com/openai/codex/pull/60845) 、[#60846](https://github.com/openai/codex/pull/60846) ） 

<a name="文档"></a>

<a name="section-120"></a>

## 文档

  - 更新了沙盒文档，说明了权限配置文件和文件系统规则。（[#61133](https://github.com/openai/codex/pull/61133) ） 

<a name="变更日志"></a>

<a name="section-121"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.169.0...rust-v0.170.0](https://github.com/openai/codex/compare/rust-v0.169.0...rust-v0.170.0) 

  - [#60770](https://github.com/openai/codex/pull/60770)  根据请求类型推导历史记录工具和笔记工具的模式 [@euroelessar](https://github.com/euroelessar)  
  - [#60771](https://github.com/openai/codex/pull/60771)  在保存的历史记录中保留已分配给模型使用的 ID [@euroelessar](https://github.com/euroelessar)  
  - [#60773](https://github.com/openai/codex/pull/60773)  为子智能体的每个轮次解析已保存的 Daybreak 选项 [@sayan-oai](https://github.com/sayan-oai)  
  - [#60784](https://github.com/openai/codex/pull/60784)  集中处理同步审查时 Guardian 审查器的选择逻辑 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60839](https://github.com/openai/codex/pull/60839)  重放运行记录时保留先前留存的助手回复修订版本 [@euroelessar](https://github.com/euroelessar)  
  - [#60840](https://github.com/openai/codex/pull/60840)  WebSocket 请求过大时立即回退到 HTTP [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60841](https://github.com/openai/codex/pull/60841)  遵循对端声明的 WebSocket 消息大小限制 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60842](https://github.com/openai/codex/pull/60842)  改进 TUI 对线程标题生成失败的处理 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60845](https://github.com/openai/codex/pull/60845)  对来自重叠根目录的文件搜索结果去重 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60846](https://github.com/openai/codex/pull/60846)  修复搜索词包含空白字符时线程搜索结果摘要有误的问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60848](https://github.com/openai/codex/pull/60848)  在 GCP 上默认启用增量工具声明 [@akira-oai](https://github.com/akira-oai)  
  - [#60849](https://github.com/openai/codex/pull/60849)  防止过时的凭据覆盖已保存的 MCP OAuth 凭据 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#60871](https://github.com/openai/codex/pull/60871)  等待进程内的初始化握手完成 [@goodman-oai](https://github.com/goodman-oai)  
  - [#60872](https://github.com/openai/codex/pull/60872)  修复 Windows 上的原子写入问题，并更新构建维护流程 [@zm-oai](https://github.com/zm-oai)  
  - [#60882](https://github.com/openai/codex/pull/60882)  提高取消时序测试中跟踪记录的稳定性 [@bc-openai](https://github.com/bc-openai)  
  - [#60897](https://github.com/openai/codex/pull/60897)  使用 Responses API 推荐议题标签 [@GrantBirki](https://github.com/GrantBirki)  
  - [#60898](https://github.com/openai/codex/pull/60898)  在根元数据测试夹具中纳入随附的 bubblewrap [@sayan-oai](https://github.com/sayan-oai)  
  - [#60904](https://github.com/openai/codex/pull/60904)  对回答展示指令进行版本管理，并限制不受支持的载荷 [@psachdeva-oai](https://github.com/psachdeva-oai)  
  - [#60905](https://github.com/openai/codex/pull/60905)  在不同环境中分别管理同名的 MCP 服务器 [@sayan-oai](https://github.com/sayan-oai)  
  - [#60914](https://github.com/openai/codex/pull/60914)  为选定的 Code Mode 执行结果预留 Guardian 上下文预算 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60929](https://github.com/openai/codex/pull/60929)  切换后端时保留 Command Center 任务的归属关系 [@bc-openai](https://github.com/bc-openai)  
  - [#60936](https://github.com/openai/codex/pull/60936)  在 TUI 中转换权限时保留旧版沙盒模板 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60942](https://github.com/openai/codex/pull/60942)  在重放和压缩时保留各线程自身的模型 ID 状态 [@euroelessar](https://github.com/euroelessar)  
  - [#60943](https://github.com/openai/codex/pull/60943)  重复设置 Windows 沙盒时保留文件权限 [@zm-oai](https://github.com/zm-oai)  
  - [#60944](https://github.com/openai/codex/pull/60944)  在服务出现权限错误后校正 Windows 运行时的注册状态 [@zm-oai](https://github.com/zm-oai)  
  - [#60948](https://github.com/openai/codex/pull/60948)  在用户验证响应中返回生物识别类型 [@bdavis-oai](https://github.com/bdavis-oai)  
  - [#60962](https://github.com/openai/codex/pull/60962)  重构快捷键浮层中创建按键绑定的逻辑 [@bc-openai](https://github.com/bc-openai)  
  - [#60964](https://github.com/openai/codex/pull/60964)  在发送请求之前验证议题标签工具的 API 密钥 [@GrantBirki](https://github.com/GrantBirki)  
  - [#60969](https://github.com/openai/codex/pull/60969)  数据流短暂中断后，重新连接空闲的云端对话 [@bc-openai](https://github.com/bc-openai)  
  - [#60972](https://github.com/openai/codex/pull/60972)  在模型状态行中以小写字母显示服务层级名称 [@bc-openai](https://github.com/bc-openai)  
  - [#60977](https://github.com/openai/codex/pull/60977)  在请求中保留已分配的响应项 ID [@euroelessar](https://github.com/euroelessar)  
  - [#60981](https://github.com/openai/codex/pull/60981)  确保按需触发的 MCP OAuth 凭据刷新可以安全取消 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#61014](https://github.com/openai/codex/pull/61014)  客户端重新连接时保留正在进行的恢复轮次 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#61017](https://github.com/openai/codex/pull/61017)  记录移除推理重放内容的相关指标 [@akira-oai](https://github.com/akira-oai)  
  - [#61018](https://github.com/openai/codex/pull/61018)  将执行 HTTP 请求头辅助程序的逻辑提取到共享 crate 中 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#61028](https://github.com/openai/codex/pull/61028)  为 OTLP HTTP 导出器添加可刷新的请求头 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#61129](https://github.com/openai/codex/pull/61129)  简化非精选插件的缓存刷新流程 [@smurching-oai](https://github.com/smurching-oai)  
  - [#61133](https://github.com/openai/codex/pull/61133)  在沙盒测试和文档中使用权限配置文件 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61134](https://github.com/openai/codex/pull/61134)  在接收会话设置时对权限更新进行规范化处理 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61136](https://github.com/openai/codex/pull/61136)  恢复会话时，使用权限配置文件标签比较沙盒覆盖设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61138](https://github.com/openai/codex/pull/61138)  集中处理文件系统辅助程序的沙盒准备工作 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#61141](https://github.com/openai/codex/pull/61141)  当聊天窗格失去焦点时保留多行状态信息 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61144](https://github.com/openai/codex/pull/61144)  从 `Config` 中移除用于设置旧版沙盒策略的方法 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#61153](https://github.com/openai/codex/pull/61153)  修复代理返回 HTTP 503 时 Code Mode 会话接入的重试逻辑 [@seanh-oai](https://github.com/seanh-oai)  
  - [#61156](https://github.com/openai/codex/pull/61156)  禁用 DNSSEC 时忽略 Hickory 的 DNSSEC 安全公告 [@swastik-oai](https://github.com/swastik-oai)  
  - [#61163](https://github.com/openai/codex/pull/61163)  在直接审查时复用 Guardian 审查器的历史记录 [@swastik-oai](https://github.com/swastik-oai)  
  - [#61167](https://github.com/openai/codex/pull/61167)  以面板为单位重构 TUI 侧边栏布局和焦点处理逻辑 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#61172](https://github.com/openai/codex/pull/61172)  在 TUI 中通过协商建立实时语音通话 [@zahan-oai](https://github.com/zahan-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.170.0)  

-    2026-11-17  

<a name="section-122"></a>

###   GPT-6.2 Astra 和 GPT-6.2 Sol 现已在工作模式和 Codex 中提供   

现在，您可以在 ChatGPT 工作和 Codex 中使用 GPT-6.2 Astra 和 GPT-6.2 Sol。 对于最具挑战性的项目，例如在现有代码库中跨多个部分实现并测试一项改动，或将报告转换为符合您模板的幻灯片，请选择 Astra。 对于日常编程、写作和多步骤工作流程，请选择 Sol。 在同一付费方案下，使用 GPT-6.2 Sol 比使用 GPT-6.1 Sol 能完成更多任务。

订阅 Pro $200 方案的用户可以在 Ultrafast 模式下使用 GPT-6.2 Sol。订阅 Pro $500 方案的用户可以在 Ultrafast 模式下使用 GPT-6.2 Sol 和 GPT-6.2 Astra。 请参阅[模型](models.md) 了解如何选择模型，并参阅[速度](agent-configuration/speed.md) 了解订阅方案和工作空间要求。 如需了解更多详情，请阅读[发布公告](https://openai.com/index/introducing-gpt-6-2-astra-sol/) 。

-    2026-11-17  

<a name="section-123"></a>

###   Codex CLI 0.169.1   

````
$ npm install -g @openai/codex@0.169.1
````

查看详情  

<a name="维护"></a>

<a name="section-124"></a>

## 维护

暂无经核实的版本亮点。

<a name="变更日志"></a>

<a name="section-125"></a>

## 变更日志

完整变更日志： [https://github.com/openai/codex/compare/rust-v0.169.0...rust-v0.169.1](https://github.com/openai/codex/compare/rust-v0.169.0...rust-v0.169.1) 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.169.1)  

-    2026-11-13  

<a name="section-126"></a>

###   Codex CLI 0.169.0   

````
$ npm install -g @openai/codex@0.169.0
````

查看详情  

<a name="新功能"></a>

<a name="section-127"></a>

## 新功能

  - 主动启用终端工作空间后，可以打开多个侧栏聊天标签页。使用键盘或鼠标即可切换标签页，重启 Codex 后也可以重新打开保存在本地的侧栏聊天。（[#59784](https://github.com/openai/codex/pull/59784) 、[#60152](https://github.com/openai/codex/pull/60152) 、[#60181](https://github.com/openai/codex/pull/60181) ） 
  - 在智能体命令中心，可以按任务名称、提示词预览或工作目录搜索以往的任务。（[#60286](https://github.com/openai/codex/pull/60286) ） 
  - 在全屏对话记录中启用折叠轮次详情，即可在每条提示词下方收起该轮已完成的活动。回答仍然可见，工具输出也仍可搜索。（[#60554](https://github.com/openai/codex/pull/60554) 、[#60555](https://github.com/openai/codex/pull/60555) 、[#60556](https://github.com/openai/codex/pull/60556) 、[#60557](https://github.com/openai/codex/pull/60557) ） 
  - 现在可以在终端中添加或编辑自定义模型提供商。启用自定义网关接入流程后，可以在登录时创建提供商。通过 SSH 连接或没有本地浏览器时，可以使用设备代码登录支持此方式的网关。（[#59779](https://github.com/openai/codex/pull/59779) 、[#60009](https://github.com/openai/codex/pull/60009) 、[#60186](https://github.com/openai/codex/pull/60186) 、[#60486](https://github.com/openai/codex/pull/60486) 、[#60662](https://github.com/openai/codex/pull/60662) ） 
  - 在终端报告编辑器中按 `Ctrl+S` 即可将诊断 ZIP 文件保存到本地，即使上传功能已禁用也能保存。（[#60542](https://github.com/openai/codex/pull/60542) ） 
  - 在 macOS 和 Linux 上主动启用云端连接后，可以从终端发送图片、选择模型和推理强度，以及归档或恢复云端对话。（[#59828](https://github.com/openai/codex/pull/59828) 、[#60061](https://github.com/openai/codex/pull/60061) 、[#60635](https://github.com/openai/codex/pull/60635) 、[#60651](https://github.com/openai/codex/pull/60651) ） 

<a name="错误修复"></a>

<a name="section-128"></a>

## 错误修复

  - 在未受信任的目录中，即使指定了 `--sandbox workspace-write`，`codex exec` 也会保持项目配置和 MCP 服务器处于禁用状态。要明确将项目标记为受信任并保存此设置，请在运行 `codex exec` 或 `codex review` 时使用 `--trust`。（[#60041](https://github.com/openai/codex/pull/60041) ） 
  - 选择是，清除上下文并实施计划后，Codex 现在会将已批准的完整计划交给新会话。如果交接失败，当前会话会保持打开。（[#60763](https://github.com/openai/codex/pull/60763) ） 
  - 修复了 Windows 沙盒处理带引号的 `cmd.exe` 路径时的问题，以及处理工作目录的父目录不可读的 PowerShell 会话时的问题。（[#60624](https://github.com/openai/codex/pull/60624) 、[#60647](https://github.com/openai/codex/pull/60647) ） 
  - 在 macOS 上粘贴图片时，现在会保留图片的原始显示方向，并在剪贴板提供原生 PNG 或 JPEG 数据时使用该数据。（[#60455](https://github.com/openai/codex/pull/60455) ） 
  - 终端不再因等待共享 App Server 未报告的 MCP 服务器而一直处于忙碌状态。（[#60280](https://github.com/openai/codex/pull/60280) 、[#60622](https://github.com/openai/codex/pull/60622) ） 
  - 被中断的轮次现在会正常结束。延迟到达的中止请求或文件审批取消请求也不会再中断后续轮次。（[#59910](https://github.com/openai/codex/pull/59910) 、[#60700](https://github.com/openai/codex/pull/60700) ） 

<a name="文档"></a>

<a name="section-129"></a>

## 文档

  - 更新了 `openai-docs` 技能，重点解答有关 Codex 和 ChatGPT 工作的问题，指导用户首次设置 API，并专门说明了如何为整个团队配置 Codex。（[#59944](https://github.com/openai/codex/pull/59944) 、[#59949](https://github.com/openai/codex/pull/59949) ） 
  - 文档现在说明了 App Server 客户端如何在保留默认提供商设置的情况下，列出指定提供商的模型或为已配置的提供商授权网关。（[#59776](https://github.com/openai/codex/pull/59776) 、[#59819](https://github.com/openai/codex/pull/59819) ） 

<a name="维护更新"></a>

<a name="section-130"></a>

## 维护更新

  - 将随附的 SQLite 升级至 3.54，以纳入预写日志的相关修复。（[#60432](https://github.com/openai/codex/pull/60432) ） 
  - 升级插件市场时可以复用磁盘上已有的 Git 对象，从而减少重复下载。（[#60528](https://github.com/openai/codex/pull/60528) ） 

<a name="更新日志"></a>

<a name="section-131"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.168.0...rust-v0.169.0](https://github.com/openai/codex/compare/rust-v0.168.0...rust-v0.169.0) 

  - [#59739](https://github.com/openai/codex/pull/59739)  添加侧栏选择器和工作空间浮动快捷键面板 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59743](https://github.com/openai/codex/pull/59743)  使用请求头进行身份验证时，转发明确指定的网络安全访问计划 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#59745](https://github.com/openai/codex/pull/59745)  修复旧版 Windows 沙盒中 SYSTEM 对 bin 目录的访问权限 [@zm-oai](https://github.com/zm-oai)  
  - [#59746](https://github.com/openai/codex/pull/59746)  为云端用户消息添加带类型的提交回执 [@bc-openai](https://github.com/bc-openai)  
  - [#59749](https://github.com/openai/codex/pull/59749)  对 OpenAI MCP 请求和应用请求使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59750](https://github.com/openai/codex/pull/59750)  执行器凭据遭拒时停止恢复 Noise 中继连接 [@richardopenai](https://github.com/richardopenai)  
  - [#59752](https://github.com/openai/codex/pull/59752)  配置 Opus 的 Bazel 补丁并隔离身份验证测试 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#59754](https://github.com/openai/codex/pull/59754)  在每个线程中强制执行主机要求的网络安全访问计划 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#59759](https://github.com/openai/codex/pull/59759)  更新 WebSocket 依赖项的派生版本 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#59767](https://github.com/openai/codex/pull/59767)  添加侧栏标签页，支持以非阻塞方式创建侧栏聊天 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59768](https://github.com/openai/codex/pull/59768)  App Server 启动时不再预取插件发现数据 [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#59769](https://github.com/openai/codex/pull/59769)  在遥测中复用已解码的 WebSocket 事件类型 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#59770](https://github.com/openai/codex/pull/59770)  为主机管理的智能体添加共享服务层级支持 [@rhan-oai](https://github.com/rhan-oai)  
  - [#59772](https://github.com/openai/codex/pull/59772)  移除旧版沙盒策略构造函数 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59774](https://github.com/openai/codex/pull/59774)  移除旧版 Seatbelt 命令封装 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59776](https://github.com/openai/codex/pull/59776)  支持在 `model/list` 中选择已配置的提供商 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#59778](https://github.com/openai/codex/pull/59778)  在运行跟踪记录中提供受理元数据和代码单元链接 [@tz-openai](https://github.com/tz-openai)  
  - [#59779](https://github.com/openai/codex/pull/59779)  支持在终端用户界面（TUI）中编辑提供商配置 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#59780](https://github.com/openai/codex/pull/59780)  为 x86-64 musl 发布版本启用安全的相同代码折叠优化 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59783](https://github.com/openai/codex/pull/59783)  使 gRPC 代码模式连接的生命周期与活动会话保持一致 [@frantic-openai](https://github.com/frantic-openai)  
  - [#59784](https://github.com/openai/codex/pull/59784)  支持在 TUI 侧栏中打开多个聊天 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59785](https://github.com/openai/codex/pull/59785)  将消息生命周期状态与模型可见的条目 ID 解耦 [@euroelessar](https://github.com/euroelessar)  
  - [#59787](https://github.com/openai/codex/pull/59787)  支持通过凭据导出命令进行网关身份验证 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#59789](https://github.com/openai/codex/pull/59789)  在 TUI 中以 Markdown 格式渲染委派线程的消息 [@bc-openai](https://github.com/bc-openai)  
  - [#59792](https://github.com/openai/codex/pull/59792)  集中处理托管代理的准备工作和沙盒路由 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#59793](https://github.com/openai/codex/pull/59793)  支持在派生线程的历史记录中按更新边界分页 [@owenlin0](https://github.com/owenlin0)  
  - [#59794](https://github.com/openai/codex/pull/59794)  在请求模型生成内容前检查扩展程序的预算 [@rhan-oai](https://github.com/rhan-oai)  
  - [#59795](https://github.com/openai/codex/pull/59795)  在托管文件上传中支持可选的线程 ID [@lt-oai](https://github.com/lt-oai)  
  - [#59805](https://github.com/openai/codex/pull/59805)  在 x86-64 musl 发布构建中打包相对重定位条目 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59816](https://github.com/openai/codex/pull/59816)  收到未授权响应后重试网关凭据导出 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#59817](https://github.com/openai/codex/pull/59817)  在 TUI 中处理消息提交回执，并在提交状态未确定时保留草稿 [@bc-openai](https://github.com/bc-openai)  
  - [#59819](https://github.com/openai/codex/pull/59819)  支持在读取网关 OAuth 信息和登录时选择提供商 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#59822](https://github.com/openai/codex/pull/59822)  为网关 OAuth 添加设备代码授权 [@smurching-oai](https://github.com/smurching-oai)  
  - [#59823](https://github.com/openai/codex/pull/59823)  将运行时身份验证绑定到提供商选定的凭据来源 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59824](https://github.com/openai/codex/pull/59824)  支持调整侧栏选择器的大小 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59826](https://github.com/openai/codex/pull/59826)  在提交请求排队期间保留客户端元数据 [@eddie-openai](https://github.com/eddie-openai)  
  - [#59828](https://github.com/openai/codex/pull/59828)  为 TUI 添加由功能开关控制的云端后端 [@bc-openai](https://github.com/bc-openai)  
  - [#59832](https://github.com/openai/codex/pull/59832)  为常规 OpenAI Responses 请求添加可主动启用的增量工具 [@akira-oai](https://github.com/akira-oai)  
  - [#59842](https://github.com/openai/codex/pull/59842)  在最终回答消息中附带针对该消息的内容审核决定 [@psachdeva-oai](https://github.com/psachdeva-oai)  
  - [#59887](https://github.com/openai/codex/pull/59887)  发布资产上传失败后移除不完整的预发布版本 [@jif-oai](https://github.com/jif-oai)  
  - [#59891](https://github.com/openai/codex/pull/59891)  在准备弹性上下文时限制 REPL 来源追踪的开销 [@jif-oai](https://github.com/jif-oai)  
  - [#59893](https://github.com/openai/codex/pull/59893)  切换模型时重新确定审批审核器 [@jif-oai](https://github.com/jif-oai)  
  - [#59902](https://github.com/openai/codex/pull/59902)  使用弹性预算时保持已验证问答记录的完整性 [@jif-oai](https://github.com/jif-oai)  
  - [#59903](https://github.com/openai/codex/pull/59903)  按发布 ID 删除不完整的预发布版本 [@jif-oai](https://github.com/jif-oai)  
  - [#59905](https://github.com/openai/codex/pull/59905)  验证 Guardian Decisions 使用的隐式 API 密钥 [@jif-oai](https://github.com/jif-oai)  
  - [#59908](https://github.com/openai/codex/pull/59908)  估算原始细节级别图片的上下文用量时，避免对整张图片解码 [@jif-oai](https://github.com/jif-oai)  
  - [#59910](https://github.com/openai/codex/pull/59910)  将取消文件更改审批的影响范围限定在发起请求的轮次 [@jif-oai](https://github.com/jif-oai)  
  - [#59913](https://github.com/openai/codex/pull/59913)  从受审核线程的目录中确定 Guardian 策略 [@jif-oai](https://github.com/jif-oai)  
  - [#59914](https://github.com/openai/codex/pull/59914)  将 Guardian Decisions 请求绑定到各自的凭据来源 [@jif-oai](https://github.com/jif-oai)  
  - [#59928](https://github.com/openai/codex/pull/59928)  改进侧栏聊天选择操作和标签页悬停高亮效果 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59933](https://github.com/openai/codex/pull/59933)  在受保护模型启动时，使用权限配置文件处理降级 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59944](https://github.com/openai/codex/pull/59944)  将 openai-docs 的范围收窄至产品问答和首次 API 设置 [@provencher-oai](https://github.com/provencher-oai)  
  - [#59949](https://github.com/openai/codex/pull/59949)  使用 Codex 自身的产品知识指南处理一般性设置问题 [@vb-openai](https://github.com/vb-openai)  
  - [#59954](https://github.com/openai/codex/pull/59954)  在读取和安装工具中解析技能显示名称 [@jif-oai](https://github.com/jif-oai)  
  - [#59955](https://github.com/openai/codex/pull/59955)  将 `ignore` 升级至 `0.4.30` [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#59958](https://github.com/openai/codex/pull/59958)  提供各线程目录和设置中的模型元数据 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59960](https://github.com/openai/codex/pull/59960)  远程决定全部处理完毕后，跳过网络访问遭拒后的宽限期 [@jif-oai](https://github.com/jif-oai)  
  - [#59963](https://github.com/openai/codex/pull/59963)  按要求的权限配置文件规范化轮次上下文权限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59969](https://github.com/openai/codex/pull/59969)  减少协调线程写入锁时的争用 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59972](https://github.com/openai/codex/pull/59972)  修复以相对符号链接作为输入时 Opus 头文件的安装问题 [@bc-openai](https://github.com/bc-openai)  
  - [#59973](https://github.com/openai/codex/pull/59973)  在代码模式下默认启用 gRPC 和主机输出截断 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59974](https://github.com/openai/codex/pull/59974)  测试命令在网络访问遭拒后的宽限期结束前完成的情况 [@jif-oai](https://github.com/jif-oai)  
  - [#59980](https://github.com/openai/codex/pull/59980)  测试能否拒绝尺寸可读但像素数据已损坏的 PNG 图片 [@fjord-oai](https://github.com/fjord-oai)  
  - [#59983](https://github.com/openai/codex/pull/59983)  在 TUI 中以 Markdown 格式渲染输入的提示词 [@bc-openai](https://github.com/bc-openai)  
  - [#59987](https://github.com/openai/codex/pull/59987)  根据线程创建选项确定启动时使用的模型 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59988](https://github.com/openai/codex/pull/59988)  为 TUI 显示树添加样式继承支持 [@joesavona](https://github.com/joesavona)  
  - [#59991](https://github.com/openai/codex/pull/59991)  刷新 MCP 工具时保留应用调用上下文 [@fahad-OAI](https://github.com/fahad-OAI)  
  - [#59993](https://github.com/openai/codex/pull/59993)  为本地留言板添加固定的读取视图 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59994](https://github.com/openai/codex/pull/59994)  为 Guardian 审核器添加只读证据检索工具 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59995](https://github.com/openai/codex/pull/59995)  为 Guardian 审核器添加订阅工具 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59998](https://github.com/openai/codex/pull/59998)  支持以原子操作批量更新频道订阅 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59999](https://github.com/openai/codex/pull/59999)  支持由模型为 Guardian 选择频道 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60000](https://github.com/openai/codex/pull/60000)  按来源顺序安排 Guardian 证据的交付 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60001](https://github.com/openai/codex/pull/60001)  为 Guardian 审核器提供原始证据，并限制交付量 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60002](https://github.com/openai/codex/pull/60002)  将 Guardian 检索与本地留言板句柄解耦 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60003](https://github.com/openai/codex/pull/60003)  对实时连接使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60004](https://github.com/openai/codex/pull/60004)  在 `account/read` 响应中提供 ChatGPT 用户 ID [@dand-oai](https://github.com/dand-oai)  
  - [#60006](https://github.com/openai/codex/pull/60006)  降低将线程活动和历史记录写入 SQLite 的开销 [@jonluca](https://github.com/jonluca)  
  - [#60007](https://github.com/openai/codex/pull/60007)  使用本地 GitHub 项目启动云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#60008](https://github.com/openai/codex/pull/60008)  重构 TUI 对剪贴板和编辑器输入的处理 [@bc-openai](https://github.com/bc-openai)  
  - [#60009](https://github.com/openai/codex/pull/60009)  在 TUI 登录流程中添加自定义网关选择功能 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#60010](https://github.com/openai/codex/pull/60010)  添加用于配置 Windows Bazel 环境的共享操作 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60011](https://github.com/openai/codex/pull/60011)  调整多智能体模式指南，以适配托管工具 [@rhan-oai](https://github.com/rhan-oai)  
  - [#60014](https://github.com/openai/codex/pull/60014)  遵循受管理的运行时身份验证模式，并扩大测试覆盖范围 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60017](https://github.com/openai/codex/pull/60017)  在提示词前缀对比测试中禁用随附技能 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60018](https://github.com/openai/codex/pull/60018)  将触发轮次的原因传递给用量分析事件 [@chrisdong-oai](https://github.com/chrisdong-oai)  
  - [#60019](https://github.com/openai/codex/pull/60019)  为扩展程序的界面树添加可适配主题的语义颜色 [@joesavona](https://github.com/joesavona)  
  - [#60020](https://github.com/openai/codex/pull/60020)  从界面树字符串中移除终端命令 [@joesavona](https://github.com/joesavona)  
  - [#60021](https://github.com/openai/codex/pull/60021)  统一界面树中跨越不同样式叶节点的行内文本 [@joesavona](https://github.com/joesavona)  
  - [#60022](https://github.com/openai/codex/pull/60022)  将界面树的准备工作与逐行渲染分开 [@joesavona](https://github.com/joesavona)  
  - [#60026](https://github.com/openai/codex/pull/60026)  为界面树添加多行布局和自动换行支持 [@joesavona](https://github.com/joesavona)  
  - [#60027](https://github.com/openai/codex/pull/60027)  继续使用原生渲染器显示已配置的状态行 [@joesavona](https://github.com/joesavona)  
  - [#60028](https://github.com/openai/codex/pull/60028)  渲染底栏时复用已准备好的界面树 [@joesavona](https://github.com/joesavona)  
  - [#60029](https://github.com/openai/codex/pull/60029)  将界面树直接渲染到终端缓冲区 [@joesavona](https://github.com/joesavona)  
  - [#60031](https://github.com/openai/codex/pull/60031)  统一扩展程序内容在 TUI 状态行中的布局 [@joesavona](https://github.com/joesavona)  
  - [#60032](https://github.com/openai/codex/pull/60032)  允许扩展程序的状态内容占用底栏中的多行 [@joesavona](https://github.com/joesavona)  
  - [#60034](https://github.com/openai/codex/pull/60034)  在进程启动跟踪日志中排除敏感的进程输入 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60035](https://github.com/openai/codex/pull/60035)  修复 git-attribution 设置请求的身份验证问题 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60037](https://github.com/openai/codex/pull/60037)  延迟启动已缓存的 stdio 服务时，保留 MCP 共享发现功能 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60038](https://github.com/openai/codex/pull/60038)  准备调用已缓存的工具时，显示 MCP 服务器启动错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60039](https://github.com/openai/codex/pull/60039)  允许主动启用已缓存 stdio MCP 服务器的按需启动功能 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60040](https://github.com/openai/codex/pull/60040)  将旧版增量工具限定为仅供 Amazon Bedrock 提供商使用 [@akira-oai](https://github.com/akira-oai)  
  - [#60041](https://github.com/openai/codex/pull/60041)  在非交互式运行中要求显式信任项目 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60042](https://github.com/openai/codex/pull/60042)  集中解析 Windows 沙盒的文件系统覆盖设置 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#60046](https://github.com/openai/codex/pull/60046)  推导 MCP 网络策略，并保留已保存的拒绝决定 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#60048](https://github.com/openai/codex/pull/60048)  允许插件起始提示词最长为 512 个字符 [@karenwong-openai](https://github.com/karenwong-openai)  
  - [#60049](https://github.com/openai/codex/pull/60049)  启动子智能体时保留模型目录 [@evanz-oai](https://github.com/evanz-oai)  
  - [#60055](https://github.com/openai/codex/pull/60055)  复用 WebSocket 访问权限前，重新验证运行时请求的身份 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60061](https://github.com/openai/codex/pull/60061)  支持云端图片消息，以及在交接时保留可编辑的草稿 [@bc-openai](https://github.com/bc-openai)  
  - [#60064](https://github.com/openai/codex/pull/60064)  对 Guardian Decisions 请求和记忆配额检查使用线程的运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60067](https://github.com/openai/codex/pull/60067)  确保首个模型请求即采用侧栏聊天策略 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60073](https://github.com/openai/codex/pull/60073)  对远程控制请求使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60075](https://github.com/openai/codex/pull/60075)  支持异步读取和接受主机服务层级 [@rhan-oai](https://github.com/rhan-oai)  
  - [#60080](https://github.com/openai/codex/pull/60080)  支持异步检查模型请求预算 [@rhan-oai](https://github.com/rhan-oai)  
  - [#60082](https://github.com/openai/codex/pull/60082)  通过 App Server 获取账户安全提醒 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60096](https://github.com/openai/codex/pull/60096)  运行时身份验证被最终拒绝后停止重试 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60101](https://github.com/openai/codex/pull/60101)  对 Analytics 请求使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60118](https://github.com/openai/codex/pull/60118)  回放运行跟踪记录时，对 JSON 载荷使用缓冲读取 [@tz-openai](https://github.com/tz-openai)  
  - [#60122](https://github.com/openai/codex/pull/60122)  在运行跟踪记录中保留代码模式的分派错误 [@tz-openai](https://github.com/tz-openai)  
  - [#60152](https://github.com/openai/codex/pull/60152)  持久保存本地工作空间中的侧栏聊天，并为标签页添加关闭控件 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60157](https://github.com/openai/codex/pull/60157)  支持增量定义代码模式工具 [@akira-oai](https://github.com/akira-oai)  
  - [#60163](https://github.com/openai/codex/pull/60163)  在代码模式会话中接入 exec 工具的增量更新 [@akira-oai](https://github.com/akira-oai)  
  - [#60172](https://github.com/openai/codex/pull/60172)  审核回答时保留显示指令 [@psachdeva-oai](https://github.com/psachdeva-oai)  
  - [#60173](https://github.com/openai/codex/pull/60173)  测试会话和压缩状态变化后是否仍保留 exec 工具目录 [@akira-oai](https://github.com/akira-oai)  
  - [#60177](https://github.com/openai/codex/pull/60177)  为 exec 工具目录的增量更新添加指标 [@akira-oai](https://github.com/akira-oai)  
  - [#60180](https://github.com/openai/codex/pull/60180)  将随后输入的标点紧接在已补全的技能提及之后 [@bc-openai](https://github.com/bc-openai)  
  - [#60181](https://github.com/openai/codex/pull/60181)  支持使用键盘和鼠标在侧栏标签页之间导航 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60186](https://github.com/openai/codex/pull/60186)  支持在登录时创建自定义提供商 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#60188](https://github.com/openai/codex/pull/60188)  允许为代码模式的增量工具消息单独指定模型 [@akira-oai](https://github.com/akira-oai)  
  - [#60190](https://github.com/openai/codex/pull/60190)  提供智能体树 ID，并支持移除环境 [@richardopenai](https://github.com/richardopenai)  
  - [#60206](https://github.com/openai/codex/pull/60206)  将 Bazel 核心单元测试的分片数从 8 增至 16 [@seanh-oai](https://github.com/seanh-oai)  
  - [#60270](https://github.com/openai/codex/pull/60270)  当 CLI 使用的模型不在 ChatGPT 模型列表中时发出警告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60271](https://github.com/openai/codex/pull/60271)  没有可返回的聊天时，保持智能体概览打开 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60280](https://github.com/openai/codex/pull/60280)  修复连接到共享 App Server 时对 MCP 启动状态的跟踪 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60286](https://github.com/openai/codex/pull/60286)  支持在命令中心搜索任务历史记录 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60309](https://github.com/openai/codex/pull/60309)  预热选定项目时，推迟将执行器标记为就绪 [@bc-openai](https://github.com/bc-openai)  
  - [#60319](https://github.com/openai/codex/pull/60319)  让侧栏聊天在 TUI 中更易于查找和切换 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60320](https://github.com/openai/codex/pull/60320)  在完整对话记录中纳入以往未生成条目的云端失败记录 [@bc-openai](https://github.com/bc-openai)  
  - [#60327](https://github.com/openai/codex/pull/60327)  重新打开线程后，忽略已过时的云端流断开事件 [@bc-openai](https://github.com/bc-openai)  
  - [#60335](https://github.com/openai/codex/pull/60335)  恢复云端线程时避免重复显示助手消息 [@bc-openai](https://github.com/bc-openai)  
  - [#60342](https://github.com/openai/codex/pull/60342)  将目标描述视为不受信任的上下文 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#60389](https://github.com/openai/codex/pull/60389)  在云端预热请求中包含 Codex 应用配置 [@bc-openai](https://github.com/bc-openai)  
  - [#60390](https://github.com/openai/codex/pull/60390)  在线程条目列表中支持延迟提供 MCP 纯文本输出 [@btraut-openai](https://github.com/btraut-openai)  
  - [#60391](https://github.com/openai/codex/pull/60391)  简化 Guardian 在请求遭拒后提供的审批指引 [@olliem-oai](https://github.com/olliem-oai)  
  - [#60414](https://github.com/openai/codex/pull/60414)  支持通过网关 OAuth 发现模型目录 [@smurching-oai](https://github.com/smurching-oai)  
  - [#60416](https://github.com/openai/codex/pull/60416)  在全屏 Markdown 对话记录中，能放进一行的 URL 保持完整显示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60418](https://github.com/openai/codex/pull/60418)  允许在后台终端仍运行时将终端状态更新为已完成 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60423](https://github.com/openai/codex/pull/60423)  在资源列表中显示延迟启动的 MCP 服务器 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60432](https://github.com/openai/codex/pull/60432)  将随附的 SQLite 升级至 3.54，以纳入预写日志（WAL）修复 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60433](https://github.com/openai/codex/pull/60433)  将 API 工作负载身份来源的复用与会话声明绑定 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60434](https://github.com/openai/codex/pull/60434)  在轮次开始时重置 App Server 的轮次摘要 [@cooper-oai](https://github.com/cooper-oai)  
  - [#60435](https://github.com/openai/codex/pull/60435)  账户可用额度恢复后，关闭模型切换提示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60436](https://github.com/openai/codex/pull/60436)  检查预算后重新验证请求的身份验证信息归属 [@won-openai](https://github.com/won-openai)  
  - [#60443](https://github.com/openai/codex/pull/60443)  为实时连接的附加操作添加取消和截止时间支持 [@parabolala](https://github.com/parabolala)  
  - [#60454](https://github.com/openai/codex/pull/60454)  更新 OpenSSL 的 Rust 依赖项 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60455](https://github.com/openai/codex/pull/60455)  在 macOS 上优先使用剪贴板中的原生图片，并保留图片的显示方向 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60461](https://github.com/openai/codex/pull/60461)  发现执行器能力时遵循已授予权限的范围 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60462](https://github.com/openai/codex/pull/60462)  通过云端消息准入流程提交用户在 TUI 中对问题的回答 [@bc-openai](https://github.com/bc-openai)  
  - [#60466](https://github.com/openai/codex/pull/60466)  确保诊断日志出现故障时线程存储仍然可用 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60472](https://github.com/openai/codex/pull/60472)  将默认线程权限序列化为权限配置文件 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60473](https://github.com/openai/codex/pull/60473)  在本地压缩期间遵循错误重试策略 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60475](https://github.com/openai/codex/pull/60475)  遇到明确指示工作空间无效的错误时停止重试 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60476](https://github.com/openai/codex/pull/60476)  将访问计划拒绝请求视为不可重试的错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60479](https://github.com/openai/codex/pull/60479)  将违反内容政策视为不可重试的错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60480](https://github.com/openai/codex/pull/60480)  将工作空间访问遭拒视为不可重试的错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60481](https://github.com/openai/codex/pull/60481)  遇到指示访问计划无效的流错误时停止重试 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60482](https://github.com/openai/codex/pull/60482)  在各种响应传输方式中统一处理上下文长度错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60486](https://github.com/openai/codex/pull/60486)  为 App Server 网关 OAuth 添加设备授权 [@smurching-oai](https://github.com/smurching-oai)  
  - [#60487](https://github.com/openai/codex/pull/60487)  默认启用不受信任的上下文工具输出 [@akira-oai](https://github.com/akira-oai)  
  - [#60488](https://github.com/openai/codex/pull/60488)  移除针对 Xcode 26.4 的 MCP 引导式提取兼容性变通方案 [@jameswt-oai](https://github.com/jameswt-oai)  
  - [#60489](https://github.com/openai/codex/pull/60489)  启动 App Server 守护进程时应用功能覆盖设置 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#60492](https://github.com/openai/codex/pull/60492)  支持仅在本地迁移 Claude Code 技能 [@aramaraju-oai](https://github.com/aramaraju-oai)  
  - [#60496](https://github.com/openai/codex/pull/60496)  保留 gRPC 代码模式会话准入错误的类型信息 [@seanh-oai](https://github.com/seanh-oai)  
  - [#60498](https://github.com/openai/codex/pull/60498)  统一各审核器准备 Guardian 上下文的方式 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60500](https://github.com/openai/codex/pull/60500)  直接从权限配置文件推导沙盒遥测标签 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60505](https://github.com/openai/codex/pull/60505)  跟踪 MCP 刷新的原因和插件元数据的变化 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60506](https://github.com/openai/codex/pull/60506)  禁用跟踪时仍保留 MCP 跟踪上下文 [@joesavona](https://github.com/joesavona)  
  - [#60507](https://github.com/openai/codex/pull/60507)  在面向 Windows MSVC 的 Bazel 构建中使用与外部环境隔离的 LLVM [@zbarsky-openai](https://github.com/zbarsky-openai)  
  - [#60511](https://github.com/openai/codex/pull/60511)  将推理钩子拒绝请求视为不可重试的错误 [@ccui-oai](https://github.com/ccui-oai)  
  - [#60513](https://github.com/openai/codex/pull/60513)  授予会话权限时记录 MCP 刷新原因 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60517](https://github.com/openai/codex/pull/60517)  通过共享沙盒管理器处理沙盒 CLI 的启动 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#60519](https://github.com/openai/codex/pull/60519)  处理恢复的历史记录中尚未完成的工具调用 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60522](https://github.com/openai/codex/pull/60522)  将大型 Responses WebSocket 消息拆分为大小受限的帧 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60523](https://github.com/openai/codex/pull/60523)  为 SOCKS 添加经过策略检查的上游 TCP 隧道支持 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#60524](https://github.com/openai/codex/pull/60524)  封装线程元数据的构建逻辑 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60525](https://github.com/openai/codex/pull/60525)  在 App Server 模型列表中保留官方目录的显示顺序 [@dpatel-oai](https://github.com/dpatel-oai)  
  - [#60526](https://github.com/openai/codex/pull/60526)  当选定模型无权访问 Daybreak 时禁用该功能 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#60528](https://github.com/openai/codex/pull/60528)  升级市场时复用已安装的 Git 对象 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#60542](https://github.com/openai/codex/pull/60542)  支持从 TUI 将诊断 ZIP 文件保存到本地 [@smurching-oai](https://github.com/smurching-oai)  
  - [#60554](https://github.com/openai/codex/pull/60554)  在全屏对话记录中添加可选的工具调用摘要 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60555](https://github.com/openai/codex/pull/60555)  让更多工具支持在对话记录中显示不含输出的摘要 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60556](https://github.com/openai/codex/pull/60556)  在全屏对话中将连续的工具调用分组显示 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60557](https://github.com/openai/codex/pull/60557)  在对话记录的提示词下方折叠该轮已完成的活动 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60558](https://github.com/openai/codex/pull/60558)  创建侧栏聊天失败时丢弃起始提示词 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60559](https://github.com/openai/codex/pull/60559)  对派生线程分页时保留继承的预览 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60560](https://github.com/openai/codex/pull/60560)  避免定期唤醒空闲的 Windows 文件监视器 [@chess-oai](https://github.com/chess-oai)  
  - [#60568](https://github.com/openai/codex/pull/60568)  为 `codex tcp-tunnel` 添加 OpenSSH ProxyCommand 模式 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#60574](https://github.com/openai/codex/pull/60574)  支持搜索已持久保存的附加线程 [@btraut-openai](https://github.com/btraut-openai)  
  - [#60578](https://github.com/openai/codex/pull/60578)  在 RMCP 客户端中支持发现已发布的 OAuth 元数据 [@vishnu-oai](https://github.com/vishnu-oai)  
  - [#60599](https://github.com/openai/codex/pull/60599)  打开已保存的侧栏聊天时保持 TUI 响应 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60613](https://github.com/openai/codex/pull/60613)  更清楚地说明遇到安全限制时可采取的措施，并添加报告选项 [@xiaohk](https://github.com/xiaohk)  
  - [#60617](https://github.com/openai/codex/pull/60617)  在 GCP 上支持增量工具声明 [@akira-oai](https://github.com/akira-oai)  
  - [#60620](https://github.com/openai/codex/pull/60620)  支持通过 `thread/sample` 对进行中的轮次采样 [@keyz](https://github.com/keyz)  
  - [#60622](https://github.com/openai/codex/pull/60622)  在 TUI 中使用 App Server 的 MCP 配置和启动事件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60624](https://github.com/openai/codex/pull/60624)  在 Windows 沙盒中调用 cmd 时保留脚本引号 [@malsamiri-oai](https://github.com/malsamiri-oai)  
  - [#60635](https://github.com/openai/codex/pull/60635)  支持归档和恢复云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#60637](https://github.com/openai/codex/pull/60637)  在共享的浮动快捷键指南中显示尚待输完的组合键 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60638](https://github.com/openai/codex/pull/60638)  在自动审批中遵循 MCP 工具的只读提示 [@cazhang-oai](https://github.com/cazhang-oai)  
  - [#60639](https://github.com/openai/codex/pull/60639)  在 MCP 运行时门控机制之外刷新应用工具 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#60644](https://github.com/openai/codex/pull/60644)  在主机服务层级更新期间仍能及时响应中断 [@rhan-oai](https://github.com/rhan-oai)  
  - [#60645](https://github.com/openai/codex/pull/60645)  根据当前对话框更新安全同意流程测试 [@ambrosino-oai](https://github.com/ambrosino-oai)  
  - [#60646](https://github.com/openai/codex/pull/60646)  对受管理的策略使用受信任的 Guardian 模板 [@won-openai](https://github.com/won-openai)  
  - [#60647](https://github.com/openai/codex/pull/60647)  在 MXC 沙盒中恢复 PowerShell 的工作目录 [@zm-oai](https://github.com/zm-oai)  
  - [#60651](https://github.com/openai/codex/pull/60651)  支持为云端对话选择模型和推理强度 [@bc-openai](https://github.com/bc-openai)  
  - [#60655](https://github.com/openai/codex/pull/60655)  在 App Server 设置 API 中支持更新环境 [@sayan-oai](https://github.com/sayan-oai)  
  - [#60662](https://github.com/openai/codex/pull/60662)  在无图形界面的 TUI 会话中支持使用设备代码登录网关 [@smurching-oai](https://github.com/smurching-oai)  
  - [#60663](https://github.com/openai/codex/pull/60663)  将 exec-server 的沙盒准备工作推迟到执行主机上进行 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#60665](https://github.com/openai/codex/pull/60665)  添加辅助函数，用于在代码模式中转发 MCP 内容块 [@cconger](https://github.com/cconger)  
  - [#60669](https://github.com/openai/codex/pull/60669)  检查代码仓库的更改时跳过对子模块工作树的扫描 [@dhavalkapil-oai](https://github.com/dhavalkapil-oai)  
  - [#60670](https://github.com/openai/codex/pull/60670)  根据线程历史状态初始化 Guardian 证据游标 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#60671](https://github.com/openai/codex/pull/60671)  添加仅签名模式，并加强 macOS 签名验证 [@tarunoai](https://github.com/tarunoai)  
  - [#60673](https://github.com/openai/codex/pull/60673)  在运行跟踪记录中保留智能体消息的投递记录 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#60675](https://github.com/openai/codex/pull/60675)  切换侧栏聊天时避免重复读取和不必要的清屏操作 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#60680](https://github.com/openai/codex/pull/60680)  将 TUI 状态内容与编辑器提示分开 [@joesavona](https://github.com/joesavona)  
  - [#60681](https://github.com/openai/codex/pull/60681)  分配编辑器底栏行数时优先为草稿留出空间 [@joesavona](https://github.com/joesavona)  
  - [#60682](https://github.com/openai/codex/pull/60682)  在底栏可用行数内对 TUI 内置状态行进行换行处理 [@joesavona](https://github.com/joesavona)  
  - [#60683](https://github.com/openai/codex/pull/60683)  调整编辑器底栏提示，使其适应终端的可用空间 [@joesavona](https://github.com/joesavona)  
  - [#60695](https://github.com/openai/codex/pull/60695)  为 macOS 公证添加 Signer Service 后端 [@tarunoai](https://github.com/tarunoai)  
  - [#60697](https://github.com/openai/codex/pull/60697)  仅对已配置为使用 REPL 的调用标注 MCP 产品归属 [@trpcic-openai](https://github.com/trpcic-openai)  
  - [#60700](https://github.com/openai/codex/pull/60700)  完成已中止轮次的收尾工作，并忽略无关的迟到中止请求 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60702](https://github.com/openai/codex/pull/60702)  集中处理权限配置的选择和旧版配置的转换 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#60708](https://github.com/openai/codex/pull/60708)  规范化 Windows 沙盒主目录路径，并迁移已保存的目录联接路径 [@zm-oai](https://github.com/zm-oai)  
  - [#60721](https://github.com/openai/codex/pull/60721)  根据功能开关决定是否预热插件推荐缓存 [@adaley-openai](https://github.com/adaley-openai)  
  - [#60730](https://github.com/openai/codex/pull/60730)  刷新 MCP 配置时应用会话级应用覆盖设置 [@jameswt-oai](https://github.com/jameswt-oai)  
  - [#60732](https://github.com/openai/codex/pull/60732)  允许面向模型的 ID 序列从已分配的 ID 继续编号 [@euroelessar](https://github.com/euroelessar)  
  - [#60735](https://github.com/openai/codex/pull/60735)  在工具输出中保留以文件形式存储的音频 [@hung-oai](https://github.com/hung-oai)  
  - [#60746](https://github.com/openai/codex/pull/60746)  添加可复用现有 Codex 登录凭据的 Git 凭据助手 [@ccy-oai](https://github.com/ccy-oai)  
  - [#60748](https://github.com/openai/codex/pull/60748)  在面向模型的 ID 恢复测试中标注种子参数 [@bc-openai](https://github.com/bc-openai)  
  - [#60749](https://github.com/openai/codex/pull/60749)  为原生辅助程序记录已保存的 Daybreak 偏好设置 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#60753](https://github.com/openai/codex/pull/60753)  为历史记录工具和笔记工具的接口约定添加快照测试 [@euroelessar](https://github.com/euroelessar)  
  - [#60757](https://github.com/openai/codex/pull/60757)  在线程持久化的整个过程中使用带类型的上下文窗口 ID [@euroelessar](https://github.com/euroelessar)  
  - [#60759](https://github.com/openai/codex/pull/60759)  修复线程搜索中 Unicode 文本的大小写无关匹配 [@etraut-openai](https://github.com/etraut-openai)  
  - [#60763](https://github.com/openai/codex/pull/60763)  在新会话中通过附件交接已批准的计划 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.169.0)  

-    2026-11-13  

<a name="section-132"></a>

###   Codex CLI 0.168.0   

````
$ npm install -g @openai/codex@0.168.0
````

查看详情  

<a name="新功能"></a>

<a name="section-133"></a>

## 新功能

  - 在“会话 → 模型提供商”中浏览模型提供商，并为新聊天选择默认提供商。（[#59541](https://github.com/openai/codex/pull/59541) 、[#59722](https://github.com/openai/codex/pull/59722) ） 
  - 启用 `features.tui_workspace` 后，即可在主聊天旁查看侧边对话。拖动分隔线可调整窗格大小，按 `leader z` 可缩放当前聚焦的窗格。（[#58992](https://github.com/openai/codex/pull/58992) 、[#59527](https://github.com/openai/codex/pull/59527) 、[#59595](https://github.com/openai/codex/pull/59595) ） 
  - 使用支持音频的模型时，可以附上录音。Codex 会在后续轮次中跳过已确认被拒绝的录音，并根据片段时长在上下文中保留更多短录音。（[#59234](https://github.com/openai/codex/pull/59234) 、[#59268](https://github.com/openai/codex/pull/59268) ） 
  - 启用 `features.image_generation_animation` 后，即可生成或编辑动态 GIF，还可按需设置帧数和播放时间。（[#59073](https://github.com/openai/codex/pull/59073) ） 
  - 在 Ghostty 和 Kitty 中使用 tmux 时，设置 `allow-passthrough all` 后，全屏运行的 Codex 即可显示图像预览和宠物。（[#59579](https://github.com/openai/codex/pull/59579) 、[#59580](https://github.com/openai/codex/pull/59580) ） 
  - 设置 `tui.notification_method = "osc777"` 即可接收终端通知。审批通知现在会显示更长的命令预览，并区分终端输入请求和网络访问请求。（[#59256](https://github.com/openai/codex/pull/59256) ） 

<a name="问题修复"></a>

<a name="section-134"></a>

## 问题修复

  - 在本地 TUI 中，历史记录选择器和恢复会话选择器都会按当前登录的 ChatGPT 账户筛选新建的线程。（[#58918](https://github.com/openai/codex/pull/58918) ） 
  - 更改新聊天的默认模型提供商后，已打开和恢复的聊天仍会使用各自保存的提供商。（[#59503](https://github.com/openai/codex/pull/59503) ） 
  - TUI 会将被工具调用打断的回复显示为一条完整的 Markdown 消息，并在回放对话时恢复推理摘要。（[#59698](https://github.com/openai/codex/pull/59698) 、[#59700](https://github.com/openai/codex/pull/59700) ） 
  - 在对话记录最后一次保存期间，或切回长时间运行的聊天后，发送的引导消息现在能送达正在进行的轮次。（[#58877](https://github.com/openai/codex/pull/58877) 、[#58998](https://github.com/openai/codex/pull/58998) ） 
  - 文件模糊搜索提高了文件名匹配的权重，减少了匹配的父目录挤占文件名匹配结果的情况。（[#59709](https://github.com/openai/codex/pull/59709) ） 
  - 在 Windows 上，空闲的本地 MCP 服务器不会再阻塞 Codex 其他部分的文件系统 I/O。（[#59726](https://github.com/openai/codex/pull/59726) ） 

<a name="文档"></a>

<a name="section-135"></a>

## 文档

  - App Server 参考文档介绍了如何列出模型提供商、创建自定义网关，以及更新网关、Bedrock 和 GCP 的设置。（[#58845](https://github.com/openai/codex/pull/58845) 、[#58876](https://github.com/openai/codex/pull/58876) ） 

<a name="维护更新"></a>

<a name="section-136"></a>

## 维护更新

  - 显式配置 `features.multi_agent` 时，Codex 会发出警告，并提示可通过 `agents.enabled` 禁用子智能体工具。（[#59479](https://github.com/openai/codex/pull/59479) ） 
  - 贡献者无需 BuildBuddy 凭据即可在本地运行 Bazel CI 作业。（[#59055](https://github.com/openai/codex/pull/59055) ） 

<a name="更新日志"></a>

<a name="section-137"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.167.0...rust-v0.168.0](https://github.com/openai/codex/compare/rust-v0.167.0...rust-v0.168.0) 

  - [#58766](https://github.com/openai/codex/pull/58766)  在 TUI 启动遥测中区分更新交接事件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58767](https://github.com/openai/codex/pull/58767)  在取用编辑器草稿前验证 `/fork` [@etraut-openai](https://github.com/etraut-openai)  
  - [#58829](https://github.com/openai/codex/pull/58829)  通过原生轮次输入机制接收智能体的后续消息 [@won-openai](https://github.com/won-openai)  
  - [#58845](https://github.com/openai/codex/pull/58845)  为 App Server 添加模型提供商发现功能 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#58876](https://github.com/openai/codex/pull/58876)  支持通过 App Server 写入模型提供商配置 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#58877](https://github.com/openai/codex/pull/58877)  处理在对话记录最后一次刷写期间收到的引导消息 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58886](https://github.com/openai/codex/pull/58886)  对线程分页时保留时间戳相同的所有条目 [@jif-oai](https://github.com/jif-oai)  
  - [#58890](https://github.com/openai/codex/pull/58890)  为 CLI 线程恢复添加由功能开关控制的账户检查 [@jif-oai](https://github.com/jif-oai)  
  - [#58894](https://github.com/openai/codex/pull/58894)  支持在模型目录中覆盖插件使用指引 [@goodman-oai](https://github.com/goodman-oai)  
  - [#58899](https://github.com/openai/codex/pull/58899)  让 Guardian 直接审查原生支持补丁 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58903](https://github.com/openai/codex/pull/58903)  在 Guardian 直接审查中支持权限请求 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58904](https://github.com/openai/codex/pull/58904)  为智能体留言板添加独立的 HTTP MCP 服务器 [@jif-oai](https://github.com/jif-oai)  
  - [#58908](https://github.com/openai/codex/pull/58908)  将留言板的 MCP 连接打包为插件 [@jif-oai](https://github.com/jif-oai)  
  - [#58909](https://github.com/openai/codex/pull/58909)  为留言板 MCP 服务器添加内存启动器 [@jif-oai](https://github.com/jif-oai)  
  - [#58918](https://github.com/openai/codex/pull/58918)  将本地历史记录的查找范围限定为当前 ChatGPT 账户 [@jif-oai](https://github.com/jif-oai)  
  - [#58927](https://github.com/openai/codex/pull/58927)  修复实时流式内容按分配给对话的宽度重新排版的问题 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#58931](https://github.com/openai/codex/pull/58931)  支持 Guardian 直接审查通过 exec_command 调用的补丁 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58933](https://github.com/openai/codex/pull/58933)  在 HTTP 关闭操作返回前释放留言板状态 [@jif-oai](https://github.com/jif-oai)  
  - [#58935](https://github.com/openai/codex/pull/58935)  在弹性准备阶段推迟裁剪 Guardian 上下文 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58936](https://github.com/openai/codex/pull/58936)  将模型提供商的单元测试拆分到单独的文件中 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58937](https://github.com/openai/codex/pull/58937)  再次轮询前检查队列中的网络审批唤醒事件 [@seanh-oai](https://github.com/seanh-oai)  
  - [#58938](https://github.com/openai/codex/pull/58938)  跳过对直接 MCP 工具调用的归因处理 [@victor-openai](https://github.com/victor-openai)  
  - [#58939](https://github.com/openai/codex/pull/58939)  细化附加上下文字节数直方图的分桶 [@akira-oai](https://github.com/akira-oai)  
  - [#58940](https://github.com/openai/codex/pull/58940)  移除 daemon_auto_start 功能开关 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58945](https://github.com/openai/codex/pull/58945)  修复设置提供商后的模型选择问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58946](https://github.com/openai/codex/pull/58946)  在带有 orbit ID 的云端投递中保留 Guardian 的发送方上下文 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#58950](https://github.com/openai/codex/pull/58950)  在临时回退到 HTTP 后恢复 WebSocket 传输 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58953](https://github.com/openai/codex/pull/58953)  支持通过调用方管理的带外通道传输实时附件 [@jiahao-oai](https://github.com/jiahao-oai)  
  - [#58954](https://github.com/openai/codex/pull/58954)  添加支持主机清理操作的线程存储构建器 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#58955](https://github.com/openai/codex/pull/58955)  永久删除线程时一并删除 Guardian 证据板 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#58956](https://github.com/openai/codex/pull/58956)  允许在压缩后刷新世界状态中易变的部分 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58957](https://github.com/openai/codex/pull/58957)  在自动升级期间缓存市场名称不匹配的结果 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58959](https://github.com/openai/codex/pull/58959)  从其他 rollout 副本中恢复继承的历史记录 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58960](https://github.com/openai/codex/pull/58960)  查找祖先线程时优先使用已建立索引的 rollout 路径 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58962](https://github.com/openai/codex/pull/58962)  在恢复审查时保留 Guardian 的预算策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58963](https://github.com/openai/codex/pull/58963)  支持由主机决定智能体运行时是否接受新轮次 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58964](https://github.com/openai/codex/pull/58964)  稳定客户端工具输出保留功能，并默认启用该功能 [@jif-oai](https://github.com/jif-oai)  
  - [#58966](https://github.com/openai/codex/pull/58966)  将协议权限测试移至单独的文件 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#58969](https://github.com/openai/codex/pull/58969)  避免在 TUI 加载和插入历史记录时进行不必要的渲染 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58970](https://github.com/openai/codex/pull/58970)  将线程标题的自动保存移出 TUI 事件循环 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58971](https://github.com/openai/codex/pull/58971)  修复确认重置记忆时对 Escape 键的处理 [@imac-oai](https://github.com/imac-oai)  
  - [#58973](https://github.com/openai/codex/pull/58973)  允许用户主动启用 MCP 发现功能，以查找内存中的智能体留言板 [@jif-oai](https://github.com/jif-oai)  
  - [#58974](https://github.com/openai/codex/pull/58974)  在运行沙盒工具前绑定最终消息输出 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#58975](https://github.com/openai/codex/pull/58975)  为主机管理的智能体运行时添加用量统计 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58978](https://github.com/openai/codex/pull/58978)  在 Windows CI 运行器上启用段堆 [@anp-oai](https://github.com/anp-oai)  
  - [#58980](https://github.com/openai/codex/pull/58980)  记录轮次关键路径指标和跟踪字段 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#58983](https://github.com/openai/codex/pull/58983)  扩展 exec-server 会话恢复能力，并为恢复操作设置上限 [@richardopenai](https://github.com/richardopenai)  
  - [#58984](https://github.com/openai/codex/pull/58984)  允许主机限制线程中仅根线程可用的能力 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58986](https://github.com/openai/codex/pull/58986)  将智能体留言板后端的创建逻辑移入扩展程序 [@jif-oai](https://github.com/jif-oai)  
  - [#58988](https://github.com/openai/codex/pull/58988)  注入智能体消息时遵守投递边界 [@won-openai](https://github.com/won-openai)  
  - [#58989](https://github.com/openai/codex/pull/58989)  回退到 HTTP 后，在会话剩余时间内继续使用 HTTP [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58990](https://github.com/openai/codex/pull/58990)  在活动的 TUI 视图中保留带额外修饰键的 Ctrl+C 组合键 [@imac-oai](https://github.com/imac-oai)  
  - [#58992](https://github.com/openai/codex/pull/58992)  在 TUI 中添加需主动启用的侧边对话窗格 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#58996](https://github.com/openai/codex/pull/58996)  在输出读取操作排队期间投递环境钩子的决定 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#58998](https://github.com/openai/codex/pull/58998)  返回长时间运行的轮次时保留引导消息 [@tamird](https://github.com/tamird)  
  - [#59000](https://github.com/openai/codex/pull/59000)  允许托管的子线程继承根会话 ID [@rhan-oai](https://github.com/rhan-oai)  
  - [#59001](https://github.com/openai/codex/pull/59001)  测试连接事件与当前所选环境是否匹配 [@anp-oai](https://github.com/anp-oai)  
  - [#59003](https://github.com/openai/codex/pull/59003)  在弹性上下文限制下保留 Guardian 审查所需的背景说明 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59007](https://github.com/openai/codex/pull/59007)  支持为新的 TUI 对话循环切换主机并保存默认设置 [@bc-openai](https://github.com/bc-openai)  
  - [#59009](https://github.com/openai/codex/pull/59009)  集中解析文件系统权限，以便沙盒统一执行权限限制 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#59011](https://github.com/openai/codex/pull/59011)  支持在弹性分段配置中设置可选的 Token 总数上限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59015](https://github.com/openai/codex/pull/59015)  确保并发启动时可以安全迁移 SQLite 模式 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59016](https://github.com/openai/codex/pull/59016)  以原子操作写入观测到的线程元数据，并支持重试 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59018](https://github.com/openai/codex/pull/59018)  添加带有重新身份验证标签的 WebSocket 连接指标 [@bromano-oai](https://github.com/bromano-oai)  
  - [#59020](https://github.com/openai/codex/pull/59020)  在预先准备的 MCP 调用中保留沙盒上下文 [@sayan-oai](https://github.com/sayan-oai)  
  - [#59021](https://github.com/openai/codex/pull/59021)  允许并发读取安装 ID [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59025](https://github.com/openai/codex/pull/59025)  在仅代码模式下取消严格延迟第三方工具调用的要求 [@rishab-openai](https://github.com/rishab-openai)  
  - [#59028](https://github.com/openai/codex/pull/59028)  在 Guardian 审查中使用准备 MCP 调用时确定的所有者权限 [@sayan-oai](https://github.com/sayan-oai)  
  - [#59033](https://github.com/openai/codex/pull/59033)  添加网页搜索提供商的元数据和配置 [@yitaoh-oai](https://github.com/yitaoh-oai)  
  - [#59034](https://github.com/openai/codex/pull/59034)  在 MCP 绑定中支持发现模型的搜索功能 [@yitaoh-oai](https://github.com/yitaoh-oai)  
  - [#59036](https://github.com/openai/codex/pull/59036)  解析模型选择的搜索提供商，并根据策略选择回退方案 [@yitaoh-oai](https://github.com/yitaoh-oai)  
  - [#59041](https://github.com/openai/codex/pull/59041)  在完成通知中提供助手输出内容的 Token 数 [@aojiao-oai](https://github.com/aojiao-oai)  
  - [#59043](https://github.com/openai/codex/pull/59043)  使执行器附件的生命周期与所选环境一致 [@anp-oai](https://github.com/anp-oai)  
  - [#59047](https://github.com/openai/codex/pull/59047)  在云端客户端中解码实时对话记录更新 [@bc-openai](https://github.com/bc-openai)  
  - [#59055](https://github.com/openai/codex/pull/59055)  无需 BuildBuddy 凭据即可在本地运行 Bazel CI [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59057](https://github.com/openai/codex/pull/59057)  让 MCP 诊断工具针对检测到的问题给出修复建议 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59058](https://github.com/openai/codex/pull/59058)  在 TUI 遥测中对守护进程自动启动失败的情况进行分类 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59066](https://github.com/openai/codex/pull/59066)  为云端客户端添加带类型的条目生命周期事件 [@bc-openai](https://github.com/bc-openai)  
  - [#59068](https://github.com/openai/codex/pull/59068)  支持通过本地守护进程完成 Bedrock 初始设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59071](https://github.com/openai/codex/pull/59071)  在仅代码模式下强制执行第三方工具的严格延迟调用规则 [@rishab-openai](https://github.com/rishab-openai)  
  - [#59073](https://github.com/openai/codex/pull/59073)  为图像生成添加可选的动态 GIF 输出 [@Gan-Tu](https://github.com/Gan-Tu)  
  - [#59075](https://github.com/openai/codex/pull/59075)  支持云端客户端分页读取历史记录 [@bc-openai](https://github.com/bc-openai)  
  - [#59076](https://github.com/openai/codex/pull/59076)  明确市场和 Guardian 测试中的参数含义 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59082](https://github.com/openai/codex/pull/59082)  使 Windows 语音主机测试可以使用原生启动库 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59107](https://github.com/openai/codex/pull/59107)  允许用户主动启用对 Guardian 拒绝决定的复核 [@jif-oai](https://github.com/jif-oai)  
  - [#59111](https://github.com/openai/codex/pull/59111)  在模型目录刷新后规范化已保存的聊天设置 [@dpatel-oai](https://github.com/dpatel-oai)  
  - [#59115](https://github.com/openai/codex/pull/59115)  在同级工作进程触发的重新加载过程中保留工作进程权限 [@jif-oai](https://github.com/jif-oai)  
  - [#59118](https://github.com/openai/codex/pull/59118)  复核超时时保留 Guardian 的拒绝决定 [@jif-oai](https://github.com/jif-oai)  
  - [#59120](https://github.com/openai/codex/pull/59120)  在禁用沙盒审批时允许审查危险命令 [@jif-oai](https://github.com/jif-oai)  
  - [#59124](https://github.com/openai/codex/pull/59124)  移除执行策略测试中对权限配置的一次冗余复制 [@jif-oai](https://github.com/jif-oai)  
  - [#59125](https://github.com/openai/codex/pull/59125)  为 Guardian 测试初始化失败添加上下文信息 [@jif-oai](https://github.com/jif-oai)  
  - [#59130](https://github.com/openai/codex/pull/59130)  添加用于隐藏当前聚焦的侧边对话窗格的快捷键 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59131](https://github.com/openai/codex/pull/59131)  明确测试失败的原因，并为后端注册的一项不变量添加注释 [@oh-openai](https://github.com/oh-openai)  
  - [#59136](https://github.com/openai/codex/pull/59136)  仅解析一次 Guardian 审查响应 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59139](https://github.com/openai/codex/pull/59139)  通过智能体邮箱投递留言板通知 [@jif-oai](https://github.com/jif-oai)  
  - [#59154](https://github.com/openai/codex/pull/59154)  提供用于访问留言板的线程 API [@jif-oai](https://github.com/jif-oai)  
  - [#59159](https://github.com/openai/codex/pull/59159)  将 Guardian 单元测试移入各自所属的 crate [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59161](https://github.com/openai/codex/pull/59161)  明确测试中用于指定 Token 数和屏幕所有权的参数 [@jif-oai](https://github.com/jif-oai)  
  - [#59162](https://github.com/openai/codex/pull/59162)  将智能体留言板与主机的集成移至 App Server [@jif-oai](https://github.com/jif-oai)  
  - [#59167](https://github.com/openai/codex/pull/59167)  将智能体留言板的清理逻辑移入 App Server [@jif-oai](https://github.com/jif-oai)  
  - [#59177](https://github.com/openai/codex/pull/59177)  在线程和 API 客户端中接入共享的运行时身份验证机制 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59192](https://github.com/openai/codex/pull/59192)  根据对外公布的模型方案解析已保存的 Daybreak 偏好设置 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#59201](https://github.com/openai/codex/pull/59201)  支持云端客户端提交消息和中断轮次 [@bc-openai](https://github.com/bc-openai)  
  - [#59208](https://github.com/openai/codex/pull/59208)  添加用于将焦点移至主编辑器或侧边对话的快捷键 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59217](https://github.com/openai/codex/pull/59217)  在 Guardian 配置测试中使用托管功能的公共构造函数 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#59219](https://github.com/openai/codex/pull/59219)  让 zstd-sys 使用 Bazel 的 zstd 库 [@cayoub-oai](https://github.com/cayoub-oai)  
  - [#59225](https://github.com/openai/codex/pull/59225)  在父级授权发生变化时重新验证 Guardian 的拒绝决定 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59227](https://github.com/openai/codex/pull/59227)  释放安装锁时保留安装程序的 stderr 输出 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59228](https://github.com/openai/codex/pull/59228)  将 `budget_reached` 作为会终止会话的预算错误处理 [@yuning-oai](https://github.com/yuning-oai)  
  - [#59231](https://github.com/openai/codex/pull/59231)  修复 Bazel 沙盒和 Windows 语音运行时的测试夹具 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59232](https://github.com/openai/codex/pull/59232)  在使用 Bazel 构建 V8 libc++ 时抑制 macOS 警告 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59233](https://github.com/openai/codex/pull/59233)  在 Windows 沙盒策略中使用解析后的文件系统权限 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#59234](https://github.com/openai/codex/pull/59234)  支持上传音频，并持久保存拒绝状态以便恢复 [@hung-oai](https://github.com/hung-oai)  
  - [#59237](https://github.com/openai/codex/pull/59237)  在远程压缩期间为保留的音频文件分配预算 [@hung-oai](https://github.com/hung-oai)  
  - [#59238](https://github.com/openai/codex/pull/59238)  注册 Guardian 的附加上下文功能开关 [@akira-oai](https://github.com/akira-oai)  
  - [#59239](https://github.com/openai/codex/pull/59239)  处理工具输出时遵循 Guardian 的附加上下文设置 [@akira-oai](https://github.com/akira-oai)  
  - [#59240](https://github.com/openai/codex/pull/59240)  标记 Windows MXC 启动器为禁止访问的路径创建的父目录 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#59242](https://github.com/openai/codex/pull/59242)  将 Bazel 缓存的垃圾回收期限设为 7 天 [@anp-oai](https://github.com/anp-oai)  
  - [#59245](https://github.com/openai/codex/pull/59245)  扩大轮次关键路径的采集范围，并分项记录推理耗时 [@taohong339](https://github.com/taohong339)  
  - [#59250](https://github.com/openai/codex/pull/59250)  无需调用 ripgrep 即可在 Windows 上展开禁止读取路径的通配符模式 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#59251](https://github.com/openai/codex/pull/59251)  在关键路径耗时中跟踪自动审查开销 [@taohong339](https://github.com/taohong339)  
  - [#59253](https://github.com/openai/codex/pull/59253)  明确发生 HTTP 429 流错误时 TUI 显示的重连状态 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59254](https://github.com/openai/codex/pull/59254)  支持在注册 exec-server 时通过 stdin 传入 Bearer 令牌进行身份验证 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#59255](https://github.com/openai/codex/pull/59255)  将可复用的后端客户端绑定到运行时身份验证机制 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59256](https://github.com/openai/codex/pull/59256)  添加 OSC 777 通知并改进审批通知文本 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59257](https://github.com/openai/codex/pull/59257)  在终端颜色不可用时保持提示符的对比度 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59258](https://github.com/openai/codex/pull/59258)  按后端重构沙盒请求的准备逻辑 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#59260](https://github.com/openai/codex/pull/59260)  在轮次关键路径分析中报告自动审查开销 [@taohong339](https://github.com/taohong339)  
  - [#59263](https://github.com/openai/codex/pull/59263)  统一安全申诉快照测试中的加载状态项目符号 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59268](https://github.com/openai/codex/pull/59268)  根据实测时长为上传的音频分配预算 [@hung-oai](https://github.com/hung-oai)  
  - [#59272](https://github.com/openai/codex/pull/59272)  在策略被覆盖时保留请求中指定的审批人 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59275](https://github.com/openai/codex/pull/59275)  支持使用工作负载身份进行 API 身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59278](https://github.com/openai/codex/pull/59278)  读取代码仓库中的技能时强制执行当前文件系统权限 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59279](https://github.com/openai/codex/pull/59279)  加载技能时保留文件系统授权范围 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59280](https://github.com/openai/codex/pull/59280)  查找代码仓库中的技能时遵循文件系统权限 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59282](https://github.com/openai/codex/pull/59282)  默认启用统一的图像预算机制 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59287](https://github.com/openai/codex/pull/59287)  在工作空间模式中添加按方向切换对话焦点的快捷键 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59291](https://github.com/openai/codex/pull/59291)  执行器查找技能时遵循当前轮次的文件系统权限 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59295](https://github.com/openai/codex/pull/59295)  添加用于统计技能读取和安装项列举结果的指标 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#59299](https://github.com/openai/codex/pull/59299)  将 rusty_v8 的来源切换为 openai-oss-forks 代码仓库 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59312](https://github.com/openai/codex/pull/59312)  使用共享生成器生成响应条目 ID [@euroelessar](https://github.com/euroelessar)  
  - [#59319](https://github.com/openai/codex/pull/59319)  根据当前显示线程的实时状态恢复后台终端 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59328](https://github.com/openai/codex/pull/59328)  为上下文窗口 ID 引入专用类型 [@euroelessar](https://github.com/euroelessar)  
  - [#59330](https://github.com/openai/codex/pull/59330)  操作系统会话锁定时停止 TUI 语音通话 [@bc-openai](https://github.com/bc-openai)  
  - [#59343](https://github.com/openai/codex/pull/59343)  支持使用解析后的设置激活云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#59351](https://github.com/openai/codex/pull/59351)  为云端客户端添加托管线程预热功能 [@bc-openai](https://github.com/bc-openai)  
  - [#59354](https://github.com/openai/codex/pull/59354)  通过智能体运行时统一分配上下文窗口 ID [@euroelessar](https://github.com/euroelessar)  
  - [#59369](https://github.com/openai/codex/pull/59369)  提高跨平台测试的稳定性，并修正更改目录时的派生权限处理 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59401](https://github.com/openai/codex/pull/59401)  在为 Guardian 弹性分配上下文预算时遵循各分段的限制 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59403](https://github.com/openai/codex/pull/59403)  补上指令保留测试中缺失的条目 ID 生成器 [@jif-oai](https://github.com/jif-oai)  
  - [#59404](https://github.com/openai/codex/pull/59404)  在压缩过程中保留待处理的智能体消息 [@jif-oai](https://github.com/jif-oai)  
  - [#59444](https://github.com/openai/codex/pull/59444)  允许用户主动为 Guardian 同步审查启用弹性预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59445](https://github.com/openai/codex/pull/59445)  项目指令超过配置的字节数上限时发出警告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59447](https://github.com/openai/codex/pull/59447)  恢复守护进程自动启动功能开关 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59448](https://github.com/openai/codex/pull/59448)  在 `rules_rs` 中优先从 Launchpad 下载 Linux 版 zlib [@jif-oai](https://github.com/jif-oai)  
  - [#59455](https://github.com/openai/codex/pull/59455)  将各项输入的扩展数据传给用户消息完成回调 [@wemmanuel-oai](https://github.com/wemmanuel-oai)  
  - [#59458](https://github.com/openai/codex/pull/59458)  切换焦点前先处理完队列中的侧边对话事件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59468](https://github.com/openai/codex/pull/59468)  允许预先准备的派生操作重新验证来源 [@owenlin0](https://github.com/owenlin0)  
  - [#59472](https://github.com/openai/codex/pull/59472)  使用方向键切换窗格时保留与对话记录的交互能力 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59473](https://github.com/openai/codex/pull/59473)  将智能体留言板的托管功能拆分到专用 crate 中 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59474](https://github.com/openai/codex/pull/59474)  重构 MCP 工具参数解析和审批准备逻辑 [@swastik-oai](https://github.com/swastik-oai)  
  - [#59476](https://github.com/openai/codex/pull/59476)  优先采用项目中显式启用智能体的设置，即使优先级较低的旧配置已将其禁用 [@jif-oai](https://github.com/jif-oai)  
  - [#59478](https://github.com/openai/codex/pull/59478)  在会话遥测中记录已保存的多智能体禁用设置 [@jif-oai](https://github.com/jif-oai)  
  - [#59479](https://github.com/openai/codex/pull/59479)  弃用 `multi_agent` 功能开关 [@jif-oai](https://github.com/jif-oai)  
  - [#59480](https://github.com/openai/codex/pull/59480)  支持为每个轮次设置提示词缓存的 TTL [@rm-openai](https://github.com/rm-openai)  
  - [#59481](https://github.com/openai/codex/pull/59481)  允许按轮次覆盖仅支持直接调用的工具命名空间设置 [@hlevy-openai](https://github.com/hlevy-openai)  
  - [#59489](https://github.com/openai/codex/pull/59489)  在 Guardian 审查和评分复用中使用 MCP 所有者权限 [@sayan-oai](https://github.com/sayan-oai)  
  - [#59491](https://github.com/openai/codex/pull/59491)  在提供商短暂故障期间保留外部身份验证状态 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59493](https://github.com/openai/codex/pull/59493)  为 App Server 客户端添加原生云端后端 [@bc-openai](https://github.com/bc-openai)  
  - [#59495](https://github.com/openai/codex/pull/59495)  在网关测试夹具中使用配置指定的凭据存储 [@jif-oai](https://github.com/jif-oai)  
  - [#59496](https://github.com/openai/codex/pull/59496)  在旧版功能开关已启用时，保留项目中显式启用智能体的设置 [@jif-oai](https://github.com/jif-oai)  
  - [#59497](https://github.com/openai/codex/pull/59497)  为线程条目分页添加调试计时 [@yiqian-oai](https://github.com/yiqian-oai)  
  - [#59501](https://github.com/openai/codex/pull/59501)  修复工作空间策略测试中加载身份验证信息的调用 [@bc-openai](https://github.com/bc-openai)  
  - [#59503](https://github.com/openai/codex/pull/59503)  更改默认设置后，线程继续使用各自保存的模型提供商 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#59505](https://github.com/openai/codex/pull/59505)  将参数注释检查工具升级至 Dylint 6.3.0 [@seanh-oai](https://github.com/seanh-oai)  
  - [#59507](https://github.com/openai/codex/pull/59507)  将记忆整合权限限定在记忆根目录下 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59509](https://github.com/openai/codex/pull/59509)  在读取 MCP 资源时转发调用方元数据 [@joesavona](https://github.com/joesavona)  
  - [#59510](https://github.com/openai/codex/pull/59510)  每次连接时，新建的 TUI 会话都使用服务器指定的模型默认设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59512](https://github.com/openai/codex/pull/59512)  将 Python SDK 的构建后端升级至 `uv_build` 0.13 [@ww-oai](https://github.com/ww-oai)  
  - [#59514](https://github.com/openai/codex/pull/59514)  支持云端客户端分页查找云端线程 [@bc-openai](https://github.com/bc-openai)  
  - [#59517](https://github.com/openai/codex/pull/59517)  简化 TUI 对待处理交互请求的跟踪逻辑 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#59518](https://github.com/openai/codex/pull/59518)  在解码时验证 UI 树，并简化显示元素 [@joesavona](https://github.com/joesavona)  
  - [#59520](https://github.com/openai/codex/pull/59520)  成功保存密钥后填充本地密钥缓存 [@celia-oai](https://github.com/celia-oai)  
  - [#59524](https://github.com/openai/codex/pull/59524)  转发云端消息条目的生命周期通知 [@bc-openai](https://github.com/bc-openai)  
  - [#59527](https://github.com/openai/codex/pull/59527)  支持调整侧边对话窗格的大小并与其交互 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59530](https://github.com/openai/codex/pull/59530)  在启动沙盒时解析工作空间权限 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#59531](https://github.com/openai/codex/pull/59531)  在环境上下文中显示由主机管理的 V2 子智能体名单 [@rhan-oai](https://github.com/rhan-oai)  
  - [#59535](https://github.com/openai/codex/pull/59535)  允许用户主动为执行策略规则启用 Unicode 规范等价匹配 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#59540](https://github.com/openai/codex/pull/59540)  添加可减少模型 Token 用量的 ID 生成器 [@anp-oai](https://github.com/anp-oai)  
  - [#59541](https://github.com/openai/codex/pull/59541)  支持在 TUI 配置面板中浏览模型提供商 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#59544](https://github.com/openai/codex/pull/59544)  在整个 Noise 中继恢复测试中暂停时钟 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai)  
  - [#59564](https://github.com/openai/codex/pull/59564)  将运行时身份验证扩展到账户、插件和文件请求 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59569](https://github.com/openai/codex/pull/59569)  支持 exec-server 通过 stdin 读取 ChatGPT 令牌进行身份验证 [@aagrawal-oai](https://github.com/aagrawal-oai)  
  - [#59572](https://github.com/openai/codex/pull/59572)  在各条后端请求路径上使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#59579](https://github.com/openai/codex/pull/59579)  支持在 tmux 的各个窗格内显示图像预览 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59580](https://github.com/openai/codex/pull/59580)  启用 Kitty 透传后可在全屏 tmux 窗格中显示宠物 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59590](https://github.com/openai/codex/pull/59590)  安全提高代码模式共享主机的容量 [@pash-openai](https://github.com/pash-openai)  
  - [#59595](https://github.com/openai/codex/pull/59595)  添加用于调整 TUI 窗格大小和缩放窗格的键盘操作 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#59598](https://github.com/openai/codex/pull/59598)  为后台压缩添加仅限根线程的选项 [@oliverye-oai](https://github.com/oliverye-oai)  
  - [#59601](https://github.com/openai/codex/pull/59601)  在线程条目列表中添加实验性选项，允许延迟提供命令输出 [@btraut-openai](https://github.com/btraut-openai)  
  - [#59632](https://github.com/openai/codex/pull/59632)  移除旧版 Seatbelt 网络策略封装 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59633](https://github.com/openai/codex/pull/59633)  在增量世界状态中提供保留的命令会话 [@jif-oai](https://github.com/jif-oai)  
  - [#59638](https://github.com/openai/codex/pull/59638)  在依赖项审计中忽略关于 pin-utils 已停止维护的通告 [@jif-oai](https://github.com/jif-oai)  
  - [#59642](https://github.com/openai/codex/pull/59642)  在 Guardian 评分和审批过程中保留轮次配置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59659](https://github.com/openai/codex/pull/59659)  使用原始请求对 Guardian 的拒绝决定重新采样 [@jif-oai](https://github.com/jif-oai)  
  - [#59669](https://github.com/openai/codex/pull/59669)  为 Guardian V3 添加原始历史记录的证据快照 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59670](https://github.com/openai/codex/pull/59670)  增量采集 Guardian 证据并显式确认接收 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59671](https://github.com/openai/codex/pull/59671)  为 Guardian v3 添加证据清理机制 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#59677](https://github.com/openai/codex/pull/59677)  移除用于生成沙盒策略摘要的旧版辅助函数 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#59688](https://github.com/openai/codex/pull/59688)  将通道通知的格式化逻辑提取到 `PostPreview` 中 [@jif-oai](https://github.com/jif-oai)  
  - [#59691](https://github.com/openai/codex/pull/59691)  将 MCP 直接模式下工具暴露情况的测试拆分为独立用例 [@jif-oai](https://github.com/jif-oai)  
  - [#59693](https://github.com/openai/codex/pull/59693)  在 App Server 客户端中支持云端对话请求 [@bc-openai](https://github.com/bc-openai)  
  - [#59698](https://github.com/openai/codex/pull/59698)  修复 TUI 中的推理摘要恢复问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59700](https://github.com/openai/codex/pull/59700)  修复 TUI 显示被工具执行打断的助手消息时出现的问题 [@etraut-openai](https://github.com/etraut-openai)  
  - [#59709](https://github.com/openai/codex/pull/59709)  在文件模糊搜索中优先显示文件名匹配项 [@omers-oai](https://github.com/omers-oai)  
  - [#59711](https://github.com/openai/codex/pull/59711)  在进程内展开 Linux 沙盒中禁止访问路径的通配符模式 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#59713](https://github.com/openai/codex/pull/59713)  明确文档中有关留言板通知投递方式的说明 [@jif-oai](https://github.com/jif-oai)  
  - [#59714](https://github.com/openai/codex/pull/59714)  将云端线程条目的 `output_deferred` 设为 false [@jif-oai](https://github.com/jif-oai)  
  - [#59722](https://github.com/openai/codex/pull/59722)  支持在 TUI 中为新聊天选择默认提供商 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#59725](https://github.com/openai/codex/pull/59725)  支持主机报告智能体轮次的最终结果 [@rhan-oai](https://github.com/rhan-oai)  
  - [#59726](https://github.com/openai/codex/pull/59726)  防止 Windows 上空闲的 MCP 管道阻塞无关的 I/O 操作 [@majapw-oai](https://github.com/majapw-oai)  
  - [#59728](https://github.com/openai/codex/pull/59728)  在 musl 构建中使用 Codex 发布版本作为 libcap 的首选来源 [@anp-oai](https://github.com/anp-oai)  
  - [#59732](https://github.com/openai/codex/pull/59732)  禁用原生工具时省略原生多智能体使用指引 [@won-openai](https://github.com/won-openai)  
  - [#59735](https://github.com/openai/codex/pull/59735)  支持 Guardian 直接审查已记录的 MCP 调用 [@swastik-oai](https://github.com/swastik-oai)  
  - [#59736](https://github.com/openai/codex/pull/59736)  提高通配符遍历遇到不可读路径时的错误处理测试的稳定性 @maxwell-oai[bot] 
  - [#59737](https://github.com/openai/codex/pull/59737)  仅允许 OpenAI 提供商使用 Guardian 原生多智能体历史记录 [@jif-oai](https://github.com/jif-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.168.0)  

-    2026-11-12  

<a name="section-138"></a>

###   Codex App  26.1111   

<a name="新功能"></a>

<a name="section-139"></a>

### 新功能

  - 11 月 17 日的更新在本地聊天的标题菜单中新增了派生选项。在 Git 项目中，您还可以将聊天派生到新的工作树中。 
  - 11 月 18 日更新后，在受支持的 AWS 区域中，您可以在 Amazon Bedrock 的模型选择器中选择 [GPT-6.2 Sol 和 GPT-6.2 Astra](changelog.md) 。 

<a name="性能改进和问题修复"></a>

<a name="section-140"></a>

### 性能改进和问题修复

  - 修复了价格的显示问题。如果价格（如 `$5/month`）后面的链接含有美元符号，价格和链接的一部分此前可能会被误显示为数学公式。 
  - 现在，将带格式回复中的部分内容复制并粘贴到富文本编辑器时，会保留链接、列表编号和复选框的勾选状态。 
  - 现在，从个人 > 由您创建重新打开已安装的工作空间私有插件时，可以再次使用编辑插件选项。 

-    2026-11-11  

<a name="section-141"></a>

###   Codex CLI 0.167.2   

````
$ npm install -g @openai/codex@0.167.2
````

查看详情  

<a name="新功能"></a>

<a name="section-142"></a>

## 新功能

  - 在 Google Cloud Vertex AI 上，Codex 现在默认以增量方式发送工具更新。若要关闭此功能，请将 `incremental_tools_legacy_gcp = false` 写入 `[features]` 配置节（位于 `config.toml` 中）。（[#60617](https://github.com/openai/codex/pull/60617) 、[#60848](https://github.com/openai/codex/pull/60848) ） 

<a name="更新日志"></a>

<a name="section-143"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.167.1...rust-v0.167.2](https://github.com/openai/codex/compare/rust-v0.167.1...rust-v0.167.2) 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.167.2)  

-    2026-11-10  

<a name="section-144"></a>

###   Codex App  26.1106   

<a name="新功能"></a>

<a name="section-145"></a>

### 新功能

  - 退出应用或应用崩溃后，重新打开应用时，Codex 现在会自动恢复符合条件的本地聊天。聊天必须仍处于中断状态，在过去 24 小时内有过活动，并且属于您当前使用的 ChatGPT 账户。 

<a name="性能改进和错误修复"></a>

<a name="section-146"></a>

### 性能改进和错误修复

  - 修复了切换账户时本地项目、远程项目和已置顶的任务可能从侧边栏消失的问题。 
  - 在页面中选中一段文字并添加评论时，评论框现在会在您输入时保持焦点，评论也会关联到选中的文字。 
  - 回复现在可以渲染两端各用一个美元符号括起的行内公式，例如 `$x + y$`。公式旁的价格（例如 `$5 each`）仍以文本形式显示。 

-    2026-11-10  

<a name="section-147"></a>

###   ChatGPT iOS 版  1.2026.307   

<a name="新功能"></a>

<a name="section-148"></a>

### 新功能

  - 可以将图片和文件粘贴到全屏编辑器中，也可以从已发送的提示中打开文件附件。 
  - 在 Windows 主机上，可以在文件夹选择器中切换驱动器。 
  - 可以通过听写输入批注内容。 
  - 在 iPhone Duo 上，无需离开当前任务即可隐藏任务列表。 

<a name="改进和问题修复"></a>

<a name="section-149"></a>

### 改进和问题修复

  - 重新打开正在运行的 Codex 云端任务时，已加载的消息仍然可见。 
  - 即使主机较晚才确认收到提示，已发送的提示也会始终显示在对应回复的上方。 
  - 展开命令卡片后，可以查看完整命令及更多输出内容。 
  - 改进了 iPad 和 iPhone Duo 上的键盘和工具栏交互。 
  - 修复了在 Windows 主机上打开已修改的文件和加载回复中的图片时出现的问题。在 Linux 主机上，即使找不到用户主目录，现在也能打开文件夹选择器。 
  - 现在可以使用 VoiceOver 完成手动配对，也可以在无法扫描二维码的设备上手动配对。 

-    2026-11-10  

<a name="section-150"></a>

###   Codex CLI 0.167.1   

````
$ npm install -g @openai/codex@0.167.1
````

查看详情  

<a name="更新日志"></a>

<a name="section-151"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.167.0...rust-v0.167.1](https://github.com/openai/codex/compare/rust-v0.167.0...rust-v0.167.1) 

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.167.1)  

-    2026-11-06  

<a name="section-152"></a>

###   Codex CLI 0.167.0   

````
$ npm install -g @openai/codex@0.167.0
````

查看详情  

<a name="新功能"></a>

<a name="section-153"></a>

## 新功能

  - 运行 `codex agents --no-daemon` 可打开智能体命令中心。命令中心和会话选择器现在都会标记未读结果（[#58238](https://github.com/openai/codex/pull/58238) 、[#58239](https://github.com/openai/codex/pull/58239) 、[#58263](https://github.com/openai/codex/pull/58263) 、[#58264](https://github.com/openai/codex/pull/58264) ）。 
  - 可在终端的会话选择器中切换已连接的后端，切换时会保留草稿（[#58280](https://github.com/openai/codex/pull/58280) 、[#58457](https://github.com/openai/codex/pull/58457) ）。 
  - 在支持此功能的终端中，编写消息时可预览本地图片附件。要打开之前查看过的本地图片，可点击会话记录中的图片路径（[#58261](https://github.com/openai/codex/pull/58261) 、[#58446](https://github.com/openai/codex/pull/58446) ）。 
  - 在“使用其他方式登录”下可找到 API 密钥和云服务提供商选项。启用 `gcp_setup_wizard` 后，可使用应用默认凭据或凭据文件配置 Google Cloud Vertex AI（[#57857](https://github.com/openai/codex/pull/57857) 、[#58427](https://github.com/openai/codex/pull/58427) ）。 
  - 可在 `/experimental` 中主动启用 macOS 或 Windows 的系统代理设置（[#58157](https://github.com/openai/codex/pull/58157) ）。 
  - 审批提示显示期间，可直接在会话记录中展开补丁详情（[#58281](https://github.com/openai/codex/pull/58281) ）。 

<a name="问题修复"></a>

<a name="section-154"></a>

## 问题修复

  - 切换模型提供商后，仍可看到已保存的聊天。如果某个聊天无法恢复，可查看聊天记录，并准备一条可编辑的提示词，以便在新聊天中继续（[#58202](https://github.com/openai/codex/pull/58202) ）。 
  - 按 `Ctrl+L` 可清空终端屏幕，之后仍可按 `Ctrl+T` 查看先前的消息（[#58266](https://github.com/openai/codex/pull/58266) ）。 
  - 在普通草稿中删除文本后，即使原有的 `!` 成为首字符，草稿也会保持在聊天模式（[#58412](https://github.com/openai/codex/pull/58412) ）。 
  - 网络请求结束时，对应的审批提示会关闭。对于发往同一端点的并发请求，每次只显示一个审批提示（[#58350](https://github.com/openai/codex/pull/58350) 、[#58351](https://github.com/openai/codex/pull/58351) ）。 
  - 在较长的实时 V3 对话中，随着转录文本增加，已说完部分的转录文本会保存到聊天历史记录中（[#58221](https://github.com/openai/codex/pull/58221) ）。 
  - 自动压缩上下文时，现在会计入两类响应保留下来的输出：失败的响应和缺少 Token 用量数据的响应（[#58404](https://github.com/openai/codex/pull/58404) ）。 

<a name="文档"></a>

<a name="section-155"></a>

## 文档

  - app-server 的 README 介绍了 `[permissions.network]` 下的托管网络限制，以及要求重新获得人工审批的 `prompt-user` 命令规则（[#58045](https://github.com/openai/codex/pull/58045) 、[#58182](https://github.com/openai/codex/pull/58182) ）。 
  - 从已弃用的模型迁移时，`openai-docs` 技能会推荐文档中指定的替代模型（[#58134](https://github.com/openai/codex/pull/58134) ）。 

<a name="维护更新"></a>

<a name="section-156"></a>

## 维护更新

  - DotSlash 清单现在引用随该版本发布的 Cargo 包（[#58717](https://github.com/openai/codex/pull/58717) 、[#58757](https://github.com/openai/codex/pull/58757) ）。 
  - Linux musl 构建减少了内存分配器使用的分配区数量，从而降低对话卸载后的空闲内存占用（[#58399](https://github.com/openai/codex/pull/58399) ）。 

<a name="更新日志"></a>

<a name="section-157"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.166.0...rust-v0.167.0](https://github.com/openai/codex/compare/rust-v0.166.0...rust-v0.167.0) 

  - [#57848](https://github.com/openai/codex/pull/57848)  为代码模式添加输出收集和渲染功能，并限制输出量 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57850](https://github.com/openai/codex/pull/57850)  将有上限的输出收集功能接入代码模式运行时 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57855](https://github.com/openai/codex/pull/57855)  从已安装的插件加载 TUI 中可用的插件提及项 [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#57857](https://github.com/openai/codex/pull/57857)  在 TUI 初始设置流程中添加 Google Cloud Vertex AI 配置步骤 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#57859](https://github.com/openai/codex/pull/57859)  将提供商的 OAuth 登录超时时间延长至 10 分钟 [@smurching-oai](https://github.com/smurching-oai)  
  - [#57861](https://github.com/openai/codex/pull/57861)  对托管应用跳过资源模板发现步骤 [@khong-oai](https://github.com/khong-oai)  
  - [#57862](https://github.com/openai/codex/pull/57862)  让恢复会话选择器支持跨后端连续翻页 [@bc-openai](https://github.com/bc-openai)  
  - [#57864](https://github.com/openai/codex/pull/57864)  取消 Responses Lite 轮次时允许中断上游处理 [@liame-oai](https://github.com/liame-oai)  
  - [#57866](https://github.com/openai/codex/pull/57866)  环境启动遇到暂时性故障时，在下一轮重试 [@pansul47-oai](https://github.com/pansul47-oai)  
  - [#57870](https://github.com/openai/codex/pull/57870)  为代码模式会话启用服务端输出截断 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57876](https://github.com/openai/codex/pull/57876)  在默认配置下复用已缓存的运行时按键映射 [@bc-openai](https://github.com/bc-openai)  
  - [#57883](https://github.com/openai/codex/pull/57883)  在页脚布局和动画过程中保留状态行超链接 [@joesavona](https://github.com/joesavona)  
  - [#57970](https://github.com/openai/codex/pull/57970)  为状态行添加实验性 UI 树渲染器 [@joesavona](https://github.com/joesavona)  
  - [#57974](https://github.com/openai/codex/pull/57974)  刷新 MCP 配置时应用会话级插件覆盖设置 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#57978](https://github.com/openai/codex/pull/57978)  为共享的 MCP 连接添加按聊天分配的租约 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57985](https://github.com/openai/codex/pull/57985)  在 MXC 沙盒中跳过对只读卷根目录的展开 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#58013](https://github.com/openai/codex/pull/58013)  修复 rust-clippy 分支重命名后的参数注释静态检查测试 [@seanh-oai](https://github.com/seanh-oai)  
  - [#58025](https://github.com/openai/codex/pull/58025)  为 Noise 中继请求的处理进度添加可安全写入跟踪记录的诊断信息 [@apanasenko-oai](https://github.com/apanasenko-oai)  
  - [#58028](https://github.com/openai/codex/pull/58028)  支持由 Guardian 直接审查已记录的 exec 调用 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58034](https://github.com/openai/codex/pull/58034)  添加选项，允许关闭成功处理 SSE 增量时的日志记录 [@jif-oai](https://github.com/jif-oai)  
  - [#58040](https://github.com/openai/codex/pull/58040)  在 Guardian 审查过程中保留原生工具调用的证据 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58045](https://github.com/openai/codex/pull/58045)  为托管命令添加必须重新获得人工审批的检查点 [@jif-oai](https://github.com/jif-oai)  
  - [#58057](https://github.com/openai/codex/pull/58057)  在智能体主机的测试夹具中初始化 `native_call` [@jif-oai](https://github.com/jif-oai)  
  - [#58071](https://github.com/openai/codex/pull/58071)  统一使用 Guardian 上下文传递的 Token 上限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58075](https://github.com/openai/codex/pull/58075)  根据服务端评估结果调整 Guardian 的审查方式 [@jif-oai](https://github.com/jif-oai)  
  - [#58083](https://github.com/openai/codex/pull/58083)  使用专用二进制文件生成 Bazel 模式 [@jif-oai](https://github.com/jif-oai)  
  - [#58091](https://github.com/openai/codex/pull/58091)  更新用于提取和整合记忆的默认模型 [@jif-oai](https://github.com/jif-oai)  
  - [#58110](https://github.com/openai/codex/pull/58110)  对仅用于 Windows 的 libz-sys 依赖项忽略 RUSTSEC-2026-0418 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58119](https://github.com/openai/codex/pull/58119)  为注入线程的命令添加实验性 Guardian 审查 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58121](https://github.com/openai/codex/pull/58121)  集中处理提供商请求准备阶段的身份验证检查 [@sgarg-oai](https://github.com/sgarg-oai)  
  - [#58122](https://github.com/openai/codex/pull/58122)  添加用于逐步启用 exec 工具的功能开关 [@akira-oai](https://github.com/akira-oai)  
  - [#58123](https://github.com/openai/codex/pull/58123)  为 Guardian 添加分区弹性预算配置，并校验配置值 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58125](https://github.com/openai/codex/pull/58125)  支持代码模式客户端与服务端协商输出截断方式 [@seanh-oai](https://github.com/seanh-oai)  
  - [#58127](https://github.com/openai/codex/pull/58127)  显示 TUI 启动帮助时遵循工具提示偏好设置 [@imac-oai](https://github.com/imac-oai)  
  - [#58129](https://github.com/openai/codex/pull/58129)  在为子智能体创建存储之前，先持久化子智能体的关联关系 [@radai-oai](https://github.com/radai-oai)  
  - [#58130](https://github.com/openai/codex/pull/58130)  支持在技能开关界面中粘贴搜索文本 [@xma-oai](https://github.com/xma-oai)  
  - [#58134](https://github.com/openai/codex/pull/58134)  因模型弃用而迁移时，优先选用文档指定的替代模型 [@kkahadze-oai](https://github.com/kkahadze-oai)  
  - [#58140](https://github.com/openai/codex/pull/58140)  根据线程的工作空间上下文路由独立网页搜索请求 [@sgarg-oai](https://github.com/sgarg-oai)  
  - [#58144](https://github.com/openai/codex/pull/58144)  记录更多上下文数量、大小和截断指标 [@akira-oai](https://github.com/akira-oai)  
  - [#58147](https://github.com/openai/codex/pull/58147)  将独立网页搜索的失败信息返回给模型 [@sgarg-oai](https://github.com/sgarg-oai)  
  - [#58157](https://github.com/openai/codex/pull/58157)  将系统代理支持作为实验性设置提供 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#58159](https://github.com/openai/codex/pull/58159)  为代码模式主机的输出截断添加功能开关 [@seanh-oai](https://github.com/seanh-oai)  
  - [#58161](https://github.com/openai/codex/pull/58161)  在 MCP 审批元数据中包含工具名称和注解提示 [@brisebois-oai](https://github.com/brisebois-oai)  
  - [#58165](https://github.com/openai/codex/pull/58165)  从诊断信息中排除远程插件包的 URL [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#58166](https://github.com/openai/codex/pull/58166)  明确标示运行记录的写入失败和完成状态 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#58168](https://github.com/openai/codex/pull/58168)  在 Windows 上为 MXC 禁止访问的路径创建缺失的父目录 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#58171](https://github.com/openai/codex/pull/58171)  提高取消操作和跟踪功能测试的稳定性 [@aakash-oai](https://github.com/aakash-oai)  
  - [#58172](https://github.com/openai/codex/pull/58172)  回放时校验跟踪完成记录，并检查载荷的 UTF-8 编码 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#58182](https://github.com/openai/codex/pull/58182)  支持在 `permissions.network` 下配置托管网络要求 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#58189](https://github.com/openai/codex/pull/58189)  对独立网页搜索使用仅在当前轮次有效的权限 [@sayan-oai](https://github.com/sayan-oai)  
  - [#58190](https://github.com/openai/codex/pull/58190)  允许提供商自行选择加入 Cyber 访问计划 [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#58195](https://github.com/openai/codex/pull/58195)  保持远程读取与旧版执行器的兼容性 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58196](https://github.com/openai/codex/pull/58196)  将 Bazel 发布产物设为必需，并发布 DotSlash 清单 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58198](https://github.com/openai/codex/pull/58198)  集中处理 TOML 配置的反序列化 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58202](https://github.com/openai/codex/pull/58202)  切换模型提供商后仍可访问聊天 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#58219](https://github.com/openai/codex/pull/58219)  支持使用文件存储网关 OAuth 凭据 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#58221](https://github.com/openai/codex/pull/58221)  在对话历史记录中保留实时 V3 转录文本 [@guinness-oai](https://github.com/guinness-oai)  
  - [#58237](https://github.com/openai/codex/pull/58237)  归档或删除线程时保留无关的旁支对话 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58238](https://github.com/openai/codex/pull/58238)  为嵌入式会话启用智能体命令中心 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58239](https://github.com/openai/codex/pull/58239)  在嵌入模式下启用智能体命令中心 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58240](https://github.com/openai/codex/pull/58240)  为嵌入式 app-server 会话启用 TUI 任务工具 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58241](https://github.com/openai/codex/pull/58241)  将 `mio` 从 1.2.0 更新至 1.2.4 [@euroelessar](https://github.com/euroelessar)  
  - [#58251](https://github.com/openai/codex/pull/58251)  在令牌轮换时安全地重新加载远程执行器凭据 [@tgrue-openai](https://github.com/tgrue-openai)  
  - [#58260](https://github.com/openai/codex/pull/58260)  在整个 TUI 编辑器中复用 `LocalImageAttachment` [@etraut-openai](https://github.com/etraut-openai)  
  - [#58261](https://github.com/openai/codex/pull/58261)  在 TUI 编辑器中添加本地图片缩略图 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58263](https://github.com/openai/codex/pull/58263)  在 TUI 命令中心显示未读结果 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58264](https://github.com/openai/codex/pull/58264)  在选择器中显示未读会话，并在查看会话记录后将其标为已读 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58266](https://github.com/openai/codex/pull/58266)  使用 Ctrl+L 清空终端时保留会话历史记录 [@xma-oai](https://github.com/xma-oai)  
  - [#58270](https://github.com/openai/codex/pull/58270)  识别 Rex 终端，并为宠物启用 Kitty 图形协议 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58280](https://github.com/openai/codex/pull/58280)  在应用内的恢复会话选择器中复用已连接的后端 [@bc-openai](https://github.com/bc-openai)  
  - [#58281](https://github.com/openai/codex/pull/58281)  在显示审批提示期间支持就地审查补丁 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58324](https://github.com/openai/codex/pull/58324)  在刷新令牌期间，将身份验证信息重新加载失败视为暂时性故障 [@jif-oai](https://github.com/jif-oai)  
  - [#58341](https://github.com/openai/codex/pull/58341)  为留言板工具添加 MCP 适配器 [@jif-oai](https://github.com/jif-oai)  
  - [#58343](https://github.com/openai/codex/pull/58343)  在无法读取密钥环时，仍可通过备用机制刷新令牌 [@jif-oai](https://github.com/jif-oai)  
  - [#58350](https://github.com/openai/codex/pull/58350)  在网络请求结束时关闭对应的审批提示 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58351](https://github.com/openai/codex/pull/58351)  按端点依次显示人工网络审批提示 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58352](https://github.com/openai/codex/pull/58352)  允许在初始工具清单收集完成前发现应用目录 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#58355](https://github.com/openai/codex/pull/58355)  修复远程执行器身份验证超时后的恢复问题 [@jif-oai](https://github.com/jif-oai)  
  - [#58357](https://github.com/openai/codex/pull/58357)  将工具使用前的钩子处理逻辑提取为辅助函数 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58361](https://github.com/openai/codex/pull/58361)  在运行时解析过程中保留模型元数据的来源 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58368](https://github.com/openai/codex/pull/58368)  在检查 Guardian 直接审查策略之前应用 PreToolUse 钩子 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58378](https://github.com/openai/codex/pull/58378)  将智能体的 MCP 元数据限定在主机选定的插件注册项内 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58380](https://github.com/openai/codex/pull/58380)  向已连接的客户端广播线程各分区的变更 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#58381](https://github.com/openai/codex/pull/58381)  修复切换工作空间后对尚未完成的刷新操作的检测 [@jif-oai](https://github.com/jif-oai)  
  - [#58385](https://github.com/openai/codex/pull/58385)  测试 V8 类型化数组的内联存储上限 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#58388](https://github.com/openai/codex/pull/58388)  支持按完整条目为 Guardian 上下文弹性分配预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58390](https://github.com/openai/codex/pull/58390)  允许主机在启动其管理的子实例时访问父级上下文 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58395](https://github.com/openai/codex/pull/58395)  为 MCP 工具请求添加带作用域的主机元数据钩子 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58399](https://github.com/openai/codex/pull/58399)  减少 Linux musl 构建中 jemalloc 的内存分配区数量 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58403](https://github.com/openai/codex/pull/58403)  在 Windows 以外的平台上，从项目目录外执行包更新 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#58404](https://github.com/openai/codex/pull/58404)  修正响应缺少可用的用量数据时对上下文 Token 数量的估算 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58405](https://github.com/openai/codex/pull/58405)  添加选项，允许关闭增量模型变更通知 [@chetan-oai](https://github.com/chetan-oai)  
  - [#58406](https://github.com/openai/codex/pull/58406)  支持线程继承主机的指令和执行策略 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58410](https://github.com/openai/codex/pull/58410)  默认启用延迟加载的工具世界状态 [@adaley-openai](https://github.com/adaley-openai)  
  - [#58411](https://github.com/openai/codex/pull/58411)  允许主机等待输入活动，同时保留输入事件供后续处理 [@rhan-oai](https://github.com/rhan-oai)  
  - [#58412](https://github.com/openai/codex/pull/58412)  在聊天编辑器中，将删除文本后出现在开头的感叹号视为普通字符 [@xma-oai](https://github.com/xma-oai)  
  - [#58418](https://github.com/openai/codex/pull/58418)  简化对已记录的 exec 命令的审查 [@swastik-oai](https://github.com/swastik-oai)  
  - [#58427](https://github.com/openai/codex/pull/58427)  将其他登录方式归入子菜单 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#58428](https://github.com/openai/codex/pull/58428)  支持在插件配置中指定应用设置 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#58430](https://github.com/openai/codex/pull/58430)  添加音频文件引用，并在运行时明确拒绝此类引用 [@hung-oai](https://github.com/hung-oai)  
  - [#58434](https://github.com/openai/codex/pull/58434)  将音频校验失败视为不可重试的输入错误 [@hung-oai](https://github.com/hung-oai)  
  - [#58436](https://github.com/openai/codex/pull/58436)  添加交互控件并更新内联可视化样式 [@philipp-oai](https://github.com/philipp-oai)  
  - [#58441](https://github.com/openai/codex/pull/58441)  在模型目录消息中保留应用的使用说明 [@goodman-oai](https://github.com/goodman-oai)  
  - [#58444](https://github.com/openai/codex/pull/58444)  在弹性分配前为 Guardian 上下文条目设置上限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58446](https://github.com/openai/codex/pull/58446)  支持在 TUI 中点击已查看图片的路径 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58454](https://github.com/openai/codex/pull/58454)  在准备 Guardian 上下文时支持弹性分配预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#58456](https://github.com/openai/codex/pull/58456)  在失败的推理跟踪记录中保留不完整的响应输出 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#58457](https://github.com/openai/codex/pull/58457)  在 TUI 中启用跨后端会话切换 [@bc-openai](https://github.com/bc-openai)  
  - [#58459](https://github.com/openai/codex/pull/58459)  改进 Bazel CI 的快照处理和 OTLP 测试清理流程 [@imac-oai](https://github.com/imac-oai)  
  - [#58713](https://github.com/openai/codex/pull/58713)  将接管新会话的逻辑从 TUI 会话启动流程中提取出来 [@bc-openai](https://github.com/bc-openai)  
  - [#58714](https://github.com/openai/codex/pull/58714)  在智能体中心按状态分组，并在组内将最近的任务排在前面 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58716](https://github.com/openai/codex/pull/58716)  支持通过 GNU screen 转发 OSC 52 剪贴板数据 [@etraut-openai](https://github.com/etraut-openai)  
  - [#58717](https://github.com/openai/codex/pull/58717)  将 Bazel 检查改为仅供参考，并暂停发布 Bazel 构建产物 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#58718](https://github.com/openai/codex/pull/58718)  支持在内嵌区域中渲染 TUI 对话 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#58719](https://github.com/openai/codex/pull/58719)  将原生语音依赖项接入完整的 Rust CI 流程 [@bc-openai](https://github.com/bc-openai)  
  - [#58720](https://github.com/openai/codex/pull/58720)  在子智能体选择器中优先显示待审批项 [@tamird](https://github.com/tamird)  
  - [#58722](https://github.com/openai/codex/pull/58722)  为 TUI 后端会话添加命名和导航辅助函数 [@bc-openai](https://github.com/bc-openai)  
  - [#58727](https://github.com/openai/codex/pull/58727)  使用本地 Bazel 构建语音功能的发布版本 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#58751](https://github.com/openai/codex/pull/58751)  从实时分页历史记录中释放已被替代的助手文本 [@btraut-openai](https://github.com/btraut-openai)  
  - [#58757](https://github.com/openai/codex/pull/58757)  从 DotSlash 发布配置中移除 Bazel 输出 [@fcoury-oai](https://github.com/fcoury-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.167.0)  

-    2026-11-05  

<a name="section-158"></a>

###   Codex App  26.1103   

<a name="性能改进和问题修复"></a>

<a name="section-159"></a>

### 性能改进和问题修复

  - 在 macOS 和 Windows 上，主屏幕加载更快，现有聊天中的首条回复显示得更早，打开 PDF 预览和代码审查的速度也更快。 
  - 修复了 macOS 上的一个问题：如果应用启动时未设置语言，集成终端可能无法正确显示非 ASCII 字符。 
  - 自 11 月 8 日更新后，发送、排队和引导按钮在不可用时会变暗。 

-    2026-11-03  

<a name="section-160"></a>

###   Codex App  26.1029   

<a name="新功能"></a>

<a name="section-161"></a>

### 新功能

  - Codex 现在可以操作应用内浏览器中需要按住某个键才能使用的控件。 

<a name="性能改进和错误修复"></a>

<a name="section-162"></a>

### 性能改进和错误修复

  - 在聊天或 PDF 中查找内容时，查找栏现在会等到搜索完成后才提示没有匹配结果。 

-    2026-11-02  

<a name="section-163"></a>

###   ChatGPT iOS 版  1.2026.300   

<a name="新功能"></a>

<a name="section-164"></a>

### 新功能

  - 现在可以直接在全屏编辑器中添加、预览和移除附件。 
  - 任务的已读状态现在会与支持此功能的主机同步，有助于清除各设备上过期的未读标记。 

<a name="改进和问题修复"></a>

<a name="section-165"></a>

### 改进和问题修复

  - 默认情况下，后续消息会引导正在运行的任务。如果您已保存其他偏好设置，则按您的设置处理。 
  - 改进了回复批注功能。您可以为选中的文本添加或编辑批注，也可以轻点引用编号，回到相应文本并查看批注。 
  - 从 iOS 发送后续消息时，使用自定义提供商的任务会沿用原有的模型和推理强度设置。 
  - 重新打开任务时，发送失败的提示会保留附件，您可以连同附件一起重新发送。 
  - 改进了打开任务、滚动浏览长篇草稿以及返回已打开的编辑器时的键盘表现。 
  - 在紧凑布局和分栏布局之间切换时，草稿、文本选区和撤销历史记录都会保留。 
  - 改进了 iPhone Duo 上的布局，支持全宽编辑，操作控件也会保持在键盘上方。 
  - 现在可以通过链接直接打开文件，关闭预览后会返回任务。指向工作空间外部文件的绝对路径链接也能正确打开。 
  - 对于使用相对文件路径的图像，系统会以原始轮次的运行目录为基准加载图像。 
  - 修复了内嵌可视化中图表标签和条形不可见的问题。 
  - 重新连接失败时，只会显示一个“重试”控件。该控件在 iPad 上的对齐效果也有所改善。 
  - 当计算机显示为离线时，归档任务可以触发与其主机的重新连接。 

<a name="month-2026-10-section"></a>

<a name="month-2026-10"></a>

<a name="section-166"></a>

##  2026年10月 

-    2026-10-29  

<a name="section-167"></a>

###   Codex App  26.1027   

<a name="新功能"></a>

<a name="section-168"></a>

### 新功能

  - 在 Windows 上，指向 `%LOCALAPPDATA%\Microsoft\WindowsApps\chatgpt-desktop.exe` 的快捷方式现在可以在应用更新后继续使用。 
  - 在 10 月 31 日的更新中，应用退出或崩溃后，如果您重新打开应用时登录的是同一个 ChatGPT 账户，Codex 会针对过去 24 小时内活跃但已中断的本地聊天，提示您选择恢复或保持暂停。 

<a name="性能改进和问题修复"></a>

<a name="section-169"></a>

### 性能改进和问题修复

  - 如果切换 Git 分支失败，Codex 现在会将各项更改恢复到切换前的已暂存或未暂存状态。 

-    2026-10-29  

<a name="section-170"></a>

###   Codex CLI 0.166.0   

````
$ npm install -g @openai/codex@0.166.0
````

查看详情  

<a name="新功能"></a>

<a name="section-171"></a>

## 新功能

  - 支持用键盘在对话记录中选择文本，可按词、行或页移动，还可在选择时搜索并自定义快捷键。（[#57221](https://github.com/openai/codex/pull/57221) 、[#57222](https://github.com/openai/codex/pull/57222) 、[#57223](https://github.com/openai/codex/pull/57223) 、[#57224](https://github.com/openai/codex/pull/57224) ） 
  - 异步问题、选项、答案以及对话记录中的回复现在都以一致的方式渲染 Markdown。（[#57259](https://github.com/openai/codex/pull/57259) 、[#57292](https://github.com/openai/codex/pull/57292) ） 
  - 在内置模型目录以及 Vertex AI 和 Amazon Bedrock 的模型目录中新增了 GPT-6.1 Terra。（[#57293](https://github.com/openai/codex/pull/57293) ） 
  - 新增 `codex queue --resume`，可在将消息加入队列后恢复已卸载的线程。（[#57232](https://github.com/openai/codex/pull/57232) ） 
  - TUI 现在会更清楚地解释安全策略为何拦截请求，并提供更安全的后续提示词供选择。（[#57363](https://github.com/openai/codex/pull/57363) 、[#57365](https://github.com/openai/codex/pull/57365) ） 
  - 新增 `codex doctor --network-only`，可专门诊断配置、网络连接和 WebSocket 问题。（[#57606](https://github.com/openai/codex/pull/57606) ） 

<a name="问题修复"></a>

<a name="section-172"></a>

## 问题修复

  - 恢复或派生线程时，保留已确认的审批和权限设置。（[#57227](https://github.com/openai/codex/pull/57227) ） 
  - 恢复消息输入框中已剪切的文本时，保留本地图片附件。（[#57502](https://github.com/openai/codex/pull/57502) ） 
  - 修复了 macOS 上的独立发行版清理问题，此问题会在已安装的版本正在使用或路径包含非 ASCII 字符时出现。（[#57503](https://github.com/openai/codex/pull/57503) ） 
  - 取消归档父线程时，一并恢复其下创建的后代线程。（[#57635](https://github.com/openai/codex/pull/57635) ） 
  - 修复了 app-server 线程启动和关闭时的竞态问题，并及时释放已结束的运行时。（[#57787](https://github.com/openai/codex/pull/57787) 、[#57788](https://github.com/openai/codex/pull/57788) ） 
  - 改进了 TUI 重新连接后的恢复逻辑，包括离线时对 `/quit` 和 `/exit` 的处理。（[#57820](https://github.com/openai/codex/pull/57820) ） 
  - 恢复或派生线程时，保留推理 Token 的用量记录，避免过早触发上下文压缩。（[#57839](https://github.com/openai/codex/pull/57839) ） 

<a name="维护工作"></a>

<a name="section-173"></a>

## 维护工作

  - Bazel 改为从源码构建 V8，使用与构建目标匹配的 Rust 绑定，并支持在 Windows 上使用 MSVC 原生构建归档库。（[#57164](https://github.com/openai/codex/pull/57164) 、[#57269](https://github.com/openai/codex/pull/57269) 、[#57644](https://github.com/openai/codex/pull/57644) 、[#57832](https://github.com/openai/codex/pull/57832) ） 
  - 在官方 CLI 和 app-server 发行包中提供独立执行器。（[#57837](https://github.com/openai/codex/pull/57837) ） 
  - 开发构建和发行构建统一使用 Node.js 24.22.1 和 Rust 1.95.0。（[#57168](https://github.com/openai/codex/pull/57168) 、[#57373](https://github.com/openai/codex/pull/57373) ） 

<a name="变更日志"></a>

<a name="section-174"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.165.0...rust-v0.166.0](https://github.com/openai/codex/compare/rust-v0.165.0...rust-v0.166.0) 

  - [#56468](https://github.com/openai/codex/pull/56468)  为 Windows 文件系统沙盒辅助程序保留 `SystemRoot` [@jif-oai](https://github.com/jif-oai)  
  - [#56477](https://github.com/openai/codex/pull/56477)  改为在组装上下文时限制 Guardian 审批理由的长度 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#56483](https://github.com/openai/codex/pull/56483)  允许已安装插件的元数据跳过展示信息补全步骤 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#56493](https://github.com/openai/codex/pull/56493)  改为在组装上下文时准备 Guardian 工具描述 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#56494](https://github.com/openai/codex/pull/56494)  支持在留言板上插入或更新频道 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56495](https://github.com/openai/codex/pull/56495)  支持在本地留言板上分页查询频道订阅 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56505](https://github.com/openai/codex/pull/56505)  将同步 Guardian 工具调用的截断推迟到准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#56514](https://github.com/openai/codex/pull/56514)  在工具分发的整个过程中保留追踪上下文 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#56515](https://github.com/openai/codex/pull/56515)  为轮次启动和响应流添加追踪埋点 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#56516](https://github.com/openai/codex/pull/56516)  TUI 启动时遵循服务器审批策略的默认设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#56524](https://github.com/openai/codex/pull/56524)  在追踪记录中标明所属轮次、工具和技能 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#56525](https://github.com/openai/codex/pull/56525)  移除显式指定模型目录时的 1 MiB 响应大小限制 [@eternal-openai](https://github.com/eternal-openai)  
  - [#56530](https://github.com/openai/codex/pull/56530)  发布时记录技能目录和插件目录的大小 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#56533](https://github.com/openai/codex/pull/56533)  将同步 Guardian 工具输出的截断推迟到对话记录准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#56535](https://github.com/openai/codex/pull/56535)  将保留首尾内容的缓冲区提取到实用工具 crate 中 [@seanh-oai](https://github.com/seanh-oai)  
  - [#56543](https://github.com/openai/codex/pull/56543)  按后端分别跟踪线程恢复选择器的分页和选择元数据 [@bc-openai](https://github.com/bc-openai)  
  - [#56552](https://github.com/openai/codex/pull/56552)  在 NFS 上使用 DELETE 日志模式初始化 SQLite 数据库 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#56553](https://github.com/openai/codex/pull/56553)  在线程钩子列表中包含环境钩子 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#56554](https://github.com/openai/codex/pull/56554)  支持使用经掩码处理的 AWS 凭据为本地代理请求签名 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56555](https://github.com/openai/codex/pull/56555)  在准备对话记录时应用同步 Guardian 消息限制 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#56556](https://github.com/openai/codex/pull/56556)  Guardian v2 的所有异步分类均使用对话 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56557](https://github.com/openai/codex/pull/56557)  在 Guardian 传输测试中覆盖保留采样的行为 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56559](https://github.com/openai/codex/pull/56559)  移除 Guardian 中特定于快照的上下文辅助函数 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56560](https://github.com/openai/codex/pull/56560)  支持在提供方设置中配置 GCP 项目和位置 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#57164](https://github.com/openai/codex/pull/57164)  将 V8 的 Bazel 构建图移入 Codex [@seanh-oai](https://github.com/seanh-oai)  
  - [#57165](https://github.com/openai/codex/pull/57165)  在 Bazel 目标边界强制应用 V8 构建产物配置 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57166](https://github.com/openai/codex/pull/57166)  插件市场自动更新失败时，在启动时显示警告 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57167](https://github.com/openai/codex/pull/57167)  跟踪 CUA 工具调用的开始事件，并对生命周期事件去重 [@trpcic-openai](https://github.com/trpcic-openai)  
  - [#57168](https://github.com/openai/codex/pull/57168)  集中管理 Node.js 版本，统一使用 24.22.1 [@anp-oai](https://github.com/anp-oai)  
  - [#57169](https://github.com/openai/codex/pull/57169)  理清配置加载器 API，并复用交互式登录的初始化逻辑 [@smurching-oai](https://github.com/smurching-oai)  
  - [#57170](https://github.com/openai/codex/pull/57170)  将预构建的 argument-comment-lint 更新至 `rust-v0.164.0` [@tamird](https://github.com/tamird)  
  - [#57171](https://github.com/openai/codex/pull/57171)  在模型请求中集成运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#57172](https://github.com/openai/codex/pull/57172)  在 app-server 线程条目中提供生命周期时间戳 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57174](https://github.com/openai/codex/pull/57174)  支持在 MITM 钩子中按指定范围替换请求体内的密钥 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#57175](https://github.com/openai/codex/pull/57175)  将 config-server 策略集成到启动和身份验证流程中 [@smurching-oai](https://github.com/smurching-oai)  
  - [#57176](https://github.com/openai/codex/pull/57176)  将 Guardian Node REPL 输出的截断推迟到提示词准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57178](https://github.com/openai/codex/pull/57178)  默认将使用 FedRAMP API 密钥的请求路由到政府专用端点 [@lsingh-oai](https://github.com/lsingh-oai)  
  - [#57179](https://github.com/openai/codex/pull/57179)  在 `apply_auth_headers` 中统一处理异步请求头身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#57180](https://github.com/openai/codex/pull/57180)  为独立网络代理添加遵循约束条件的配置 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#57181](https://github.com/openai/codex/pull/57181)  支持为不受信任的附加上下文指定可选名称 [@akira-oai](https://github.com/akira-oai)  
  - [#57185](https://github.com/openai/codex/pull/57185)  集中处理统一执行器的输出渲染 [@anp-oai](https://github.com/anp-oai)  
  - [#57186](https://github.com/openai/codex/pull/57186)  无法读取 glob 搜索根目录的元数据时，拒绝执行搜索 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#57187](https://github.com/openai/codex/pull/57187)  支持设置建议性的运行预算，并可选择强制执行限额 [@nvogt-oai](https://github.com/nvogt-oai)  
  - [#57188](https://github.com/openai/codex/pull/57188)  支持为 GCP 提供方身份验证指定替代凭据文件 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#57191](https://github.com/openai/codex/pull/57191)  直接从 stdout 和 stderr 读取统一执行器的输出 [@anp-oai](https://github.com/anp-oai)  
  - [#57192](https://github.com/openai/codex/pull/57192)  根据执行器版本决定是否启用 V2 能力发现 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#57193](https://github.com/openai/codex/pull/57193)  在运行轨迹回放中保留失败的 `write_stdin` 调用 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57194](https://github.com/openai/codex/pull/57194)  按运行时处理程序对运行记录中的工具调用进行分类 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57196](https://github.com/openai/codex/pull/57196)  为共享连接的各个调用方隔离 MCP 输入和超时设置 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57197](https://github.com/openai/codex/pull/57197)  让 TUI 中关于技能启用和停用的摘要更清楚 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57198](https://github.com/openai/codex/pull/57198)  在 PreToolUse 钩子中报告本地命令的工作目录 [@eternal-openai](https://github.com/eternal-openai)  
  - [#57199](https://github.com/openai/codex/pull/57199)  在 UTF-8 字符边界处截断运行记录的 JSON 摘要 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57201](https://github.com/openai/codex/pull/57201)  通过功能开关控制是否记录直接工具调用的关键路径 [@taohong339](https://github.com/taohong339)  
  - [#57202](https://github.com/openai/codex/pull/57202)  在运行时的各个 Future 之间保留工具分发的追踪区段 [@trpcic-openai](https://github.com/trpcic-openai)  
  - [#57203](https://github.com/openai/codex/pull/57203)  在权限钩子和工具调用后钩子中保留命令的工作目录 [@eternal-openai](https://github.com/eternal-openai)  
  - [#57204](https://github.com/openai/codex/pull/57204)  注册 `untrusted_as_tool_output` 功能开关 [@akira-oai](https://github.com/akira-oai)  
  - [#57206](https://github.com/openai/codex/pull/57206)  在依赖项检查中忽略 crypto-bigint 的时序安全公告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57207](https://github.com/openai/codex/pull/57207)  将等待审批的时间计入工具关键路径耗时 [@taohong339](https://github.com/taohong339)  
  - [#57208](https://github.com/openai/codex/pull/57208)  在 Unix 独立版更新流程中向上传递安装程序下载失败的错误 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57209](https://github.com/openai/codex/pull/57209)  在分析数据中报告每轮的关键路径耗时 [@taohong339](https://github.com/taohong339)  
  - [#57210](https://github.com/openai/codex/pull/57210)  支持由用户主动为本地 stdio MCP 服务器启用协议发现 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57211](https://github.com/openai/codex/pull/57211)  在不同聊天之间共享符合条件的本地 stdio MCP 连接 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57212](https://github.com/openai/codex/pull/57212)  为代码模式下的 gRPC 响应启用 zstd 压缩 [@cayoub-oai](https://github.com/cayoub-oai)  
  - [#57215](https://github.com/openai/codex/pull/57215)  分别协调线程恢复选择器的各个数据源 [@bc-openai](https://github.com/bc-openai)  
  - [#57218](https://github.com/openai/codex/pull/57218)  远程 app-server 客户端支持通过协商启用 WebSocket 压缩 [@thorvald-oai](https://github.com/thorvald-oai)  
  - [#57220](https://github.com/openai/codex/pull/57220)  记录 app-server 的 WebSocket 压缩统计数据 [@thorvald-oai](https://github.com/thorvald-oai)  
  - [#57221](https://github.com/openai/codex/pull/57221)  扩展对话记录中的键盘导航和文本选择功能 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57222](https://github.com/openai/codex/pull/57222)  将查找功能集成到对话记录的选择模式中 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57223](https://github.com/openai/codex/pull/57223)  在对话记录浮层中接入键盘选择功能 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57224](https://github.com/openai/codex/pull/57224)  修复对话记录选择模式下的输入路由，并保留消息输入框中的草稿 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57225](https://github.com/openai/codex/pull/57225)  支持通过托管配置在 NFS 上强制使用 DELETE 日志模式 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57226](https://github.com/openai/codex/pull/57226)  支持在使用共享文件权限时迁移 NFS 上的数据库 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57227](https://github.com/openai/codex/pull/57227)  恢复和派生线程时保留已确认的权限 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57228](https://github.com/openai/codex/pull/57228)  将远程控制配对的时限设为 35 秒 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57229](https://github.com/openai/codex/pull/57229)  简化代码模式下单元执行完成通知的传递流程 [@cconger](https://github.com/cconger)  
  - [#57232](https://github.com/openai/codex/pull/57232)  为 `codex queue` 添加可选的线程恢复功能 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57233](https://github.com/openai/codex/pull/57233)  遇到持续性 I/O 错误时停止加载 dotenv [@etraut-openai](https://github.com/etraut-openai)  
  - [#57234](https://github.com/openai/codex/pull/57234)  避免注册表身份验证测试夹具中的凭据冲突 [@jif-oai](https://github.com/jif-oai)  
  - [#57235](https://github.com/openai/codex/pull/57235)  在 exec_command 遥测数据中标记配置的 shell 快照模式 [@jif-oai](https://github.com/jif-oai)  
  - [#57238](https://github.com/openai/codex/pull/57238)  在子智能体上下文继承测试中覆盖 V2 创建流程 [@tamird](https://github.com/tamird)  
  - [#57239](https://github.com/openai/codex/pull/57239)  使 MCP HTTP 探测超时测试的结果可复现 [@jif-oai](https://github.com/jif-oai)  
  - [#57240](https://github.com/openai/codex/pull/57240)  限制内存基线文件的大小，并恢复不完整的快照 [@dhruvgupta-oai](https://github.com/dhruvgupta-oai)  
  - [#57241](https://github.com/openai/codex/pull/57241)  对加密的 Guardian 对话记录应用已配置的消息限制 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57242](https://github.com/openai/codex/pull/57242)  将默认线程卸载延迟缩短至 1 分钟 [@jif-oai](https://github.com/jif-oai)  
  - [#57243](https://github.com/openai/codex/pull/57243)  在启动时的草稿交接测试中暂停 Tokio 时钟 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57244](https://github.com/openai/codex/pull/57244)  在统一执行器复用测试中等待进程结束 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57245](https://github.com/openai/codex/pull/57245)  提高队列消息被拒绝这一场景的测试稳定性 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57247](https://github.com/openai/codex/pull/57247)  在锁守卫被销毁时释放运行记录维护锁 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57248](https://github.com/openai/codex/pull/57248)  在登录令牌刷新测试中等待身份验证状态发布 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57249](https://github.com/openai/codex/pull/57249)  允许在 app-server 启动时禁用插件发现预取 [@zamoshchin-openai](https://github.com/zamoshchin-openai)  
  - [#57251](https://github.com/openai/codex/pull/57251)  为 ENT26 套餐显示以美元直接计量的线程用量 [@jif-oai](https://github.com/jif-oai)  
  - [#57253](https://github.com/openai/codex/pull/57253)  允许守护进程缓慢启动，同时检测进程提前退出的情况 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57255](https://github.com/openai/codex/pull/57255)  记录经审查的 zstd 安全公告例外项 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57256](https://github.com/openai/codex/pull/57256)  在附加线程的视图中排除父线程历史记录 [@btraut-openai](https://github.com/btraut-openai)  
  - [#57257](https://github.com/openai/codex/pull/57257)  生成工具建议时，避免对连接器目录执行不必要的操作 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57258](https://github.com/openai/codex/pull/57258)  降低探测远程插件目录缓存的开销 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57259](https://github.com/openai/codex/pull/57259)  在 TUI 的异步问题选项中渲染 Markdown [@imac-oai](https://github.com/imac-oai)  
  - [#57260](https://github.com/openai/codex/pull/57260)  集中处理权限请求的准备工作和审批操作 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57261](https://github.com/openai/codex/pull/57261)  将 `apply_patch` 请求的准备与执行分开 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57262](https://github.com/openai/codex/pull/57262)  支持通过 `skill_catalog_deltas` 启用增量技能目录 [@adaley-openai](https://github.com/adaley-openai)  
  - [#57263](https://github.com/openai/codex/pull/57263)  权限路径警告支持使用模型目录指定的文案 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57265](https://github.com/openai/codex/pull/57265)  在 TUI 的状态信息中显示实际生效的处理层级 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57267](https://github.com/openai/codex/pull/57267)  在 TUI 中继续由服务器管理云端对话设置 [@bc-openai](https://github.com/bc-openai)  
  - [#57268](https://github.com/openai/codex/pull/57268)  记录启动嵌入式 TUI 的原因 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57269](https://github.com/openai/codex/pull/57269)  支持在 Windows 上使用 MSVC 从 V8 源码原生构建归档库 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57270](https://github.com/openai/codex/pull/57270)  为沙盒命令和远程 exec-server 命令加载云端配置 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#57271](https://github.com/openai/codex/pull/57271)  在警告查看器中启用文本选择和鼠标滚动 [@imac-oai](https://github.com/imac-oai)  
  - [#57272](https://github.com/openai/codex/pull/57272)  为代码模式下的输出截断添加协议约定 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57273](https://github.com/openai/codex/pull/57273)  拒绝 `codex queue` 不支持的选项 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57274](https://github.com/openai/codex/pull/57274)  将 REPL 证据的渲染推迟到同步上下文准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57275](https://github.com/openai/codex/pull/57275)  为高级用量限制保留图像生成失败的元数据 [@jimxie-oai](https://github.com/jimxie-oai)  
  - [#57276](https://github.com/openai/codex/pull/57276)  扩展程序的世界状态部分支持窗口前缀 [@fc-oai](https://github.com/fc-oai)  
  - [#57277](https://github.com/openai/codex/pull/57277)  使用 crates.io 上发布的 `i18n-config` 版本 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57278](https://github.com/openai/codex/pull/57278)  重构智能体创建、启动和通信的辅助函数 [@rhan-oai](https://github.com/rhan-oai)  
  - [#57279](https://github.com/openai/codex/pull/57279)  将不受信任的附加上下文渲染为带名称的工具输出 [@akira-oai](https://github.com/akira-oai)  
  - [#57280](https://github.com/openai/codex/pull/57280)  在运行轨迹中保留完整的 MCP 结果 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57281](https://github.com/openai/codex/pull/57281)  在远程 App Server 会话中支持在智能体之间导航 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57282](https://github.com/openai/codex/pull/57282)  以缩写单位显示 Token 数量时，若取整后达到进位阈值，则改用更大的一级单位 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57284](https://github.com/openai/codex/pull/57284)  将 TUI 鼠标捕获行为定义为显式策略 [@imac-oai](https://github.com/imac-oai)  
  - [#57285](https://github.com/openai/codex/pull/57285)  由终端处理已展开问题中的链接 [@imac-oai](https://github.com/imac-oai)  
  - [#57286](https://github.com/openai/codex/pull/57286)  在托管要求中支持 `network_proxy` [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#57287](https://github.com/openai/codex/pull/57287)  在派生的预测分支中保留父级工具声明 [@keyz](https://github.com/keyz)  
  - [#57290](https://github.com/openai/codex/pull/57290)  新增插件进程宿主，支持有界 IPC 和生命周期管理 [@joesavona](https://github.com/joesavona)  
  - [#57291](https://github.com/openai/codex/pull/57291)  使用枚举表示用户消息的展示方式 [@imac-oai](https://github.com/imac-oai)  
  - [#57292](https://github.com/openai/codex/pull/57292)  在 TUI 中使用 Markdown 渲染异步问题和回复 [@imac-oai](https://github.com/imac-oai)  
  - [#57293](https://github.com/openai/codex/pull/57293)  将 GPT-6.1 Terra 加入模型目录 [@BOZHANG-OAI](https://github.com/BOZHANG-OAI)  
  - [#57294](https://github.com/openai/codex/pull/57294)  提取插件管理器的错误类型，并用 Box 封装实时交接路由 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#57295](https://github.com/openai/codex/pull/57295)  将同步 Guardian 证据限制的应用推迟到准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57304](https://github.com/openai/codex/pull/57304)  在工作空间路由过程中显示刷新令牌被拒绝的错误 [@smurching-oai](https://github.com/smurching-oai)  
  - [#57307](https://github.com/openai/codex/pull/57307)  在 blob 大小策略中将 `openai/fence` 升级到 `v0.12.2` [@joesavona](https://github.com/joesavona)  
  - [#57311](https://github.com/openai/codex/pull/57311)  在运行轨迹中保留工具输出版本和历史记录顺序 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57312](https://github.com/openai/codex/pull/57312)  集中处理 Guardian 根上下文的准备工作 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57313](https://github.com/openai/codex/pull/57313)  网关默认通过 Authorization 请求头传递 OAuth Bearer 令牌 [@smurching-oai](https://github.com/smurching-oai)  
  - [#57314](https://github.com/openai/codex/pull/57314)  格式化所有 Rust 源文件，并整理代码仓库检查项 [@joesavona](https://github.com/joesavona)  
  - [#57315](https://github.com/openai/codex/pull/57315)  防止运行失败的子智能体将任务标记为需要关注 [@bc-openai](https://github.com/bc-openai)  
  - [#57317](https://github.com/openai/codex/pull/57317)  支持由用户为明确选中的插件主动启用简明提示 [@adaley-openai](https://github.com/adaley-openai)  
  - [#57325](https://github.com/openai/codex/pull/57325)  在模型目录中添加用于细粒度审批模板的字段 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57342](https://github.com/openai/codex/pull/57342)  将 TUI 会话恢复的准备阶段与激活阶段分开 [@bc-openai](https://github.com/bc-openai)  
  - [#57352](https://github.com/openai/codex/pull/57352)  在 npm 包装程序中保留子进程因信号而失败的信息 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57353](https://github.com/openai/codex/pull/57353)  授予 MXC 路径权限时跳过对象标识预检 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#57357](https://github.com/openai/codex/pull/57357)  NFS 数据库迁移未找到数据库时报告这一情况 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57358](https://github.com/openai/codex/pull/57358)  在多个进程间串行执行会话索引修改 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57360](https://github.com/openai/codex/pull/57360)  为线程写入器协调锁设置最长等待时间 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57363](https://github.com/openai/codex/pull/57363)  在 TUI 中解释安全策略拦截的原因，并给出当前轮次可采取的后续措施 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57365](https://github.com/openai/codex/pull/57365)  TUI 中的请求被安全策略拦截后，提供更安全的改写建议 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57366](https://github.com/openai/codex/pull/57366)  在 `/status` 中显示选中的 ChatGPT 工作空间 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57373](https://github.com/openai/codex/pull/57373)  将 Rust 工具链版本固定为 1.95.0 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI)  
  - [#57391](https://github.com/openai/codex/pull/57391)  返回 shell 前处理完所有待处理的终端报告 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57393](https://github.com/openai/codex/pull/57393)  在 TUI 的数学公式中渲染积分上下限和带圆括号的矩阵 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57394](https://github.com/openai/codex/pull/57394)  为 App Server 添加实验性的 GCP 账号设置功能 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#57420](https://github.com/openai/codex/pull/57420)  将 TypeScript 导出类型中的线程条目时间戳设为可选 [@keyz](https://github.com/keyz)  
  - [#57425](https://github.com/openai/codex/pull/57425)  集中处理 Guardian 根上下文的准备工作 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57430](https://github.com/openai/codex/pull/57430)  在现有工作进程的 Guardian 审查中测试目标来源 [@jif-oai](https://github.com/jif-oai)  
  - [#57433](https://github.com/openai/codex/pull/57433)  支持由用户主动为原生工具调用启用同步 Guardian 审查 [@jif-oai](https://github.com/jif-oai)  
  - [#57435](https://github.com/openai/codex/pull/57435)  将统一执行器的命令准备逻辑提取到可复用模块中 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57438](https://github.com/openai/codex/pull/57438)  在统一执行流程中传递已准备好的命令 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57439](https://github.com/openai/codex/pull/57439)  使用自定义 OpenAI 基础 URL 时保留 Guardian 请求元数据 [@jif-oai](https://github.com/jif-oai)  
  - [#57441](https://github.com/openai/codex/pull/57441)  为 Guardian 添加原生多智能体历史记录功能开关 [@jif-oai](https://github.com/jif-oai)  
  - [#57448](https://github.com/openai/codex/pull/57448)  在 Guardian 审查历史记录中保留原生多智能体调用 [@jif-oai](https://github.com/jif-oai)  
  - [#57451](https://github.com/openai/codex/pull/57451)  将会改变状态的多智能体调用交由 Guardian 审查 [@jif-oai](https://github.com/jif-oai)  
  - [#57452](https://github.com/openai/codex/pull/57452)  区分策略限制容量导致的失败与服务器过载 [@toml-openai](https://github.com/toml-openai)  
  - [#57455](https://github.com/openai/codex/pull/57455)  统一由 Guardian 对多智能体工具调用进行分类 [@jif-oai](https://github.com/jif-oai)  
  - [#57458](https://github.com/openai/codex/pull/57458)  将 Guardian 的 Token 用量计算移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57462](https://github.com/openai/codex/pull/57462)  始终将代码模式的工具描述放在命名空间描述之前 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57468](https://github.com/openai/codex/pull/57468)  修复原生历史记录测试中用于模拟 Guardian 交接的对象 [@jif-oai](https://github.com/jif-oai)  
  - [#57474](https://github.com/openai/codex/pull/57474)  测试加密的原生调用历史记录在多次 Guardian 审查中的行为 [@jif-oai](https://github.com/jif-oai)  
  - [#57476](https://github.com/openai/codex/pull/57476)  将 Guardian 会话辅助函数移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57478](https://github.com/openai/codex/pull/57478)  将 Guardian 审批请求类型移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57483](https://github.com/openai/codex/pull/57483)  迁移选定线程时跳过索引中无关的运行记录 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57488](https://github.com/openai/codex/pull/57488)  将 Guardian 提示词组装逻辑移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57493](https://github.com/openai/codex/pull/57493)  将 Guardian 操作的 JSON 格式化逻辑移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57494](https://github.com/openai/codex/pull/57494)  集中处理同步 Guardian 上下文的准备工作 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57500](https://github.com/openai/codex/pull/57500)  新增可从技能目录中省略描述的选项 [@adaley-openai](https://github.com/adaley-openai)  
  - [#57501](https://github.com/openai/codex/pull/57501)  在 TUI 数学公式中渲染经过转义的百分号 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57502](https://github.com/openai/codex/pull/57502)  恢复已剪切的文本时保留本地图片附件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57503](https://github.com/openai/codex/pull/57503)  修复 macOS 独立发行版的清理逻辑 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57504](https://github.com/openai/codex/pull/57504)  在启用 X11 转发的 WSL SSH 会话中使用原生剪贴板 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57506](https://github.com/openai/codex/pull/57506)  将 Guardian 请求映射移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57507](https://github.com/openai/codex/pull/57507)  在 `ReviewAction` 内部按 Guardian 的约定解析命令路径 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57508](https://github.com/openai/codex/pull/57508)  为 UI 插件进程添加有资源限制的 V8 运行时 [@joesavona](https://github.com/joesavona)  
  - [#57509](https://github.com/openai/codex/pull/57509)  将 Guardian 计划操作的组装逻辑提取到审查器 crate 中 [@jif-oai](https://github.com/jif-oai)  
  - [#57512](https://github.com/openai/codex/pull/57512)  在 Unix 上显式释放守护进程 PID 预留探测所用的锁 [@jif-oai](https://github.com/jif-oai)  
  - [#57513](https://github.com/openai/codex/pull/57513)  使用 `execve` 将 npm 包装进程替换为原生可执行程序 [@bolinfest](https://github.com/bolinfest)  
  - [#57514](https://github.com/openai/codex/pull/57514)  为 app-server 添加实验性的 ChatGPT 工作空间切换功能 [@dhruvgupta-oai](https://github.com/dhruvgupta-oai)  
  - [#57515](https://github.com/openai/codex/pull/57515)  仅对符号链接执行 MXC 卷扩展探测 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#57516](https://github.com/openai/codex/pull/57516)  在状态行中添加配置档案和提供方条目 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57519](https://github.com/openai/codex/pull/57519)  将同步 Guardian 心跳压缩推迟到准备阶段 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57522](https://github.com/openai/codex/pull/57522)  为 Guardian 审查器池添加隔离审查功能 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57533](https://github.com/openai/codex/pull/57533)  在 Unix 上显式释放空 PID 探测锁 [@jif-oai](https://github.com/jif-oai)  
  - [#57538](https://github.com/openai/codex/pull/57538)  在 Responses 消息中保留宿主分配的用户输入 ID [@zbrunson-openai](https://github.com/zbrunson-openai)  
  - [#57542](https://github.com/openai/codex/pull/57542)  为独立网页搜索添加按模型启用的文献搜索功能 [@rhan-oai](https://github.com/rhan-oai)  
  - [#57552](https://github.com/openai/codex/pull/57552)  对外提供并持久保存图像生成 ID [@jimxie-oai](https://github.com/jimxie-oai)  
  - [#57553](https://github.com/openai/codex/pull/57553)  允许在模型执行步骤之间替换动态工具 [@sdcoffey](https://github.com/sdcoffey)  
  - [#57554](https://github.com/openai/codex/pull/57554)  终端颜色不可用时，继续用底纹标识已提交的提示词 [@bc-openai](https://github.com/bc-openai)  
  - [#57563](https://github.com/openai/codex/pull/57563)  避免在 HTTP 响应流中保留不需要的输出条目 [@btraut-openai](https://github.com/btraut-openai)  
  - [#57564](https://github.com/openai/codex/pull/57564)  在 Vim 寄存器中保留消息输入框中的富内容 [@bc-openai](https://github.com/bc-openai)  
  - [#57567](https://github.com/openai/codex/pull/57567)  允许覆盖内置 OpenAI 提供方的目录 URL [@jamy-OAI](https://github.com/jamy-OAI)  
  - [#57568](https://github.com/openai/codex/pull/57568)  支持单独配置记忆整合的服务层级 [@mandal-OAI](https://github.com/mandal-OAI)  
  - [#57569](https://github.com/openai/codex/pull/57569)  在出现背压时保留进程输出和控制回复 [@ztanner-oai](https://github.com/ztanner-oai)  
  - [#57572](https://github.com/openai/codex/pull/57572)  支持没有共享快照的应用工具目录 [@bkotsopoulos](https://github.com/bkotsopoulos)  
  - [#57573](https://github.com/openai/codex/pull/57573)  支持在不访问文件系统的情况下对截获的补丁命令进行分类 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57575](https://github.com/openai/codex/pull/57575)  重构 HTTP 客户端创建和请求执行逻辑 [@bz-openai](https://github.com/bz-openai)  
  - [#57581](https://github.com/openai/codex/pull/57581)  允许通过模型目录自定义审批指令的标题 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57584](https://github.com/openai/codex/pull/57584)  按 Token 截断时保留输出边界 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57585](https://github.com/openai/codex/pull/57585)  替换模型请求中不可用的图片引用 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#57586](https://github.com/openai/codex/pull/57586)  添加由宿主预留的 V2 子智能体创建 API [@rhan-oai](https://github.com/rhan-oai)  
  - [#57589](https://github.com/openai/codex/pull/57589)  添加独立的 `codex-exec-server` 可执行文件 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57590](https://github.com/openai/codex/pull/57590)  在 CLI 和 app-server 软件包中提供 `codex-exec-server` [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57593](https://github.com/openai/codex/pull/57593)  移除本地预发布环境中为空的路由文件 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57597](https://github.com/openai/codex/pull/57597)  保留 WebSocket 探测证据，并对诊断详情进行脱敏 [@dob-oai](https://github.com/dob-oai)  
  - [#57598](https://github.com/openai/codex/pull/57598)  缓存远程技能发现的空结果，并监听文件系统变更 [@adams-oai](https://github.com/adams-oai)  
  - [#57599](https://github.com/openai/codex/pull/57599)  支持为已保存的命令前缀通知使用目录中指定的标题 [@goodman-oai](https://github.com/goodman-oai)  
  - [#57606](https://github.com/openai/codex/pull/57606)  新增 `codex doctor --network-only`，用于专项网络诊断 [@dob-oai](https://github.com/dob-oai)  
  - [#57607](https://github.com/openai/codex/pull/57607)  与模型提供方和模型目录共享运行时身份验证 [@cooper-oai](https://github.com/cooper-oai)  
  - [#57612](https://github.com/openai/codex/pull/57612)  在旧版 VTE 后端上禁用终端状态控制序列 [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57615](https://github.com/openai/codex/pull/57615)  重新加载子智能体时保留运行轨迹 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#57618](https://github.com/openai/codex/pull/57618)  建立流之后释放采样提示词 [@btraut-openai](https://github.com/btraut-openai)  
  - [#57626](https://github.com/openai/codex/pull/57626)  为显式配置的 OpenAI 提供方显示 Bedrock 设置 [@alexsong-oai](https://github.com/alexsong-oai)  
  - [#57628](https://github.com/openai/codex/pull/57628)  停止在发行产物中提供 `codex-exec-server` [@fcoury-oai](https://github.com/fcoury-oai)  
  - [#57635](https://github.com/openai/codex/pull/57635)  取消归档线程时恢复其下创建的后代线程 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57638](https://github.com/openai/codex/pull/57638)  为 app-server 协议添加 OpenTelemetry 要求类型 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI)  
  - [#57644](https://github.com/openai/codex/pull/57644)  生成与 Bazel 构建的 V8 归档库匹配的 Rust 绑定 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57649](https://github.com/openai/codex/pull/57649)  支持托管的 OpenTelemetry 配置要求 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#57654](https://github.com/openai/codex/pull/57654)  在 app-server 配置响应中对 OTEL 导出器请求头进行脱敏 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI)  
  - [#57657](https://github.com/openai/codex/pull/57657)  修复切换账号后追踪导出器的激活问题 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI)  
  - [#57658](https://github.com/openai/codex/pull/57658)  支持托管的 OpenTelemetry 元数据和 PEM 格式的客户端身份凭据 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#57667](https://github.com/openai/codex/pull/57667)  从 `review/start` 中移除分离式交付机制 [@yansenzhou-oai](https://github.com/yansenzhou-oai)  
  - [#57692](https://github.com/openai/codex/pull/57692)  在追踪测试中等待轮次性能数据就绪后再断言采样次数 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57697](https://github.com/openai/codex/pull/57697)  将 Guardian 审查状态移入审查器扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#57698](https://github.com/openai/codex/pull/57698)  将 Guardian 上下文策略和提示词移入审查器扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#57702](https://github.com/openai/codex/pull/57702)  将 Guardian 审查证据移入审查器扩展 [@jif-oai](https://github.com/jif-oai)  
  - [#57710](https://github.com/openai/codex/pull/57710)  为 Guardian 审查保留父级路由亲和性 [@jif-oai](https://github.com/jif-oai)  
  - [#57720](https://github.com/openai/codex/pull/57720)  将 `ReviewAction` 移入 Guardian 审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57723](https://github.com/openai/codex/pull/57723)  对按需运行的 Bazel 模式生成器禁用优化 [@jif-oai](https://github.com/jif-oai)  
  - [#57729](https://github.com/openai/codex/pull/57729)  从 Guardian 测试中移除 `free_guardian` 配置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57741](https://github.com/openai/codex/pull/57741)  将仅用于测试的 Rust 源文件与 Bazel 库和可执行文件的构建输入分开 [@jif-oai](https://github.com/jif-oai)  
  - [#57742](https://github.com/openai/codex/pull/57742)  避免因运行时测试夹具变更而重新编译 Bazel 集成测试 [@jif-oai](https://github.com/jif-oai)  
  - [#57743](https://github.com/openai/codex/pull/57743)  将 Guardian 的 MCP 引导式提取辅助函数移入审查器 crate [@jif-oai](https://github.com/jif-oai)  
  - [#57757](https://github.com/openai/codex/pull/57757)  在响应流中提供 Guardian 评估结果 [@jif-oai](https://github.com/jif-oai)  
  - [#57758](https://github.com/openai/codex/pull/57758)  在 Guardian 对 stdin 的审查中包含终端启动命令 [@jif-oai](https://github.com/jif-oai)  
  - [#57770](https://github.com/openai/codex/pull/57770)  选择 Guardian 审查器时遵循模型目录的来源设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57774](https://github.com/openai/codex/pull/57774)  检测粘贴的图片路径时跳过非常规文件 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57782](https://github.com/openai/codex/pull/57782)  仅允许在会话接入阶段替换代码模式宿主 [@aakash-oai](https://github.com/aakash-oai)  
  - [#57783](https://github.com/openai/codex/pull/57783)  从 MXC 默认读取范围中排除无关的网络共享位置 [@iceweasel-oai](https://github.com/iceweasel-oai)  
  - [#57787](https://github.com/openai/codex/pull/57787)  修复 app-server 线程监听器启动和关闭时的竞态问题 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57788](https://github.com/openai/codex/pull/57788)  在线程关闭后释放 app-server 线程运行时 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#57789](https://github.com/openai/codex/pull/57789)  找不到 Guardian 默认审查器时，刷新一次模型目录 [@jif-oai](https://github.com/jif-oai)  
  - [#57790](https://github.com/openai/codex/pull/57790)  集中处理同步 Guardian 提示词的准备工作 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI)  
  - [#57796](https://github.com/openai/codex/pull/57796)  延长读取 GitHub 发行版时的重试时间，并为重试间隔加入随机抖动 [@imac-oai](https://github.com/imac-oai)  
  - [#57800](https://github.com/openai/codex/pull/57800)  从分页历史记录中回填命令执行完成条目 [@btraut-openai](https://github.com/btraut-openai)  
  - [#57817](https://github.com/openai/codex/pull/57817)  支持在保持会话运行的情况下分离实时旁路观察器 [@jiahao-oai](https://github.com/jiahao-oai)  
  - [#57818](https://github.com/openai/codex/pull/57818)  减少配置处理中不必要的操作 [@bc-openai](https://github.com/bc-openai)  
  - [#57819](https://github.com/openai/codex/pull/57819)  最多可同时加载 8 个插件 [@bc-openai](https://github.com/bc-openai)  
  - [#57820](https://github.com/openai/codex/pull/57820)  改进 TUI 重新连接后的恢复逻辑和离线退出处理 [@etraut-openai](https://github.com/etraut-openai)  
  - [#57824](https://github.com/openai/codex/pull/57824)  在上传的诊断数据中包含直接附加的线程 [@btraut-openai](https://github.com/btraut-openai)  
  - [#57825](https://github.com/openai/codex/pull/57825)  更新 CI 设置，改用 `meta/install-dotslash` [@seanh-oai](https://github.com/seanh-oai)  
  - [#57832](https://github.com/openai/codex/pull/57832)  在 Bazel 中默认从源码构建 V8 [@seanh-oai](https://github.com/seanh-oai)  
  - [#57834](https://github.com/openai/codex/pull/57834)  为已准备好的操作添加隔离的 Guardian 评估 [@swastik-oai](https://github.com/swastik-oai)  
  - [#57835](https://github.com/openai/codex/pull/57835)  将图片可用性检查的并发数限制为 8 [@kchainani-oai](https://github.com/kchainani-oai)  
  - [#57836](https://github.com/openai/codex/pull/57836)  在代码模式中声明图像生成结果类型 [@alicec-oai](https://github.com/alicec-oai)  
  - [#57837](https://github.com/openai/codex/pull/57837)  在发行包中提供独立执行器 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#57839](https://github.com/openai/codex/pull/57839)  恢复或派生线程时保留推理 Token 的用量记录 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#57840](https://github.com/openai/codex/pull/57840)  在恢复线程和接收输入前验证线程提供方 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#57841](https://github.com/openai/codex/pull/57841)  为代码模式宿主添加可选的进程指标采样 [@aakash-oai](https://github.com/aakash-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.166.0)  

-    2026-10-27  

<a name="section-175"></a>

###   Codex App  26.1023   

<a name="性能改进和问题修复"></a>

<a name="section-176"></a>

### 性能改进和问题修复

  - 现在，如果您在 Codex 回复过程中发送消息调整其回复方向，聊天界面会将中断的回复保留在这条消息上方，并在消息下方显示调整后的回复。 
  - 现在，选择代码审查中发现的问题后，界面会跳转到对应的代码行，并在加载代码差异期间始终保持该行可见。 

-    2026-10-27  

<a name="section-177"></a>

###   ChatGPT iOS 版  1.2026.293   

<a name="新功能"></a>

<a name="section-178"></a>

### 新功能

  - 现在可以直接在回复中播放音频和视频。 
  - 在任务活动中轻点子智能体的名称，即可打开对应的对话。 

<a name="改进和错误修复"></a>

<a name="section-179"></a>

### 改进和错误修复

  - 重新打开任务或重启应用时，应用会自动恢复草稿中的附件和批注。 
  - 自动补全引用时，现已支持名称中含有空格的聊天和技能。插件中的技能名称也更易读。 
  - 使用同一模型时，规划模式会保留您选择的推理强度。 
  - 如果加载更早的活动记录超时，已加载的记录仍然可见，您可以重试。 
  - 队列加载失败时，现可轻点“重试”重新加载队列。 
  - 改进了对 Windows 文件链接和 Markdown 图像的支持。 
  - 修复了在 Linux 主机上创建工作树时出现的问题。 
  - 修复了使用队列中的消息引导任务或编辑配对码时应用崩溃的问题。还修复了在 iPad 上切换任务或调整任务窗口大小时应用卡住的问题。 

-    2026-10-27  

<a name="section-180"></a>

###   Codex CLI 0.165.0   

````
$ npm install -g @openai/codex@0.165.0
````

查看详情  

<a name="新功能"></a>

<a name="section-181"></a>

## 新功能

  - 新增内置 Google Cloud Vertex AI 提供商，可通过 `model_provider = "gcp"` 配置。（[#56265](https://github.com/openai/codex/pull/56265) ） 
  - 模型目录中新增了 GPT-6.1 Terra。（[#57337](https://github.com/openai/codex/pull/57337) ） 
  - 会话选择器现在支持按代码仓库筛选，智能体指挥中心也支持按目录分组，方便在多个关联工作树中查找和切换会话。（[#56308](https://github.com/openai/codex/pull/56308) ） 
  - App Server API 新增了对附加式线程派生的实验性支持。（[#56351](https://github.com/openai/codex/pull/56351) ） 
  - 对于支持调整推理强度的模型，默认允许在对话中更改推理强度。（[#56163](https://github.com/openai/codex/pull/56163) ） 
  - 新建配置档案默认启用 v2 版记忆功能，并支持将外部智能体的记忆导入其中。（[#56211](https://github.com/openai/codex/pull/56211) 、[#56414](https://github.com/openai/codex/pull/56414) ） 

<a name="问题修复"></a>

<a name="section-182"></a>

## 问题修复

  - 新建 TUI 会话时，如果没有显式指定审批审核器，现在会使用服务器的默认审批审核器。（[#56090](https://github.com/openai/codex/pull/56090) ） 
  - 即使执行设置无效，仍可编辑 TUI 偏好设置，更改也会立即生效。（[#56091](https://github.com/openai/codex/pull/56091) ） 
  - 本地用于等待响应的 Future 被丢弃时，现在会取消对应的远程 MCP 工具请求。（[#56132](https://github.com/openai/codex/pull/56132) ） 
  - 修复了排队中的智能体消息会在任务中断或切换到规划模式后重新启动任务的问题。（[#56330](https://github.com/openai/codex/pull/56330) ） 
  - 当提供商报告找不到模型时，现在会停止重试，并保留提供商返回的错误消息。（[#56445](https://github.com/openai/codex/pull/56445) ） 
  - 修复了市场 URL 验证中的漏洞。此前，Git 实际连接的主机可能与按允许的模式校验的主机不同。（[#56263](https://github.com/openai/codex/pull/56263) ） 

<a name="变更日志"></a>

<a name="section-183"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.164.0...rust-v0.165.0](https://github.com/openai/codex/compare/rust-v0.164.0...rust-v0.165.0) 

  - [#56081](https://github.com/openai/codex/pull/56081)  缓存解密后的 Codex 身份验证信息和托管密钥 [@celia-oai](https://github.com/celia-oai)  
  - [#56090](https://github.com/openai/codex/pull/56090)  启动新的 TUI 会话时使用服务器的默认审批审核器 [@etraut-openai](https://github.com/etraut-openai)  
  - [#56091](https://github.com/openai/codex/pull/56091)  执行设置无效时仍允许编辑 TUI 偏好设置 [@etraut-openai](https://github.com/etraut-openai)  
  - [#56097](https://github.com/openai/codex/pull/56097)  调整 TUI 启动流程，为接入多个后端会话做准备 [@bc-openai](https://github.com/bc-openai)  
  - [#56124](https://github.com/openai/codex/pull/56124)  将 Guardian 审核器事件转发给父级的原始事件订阅者 [@jif-oai](https://github.com/jif-oai)  
  - [#56127](https://github.com/openai/codex/pull/56127)  避免 EMA 身份验证状态检查因等待账户刷新而阻塞 [@jif-oai](https://github.com/jif-oai)  
  - [#56132](https://github.com/openai/codex/pull/56132)  响应 Future 被丢弃时取消 MCP 工具请求 [@rhan-oai](https://github.com/rhan-oai)  
  - [#56133](https://github.com/openai/codex/pull/56133)  最终答复为空时延后处理智能体邮件 [@eknight-oai](https://github.com/eknight-oai)  
  - [#56139](https://github.com/openai/codex/pull/56139)  修复 MCP 身份验证状态测试中的 IdP OAuth 配置 [@jif-oai](https://github.com/jif-oai)  
  - [#56153](https://github.com/openai/codex/pull/56153)  保留企业 MCP 身份验证错误中可安全披露的详细信息 [@jif-oai](https://github.com/jif-oai)  
  - [#56154](https://github.com/openai/codex/pull/56154)  先添加托管网络审核域名，再添加允许规则 [@olliem-oai](https://github.com/olliem-oai)  
  - [#56163](https://github.com/openai/codex/pull/56163)  默认允许覆盖推理强度设置 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56182](https://github.com/openai/codex/pull/56182)  为网络代理的 MITM 钩子添加 AWS SigV4 签名支持 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56210](https://github.com/openai/codex/pull/56210)  提高市场暂存区清理测试的稳定性 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56211](https://github.com/openai/codex/pull/56211)  新建记忆配置档案时默认使用 v2 [@jif-oai](https://github.com/jif-oai)  
  - [#56214](https://github.com/openai/codex/pull/56214)  移除 WSL DrvFS 检测中的 `u64` 类型转换 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56220](https://github.com/openai/codex/pull/56220)  在 Windows 沙盒清单测试中使用 cargo_bin [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56222](https://github.com/openai/codex/pull/56222)  将 Bazel CI 的设置步骤整合到 `prepare-bazel-ci` 中 [@anp-oai](https://github.com/anp-oai)  
  - [#56224](https://github.com/openai/codex/pull/56224)  分页加载会话恢复配置时复用当前模型上下文 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#56233](https://github.com/openai/codex/pull/56233)  让 Opus 编码器测试的时间戳与采样时间一致 [@goodman-oai](https://github.com/goodman-oai)  
  - [#56234](https://github.com/openai/codex/pull/56234)  仅在钩子接受输入后发送提示词遥测数据 [@abhinav-oai](https://github.com/abhinav-oai)  
  - [#56236](https://github.com/openai/codex/pull/56236)  调整代码模式的让出与恢复测试，使其在各阶段之间显式让出执行权 [@goodman-oai](https://github.com/goodman-oai)  
  - [#56246](https://github.com/openai/codex/pull/56246)  将 Bazel CI 设置操作中的 Bazelisk 升级至 1.30.0 [@anp-oai](https://github.com/anp-oai)  
  - [#56247](https://github.com/openai/codex/pull/56247)  将 Rust 单元测试集中到专用测试模块中 [@dkovalenko-oai](https://github.com/dkovalenko-oai)  
  - [#56248](https://github.com/openai/codex/pull/56248)  将 CI 和发布工作流中的 uv 升级至 0.13.5 [@anp-oai](https://github.com/anp-oai)  
  - [#56250](https://github.com/openai/codex/pull/56250)  恢复线程时避免重复创建设置检查点 [@owenlin0](https://github.com/owenlin0)  
  - [#56261](https://github.com/openai/codex/pull/56261)  隔离 V8 源码依赖项及其 C++ 运行时设置 [@seanh-oai](https://github.com/seanh-oai)  
  - [#56263](https://github.com/openai/codex/pull/56263)  拒绝用户信息部分含有反斜杠的 HTTP(S) 市场 URL [@willwang-openai](https://github.com/willwang-openai)  
  - [#56265](https://github.com/openai/codex/pull/56265)  新增内置 Google Cloud Vertex AI 提供商 [@celia-oai](https://github.com/celia-oai)  
  - [#56266](https://github.com/openai/codex/pull/56266)  应用运行时覆盖设置时保留 MCP 的禁用原因 [@mzeng-openai](https://github.com/mzeng-openai)  
  - [#56272](https://github.com/openai/codex/pull/56272)  将 Python SDK 用于生成模型的 datamodel-code-generator 升级至 0.64.0 [@anp-oai](https://github.com/anp-oai)  
  - [#56274](https://github.com/openai/codex/pull/56274)  在加载器生命周期测试中等待云端配置刷新操作取消完毕 [@goodman-oai](https://github.com/goodman-oai)  
  - [#56277](https://github.com/openai/codex/pull/56277)  在 AWS SigV4 签名中支持有大小上限的请求体 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56278](https://github.com/openai/codex/pull/56278)  为 MCP 调用添加对协商所得网络策略元数据的支持 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56280](https://github.com/openai/codex/pull/56280)  将对话记录中连续的提示词归入同一个背景区块 [@bc-openai](https://github.com/bc-openai)  
  - [#56284](https://github.com/openai/codex/pull/56284)  按线程发起方划分模型目录和缓存的作用域 [@kennyyi-oai](https://github.com/kennyyi-oai)  
  - [#56286](https://github.com/openai/codex/pull/56286)  将 `@modelcontextprotocol/sdk` 升级至 `1.32.0` [@anp-oai](https://github.com/anp-oai)  
  - [#56288](https://github.com/openai/codex/pull/56288)  将 Linux 构建产物的签名工具固定为 Cosign v3.1.4 [@anp-oai](https://github.com/anp-oai)  
  - [#56290](https://github.com/openai/codex/pull/56290)  使用 uv 锁定 Python 发布构建工具的版本 [@anp-oai](https://github.com/anp-oai)  
  - [#56292](https://github.com/openai/codex/pull/56292)  修复 MCP 取消操作测试，使其使用元数据回调 [@anp-oai](https://github.com/anp-oai)  
  - [#56293](https://github.com/openai/codex/pull/56293)  在 Vertex 测试中使用带固定令牌的身份验证测试夹具 [@anp-oai](https://github.com/anp-oai)  
  - [#56295](https://github.com/openai/codex/pull/56295)  将托管配置的加载与 ChatGPT 身份验证解耦 [@smurching-oai](https://github.com/smurching-oai)  
  - [#56297](https://github.com/openai/codex/pull/56297)  标记内置的模拟凭据，并加强冲突检查 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56301](https://github.com/openai/codex/pull/56301)  为 MITM SigV4 请求添加 TLS 转发测试 [@viyatb-oai](https://github.com/viyatb-oai)  
  - [#56302](https://github.com/openai/codex/pull/56302)  将钩子配置添加到环境附件中 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#56304](https://github.com/openai/codex/pull/56304)  支持仅在特定环境中生效的托管钩子 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#56308](https://github.com/openai/codex/pull/56308)  在 TUI 中区分目录作用域和代码仓库作用域 [@bc-openai](https://github.com/bc-openai)  
  - [#56309](https://github.com/openai/codex/pull/56309)  支持针对不同模型调整可写根目录的权限说明 [@goodman-oai](https://github.com/goodman-oai)  
  - [#56312](https://github.com/openai/codex/pull/56312)  在 rollout 跟踪记录中记录已接受的对话历史 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#56313](https://github.com/openai/codex/pull/56313)  将模型目录的覆盖设置应用于历史记录、笔记和上下文工具 [@rhan-oai](https://github.com/rhan-oai)  
  - [#56314](https://github.com/openai/codex/pull/56314)  为自定义配置服务器添加托管配置加载器 [@smurching-oai](https://github.com/smurching-oai)  
  - [#56330](https://github.com/openai/codex/pull/56330)  让智能体消息触发的唤醒操作遵循中断状态和规划模式设置 [@alishobeiri-oai](https://github.com/alishobeiri-oai)  
  - [#56342](https://github.com/openai/codex/pull/56342)  在不同请求快照之间匹配 rollout 跟踪记录中的图像内容 [@cassirer-openai](https://github.com/cassirer-openai)  
  - [#56343](https://github.com/openai/codex/pull/56343)  在环境钩子所属的执行器上运行钩子 [@andrewgu-oai](https://github.com/andrewgu-oai)  
  - [#56351](https://github.com/openai/codex/pull/56351)  新增实验性附加式线程派生功能 [@btraut-openai](https://github.com/btraut-openai)  
  - [#56364](https://github.com/openai/codex/pull/56364)  允许调用方设置采样时使用的线程来源 [@keyz](https://github.com/keyz)  
  - [#56371](https://github.com/openai/codex/pull/56371)  支持配置 Guardian 审核超时时间 [@vivi](https://github.com/vivi)  
  - [#56414](https://github.com/openai/codex/pull/56414)  从外部智能体导入记忆时支持 v2 版记忆功能 [@jif-oai](https://github.com/jif-oai)  
  - [#56439](https://github.com/openai/codex/pull/56439)  将 `ctutils` 从 0.4.2 升级至 0.4.5 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56445](https://github.com/openai/codex/pull/56445)  将提供商报告的“找不到模型”错误视为不可重试的失败 [@charliemarsh-oai](https://github.com/charliemarsh-oai)  
  - [#56453](https://github.com/openai/codex/pull/56453)  使 Realtime V2 后台智能体引导测试的结果可复现 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56454](https://github.com/openai/codex/pull/56454)  让沙盒挂载清理测试兼容文件描述符复用的情况 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56459](https://github.com/openai/codex/pull/56459)  添加 Guardian V3 功能配置 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56460](https://github.com/openai/codex/pull/56460)  为 Guardian v3 添加本地消息板辅助函数 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56461](https://github.com/openai/codex/pull/56461)  支持向消息板静默追加消息 [@felixxia-oai](https://github.com/felixxia-oai)  
  - [#56462](https://github.com/openai/codex/pull/56462)  避免记忆导入与记忆整合之间出现竞态条件 [@jif-oai](https://github.com/jif-oai)  
  - [#56465](https://github.com/openai/codex/pull/56465)  新增读取线程记忆摘要的实验性功能 [@jif-oai](https://github.com/jif-oai)  
  - [#57337](https://github.com/openai/codex/pull/57337)  [0.165.0-alpha.1.2] 将模型目录中对 GPT-6.1 Terra 的支持移植到此版本 [@shijie-oai](https://github.com/shijie-oai)  

[GitHub 上的完整发布信息](https://github.com/openai/codex/releases/tag/rust-v0.165.0)  

-    2026-10-26  

<a name="section-184"></a>

###   GPT-6.1 Terra 现已登陆工作模式和 Codex   

Plus、Pro、Business、Enterprise 和 Edu 套餐用户现可在 ChatGPT 工作模式和 Codex 中使用 GPT-6.1 Terra。这款面向专业工作的模型速度快、效率高，既能深入理解图像，也能精准操作计算机。

您可以让 Terra 分析图像和屏幕内容，再根据分析结果在浏览器、桌面和应用中执行操作。Terra 的文字也清晰直接，先给出结果，再用通俗的语言解释相关细节。

在 ChatGPT 桌面应用或网页版 ChatGPT 工作模式中，打开高级下的模型列表，选择 GPT-6.1 Terra。移动端的工作模式也支持 Terra。此模型无法在聊天模式中使用，也不支持将推理限定在阿联酋境内。Enterprise 用户能否使用此模型，取决于模型在其工作空间中的可用情况和管理员的设置。

有关模型的使用指南，请参阅[模型](models.md) 。有关工具设置和访问要求，请参阅[浏览器](browser.md) 和[计算机使用](computer-use.md) 。

-    2026-10-23  

<a name="section-185"></a>

###   Codex App  26.1021   

<a name="新功能"></a>

<a name="section-186"></a>

### 新功能

  - 10 月 23 日的补丁（`26.1021.31345`）新增了删除工作树前询问选项，位于设置 > Worktrees。关闭此选项后，手动删除工作树时即可跳过确认步骤。 

<a name="性能改进和错误修复"></a>

<a name="section-187"></a>

### 性能改进和错误修复

  - 现在，在更改面板中暂存文件类型变更时，无关的修改会保持未暂存状态。 
  - 10 月 23 日的补丁还恢复了应用内浏览器对企业浏览器策略的支持。 

-    2026-10-23  

<a name="section-188"></a>

###   Codex CLI 0.164.0   

````
$ npm install -g @openai/codex@0.164.0
````

查看详情  

<a name="新功能"></a>

---

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog.md) · [下一章 · 完整更新日志](changelog--part-3.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/changelog)
