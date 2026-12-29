# 完整更新日志（1/5）

[全书目录](../CATALOG.md) · [上一章 · TypeScript SDK](security/sdk.md) · [下一章 · 完整更新日志](changelog--part-2.md)

<details>
<summary>本章目录</summary>

- [2026年12月](#section-1)
- [新功能](#section-3)
- [错误修复](#section-4)
- [文档](#section-5)
- [维护工作](#section-6)
- [变更日志](#section-7)
- [问题修复](#section-9)
- [更新日志](#section-10)
- [维护更新](#section-12)
- [更改日志](#section-29)
- [维护](#section-32)
- [2026年11月](#section-35)

</details>

本页由 AI 翻译。如需了解最新、最准确的信息，请参阅[英文原文](changelog.md)。          

#  ChatGPT 与 Codex 更新日志 

ChatGPT 和 Codex 的最新更新

[ 全部更新 ](changelog.md)[ 常规 ](changelog.md)[ ChatGPT 桌面应用 ](changelog.md)[ Codex 移动版 ](changelog.md)[ Codex CLI ](changelog.md)    [ 2026年12月 ](changelog.md#month-2026-12)[ 2026年11月 ](changelog.md#month-2026-11)[ 2026年10月 ](changelog.md#month-2026-10)[ 2026年9月 ](changelog.md#month-2026-09)[ 2026年8月 ](changelog.md#month-2026-08)[ 2026年7月 ](changelog.md#month-2026-07)[ 2026年6月 ](changelog.md#month-2026-06)[ 2026年5月 ](changelog.md#month-2026-05)[ 2026年4月 ](changelog.md#month-2026-04)[ 2026年3月 ](changelog.md#month-2026-03)[ 2026年2月 ](changelog.md#month-2026-02)[ 2026年1月 ](changelog.md#month-2026-01)[ 2025年12月 ](changelog.md#month-2025-12)[ 2025年11月 ](changelog.md#month-2025-11)[ 2025年10月 ](changelog.md#month-2025-10)[ 2025年9月 ](changelog.md#month-2025-09)[ 2025年8月 ](changelog.md#month-2025-08)[ 2025年6月 ](changelog.md#month-2025-06)[ 2025年5月 ](changelog.md#month-2025-05)     

<a name="section-1"></a>

##  2026年12月 

<a name="section-2"></a>

###   Codex CLI 0.180.0   

````
$ npm install -g @openai/codex@0.180.0
````

查看详情  

<a name="section-3"></a>

## 新功能

  - 可在 `codex exec` 和 `codex review` 中使用 `--effort` 设置推理强度。本地运行时还支持 `--verbosity` 和 `--reasoning-summary`。（[#68370](https://github.com/openai/codex/pull/68370)、[#68374](https://github.com/openai/codex/pull/68374)、[#68378](https://github.com/openai/codex/pull/68378)） 
  - 可直接通过本地 `codex exec` 命令设置服务层级、指定审批审查者，以及控制网页搜索和记忆读取。（[#68914](https://github.com/openai/codex/pull/68914)、[#68935](https://github.com/openai/codex/pull/68935)、[#68944](https://github.com/openai/codex/pull/68944)、[#68947](https://github.com/openai/codex/pull/68947)） 
  - 符合条件的 `workspace-write` 会话现在默认对审批请求进行自动审查，同时仍遵循明确指定的审查者设置和托管策略。（[#68884](https://github.com/openai/codex/pull/68884)） 
  - Codex 可以持续跟踪长时间运行的 MCP 任务直至完成，并在 TUI 和 `codex exec` 中实时显示进度。（[#68372](https://github.com/openai/codex/pull/68372)、[#68972](https://github.com/openai/codex/pull/68972)） 
  - 在当前轮次运行期间，可启动新会话、按名称或 ID 恢复对话线程，或打开设置。（[#68939](https://github.com/openai/codex/pull/68939)） 
  - 在拆分视图中，可从任一聊天打开文件链接。本地文档和媒体文件会在相应的桌面应用中打开，源代码位置则仍显示在侧边栏中。（[#68566](https://github.com/openai/codex/pull/68566)、[#68986](https://github.com/openai/codex/pull/68986)、[#68987](https://github.com/openai/codex/pull/68987)） 

<a name="section-4"></a>

## 错误修复

  - 修复了对话历史记录仅部分加载时，`/export` 会遗漏消息且不发出提示的问题。（[#68976](https://github.com/openai/codex/pull/68976)） 
  - 重新打开已断开连接的云端对话线程时，现在会避免重新发送已确认的消息，并保留中断时的输入以供检查。（[#68767](https://github.com/openai/codex/pull/68767)） 
  - 现在，在轮次开始前自动压缩上下文时，会将即将传入的提示词文本计入上下文用量，从而减少上下文溢出的情况。（[#68618](https://github.com/openai/codex/pull/68618)） 
  - 修复了 Windows 上的外部编辑器中 Enter 和 Backspace 键无法正常工作的问题。（[#68642](https://github.com/openai/codex/pull/68642)） 
  - 修正了 Markdown 表格和包含行内十六进制颜色值的正文从右到左渲染时的问题。（[#68760](https://github.com/openai/codex/pull/68760)、[#68908](https://github.com/openai/codex/pull/68908)） 
  - 修复了 Linux 沙盒通过符号链接和绑定挂载访问文件时的权限执行问题，并防止并发运行的沙盒移除仍在使用的挂载点。（[#68890](https://github.com/openai/codex/pull/68890)、[#68907](https://github.com/openai/codex/pull/68907)） 

<a name="section-5"></a>

## 文档

  - 添加了配置示例，说明如何将共享的 OpenTelemetry 资源属性应用于日志、跟踪和指标。（[#68881](https://github.com/openai/codex/pull/68881)） 
  - 说明了 app-server 客户端如何接收长时间运行的 MCP 任务的进度更新。（[#68972](https://github.com/openai/codex/pull/68972)） 

<a name="section-6"></a>

## 维护工作

  - 复用 Git 工作副本的查找结果，并并发检查配置目录，从而降低查找项目配置的开销。（[#68969](https://github.com/openai/codex/pull/68969)、[#68970](https://github.com/openai/codex/pull/68970)） 
  - 默认启用 TUI 诊断日志轮转，并在诊断报告中附上近期会话日志。（[#68619](https://github.com/openai/codex/pull/68619)、[#68620](https://github.com/openai/codex/pull/68620)） 

<a name="section-7"></a>

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.179.0...rust-v0.180.0](https://github.com/openai/codex/compare/rust-v0.179.0...rust-v0.180.0)

  - [#68367](https://github.com/openai/codex/pull/68367) 将 JSON 等价性检查提取到 `codex-utils-json-equality` 中 [@shaqayeq-openai](https://github.com/shaqayeq-openai) 
  - [#68370](https://github.com/openai/codex/pull/68370) 为 `codex exec` 和 `codex review` 添加 `--effort` [@bc-openai](https://github.com/bc-openai) 
  - [#68372](https://github.com/openai/codex/pull/68372) 支持返回任务的 MCP 工具调用 [@callie-openai](https://github.com/callie-openai) 
  - [#68374](https://github.com/openai/codex/pull/68374) 为本地 `codex exec` 和 `codex review` 添加 `--verbosity` [@bc-openai](https://github.com/bc-openai) 
  - [#68378](https://github.com/openai/codex/pull/68378) 为本地 `exec` 和 `review` 添加 `--reasoning-summary` [@bc-openai](https://github.com/bc-openai) 
  - [#68384](https://github.com/openai/codex/pull/68384) 逐一审查被拦截的 CONNECT 隧道中的 HTTPS 请求 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68387](https://github.com/openai/codex/pull/68387) 模型元数据不完整时，遵循已保存的 Daybreak 偏好设置 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68391](https://github.com/openai/codex/pull/68391) 将图像细节预算和 Top Chats 测试拆分为具名测试用例 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#68392](https://github.com/openai/codex/pull/68392) 支持用户主动启用直接调用 MCP 工具时的混合输出 [@shaqayeq-openai](https://github.com/shaqayeq-openai) 
  - [#68393](https://github.com/openai/codex/pull/68393) 在分析数据发送失败或队列丢弃数据时发出结构化警告 [@anorth-oai](https://github.com/anorth-oai) 
  - [#68396](https://github.com/openai/codex/pull/68396) 按参考图像来源统计图像编辑调用次数 [@verma-oai](https://github.com/verma-oai) 
  - [#68399](https://github.com/openai/codex/pull/68399) 切换账户后，在执行目标的轮次中遵循已保存的 Daybreak 选项 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68404](https://github.com/openai/codex/pull/68404) 将主机权限与功能发布阶段分离 [@celia-oai](https://github.com/celia-oai) 
  - [#68422](https://github.com/openai/codex/pull/68422) 在托管设置和功能列表中执行主机功能策略 [@celia-oai](https://github.com/celia-oai) 
  - [#68425](https://github.com/openai/codex/pull/68425) 修复 `/cd` 和创建托管工作树时的后台终端检查问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68431](https://github.com/openai/codex/pull/68431) 在合并各层配置前执行主机功能策略 [@celia-oai](https://github.com/celia-oai) 
  - [#68436](https://github.com/openai/codex/pull/68436) 在 CLI 和进程内 App Server 中遵循功能策略 [@celia-oai](https://github.com/celia-oai) 
  - [#68439](https://github.com/openai/codex/pull/68439) 避免在更新 Windows 沙盒配置文件的 ACL 时发生共享冲突 [@zm-oai](https://github.com/zm-oai) 
  - [#68448](https://github.com/openai/codex/pull/68448) 仅在具有读取权限时允许列出 Windows 沙盒配置文件 [@zm-oai](https://github.com/zm-oai) 
  - [#68460](https://github.com/openai/codex/pull/68460) 允许 `config/read` 客户端选择不接收来源元数据 [@btraut-openai](https://github.com/btraut-openai) 
  - [#68467](https://github.com/openai/codex/pull/68467) 为 `experimentalFeature/list` 添加按名称筛选和返回精简响应的功能 [@btraut-openai](https://github.com/btraut-openai) 
  - [#68499](https://github.com/openai/codex/pull/68499) 将本地图像和音频的封装标记为来自执行框架 [@jif-oai](https://github.com/jif-oai) 
  - [#68501](https://github.com/openai/codex/pull/68501) 唤醒根智能体，以处理在生成最终回答期间延迟交付的托管端回复 [@jif-oai](https://github.com/jif-oai) 
  - [#68505](https://github.com/openai/codex/pull/68505) 在 nextest 下隔离运行 TUI 的 `startup_idle_escape` 测试 [@jif-oai](https://github.com/jif-oai) 
  - [#68507](https://github.com/openai/codex/pull/68507) 将 SQLx 升级到 0.9.1 并移除 Git 补丁 [@zm-oai](https://github.com/zm-oai) 
  - [#68510](https://github.com/openai/codex/pull/68510) 将本地图像和音频准备错误归因于执行框架 [@jif-oai](https://github.com/jif-oai) 
  - [#68515](https://github.com/openai/codex/pull/68515) 同时生成 Seatbelt 规则和路径绑定 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68521](https://github.com/openai/codex/pull/68521) 区分内置审查提示词和自定义指令 [@jif-oai](https://github.com/jif-oai) 
  - [#68553](https://github.com/openai/codex/pull/68553) 在分析最终解析出的配置时使用当前轮次的上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#68557](https://github.com/openai/codex/pull/68557) 在模型采样前释放本轮的初始输入 [@jif-oai](https://github.com/jif-oai) 
  - [#68559](https://github.com/openai/codex/pull/68559) 构建工具调用时借用响应项 [@jif-oai](https://github.com/jif-oai) 
  - [#68566](https://github.com/openai/codex/pull/68566) 在分屏 TUI 中支持从任一聊天打开文件预览 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68567](https://github.com/openai/codex/pull/68567) 在 Linux 上就地清除终端恢复令牌 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68585](https://github.com/openai/codex/pull/68585) 在图像生成过程中避免不必要地读取对话历史记录 [@jif-oai](https://github.com/jif-oai) 
  - [#68594](https://github.com/openai/codex/pull/68594) 跟踪采样步骤及其直接依赖项，以便回放推理过程 [@jif-oai](https://github.com/jif-oai) 
  - [#68595](https://github.com/openai/codex/pull/68595) 调整 Linux 沙盒启动流程，为屏蔽凭据文件做好准备 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68597](https://github.com/openai/codex/pull/68597) 防止统一执行机制过早复用进程 ID [@jif-oai](https://github.com/jif-oai) 
  - [#68616](https://github.com/openai/codex/pull/68616) 明确说明 Codex Recap 使用保存在此设备上的会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68618](https://github.com/openai/codex/pull/68618) 在轮次开始前自动压缩上下文时计入待处理的用户文本 [@jif-oai](https://github.com/jif-oai) 
  - [#68619](https://github.com/openai/codex/pull/68619) 默认在每次启动 TUI 时写入可轮转的诊断日志 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68620](https://github.com/openai/codex/pull/68620) 在诊断报告中附上近期 TUI 会话日志 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68621](https://github.com/openai/codex/pull/68621) 为嵌入式 App Server 添加可复用的 SQLite 存储 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68629](https://github.com/openai/codex/pull/68629) 由嵌入式 App Server 负责 SQLite 的启动和恢复 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68630](https://github.com/openai/codex/pull/68630) 从工具运行时中移除冗余的 `Sandboxable` 特征 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68635](https://github.com/openai/codex/pull/68635) 将 Daybreak 计划设置传递到恢复的对话线程 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68636](https://github.com/openai/codex/pull/68636) 在 `CONNECT` 之后，针对每个 MITM 请求重新检查主机策略 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68637](https://github.com/openai/codex/pull/68637) 将 `workload_grants` 视为一项完整的托管要求 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#68641](https://github.com/openai/codex/pull/68641) 对 OpenAI 目录中未列出的模型使用随附设置 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68642](https://github.com/openai/codex/pull/68642) 修复 Windows 外部编辑器中 Enter 和 Backspace 键的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68643](https://github.com/openai/codex/pull/68643) 将恢复会话选择器中的目录筛选条件限定在其所属的后端 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68646](https://github.com/openai/codex/pull/68646) 保留每条排队消息各自的 Daybreak 选项 [@eagle-oai](https://github.com/eagle-oai) 
  - [#68649](https://github.com/openai/codex/pull/68649) 预加载 Command Center 筛选后列表中的所有云任务 [@bc-openai](https://github.com/bc-openai) 
  - [#68650](https://github.com/openai/codex/pull/68650) 要求工作负载身份令牌交换的响应为 JSON 对象 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#68651](https://github.com/openai/codex/pull/68651) 当终端将 `•` 渲染为两列宽时，保留完整的 TUI 消息文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68654](https://github.com/openai/codex/pull/68654) 对未知的 ChatGPT 模型使用随附的默认设置 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68655](https://github.com/openai/codex/pull/68655) 将 `Esc Esc` 工具提示中的“输入”改为“按下” [@bc-openai](https://github.com/bc-openai) 
  - [#68656](https://github.com/openai/codex/pull/68656) 在随附客户端密钥的构建版本中默认启用 Statsig 功能开关 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68658](https://github.com/openai/codex/pull/68658) 将 `mxc-sdk` 从 1.1.0 升级到 1.2.0 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68659](https://github.com/openai/codex/pull/68659) 5 秒后在 TUI 钩子状态中显示已用时间 [@zm-oai](https://github.com/zm-oai) 
  - [#68662](https://github.com/openai/codex/pull/68662) 避免在派生的智能体中重复更新推理强度 [@rhan-oai](https://github.com/rhan-oai) 
  - [#68663](https://github.com/openai/codex/pull/68663) 解析提及时保留异步问题的原始文本 [@imac-oai](https://github.com/imac-oai) 
  - [#68664](https://github.com/openai/codex/pull/68664) 使用不同的退出代码报告 Windows MXC 启动失败的情况 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68665](https://github.com/openai/codex/pull/68665) 默认启用 `incremental_exec_tools` [@akira-oai](https://github.com/akira-oai) 
  - [#68666](https://github.com/openai/codex/pull/68666) 为工作负载身份授权添加一次性代理交换机制 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#68671](https://github.com/openai/codex/pull/68671) 为已注册环境中的文件添加 `env://` URI [@zm-oai](https://github.com/zm-oai) 
  - [#68674](https://github.com/openai/codex/pull/68674) 为运行记录中的图像添加支持去重的 SQLite 存储 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68676](https://github.com/openai/codex/pull/68676) 修复 macOS 上 TUI 侧边栏预览中的“Show in Finder”功能 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68677](https://github.com/openai/codex/pull/68677) 报告安全保存 Codex 凭据失败的位置和原因 [@celia-oai](https://github.com/celia-oai) 
  - [#68680](https://github.com/openai/codex/pull/68680) 在 Linux 沙盒配置文件中遵循凭据文件屏蔽设置 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68684](https://github.com/openai/codex/pull/68684) 在所报告对话线程的日志中记录运行缓慢或执行失败的钩子的耗时 [@zm-oai](https://github.com/zm-oai) 
  - [#68685](https://github.com/openai/codex/pull/68685) 支持按内容哈希存储分页加载的运行记录中的图像 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68687](https://github.com/openai/codex/pull/68687) 在 `PathUri` 中拼接路径时保留系统原生文件名 [@zm-oai](https://github.com/zm-oai) 
  - [#68690](https://github.com/openai/codex/pull/68690) 如果 CLI 支持 `--effort`，则在 TypeScript SDK 中优先使用该选项 [@bc-openai](https://github.com/bc-openai) 
  - [#68691](https://github.com/openai/codex/pull/68691) 为持续运行的 Guardian 影子审查添加邮箱接口 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68692](https://github.com/openai/codex/pull/68692) 在持续运行的多次影子审查之间共用一个 Guardian v3 线程 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68693](https://github.com/openai/codex/pull/68693) 为持续运行的 Guardian 审查者将订阅的消息加入队列 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68695](https://github.com/openai/codex/pull/68695) 支持持续运行 Guardian v3 影子审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68696](https://github.com/openai/codex/pull/68696) 为 `codex app-server` 添加 `--forced-login-method` [@bc-openai](https://github.com/bc-openai) 
  - [#68698](https://github.com/openai/codex/pull/68698) 在 TUI 中翻页时保持 Persistent 模式的目标计时器对齐 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68699](https://github.com/openai/codex/pull/68699) 支持在提交 CLI 错误报告时一并分享模型请求和响应 [@thorvald-oai](https://github.com/thorvald-oai) 
  - [#68701](https://github.com/openai/codex/pull/68701) 将 TUI 中部分显示的对话记录对齐到编辑器上方 [@bc-openai](https://github.com/bc-openai) 
  - [#68702](https://github.com/openai/codex/pull/68702) 在主机技能目录中隐藏冗余的 `skills.read` 句柄 [@adaley-openai](https://github.com/adaley-openai) 
  - [#68704](https://github.com/openai/codex/pull/68704) 允许用户主动为本地运行记录启用图像 Blob 存储 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68714](https://github.com/openai/codex/pull/68714) 为常规 GCP Responses 请求使用 `incremental_tools` [@akira-oai](https://github.com/akira-oai) 
  - [#68719](https://github.com/openai/codex/pull/68719) 将委派请求和自动化提示词与工具结果区分开来 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68727](https://github.com/openai/codex/pull/68727) 对增量工具窗口跳过顶层指令的渲染 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68728](https://github.com/openai/codex/pull/68728) 在同一轮次内缓存顶层工具声明和哈希值 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68734](https://github.com/openai/codex/pull/68734) 在整个 TUI 中统一 GPT 模型名称的显示格式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68748](https://github.com/openai/codex/pull/68748) 对包含超长词元的 TUI 命令跳过 Bash 语法高亮 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68750](https://github.com/openai/codex/pull/68750) 移除需要用户主动启用的 TUI 会话录制器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68751](https://github.com/openai/codex/pull/68751) 在 TUI 中关闭子智能体已完成登录的应用所对应的登录提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68753](https://github.com/openai/codex/pull/68753) 在代码模式的工具输入签名中显示数值上下限 [@bz-openai](https://github.com/bz-openai) 
  - [#68760](https://github.com/openai/codex/pull/68760) 在 TUI 中从右到左渲染包含行内十六进制颜色值的正文 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68763](https://github.com/openai/codex/pull/68763) 在 TUI 中按连接缓存云端技能 [@bc-openai](https://github.com/bc-openai) 
  - [#68767](https://github.com/openai/codex/pull/68767) 重新打开已断开连接的云端对话线程时，核对并同步排队的输入 [@bc-openai](https://github.com/bc-openai) 
  - [#68771](https://github.com/openai/codex/pull/68771) 保留旧版空白用户消息中的文本元素 [@btraut-openai](https://github.com/btraut-openai) 
  - [#68802](https://github.com/openai/codex/pull/68802) 重新选择执行器时，保持各个委派执行器的绑定相互独立 [@jif-oai](https://github.com/jif-oai) 
  - [#68805](https://github.com/openai/codex/pull/68805) 提取用于解析和验证注入的响应项的辅助函数 [@vivi](https://github.com/vivi) 
  - [#68810](https://github.com/openai/codex/pull/68810) 与 SQLite 工作线程共享 Guardian 影子测试的跟踪注册表 [@jif-oai](https://github.com/jif-oai) 
  - [#68815](https://github.com/openai/codex/pull/68815) 搜索对话线程时忽略用户的 ripgrep 设置 [@jif-oai](https://github.com/jif-oai) 
  - [#68816](https://github.com/openai/codex/pull/68816) 将为获取轮次元数据而对运行记录执行的限定范围扫描移至阻塞任务工作线程 [@jif-oai](https://github.com/jif-oai) 
  - [#68822](https://github.com/openai/codex/pull/68822) 在线性时间内筛选记忆搜索窗口 [@jif-oai](https://github.com/jif-oai) 
  - [#68825](https://github.com/openai/codex/pull/68825) 对成功执行的 exec-server 进程跳过沙盒拒绝访问检查 [@jif-oai](https://github.com/jif-oai) 
  - [#68826](https://github.com/openai/codex/pull/68826) 在单个阻塞任务中扫描消息历史记录的元数据 [@jif-oai](https://github.com/jif-oai) 
  - [#68845](https://github.com/openai/codex/pull/68845) 记录每条智能体消息对应的文件环境 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68854](https://github.com/openai/codex/pull/68854) 对每次工具调用，Guardian 仅针对发起调用时选用的模型进行评分 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68855](https://github.com/openai/codex/pull/68855) 审查 Node REPL 调用时使用发起调用的模型的设置 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68856](https://github.com/openai/codex/pull/68856) 允许在 Guardian 分类器指令不同时切换模型 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68858](https://github.com/openai/codex/pull/68858) 子智能体覆盖其工作空间设置时，保留继承的执行器 [@jif-oai](https://github.com/jif-oai) 
  - [#68872](https://github.com/openai/codex/pull/68872) 在对话线程预览和 TUI 中显示计划任务指令 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68880](https://github.com/openai/codex/pull/68880) 在轮次分析数据中记录细粒度审批设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68881](https://github.com/openai/codex/pull/68881) 支持在 Codex 配置中自定义 OTLP 资源属性 [@henzelmann-oai](https://github.com/henzelmann-oai) 
  - [#68884](https://github.com/openai/codex/pull/68884) 为符合条件的 workspace-write 会话默认启用自动审查 [@jif-oai](https://github.com/jif-oai) 
  - [#68886](https://github.com/openai/codex/pull/68886) 修复最后一条引导消息得到确认时 TUI 中断通知显示有误的问题 [@jif-oai](https://github.com/jif-oai) 
  - [#68887](https://github.com/openai/codex/pull/68887) 防止延迟到达的智能体消息在会话关闭期间唤醒会话 [@jif-oai](https://github.com/jif-oai) 
  - [#68890](https://github.com/openai/codex/pull/68890) 在并发运行期间保留共享的 Linux 沙盒挂载点 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68905](https://github.com/openai/codex/pull/68905) 在响应较慢的终端上保持 Codex Recap 字幕可见，并确保加载期间界面仍能响应 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68906](https://github.com/openai/codex/pull/68906) 回放 Bedrock Mantle 的过程说明时保留空注解 [@akira-oai](https://github.com/akira-oai) 
  - [#68907](https://github.com/openai/codex/pull/68907) 确保通过绑定挂载和符号链接别名访问时，Linux 沙盒的拒绝访问规则仍然生效 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68908](https://github.com/openai/codex/pull/68908) 在 TUI 中从右到左渲染 Markdown 表格 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68914](https://github.com/openai/codex/pull/68914) 为 `codex exec` 添加 `--service-tier`，用于新建的本地对话 [@bc-openai](https://github.com/bc-openai) 
  - [#68916](https://github.com/openai/codex/pull/68916) 在 TUI 中显示可关闭的网关组织公告 [@xli-oai](https://github.com/xli-oai) 
  - [#68921](https://github.com/openai/codex/pull/68921) 在 WebRTC 会话句柄中构建 `ApplyAnswer` 消息 [@jiahao-oai](https://github.com/jiahao-oai) 
  - [#68923](https://github.com/openai/codex/pull/68923) 将 MCP 小组件的资源读取请求路由到打开该小组件的账户 [@victor-openai](https://github.com/victor-openai) 
  - [#68926](https://github.com/openai/codex/pull/68926) 在报告凭据缺失前检查 macOS 生物识别验证状态 [@chatgpt-codex-connector](https://github.com/chatgpt-codex-connector)[bot] 
  - [#68927](https://github.com/openai/codex/pull/68927) 在 TUI 对话记录的每个分组中仅保留最新的工具调用标签 [@bc-openai](https://github.com/bc-openai) 
  - [#68931](https://github.com/openai/codex/pull/68931) 允许主机按对话线程阻止需要用户审查的应用操作 [@rhan-oai](https://github.com/rhan-oai) 
  - [#68932](https://github.com/openai/codex/pull/68932) 确保 Windows 音频端点时钟停滞时麦克风仍能正常采集音频 [@bc-openai](https://github.com/bc-openai) 
  - [#68933](https://github.com/openai/codex/pull/68933) 支持在交错输出的进程数据中屏蔽凭据 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68935](https://github.com/openai/codex/pull/68935) 为本地 `codex exec` 命令添加 `--approvals-reviewer` [@bc-openai](https://github.com/bc-openai) 
  - [#68939](https://github.com/openai/codex/pull/68939) 允许在 TUI 当前轮次运行期间切换会话和打开设置菜单 [@bc-openai](https://github.com/bc-openai) 
  - [#68943](https://github.com/openai/codex/pull/68943) 在按名称读取技能的目录中省略云端和执行器上的技能路径 [@adaley-openai](https://github.com/adaley-openai) 
  - [#68944](https://github.com/openai/codex/pull/68944) 为本地 `codex exec` 命令添加 `--web-search` [@bc-openai](https://github.com/bc-openai) 
  - [#68947](https://github.com/openai/codex/pull/68947) 允许每次调用 `codex exec` 时单独控制记忆读取 [@bc-openai](https://github.com/bc-openai) 
  - [#68950](https://github.com/openai/codex/pull/68950) 始终在 `/analytics` 中为个人用户账户显示套餐历史记录 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68953](https://github.com/openai/codex/pull/68953) 重构 TUI 和 App Server 中的实时通话建立流程 [@jiahao-oai](https://github.com/jiahao-oai) 
  - [#68959](https://github.com/openai/codex/pull/68959) 在轮次分析数据中记录用户明确选择停用 Windows MXC 的情况 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68960](https://github.com/openai/codex/pull/68960) 对已注册到 MDM 的网关，合并 MDM 和服务器提供的提供商允许列表 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#68961](https://github.com/openai/codex/pull/68961) 与提供 MCP 元数据的组件共享工具启动时的历史记录快照 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#68967](https://github.com/openai/codex/pull/68967) 在 Persistent 模式的轮次提醒中显示剩余的费用单位数 [@jif-oai](https://github.com/jif-oai) 
  - [#68969](https://github.com/openai/codex/pull/68969) 在判断项目是否可信时复用 Git 工作副本的查找结果 [@zm-oai](https://github.com/zm-oai) 
  - [#68970](https://github.com/openai/codex/pull/68970) 查找项目时并发检查是否存在 `.codex` 目录 [@zm-oai](https://github.com/zm-oai) 
  - [#68972](https://github.com/openai/codex/pull/68972) 实时显示以任务形式执行的 MCP 工具调用的进度 [@callie-openai](https://github.com/callie-openai) 
  - [#68974](https://github.com/openai/codex/pull/68974) 在打包后的执行器启动冒烟测试中禁用 Statsig 功能开关 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68975](https://github.com/openai/codex/pull/68975) 集中解析 Windows 沙盒的文件系统覆盖设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68976](https://github.com/openai/codex/pull/68976) 防止导出 TUI 对话记录时遗漏消息且不发出提示 [@bc-openai](https://github.com/bc-openai) 
  - [#68979](https://github.com/openai/codex/pull/68979) 将首次请求的推理强度用作新对话线程的基准 [@rhan-oai](https://github.com/rhan-oai) 
  - [#68980](https://github.com/openai/codex/pull/68980) 将原生 V2 工作进程的共享费用预算限定在根轮次内 [@jif-oai](https://github.com/jif-oai) 
  - [#68986](https://github.com/openai/codex/pull/68986) 让 Rex 以外的环境也支持 TUI 对话记录中的文件链接 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68987](https://github.com/openai/codex/pull/68987) 根据文件类型决定如何打开 TUI 对话记录中的本地文件链接 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68988](https://github.com/openai/codex/pull/68988) 在不接受 `--worktree` 的命令的帮助信息中隐藏该选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68989](https://github.com/openai/codex/pull/68989) 在 TUI 编辑器的 Vim 普通模式下显示不闪烁的块状光标 [@bc-openai](https://github.com/bc-openai) 
  - [#68992](https://github.com/openai/codex/pull/68992) 收到无效的 gRPC 状态时停用云端客户端连接 [@bc-openai](https://github.com/bc-openai) 
  - [#68993](https://github.com/openai/codex/pull/68993) 统一轮次输入的记录方式，并在工作进程中集中执行任务 [@jif-oai](https://github.com/jif-oai) 
  - [#68998](https://github.com/openai/codex/pull/68998) 允许 App Server 将生成的图像保存到工作空间 [@aramesh117-oai](https://github.com/aramesh117-oai) 
  - [#68999](https://github.com/openai/codex/pull/68999) 当 gRPC 状态格式有误时，重试云端读取和 `Attach` 的初始设置 [@bc-openai](https://github.com/bc-openai) 
  - [#69001](https://github.com/openai/codex/pull/69001) 对随附和托管的 `review-agent` 技能进行去重 [@willwang-openai](https://github.com/willwang-openai) 
  - [#69005](https://github.com/openai/codex/pull/69005) 让 TUI 中的 `/usage` 随当前使用的账户和提供商切换 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#69008](https://github.com/openai/codex/pull/69008) 在激活前一并暂存远程插件包及其回执 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#69012](https://github.com/openai/codex/pull/69012) 当 `fs/createUniqueDirectory` 在占用目录名称前失败时报告错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#69017](https://github.com/openai/codex/pull/69017) 根据每个步骤记录的配置决定是否启用历史记录备注 [@won-openai](https://github.com/won-openai) 
  - [#69018](https://github.com/openai/codex/pull/69018) 允许模型在代码模式下选择启用历史记录和备注工具 [@won-openai](https://github.com/won-openai) 
  - [#69025](https://github.com/openai/codex/pull/69025) 记录格式有误的云端 gRPC 状态，同时避免暴露原始值 [@bc-openai](https://github.com/bc-openai) 
  - [#69026](https://github.com/openai/codex/pull/69026) 重新连接时刷新已过期或被拒绝的执行器会合 URL [@richardopenai](https://github.com/richardopenai) 
  - [#69031](https://github.com/openai/codex/pull/69031) 为缓存的远程插件添加两阶段核对与同步机制 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#69032](https://github.com/openai/codex/pull/69032) 为托管的历史记录和备注提供 `harness_v1` 支持 [@jif-oai](https://github.com/jif-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.180.0) 

<a name="section-8"></a>

###   Codex CLI 0.179.0   

````
$ npm install -g @openai/codex@0.179.0
````

查看详情  

## 新功能

  - 先按 `Ctrl+X`，再按 `o`，即可隐藏两侧的边栏，专注于当前对话，同时保留草稿。([#68006](https://github.com/openai/codex/pull/68006)) 
  - 在选择模式下，可使用 Vim 风格的移动命令复制对话记录中的文本，按 `Enter` 打开链接。([#67780](https://github.com/openai/codex/pull/67780), [#67667](https://github.com/openai/codex/pull/67667)) 
  - 可在智能体概览中置顶云任务。共享分区不可用时，可仅在当前设备上置顶任务。([#68016](https://github.com/openai/codex/pull/68016), [#68029](https://github.com/openai/codex/pull/68029)) 
  - 在 macOS 和 Linux 上，可从 TUI 侧边栏打开文件，也可在桌面文件管理器中显示文件所在的位置。([#68082](https://github.com/openai/codex/pull/68082), [#68294](https://github.com/openai/codex/pull/68294)) 
  - 可单独展开对话记录分组中的各条命令。([#68270](https://github.com/openai/codex/pull/68270)) 
  - 使用 `/mcp login` 时，可自动补全 MCP 服务器名称。([#67641](https://github.com/openai/codex/pull/67641)) 

<a name="section-9"></a>

## 问题修复

  - 如果要在解除沙盒限制后重试原先在沙盒中运行的命令，必须另行获得批准。([#67933](https://github.com/openai/codex/pull/67933)) 
  - 通过符号链接访问目录时，仍会保留沙盒的只读限制。([#68036](https://github.com/openai/codex/pull/68036)) 
  - 如果 MCP 工具因暂时性 HTTP 错误而启动失败，后续轮次会恢复这些工具。([#67948](https://github.com/openai/codex/pull/67948)) 
  - 禁用 TUI 鼠标捕获后，仍可使用鼠标滚轮滚动。([#67596](https://github.com/openai/codex/pull/67596)) 
  - 修复了在 WSL 中无法粘贴剪贴板中仅有 PNG 格式的图片的问题。([#67665](https://github.com/openai/codex/pull/67665)) 
  - 修复了重新连接到云端会话后出现重复或不完整回复的问题。([#67796](https://github.com/openai/codex/pull/67796), [#68277](https://github.com/openai/codex/pull/68277)) 

## 文档

  - 更新了 `$openai-docs` 技能中的模型迁移和提示词编写指南，包括如何更新推理和快速模式设置。([#67984](https://github.com/openai/codex/pull/67984)) 

## 维护工作

  - 为 Linux ARM64 随附静态链接的 ripgrep 二进制文件，使文件搜索功能可在 Alpine Linux 上正常使用。([#68001](https://github.com/openai/codex/pull/68001)) 
  - 通过并行执行 Linux 辅助功能检查和其他启动操作，并避免重复的 Git 操作，降低启动开销。([#67550](https://github.com/openai/codex/pull/67550), [#67583](https://github.com/openai/codex/pull/67583), [#67700](https://github.com/openai/codex/pull/67700)) 
  - 在多个模型请求之间复用 HTTP 连接，降低建立连接的开销。([#68026](https://github.com/openai/codex/pull/68026), [#68027](https://github.com/openai/codex/pull/68027), [#68028](https://github.com/openai/codex/pull/68028)) 

<a name="section-10"></a>

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.178.0...rust-v0.179.0](https://github.com/openai/codex/compare/rust-v0.178.0...rust-v0.179.0)

  - [#67540](https://github.com/openai/codex/pull/67540) 在 TUI 会话初始化期间重试中断的模型刷新操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67550](https://github.com/openai/codex/pull/67550) 在启动 TUI 的同时查询 Linux 的减少动态效果设置 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#67583](https://github.com/openai/codex/pull/67583) 在运行记录头部复用会话的初始 Git 快照 [@chess-oai](https://github.com/chess-oai) 
  - [#67596](https://github.com/openai/codex/pull/67596) 禁用 TUI 鼠标捕获后仍可使用滚轮滚动 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67597](https://github.com/openai/codex/pull/67597) 修复 TUI 中 Markdown 标题的双向文本渲染问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67617](https://github.com/openai/codex/pull/67617) 支持在 TUI 中使用 Vim 移动命令浏览命令中心 [@bc-openai](https://github.com/bc-openai) 
  - [#67628](https://github.com/openai/codex/pull/67628) 收紧 TUI 变更的自动审批条件 [@bc-openai](https://github.com/bc-openai) 
  - [#67630](https://github.com/openai/codex/pull/67630) 重绘表情符号时，保持 TUI 侧边栏标题和大小调整参考线对齐 [@bc-openai](https://github.com/bc-openai) 
  - [#67635](https://github.com/openai/codex/pull/67635) 在 TUI 智能体概览中预加载当前可见的云端会话 [@bc-openai](https://github.com/bc-openai) 
  - [#67641](https://github.com/openai/codex/pull/67641) 在 TUI 中为 `/mcp login` 添加服务器名称补全功能 [@bc-openai](https://github.com/bc-openai) 
  - [#67646](https://github.com/openai/codex/pull/67646) 在云任务建立连接期间即可在 TUI 编辑器中打开任务 [@bc-openai](https://github.com/bc-openai) 
  - [#67661](https://github.com/openai/codex/pull/67661) 刷新工作空间路由时，仍可在 TUI 中选择模型 [@bc-openai](https://github.com/bc-openai) 
  - [#67665](https://github.com/openai/codex/pull/67665) 支持在 WSL 中粘贴剪贴板中仅有 PNG 格式的图片 [@bc-openai](https://github.com/bc-openai) 
  - [#67667](https://github.com/openai/codex/pull/67667) 在对话记录选择模式下按 `Enter` 即可打开链接 [@bc-openai](https://github.com/bc-openai) 
  - [#67680](https://github.com/openai/codex/pull/67680) 随报告分享云端会话历史记录前必须征得用户同意 [@bc-openai](https://github.com/bc-openai) 
  - [#67699](https://github.com/openai/codex/pull/67699) Windows 进入睡眠状态时，结束正在进行的 TUI 语音会话 [@bc-openai](https://github.com/bc-openai) 
  - [#67700](https://github.com/openai/codex/pull/67700) 跳过不必要的 Git 补充信息收集操作，并在 Windows 上隐藏 Git 控制台 [@chess-oai](https://github.com/chess-oai) 
  - [#67732](https://github.com/openai/codex/pull/67732) 处理 TUI 语音会话期间 Linux 系统进入睡眠状态的情况 [@bc-openai](https://github.com/bc-openai) 
  - [#67735](https://github.com/openai/codex/pull/67735) 对托管的 Guardian 审查使用实时模型目录 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#67743](https://github.com/openai/codex/pull/67743) 在云端 app-server 客户端中处理已有的实时语音通话 [@bc-openai](https://github.com/bc-openai) 
  - [#67745](https://github.com/openai/codex/pull/67745) 在 macOS 上检测 TUI 通话期间系统是否进入睡眠状态 [@bc-openai](https://github.com/bc-openai) 
  - [#67747](https://github.com/openai/codex/pull/67747) 保持云端语音通话与其所属后端和账户的绑定关系 [@bc-openai](https://github.com/bc-openai) 
  - [#67749](https://github.com/openai/codex/pull/67749) 使用 `Ctrl+C` 和 `/archive` 归档侧边聊天时显示相同的提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67780](https://github.com/openai/codex/pull/67780) 在 TUI 对话记录选择模式下添加 Vim 风格的复制移动命令 [@bc-openai](https://github.com/bc-openai) 
  - [#67791](https://github.com/openai/codex/pull/67791) 在 MXC 沙盒中跳过空驱动器和无法识别的卷 [@chess-oai](https://github.com/chess-oai) 
  - [#67795](https://github.com/openai/codex/pull/67795) 在 Windows 上将 SQLite 默认设为增量自动回收空间模式 [@chess-oai](https://github.com/chess-oai) 
  - [#67796](https://github.com/openai/codex/pull/67796) 重新连接到云端时，丢弃已被后续回复取代的不完整回复 [@bc-openai](https://github.com/bc-openai) 
  - [#67809](https://github.com/openai/codex/pull/67809) 命中工作空间路由缓存时，避免重新加载项目文件 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - [#67878](https://github.com/openai/codex/pull/67878) 在 TUI 斜杠命令菜单的 `/model` 旁显示所选模型 [@matthieucordier-oai](https://github.com/matthieucordier-oai) 
  - [#67891](https://github.com/openai/codex/pull/67891) 分开测试 `Ctrl+D` 的响应时间和 TUI 的关闭耗时 [@jif-oai](https://github.com/jif-oai) 
  - [#67898](https://github.com/openai/codex/pull/67898) 在 macOS 上使用托管网络策略时，为 Statsig 指标传输提供 TLS 1.3 支持 [@jif-oai](https://github.com/jif-oai) 
  - [#67900](https://github.com/openai/codex/pull/67900) 刷新失败后保留已安装应用的快照 [@jif-oai](https://github.com/jif-oai) 
  - [#67913](https://github.com/openai/codex/pull/67913) 在 macOS 上导出 Statsig 指标遇到 TLS 错误时，每个客户端仅发出一次警告 [@jif-oai](https://github.com/jif-oai) 
  - [#67916](https://github.com/openai/codex/pull/67916) 阐明 Guardian v3 如何审查智能体之间的协作 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#67933](https://github.com/openai/codex/pull/67933) 在沙盒外重试命令时必须重新获得批准 [@jif-oai](https://github.com/jif-oai) 
  - [#67936](https://github.com/openai/codex/pull/67936) 新增切换聊天后自动关闭命令中心的选项 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#67948](https://github.com/openai/codex/pull/67948) 如果 MCP 因暂时性 HTTP 错误而启动失败，在后续轮次重试 [@jif-oai](https://github.com/jif-oai) 
  - [#67955](https://github.com/openai/codex/pull/67955) 对选择启用此功能的模型延迟加载 MCP 资源工具 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#67960](https://github.com/openai/codex/pull/67960) 初始化实时客户端时显式传入提供商信息 [@jiahao-oai](https://github.com/jiahao-oai) 
  - [#67963](https://github.com/openai/codex/pull/67963) 在验证已有实时通话时增加本地历史记录检查 [@jiahao-oai](https://github.com/jiahao-oai) 
  - [#67964](https://github.com/openai/codex/pull/67964) 如果访问计划要求使用更强的登录验证方式，停止重试 [@igorrybalka-oai](https://github.com/igorrybalka-oai) 
  - [#67965](https://github.com/openai/codex/pull/67965) 辅助程序缺少目录元数据时，保留继承的访问计划 [@eagle-oai](https://github.com/eagle-oai) 
  - [#67966](https://github.com/openai/codex/pull/67966) 为主机提供的指令添加显式会话隔离机制 [@Aismit](https://github.com/Aismit) 
  - [#67973](https://github.com/openai/codex/pull/67973) 在 app-server 的 `thread/start` 中支持隔离的动态工具 [@Aismit](https://github.com/Aismit) 
  - [#67975](https://github.com/openai/codex/pull/67975) 在 TUI 中拒绝网络安全相关请求后，提供切换到 Daybreak Blue 模型的选项 [@eagle-oai](https://github.com/eagle-oai) 
  - [#67976](https://github.com/openai/codex/pull/67976) 在 Windows 上为网络代理的 TCP 连接使用系统 DNS 解析器 [@chess-oai](https://github.com/chess-oai) 
  - [#67977](https://github.com/openai/codex/pull/67977) 允许 `skills.list` 在不暴露本地路径的情况下发现主机技能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#67978](https://github.com/openai/codex/pull/67978) OAuth 存储发生变化时，复用未受影响的 MCP 状态目录 [@jif-oai](https://github.com/jif-oai) 
  - [#67979](https://github.com/openai/codex/pull/67979) 仅在 TUI 中有可用的已保存侧边聊天快捷键时才显示这些快捷键 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67980](https://github.com/openai/codex/pull/67980) 为直接启动 app-server 的方式添加 `--log-dir` 选项 [@bc-openai](https://github.com/bc-openai) 
  - [#67981](https://github.com/openai/codex/pull/67981) 禁用动画时跳过 TUI 状态计时器的重绘操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67983](https://github.com/openai/codex/pull/67983) 防止 TUI 侧边聊天继承 Persistent 模式的推理强度 [@jif-oai](https://github.com/jif-oai) 
  - [#67984](https://github.com/openai/codex/pull/67984) 更新 `$openai-docs` 中有关迁移到 GPT-6.3 Astra 的指南 [@kkahadze-oai](https://github.com/kkahadze-oai) 
  - [#67985](https://github.com/openai/codex/pull/67985) 支持在 TUI 中翻页查看较长的问题 [@imac-oai](https://github.com/imac-oai) 
  - [#67990](https://github.com/openai/codex/pull/67990) 默认启用 TUI 多后端支持，同时避免延长启动时间 [@bc-openai](https://github.com/bc-openai) 
  - [#67991](https://github.com/openai/codex/pull/67991) 根据上游 URL 区分共用同一 HTTP 代理的 MCP 服务器 [@zeno-oai](https://github.com/zeno-oai) 
  - [#67995](https://github.com/openai/codex/pull/67995) 在轮次摘要中保留委派任务和计划任务的提示词 [@btraut-openai](https://github.com/btraut-openai) 
  - [#67996](https://github.com/openai/codex/pull/67996) 在智能体中心的分区间导航时，光标会在分组开头和列表末尾停下 [@bc-openai](https://github.com/bc-openai) 
  - [#67998](https://github.com/openai/codex/pull/67998) 发布到 R2 时，如果 GitHub 资源因暂时性错误而下载失败，则重试下载 [@imac-oai](https://github.com/imac-oai) 
  - [#68000](https://github.com/openai/codex/pull/68000) 在空闲时预热云端插件时，为查找操作分配完整预算 [@jaychen-openai](https://github.com/jaychen-openai) 
  - [#68001](https://github.com/openai/codex/pull/68001) 为 Linux ARM64 随附静态链接的 ripgrep [@seanh-oai](https://github.com/seanh-oai) 
  - [#68003](https://github.com/openai/codex/pull/68003) 重命名会话和刷新目标时，持续显示 TUI 重试状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68004](https://github.com/openai/codex/pull/68004) 在支持 256 色的终端上，使 Markdown 回复中的行内代码清晰可辨 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68005](https://github.com/openai/codex/pull/68005) 如果查询 CloudKit 票据时连接断开，重试 macOS stapler 操作 [@imac-oai](https://github.com/imac-oai) 
  - [#68006](https://github.com/openai/codex/pull/68006) 在 TUI 中添加“仅显示对话”快捷键 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68009](https://github.com/openai/codex/pull/68009) 扫描运行记录时修复因中断而未完成的会话归档 [@chess-oai](https://github.com/chess-oai) 
  - [#68010](https://github.com/openai/codex/pull/68010) 持久保存智能体所创建聊天的已读状态 [@yiqian-oai](https://github.com/yiqian-oai) 
  - [#68011](https://github.com/openai/codex/pull/68011) Orca 重新获得焦点时刷新 TUI 调色板 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68012](https://github.com/openai/codex/pull/68012) 重复收到 `Ready` 报告时保留缓存的 MCP 输入 [@won-openai](https://github.com/won-openai) 
  - [#68014](https://github.com/openai/codex/pull/68014) 记录向 Apple 公证服务提交请求的耗时和 HTTP 状态 [@imac-oai](https://github.com/imac-oai) 
  - [#68015](https://github.com/openai/codex/pull/68015) 加载当前可见的云端会话时，保持 TUI 响应流畅 [@bc-openai](https://github.com/bc-openai) 
  - [#68016](https://github.com/openai/codex/pull/68016) 支持在 TUI 智能体概览中置顶云端会话 [@bc-openai](https://github.com/bc-openai) 
  - [#68017](https://github.com/openai/codex/pull/68017) 报告 Linux 沙盒启动路径和 bubblewrap 封闭操作的指标 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68020](https://github.com/openai/codex/pull/68020) 在 Windows TUI 中遵循宽度不确定字符的宽度设置 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68021](https://github.com/openai/codex/pull/68021) 在 TUI 键盘指南中按住修饰键即可预览快捷键 [@bc-openai](https://github.com/bc-openai) 
  - [#68023](https://github.com/openai/codex/pull/68023) 构建应用模式和代码模式的提示词时跳过不必要的操作 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68024](https://github.com/openai/codex/pull/68024) 保持远程插件缓存的串行写入，并限制回执读取量 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#68026](https://github.com/openai/codex/pull/68026) 在同一轮次内复用 Responses HTTP 连接池 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68027](https://github.com/openai/codex/pull/68027) 完成后读完分块传输的 SSE 响应体，以便复用连接 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68028](https://github.com/openai/codex/pull/68028) 在 macOS 上，当信任设置一致时复用直连的 HTTP 连接 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68029](https://github.com/openai/codex/pull/68029) 支持在 TUI 中仅在当前设备上置顶云任务 [@bc-openai](https://github.com/bc-openai) 
  - [#68030](https://github.com/openai/codex/pull/68030) 通过 `CodexThread` 提供实时历史记录的恢复状态 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#68032](https://github.com/openai/codex/pull/68032) 按模型配置是否延迟加载技能工具以及工具描述的长度 [@paris-oai](https://github.com/paris-oai) 
  - [#68036](https://github.com/openai/codex/pull/68036) 通过符号链接别名访问时仍保留沙盒限制 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68038](https://github.com/openai/codex/pull/68038) 为 MCP 发现指标添加会话协议标志和传输方式标签 [@tsarlandie-oai](https://github.com/tsarlandie-oai) 
  - [#68042](https://github.com/openai/codex/pull/68042) 分别报告远程插件归档文件的下载失败和验证失败 [@caseysilver-oai](https://github.com/caseysilver-oai) 
  - [#68043](https://github.com/openai/codex/pull/68043) 允许独立运行的网络代理通过 Unix 策略套接字查询策略 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68044](https://github.com/openai/codex/pull/68044) 在自动执行目标的轮次中使用当前会话的 Daybreak 设置 [@sayan-oai](https://github.com/sayan-oai) 
  - [#68048](https://github.com/openai/codex/pull/68048) 按模型控制是否延迟提供环境上下文 [@anp-oai](https://github.com/anp-oai) 
  - [#68050](https://github.com/openai/codex/pull/68050) 在 TUI 中添加带动画效果的 2026 年 Codex 回顾 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68053](https://github.com/openai/codex/pull/68053) 在 Responses API 客户端元数据中包含 `originator` [@marksteinbrick-oai](https://github.com/marksteinbrick-oai) 
  - [#68057](https://github.com/openai/codex/pull/68057) 在 iTerm2 和 Herdr 窗格中启用调色板实时变更通知 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68058](https://github.com/openai/codex/pull/68058) 从 Linux 沙盒中移除未使用的 Landlock 文件系统访问控制机制 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68060](https://github.com/openai/codex/pull/68060) 将隐藏的光标停放在底部审批栏上方，避免输入法触发滚动 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68066](https://github.com/openai/codex/pull/68066) 解析并验证托管要求中的工作空间公告 [@willwang-openai](https://github.com/willwang-openai) 
  - [#68070](https://github.com/openai/codex/pull/68070) 支持在进程监控程序的管理下启动 `codex-network-proxy` [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68071](https://github.com/openai/codex/pull/68071) 使用更少的子进程收集 Git 元数据 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#68072](https://github.com/openai/codex/pull/68072) 将 TUI 提示词中对本地插件的提及编码为链接 [@bc-openai](https://github.com/bc-openai) 
  - [#68079](https://github.com/openai/codex/pull/68079) 在命令执行分析数据中记录启动环境 [@anorth-oai](https://github.com/anorth-oai) 
  - [#68082](https://github.com/openai/codex/pull/68082) 支持从 macOS TUI 侧边栏打开本地文件并在访达中显示其位置 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68087](https://github.com/openai/codex/pull/68087) 在 Codex 模型目录中未找到匹配项时，仍可使用工具搜索 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#68091](https://github.com/openai/codex/pull/68091) 支持在 Mermaid 流程图节点样式中使用十六进制颜色值 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68094](https://github.com/openai/codex/pull/68094) 支持按环境对上下文文本中的凭据进行脱敏 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68097](https://github.com/openai/codex/pull/68097) 将 Linux 网络代理的生命周期与策略会话绑定 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68098](https://github.com/openai/codex/pull/68098) 跨轮次复用 MCP 工具目录，同时不保留活动绑定 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#68109](https://github.com/openai/codex/pull/68109) 在交付审查决定前将远程 Guardian 检查点加入队列 [@bromano-oai](https://github.com/bromano-oai) 
  - [#68111](https://github.com/openai/codex/pull/68111) 通过发送方的执行器读取子智能体的媒体附件 [@anp-oai](https://github.com/anp-oai) 
  - [#68119](https://github.com/openai/codex/pull/68119) 按 Esc 退出会话恢复选择器时保留 `--approve-for-me` [@etraut-openai](https://github.com/etraut-openai) 
  - [#68147](https://github.com/openai/codex/pull/68147) 按发现机制版本为执行器的技能目录指标添加标签 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#68162](https://github.com/openai/codex/pull/68162) 在 DA1 鼠标报告延迟到达的测试中，使用括号粘贴模式粘贴 `/quit` [@jif-oai](https://github.com/jif-oai) 
  - [#68167](https://github.com/openai/codex/pull/68167) 使用布尔值覆盖配置时保留嵌套的 `guardianv2` 设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68198](https://github.com/openai/codex/pull/68198) 将沙盒拒绝检测与诊断信息记录分开处理 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68222](https://github.com/openai/codex/pull/68222) 仅在缺少会话 ID 时才生成备用线程 ID [@jif-oai](https://github.com/jif-oai) 
  - [#68224](https://github.com/openai/codex/pull/68224) 对第 1 阶段的记忆输出排序时缓存线程 ID 字符串 [@jif-oai](https://github.com/jif-oai) 
  - [#68225](https://github.com/openai/codex/pull/68225) 直接根据沙盒拒绝操作和被拦截的请求记录违规情况 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68227](https://github.com/openai/codex/pull/68227) 将 Guardian v3 收件箱中的每条消息作为独立输入发送给审查器 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68229](https://github.com/openai/codex/pull/68229) 在分配输入预算时，同时考虑 Guardian 收件箱中的证据和待执行操作 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68232](https://github.com/openai/codex/pull/68232) 遵守 Guardian 审查输入限制，并统一显示一条内容省略提示 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#68237](https://github.com/openai/codex/pull/68237) 使用 `contains` 对 `host_executable` 路径去重 [@jif-oai](https://github.com/jif-oai) 
  - [#68238](https://github.com/openai/codex/pull/68238) 在实时交接的清理过程中避免重复扫描 ID [@jif-oai](https://github.com/jif-oai) 
  - [#68246](https://github.com/openai/codex/pull/68246) 让 Guardian v2 异步评分默认沿用同步评分的预算分配方式 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#68252](https://github.com/openai/codex/pull/68252) 统一各 Windows 沙盒后端中统一执行功能的启动时间基准 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#68258](https://github.com/openai/codex/pull/68258) 延长 TUI 生成分支摘要时的 `gh` 超时时间 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68262](https://github.com/openai/codex/pull/68262) 工具调用仅从步骤上下文中获取轮次状态 [@jif-oai](https://github.com/jif-oai) 
  - [#68266](https://github.com/openai/codex/pull/68266) TUI 复用守护进程时跳过已安装版本检查 [@bc-openai](https://github.com/bc-openai) 
  - [#68270](https://github.com/openai/codex/pull/68270) 支持单独展开 TUI 对话记录分组中的各条命令 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68274](https://github.com/openai/codex/pull/68274) 允许 `skills.read` 按确切名称解析未列出的技能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#68276](https://github.com/openai/codex/pull/68276) 允许在刷新特定轮次的 MCP 配置时推迟预热 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#68277](https://github.com/openai/codex/pull/68277) 如果历史记录落后于实时回复，TUI 会重试云端恢复操作 [@bc-openai](https://github.com/bc-openai) 
  - [#68281](https://github.com/openai/codex/pull/68281) 在子轮次启动期间开始发现云端插件 [@bromano-oai](https://github.com/bromano-oai) 
  - [#68283](https://github.com/openai/codex/pull/68283) 在通过继承派生的 V2 子线程中省略中断标记 [@rhan-oai](https://github.com/rhan-oai) 
  - [#68285](https://github.com/openai/codex/pull/68285) 在 TypeScript SDK 中继续将要恢复的线程 ID 作为位置参数传递 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#68286](https://github.com/openai/codex/pull/68286) 默认启用外部智能体记忆导入功能 [@aramaraju-oai](https://github.com/aramaraju-oai) 
  - [#68289](https://github.com/openai/codex/pull/68289) 首选设备登录时，跳过通过浏览器自动登录网关的步骤 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#68291](https://github.com/openai/codex/pull/68291) 为新建的 TUI 会话使用服务器确认的权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68292](https://github.com/openai/codex/pull/68292) 由 App Server 确定新 TUI 会话的权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68293](https://github.com/openai/codex/pull/68293) 在 Linux 沙盒挂载时保留非 UTF-8 路径 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68294](https://github.com/openai/codex/pull/68294) 在 Linux 桌面环境中启用侧边栏文件操作 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68297](https://github.com/openai/codex/pull/68297) 将本地压缩提示词标记为执行框架生成的内容 [@jif-oai](https://github.com/jif-oai) 
  - [#68303](https://github.com/openai/codex/pull/68303) 在已配置的 Vertex AI 目录中保留自定义模型 Slug [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#68306](https://github.com/openai/codex/pull/68306) 在运行时身份验证测试代理中按路径控制请求是否放行 [@won-openai](https://github.com/won-openai) 
  - [#68307](https://github.com/openai/codex/pull/68307) 避免为 WebSocket 请求重复序列化工具清单 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#68308](https://github.com/openai/codex/pull/68308) 同时导出 OTLP 指数直方图和固定分桶直方图 [@bromano-oai](https://github.com/bromano-oai) 
  - [#68311](https://github.com/openai/codex/pull/68311) 通过 `configRequirements/read` 提供托管的工作空间公告 [@willwang-openai](https://github.com/willwang-openai) 
  - [#68315](https://github.com/openai/codex/pull/68315) 从异步压缩后保留的末尾内容中排除推理内容 [@rka-oai](https://github.com/rka-oai) 
  - [#68319](https://github.com/openai/codex/pull/68319) 允许模型为异步压缩后保留的消息补充背景说明 [@rka-oai](https://github.com/rka-oai) 
  - [#68324](https://github.com/openai/codex/pull/68324) 在 TUI 当前可见的对话记录中添加原生 Rex 文件链接 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68325](https://github.com/openai/codex/pull/68325) 启动 TUI 时，请求在后台为较旧的本地守护进程检查更新 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68326](https://github.com/openai/codex/pull/68326) 在 Windows 上完成颜色检测后刷新 TUI 自动选择的主题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68327](https://github.com/openai/codex/pull/68327) 在 TUI 回放历史记录期间推迟检查内联可视化权限 [@bc-openai](https://github.com/bc-openai) 
  - [#68335](https://github.com/openai/codex/pull/68335) 使用 `rmcp` 3.14.0 处理过大或格式错误的 MCP 响应 [@callie-openai](https://github.com/callie-openai) 
  - [#68336](https://github.com/openai/codex/pull/68336) 将每次调用的主机数据传递给线程重新附加钩子 [@chiam-oai](https://github.com/chiam-oai) 
  - [#68337](https://github.com/openai/codex/pull/68337) 在 Windows 上的 TUI 侧边栏标签页中启用本地文本预览 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#68341](https://github.com/openai/codex/pull/68341) 支持自定义工作空间公告的标题和关闭按钮标签 [@willwang-openai](https://github.com/willwang-openai) 
  - [#68345](https://github.com/openai/codex/pull/68345) 使用 WFP 强制执行 Windows 离线沙盒的环回访问限制 [@chess-oai](https://github.com/chess-oai) 
  - [#68346](https://github.com/openai/codex/pull/68346) 在 MCP OAuth 回调中遵循环回 IP 地址和显式指定的端口设置 [@chess-oai](https://github.com/chess-oai) 
  - [#68347](https://github.com/openai/codex/pull/68347) 每次启动 TUI 时，仅对已弃用的 `-c` 覆盖设置发出一次警告 [@bc-openai](https://github.com/bc-openai) 
  - [#68348](https://github.com/openai/codex/pull/68348) 默认列出所有已启用来源的技能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#68354](https://github.com/openai/codex/pull/68354) 在分组显示的技能目录中隐藏多余的来源标签 [@adaley-openai](https://github.com/adaley-openai) 
  - [#68355](https://github.com/openai/codex/pull/68355) 在智能体命令中心后台归档任务 [@bc-openai](https://github.com/bc-openai) 
  - [#68356](https://github.com/openai/codex/pull/68356) 支持通过代理策略套接字对 HTTP 请求进行一次性审批 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#68357](https://github.com/openai/codex/pull/68357) 使用 `codex update` 更新托管的后台服务器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#68359](https://github.com/openai/codex/pull/68359) 将已准备好的图片元数据传递给附件存储系统 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#68365](https://github.com/openai/codex/pull/68365) 为新建的本地 `codex exec` 线程添加子智能体标志 [@bc-openai](https://github.com/bc-openai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.179.0) 

<a name="section-11"></a>

###   Codex CLI 0.178.0   

````
$ npm install -g @openai/codex@0.178.0
````

查看详情  

## 新功能

  - 对于符合条件且未配置模型的个人和企业账户，新聊天默认使用 GPT-6.3 Astra。选择 Try in this thread 即可切换模型，同时保留已保存的默认设置。([#67276](https://github.com/openai/codex/pull/67276), [#67370](https://github.com/openai/codex/pull/67370), [#67380](https://github.com/openai/codex/pull/67380)) 
  - 在支持此功能的聊天中，先单独运行 `/goal`，然后发送任务。使用 `/persistent` 开启或关闭 Persistent 模式，按 `Tab` 可引导当前轮次，即使该轮次处于休眠状态也能操作。([#67312](https://github.com/openai/codex/pull/67312), [#67313](https://github.com/openai/codex/pull/67313), [#67314](https://github.com/openai/codex/pull/67314), [#67315](https://github.com/openai/codex/pull/67315)) 
  - Windows 用户现在可以通过实验性的 `/agents` 集成功能打开云端聊天。在云端聊天中，输入 `$` 即可选择已上传的技能、ChatGPT 内置技能或已安装插件提供的技能。([#66826](https://github.com/openai/codex/pull/66826), [#66867](https://github.com/openai/codex/pull/66867), [#66941](https://github.com/openai/codex/pull/66941), [#67294](https://github.com/openai/codex/pull/67294)) 
  - 在本地聊天中，可通过 `/statusline` 选择自定义 MCP 页脚，无需启用实验性设置或重启 Codex。([#66774](https://github.com/openai/codex/pull/66774)) 
  - `/status` 会显示受支持的提供商和网关的每月支出。当支出分别达到限额的 70% 和 85% 时，Codex 会发出警告。([#66752](https://github.com/openai/codex/pull/66752), [#66772](https://github.com/openai/codex/pull/66772), [#66783](https://github.com/openai/codex/pull/66783)) 
  - `codex exec --json` 现在会报告此前遗漏的工具调用、钩子提示和子智能体活动。它还会为警告添加标记，方便脚本区分警告和错误。([#66906](https://github.com/openai/codex/pull/66906)) 

## 错误修复

  - 切换、恢复或派生聊天时，会保留各个聊天的权限和工作空间文件夹。如果重新连接后无法确认权限变更，Codex 会暂缓发送队列中的提示词。([#67507](https://github.com/openai/codex/pull/67507), [#67508](https://github.com/openai/codex/pull/67508), [#67511](https://github.com/openai/codex/pull/67511), [#67512](https://github.com/openai/codex/pull/67512), [#67519](https://github.com/openai/codex/pull/67519)) 
  - 除非显式覆盖，否则 `codex exec resume` 和 `codex exec fork` 会保留已保存的模型、提供商和推理强度设置。现在，这两个命令都会将通过管道传入的内容追加到显式指定的提示词末尾。([#66960](https://github.com/openai/codex/pull/66960), [#67523](https://github.com/openai/codex/pull/67523)) 
  - `codex exec` 会等待进行中目标的后续轮次完成，再返回最终答案。([#66928](https://github.com/openai/codex/pull/66928)) 
  - 重新连接到云端后，系统会恢复错过的回复，您仍可编辑草稿。如果无法确定消息是否已送达，Codex 会暂存消息，供您检查。([#67295](https://github.com/openai/codex/pull/67295), [#67361](https://github.com/openai/codex/pull/67361)) 
  - 当可写文件夹的范围重叠时，Linux 和 macOS 沙盒仍会将受保护的工作空间元数据设为只读。([#66733](https://github.com/openai/codex/pull/66733), [#67048](https://github.com/openai/codex/pull/67048), [#67096](https://github.com/openai/codex/pull/67096)) 
  - 在 Unix 上，Codex 现在会在关闭期间或启动失败后终止本地 MCP 服务器遗留的子进程。([#66779](https://github.com/openai/codex/pull/66779)) 

## 文档

  - 自定义状态栏指南介绍了如何检查 Codex 客户端支持哪些界面元素，以及如何兼容旧版客户端。([#66773](https://github.com/openai/codex/pull/66773)) 
  - app-server 参考文档介绍了如何在读取聊天历史记录时按需加载图像和工具输出。([#66785](https://github.com/openai/codex/pull/66785), [#67260](https://github.com/openai/codex/pull/67260)) 

<a name="section-12"></a>

## 维护更新

  - Linux x86-64 musl 构建版本现在可在不支持 AVX 或 BMI2 的旧款 CPU 上运行。([#66998](https://github.com/openai/codex/pull/66998)) 
  - exec 服务器现在默认允许每个连接最多并发处理 32 个请求。文件变更操作以及向各进程的标准输入写入数据的操作仍按顺序执行。([#66666](https://github.com/openai/codex/pull/66666), [#67159](https://github.com/openai/codex/pull/67159), [#67263](https://github.com/openai/codex/pull/67263)) 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.177.0...rust-v0.178.0](https://github.com/openai/codex/compare/rust-v0.177.0...rust-v0.178.0)

  - [#66606](https://github.com/openai/codex/pull/66606) 在托管轮次交接期间保留智能体消息 [@jif-oai](https://github.com/jif-oai) 
  - [#66608](https://github.com/openai/codex/pull/66608) 将 `aws-config` 升级到 1.8.13 [@andy-tang-oai](https://github.com/andy-tang-oai) 
  - [#66615](https://github.com/openai/codex/pull/66615) 支持安全取消 exec-server 的文件打开操作 [@anp-oai](https://github.com/anp-oai) 
  - [#66620](https://github.com/openai/codex/pull/66620) 让资源操作复用 MCP 工具调用事件的辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#66624](https://github.com/openai/codex/pull/66624) 明确 Guardian 检查点恢复的预期行为 [@jif-oai](https://github.com/jif-oai) 
  - [#66626](https://github.com/openai/codex/pull/66626) 同步处理网络审批及其对应的遥测结果 [@jif-oai](https://github.com/jif-oai) 
  - [#66630](https://github.com/openai/codex/pull/66630) 整合 `view_image` 的细节级别和分辨率测试 [@jif-oai](https://github.com/jif-oai) 
  - [#66631](https://github.com/openai/codex/pull/66631) 在对话线程的轮次元数据中提供生成的图像 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66635](https://github.com/openai/codex/pull/66635) 整合上下文中用户消息的旧版警告检测逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#66636](https://github.com/openai/codex/pull/66636) 集中处理对话历史记录中工具调用与输出的匹配 [@jif-oai](https://github.com/jif-oai) 
  - [#66637](https://github.com/openai/codex/pull/66637) 使用信号量串行处理会话中的网络审批 [@jif-oai](https://github.com/jif-oai) 
  - [#66638](https://github.com/openai/codex/pull/66638) 过滤工具调用元数据时避免不必要的克隆操作 [@jif-oai](https://github.com/jif-oai) 
  - [#66639](https://github.com/openai/codex/pull/66639) 一次性完成对不受支持的图像和音频的规范化处理 [@jif-oai](https://github.com/jif-oai) 
  - [#66640](https://github.com/openai/codex/pull/66640) 确保 TUI 提示词文本在带底色的背景上清晰可读 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#66644](https://github.com/openai/codex/pull/66644) 根据所选视图的后端路由 TUI 对话 [@bc-openai](https://github.com/bc-openai) 
  - [#66647](https://github.com/openai/codex/pull/66647) 测试网络审批读取操作是否会等待会话策略提交完成 [@jif-oai](https://github.com/jif-oai) 
  - [#66650](https://github.com/openai/codex/pull/66650) 添加 Guardian 探测结果的对比指标 [@jif-oai](https://github.com/jif-oai) 
  - [#66651](https://github.com/openai/codex/pull/66651) 提高安全缓冲重试确认快照的稳定性 [@jif-oai](https://github.com/jif-oai) 
  - [#66656](https://github.com/openai/codex/pull/66656) 在轮次元数据中汇总中间活动 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66664](https://github.com/openai/codex/pull/66664) 禁止 exec-server 将 FIFO 用作写入和复制操作的目标 [@jif-oai](https://github.com/jif-oai) 
  - [#66666](https://github.com/openai/codex/pull/66666) 在 exec-server 中保留文件系统变更操作的顺序 [@jif-oai](https://github.com/jif-oai) 
  - [#66668](https://github.com/openai/codex/pull/66668) 在统一执行机制中避免复制命令输出 [@jif-oai](https://github.com/jif-oai) 
  - [#66669](https://github.com/openai/codex/pull/66669) 让多智能体工具共用 JSON 输出处理逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#66672](https://github.com/openai/codex/pull/66672) 减少刷新轮次差异时的路径处理工作 [@jif-oai](https://github.com/jif-oai) 
  - [#66675](https://github.com/openai/codex/pull/66675) 在 Codex 升级过程中固定 Linux 沙盒辅助程序的版本 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#66676](https://github.com/openai/codex/pull/66676) 出错后继续清理过期的辅助程序目录 [@chess-oai](https://github.com/chess-oai) 
  - [#66678](https://github.com/openai/codex/pull/66678) 在对话线程的轮次元数据中提供子智能体活动信息 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66685](https://github.com/openai/codex/pull/66685) 让 Guardian 同步审查和异步评分共用弹性限额 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#66686](https://github.com/openai/codex/pull/66686) 忽略基准代码仓库中的 Git 替换引用 [@andy-tang-oai](https://github.com/andy-tang-oai) 
  - [#66689](https://github.com/openai/codex/pull/66689) 启动时恢复配置服务器被拒绝的 OAuth 授权 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#66691](https://github.com/openai/codex/pull/66691) 将未收集结果的代码模式单元格报告为不可用 [@euroelessar](https://github.com/euroelessar) 
  - [#66692](https://github.com/openai/codex/pull/66692) 将每个条目的网页搜索详情汇总到一条轮次元数据记录中 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66693](https://github.com/openai/codex/pull/66693) 冷启动恢复时执行基础 WebSocket 预热 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#66696](https://github.com/openai/codex/pull/66696) 将 macOS 发布版本的签名和验证流程提取为组合操作 [@tarunoai](https://github.com/tarunoai) 
  - [#66699](https://github.com/openai/codex/pull/66699) 在 TUI 树形布局中缓存固有高度的测量结果 [@joesavona](https://github.com/joesavona) 
  - [#66700](https://github.com/openai/codex/pull/66700) 移除采集 MCP 绑定信息时记录的 JSON 大小遥测数据 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#66701](https://github.com/openai/codex/pull/66701) 当对话线程无法使用 Search MCP 时，回退到原生网页搜索 [@willson-oai](https://github.com/willson-oai) 
  - [#66702](https://github.com/openai/codex/pull/66702) 允许通过本地应用网关使用 Search MCP [@willson-oai](https://github.com/willson-oai) 
  - [#66707](https://github.com/openai/codex/pull/66707) 更新 Windows CI 设置和文件系统回归测试 [@chess-oai](https://github.com/chess-oai) 
  - [#66710](https://github.com/openai/codex/pull/66710) 在 MCP 调用进行期间应用工具目录的更新 [@fahad-OAI](https://github.com/fahad-OAI) 
  - [#66713](https://github.com/openai/codex/pull/66713) 在 WinGet 派生代码仓库同步因暂时性故障失败时重试 [@imac-oai](https://github.com/imac-oai) 
  - [#66714](https://github.com/openai/codex/pull/66714) 首次提交后关闭 TUI 入门提示 [@imac-oai](https://github.com/imac-oai) 
  - [#66721](https://github.com/openai/codex/pull/66721) 支持将 Daybreak 与通过命令进行身份验证的模型提供商搭配使用 [@pash-openai](https://github.com/pash-openai) 
  - [#66723](https://github.com/openai/codex/pull/66723) 将 `command/exec` 对工作空间的写入范围限制在所选项目内 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#66724](https://github.com/openai/codex/pull/66724) 提取请求准备辅助函数，并添加预热测试控制选项 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#66725](https://github.com/openai/codex/pull/66725) 支持用户主动选择在钩子输入中包含工作空间根目录 [@Aismit](https://github.com/Aismit) 
  - [#66731](https://github.com/openai/codex/pull/66731) 客户端断开连接时取消一次性文件模糊搜索 [@chess-oai](https://github.com/chess-oai) 
  - [#66732](https://github.com/openai/codex/pull/66732) 将轮次 ID 和工具调用 ID 传递给时间提供程序 [@euroelessar](https://github.com/euroelessar) 
  - [#66733](https://github.com/openai/codex/pull/66733) 加强沙盒对工作空间元数据的写入保护 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#66734](https://github.com/openai/codex/pull/66734) 避免文件系统监视器的清理工作延迟 `SessionEnd` 钩子的执行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66735](https://github.com/openai/codex/pull/66735) 为网络代理添加仅供测试使用的凭据文件屏蔽工具 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#66736](https://github.com/openai/codex/pull/66736) 使用 VTE 0.76.0 通过 SSH 保留原生终端回滚历史记录 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#66737](https://github.com/openai/codex/pull/66737) 在原生云端会话中使用内置状态栏 [@joesavona](https://github.com/joesavona) 
  - [#66738](https://github.com/openai/codex/pull/66738) 让自定义 TUI 状态栏遵循 app-server 策略 [@joesavona](https://github.com/joesavona) 
  - [#66740](https://github.com/openai/codex/pull/66740) 在模型目录中为 Persistent 模式下的根轮次添加时间预算 [@rka-oai](https://github.com/rka-oai) 
  - [#66742](https://github.com/openai/codex/pull/66742) 首次同步清单后重新验证插件推荐 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#66743](https://github.com/openai/codex/pull/66743) 减少发现技能时的文件系统操作 [@chess-oai](https://github.com/chess-oai) 
  - [#66744](https://github.com/openai/codex/pull/66744) 为当前模型发现 Search MCP 工具 [@fahad-OAI](https://github.com/fahad-OAI) 
  - [#66749](https://github.com/openai/codex/pull/66749) 对允许写入根目录的配置强制执行沙盒模式许可名单 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#66750](https://github.com/openai/codex/pull/66750) 发现 HTTP MCP 服务时复用执行器的配置读取结果 [@won-openai](https://github.com/won-openai) 
  - [#66752](https://github.com/openai/codex/pull/66752) 在 TUI 中显示自定义提供商的每月支出 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#66753](https://github.com/openai/codex/pull/66753) 在所选环境中解析图像编辑路径 [@sayan-oai](https://github.com/sayan-oai) 
  - [#66758](https://github.com/openai/codex/pull/66758) 在 app-server 轮次元数据中提供文件编辑信息 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66761](https://github.com/openai/codex/pull/66761) 根据首条已保存的提示词为云端对话线程命名 [@bc-openai](https://github.com/bc-openai) 
  - [#66762](https://github.com/openai/codex/pull/66762) 支持在 Codex 终端之间交接实时语音会话 [@bc-openai](https://github.com/bc-openai) 
  - [#66763](https://github.com/openai/codex/pull/66763) 让输入区和编辑器共用解析后的 TUI 按键映射 [@bc-openai](https://github.com/bc-openai) 
  - [#66766](https://github.com/openai/codex/pull/66766) 对话线程的 cwd 完全匹配时跳过文件系统规范化处理 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#66770](https://github.com/openai/codex/pull/66770) 解析模型上下文时精简工具完成事件的载荷 [@owenlin0](https://github.com/owenlin0) 
  - [#66771](https://github.com/openai/codex/pull/66771) 将轮次关键路径上的引擎耗时计入采样阶段 [@akak-oai](https://github.com/akak-oai) 
  - [#66772](https://github.com/openai/codex/pull/66772) 在 TUI 中提醒用户每月支出即将达到提供商限额 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#66773](https://github.com/openai/codex/pull/66773) 为界面扩展程序的 TUI 渲染约定添加版本管理 [@joesavona](https://github.com/joesavona) 
  - [#66774](https://github.com/openai/codex/pull/66774) 默认启用自定义 MCP 状态栏提供程序 [@joesavona](https://github.com/joesavona) 
  - [#66775](https://github.com/openai/codex/pull/66775) 提高内嵌音频在上下文中的 Token 数估算精度 [@wei-openai](https://github.com/wei-openai) 
  - [#66779](https://github.com/openai/codex/pull/66779) 在 Unix 上清理本地 stdio MCP 服务器的后代进程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#66782](https://github.com/openai/codex/pull/66782) 使用 ChatGPT 移动端远程控制时跳过 MCP 启动通知 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#66783](https://github.com/openai/codex/pull/66783) 从托管网关读取用量和支出限额 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#66784](https://github.com/openai/codex/pull/66784) 设置 Windows 沙盒时遵循已配置的可读根目录设置 [@zm-oai](https://github.com/zm-oai) 
  - [#66785](https://github.com/openai/codex/pull/66785) 延迟加载 app-server 对话线程历史记录列表中的内嵌图像 [@prajna-oai](https://github.com/prajna-oai) 
  - [#66789](https://github.com/openai/codex/pull/66789) 在 TUI 中切换对话线程时保留子智能体和旁支聊天视图 [@bc-openai](https://github.com/bc-openai) 
  - [#66792](https://github.com/openai/codex/pull/66792) 在智能体概览中修改搜索条件时复用首批历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#66793](https://github.com/openai/codex/pull/66793) 修复 Windows 守护进程启动时发布 PID 文件的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66794](https://github.com/openai/codex/pull/66794) 为智能体指挥中心添加 `g` 和 `G` 导航快捷键 [@bc-openai](https://github.com/bc-openai) 
  - [#66796](https://github.com/openai/codex/pull/66796) 在 TUI 中保留对云端插件和连接器的提及 [@bc-openai](https://github.com/bc-openai) 
  - [#66798](https://github.com/openai/codex/pull/66798) 提供对话线程条目的修订版本信息，以便恢复线程时复用缓存 [@jimmyl-oai](https://github.com/jimmyl-oai) 
  - [#66812](https://github.com/openai/codex/pull/66812) 在 app-server 轮次元数据中提供 MCP 工具调用信息 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66818](https://github.com/openai/codex/pull/66818) 允许主机禁用应用工具的预先审批 [@rhan-oai](https://github.com/rhan-oai) 
  - [#66826](https://github.com/openai/codex/pull/66826) 支持在 TUI 云端对话线程中提及已上传的技能 [@bc-openai](https://github.com/bc-openai) 
  - [#66830](https://github.com/openai/codex/pull/66830) 修复 app-server 测试中的 JSON-RPC 响应匹配问题 [@euroelessar](https://github.com/euroelessar) 
  - [#66831](https://github.com/openai/codex/pull/66831) 在 TUI 中立即显示重命名后的对话线程名称 [@bc-openai](https://github.com/bc-openai) 
  - [#66839](https://github.com/openai/codex/pull/66839) 不再为子智能体单独执行的压缩操作生成完成报告 [@jif-oai](https://github.com/jif-oai) 
  - [#66848](https://github.com/openai/codex/pull/66848) 在条件中断测试中让用户输入保留在队列中 [@jif-oai](https://github.com/jif-oai) 
  - [#66860](https://github.com/openai/codex/pull/66860) 切换到云端时将 TUI 提示词加入队列 [@bc-openai](https://github.com/bc-openai) 
  - [#66867](https://github.com/openai/codex/pull/66867) 在 Windows TUI 中启用实验性云端后端 [@bc-openai](https://github.com/bc-openai) 
  - [#66900](https://github.com/openai/codex/pull/66900) 加载新会话时保持指挥中心的停靠栏可见 [@imac-oai](https://github.com/imac-oai) 
  - [#66901](https://github.com/openai/codex/pull/66901) 在指挥中心显示任务启动进度 [@imac-oai](https://github.com/imac-oai) 
  - [#66903](https://github.com/openai/codex/pull/66903) 批量处理 TUI 对话记录中的逐行滚动操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66904](https://github.com/openai/codex/pull/66904) 在会话命令中按名称查找本地 `codex exec` 会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66906](https://github.com/openai/codex/pull/66906) 在 `codex exec --json` 中报告更多工具和子智能体活动 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66907](https://github.com/openai/codex/pull/66907) 为本地 CLI 对话线程添加需用户主动启用的 Search MCP 偏好设置 [@willson-oai](https://github.com/willson-oai) 
  - [#66924](https://github.com/openai/codex/pull/66924) 在 app-server 轮次元数据中提供工具卡片 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66925](https://github.com/openai/codex/pull/66925) 明确 Guardian 直接审查的准备步骤 [@swastik-oai](https://github.com/swastik-oai) 
  - [#66926](https://github.com/openai/codex/pull/66926) 支持由 Guardian 审查已记录的原生智能体调用 [@swastik-oai](https://github.com/swastik-oai) 
  - [#66928](https://github.com/openai/codex/pull/66928) 在进行中目标的各个轮次之间保持 codex exec 运行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66931](https://github.com/openai/codex/pull/66931) 在守护进程启动指标中对 app-server 提前退出的情况进行分类 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66932](https://github.com/openai/codex/pull/66932) 为原生云端对话线程添加仅供查看的预览 [@bc-openai](https://github.com/bc-openai) 
  - [#66934](https://github.com/openai/codex/pull/66934) 下载 rusty_v8 发布资源时如遇暂时性故障则重试 [@imac-oai](https://github.com/imac-oai) 
  - [#66935](https://github.com/openai/codex/pull/66935) 为分组技能目录添加插件元数据 [@adaley-openai](https://github.com/adaley-openai) 
  - [#66936](https://github.com/openai/codex/pull/66936) 允许 skills.read 按名称打开主机上的技能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#66937](https://github.com/openai/codex/pull/66937) 重绘宽字符重叠后露出的带样式空格 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#66941](https://github.com/openai/codex/pull/66941) 支持在云端对话线程中提及已安装插件提供的技能 [@bc-openai](https://github.com/bc-openai) 
  - [#66943](https://github.com/openai/codex/pull/66943) 保持 Linux 沙盒工作负载与其启动程序的关联 [@jackz100](https://github.com/jackz100) 
  - [#66947](https://github.com/openai/codex/pull/66947) 在轮次元数据中添加托管 MCP 工具卡片 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66951](https://github.com/openai/codex/pull/66951) 服务器解除安全缓冲时隐藏相应界面 [@jif-oai](https://github.com/jif-oai) 
  - [#66956](https://github.com/openai/codex/pull/66956) 按 ChatGPT 账户路由策略发现请求 [@jackz100](https://github.com/jackz100) 
  - [#66958](https://github.com/openai/codex/pull/66958) 明确告知 Guardian 审查方不要执行拟议操作 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#66960](https://github.com/openai/codex/pull/66960) 在 `codex exec` 中保留已保存的模型设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66966](https://github.com/openai/codex/pull/66966) 当 `skills.read` 可用时，按名称列出主机上的技能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#66968](https://github.com/openai/codex/pull/66968) 通过 HTTPS 代理中转基于文件的凭据 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#66969](https://github.com/openai/codex/pull/66969) 对导致操作终止的速率限制错误显示重试指引 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66970](https://github.com/openai/codex/pull/66970) 在 TUI 中启用 Tempest 主动审查 [@bc-openai](https://github.com/bc-openai) 
  - [#66971](https://github.com/openai/codex/pull/66971) 将默认 Shell 检测移出异步工作线程 [@zm-oai](https://github.com/zm-oai) 
  - [#66972](https://github.com/openai/codex/pull/66972) 加载插件时复用已发现的技能根目录 [@zm-oai](https://github.com/zm-oai) 
  - [#66973](https://github.com/openai/codex/pull/66973) 通过已完成身份验证的网关转发 OpenAI 凭据 [@smurching-oai](https://github.com/smurching-oai) 
  - [#66974](https://github.com/openai/codex/pull/66974) 使用 Cargo 构建 macOS 发布版本时跳过 rusty_v8 Git 子模块 [@imac-oai](https://github.com/imac-oai) 
  - [#66979](https://github.com/openai/codex/pull/66979) 重复设置相同功能时跳过不必要的配置重新加载 [@bz-openai](https://github.com/bz-openai) 
  - [#66985](https://github.com/openai/codex/pull/66985) 上传 macOS 发布包前等待构件存储服务的 DNS 解析就绪 [@imac-oai](https://github.com/imac-oai) 
  - [#66987](https://github.com/openai/codex/pull/66987) 在 Bearer 和 Basic 身份验证中支持文件凭据占位符 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#66989](https://github.com/openai/codex/pull/66989) 添加仅供测试使用的功能，支持按插件对提示词目录中的技能分组 [@adaley-openai](https://github.com/adaley-openai) 
  - [#66993](https://github.com/openai/codex/pull/66993) 在 Guardian 异步评分器中为先前的审查分配预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#66994](https://github.com/openai/codex/pull/66994) 独立于权限检查，验证托管工作树的来源是否可信 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66995](https://github.com/openai/codex/pull/66995) 为读取请求复用沙盒中的文件系统辅助程序 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#66997](https://github.com/openai/codex/pull/66997) 为 `skills.list` 添加按插件筛选的功能 [@adaley-openai](https://github.com/adaley-openai) 
  - [#66998](https://github.com/openai/codex/pull/66998) 保持 Linux musl 发布版本与基础 x86-64 指令集的兼容性 [@etraut-openai](https://github.com/etraut-openai) 
  - [#66999](https://github.com/openai/codex/pull/66999) 显示网关支出限额错误并提供具体的处理指引 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#67005](https://github.com/openai/codex/pull/67005) 从指挥中心打开云任务时显示任务预览 [@bc-openai](https://github.com/bc-openai) 
  - [#67010](https://github.com/openai/codex/pull/67010) 更正代码模式中对 Shell 输出预算的说明 [@anp-oai](https://github.com/anp-oai) 
  - [#67019](https://github.com/openai/codex/pull/67019) 支持按预算渲染分组技能目录 [@adaley-openai](https://github.com/adaley-openai) 
  - [#67023](https://github.com/openai/codex/pull/67023) 回退到 HTTP 后，等待冷却期结束再重试 Responses WebSocket 连接 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#67029](https://github.com/openai/codex/pull/67029) 支持保存第二个 ChatGPT 账户的登录信息 [@dhruvgupta-oai](https://github.com/dhruvgupta-oai) 
  - [#67030](https://github.com/openai/codex/pull/67030) 在工具增量更新中报告延迟加载的工具 [@akira-oai](https://github.com/akira-oai) 
  - [#67043](https://github.com/openai/codex/pull/67043) 主机轮换时持续屏蔽 Linux 沙盒中的凭据文件 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67048](https://github.com/openai/codex/pull/67048) 临时授予写入权限时保留沙盒对元数据的保护 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67052](https://github.com/openai/codex/pull/67052) 在 World State 中渲染分组技能目录 [@adaley-openai](https://github.com/adaley-openai) 
  - [#67057](https://github.com/openai/codex/pull/67057) 跟踪步骤准备耗时和候选项选择情况 [@dozaki-openai](https://github.com/dozaki-openai) 
  - [#67060](https://github.com/openai/codex/pull/67060) TUI 重新连接失败后提供重试和退出选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67066](https://github.com/openai/codex/pull/67066) 让本地和云端对话共用模型默认设置 [@bc-openai](https://github.com/bc-openai) 
  - [#67074](https://github.com/openai/codex/pull/67074) 如果轮次先到达，则跳过推测性 WebSocket 预热 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#67075](https://github.com/openai/codex/pull/67075) 测量首轮等待启动阶段 WebSocket 预热的时间 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#67076](https://github.com/openai/codex/pull/67076) 支持为各个模型单独配置技能目录布局 [@adaley-openai](https://github.com/adaley-openai) 
  - [#67077](https://github.com/openai/codex/pull/67077) 接受质量参数值未知的图像响应 [@alicec-oai](https://github.com/alicec-oai) 
  - [#67096](https://github.com/openai/codex/pull/67096) 在 Seatbelt 授权范围重叠时保留写入限制 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67107](https://github.com/openai/codex/pull/67107) 将命令环境的设置推迟到处理凭据文件的沙盒子进程中执行 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67125](https://github.com/openai/codex/pull/67125) 通过 Responses WebSocket 转发轮次提交者的会话归属信息 [@kev-oai](https://github.com/kev-oai) 
  - [#67130](https://github.com/openai/codex/pull/67130) 无法解析沙盒元数据时保持可写根目录可见 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67139](https://github.com/openai/codex/pull/67139) 收到智能体消息时唤醒空闲的托管根智能体 [@jif-oai](https://github.com/jif-oai) 
  - [#67142](https://github.com/openai/codex/pull/67142) 在 dot 图像重连测试中使用稳定的测试夹具身份验证配置 [@jif-oai](https://github.com/jif-oai) 
  - [#67159](https://github.com/openai/codex/pull/67159) 在 exec-server 中保留 stdin 写入顺序 [@jif-oai](https://github.com/jif-oai) 
  - [#67227](https://github.com/openai/codex/pull/67227) 关闭链接后恢复之前的侧边栏视图 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#67243](https://github.com/openai/codex/pull/67243) 添加 Bazel 模式导出工具和仅执行分析的 CI 检查 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67245](https://github.com/openai/codex/pull/67245) 使用 Box 封装 TUI 侧边栏中智能体导航的 Future [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67246](https://github.com/openai/codex/pull/67246) 在测量和重绘时复用 TUI 界面树布局 [@joesavona](https://github.com/joesavona) 
  - [#67248](https://github.com/openai/codex/pull/67248) 预先分配 TUI 行宽，并对照 Chromium 验证结果 [@joesavona](https://github.com/joesavona) 
  - [#67257](https://github.com/openai/codex/pull/67257) 使用各对话线程独立的存储空间保存 TUI 根会话状态 [@bc-openai](https://github.com/bc-openai) 
  - [#67259](https://github.com/openai/codex/pull/67259) 减少软件包冒烟测试的工作量，并精简 Bazel 检出的 V8 文件 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67260](https://github.com/openai/codex/pull/67260) 在 `thread/items/read` 中支持延迟加载图像和输出 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#67261](https://github.com/openai/codex/pull/67261) 在 `turn/steer` 成功后更新对话线程的最近活动时间 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#67262](https://github.com/openai/codex/pull/67262) 添加需用户主动启用的 Seatbelt 凭据文件保护功能 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67263](https://github.com/openai/codex/pull/67263) 默认启用 exec-server 请求并发处理 [@jif-oai](https://github.com/jif-oai) 
  - [#67268](https://github.com/openai/codex/pull/67268) 切换页面时保持对可见云端对话线程的订阅 [@bc-openai](https://github.com/bc-openai) 
  - [#67272](https://github.com/openai/codex/pull/67272) 为 Codex CLI 测试套件批量选择 Bazel libtest 分片 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67273](https://github.com/openai/codex/pull/67273) 根据执行器的规范路径确定插件指标的归属 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - [#67275](https://github.com/openai/codex/pull/67275) 根据完整音频帧估算流式 WAV 音频的 Token 数 [@ax-openai](https://github.com/ax-openai) 
  - [#67276](https://github.com/openai/codex/pull/67276) 将 GPT-6.3 Astra 添加到 Codex 模型目录 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#67278](https://github.com/openai/codex/pull/67278) 支持在临时对话线程中固定动态工具目录 [@Aismit](https://github.com/Aismit) 
  - [#67279](https://github.com/openai/codex/pull/67279) 在实验性轮次摘要页面上提供条目修订版本信息 [@btraut-openai](https://github.com/btraut-openai) 
  - [#67280](https://github.com/openai/codex/pull/67280) 按 Bazel 分片对登录测试分组，并将大型测试套件拆分给多个工作进程执行 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67284](https://github.com/openai/codex/pull/67284) 加快软件包冒烟测试的构建速度 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67285](https://github.com/openai/codex/pull/67285) 按 TUI 对话线程视图跟踪任务根节点 [@bc-openai](https://github.com/bc-openai) 
  - [#67286](https://github.com/openai/codex/pull/67286) 将插件实例化逻辑提取到独立的 crate 中 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#67288](https://github.com/openai/codex/pull/67288) 添加用于重新附加对话线程的扩展程序生命周期钩子 [@chiam-oai](https://github.com/chiam-oai) 
  - [#67290](https://github.com/openai/codex/pull/67290) 卸载仅有进度观察者的空闲 V2 子线程 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#67291](https://github.com/openai/codex/pull/67291) 将 TUI 子智能体导航状态与对应任务一起保存 [@bc-openai](https://github.com/bc-openai) 
  - [#67292](https://github.com/openai/codex/pull/67292) 取消已封存的实时交接时要求执行恢复操作 [@owenlin0](https://github.com/owenlin0) 
  - [#67294](https://github.com/openai/codex/pull/67294) 支持在云端提示词中使用 ChatGPT 内置技能 [@bc-openai](https://github.com/bc-openai) 
  - [#67295](https://github.com/openai/codex/pull/67295) 重新连接到云端时保持对话记录连续完整 [@bc-openai](https://github.com/bc-openai) 
  - [#67298](https://github.com/openai/codex/pull/67298) 根据所选 ChatGPT 账户验证 dot 房间的访问权限 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#67303](https://github.com/openai/codex/pull/67303) 支持序列化提供给模型的 ID 映射，并复用分配逻辑 [@zm-oai](https://github.com/zm-oai) 
  - [#67304](https://github.com/openai/codex/pull/67304) 将继承的 Bazel 跳过规则限制在两个 Windows 测试目标内 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#67305](https://github.com/openai/codex/pull/67305) 无需选中即可预加载可见的云端对话线程 [@bc-openai](https://github.com/bc-openai) 
  - [#67306](https://github.com/openai/codex/pull/67306) 支持按命令撤销代理文件凭据 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67312](https://github.com/openai/codex/pull/67312) 在 TUI 中添加 `/persistent` 开关 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67313](https://github.com/openai/codex/pull/67313) 在 TUI 中显示 Persistent 模式下的轮次状态，并支持按 Tab 引导当前轮次 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67314](https://github.com/openai/codex/pull/67314) 在 TUI 中使用 `/goal` 启用 Persistent 模式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67315](https://github.com/openai/codex/pull/67315) 在符合条件的 TUI 新聊天中为目标启用 Persistent 模式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67320](https://github.com/openai/codex/pull/67320) 客户端恢复正在运行的对话线程时重放未完成的条目 [@owenlin0](https://github.com/owenlin0) 
  - [#67321](https://github.com/openai/codex/pull/67321) 构建 macOS 语音功能发布版本时，如遇暂时性 GitHub 下载故障则重试 [@imac-oai](https://github.com/imac-oai) 
  - [#67322](https://github.com/openai/codex/pull/67322) 安装和移除远程插件包时一并处理其安装凭据记录 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#67324](https://github.com/openai/codex/pull/67324) 屏蔽整个凭据文件时保留文件末尾的换行符 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#67328](https://github.com/openai/codex/pull/67328) 用户引导当前轮次时保持应用验证提示开启 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#67337](https://github.com/openai/codex/pull/67337) 在 `ThreadState::default()` 中初始化 `response_tasks` [@seanh-oai](https://github.com/seanh-oai) 
  - [#67338](https://github.com/openai/codex/pull/67338) 账户凭据刷新失败时推迟初始化 Statsig [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#67347](https://github.com/openai/codex/pull/67347) 从 Guardian 历史记录中排除父级推理密文 [@owenlin0](https://github.com/owenlin0) 
  - [#67348](https://github.com/openai/codex/pull/67348) 验证 app-server 配置覆盖项并保留已保存的守护进程开关设置 [@bc-openai](https://github.com/bc-openai) 
  - [#67349](https://github.com/openai/codex/pull/67349) 对 TUI 操作使用当前聊天设置，并在本地重新加载偏好设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67350](https://github.com/openai/codex/pull/67350) 在 rollout 大小直方图中添加 1.5、3 和 5 MiB 的分桶边界 [@owenlin0](https://github.com/owenlin0) 
  - [#67352](https://github.com/openai/codex/pull/67352) 调整 Guardian 在评分审查中要求提供理由的时机 [@aqin-oai](https://github.com/aqin-oai) 
  - [#67353](https://github.com/openai/codex/pull/67353) 将补充上下文放在 `AGENTS.md` 指令之前 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#67359](https://github.com/openai/codex/pull/67359) 将 `rmcp` 升级到 3.12.1，并保持与 MCP 客户端的兼容性 [@callie-openai](https://github.com/callie-openai) 
  - [#67360](https://github.com/openai/codex/pull/67360) 在 TUI 中按需分页加载已预加载的云端对话线程的早期历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#67361](https://github.com/openai/codex/pull/67361) 连接到云端期间允许继续编辑 TUI 草稿 [@bc-openai](https://github.com/bc-openai) 
  - [#67365](https://github.com/openai/codex/pull/67365) 跟踪可见的云端对话线程，以便指挥中心管理订阅 [@bc-openai](https://github.com/bc-openai) 
  - [#67370](https://github.com/openai/codex/pull/67370) 在 TUI 中提供仅限当前对话线程的 GPT-6.3 Astra 试用选项 [@bc-openai](https://github.com/bc-openai) 
  - [#67380](https://github.com/openai/codex/pull/67380) 根据套餐选择 TUI 默认模型，并尊重用户不升级的选择 [@bc-openai](https://github.com/bc-openai) 
  - [#67412](https://github.com/openai/codex/pull/67412) 使用 Cargo 构建代码模式主机时，通过 Bazel 构建启用沙盒的 V8 [@seanh-oai](https://github.com/seanh-oai) 
  - [#67501](https://github.com/openai/codex/pull/67501) 编辑器预测不再继承源轮次的访问控制程序 [@keyz](https://github.com/keyz) 
  - [#67507](https://github.com/openai/codex/pull/67507) 将 TUI 权限的作用范围限定在当前对话线程内 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67508](https://github.com/openai/codex/pull/67508) 在 TUI 中切换对话线程时保留已保存的权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67511](https://github.com/openai/codex/pull/67511) 在 TUI 中恢复对话线程时保留已保存的工作空间根目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67512](https://github.com/openai/codex/pull/67512) 在 TUI 中派生会话时保留父会话的权限和工作空间根目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67519](https://github.com/openai/codex/pull/67519) 在 `codex fork` 中保留已保存的权限并验证覆盖设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#67523](https://github.com/openai/codex/pull/67523) 在 `exec resume` 和 `exec fork` 中将通过管道传入的 stdin 内容追加到显式指定的提示词末尾 [@etraut-openai](https://github.com/etraut-openai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.178.0) 

<a name="section-13"></a>

###   聊天和工作模式现已整合到同一处   

现在，您可以在同一个 ChatGPT 对话中提问、创建文件和在网页上执行操作。您可以先使用即时，让 ChatGPT 在遇到复杂任务时自动切换到更高的推理级别，也可以选择消息输入框中的模型名称，自行选择推理级别。

此次更新正面向 Plus、Pro 和 Business 用户在网页版、桌面版和移动版上逐步推出。在这些套餐中，ChatGPT 和 Codex 现已共用使用额度。使用“即时”时，文本回复不占用该额度。

[查看 ChatGPT 有哪些变化](whats-new/chat-and-work.md)。

<a name="section-14"></a>

###   Mac 版 ChatGPT 桌面应用中的 Skydive   

使用 [Skydive](features/skydive.md)，您可以通过语音或文字控制 Mac，并在 ChatGPT 执行任务时随时引导它。

<a name="section-15"></a>

###   Codex CLI 0.177.4   

````
$ npm install -g @openai/codex@0.177.4
````

查看详情  

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.177.3...rust-v0.177.4](https://github.com/openai/codex/compare/rust-v0.177.3...rust-v0.177.4)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.177.4) 

<a name="section-16"></a>

###   Codex CLI 0.177.3   

````
$ npm install -g @openai/codex@0.177.3
````

查看详情  

## 新功能

  - GPT-6.3 Astra 现已成为内置模型目录中的默认模型，并已在 Amazon Bedrock 和 Google Vertex AI 上推出。 ([#67276](https://github.com/openai/codex/pull/67276)) 

## 问题修复

  - 已隐藏 Bedrock 和 Vertex AI 不支持的 Persistent 推理选项，以及 Vertex AI 不支持的快速模式。 ([#67276](https://github.com/openai/codex/pull/67276)) 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.177.1...rust-v0.177.3](https://github.com/openai/codex/compare/rust-v0.177.1...rust-v0.177.3)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.177.3) 

<a name="section-17"></a>

###   Codex CLI 0.177.1   

````
$ npm install -g @openai/codex@0.177.1
````

查看详情  

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.177.0...rust-v0.177.1](https://github.com/openai/codex/compare/rust-v0.177.0...rust-v0.177.1)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.177.1) 

<a name="section-18"></a>

###   Codex CLI 0.176.1   

````
$ npm install -g @openai/codex@0.176.1
````

查看详情  

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.176.0...rust-v0.176.1](https://github.com/openai/codex/compare/rust-v0.176.0...rust-v0.176.1)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.176.1) 

<a name="section-19"></a>

###   Codex CLI 0.177.0   

````
$ npm install -g @openai/codex@0.177.0
````

查看详情  

## 新功能

  - 在云端使用 `/plugins` 搜索已安装的 ChatGPT 插件，并通过自动补全提及插件。（[#66558](https://github.com/openai/codex/pull/66558)、[#66567](https://github.com/openai/codex/pull/66567)、[#66589](https://github.com/openai/codex/pull/66589)） 
  - 在对话、侧边聊天和 Command Center 任务之间切换时，可保留实时输出和编辑器状态。（[#66555](https://github.com/openai/codex/pull/66555)、[#66565](https://github.com/openai/codex/pull/66565)、[#66586](https://github.com/openai/codex/pull/66586)、[#66599](https://github.com/openai/codex/pull/66599)） 
  - Vim 模式现已支持带数字计数的命令，如 `3w` 和 `2dd`，并新增了 `P`、`X` 和 `S` 按键绑定。（[#66562](https://github.com/openai/codex/pull/66562)、[#66588](https://github.com/openai/codex/pull/66588)） 
  - 在 dot 对话中查看自动化审查卡片和任务状态。（[#66536](https://github.com/openai/codex/pull/66536)） 
  - 使用现有凭据，通过托管网关导出 OpenTelemetry 信号。（[#66513](https://github.com/openai/codex/pull/66513)） 

## 问题修复

  - 确保下一次模型请求包含自动压缩期间发送的引导消息。（[#66531](https://github.com/openai/codex/pull/66531)） 
  - 调出、编辑并重新提交提示时，保留其中的插件提及。（[#66559](https://github.com/openai/codex/pull/66559)） 
  - 将项目指令的加载超时时间设为 5 分钟，避免在较慢的环境中过早超时。（[#66604](https://github.com/openai/codex/pull/66604)） 
  - 防止由钩子控制的 shell 参数和补丁参数泄露到模型元数据中。（[#66517](https://github.com/openai/codex/pull/66517)） 
  - 恢复工作进程时，继续对工作空间元数据实施沙盒保护。（[#66576](https://github.com/openai/codex/pull/66576)） 
  - 修复了在 OpenBSD 上复制的内容会从剪贴板消失的问题。（[#66545](https://github.com/openai/codex/pull/66545)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.176.0...rust-v0.177.0](https://github.com/openai/codex/compare/rust-v0.176.0...rust-v0.177.0)

  - [#66513](https://github.com/openai/codex/pull/66513) 通过托管网关导出 OpenTelemetry 信号 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#66514](https://github.com/openai/codex/pull/66514) 网络访问受限时，保留针对 `never` 审批策略的警告 [@goodman-oai](https://github.com/goodman-oai) 
  - [#66517](https://github.com/openai/codex/pull/66517) 从模型元数据中排除由钩子控制的 shell 参数和补丁参数 [@Aismit](https://github.com/Aismit) 
  - [#66519](https://github.com/openai/codex/pull/66519) 限制分页历史记录中 MCP 工具调用参数和错误信息的大小 [@owenlin0](https://github.com/owenlin0) 
  - [#66521](https://github.com/openai/codex/pull/66521) 测试窗口大小变化时 TUI 状态行的重排和渲染 [@joesavona](https://github.com/joesavona) 
  - [#66522](https://github.com/openai/codex/pull/66522) 为 TUI 的 UI 树渲染器添加视觉测试样例 [@joesavona](https://github.com/joesavona) 
  - [#66523](https://github.com/openai/codex/pull/66523) 支持对 UI 树测试样例进行视觉审查和重新生成 [@joesavona](https://github.com/joesavona) 
  - [#66524](https://github.com/openai/codex/pull/66524) 将 UI 树测试样例的渲染快照与已验证的基准快照进行比较 [@joesavona](https://github.com/joesavona) 
  - [#66527](https://github.com/openai/codex/pull/66527) 扩大 UI 树渲染器的测试覆盖范围 [@joesavona](https://github.com/joesavona) 
  - [#66528](https://github.com/openai/codex/pull/66528) 扩大 UI 树的视觉回归测试覆盖范围 [@joesavona](https://github.com/joesavona) 
  - [#66529](https://github.com/openai/codex/pull/66529) 对照固定版本的 React 布局检查 UI 树测试样例 [@joesavona](https://github.com/joesavona) 
  - [#66530](https://github.com/openai/codex/pull/66530) 允许主机按模型执行步骤限制可用工具 [@cazhang-oai](https://github.com/cazhang-oai) 
  - [#66531](https://github.com/openai/codex/pull/66531) 在自动压缩后的首次请求中发送已排队的引导消息 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#66532](https://github.com/openai/codex/pull/66532) 在编辑器生成预测时沿用来源轮次的网络安全访问计划 [@jamy-OAI](https://github.com/jamy-OAI) 
  - [#66536](https://github.com/openai/codex/pull/66536) 在 dot 对话中显示自动化审查卡片 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#66540](https://github.com/openai/codex/pull/66540) 在 Kitty 宠物渲染测试中验证文件路径 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66541](https://github.com/openai/codex/pull/66541) 在 TUI 会话测试和引导消息测试中等待模型启动 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66542](https://github.com/openai/codex/pull/66542) 在 TUI 分析测试中禁用回退到系统代理的机制 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66545](https://github.com/openai/codex/pull/66545) 确保 OpenBSD 原生剪贴板中的内容持续可用 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#66547](https://github.com/openai/codex/pull/66547) 在 MCP 交互测试中加入本地环境 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66548](https://github.com/openai/codex/pull/66548) 在工具场景测试中设置 MCP 服务器的工作目录 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66550](https://github.com/openai/codex/pull/66550) 若技能没有 MCP 依赖项，则跳过 MCP 服务器查找 [@won-openai](https://github.com/won-openai) 
  - [#66553](https://github.com/openai/codex/pull/66553) 提高 CLI 和 TUI 启动测试的稳定性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66555](https://github.com/openai/codex/pull/66555) 切换对话时，保留 TUI 中的实时对话线程视图 [@bc-openai](https://github.com/bc-openai) 
  - [#66558](https://github.com/openai/codex/pull/66558) 为云端选择器添加账户插件目录 [@bc-openai](https://github.com/bc-openai) 
  - [#66559](https://github.com/openai/codex/pull/66559) 在 Codex TUI 中提交或调出提示时保留插件提及 [@bc-openai](https://github.com/bc-openai) 
  - [#66562](https://github.com/openai/codex/pull/66562) 在 TUI 的 Vim 模式下支持数字计数 [@bc-openai](https://github.com/bc-openai) 
  - [#66565](https://github.com/openai/codex/pull/66565) 在 TUI 中为侧边聊天保留实时对话线程视图 [@bc-openai](https://github.com/bc-openai) 
  - [#66567](https://github.com/openai/codex/pull/66567) 支持在 Codex 云端提及已安装的插件 [@bc-openai](https://github.com/bc-openai) 
  - [#66576](https://github.com/openai/codex/pull/66576) 恢复工作进程时，继续对元数据实施沙盒保护 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#66580](https://github.com/openai/codex/pull/66580) 在 Code Mode 中延后发现用于获取当前时间的工具 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#66586](https://github.com/openai/codex/pull/66586) 在 Command Center 中切换时，保留 TUI 中的实时任务视图 [@bc-openai](https://github.com/bc-openai) 
  - [#66588](https://github.com/openai/codex/pull/66588) 为 Vim 普通模式添加 `P`、`X` 和 `S` 按键绑定 [@bc-openai](https://github.com/bc-openai) 
  - [#66589](https://github.com/openai/codex/pull/66589) 在云端使用 `/plugins` 时显示已安装的 ChatGPT 插件 [@bc-openai](https://github.com/bc-openai) 
  - [#66597](https://github.com/openai/codex/pull/66597) 在对话轮次的元数据中记录引导输入和附件 [@btraut-openai](https://github.com/btraut-openai) 
  - [#66599](https://github.com/openai/codex/pull/66599) 在 TUI 中切换视图时，复用仍在运行的云端对话线程 [@bc-openai](https://github.com/bc-openai) 
  - [#66604](https://github.com/openai/codex/pull/66604) 将项目指令的加载超时时间设为 5 分钟 [@jif-oai](https://github.com/jif-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.177.0) 

<a name="section-20"></a>

###   Codex App  26.1209   

### 新功能

  - 从侧边栏的项目菜单中选择 Collapse all projects，即可隐藏各项目下的聊天，同时保留项目名称。 
  - 在 Code Review 中，打开 Sidebar display options 并启用 Recents，即可重新查看您打开过的 pull request。 
  - 如果想直接查看测试文件的更改，无需逐个展开差异，请在 pull request 的差异显示选项或 Settings > Code Review 中关闭 Collapse test files by default。 
  - 在 ChatGPT 草稿中，选中文本并粘贴 URL，即可将所选文本转换为链接。 

<a name="section-21"></a>

### 性能改进和问题修复

  - 如果您在 Summary > Activity 下撰写新评论时中途离开，使用同一账户返回该 pull request 时，评论草稿会重新显示。 
  - 在应用中浏览网站时，如果网站提示有未保存的更改，浏览器会询问您是否要离开当前页面。 
  - 修复了在 Windows 和 Linux 上使用西里尔字母键盘布局时，集成终端中的复制和粘贴快捷键失效的问题。 
  - 如果引导消息发送失败或发送过程停滞，该消息会重新出现在消息队列中。 
  - 如果工作树可能未完整检出，Codex 会发出警告，并保留最近一次可用的快照。 
  - 在 Windows 上，应用会等到 Codex 重启后再提示沙盒设置已完成。 

<a name="section-22"></a>

###   ChatGPT iOS 版  1.2026.336   

### 新功能

  - 在云任务中和使用 ChatGPT 登录的已配对计算机上，可使用 Read Aloud 朗读已生成完毕的回复。 
  - 可直接从文件查看器分享文件。 
  - 可在环境选择器中搜索云端计算机和已保存的环境。 

<a name="section-23"></a>

### 改进和错误修复

  - 已保存的聊天打开速度更快。重新连接后，云端聊天记录会按原有顺序补全缺失的消息。 
  - 应用重新连接到您的计算机期间，远程聊天会保持可见。 
  - 重新发送之前发送失败的提示词时，系统会保留您尚未发送的草稿。 
  - 即使没有已保存的环境，也可以为云任务添加照片附件。 
  - 已配对主机上的更改徽章会统计所选工作树中已暂存、未暂存和未跟踪的更改数量。 

<a name="section-24"></a>

###   Codex CLI 0.175.0   

````
$ npm install -g @openai/codex@0.175.0
````

查看详情  

## 新功能

  - 现在可以在脚本中使用 `codex exec --cloud` 运行云任务、恢复已有的云端线程，并以 JSON 格式流式输出结果。（[#65586](https://github.com/openai/codex/pull/65586)） 
  - 即使在子目录中运行，`/diff` 现在也会显示整个工作树中的已暂存更改、未暂存更改和未跟踪文件。（[#65094](https://github.com/openai/codex/pull/65094)、[#65211](https://github.com/openai/codex/pull/65211)） 
  - 在 `config.toml` 中设置 `tui.max_conversation_width`，即可限制宽屏终端中对话区域和提示词输入框的宽度。（[#65216](https://github.com/openai/codex/pull/65216)） 
  - 现在可以配置使用 Unicode 字符的快捷键，并在快捷键指南中查看修饰键组合及对应的操作名称。（[#65112](https://github.com/openai/codex/pull/65112)、[#65176](https://github.com/openai/codex/pull/65176)） 
  - 在 `/status` 中可以查看自定义模型提供商报告的速率限制。（[#65091](https://github.com/openai/codex/pull/65091)） 
  - 智能体插件现在可以在 `plugin.json` 中声明钩子，并沿用现有的钩子审批流程。（[#65316](https://github.com/openai/codex/pull/65316)） 

## 问题修复

  - 加载图像预览或在 WSL 中从 Windows 剪贴板粘贴图像时，TUI 现在仍可响应输入。（[#65079](https://github.com/openai/codex/pull/65079)、[#65083](https://github.com/openai/codex/pull/65083)、[#65362](https://github.com/openai/codex/pull/65362)） 
  - 在支持的终端中，使用非 ASCII 键盘布局时，Ctrl+C 和 Ctrl+D 已恢复正常。（[#65162](https://github.com/openai/codex/pull/65162)） 
  - 启动本地对话时会保留通过 `--add-dir` 指定的目录，并保留其他客户端对工作空间所做的更改。（[#65084](https://github.com/openai/codex/pull/65084)、[#65087](https://github.com/openai/codex/pull/65087)） 
  - `--approve-for-me` 不会再延续到随后通过 `/new` 或 `/resume` 打开的对话。（[#65563](https://github.com/openai/codex/pull/65563)） 
  - 在 Unix 上，即使输出管道阻塞，也可以中断本地运行的 `codex exec`。（[#65099](https://github.com/openai/codex/pull/65099)） 
  - 切换主题、终端重新获得焦点或从外部编辑器返回时，会刷新终端颜色。（[#65221](https://github.com/openai/codex/pull/65221)、[#65238](https://github.com/openai/codex/pull/65238)） 

## 文档

  - 新增了通过 App Server API 流式接收助手文本和读取各提供商支出限额的说明。（[#65167](https://github.com/openai/codex/pull/65167)、[#65193](https://github.com/openai/codex/pull/65193)） 
  - 新增了在网络阻止 HTTP `CONNECT` 时为 SSH 隧道选择 WebSocket 传输方式的说明。（[#65212](https://github.com/openai/codex/pull/65212)） 

## 维护更新

  - 已弃用 `-c` 和 `--config`，两者现在仅适用于旧版配置键。对于其他设置，请使用专用标志或 `config.toml`。（[#65357](https://github.com/openai/codex/pull/65357)） 
  - 已移除旧版 `codex cloud` 和 `codex apply` 命令。要以非交互方式运行云任务，请使用 `codex exec --cloud`。（[#65173](https://github.com/openai/codex/pull/65173)、[#65586](https://github.com/openai/codex/pull/65586)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.174.0...rust-v0.175.0](https://github.com/openai/codex/compare/rust-v0.174.0...rust-v0.175.0)

  - [#65066](https://github.com/openai/codex/pull/65066) 在替换登录凭据前验证配置服务器策略 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#65067](https://github.com/openai/codex/pull/65067) 跟踪每个工具提供组件在各步骤中的准备工作 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - [#65069](https://github.com/openai/codex/pull/65069) 减少文件系统沙盒路径检查中的重复工作 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#65070](https://github.com/openai/codex/pull/65070) 允许通过 OTLP HTTP 向已批准的目标导出数据 [@karlr-openai](https://github.com/karlr-openai) 
  - [#65071](https://github.com/openai/codex/pull/65071) 允许在 Guardian 的上下文预算内纳入更大的文本条目 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65076](https://github.com/openai/codex/pull/65076) 要求 V3 工作进程使用 `send_message` 报告结果 [@jif-oai](https://github.com/jif-oai) 
  - [#65077](https://github.com/openai/codex/pull/65077) 对被拦截的 `apply_patch` 命令运行补丁钩子 [@Aismit](https://github.com/Aismit) 
  - [#65079](https://github.com/openai/codex/pull/65079) 在后台加载 TUI 图像预览，并缩小大型 JPEG 图像 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65083](https://github.com/openai/codex/pull/65083) 在 WSL 中粘贴图像时保持 TUI 响应 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65084](https://github.com/openai/codex/pull/65084) TUI 开始新一轮交互时保留线程选定的工作空间 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65086](https://github.com/openai/codex/pull/65086) 修复未打开项目时 TUI 启动所用的细粒度审批默认设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65087](https://github.com/openai/codex/pull/65087) 启动本地 TUI 线程时保留 `--add-dir` 指定的目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65091](https://github.com/openai/codex/pull/65091) 在 `/status` 中显示自定义提供商的速率限制 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65092](https://github.com/openai/codex/pull/65092) 让 `/model --speed` 使用各模型支持的速度选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65093](https://github.com/openai/codex/pull/65093) 修复通过管道运行安装程序并启动 Codex 时的键盘输入问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65094](https://github.com/openai/codex/pull/65094) 在子目录中运行 `/diff` 时显示整个工作树的更改 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65099](https://github.com/openai/codex/pull/65099) 允许在输出阻塞时中断本地运行的 `codex exec` [@etraut-openai](https://github.com/etraut-openai) 
  - [#65101](https://github.com/openai/codex/pull/65101) 在发现能力的同时读取远程 MCP 配置 [@bromano-oai](https://github.com/bromano-oai) 
  - [#65103](https://github.com/openai/codex/pull/65103) 支持在使用共享后台服务器时指定 `--search` [@etraut-openai](https://github.com/etraut-openai) 
  - [#65105](https://github.com/openai/codex/pull/65105) 将启动预热过程关联到首轮交互的 OpenTelemetry 跟踪记录 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - [#65106](https://github.com/openai/codex/pull/65106) 让启动 App Server 的多个客户端共享运行时注册信息 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#65107](https://github.com/openai/codex/pull/65107) 让编辑器对键盘和鼠标触发的复制操作采用相同的处理逻辑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65108](https://github.com/openai/codex/pull/65108) 让 TUI 后台任务始终与发起任务的 App Server 关联 [@bc-openai](https://github.com/bc-openai) 
  - [#65109](https://github.com/openai/codex/pull/65109) 提高派生线程启动期间 TUI 工作树测试的稳定性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65110](https://github.com/openai/codex/pull/65110) 统计远程模型目录 ETag 提示的各类处理结果 [@aakash-oai](https://github.com/aakash-oai) 
  - [#65111](https://github.com/openai/codex/pull/65111) 创建派生线程时传入继承的最后一轮交互的 ID [@owenlin0](https://github.com/owenlin0) 
  - [#65112](https://github.com/openai/codex/pull/65112) 在 TUI 快捷键指南中按修饰键分层显示快捷键及其操作名称 [@bc-openai](https://github.com/bc-openai) 
  - [#65113](https://github.com/openai/codex/pull/65113) 在 RPC 延迟测试中等待读取端完成取消操作 [@owenlin0](https://github.com/owenlin0) 
  - [#65114](https://github.com/openai/codex/pull/65114) 将 Noise 中继握手失败视为可重试的连接中断 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#65115](https://github.com/openai/codex/pull/65115) 为执行服务器添加多路复用的 stdio 传输方式 [@hesham-oai](https://github.com/hesham-oai) 
  - [#65117](https://github.com/openai/codex/pull/65117) 保留 OAuth 网关的主身份验证方式 [@shuo-openai](https://github.com/shuo-openai) 
  - [#65118](https://github.com/openai/codex/pull/65118) 在初始环境上下文中包含主机的子智能体列表 [@wemmanuel-oai](https://github.com/wemmanuel-oai) 
  - [#65119](https://github.com/openai/codex/pull/65119) 要求处理 MCP HTTP 标头的辅助程序使用本地运行时 [@ostrowr](https://github.com/ostrowr) 
  - [#65120](https://github.com/openai/codex/pull/65120) 记录 MCP 运行时刷新的原因 [@won-openai](https://github.com/won-openai) 
  - [#65123](https://github.com/openai/codex/pull/65123) 采集模型目录查询和 HTTP GET 请求尝试的指标 [@aakash-oai](https://github.com/aakash-oai) 
  - [#65126](https://github.com/openai/codex/pull/65126) 在 Codex TUI 中就地显示任务的打开进度 [@imac-oai](https://github.com/imac-oai) 
  - [#65127](https://github.com/openai/codex/pull/65127) 避免使用已失效的 GitHub 发布文件重定向地址 [@imac-oai](https://github.com/imac-oai) 
  - [#65128](https://github.com/openai/codex/pull/65128) 压缩时保留当前输入上下文的顺序 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65130](https://github.com/openai/codex/pull/65130) 列出账户技能和已安装的云端兼容插件 [@bc-openai](https://github.com/bc-openai) 
  - [#65134](https://github.com/openai/codex/pull/65134) 集中处理 CLI 配置标志的展开逻辑 [@bc-openai](https://github.com/bc-openai) 
  - [#65135](https://github.com/openai/codex/pull/65135) 统一各 Codex 客户端中响应所用的请求 ID [@anp-oai](https://github.com/anp-oai) 
  - [#65140](https://github.com/openai/codex/pull/65140) 为已注册的环境 ID 添加仅在当前会话中有效的别名 [@anp-oai](https://github.com/anp-oai) 
  - [#65142](https://github.com/openai/codex/pull/65142) 在 `codex doctor` 中报告工作负载身份验证情况 [@ALVINF-OAI](https://github.com/ALVINF-OAI) 
  - [#65145](https://github.com/openai/codex/pull/65145) 在使用工作负载身份登录时显示 TLS 错误 [@ALVINF-OAI](https://github.com/ALVINF-OAI) 
  - [#65146](https://github.com/openai/codex/pull/65146) 在用于预测的派生线程中保留延迟加载的工具声明 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#65154](https://github.com/openai/codex/pull/65154) 将 TUI 重连恢复操作限定于受影响的后端 [@bc-openai](https://github.com/bc-openai) 
  - [#65156](https://github.com/openai/codex/pull/65156) 在交互记录浮层的浏览页脚中复用该浮层的交互检查逻辑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65157](https://github.com/openai/codex/pull/65157) 通过托管网关进行推理时复用已发现的 OAuth 配置 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#65158](https://github.com/openai/codex/pull/65158) 发送当前轮次的 WebSocket 帧前刷新工作空间的 Git 状态 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#65159](https://github.com/openai/codex/pull/65159) 处理延迟到达的终端颜色查询响应，避免丢失 TUI 输入 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65162](https://github.com/openai/codex/pull/65162) 修复使用非 ASCII 键盘布局时 TUI 中的 Ctrl+C 和 Ctrl+D [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65164](https://github.com/openai/codex/pull/65164) 发现托管 TUI 线程时按发起方筛选 [@bc-openai](https://github.com/bc-openai) 
  - [#65167](https://github.com/openai/codex/pull/65167) 从 `thread/sample` 流式输出尚未定稿的文本 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65168](https://github.com/openai/codex/pull/65168) 支持读取自定义模型提供商的月度支出 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#65173](https://github.com/openai/codex/pull/65173) 移除 `codex cloud` 和 `codex apply` 命令 [@yansenzhou-oai](https://github.com/yansenzhou-oai) 
  - [#65176](https://github.com/openai/codex/pull/65176) 允许在 TUI 快捷键绑定中使用 Unicode 字符 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65183](https://github.com/openai/codex/pull/65183) 在经过身份验证的 Responses 请求中发送安装 ID 标头 [@tejsudha-openai](https://github.com/tejsudha-openai) 
  - [#65184](https://github.com/openai/codex/pull/65184) 在 Amazon Bedrock 上继承随附工具的能力 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#65185](https://github.com/openai/codex/pull/65185) 为 Amazon Bedrock Runtime 配置文件启用 Responses Lite [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#65186](https://github.com/openai/codex/pull/65186) 添加云端语音信令，并保护实时诊断信息 [@bc-openai](https://github.com/bc-openai) 
  - [#65188](https://github.com/openai/codex/pull/65188) 扩展托管网关的 OAuth 配置 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#65190](https://github.com/openai/codex/pull/65190) 在各个 TUI 后端之间验证线程身份 [@bc-openai](https://github.com/bc-openai) 
  - [#65193](https://github.com/openai/codex/pull/65193) 在 App Server 的账户速率限制信息中提供网关支出数据 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#65200](https://github.com/openai/codex/pull/65200) 要求在发现配置服务器的 OAuth 配置时提供客户端 ID [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#65211](https://github.com/openai/codex/pull/65211) 在 `/diff` 中显示已暂存的更改 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65212](https://github.com/openai/codex/pull/65212) 为 OAuth SSH 隧道添加 WebSocket 备用传输方式 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#65216](https://github.com/openai/codex/pull/65216) 支持设置 TUI 对话的最大宽度 [@charlie-openai](https://github.com/charlie-openai) 
  - [#65218](https://github.com/openai/codex/pull/65218) 在环境上下文中支持面向模型的 ID [@anp-oai](https://github.com/anp-oai) 
  - [#65221](https://github.com/openai/codex/pull/65221) 从外部编辑器返回后刷新 TUI 的终端颜色 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65223](https://github.com/openai/codex/pull/65223) 在混合代码模式下说明哪些工具只能通过 exec 调用 [@jif-oai](https://github.com/jif-oai) 
  - [#65234](https://github.com/openai/codex/pull/65234) 将本地提供商的设置逻辑从 `codex-core` 中分离 [@jif-oai](https://github.com/jif-oai) 
  - [#65236](https://github.com/openai/codex/pull/65236) 为符合条件的 OpenAI 会话默认启用自动审批审查 [@jif-oai](https://github.com/jif-oai) 
  - [#65237](https://github.com/openai/codex/pull/65237) 根据目标线程设置确定审批审查方 [@jif-oai](https://github.com/jif-oai) 
  - [#65238](https://github.com/openai/codex/pull/65238) 在终端更改主题或重新获得焦点时刷新 TUI 颜色 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65241](https://github.com/openai/codex/pull/65241) 在线程启动时预取 Git 署名策略 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#65244](https://github.com/openai/codex/pull/65244) 在 Guardian v2 软重置时使用报告的 Token 用量 [@jif-oai](https://github.com/jif-oai) 
  - [#65254](https://github.com/openai/codex/pull/65254) 将 MCP 回调的跟踪链路延伸至 Guardian 审查过程 [@bromano-oai](https://github.com/bromano-oai) 
  - [#65262](https://github.com/openai/codex/pull/65262) 在权限和技能历史记录测试中冻结时钟 [@jif-oai](https://github.com/jif-oai) 
  - [#65276](https://github.com/openai/codex/pull/65276) 将 Guardian 故障报告与审查 ID 和响应 ID 关联 [@jif-oai](https://github.com/jif-oai) 
  - [#65287](https://github.com/openai/codex/pull/65287) 在 V1 多智能体工具中强制检查会话归属 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#65297](https://github.com/openai/codex/pull/65297) 新增用于将线程消息加入队列的请求类型 [@toml-openai](https://github.com/toml-openai) 
  - [#65299](https://github.com/openai/codex/pull/65299) 在交互记录配置发生变化时重建 Guardian 分类器的历史记录 [@jif-oai](https://github.com/jif-oai) 
  - [#65311](https://github.com/openai/codex/pull/65311) 将计算机使用的清理通知限定在轮次元数据中 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - [#65312](https://github.com/openai/codex/pull/65312) 将 Guardian 的 Token 用量记入发起请求的轮次 [@sdcoffey](https://github.com/sdcoffey) 
  - [#65313](https://github.com/openai/codex/pull/65313) 在 Guardian 审查报告中记录输入截断情况 [@jif-oai](https://github.com/jif-oai) 
  - [#65315](https://github.com/openai/codex/pull/65315) 将已接受的引导请求关联到当前轮次的跟踪区段 [@bromano-oai](https://github.com/bromano-oai) 
  - [#65316](https://github.com/openai/codex/pull/65316) 支持智能体插件显式声明钩子 [@tsarlandie-oai](https://github.com/tsarlandie-oai) 
  - [#65317](https://github.com/openai/codex/pull/65317) 在登录状态中显示工作负载身份的账户详情 [@ALVINF-OAI](https://github.com/ALVINF-OAI) 
  - [#65318](https://github.com/openai/codex/pull/65318) 完成大规模新审查后复用 Guardian v2 的异步历史记录 [@jif-oai](https://github.com/jif-oai) 
  - [#65319](https://github.com/openai/codex/pull/65319) 在历史记录和笔记工具的模式中提供分页游标 [@euroelessar](https://github.com/euroelessar) 
  - [#65323](https://github.com/openai/codex/pull/65323) 引导 Guardian 复用主题频道名称 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65324](https://github.com/openai/codex/pull/65324) 在 Guardian 证据频道中保留累积摘要 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65325](https://github.com/openai/codex/pull/65325) 在 Guardian 上下文中识别主机选定的 MCP 交接操作 [@rhan-oai](https://github.com/rhan-oai) 
  - [#65328](https://github.com/openai/codex/pull/65328) 重试时保留已关联的 Guardian 审查会话 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65330](https://github.com/openai/codex/pull/65330) 在安装遥测中报告远程插件归档的验证情况 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#65332](https://github.com/openai/codex/pull/65332) 简化本地线程读取和运行记录元数据的解析 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#65335](https://github.com/openai/codex/pull/65335) 首次订阅时返回 Guardian 频道摘要 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65340](https://github.com/openai/codex/pull/65340) 在 `BackendThreads` 中集中保存需要保留的 TUI 对话状态 [@bc-openai](https://github.com/bc-openai) 
  - [#65341](https://github.com/openai/codex/pull/65341) 轮次进入休眠时省略轮次中止标记 [@owenlin0](https://github.com/owenlin0) 
  - [#65343](https://github.com/openai/codex/pull/65343) 在发现执行器能力的同时刷新 MCP [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#65348](https://github.com/openai/codex/pull/65348) 支持仅在当前对话中有效的 MCP 工具审批 [@dermanyang-oai](https://github.com/dermanyang-oai) 
  - [#65351](https://github.com/openai/codex/pull/65351) 将超出大小限制的 Guardian 收件箱消息截断后作为证据传递 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65352](https://github.com/openai/codex/pull/65352) 按序列化后的 JSON 大小裁剪 Guardian 证据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65353](https://github.com/openai/codex/pull/65353) 允许客户端读取本地 Codex 的托管策略 [@willwang-openai](https://github.com/willwang-openai) 
  - [#65355](https://github.com/openai/codex/pull/65355) 使用 `mcp` 作为 `--strict-config` 拒绝配置项的示例 [@yansenzhou-oai](https://github.com/yansenzhou-oai) 
  - [#65356](https://github.com/openai/codex/pull/65356) 在轮次分析数据中记录提供商错误的具体原因 [@yuhan-oai](https://github.com/yuhan-oai) 
  - [#65357](https://github.com/openai/codex/pull/65357) 弃用 `--config`，并将其限制为仅支持旧版配置键 [@bc-openai](https://github.com/bc-openai) 
  - [#65359](https://github.com/openai/codex/pull/65359) 允许为本地子智能体分配线程 ID 时考虑父线程 [@neerajrj-oai](https://github.com/neerajrj-oai) 
  - [#65362](https://github.com/openai/codex/pull/65362) 修复在 WSL 终端中粘贴剪贴板图像的问题 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65364](https://github.com/openai/codex/pull/65364) 切换线程时并发加载初始云端历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#65367](https://github.com/openai/codex/pull/65367) 在 Windows TUI 中启用括号粘贴模式 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65368](https://github.com/openai/codex/pull/65368) 在需要用户主动启用的 TUI 列表筛选器中支持 Vim 编辑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65369](https://github.com/openai/codex/pull/65369) 在排队和恢复过程中保留客户端轮次 ID [@toml-openai](https://github.com/toml-openai) 
  - [#65370](https://github.com/openai/codex/pull/65370) 向 MCP 工具生命周期钩子提供实时输入的来源 [@dominicklim](https://github.com/dominicklim) 
  - [#65371](https://github.com/openai/codex/pull/65371) 为宠物功能及自定义宠物创建功能添加功能开关 [@willwang-openai](https://github.com/willwang-openai) 
  - [#65374](https://github.com/openai/codex/pull/65374) 在路由速率限制测试中使用 `x-request-id` [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65376](https://github.com/openai/codex/pull/65376) 发布助手文本时报告首个匹配的文本里程碑 [@akak-oai](https://github.com/akak-oai) 
  - [#65401](https://github.com/openai/codex/pull/65401) 允许为异步用户消息覆盖模型目录设置 [@rhan-oai](https://github.com/rhan-oai) 
  - [#65403](https://github.com/openai/codex/pull/65403) 跟踪首次采样前各世界状态提供组件的延迟 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - [#65406](https://github.com/openai/codex/pull/65406) 支持在使用共享后台服务器时指定 `--oss` [@etraut-openai](https://github.com/etraut-openai) 
  - [#65410](https://github.com/openai/codex/pull/65410) 将 TUI 运行时的覆盖设置限定在各自的后端内 [@bc-openai](https://github.com/bc-openai) 
  - [#65420](https://github.com/openai/codex/pull/65420) 在运行跟踪记录中保留已接受的助手输出的元数据 [@maxj-oai](https://github.com/maxj-oai) 
  - [#65434](https://github.com/openai/codex/pull/65434) 要求在涉及多个环境的轮次中明确指定工具目标 [@anp-oai](https://github.com/anp-oai) 
  - [#65438](https://github.com/openai/codex/pull/65438) 在不同工作进程和派生线程之间保留面向模型的 ID 别名 [@anp-oai](https://github.com/anp-oai) 
  - [#65463](https://github.com/openai/codex/pull/65463) 让托管权限配置文件测试共用初始化逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#65469](https://github.com/openai/codex/pull/65469) 在权限配置文件加载器测试中复用 ConfigFixture [@jif-oai](https://github.com/jif-oai) 
  - [#65472](https://github.com/openai/codex/pull/65472) 从 Bazel 核心库源文件中排除配置测试夹具 [@jif-oai](https://github.com/jif-oai) 
  - [#65473](https://github.com/openai/codex/pull/65473) 在后台压缩时遵循线程的自动压缩设置 [@jif-oai](https://github.com/jif-oai) 
  - [#65479](https://github.com/openai/codex/pull/65479) 让 Guardian v3 依据原始指令判断操作是否获得授权 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65483](https://github.com/openai/codex/pull/65483) 将 TUI 配置解析测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65484](https://github.com/openai/codex/pull/65484) 将 `ConfigToml` 解析测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65486](https://github.com/openai/codex/pull/65486) 将 MCP 和权限配置文件的 TOML 测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65488](https://github.com/openai/codex/pull/65488) 将配置诊断测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65492](https://github.com/openai/codex/pull/65492) 将托管要求的单元测试移至 codex-config [@jif-oai](https://github.com/jif-oai) 
  - [#65493](https://github.com/openai/codex/pull/65493) 在 `CodexThread` 上提供启动时的工具允许列表 [@jif-oai](https://github.com/jif-oai) 
  - [#65494](https://github.com/openai/codex/pull/65494) 将配置层优先级测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65496](https://github.com/openai/codex/pull/65496) 将 macOS 托管偏好设置加载器测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65498](https://github.com/openai/codex/pull/65498) 将云端配置层测试移至 `codex-config` [@jif-oai](https://github.com/jif-oai) 
  - [#65499](https://github.com/openai/codex/pull/65499) 将配置层选择和发现测试移至 codex-config [@jif-oai](https://github.com/jif-oai) 
  - [#65500](https://github.com/openai/codex/pull/65500) 将项目信任测试移至配置加载器 [@jif-oai](https://github.com/jif-oai) 
  - [#65505](https://github.com/openai/codex/pull/65505) 将工作树钩子测试移至配置加载器所在的 crate [@jif-oai](https://github.com/jif-oai) 
  - [#65510](https://github.com/openai/codex/pull/65510) 移除配置层加载器测试中重复的初始化逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#65511](https://github.com/openai/codex/pull/65511) 将核心配置测试拆分为各有侧重的模块 [@jif-oai](https://github.com/jif-oai) 
  - [#65514](https://github.com/openai/codex/pull/65514) 按行为对核心配置测试进行分组 [@jif-oai](https://github.com/jif-oai) 
  - [#65517](https://github.com/openai/codex/pull/65517) 在 `codex-config` 中按行为组织配置测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65518](https://github.com/openai/codex/pull/65518) 在 TypeScript 轮次失败测试中等待 Codex CLI 退出 [@jif-oai](https://github.com/jif-oai) 
  - [#65520](https://github.com/openai/codex/pull/65520) 截断超出大小限制的 Guardian 频道描述 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65522](https://github.com/openai/codex/pull/65522) 在 Guardian 的例行维护中忽略未参与路由的频道描述 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65527](https://github.com/openai/codex/pull/65527) Guardian 处理路由时，如有重复的频道描述，则保留最后一条 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65531](https://github.com/openai/codex/pull/65531) 压缩审查方上下文时跳过 Guardian 历史记录检查点 [@swastik-oai](https://github.com/swastik-oai) 
  - [#65533](https://github.com/openai/codex/pull/65533) 简化配置要求和 TUI 配置的测试夹具 [@jif-oai](https://github.com/jif-oai) 
  - [#65540](https://github.com/openai/codex/pull/65540) 让核心测试共用基础配置加载器 [@jif-oai](https://github.com/jif-oai) 
  - [#65544](https://github.com/openai/codex/pull/65544) 移除重复的智能体和 MCP 配置测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65545](https://github.com/openai/codex/pull/65545) 简化权限配置文件测试的初始化逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#65550](https://github.com/openai/codex/pull/65550) 移除托管配置测试中重复的初始化逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#65551](https://github.com/openai/codex/pull/65551) 将托管多智能体技能指南与自定义模式提示保存在一起 [@rhan-oai](https://github.com/rhan-oai) 
  - [#65552](https://github.com/openai/codex/pull/65552) 将网页搜索和服务层级的配置测试参数化 [@jif-oai](https://github.com/jif-oai) 
  - [#65554](https://github.com/openai/codex/pull/65554) 合并网络权限配置测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65555](https://github.com/openai/codex/pull/65555) 通过共享测试夹具简化 MCP 配置测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65560](https://github.com/openai/codex/pull/65560) 在匹配的应用工具开始直接执行时发出轮次里程碑事件 [@akak-oai](https://github.com/akak-oai) 
  - [#65561](https://github.com/openai/codex/pull/65561) 合并键位映射和通知配置的编辑测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65562](https://github.com/openai/codex/pull/65562) 合并配置层测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65563](https://github.com/openai/codex/pull/65563) 将 `--approve-for-me` 的作用范围限定为初始对话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#65564](https://github.com/openai/codex/pull/65564) 允许按模型覆盖代码模式的工具目录格式 [@adaley-openai](https://github.com/adaley-openai) 
  - [#65569](https://github.com/openai/codex/pull/65569) 对审查方的派生线程跳过 Guardian 历史记录检查点 [@swastik-oai](https://github.com/swastik-oai) 
  - [#65570](https://github.com/openai/codex/pull/65570) 在轮次分析数据中记录请求被拒绝授权的情况 [@yuhan-oai](https://github.com/yuhan-oai) 
  - [#65571](https://github.com/openai/codex/pull/65571) 为按轮次缓存网页搜索元数据做准备 [@btraut-openai](https://github.com/btraut-openai) 
  - [#65572](https://github.com/openai/codex/pull/65572) 在首次 WebSocket 重试前等待时间较长时显示等待时长 [@gpeal](https://github.com/gpeal) 
  - [#65575](https://github.com/openai/codex/pull/65575) 移除重复的智能体配置测试 [@jif-oai](https://github.com/jif-oai) 
  - [#65577](https://github.com/openai/codex/pull/65577) 限制 Guardian 同步审查中 MCP 计划操作的数量 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#65578](https://github.com/openai/codex/pull/65578) 跟踪通过 CLI 覆盖旧版配置的使用情况 [@bc-openai](https://github.com/bc-openai) 
  - [#65580](https://github.com/openai/codex/pull/65580) 在输入变化时刷新自定义状态行，并重试读取操作 [@joesavona](https://github.com/joesavona) 
  - [#65585](https://github.com/openai/codex/pull/65585) 在 Guardian V2 WebSocket 模拟实现中忽略延迟到达的中断 [@jif-oai](https://github.com/jif-oai) 
  - [#65586](https://github.com/openai/codex/pull/65586) 支持通过 `codex exec` 以非交互方式运行云任务 [@bc-openai](https://github.com/bc-openai) 
  - [#65588](https://github.com/openai/codex/pull/65588) 为关键路径分析事件的参数派生实现 `Clone` [@akak-oai](https://github.com/akak-oai) 
  - [#65589](https://github.com/openai/codex/pull/65589) 允许在编辑图像时使用来自多个环境的参考素材 [@sayan-oai](https://github.com/sayan-oai) 
  - [#65590](https://github.com/openai/codex/pull/65590) 如果启动时的 DA1 查询超时，则在退出时读完待处理的鼠标事件报告 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65591](https://github.com/openai/codex/pull/65591) 在 TUI 侧边栏中显示更清晰的文件预览提示 [@fcoury-oai](https://github.com/fcoury-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.175.0) 

<a name="section-25"></a>

###   Codex App  26.1204   

本次更新于 12 月 8 日面向 macOS 和 Linux 发布。Windows 版随后通过 Microsoft Store 单独推送。

### 新功能

  - 在 pull request 评论中，您可以查看审查者建议替换或删除哪些行，还可以复制建议的替换内容。 
  - 对于 SSH 项目中的文件，选择 Download a copy（位于 Open 菜单中），即可将文件保存到计算机的“下载”文件夹。 
  - 如果自动审查在多次拒绝操作后结束当前轮次，Codex 会显示最后一次被阻止的操作及其原因（如有），并提供继续操作的方法。 
  - 管理员可以在受管理的设备上[禁止本地 Codex 会话](enterprise/managed-configuration.md#disable-local-codex-sessions)，也可以[禁用桌面宠物或仅禁用宠物创建功能](enterprise/managed-configuration.md#disable-codex-feature-surfaces)。 

<a name="section-26"></a>

### 性能改进和错误修复

  - 在 PDF 预览中使用 Find 不会影响当前的聊天搜索。 
  - 快速连按两次关闭快捷键时，关闭浏览器标签页后不再连带关闭应用窗口。 
  - 如果您在确认 Revert 或 Delete 操作时切换了检出目录，应用会提示您取消操作并在新的检出目录中重试。 
  - 同时开始从同一站点下载多个文件时，浏览器会沿用您之前保存的选择，不再逐个文件询问。 
  - 在 Windows 上下载文档或图片时，Save As 默认使用原始文件类型。 

<a name="section-27"></a>

###   Codex App  26.1201   

### 新功能

  - 在 Settings > Appearance > Advanced 中开启或关闭 Spell check，即可控制应用是否在草稿中为拼写错误的单词添加下划线。 
  - 审批浏览器下载请求时，选择 Allow for this site，即可以后在所有聊天中允许从该站点下载文件。如果您选择允许从所有站点下载文件，应用会要求您确认。已被屏蔽的站点仍会被屏蔽。 

### 性能改进和问题修复

  - 如果派生的聊天仍在使用已归档聊天的历史记录，应用会说明为什么暂时无法删除原始聊天。 
  - 在集成终端中向上滚动查看之前的输出时，即使有新输出，当前滚动位置也会保持不变。 
  - 恢复工作树时，应用会在 Git 检出文件的过程中显示进度。 
  - 将聊天派生到新工作树时，Codex 不再将嵌套的工作树与您的更改一并复制过去。 
  - 将关联的工作树与默认分支进行比较时，即使存在同名的本地分支，Review 也会使用远程分支。 
  - 修复了使用在适用于 Linux 的 Windows 子系统（WSL）中创建的配置文件时，Windows 应用可能无法启动的问题。 

<a name="section-28"></a>

###   Codex CLI 0.174.0   

````
$ npm install -g @openai/codex@0.174.0
````

查看详情  

## 新功能

  - 使用 `codex --cloud` 开始云端聊天，或使用 `codex resume --cloud` 重新打开已有的云端聊天。新建聊天时，可通过 `--env <ENV_ID>` 选择环境。终端还会记住您为每个项目选择的环境。（[#65063](https://github.com/openai/codex/pull/65063)、[#65033](https://github.com/openai/codex/pull/65033)） 
  - 在智能体命令中心，可以同时浏览本地任务和已连接的云任务。启用 `features.tui_workspace` 后，可以在宽屏终端中将任务列表停靠在全屏对话旁，并调整列表宽度。（[#64930](https://github.com/openai/codex/pull/64930)、[#62986](https://github.com/openai/codex/pull/62986)、[#62990](https://github.com/openai/codex/pull/62990)） 
  - 可以在聊天旁查看 `/diff`，也可以打开文件引用，查看高亮显示的全部引用行。在支持此功能的终端中，还可以直接在回复中预览 Markdown 引用的本地图片。（[#64258](https://github.com/openai/codex/pull/64258)、[#64211](https://github.com/openai/codex/pull/64211)、[#64254](https://github.com/openai/codex/pull/64254)） 
  - 在 `/config` 的 Sessions 下，可以为新聊天的推理摘要选择 Auto、Concise、Detailed 或 None。在终端中，OpenAI 模型默认使用 Auto。（[#62904](https://github.com/openai/codex/pull/62904)、[#62905](https://github.com/openai/codex/pull/62905)） 
  - 现在，在终端登录时，默认会提供 Google Cloud Vertex AI 和自定义网关的设置向导。兼容的 HTTPS 网关可以通过自身的 `/models` 端点为模型选择器提供模型列表。（[#64795](https://github.com/openai/codex/pull/64795)、[#64791](https://github.com/openai/codex/pull/64791)、[#63807](https://github.com/openai/codex/pull/63807)） 
  - `/status` 会打开带有多个选项卡的报告，显示实时用量、速率限制和当前聊天已确认的权限。可以复制单个字段或整份报告。（[#64772](https://github.com/openai/codex/pull/64772)、[#64396](https://github.com/openai/codex/pull/64396)） 

## 错误修复

  - 云端连接断开后，即使聊天记录很长，终端也能找回错过的回复、保留草稿，并等到历史记录同步完毕后再发送排队的消息。如果自动重连失败，可按 `Ctrl+R` 重试。（[#64770](https://github.com/openai/codex/pull/64770)、[#64932](https://github.com/openai/codex/pull/64932)、[#63599](https://github.com/openai/codex/pull/63599)） 
  - 多次恢复只读聊天后，只读限制仍然有效。在 Linux 和 Windows 沙盒中，即使通过符号链接或目录联接点访问同一目录，文件系统限制也仍然有效。（[#64829](https://github.com/openai/codex/pull/64829)、[#64415](https://github.com/openai/codex/pull/64415)、[#64416](https://github.com/openai/codex/pull/64416)） 
  - `codex exec` 会对新聊天使用已配置的审批设置，并在恢复或派生聊天时继承已保存的审批策略和审查者设置。需要人工审查时，它会发出警告，并拒绝需要交互式审批的请求。（[#63515](https://github.com/openai/codex/pull/63515)） 
  - 在轮次启动期间中断该轮次时，历史记录会保留已接受的提示词，仍在启动的可恢复 shell 命令也会停止。（[#63523](https://github.com/openai/codex/pull/63523)、[#64753](https://github.com/openai/codex/pull/64753)） 
  - 在将粘贴文本作为按键事件发送的终端中，粘贴多行文本时会保留换行和缩进，避免因粘贴的换行符而提前提交提示词。（[#63785](https://github.com/openai/codex/pull/63785)） 
  - 当阿拉伯语或希伯来语文本与代码、URL 或数字混排时，对话记录和恢复聊天时的预览会按正确的阅读顺序显示内容。复制时会保留原始文本。（[#63844](https://github.com/openai/codex/pull/63844)、[#63845](https://github.com/openai/codex/pull/63845)） 

## 文档

  - 随附的 MCP 状态行指南介绍了如何排列字段和徽章，以及如何为旧版客户端提供纯文本后备显示方式。（[#64814](https://github.com/openai/codex/pull/64814)） 
  - CLI 的 README 现在通过行内差异展示一项代码更改，并以并排视图预览基准测试结果。（[#63708](https://github.com/openai/codex/pull/63708)） 

## 维护更新

  - 安装或更新远程插件时，会先验证已签名归档的摘要和签名，再解压文件。（[#63487](https://github.com/openai/codex/pull/63487)、[#63489](https://github.com/openai/codex/pull/63489)） 
  - 恢复长聊天时，会分批处理历史记录分页和终端写入，减少对终端回滚缓冲区的重复重绘。（[#64005](https://github.com/openai/codex/pull/64005)、[#64204](https://github.com/openai/codex/pull/64204)） 
  - CLI 现已随附 ripgrep 16.0.0，用于文件搜索。（[#63811](https://github.com/openai/codex/pull/63811)） 

<a name="section-29"></a>

## 更改日志

完整更改日志：[https://github.com/openai/codex/compare/rust-v0.173.0...rust-v0.174.0](https://github.com/openai/codex/compare/rust-v0.173.0...rust-v0.174.0)

  - [#62863](https://github.com/openai/codex/pull/62863) 请求 Responses API 省略回显的工具目录 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62864](https://github.com/openai/codex/pull/62864) 禁用原生工具时保留智能体并发指引 [@rhan-oai](https://github.com/rhan-oai) 
  - [#62865](https://github.com/openai/codex/pull/62865) 将 Windows 沙盒所有者的恢复推迟到登录时 [@chess-oai](https://github.com/chess-oai) 
  - [#62867](https://github.com/openai/codex/pull/62867) 在 App Server 启动期间启用配置服务器 OAuth [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#62870](https://github.com/openai/codex/pull/62870) 对 TUI 的 WebRTC 调用使用运行时身份验证 [@cooper-oai](https://github.com/cooper-oai) 
  - [#62871](https://github.com/openai/codex/pull/62871) 在 App Server 的图像生成条目中保留每张图像的元数据 [@sidlak-oai](https://github.com/sidlak-oai) 
  - [#62876](https://github.com/openai/codex/pull/62876) 在刷新云端目录期间预热 MCP 服务器 [@jaychen-openai](https://github.com/jaychen-openai) 
  - [#62879](https://github.com/openai/codex/pull/62879) 允许新线程选择退出 Daybreak 传播 [@nedh-oai](https://github.com/nedh-oai) 
  - [#62882](https://github.com/openai/codex/pull/62882) 合并不同网络配置层中的托管域名规则 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62883](https://github.com/openai/codex/pull/62883) 为用户报告标注最新的推理内容移除状态 [@akira-oai](https://github.com/akira-oai) 
  - [#62884](https://github.com/openai/codex/pull/62884) 跟踪显式指定的网页搜索模式，并在 SDK 中公开 indexed 模式 [@winston-openai](https://github.com/winston-openai) 
  - [#62888](https://github.com/openai/codex/pull/62888) 为已分派的工具调用使用共享的 `ToolCallId` [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#62889](https://github.com/openai/codex/pull/62889) 计算已执行工具调用的元数据大小时避免使用临时 JSON 缓冲区 [@sebastian-oai](https://github.com/sebastian-oai) 
  - [#62893](https://github.com/openai/codex/pull/62893) 扩大通过 HTTP 发现 MCP 服务时旧版后备机制的适用范围 [@tsarlandie-oai](https://github.com/tsarlandie-oai) 
  - [#62894](https://github.com/openai/codex/pull/62894) 新增选项，允许用户主动将基于索引的网页搜索设为默认模式 [@winston-openai](https://github.com/winston-openai) 
  - [#62896](https://github.com/openai/codex/pull/62896) 允许模型目录设置初始协作指引 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62898](https://github.com/openai/codex/pull/62898) 在追踪记录中区分对话条目 ID 和 Responses ID [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#62903](https://github.com/openai/codex/pull/62903) 默认启用并发推理摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62904](https://github.com/openai/codex/pull/62904) 在 TUI 中默认使用自动推理摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62905](https://github.com/openai/codex/pull/62905) 在 `/config` 中添加推理摘要选择器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62906](https://github.com/openai/codex/pull/62906) 在 codex exec 中清楚报告通过 HTTP 连接的 MCP 服务的启动问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62931](https://github.com/openai/codex/pull/62931) 将 TUI 中复制到剪贴板的内容转发给 Rex 客户端 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62932](https://github.com/openai/codex/pull/62932) 修复推理摘要的配置查找和请求快照 [@anp-oai](https://github.com/anp-oai) 
  - [#62933](https://github.com/openai/codex/pull/62933) 在初始上下文中跳过空的权限消息 [@rhan-oai](https://github.com/rhan-oai) 
  - [#62986](https://github.com/openai/codex/pull/62986) 将智能体命令中心停靠在对话旁 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62990](https://github.com/openai/codex/pull/62990) 改进 TUI 工作空间中命令中心的导航 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63013](https://github.com/openai/codex/pull/63013) 支持 Orca 集成终端 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63022](https://github.com/openai/codex/pull/63022) 修复 TUI 的剪贴板文本回退机制，并保护待处理的粘贴操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63036](https://github.com/openai/codex/pull/63036) 补全 TUI 斜杠命令的命名设置项 [@bc-openai](https://github.com/bc-openai) 
  - [#63046](https://github.com/openai/codex/pull/63046) 在辅助函数签名更改时刷新 Code Mode 的 exec 目录 [@akira-oai](https://github.com/akira-oai) 
  - [#63047](https://github.com/openai/codex/pull/63047) 支持在对话记录中选择并复制 Markdown 块 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63054](https://github.com/openai/codex/pull/63054) 在 shell 模式下隐藏 TUI 补全弹窗 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63056](https://github.com/openai/codex/pull/63056) 保持 TUI 对话记录的选择光标可见 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63058](https://github.com/openai/codex/pull/63058) 云端回复流恢复遇到暂时性故障后仍允许重试 [@bc-openai](https://github.com/bc-openai) 
  - [#63069](https://github.com/openai/codex/pull/63069) 允许显式启用新建子智能体向用户异步发送消息的功能 [@won-openai](https://github.com/won-openai) 
  - [#63075](https://github.com/openai/codex/pull/63075) 防止 MCP 回复的 POST 请求将待处理请求标记为完成 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63077](https://github.com/openai/codex/pull/63077) 对环境启动错误复用截断逻辑 [@anp-oai](https://github.com/anp-oai) 
  - [#63085](https://github.com/openai/codex/pull/63085) 在 TUI 对话记录复制模式下保留围栏代码块的源文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63088](https://github.com/openai/codex/pull/63088) 修复根目录中的 `.codex` 为文件时关联工作树的钩子加载问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63089](https://github.com/openai/codex/pull/63089) 防止启动器恢复阻塞式输入时 TUI 在启动期间卡住 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63102](https://github.com/openai/codex/pull/63102) 在恢复会话选择器启动时显示加载指示器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63145](https://github.com/openai/codex/pull/63145) 在智能体命令中心保持任务状态可见并修复翻页问题 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63146](https://github.com/openai/codex/pull/63146) 在停靠的智能体命令中心显示任务加载进度 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63151](https://github.com/openai/codex/pull/63151) 插入 TUI 历史记录时计入宽字符导致的折行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63152](https://github.com/openai/codex/pull/63152) 在默认 TUI 会话中保留宿主终端的光标形状 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63169](https://github.com/openai/codex/pull/63169) 延长 Linux 上 48 kHz 采样率下的语音回调周期 [@bc-openai](https://github.com/bc-openai) 
  - [#63171](https://github.com/openai/codex/pull/63171) 修复新建云端会话时的账户刷新问题 [@bc-openai](https://github.com/bc-openai) 
  - [#63174](https://github.com/openai/codex/pull/63174) 将 `url` 更新至 2.5.9，将 `form_urlencoded` 更新至 1.2.3 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63175](https://github.com/openai/codex/pull/63175) 复用已通过运行时身份验证的 Responses WebSocket 连接 [@cooper-oai](https://github.com/cooper-oai) 
  - [#63176](https://github.com/openai/codex/pull/63176) 更新终端使用提示，并显示已配置的前缀键和智能体快捷键 [@bc-openai](https://github.com/bc-openai) 
  - [#63184](https://github.com/openai/codex/pull/63184) 允许 Codex 在终端侧栏中打开工作空间文件 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63188](https://github.com/openai/codex/pull/63188) 提取 TUI 侧边对话的导航提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63189](https://github.com/openai/codex/pull/63189) 扩大 TUI 侧栏选项卡关闭按钮的点击区域 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63191](https://github.com/openai/codex/pull/63191) 未收到前景色查询回复时保留终端背景色 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63192](https://github.com/openai/codex/pull/63192) 用户正在输入时推迟显示 TUI 编号问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63193](https://github.com/openai/codex/pull/63193) 回退提示词并派生对话后，丢弃 TUI 中预先键入的内容 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63194](https://github.com/openai/codex/pull/63194) 流式回答被通知打断时，在 TUI 中保留完整回答 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63195](https://github.com/openai/codex/pull/63195) TUI 使用备用屏幕时跟随 tmux 的鼠标设置更改 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63196](https://github.com/openai/codex/pull/63196) 在行内历史记录重绘完毕前保持流式输出可见 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63208](https://github.com/openai/codex/pull/63208) 为命令中心的搜索添加按创建时间排序的选项 [@bc-openai](https://github.com/bc-openai) 
  - [#63211](https://github.com/openai/codex/pull/63211) 在 TUI 中自动恢复连接已断开的云端对话 [@bc-openai](https://github.com/bc-openai) 
  - [#63218](https://github.com/openai/codex/pull/63218) 避免将轮次差异更新写入 TUI 重放缓冲区 [@dob-oai](https://github.com/dob-oai) 
  - [#63219](https://github.com/openai/codex/pull/63219) 默认排除逐条目的用量归因信息 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63233](https://github.com/openai/codex/pull/63233) 在同一帧中渲染已从缓冲区刷出的 TUI 输入 [@bc-openai](https://github.com/bc-openai) 
  - [#63235](https://github.com/openai/codex/pull/63235) 简化日志环形缓冲区的淘汰逻辑 [@bc-openai](https://github.com/bc-openai) 
  - [#63237](https://github.com/openai/codex/pull/63237) 在云端对话记录中保留提及信息 [@bc-openai](https://github.com/bc-openai) 
  - [#63241](https://github.com/openai/codex/pull/63241) 避免在插件启动时提前复制 HTTP 响应正文 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63258](https://github.com/openai/codex/pull/63258) 在断开连接的 TUI 中显示可用的斜杠命令 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#63262](https://github.com/openai/codex/pull/63262) App Server 断开连接时取消文件夹信任提示 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#63266](https://github.com/openai/codex/pull/63266) 在查找指令和技能时批量检查文件系统元数据 [@dozaki-openai](https://github.com/dozaki-openai) 
  - [#63278](https://github.com/openai/codex/pull/63278) 在 TUI 命令输出中呈现终端进度的刷新效果 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63281](https://github.com/openai/codex/pull/63281) 为目标创建指标添加推理强度标签 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63312](https://github.com/openai/codex/pull/63312) 智能体消息持久化后唤醒空闲的根线程 [@jif-oai](https://github.com/jif-oai) 
  - [#63317](https://github.com/openai/codex/pull/63317) 在 Cargo 和 Bazel 锁文件中将 `cookie` 从 0.18.1 升级至 0.18.3 [@jif-oai](https://github.com/jif-oai) 
  - [#63320](https://github.com/openai/codex/pull/63320) 在远程压缩期间保留结构化输出格式 [@jif-oai](https://github.com/jif-oai) 
  - [#63327](https://github.com/openai/codex/pull/63327) 在 Guardian V3 准备审查时记录探测结果 [@jif-oai](https://github.com/jif-oai) 
  - [#63329](https://github.com/openai/codex/pull/63329) 使用 Box 封装运行时注册的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63331](https://github.com/openai/codex/pull/63331) 使用 Box 封装打开共享 SQLite 连接池的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63332](https://github.com/openai/codex/pull/63332) 对刷新 ChatGPT 令牌的 Future 执行类型擦除 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63333](https://github.com/openai/codex/pull/63333) 使用 Box 封装会话启动清理操作的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63336](https://github.com/openai/codex/pull/63336) 让各调用方复用轮询配置加载 Future 的代码 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63343](https://github.com/openai/codex/pull/63343) 在技能创建工具中使用 UTF-8 读写文件 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63344](https://github.com/openai/codex/pull/63344) 使用 Box 封装 MCP 会话恢复的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63348](https://github.com/openai/codex/pull/63348) 就地刷新托管的 MCP 要求 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#63351](https://github.com/openai/codex/pull/63351) 在客户端被释放时中止远程 App Server 工作任务 [@jif-oai](https://github.com/jif-oai) 
  - [#63352](https://github.com/openai/codex/pull/63352) 保持 `TuiKeymap::clone` 为非内联实现 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63353](https://github.com/openai/codex/pull/63353) 在不同连接路径之间复用建立 WebSocket 连接的 Future 代码 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63354](https://github.com/openai/codex/pull/63354) 向原生智能体投递已分离的消息板通知 [@jif-oai](https://github.com/jif-oai) 
  - [#63356](https://github.com/openai/codex/pull/63356) 使用 Box 封装 MCP 传输设置和初始化重试的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63357](https://github.com/openai/codex/pull/63357) 将 Guardian 订阅限定于活跃的审查者 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63361](https://github.com/openai/codex/pull/63361) 在根线程重新加载后继续投递 Guardian v3 审查证据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63363](https://github.com/openai/codex/pull/63363) 在重试审批审查前刷新 Guardian v3 的证据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63364](https://github.com/openai/codex/pull/63364) 从 Guardian 的审查证据中排除用户的图像附件 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63365](https://github.com/openai/codex/pull/63365) 在命令启动被中断时清理网络审批记录 [@jif-oai](https://github.com/jif-oai) 
  - [#63368](https://github.com/openai/codex/pull/63368) 在 Guardian 的审查上下文中纳入已完成的音频转录 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#63376](https://github.com/openai/codex/pull/63376) 允许在 `spawn_agent` 中为每个子智能体单独设置服务层级 [@chess-oai](https://github.com/chess-oai) 
  - [#63377](https://github.com/openai/codex/pull/63377) 修复出现未知设置后项目配置的诊断信息 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63381](https://github.com/openai/codex/pull/63381) 在旧版远程压缩中省略最终回答的模式 [@jif-oai](https://github.com/jif-oai) 
  - [#63382](https://github.com/openai/codex/pull/63382) 避免在 `thread/fork` 中克隆轮次历史记录 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63386](https://github.com/openai/codex/pull/63386) 在远程差异视图中保留默认分支名称中的斜杠 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63388](https://github.com/openai/codex/pull/63388) 支持在 TUI 侧栏预览中显示和复制文件路径 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63390](https://github.com/openai/codex/pull/63390) 在线程回退后应用当前的审批审查者策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#63392](https://github.com/openai/codex/pull/63392) 移除针对已禁用应用提及弹窗的测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63393](https://github.com/openai/codex/pull/63393) 整合 Responses WebSocket 流式传输的测试用例 [@jif-oai](https://github.com/jif-oai) 
  - [#63396](https://github.com/openai/codex/pull/63396) 移除针对默认协作模式的冗余 TUI 测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63397](https://github.com/openai/codex/pull/63397) 移除重复的 MCP HTTP 响应大小限制测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63398](https://github.com/openai/codex/pull/63398) 整合 Responses WebSocket v2 的续接测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63400](https://github.com/openai/codex/pull/63400) 为本地 `/diff` 使用会话权限配置文件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63401](https://github.com/openai/codex/pull/63401) 移除空插件列表渲染测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63404](https://github.com/openai/codex/pull/63404) 移除重复的旧版 MCP HTTP 响应大小测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63406](https://github.com/openai/codex/pull/63406) 为单一信号导出提供专用的阻塞式 OTLP/HTTP 提供程序 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63408](https://github.com/openai/codex/pull/63408) 移除 App Server 中仅用于测试的线程摘要辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#63409](https://github.com/openai/codex/pull/63409) 移除冗余的 Responses WebSocket v2 beta 请求头测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63414](https://github.com/openai/codex/pull/63414) 移除针对空预览的 rollout 摘要测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63415](https://github.com/openai/codex/pull/63415) 启动被中断时终止尚未注册的 exec 进程 [@jif-oai](https://github.com/jif-oai) 
  - [#63419](https://github.com/openai/codex/pull/63419) 在 TUI 连接状态更改时保留选中的斜杠命令 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#63422](https://github.com/openai/codex/pull/63422) 测试转换已存储线程时的子智能体元数据 [@jif-oai](https://github.com/jif-oai) 
  - [#63423](https://github.com/openai/codex/pull/63423) 从 TUI 回溯逻辑中移除仅用于测试的智能体消息分组 [@jif-oai](https://github.com/jif-oai) 
  - [#63427](https://github.com/openai/codex/pull/63427) 提高 Codex 测试在不同环境中的可移植性 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#63428](https://github.com/openai/codex/pull/63428) 在 `/compact` 被拒绝时让当前轮次继续运行 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#63433](https://github.com/openai/codex/pull/63433) 移除 TUI 中仅用于测试的 MCP 清单转换逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#63438](https://github.com/openai/codex/pull/63438) 通过 Codex 的 HTTP 客户端发送 Statsig 请求 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#63440](https://github.com/openai/codex/pull/63440) 推迟到首次搜索时再为工具搜索建立索引 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#63441](https://github.com/openai/codex/pull/63441) 让 TUI 事件接收器与各自的线程保持关联 [@bc-openai](https://github.com/bc-openai) 
  - [#63444](https://github.com/openai/codex/pull/63444) 在 TUI 对话记录中解析子智能体昵称 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63445](https://github.com/openai/codex/pull/63445) 在终端字符单元大小不同时保持 TUI 标志的宽高比 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63446](https://github.com/openai/codex/pull/63446) 在本地线程转换过程中避免不必要的克隆 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63448](https://github.com/openai/codex/pull/63448) 在 Codex 后端客户端中添加 Statsig 引导初始化逻辑 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#63454](https://github.com/openai/codex/pull/63454) 在 Code Mode 会话恢复测试中处理 TCP 连接重置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63456](https://github.com/openai/codex/pull/63456) 在 NFS 上推迟分页线程历史记录的更新 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#63458](https://github.com/openai/codex/pull/63458) 避免在发送实时对话事件之前克隆事件 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63460](https://github.com/openai/codex/pull/63460) 在应用补丁时避免重复复制缓冲区 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63461](https://github.com/openai/codex/pull/63461) 请求省略初步推理内容的密文 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63462](https://github.com/openai/codex/pull/63462) 支持在远程 exec 中覆盖模型和推理强度设置 [@jgrodman-arch](https://github.com/jgrodman-arch) 
  - [#63468](https://github.com/openai/codex/pull/63468) 即使未设置全局默认值，也按显式设置禁用插件 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#63471](https://github.com/openai/codex/pull/63471) 有活跃控制器时加快远程控制重连 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#63473](https://github.com/openai/codex/pull/63473) 加载托管策略时复用配置服务器的发现结果 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#63474](https://github.com/openai/codex/pull/63474) 支持 MCP 会话启动钩子提供的加密上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#63475](https://github.com/openai/codex/pull/63475) 跟踪刷新云端目录期间获取锁的过程 [@jaychen-openai](https://github.com/jaychen-openai) 
  - [#63476](https://github.com/openai/codex/pull/63476) 在本地托管要求中加入网关注册 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#63479](https://github.com/openai/codex/pull/63479) 默认从 Responses 流式增量中排除序列号 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63484](https://github.com/openai/codex/pull/63484) 为插件归档验证 crate 搭建基础结构 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63487](https://github.com/openai/codex/pull/63487) 为 Plugin Service 归档添加签名验证 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63489](https://github.com/openai/codex/pull/63489) 在解压前验证已签名的远程插件归档 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63490](https://github.com/openai/codex/pull/63490) 缓存 Plugin Service 的签名密钥，用于验证归档 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63491](https://github.com/openai/codex/pull/63491) 合并并发的插件签名密钥获取请求 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63497](https://github.com/openai/codex/pull/63497) 通过 Unix 套接字连接 Codex Desktop MCP [@btraut-openai](https://github.com/btraut-openai) 
  - [#63513](https://github.com/openai/codex/pull/63513) 指示 Guardian 在首次作出判定前阅读用户指令 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63514](https://github.com/openai/codex/pull/63514) 为自动审批预热 Guardian v3 根审查者 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63515](https://github.com/openai/codex/pull/63515) 在 `codex exec` 中遵循已配置和已保存的审批设置 [@bc-openai](https://github.com/bc-openai) 
  - [#63516](https://github.com/openai/codex/pull/63516) 避免因 TUI 无法写入恢复诊断信息而触发 panic [@etraut-openai](https://github.com/etraut-openai) 
  - [#63520](https://github.com/openai/codex/pull/63520) 等待取得前台终端控制权后再恢复 TUI [@etraut-openai](https://github.com/etraut-openai) 
  - [#63523](https://github.com/openai/codex/pull/63523) 在轮次准备过程被中断时保留已接受的提示词 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63525](https://github.com/openai/codex/pull/63525) 要求线程存储提供会话模型 ID 存储 [@anp-oai](https://github.com/anp-oai) 
  - [#63527](https://github.com/openai/codex/pull/63527) 对远程插件归档验证执行端到端测试 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63528](https://github.com/openai/codex/pull/63528) 使用限定作用域的签名密钥验证评测插件归档 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#63532](https://github.com/openai/codex/pull/63532) 允许扩展程序为 MCP 服务器逐请求提供身份验证信息 [@zeno-oai](https://github.com/zeno-oai) 
  - [#63533](https://github.com/openai/codex/pull/63533) 根据 Responses WebSocket 握手信息刷新模型目录 [@kennyyi-oai](https://github.com/kennyyi-oai) 
  - [#63537](https://github.com/openai/codex/pull/63537) 回收已空闲 5 秒的本地 Code Mode 宿主进程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63540](https://github.com/openai/codex/pull/63540) 移除 Code Mode 输出中重复的 MCP 后备文本 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63544](https://github.com/openai/codex/pull/63544) 在无图形界面的 Linux 环境中避免弹出密钥环解锁提示 [@zm-oai](https://github.com/zm-oai) 
  - [#63545](https://github.com/openai/codex/pull/63545) 在通过 TUI 编辑器发起的轮次中报告工作空间类型 [@marksteinbrick-oai](https://github.com/marksteinbrick-oai) 
  - [#63553](https://github.com/openai/codex/pull/63553) 在 TUI 模型选择器中使用当前线程的提供商 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#63563](https://github.com/openai/codex/pull/63563) 调用方不再持有未经修改的提示词图像缓冲区时释放缓冲区 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63588](https://github.com/openai/codex/pull/63588) 避免部分能力测试中出现 exec-server 端口竞争 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63589](https://github.com/openai/codex/pull/63589) 将 `resume --approve-for-me` 的作用范围限定于初始对话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63593](https://github.com/openai/codex/pull/63593) 从 App Server 移除旧版线程摘要测试辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#63594](https://github.com/openai/codex/pull/63594) 在 Code Mode 中添加可主动启用的延迟图像生成功能 [@verma-oai](https://github.com/verma-oai) 
  - [#63599](https://github.com/openai/codex/pull/63599) 允许用户在 TUI 重连失败后按 Ctrl+R 重试 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#63603](https://github.com/openai/codex/pull/63603) 通过 App Server 的 rollout 路径测试线程预览 [@jif-oai](https://github.com/jif-oai) 
  - [#63604](https://github.com/openai/codex/pull/63604) 移除自定义 MCP 工具审批优先级测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63605](https://github.com/openai/codex/pull/63605) 移除仅用于测试的插件指引渲染器 [@jif-oai](https://github.com/jif-oai) 
  - [#63613](https://github.com/openai/codex/pull/63613) 分别报告各 MCP 服务器的启动耗时 [@jonluca](https://github.com/jonluca) 
  - [#63614](https://github.com/openai/codex/pull/63614) 简化插件 MCP 审批策略测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63618](https://github.com/openai/codex/pull/63618) 在 Linux 沙盒中将 `etherparse` 升级至 0.21.1 [@jif-oai](https://github.com/jif-oai) 
  - [#63619](https://github.com/openai/codex/pull/63619) 移除针对 `/mcp` 敏感信息遮蔽功能的 TUI 快照测试 [@jif-oai](https://github.com/jif-oai) 
  - [#63621](https://github.com/openai/codex/pull/63621) 允许在消息板保持连接时卸载空闲子线程 [@jif-oai](https://github.com/jif-oai) 
  - [#63635](https://github.com/openai/codex/pull/63635) 在插件缓存中测试插件 MCP 工具的审批覆盖设置 [@jif-oai](https://github.com/jif-oai) 
  - [#63639](https://github.com/openai/codex/pull/63639) 移除仅用于测试的旧版 `/mcp` 渲染器 [@jif-oai](https://github.com/jif-oai) 
  - [#63641](https://github.com/openai/codex/pull/63641) 通过 App Server 转发内存消息板的通知 [@jif-oai](https://github.com/jif-oai) 
  - [#63647](https://github.com/openai/codex/pull/63647) 随 MCP 连接尝试结果返回启动耗时信息 [@jif-oai](https://github.com/jif-oai) 
  - [#63648](https://github.com/openai/codex/pull/63648) 移除未使用的智能体扩展 crate [@jif-oai](https://github.com/jif-oai) 
  - [#63649](https://github.com/openai/codex/pull/63649) 将待处理的原生智能体调用作为 Guardian 审批请求提交 [@jif-oai](https://github.com/jif-oai) 
  - [#63652](https://github.com/openai/codex/pull/63652) 从 rollout 中移除未使用的 SQLite 线程列表辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#63654](https://github.com/openai/codex/pull/63654) 允许在 Guardian 审查请求中显式指定工具调用 [@swastik-oai](https://github.com/swastik-oai) 
  - [#63655](https://github.com/openai/codex/pull/63655) 更新线程元数据和目标时避免查询模型 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63660](https://github.com/openai/codex/pull/63660) 移除未使用的 `codex-utils-readiness` crate [@jif-oai](https://github.com/jif-oai) 
  - [#63661](https://github.com/openai/codex/pull/63661) 从 TUI 移除不执行任何操作的速率限制轮询钩子 [@jif-oai](https://github.com/jif-oai) 
  - [#63664](https://github.com/openai/codex/pull/63664) 修复统一 exec 输出关闭时的竞态问题 [@jif-oai](https://github.com/jif-oai) 
  - [#63666](https://github.com/openai/codex/pull/63666) 在抑制流式传输时等到响应完成后再解析响应条目 [@jif-oai](https://github.com/jif-oai) 
  - [#63667](https://github.com/openai/codex/pull/63667) 从协议事件中排除被拒绝的音频文件 ID [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#63668](https://github.com/openai/codex/pull/63668) 调整远程 MCP 超时测试，使其在发现阶段超时 [@jif-oai](https://github.com/jif-oai) 
  - [#63669](https://github.com/openai/codex/pull/63669) 移除未使用的 HTTP 客户端 API [@jif-oai](https://github.com/jif-oai) 
  - [#63673](https://github.com/openai/codex/pull/63673) 按根线程批量处理 Guardian 审查历史的截止位置 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63675](https://github.com/openai/codex/pull/63675) 等待未完成的历史记录写入结束后再执行 Guardian v3 审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63677](https://github.com/openai/codex/pull/63677) 修复智能体中心的 Home 和 End 键导航 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63678](https://github.com/openai/codex/pull/63678) 移除未使用的按智能体路径查找新建线程的逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#63682](https://github.com/openai/codex/pull/63682) 移除未使用的核心配置加载包装函数 [@jif-oai](https://github.com/jif-oai) 
  - [#63683](https://github.com/openai/codex/pull/63683) 确保沙盒重试使用经审查的对应权限 [@jif-oai](https://github.com/jif-oai) 
  - [#63692](https://github.com/openai/codex/pull/63692) 移除未使用的独立连接器列表辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#63693](https://github.com/openai/codex/pull/63693) 在调用方被取消时保留 Guardian 审查证据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63695](https://github.com/openai/codex/pull/63695) 测量 `exec_command` 首次收集输出的耗时 [@jif-oai](https://github.com/jif-oai) 
  - [#63701](https://github.com/openai/codex/pull/63701) 在 TUI 确认界面中显示 URL 引导式提取说明 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63708](https://github.com/openai/codex/pull/63708) 更新 README 中的 Codex CLI 截图 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63710](https://github.com/openai/codex/pull/63710) 在 SSH 未传递 `COLORTERM` 时检测 Ghostty 的真彩色支持 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63711](https://github.com/openai/codex/pull/63711) 将沙盒的 CA 访问权限绑定到已准备好的托管代理路由 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#63719](https://github.com/openai/codex/pull/63719) 跟踪派生线程时的历史记录准备过程及父子关系的持久化 [@bromano-oai](https://github.com/bromano-oai) 
  - [#63727](https://github.com/openai/codex/pull/63727) 移除图像生成扩展程序对 `codex-core` 的依赖 [@jif-oai](https://github.com/jif-oai) 
  - [#63729](https://github.com/openai/codex/pull/63729) 让终端宠物动画与任务状态保持同步 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63730](https://github.com/openai/codex/pull/63730) 允许通过 Code Mode 向用户异步发送消息 [@surajs-oai](https://github.com/surajs-oai) 
  - [#63735](https://github.com/openai/codex/pull/63735) 对内存中的模型目录字符串去重 [@anp-oai](https://github.com/anp-oai) 
  - [#63736](https://github.com/openai/codex/pull/63736) 当 Stop 钩子让轮次继续运行时，恢复 TUI 的 Working 指示器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63740](https://github.com/openai/codex/pull/63740) 在 VS Code 开发容器中优先通过终端写入剪贴板 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63741](https://github.com/openai/codex/pull/63741) 无法确定终端背景色时为编辑器添加边框 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63742](https://github.com/openai/codex/pull/63742) Guardian 审查托管智能体时使用根线程证据 [@rhan-oai](https://github.com/rhan-oai) 
  - [#63743](https://github.com/openai/codex/pull/63743) 在适用读取拒绝规则时审查已保存的 exec 提权请求 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#63748](https://github.com/openai/codex/pull/63748) 修复 TUI 嵌套行中的空行和背景问题 [@joesavona](https://github.com/joesavona) 
  - [#63752](https://github.com/openai/codex/pull/63752) 为自定义状态行添加垂直布局 [@joesavona](https://github.com/joesavona) 
  - [#63755](https://github.com/openai/codex/pull/63755) 在自定义状态行中支持行内代码 [@joesavona](https://github.com/joesavona) 
  - [#63757](https://github.com/openai/codex/pull/63757) 支持在状态行文本中保留空白字符 [@joesavona](https://github.com/joesavona) 
  - [#63758](https://github.com/openai/codex/pull/63758) 支持搜索用户消息中的行内链接文本 [@btraut-openai](https://github.com/btraut-openai) 
  - [#63762](https://github.com/openai/codex/pull/63762) 为 Statsig 求值添加进程级运行时 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#63766](https://github.com/openai/codex/pull/63766) 在 Code Mode 中支持动态工具返回结构化结果 [@bz-oai](https://github.com/bz-oai) 
  - [#63767](https://github.com/openai/codex/pull/63767) 提高 Code Mode 的 panic 和进程指标测试的稳定性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63769](https://github.com/openai/codex/pull/63769) 在对话的世界状态中跟踪额外上下文 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63770](https://github.com/openai/codex/pull/63770) 在记录的 Guardian 审查中纳入父线程证据 [@rjmarsan](https://github.com/rjmarsan) 
  - [#63773](https://github.com/openai/codex/pull/63773) 提高 Bazel Rust 测试在不同 Linux 环境中的可移植性 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#63774](https://github.com/openai/codex/pull/63774) 在自动继续执行目标时保留 Daybreak 选择 [@eagle-oai](https://github.com/eagle-oai) 
  - [#63775](https://github.com/openai/codex/pull/63775) 要求 Linux 沙盒代理桥接具备端口授权 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#63780](https://github.com/openai/codex/pull/63780) 支持在 Codex 核心中主动启用 Statsig 初始化 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#63781](https://github.com/openai/codex/pull/63781) 在启动期间的多次读取之间复用配置服务器 OAuth 发现结果 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 
  - [#63782](https://github.com/openai/codex/pull/63782) 当 MCP 回复遇到已过期的 HTTP 会话时执行恢复 [@teddywyly-oai](https://github.com/teddywyly-oai) 
  - [#63784](https://github.com/openai/codex/pull/63784) 防止 TUI 在接受用户的追加指示后意外中断 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63785](https://github.com/openai/codex/pull/63785) 在缺少括号粘贴标记时保留粘贴文本的多行格式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63786](https://github.com/openai/codex/pull/63786) 在 TUI 工作空间分隔线上显示调整大小的光标 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63788](https://github.com/openai/codex/pull/63788) 在全屏对话记录中默认折叠轮次详情 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63789](https://github.com/openai/codex/pull/63789) 整合 TUI 中的终端能力信息 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63790](https://github.com/openai/codex/pull/63790) 集中处理 TUI 中与终端能力有关的判断 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63793](https://github.com/openai/codex/pull/63793) 在 TUI 中集中管理终端兼容性策略 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63797](https://github.com/openai/codex/pull/63797) 在终端能力模块中集中处理 TUI 的剪贴板判断逻辑 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63801](https://github.com/openai/codex/pull/63801) 集中检查 TUI 的图像支持能力 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63802](https://github.com/openai/codex/pull/63802) 在 TUI 中集中检查终端能力 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63806](https://github.com/openai/codex/pull/63806) 加强插件市场的 SSH 主机检查 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#63807](https://github.com/openai/codex/pull/63807) 支持从 HTTPS 网关发现模型目录 [@smurching-oai](https://github.com/smurching-oai) 
  - [#63808](https://github.com/openai/codex/pull/63808) 修复启动和刷新时的 API 工作负载身份验证问题 [@cooper-oai](https://github.com/cooper-oai) 
  - [#63809](https://github.com/openai/codex/pull/63809) 在继续执行当前目标时保留已保存的 Daybreak 选择 [@jamy-OAI](https://github.com/jamy-OAI) 
  - [#63810](https://github.com/openai/codex/pull/63810) Codex 语音聊天使用 ChatGPT 账户偏好设置 [@jacksonmoody-oai](https://github.com/jacksonmoody-oai) 
  - [#63811](https://github.com/openai/codex/pull/63811) 将随附的 ripgrep 更新至 16.0.0 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63821](https://github.com/openai/codex/pull/63821) 允许为共享 MCP REPL 服务器设置固定启动目录 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63832](https://github.com/openai/codex/pull/63832) 没有指标客户端时跳过影子技能选择 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63834](https://github.com/openai/codex/pull/63834) 在动态技能选择过程中减少 n-gram 内存分配 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63837](https://github.com/openai/codex/pull/63837) 在 Guardian 审查分析中记录根轮次 ID [@eddie-openai](https://github.com/eddie-openai) 
  - [#63838](https://github.com/openai/codex/pull/63838) 让 TUI 显示当前线程所用提供商的速率限制 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63843](https://github.com/openai/codex/pull/63843) 将每个附加上下文值的上限提高至 10,000 个 Token [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#63844](https://github.com/openai/codex/pull/63844) 在不原生支持双向文本排序的终端中正确渲染对话记录中的双向文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63845](https://github.com/openai/codex/pull/63845) 在全屏对话记录中渲染双向文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63877](https://github.com/openai/codex/pull/63877) 在 `/status` 中显示配额方案 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63886](https://github.com/openai/codex/pull/63886) 在回答审核过程中传递提示词的身心健康评估结果 [@psachdeva-oai](https://github.com/psachdeva-oai) 
  - [#63887](https://github.com/openai/codex/pull/63887) 等待子智能体对话记录就绪后再启用侧栏选择 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63888](https://github.com/openai/codex/pull/63888) 修复 Windows 上粘贴打包位图的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63889](https://github.com/openai/codex/pull/63889) 在远程 apply_patch 轮次差异测试中隔离 Git 代码仓库发现过程 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63894](https://github.com/openai/codex/pull/63894) 在 PTY 附加测试中持续读取标准输出直至关闭 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63896](https://github.com/openai/codex/pull/63896) 同时发布进程退出状态和退出码 [@jif-oai](https://github.com/jif-oai) 
  - [#63897](https://github.com/openai/codex/pull/63897) 将插件技能命名空间解析移入技能加载器 [@jif-oai](https://github.com/jif-oai) 
  - [#63898](https://github.com/openai/codex/pull/63898) 移除 App Server 传输层在生产环境中对 `codex-core` 的依赖 [@jif-oai](https://github.com/jif-oai) 
  - [#63922](https://github.com/openai/codex/pull/63922) 支持为 MCP 钩子配置上下文溢写阈值 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63926](https://github.com/openai/codex/pull/63926) 在 Guardian 审查中将子智能体的加密回复作为证据 [@jif-oai](https://github.com/jif-oai) 
  - [#63929](https://github.com/openai/codex/pull/63929) 从 `codex-tools` 中移除连接器依赖 [@jif-oai](https://github.com/jif-oai) 
  - [#63937](https://github.com/openai/codex/pull/63937) 仅在 Windows 上保留沙盒对 `codex-otel` 的依赖 [@jif-oai](https://github.com/jif-oai) 
  - [#63940](https://github.com/openai/codex/pull/63940) 无关上下文更新后保持 Guardian V3 判定有效 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63941](https://github.com/openai/codex/pull/63941) 允许 Guardian V3 在证据尚待路由时审查操作 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63942](https://github.com/openai/codex/pull/63942) 移除未使用的 Guardian 证据写入确认 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63948](https://github.com/openai/codex/pull/63948) 对已关联的 Guardian V3 审查执行重置检查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63949](https://github.com/openai/codex/pull/63949) 为 Guardian V3 添加可主动启用的影子审查接收机制 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63986](https://github.com/openai/codex/pull/63986) 从代理 crate 中提取共享的网络策略类型 [@jif-oai](https://github.com/jif-oai) 
  - [#63987](https://github.com/openai/codex/pull/63987) 增强 Guardian v2 托管消息传递测试的健壮性 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#63988](https://github.com/openai/codex/pull/63988) 恢复自动审查时重新启动 Guardian v3 的影子审查接收机制 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63989](https://github.com/openai/codex/pull/63989) 结果延迟到达时保持 TUI 工具分组相互独立 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63990](https://github.com/openai/codex/pull/63990) 为 App Server 的线程元数据使用轻量级设置 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63992](https://github.com/openai/codex/pull/63992) 对宠物图像的每个数据块都抑制 Kitty 图形协议应答 [@etraut-openai](https://github.com/etraut-openai) 
  - [#63993](https://github.com/openai/codex/pull/63993) 移除技能排名的影子实验 [@jif-oai](https://github.com/jif-oai) 
  - [#63994](https://github.com/openai/codex/pull/63994) 在读取并修复 rollout 数据时避免克隆线程元数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#63995](https://github.com/openai/codex/pull/63995) Guardian 策略更改审批审查者时通知扩展程序 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#63996](https://github.com/openai/codex/pull/63996) 修复对话记录浮层中的剪贴板通知 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63997](https://github.com/openai/codex/pull/63997) 提高拖动 TUI 工作空间分隔线时的响应速度 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63998](https://github.com/openai/codex/pull/63998) 重放 TUI 线程时跳过推理强度动画 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#63999](https://github.com/openai/codex/pull/63999) 终端获得焦点时保留侧栏点击事件 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64000](https://github.com/openai/codex/pull/64000) 在子线程关闭时跳过 `SessionEnd` 钩子 [@jif-oai](https://github.com/jif-oai) 
  - [#64001](https://github.com/openai/codex/pull/64001) 在 Codex 的各种启动模式下初始化 Statsig 功能开关 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#64002](https://github.com/openai/codex/pull/64002) 在挂起与启动并发发生时保留轮次的初始输入 [@jif-oai](https://github.com/jif-oai) 
  - [#64003](https://github.com/openai/codex/pull/64003) 允许调用方从日志中隐去编码后的 JSON 请求正文 [@jif-oai](https://github.com/jif-oai) 
  - [#64004](https://github.com/openai/codex/pull/64004) 更新 TUI 线程重放快照，使其包含编辑器边框 [@jif-oai](https://github.com/jif-oai) 
  - [#64005](https://github.com/openai/codex/pull/64005) 在补载历史记录时分批重放终端原生回滚缓冲区的内容 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64006](https://github.com/openai/codex/pull/64006) 将 Bazel 的 `zstd` 依赖更新至 1.6.0 [@cayoub-oai](https://github.com/cayoub-oai) 
  - [#64007](https://github.com/openai/codex/pull/64007) 为状态行文本块添加 `maxLines` [@joesavona](https://github.com/joesavona) 
  - [#64008](https://github.com/openai/codex/pull/64008) 为自定义状态行添加可指定方向的 `box` 元素 [@joesavona](https://github.com/joesavona) 
  - [#64009](https://github.com/openai/codex/pull/64009) 为自定义状态行布局添加弹性间隔元素 [@joesavona](https://github.com/joesavona) 
  - [#64010](https://github.com/openai/codex/pull/64010) 为自定义状态行添加行内徽章 [@joesavona](https://github.com/joesavona) 
  - [#64011](https://github.com/openai/codex/pull/64011) 在 HTTP 恢复期间清理已弃用的 MCP 会话 [@teddywyly-oai](https://github.com/teddywyly-oai) 
  - [#64012](https://github.com/openai/codex/pull/64012) 将环境选择测试移至独立文件 [@sayan-oai](https://github.com/sayan-oai) 
  - [#64013](https://github.com/openai/codex/pull/64013) 在 Windows PowerShell 钩子中保留原生退出码 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64014](https://github.com/openai/codex/pull/64014) 在 TUI 中显示会话查找错误 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64015](https://github.com/openai/codex/pull/64015) 在 TUI 中显示后台命令的启动情况及延迟到达的结果 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64016](https://github.com/openai/codex/pull/64016) 在发布构建中随附 Statsig 客户端密钥 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#64018](https://github.com/openai/codex/pull/64018) 在 TUI 流式输出期间保持中断操作说明可见 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64023](https://github.com/openai/codex/pull/64023) 在 TUI 中支持数值类型的 MCP 引导式提取字段 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64024](https://github.com/openai/codex/pull/64024) 显示当前焦点窗格适用的 TUI 快捷键提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64025](https://github.com/openai/codex/pull/64025) 根据焦点和输入显示适用的命令中心快捷键 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64026](https://github.com/openai/codex/pull/64026) 在 TUI 中显示未指定目标的子智能体等待操作的状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64052](https://github.com/openai/codex/pull/64052) 在发现能力时遵循每个执行器各自的插件设置 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#64053](https://github.com/openai/codex/pull/64053) 将 TUI 侧栏输入路由提取为独立模块 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64054](https://github.com/openai/codex/pull/64054) 重构 TUI 侧栏选择器的输入处理逻辑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64055](https://github.com/openai/codex/pull/64055) 支持使用鼠标隐藏和恢复 TUI 侧栏 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64058](https://github.com/openai/codex/pull/64058) 修复 Unicode 模糊匹配和斜杠命令弹窗激活问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64067](https://github.com/openai/codex/pull/64067) 修复 TUI 流式预览中对代码围栏的跟踪 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64069](https://github.com/openai/codex/pull/64069) 防止 Kitty 宠物动画在 tmux 中闪烁 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64071](https://github.com/openai/codex/pull/64071) 相对于文件搜索根目录解析 TUI 图像附件路径 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64128](https://github.com/openai/codex/pull/64128) 测试托管根轮次在准备智能体名单之前挂起的情况 [@jif-oai](https://github.com/jif-oai) 
  - [#64152](https://github.com/openai/codex/pull/64152) 在 Statsig 启动测试的清理阶段释放子会话 [@jif-oai](https://github.com/jif-oai) 
  - [#64157](https://github.com/openai/codex/pull/64157) 使用 Guardian V3 评估已记录的工具调用 [@swastik-oai](https://github.com/swastik-oai) 
  - [#64159](https://github.com/openai/codex/pull/64159) 简化工具执行器的生命周期 [@jif-oai](https://github.com/jif-oai) 
  - [#64160](https://github.com/openai/codex/pull/64160) 在 Guardian 对话记录中验证人工审批的来源 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#64164](https://github.com/openai/codex/pull/64164) 为 workspace-write 配置文件添加精简的文件系统上下文 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#64166](https://github.com/openai/codex/pull/64166) 限制 Guardian v3 影子消息板存储的证据量 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64179](https://github.com/openai/codex/pull/64179) 测试 MCP 消息板的通知投递，并记录其行为 [@jif-oai](https://github.com/jif-oai) 
  - [#64184](https://github.com/openai/codex/pull/64184) 为 Statsig 更新和求值添加指标 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#64187](https://github.com/openai/codex/pull/64187) 从根线程配置 Guardian V3 影子审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64192](https://github.com/openai/codex/pull/64192) 在 Wayland 会话中支持 PRIMARY 选区 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64193](https://github.com/openai/codex/pull/64193) 即使中间的推理内容被隐藏，也保持 TUI 工具调用的分组 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64195](https://github.com/openai/codex/pull/64195) 在 Apple 终端重绘时保留 TUI 行底色 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64199](https://github.com/openai/codex/pull/64199) 修复历史记录仅部分加载时 TUI 中的提示词编辑问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64202](https://github.com/openai/codex/pull/64202) 使 TUI 中推理标题之间的切换更平滑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64204](https://github.com/openai/codex/pull/64204) 插入 TUI 历史记录时批量写入终端 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64207](https://github.com/openai/codex/pull/64207) 支持在 TUI 回滚模式下保存侧边聊天并循环切换 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64211](https://github.com/openai/codex/pull/64211) 支持在 TUI 中打开文件并高亮显示指定行范围 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64214](https://github.com/openai/codex/pull/64214) 修复模糊文件搜索中的 Unicode 高亮显示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64219](https://github.com/openai/codex/pull/64219) 点击空白区域时将焦点移至侧栏选择器 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64221](https://github.com/openai/codex/pull/64221) 避免因 MCP 启动而将 TUI 显示为工作中 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64230](https://github.com/openai/codex/pull/64230) 在 TUI 中仅渲染一次相匹配的文件链接文本 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64232](https://github.com/openai/codex/pull/64232) 整合 TUI 测试并清理快照 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64235](https://github.com/openai/codex/pull/64235) 修复终端界面中的 `fd` 搜索摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64236](https://github.com/openai/codex/pull/64236) 在 TUI 恢复时清除过时的轮次和审查状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64253](https://github.com/openai/codex/pull/64253) 支持使用工作空间快捷键恢复隐藏的侧栏 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64254](https://github.com/openai/codex/pull/64254) 在 TUI 回复中以行内方式显示 Markdown 引用的本地图片 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64256](https://github.com/openai/codex/pull/64256) 在禁用动画时保持 TUI 状态计时器运行 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64258](https://github.com/openai/codex/pull/64258) 在 TUI 侧栏选项卡中打开 `/diff` [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64259](https://github.com/openai/codex/pull/64259) 在后台解析命令中心的工作树分组 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64310](https://github.com/openai/codex/pull/64310) 修复托管子智能体的生命周期钩子分派问题 [@jif-oai](https://github.com/jif-oai) 
  - [#64324](https://github.com/openai/codex/pull/64324) 在构建请求前计算 Responses WebSocket 隐私标志 [@jif-oai](https://github.com/jif-oai) 
  - [#64341](https://github.com/openai/codex/pull/64341) 在审批被拒绝或审批失败时持久化命令完成记录 [@jif-oai](https://github.com/jif-oai) 
  - [#64345](https://github.com/openai/codex/pull/64345) 仅在非 Windows 构建中启用托管 Guardian 测试辅助函数 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64346](https://github.com/openai/codex/pull/64346) 在会话关闭前处理完统一 exec 的启动失败事件 [@jif-oai](https://github.com/jif-oai) 
  - [#64349](https://github.com/openai/codex/pull/64349) 在轮次中断后保留命令审批条目 [@jif-oai](https://github.com/jif-oai) 
  - [#64355](https://github.com/openai/codex/pull/64355) 在首次尝试和重试时复用工具审批逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#64367](https://github.com/openai/codex/pull/64367) 启动被中断后仍让已批准的远程一次性命令执行完毕 [@jif-oai](https://github.com/jif-oai) 
  - [#64368](https://github.com/openai/codex/pull/64368) 取消审批时及时中断正在运行的命令 [@jif-oai](https://github.com/jif-oai) 
  - [#64369](https://github.com/openai/codex/pull/64369) 审批远程插件时遵循沙盒的读取限制 [@jif-oai](https://github.com/jif-oai) 
  - [#64382](https://github.com/openai/codex/pull/64382) 退出时清理 TUI 中粘贴图像产生的未使用文件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64384](https://github.com/openai/codex/pull/64384) 通过终端程序状态报告待处理的启动对话框 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64388](https://github.com/openai/codex/pull/64388) 在重放 shell 快照前绑定 Linux 沙盒路径 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64391](https://github.com/openai/codex/pull/64391) 移除 TUI 钩子详情中的暗淡样式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64393](https://github.com/openai/codex/pull/64393) 在 TUI 中跟踪服务器已确认的线程权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64396](https://github.com/openai/codex/pull/64396) 在 TUI 状态中显示已确认的线程权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64398](https://github.com/openai/codex/pull/64398) 封闭有读取限制的 Linux 沙盒中的合成挂载点 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64400](https://github.com/openai/codex/pull/64400) 修复 TUI 的 Markdown 在行内代码前的换行问题 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64411](https://github.com/openai/codex/pull/64411) 使智能体命令中心的分组标题适应面板宽度 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64415](https://github.com/openai/codex/pull/64415) 通过可写的符号链接别名访问路径时仍执行 Linux 沙盒限制 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64416](https://github.com/openai/codex/pull/64416) 在 Windows 沙盒中遵循声明的文件系统权限 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64422](https://github.com/openai/codex/pull/64422) 要求在探测 Bubblewrap 前完成文件系统策略解析 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64425](https://github.com/openai/codex/pull/64425) 在远程测试中将 MCP guardian 引导式提取的测试夹具保留在本地 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#64527](https://github.com/openai/codex/pull/64527) 按连接器 ID 筛选 MCP 服务器状态工具 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#64540](https://github.com/openai/codex/pull/64540) 限制 Noise 中继中每个流的缓冲量 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#64616](https://github.com/openai/codex/pull/64616) 修复 TUI 的 Git 差异视图对未跟踪文件的处理 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64629](https://github.com/openai/codex/pull/64629) 支持按 Ctrl+C 退出启动时的文件夹信任提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64641](https://github.com/openai/codex/pull/64641) 根据最终生效的配置层构建 TUI 启动偏好设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64643](https://github.com/openai/codex/pull/64643) 在启动过程中保留本地 TUI 设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64645](https://github.com/openai/codex/pull/64645) 从配置层重新加载 TUI 偏好设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64650](https://github.com/openai/codex/pull/64650) 从配置层加载 TUI 客户端偏好设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64651](https://github.com/openai/codex/pull/64651) 支持在线程存储中仅读取元数据 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#64653](https://github.com/openai/codex/pull/64653) 使用模拟源站验证 Guardian 网络审批 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#64659](https://github.com/openai/codex/pull/64659) 在 Cargo 安全公告检查中忽略 `RUSTSEC-2026-0620` [@etraut-openai](https://github.com/etraut-openai) 
  - [#64672](https://github.com/openai/codex/pull/64672) 允许本地 MCP HTTP 请求头辅助程序接收选定的环境变量 [@smurching-oai](https://github.com/smurching-oai) 
  - [#64678](https://github.com/openai/codex/pull/64678) 明确 Code Mode 结果的默认行为，并限定 Bazel 测试辅助程序的作用域 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#64680](https://github.com/openai/codex/pull/64680) 收到注入的智能体消息时唤醒休眠的托管根线程 [@rhan-oai](https://github.com/rhan-oai) 
  - [#64704](https://github.com/openai/codex/pull/64704) 简化派生线程时对 rollout 历史记录的处理 [@jif-oai](https://github.com/jif-oai) 
  - [#64729](https://github.com/openai/codex/pull/64729) 在 Guardian 审查中呈现待处理的原生多智能体调用 [@jif-oai](https://github.com/jif-oai) 
  - [#64731](https://github.com/openai/codex/pull/64731) 集中处理多智能体 V2 运行时检查 [@jif-oai](https://github.com/jif-oai) 
  - [#64735](https://github.com/openai/codex/pull/64735) 在 V2 运行时上支持 V3 多智能体选择器 [@jif-oai](https://github.com/jif-oai) 
  - [#64740](https://github.com/openai/codex/pull/64740) 记录命令审批被拒绝的结果时响应 Stop 操作 [@jif-oai](https://github.com/jif-oai) 
  - [#64744](https://github.com/openai/codex/pull/64744) 验证拒绝 exec 审批后轮次仍处于活动状态 [@jif-oai](https://github.com/jif-oai) 
  - [#64750](https://github.com/openai/codex/pull/64750) 使用 `send_message` 恢复空闲的 V3 工作智能体 [@jif-oai](https://github.com/jif-oai) 
  - [#64752](https://github.com/openai/codex/pull/64752) 避免在终端焦点改变时进行不必要的 TUI 重绘 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64753](https://github.com/openai/codex/pull/64753) 在可恢复的 `exec_command` 启动期间响应中断 [@jif-oai](https://github.com/jif-oai) 
  - [#64765](https://github.com/openai/codex/pull/64765) 将 TUI 对话记录渲染与输入处理分离 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64767](https://github.com/openai/codex/pull/64767) 在 TUI 侧边聊天中启用 `/archive` [@bc-openai](https://github.com/bc-openai) 
  - [#64770](https://github.com/openai/codex/pull/64770) TUI 在空闲时重连后恢复云端对话历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#64772](https://github.com/openai/codex/pull/64772) 在 TUI 的交互式模态窗口中打开 `/status` [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64773](https://github.com/openai/codex/pull/64773) 为自定义状态行添加列表元素 [@joesavona](https://github.com/joesavona) 
  - [#64774](https://github.com/openai/codex/pull/64774) 为自定义状态行添加可按名称引用的图标 [@joesavona](https://github.com/joesavona) 
  - [#64775](https://github.com/openai/codex/pull/64775) 修复 TUI 弹性布局行中的空隙和背景问题 [@joesavona](https://github.com/joesavona) 
  - [#64777](https://github.com/openai/codex/pull/64777) 在文件夹信任提示中保留 Git 根目录路径的大小写 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64781](https://github.com/openai/codex/pull/64781) 在作出审批决定后继续对一次性命令执行超时限制 [@jif-oai](https://github.com/jif-oai) 
  - [#64782](https://github.com/openai/codex/pull/64782) 使用 Guardian V3 对新的 Guardian V2 审批并行执行影子审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64783](https://github.com/openai/codex/pull/64783) 衡量 Guardian v3 影子审查的结果和延迟 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64784](https://github.com/openai/codex/pull/64784) 停止接收审查请求时停用 Guardian V3 影子消息板 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64785](https://github.com/openai/codex/pull/64785) 让托管智能体的纠正指示排在待处理的后续任务之后 [@jif-oai](https://github.com/jif-oai) 
  - [#64788](https://github.com/openai/codex/pull/64788) 从网页搜索工具中移除针对特殊情况的指令 [@fahad-OAI](https://github.com/fahad-OAI) 
  - [#64790](https://github.com/openai/codex/pull/64790) 在 TUI 初始设置期间选择 Amazon Bedrock Runtime 提供商 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#64791](https://github.com/openai/codex/pull/64791) 默认启用网关设置向导 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#64795](https://github.com/openai/codex/pull/64795) 默认启用 Google Cloud Vertex AI 设置向导 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#64796](https://github.com/openai/codex/pull/64796) 拒绝在轮次进行期间覆盖托管子智能体的服务层级 [@jif-oai](https://github.com/jif-oai) 
  - [#64797](https://github.com/openai/codex/pull/64797) 在 TUI 测试中使用内存剪贴板 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64798](https://github.com/openai/codex/pull/64798) 对 TUI 树元素及其属性拒绝使用按位置传值的数组 [@joesavona](https://github.com/joesavona) 
  - [#64799](https://github.com/openai/codex/pull/64799) 在轮次遥测数据中记录采样前的开销 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#64800](https://github.com/openai/codex/pull/64800) 跟踪 MCP 运行时刷新时的资源争用 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#64804](https://github.com/openai/codex/pull/64804) 在持久化的 Token 用量记录中注明用量所属的模型 [@sdcoffey](https://github.com/sdcoffey) 
  - [#64805](https://github.com/openai/codex/pull/64805) 使用显式提及所指定的已安装技能实例 [@sayan-oai](https://github.com/sayan-oai) 
  - [#64807](https://github.com/openai/codex/pull/64807) 支持滚动查看智能体中心帮助，并支持点击状态选项卡 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64808](https://github.com/openai/codex/pull/64808) 在智能体命令中心启用鼠标滚轮滚动 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64810](https://github.com/openai/codex/pull/64810) 工具输入被改写后要求 Guardian 重新审查 [@Aismit](https://github.com/Aismit) 
  - [#64811](https://github.com/openai/codex/pull/64811) 在 Guardian 同步审查中纳入 MCP 直接提供的截图 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#64812](https://github.com/openai/codex/pull/64812) 从审批处理逻辑中提取 Guardian 审查评估逻辑 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64813](https://github.com/openai/codex/pull/64813) 发生中断时取消 Guardian V3 影子审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64814](https://github.com/openai/codex/pull/64814) 扩充随附的 MCP 状态行编写指南 [@joesavona](https://github.com/joesavona) 
  - [#64819](https://github.com/openai/codex/pull/64819) 保持 TUI 启动时的各项模型覆盖设置相互独立 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64820](https://github.com/openai/codex/pull/64820) 在启动、恢复和派生会话时保留所选服务层级 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64821](https://github.com/openai/codex/pull/64821) 为新 TUI 会话使用目标 App Server 的默认设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64822](https://github.com/openai/codex/pull/64822) 在覆盖已导出的对话记录前提示用户确认 [@etraut-openai](https://github.com/etraut-openai) 
  - [#64823](https://github.com/openai/codex/pull/64823) 在多环境 MCP 测试中对 Notes 元数据使用 `then_some` [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#64826](https://github.com/openai/codex/pull/64826) 为网络代理别名添加仅用于测试的 JWT 声明披露功能 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64827](https://github.com/openai/codex/pull/64827) 在远程命令审批测试中跳过主机上的技能发现 [@btraut-openai](https://github.com/btraut-openai) 
  - [#64828](https://github.com/openai/codex/pull/64828) 通过启动器提供的 Unix 套接字连接插件 MCP 服务器 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#64829](https://github.com/openai/codex/pull/64829) 在线程多次恢复后保留只读权限 [@jif-oai](https://github.com/jif-oai) 
  - [#64833](https://github.com/openai/codex/pull/64833) 修复统一 exec 启动被取消时的清理逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#64834](https://github.com/openai/codex/pull/64834) 为网络代理测试添加可刷新的 JWT bearer 授权 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64836](https://github.com/openai/codex/pull/64836) 跟踪 Guardian v2 作出判定时 v3 的影子审查结果是否已就绪 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#64837](https://github.com/openai/codex/pull/64837) 允许模型目录省略关于可写根目录的说明语句 [@goodman-oai](https://github.com/goodman-oai) 
  - [#64839](https://github.com/openai/codex/pull/64839) 支持预先准备持久化线程的创建操作 [@owenlin0](https://github.com/owenlin0) 
  - [#64882](https://github.com/openai/codex/pull/64882) 根据视口大小调整对话记录的布局缓存 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#64891](https://github.com/openai/codex/pull/64891) 在插件详细说明中保留换行 [@joesavona](https://github.com/joesavona) 
  - [#64893](https://github.com/openai/codex/pull/64893) 在 Windows 上拒绝插件归档中含冒号的路径 [@caseysilver-oai](https://github.com/caseysilver-oai) 
  - [#64894](https://github.com/openai/codex/pull/64894) 在非 Unix 平台上启用统一 exec 进程测试 [@won-openai](https://github.com/won-openai) 
  - [#64899](https://github.com/openai/codex/pull/64899) 为技能依赖项执行 OAuth 授权时使用当前 MCP 运行时上下文 [@won-openai](https://github.com/won-openai) 
  - [#64915](https://github.com/openai/codex/pull/64915) 提高智能体创建事件发布测试中追踪跨度断言的稳定性 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#64917](https://github.com/openai/codex/pull/64917) 跟踪能力发现和云端目录刷新 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - [#64920](https://github.com/openai/codex/pull/64920) 添加用于一次性监听轮次里程碑的 crate [@akak-oai](https://github.com/akak-oai) 
  - [#64923](https://github.com/openai/codex/pull/64923) 记录 Responses WebSocket 回退到 HTTP 的原因 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#64930](https://github.com/openai/codex/pull/64930) 在智能体概览中同时查找本地任务和云任务 [@bc-openai](https://github.com/bc-openai) 
  - [#64932](https://github.com/openai/codex/pull/64932) 通过 TUI 的分页历史记录恢复云端会话 [@bc-openai](https://github.com/bc-openai) 
  - [#64935](https://github.com/openai/codex/pull/64935) 为轮次里程碑添加关键路径快照 [@akak-oai](https://github.com/akak-oai) 
  - [#64939](https://github.com/openai/codex/pull/64939) 在 Code Mode 的 `ALL_TOOLS` 中公开 TypeScript 签名 [@adaley-openai](https://github.com/adaley-openai) 
  - [#64942](https://github.com/openai/codex/pull/64942) 将 JWT bearer 授权绑定到 HTTPS 代理钩子 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#64960](https://github.com/openai/codex/pull/64960) 在多次拒绝命令审批后处理 Stop 操作 [@jif-oai](https://github.com/jif-oai) 
  - [#64976](https://github.com/openai/codex/pull/64976) 修复 Linux 文件系统沙盒中对相对 `TMPDIR` 路径的解析 [@jif-oai](https://github.com/jif-oai) 
  - [#64993](https://github.com/openai/codex/pull/64993) 始终在世界状态中跟踪保留的命令会话 [@jif-oai](https://github.com/jif-oai) 
  - [#65004](https://github.com/openai/codex/pull/65004) 在启动测试中等待命令中心的分组标题出现 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65007](https://github.com/openai/codex/pull/65007) 在 TUI 侧栏中预览大型 JPEG 图像 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65008](https://github.com/openai/codex/pull/65008) 停止 V3 工作智能体时等待其释放占用的槽位 [@jif-oai](https://github.com/jif-oai) 
  - [#65012](https://github.com/openai/codex/pull/65012) 在 TUI 作业控制测试中等待线程完成附加 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65017](https://github.com/openai/codex/pull/65017) 避免在输出关闭后延迟沙盒进程退出 [@jif-oai](https://github.com/jif-oai) 
  - [#65021](https://github.com/openai/codex/pull/65021) 在 TUI 启动测试中等待接收完整的 PTY 输入 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#65022](https://github.com/openai/codex/pull/65022) 在读取文件前拒绝过大的远程侧栏文件预览请求 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#65025](https://github.com/openai/codex/pull/65025) 允许 V3 工作智能体在工具调用完成后停止 [@jif-oai](https://github.com/jif-oai) 
  - [#65027](https://github.com/openai/codex/pull/65027) 支持配置 Guardian V3 后台维护任务的批次大小 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65028](https://github.com/openai/codex/pull/65028) 支持 Guardian v3 后台维护任务按消息数量分批处理 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#65029](https://github.com/openai/codex/pull/65029) 在 SQLite 迁移中同时接受基于 LF 和 CRLF 换行符计算的校验和 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - #65030 执行 `/cd` 后恢复会话时使用会话目录 [@fcoury-oai](https://github.com/fcoury-oai) 
  - #65033 在 TUI 中按项目记住所选云端环境 [@bc-openai](https://github.com/bc-openai) 
  - #65034 按最近的使用情况对 TUI 斜杠命令排序 [@bc-openai](https://github.com/bc-openai) 
  - #65035 通过分页历史记录恢复已压缩的线程时还原 Token 用量 [@etraut-openai](https://github.com/etraut-openai) 
  - #65036 在轮次被取消时中止该轮次待处理的终端写入 [@jif-oai](https://github.com/jif-oai) 
  - #65038 在 Windows 上再次按 Ctrl+C 时保留退出摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - #65040 在重绘编辑器闪光动画时保持 Sixel 宠物可见 [@etraut-openai](https://github.com/etraut-openai) 
  - #65043 修复使用 BusyBox `ps` 时 App Server 守护进程的启动问题 [@etraut-openai](https://github.com/etraut-openai) 
  - #65046 使用 `update --from-cli` 修复 App Server 守护进程软件包 [@etraut-openai](https://github.com/etraut-openai) 
  - #65049 在守护进程启动指标中添加失败阶段和操作系统错误类型 [@etraut-openai](https://github.com/etraut-openai) 
  - #65052 将 TUI 文件引用中的网页 URL 显示为超链接 [@fcoury-oai](https://github.com/fcoury-oai) 
  - #65054 允许主机将 JWT bearer 授权绑定到代理路由 [@viyatb-oai](https://github.com/viyatb-oai) 
  - #65057 在预配远程环境的同时进行 Noise 握手 [@kchainani-oai](https://github.com/kchainani-oai) 
  - #65060 跟踪 MCP 工具列表的每一页及其重试情况 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - #65061 为多智能体 V3 添加 `stop_agent` [@jif-oai](https://github.com/jif-oai) 
  - #65062 在捕获绑定信息期间跟踪各 MCP 服务器的启动等待情况 [@wiltzius-openai](https://github.com/wiltzius-openai) 
  - #65063 添加 `--cloud`，用于在云端启动交互式 Codex 会话 [@bc-openai](https://github.com/bc-openai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.174.0) 

<a name="section-30"></a>

###   Codex 下线 GPT-5.6 Sol 和 GPT-5.6 Terra   

2026 年 12 月 2 日，Codex 从大多数用户的模型选择器中移除了 [GPT-5.6 Sol 和 GPT-5.6 Terra](models.md#gpt-56-sol-and-terra-retirement)。

您可以继续在现有对话中工作。从 12 月 23 日起，当您下次在受影响的对话中发送消息时，Codex 会自动为该对话切换模型。

  - GPT-5.6 Sol → GPT-6.2 Sol 
  - GPT-5.6 Terra → GPT-6.1 Terra 

<a name="section-31"></a>

###   Codex CLI 0.173.0   

````
$ npm install -g @openai/codex@0.173.0
````

查看详情  

## 新功能

  - 自定义状态行支持将各项左对齐、居中或右对齐，也可以让各项均匀分布在整个终端宽度内。（[#62569](https://github.com/openai/codex/pull/62569)、[#62637](https://github.com/openai/codex/pull/62637)） 
  - 终端现在可以在 Markdown 中渲染 Mermaid 流程图箭头上的多行标签、独立公式中带标注的下花括号，以及单个字符上方的 `\widetilde`。（[#62550](https://github.com/openai/codex/pull/62550)、[#62554](https://github.com/openai/codex/pull/62554)、[#62577](https://github.com/openai/codex/pull/62577)） 
  - Codex 默认共享 MCP 连接，并支持要求首个请求为 `initialize` 的旧版本地服务器。（[#62552](https://github.com/openai/codex/pull/62552)） 
  - 对于支持此设置的同步命令钩子和 MCP 工具钩子，可以将 `onFailure` 设为 `block`。这样，如果 `PreToolUse` 检查失败，工具就不会运行。（[#62831](https://github.com/openai/codex/pull/62831)） 
  - 管理员可以在受管理的 `requirements.toml` 或本地 MDM 策略中设置 `features.daemon_updates = false`，同时禁用守护进程的定时更新和手动更新。（[#62690](https://github.com/openai/codex/pull/62690)） 
  - 如果省略 `config_server.oauth`，Codex 会自动发现配置服务器发布的 OAuth 端点。（[#62824](https://github.com/openai/codex/pull/62824)） 

## 问题修复

  - 磁盘上的文件发生变化时，侧边栏中已打开的文件预览会自动刷新，即使编辑器在保存时替换了原文件也一样。（[#62583](https://github.com/openai/codex/pull/62583)） 
  - 粘贴图片路径时，Codex 会创建专用副本，因此即使在发送前移动或删除原文件，附件也仍然可用。（[#62687](https://github.com/openai/codex/pull/62687)） 
  - 当其他客户端做出更改时，智能体概览会刷新云端线程的名称、状态和未读标记。（[#62858](https://github.com/openai/codex/pull/62858)） 
  - 任务提及选择器现在会按界面上显示的标题进行模糊匹配，并在结果中保留最近的线程。（[#62691](https://github.com/openai/codex/pull/62691)） 
  - 当您重新加载配置、登录或退出登录时，正在运行的线程会采用最新的审批要求和 Guardian 策略。（[#62585](https://github.com/openai/codex/pull/62585)、[#62614](https://github.com/openai/codex/pull/62614)） 
  - 即使上传停滞或失败，Codex 也能报告服务器拒绝 WebSocket 请求的原因，包括请求过大。（[#62749](https://github.com/openai/codex/pull/62749)、[#62771](https://github.com/openai/codex/pull/62771)） 

## 文档

  - TUI 样式指南介绍了如何将快捷键与对应操作一起显示，以及如何设置 `esc close` 等提示的样式。（[#62560](https://github.com/openai/codex/pull/62560)） 

<a name="section-32"></a>

## 维护

  - npm 包体积更小，安装或更新 Codex 时需要下载的数据更少。（[#62643](https://github.com/openai/codex/pull/62643)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.172.0...rust-v0.173.0](https://github.com/openai/codex/compare/rust-v0.172.0...rust-v0.173.0)

  - [#62525](https://github.com/openai/codex/pull/62525) 复用已解析的内置模型目录 [@jif-oai](https://github.com/jif-oai) 
  - [#62532](https://github.com/openai/codex/pull/62532) 避免克隆 `PostToolUse` 钩子的载荷 [@jif-oai](https://github.com/jif-oai) 
  - [#62534](https://github.com/openai/codex/pull/62534) 添加内置命名空间的使用说明，并为预算工具的描述添加前缀 [@tz-openai](https://github.com/tz-openai) 
  - [#62537](https://github.com/openai/codex/pull/62537) 智能体邮箱触发唤醒时遵循 app-server 的轮次准入规则 [@jif-oai](https://github.com/jif-oai) 
  - [#62540](https://github.com/openai/codex/pull/62540) 在扩展程序的轮次上下文中借用用户输入 [@jif-oai](https://github.com/jif-oai) 
  - [#62547](https://github.com/openai/codex/pull/62547) 防止队列已满时远程 app-server 在关闭过程中卡住 [@jif-oai](https://github.com/jif-oai) 
  - [#62550](https://github.com/openai/codex/pull/62550) 渲染 Mermaid 流程图连线上的多行标签 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62552](https://github.com/openai/codex/pull/62552) 默认启用 MCP 连接共享 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62554](https://github.com/openai/codex/pull/62554) 在终端的 Markdown 数学公式中渲染 `\widetilde` [@etraut-openai](https://github.com/etraut-openai) 
  - [#62557](https://github.com/openai/codex/pull/62557) 统一执行机制并发更新时保留进程状态 [@jif-oai](https://github.com/jif-oai) 
  - [#62558](https://github.com/openai/codex/pull/62558) 在构建 rusty_v8 时为 mksnapshot 预先准备 ICU 数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62559](https://github.com/openai/codex/pull/62559) 在入账前拒绝会导致溢出的 rollout 预算扣费 [@tz-openai](https://github.com/tz-openai) 
  - [#62560](https://github.com/openai/codex/pull/62560) 在文档中说明如何渲染 TUI 快捷键标签 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62564](https://github.com/openai/codex/pull/62564) 修复核心集成测试中的时序竞争问题 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62566](https://github.com/openai/codex/pull/62566) 移除 OTLP 请求头辅助函数超时测试中的实际等待 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62567](https://github.com/openai/codex/pull/62567) 使用 OpenTelemetry 跟踪子智能体的生命周期 [@bryanashley](https://github.com/bryanashley) 
  - [#62568](https://github.com/openai/codex/pull/62568) 使用 Box 封装加载受管理凭据的 Future [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62569](https://github.com/openai/codex/pull/62569) 为自定义状态行添加对齐设置 [@joesavona](https://github.com/joesavona) 
  - [#62571](https://github.com/openai/codex/pull/62571) 在处理服务探测时保持 Guardian 异步评分启用 [@jif-oai](https://github.com/jif-oai) 
  - [#62573](https://github.com/openai/codex/pull/62573) 使用云朵表情符号标记云端线程 [@bc-openai](https://github.com/bc-openai) 
  - [#62577](https://github.com/openai/codex/pull/62577) 在 TUI 独立公式中渲染 LaTeX 下花括号 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62582](https://github.com/openai/codex/pull/62582) 即使出现无关的挂载警告，也允许 macOS 安装程序执行清理 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62583](https://github.com/openai/codex/pull/62583) 文件发生变化时刷新侧边栏中已打开的文件预览 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62585](https://github.com/openai/codex/pull/62585) 对正在运行的线程强制执行更新后的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62587](https://github.com/openai/codex/pull/62587) 集中处理配置诊断所用模式的选择 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62588](https://github.com/openai/codex/pull/62588) 支持由主机为 Guardian 选择推理提供商 [@XMLIU-oai](https://github.com/XMLIU-oai) 
  - [#62589](https://github.com/openai/codex/pull/62589) 从请求和 rollout 中移除累计 MCP 归因信息 [@owenlin0](https://github.com/owenlin0) 
  - [#62593](https://github.com/openai/codex/pull/62593) 说明 Windows 沙盒登录策略失败的原因 [@zm-oai](https://github.com/zm-oai) 
  - [#62599](https://github.com/openai/codex/pull/62599) 通过 stdio 流式传输 app-server 的 `fs/readFile` 响应 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62601](https://github.com/openai/codex/pull/62601) 遇到暂时性连接故障时重试连接 exec-server [@richardopenai](https://github.com/richardopenai) 
  - [#62602](https://github.com/openai/codex/pull/62602) 在投递轮次输入时应用额外的上下文 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62604](https://github.com/openai/codex/pull/62604) 通过 `CodexThread` 提供当前轮次准入状态 [@keitht-openai](https://github.com/keitht-openai) 
  - [#62607](https://github.com/openai/codex/pull/62607) 显式指定 Guardian 提供商时启用 Guardian V2 评分 [@XMLIU-oai](https://github.com/XMLIU-oai) 
  - [#62609](https://github.com/openai/codex/pull/62609) 恢复线程时对 app-server 请求重放施加背压 [@ztanner-oai](https://github.com/ztanner-oai) 
  - [#62610](https://github.com/openai/codex/pull/62610) 安装状态变化后刷新插件推荐 [@zamoshchin-openai](https://github.com/zamoshchin-openai) 
  - [#62614](https://github.com/openai/codex/pull/62614) 在重新加载配置或账户发生变化时刷新 Guardian 策略 [@rreichel3-oai](https://github.com/rreichel3-oai) 
  - [#62615](https://github.com/openai/codex/pull/62615) 将内存中的执行策略规则拆分到独立的 crate 中 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62621](https://github.com/openai/codex/pull/62621) 在每条核算路径中处理 rollout 预算决策 [@tz-openai](https://github.com/tz-openai) 
  - [#62624](https://github.com/openai/codex/pull/62624) 在 TUI 中共用斜杠命令的参数范围映射 [@imac-oai](https://github.com/imac-oai) 
  - [#62627](https://github.com/openai/codex/pull/62627) 在后台重试 Guardian 模型发现 [@XMLIU-oai](https://github.com/XMLIU-oai) 
  - [#62633](https://github.com/openai/codex/pull/62633) 统一分配线程上下文 ID [@euroelessar](https://github.com/euroelessar) 
  - [#62635](https://github.com/openai/codex/pull/62635) 在 `ThreadContextIds` 中集中处理请求 ID 和前缀 ID [@euroelessar](https://github.com/euroelessar) 
  - [#62636](https://github.com/openai/codex/pull/62636) 降低列出线程时扫描 rollout 的开销 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#62637](https://github.com/openai/codex/pull/62637) 为状态行添加居中对齐和末端对齐选项 [@joesavona](https://github.com/joesavona) 
  - [#62639](https://github.com/openai/codex/pull/62639) 保留最终答复后，推迟处理仅入队的消息 [@pash-openai](https://github.com/pash-openai) 
  - [#62640](https://github.com/openai/codex/pull/62640) 跨轮次复用执行器 Discovery V2 清单 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#62641](https://github.com/openai/codex/pull/62641) 从当前轮次的内存中释放已持久化的 MCP 工具结果 [@btraut-openai](https://github.com/btraut-openai) 
  - [#62642](https://github.com/openai/codex/pull/62642) 只有一条警告时隐藏警告导航提示 [@imac-oai](https://github.com/imac-oai) 
  - [#62643](https://github.com/openai/codex/pull/62643) 使用 libdeflate 缩小 npm 发布压缩包 [@imac-oai](https://github.com/imac-oai) 
  - [#62644](https://github.com/openai/codex/pull/62644) 将继承的历史记录可见性设置传递给线程存储 [@owenlin0](https://github.com/owenlin0) 
  - [#62648](https://github.com/openai/codex/pull/62648) 修复在 macOS 上使用 GNU coreutils 清理独立发行版时的问题 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62653](https://github.com/openai/codex/pull/62653) 让 `fs/getMetadata` 返回文件大小 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62654](https://github.com/openai/codex/pull/62654) 为注入项添加适用于线程及其子线程的保留政策 [@vivi](https://github.com/vivi) 
  - [#62674](https://github.com/openai/codex/pull/62674) 在远程启动期间预热执行器的能力发现流程 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#62675](https://github.com/openai/codex/pull/62675) V2 缓存失效后强制重新扫描执行器能力 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#62677](https://github.com/openai/codex/pull/62677) 将显式固定的历史记录排除在跨轮次沿用的 Token 预算之外 [@vivi](https://github.com/vivi) 
  - [#62679](https://github.com/openai/codex/pull/62679) 执行器发现 V2 失败时按退避策略重试 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#62684](https://github.com/openai/codex/pull/62684) 允许主机为选定的分析事件指定路由 [@ding-oai](https://github.com/ding-oai) 
  - [#62687](https://github.com/openai/codex/pull/62687) 将粘贴的图片文件复制为临时 TUI 附件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62690](https://github.com/openai/codex/pull/62690) 允许管理员禁用 Codex 守护进程更新 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62691](https://github.com/openai/codex/pull/62691) 在 TUI 中按显示标题匹配任务提及 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62709](https://github.com/openai/codex/pull/62709) 在 rollout 跟踪记录中，将智能体工具调用与已投递的消息关联 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#62742](https://github.com/openai/codex/pull/62742) 出现背压时，及时发送空闲 Responses WebSocket 连接上待发送的 pong 帧 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62749](https://github.com/openai/codex/pull/62749) 在 Responses WebSocket 写入失败后取回服务器响应 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62771](https://github.com/openai/codex/pull/62771) 上传受阻时读取 Responses WebSocket 消息 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62807](https://github.com/openai/codex/pull/62807) 重新连接时重置 TUI 的线程切换状态 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62808](https://github.com/openai/codex/pull/62808) 移除由模型选择的 Search MCP 路由 [@yitaoh-oai](https://github.com/yitaoh-oai) 
  - [#62810](https://github.com/openai/codex/pull/62810) 在 ChatGPT 轮次成本遥测中加入以美元计的原始费用 [@jfoo-oai](https://github.com/jfoo-oai) 
  - [#62820](https://github.com/openai/codex/pull/62820) 将 Bazel 升级到 9.3.3 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62824](https://github.com/openai/codex/pull/62824) 默认为配置服务器启用 OAuth 发现 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#62827](https://github.com/openai/codex/pull/62827) 在线程设置中持久化保存 Guardian 保留上限 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62828](https://github.com/openai/codex/pull/62828) 对助手消息应用 Guardian 保留设置 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62829](https://github.com/openai/codex/pull/62829) 对保留的用户证据和发送方证据应用 Guardian 弹性预算 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62831](https://github.com/openai/codex/pull/62831) 允许必需的钩子在失败时阻止流程继续执行 [@rtaylor-oai](https://github.com/rtaylor-oai) 
  - [#62833](https://github.com/openai/codex/pull/62833) 在跟踪记录中记录 MCP 工具调用结果 [@tigrantsat-openai](https://github.com/tigrantsat-openai) 
  - [#62837](https://github.com/openai/codex/pull/62837) 在添加或列出插件时加载受管理的云端配置 [@mpc-oai](https://github.com/mpc-oai) 
  - [#62840](https://github.com/openai/codex/pull/62840) 构建 TUI Markdown 样式时复用同一个语法高亮器 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62842](https://github.com/openai/codex/pull/62842) 以一致的方式标记所有多智能体角色指令 [@rhan-oai](https://github.com/rhan-oai) 
  - [#62846](https://github.com/openai/codex/pull/62846) 显式请求 Guardian 审查时返回评估结果 [@swastik-oai](https://github.com/swastik-oai) 
  - [#62849](https://github.com/openai/codex/pull/62849) 减少准备工具模式和目录时的内存分配次数 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#62852](https://github.com/openai/codex/pull/62852) 将 Guardian 响应重新采样的重试次数限制为一次 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62854](https://github.com/openai/codex/pull/62854) 分别为 HTTP 跟踪和指标配置专用的 OpenTelemetry 提供程序 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62857](https://github.com/openai/codex/pull/62857) 将默认模式的内置指令推迟到规划模式结束后再应用 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62858](https://github.com/openai/codex/pull/62858) 在智能体概览中及时更新云端线程信息 [@bc-openai](https://github.com/bc-openai) 
  - [#62859](https://github.com/openai/codex/pull/62859) 定义配置服务器启动时使用的 OAuth 协议 [@arnavpatidar-OAI](https://github.com/arnavpatidar-OAI) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.173.0) 

<a name="section-33"></a>

###   Codex App  26.1123   

### 新功能

  - 在 Code Review 中查看 GitHub pull request 的标签。如果您有权编辑这些标签，就可以直接在应用内搜索代码仓库中的标签，并为 pull request 添加或移除标签。 
  - 在 Settings > Keyboard shortcuts > Navigation 中，为标签页或聊天选择一组数字快捷键。选择 Customize 可单独修改各个快捷键。 
  - 在 macOS 和 Windows 上，打开 Settings > General，然后启用 Update app when idle，让应用在计算机空闲时重启并安装更新。使用此选项需要启用应用内更新功能。 
  - 自 12 月 2 日更新起，[您的 dot 的 Activity 面板](dots/controls.md)会按任务的最近更新日期对任务进行分组。您可以按状态筛选任务，也可以隐藏计划任务。 

### 性能改进和问题修复

  - 在 Codex 仍在生成回复时，您就可以在之前的消息中查找匹配内容。 
  - 如果在 Review 中刷新失败，之前的差异对比结果会一直显示，直到您再次刷新。 
  - 使用鼠标滚轮可滚动浏览消息输入框中的附件或侧面板中的标签页。 

<a name="section-34"></a>

###   ChatGPT iOS 版  1.2026.328   

### 新功能

  - 如果该功能可用，您可以在 iOS 上创建和编辑 Codex 云端环境。您可以选择已保存的环境，也可以在已注册的云端计算机上选择起始文件夹。 
  - 云端的附属聊天会保留下来，方便您从原任务中重新打开。 
  - 现在可以在 Ask Codex 快捷指令中选择模型和项目。 

### 改进和错误修复

  - 回复中的 Codex 任务链接现在会在应用内打开，不再跳转到 Safari。 
  - 打开手动配对界面时，键盘会自动弹出，且 8 个配对码输入格均清晰可见。 
  - 如果附件过大，文件选择器会说明原因并带您返回草稿。 
  - 修复了重新启动应用后已取消置顶的聊天再次出现在 Pinned 中的问题，以及输入后续消息时光标跳动的问题。 

<a name="section-35"></a>

##  2026年11月 

<a name="section-36"></a>

###   ChatGPT iOS 版  1.2026.321   

### 新功能

  - 现在可以选择在“最近”中显示所有 Codex 聊天、仅显示您从此设备发起的聊天，或不显示任何聊天。 
  - 现在可以直接从任务中的消息复制链接。 

### 改进和错误修复

  - 下拉刷新时，系统会更快地开始从已连接的计算机加载任务。列表重新加载时，置顶聊天和自定义分区的顺序保持不变。 
  - 修复了云任务中提示重复显示以及内嵌图片与聊天记录文字重叠的问题。 
  - 旋转设备时，当前打开的任务会保持在原来的位置。 
  - 修复了在 iOS 27.2 早期测试版中打开 Codex 侧边栏时应用崩溃的问题。 

<a name="section-37"></a>

###   Codex CLI 0.172.0   

````
$ npm install -g @openai/codex@0.172.0
````

查看详情  

## 新功能

  - 通过搜索结果和对话记录中的线程链接，可在终端中打开已保存的对话和嵌套智能体。（[#62332](https://github.com/openai/codex/pull/62332)） 
  - 对于支持参数补全的斜杠命令，按 `Tab` 即可补全参数。例如，`/mcp lo` 可补全为 `/mcp login`。（[#62343](https://github.com/openai/codex/pull/62343)） 
  - 在智能体指挥中心，使用 `Shift+Up` 和 `Shift+Down` 可在任务组之间切换。（[#62200](https://github.com/openai/codex/pull/62200)） 
  - 对于已缓存工具列表的可选 stdio MCP 服务器，默认在首次调用其工具时启动。（[#62366](https://github.com/openai/codex/pull/62366)） 
  - 可在 `config.toml` 中为已连接应用的各个工具分别指定审批者。（[#62360](https://github.com/openai/codex/pull/62360)） 
  - App Server 客户端可在设置或登录时选择 Amazon Bedrock Runtime。（[#62222](https://github.com/openai/codex/pull/62222)） 

## 问题修复

  - 除非显式指定其他值，否则 `codex exec resume` 会恢复已保存的沙盒权限、工作目录和工作空间根目录。（[#62194](https://github.com/openai/codex/pull/62194)） 
  - 当客户端和服务器运行在不同的操作系统上时，远程会话会保留工作目录、工作空间根目录和可写路径。（[#62375](https://github.com/openai/codex/pull/62375)、[#62376](https://github.com/openai/codex/pull/62376)、[#62377](https://github.com/openai/codex/pull/62377)） 
  - Codex 现在会在响应流中收到提供方错误时立即报告，并指出已达到哪项 API 支出限额。（[#62329](https://github.com/openai/codex/pull/62329)、[#62356](https://github.com/openai/codex/pull/62356)） 
  - 父智能体的轮次中断后，子智能体已排队的回复会保留到下一轮。（[#62348](https://github.com/openai/codex/pull/62348)） 
  - 如果答案选项的高度超过终端答题区域，可使用 `PageUp` 和 `PageDown` 翻页查看并提交所选答案。（[#62209](https://github.com/openai/codex/pull/62209)） 
  - 如果云端回复在历史记录加载后才完成，终端会在原位置更新回复，保持对话记录的顺序。（[#62403](https://github.com/openai/codex/pull/62403)） 

## 文档

  - 随附的 `openai-docs` 技能现已涵盖如何迁移到 GPT-6.2 Astra 和 Sol，包括端点选择和工具调用要求。（[#62447](https://github.com/openai/codex/pull/62447)） 

## 维护更新

  - 代码模式的所有主机连接现在都使用 gRPC。`code_mode_host_grpc` 设置已弃用。（[#62476](https://github.com/openai/codex/pull/62476)） 
  - 在格式化 Python 代码和生成 SDK 类型时，现在会根据代码仓库中的锁文件校验依赖项的哈希值。（[#62346](https://github.com/openai/codex/pull/62346)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.171.0...rust-v0.172.0](https://github.com/openai/codex/compare/rust-v0.171.0...rust-v0.172.0)

  - [#62190](https://github.com/openai/codex/pull/62190) 通过 rollout 预算策略处理轮次和响应检查点 [@anp-oai](https://github.com/anp-oai) 
  - [#62192](https://github.com/openai/codex/pull/62192) 区分 Windows 沙盒预配超时和管道关闭两种情况 [@zm-oai](https://github.com/zm-oai) 
  - [#62194](https://github.com/openai/codex/pull/62194) 恢复执行 `codex exec` 时保留已保存的沙盒权限 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62200](https://github.com/openai/codex/pull/62200) 在智能体指挥中心增加任务组导航 [@bc-openai](https://github.com/bc-openai) 
  - [#62202](https://github.com/openai/codex/pull/62202) 服务器版本未知时，在 `/status` 中省略版本信息 [@bc-openai](https://github.com/bc-openai) 
  - [#62205](https://github.com/openai/codex/pull/62205) 将沙盒准备状态随命令保留至启动时 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62206](https://github.com/openai/codex/pull/62206) 避免注入操作与首轮执行发生竞态时重复添加初始上下文 [@euroelessar](https://github.com/euroelessar) 
  - [#62209](https://github.com/openai/codex/pull/62209) 支持在异步问题中翻页查看较长的选项 [@bc-openai](https://github.com/bc-openai) 
  - [#62215](https://github.com/openai/codex/pull/62215) 在启动辅助程序之前一次性确定 Linux 沙盒模式 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62222](https://github.com/openai/codex/pull/62222) 支持在设置和登录时选择 Bedrock Runtime [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#62225](https://github.com/openai/codex/pull/62225) 为 Guardian 审查计数添加轮次来源标签 [@cazhang-oai](https://github.com/cazhang-oai) 
  - [#62245](https://github.com/openai/codex/pull/62245) 重构实时交接和历史记录访问逻辑 [@zahan-oai](https://github.com/zahan-oai) 
  - [#62251](https://github.com/openai/codex/pull/62251) 根据线程历史记录生成实时输入回执 [@zahan-oai](https://github.com/zahan-oai) 
  - [#62271](https://github.com/openai/codex/pull/62271) 仅在启用分页存储时保留本地实时帧历史记录 [@zahan-oai](https://github.com/zahan-oai) 
  - [#62274](https://github.com/openai/codex/pull/62274) 支持单独刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62276](https://github.com/openai/codex/pull/62276) 独立于 MCP 刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62284](https://github.com/openai/codex/pull/62284) 对内存中的 MCP 留言板使用系统时钟 [@jif-oai](https://github.com/jif-oai) 
  - [#62288](https://github.com/openai/codex/pull/62288) 在接收轮次输入前持久化实时交接信息 [@zahan-oai](https://github.com/zahan-oai) 
  - [#62292](https://github.com/openai/codex/pull/62292) 通过原生邮箱传递注入的智能体纯文本邮件 [@jif-oai](https://github.com/jif-oai) 
  - [#62299](https://github.com/openai/codex/pull/62299) 在通话结束时保留尚待处理的实时语音 [@zahan-oai](https://github.com/zahan-oai) 
  - [#62302](https://github.com/openai/codex/pull/62302) 通过响应项注入机制传递本地 MCP 留言板通知 [@jif-oai](https://github.com/jif-oai) 
  - [#62308](https://github.com/openai/codex/pull/62308) 提取 Guardian 裁决执行逻辑和待处理操作的上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62309](https://github.com/openai/codex/pull/62309) 使用已关联的 Guardian 审查者处理同步审批 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62310](https://github.com/openai/codex/pull/62310) 使用 Guardian V3 留言板中的证据进行同步审批 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62314](https://github.com/openai/codex/pull/62314) 将授权证据保留在各自的派生智能体内 [@rhan-oai](https://github.com/rhan-oai) 
  - [#62317](https://github.com/openai/codex/pull/62317) 将沙盒准备工作移至各平台后端 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62320](https://github.com/openai/codex/pull/62320) 跟踪 MCP 绑定捕获和工具目录刷新过程 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#62325](https://github.com/openai/codex/pull/62325) 允许远程 exec-server 接受传入的 Noise 连接 [@richardopenai](https://github.com/richardopenai) 
  - [#62326](https://github.com/openai/codex/pull/62326) 在设置初始上下文时测量插件推荐延迟 [@bkotsopoulos](https://github.com/bkotsopoulos) 
  - [#62329](https://github.com/openai/codex/pull/62329) 按限额的适用范围报告 API 支出限额错误 [@apcha-oai](https://github.com/apcha-oai) 
  - [#62331](https://github.com/openai/codex/pull/62331) 将 Windows MXC 沙盒迁移到公开的 V1 SDK [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#62332](https://github.com/openai/codex/pull/62332) 在终端用户界面（TUI）中打开 Codex 线程链接 [@bc-openai](https://github.com/bc-openai) 
  - [#62335](https://github.com/openai/codex/pull/62335) 允许用户从提供方错误界面打开指挥中心 [@bc-openai](https://github.com/bc-openai) 
  - [#62337](https://github.com/openai/codex/pull/62337) 将持久化 MCP 工具审批所用的配置重新加载 Future 装箱 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62338](https://github.com/openai/codex/pull/62338) 在 Bazel 中考虑 macOS 语音组件构建的并行度 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#62343](https://github.com/openai/codex/pull/62343) 为 TUI 编辑器添加斜杠命令参数补全功能 [@bc-openai](https://github.com/bc-openai) 
  - [#62346](https://github.com/openai/codex/pull/62346) 运行代码仓库中的 Python 工具时校验依赖项哈希值 [@colby-oai](https://github.com/colby-oai) 
  - [#62348](https://github.com/openai/codex/pull/62348) 父智能体的轮次中断时保留已排队的智能体消息 [@jif-oai](https://github.com/jif-oai) 
  - [#62350](https://github.com/openai/codex/pull/62350) 启动 Seatbelt 沙盒命令时支持通过管道进行输入和输出 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62353](https://github.com/openai/codex/pull/62353) 为 Linux 和 macOS 添加共用的沙盒启动器 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62354](https://github.com/openai/codex/pull/62354) 将不带状态码的生物和网络安全策略错误视为终止性错误 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62356](https://github.com/openai/codex/pull/62356) 收到 Responses 流错误时立即报告 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62357](https://github.com/openai/codex/pull/62357) 报告轮次关键路径采集不完整的原因 [@akak-oai](https://github.com/akak-oai) 
  - [#62358](https://github.com/openai/codex/pull/62358) 在 Codex 配置中预留凭据权限表 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62360](https://github.com/openai/codex/pull/62360) 支持为 Codex 应用的各个工具分别指定审批者 [@jameswt-oai](https://github.com/jameswt-oai) 
  - [#62362](https://github.com/openai/codex/pull/62362) 改进侧边栏文件预览的错误提示，让用户更容易采取相应措施 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62366](https://github.com/openai/codex/pull/62366) 默认按需启动 stdio MCP 服务器 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62370](https://github.com/openai/codex/pull/62370) 在多个快照之间共享配置层条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62372](https://github.com/openai/codex/pull/62372) 支持配置 Guardian V3 的路由和检索指引 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62373](https://github.com/openai/codex/pull/62373) 为 Guardian v3 添加需要主动启用的内存留言板 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62374](https://github.com/openai/codex/pull/62374) 在关联的 Guardian 审查中重新评估拒绝决定 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62375](https://github.com/openai/codex/pull/62375) 跨平台保留 App Server 线程的工作目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62376](https://github.com/openai/codex/pull/62376) 客户端和服务器使用不同平台时保留沙盒的可写根目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62377](https://github.com/openai/codex/pull/62377) 客户端和服务器使用不同平台时保留工作空间根目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#62378](https://github.com/openai/codex/pull/62378) 移除 `thread/sample` 对提示词的 4,000 字节限制 [@keyz](https://github.com/keyz) 
  - [#62382](https://github.com/openai/codex/pull/62382) 统一执行机制的输出关闭时，跳过对沙盒拒绝信号的等待 [@richardopenai](https://github.com/richardopenai) 
  - [#62384](https://github.com/openai/codex/pull/62384) 集中处理对话记录浮层的输入路由 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62386](https://github.com/openai/codex/pull/62386) 为每条沙盒命令一次性准备托管代理设置 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#62387](https://github.com/openai/codex/pull/62387) 在 `/experimental` 中提供自定义状态行选项 [@joesavona](https://github.com/joesavona) 
  - [#62388](https://github.com/openai/codex/pull/62388) 支持在 Responses 请求中按需包含应用工具结果 [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62389](https://github.com/openai/codex/pull/62389) 暂停运行时沙盒完整性检查 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#62390](https://github.com/openai/codex/pull/62390) 在全屏 TUI 中，鼠标悬停时高亮显示可点击的链接和控件 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62392](https://github.com/openai/codex/pull/62392) 将符合条件的连接器结果透传至 ChatGPT Responses [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62400](https://github.com/openai/codex/pull/62400) 测试鼠标悬停在侧边栏选择器中已保存的聊天上时的高亮效果 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#62403](https://github.com/openai/codex/pull/62403) 在 TUI 对话记录中同步更新先前未完成的云端回复 [@bc-openai](https://github.com/bc-openai) 
  - [#62407](https://github.com/openai/codex/pull/62407) 对 rollout 跟踪记录中的大型工具输出字符串去重 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#62415](https://github.com/openai/codex/pull/62415) 在 shell 快照文件系统测试中启用网络访问 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#62419](https://github.com/openai/codex/pull/62419) 在 `thread/sample` 中支持按样本覆盖模型设置 [@keyz](https://github.com/keyz) 
  - [#62420](https://github.com/openai/codex/pull/62420) 将注入响应项时返回的 Future 装箱 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62421](https://github.com/openai/codex/pull/62421) 透传连接器结果时拒绝接受提供方查询参数 [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62423](https://github.com/openai/codex/pull/62423) 在代码模式的采样请求中包含嵌套的应用工具结果 [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62430](https://github.com/openai/codex/pull/62430) 在代码模式中支持按工具预加载 JavaScript [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#62432](https://github.com/openai/codex/pull/62432) 为配置服务器加载器添加需要主动启用的 OAuth 发现功能 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#62434](https://github.com/openai/codex/pull/62434) 扩大不同身份验证配置下连接器结果元数据的覆盖范围 [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62435](https://github.com/openai/codex/pull/62435) 允许扩展程序向 MCP 工具请求附加元数据 [@tepman-oai](https://github.com/tepman-oai) 
  - [#62437](https://github.com/openai/codex/pull/62437) 将 Git 工作树状态查询推迟到轮次开始时 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#62439](https://github.com/openai/codex/pull/62439) 添加 Windows MXC 沙盒启动诊断信息 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#62447](https://github.com/openai/codex/pull/62447) 更新 `openai-docs` 技能以涵盖 GPT-6.2 [@kkahadze-oai](https://github.com/kkahadze-oai) 
  - [#62474](https://github.com/openai/codex/pull/62474) 通过 Responses WebSockets 发送已获授权的连接器结果 [@ssetty-oai](https://github.com/ssetty-oai) 
  - [#62476](https://github.com/openai/codex/pull/62476) 对代码模式的所有主机连接使用 gRPC [@cconger](https://github.com/cconger) 
  - [#62477](https://github.com/openai/codex/pull/62477) 将 `spawn_thread` 中用于启动线程的 Future 装箱 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#62489](https://github.com/openai/codex/pull/62489) 在关联的 Guardian 审查中遵循弹性预算设置 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#62496](https://github.com/openai/codex/pull/62496) 跨 Codex 线程刷新托管的 Guardian 策略 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#62499](https://github.com/openai/codex/pull/62499) 在模型发现结果中显示 Daybreak 的可用性 [@igorrybalka-oai](https://github.com/igorrybalka-oai) 
  - [#62507](https://github.com/openai/codex/pull/62507) 添加用于跟踪 `exec_command` 延迟的 Statsig 计数器 [@jif-oai](https://github.com/jif-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.172.0) 

<a name="section-38"></a>

###   Codex App  26.1120   

### 新功能

  - 打开 CSV 文件即可按表格形式预览其内容。选择 View source 即可在同一标签页中编辑该文件。 
  - 打开另一个 Markdown 文件时，编辑器会沿用您上次使用的视图（源码或预览）。 

### 性能改进和问题修复

  - 在 Windows 上审查分支时，即使许多文件的路径很长，现在也能正确统计变更的文件数和行数。 
  - 修复了部分 HTML 文件因内嵌大型图片或视频而无法打开预览的问题。 
  - 自 11 月 24 日更新后，即使安全检查中断了回复，您在本地聊天中发送的引导消息也会按原顺序保持可见。 

<a name="section-39"></a>

###   Codex CLI 0.171.0   

````
$ npm install -g @openai/codex@0.171.0
````

查看详情

---

[全书目录](../CATALOG.md) · [上一章 · TypeScript SDK](security/sdk.md) · [下一章 · 完整更新日志](changelog--part-2.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/changelog)
