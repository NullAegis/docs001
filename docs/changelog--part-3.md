# 完整更新日志（3/5）

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-2.md) · [下一章 · 完整更新日志](changelog--part-4.md)

<details>
<summary>本章目录</summary>

- [2026年9月](#section-86)

</details>

## 新功能

  - 打开 `/config` 即可跨类别搜索偏好设置，立即调整支持即时生效的设置，并查看哪些更改需要重启才能生效。（[#52990](https://github.com/openai/codex/pull/52990)、[#53429](https://github.com/openai/codex/pull/53429)） 
  - 在 Codex 回复期间发送后续消息，即可立即引导它调整方向。中断当前轮次也会停止正在运行的代码模式单元及其嵌套工具调用。（[#51812](https://github.com/openai/codex/pull/51812)、[#51835](https://github.com/openai/codex/pull/51835)） 
  - 在 `/keymap` 中配置前缀键，默认为 `Ctrl+X`。快捷键提示会一直显示，直到选定快捷键或取消操作。语音静音快捷键已改为 `F9`。（[#52273](https://github.com/openai/codex/pull/52273)） 
  - 通过 `/daemon` 重启受管理的后台服务器。Codex 会先提示哪些工作可能因重启而中断，并在重启后自动重新连接。（[#53173](https://github.com/openai/codex/pull/53173)） 
  - Codex 可以并行运行相互独立的只读工具，包括用于查询技能、记忆和对话历史记录的工具。（[#52245](https://github.com/openai/codex/pull/52245)） 
  - 符合条件的账户默认启用 Daybreak。如果服务器提供访问权限，使用 OpenAI API 密钥运行 `codex exec` 时也可以选择 Daybreak。（[#53701](https://github.com/openai/codex/pull/53701)、[#53717](https://github.com/openai/codex/pull/53717)） 

## 问题修复

  - 恢复已保存的线程时，Codex 会还原该线程的权限和已获批准的网络访问，同时遵循显式覆盖设置和当前的受管理策略。（[#53150](https://github.com/openai/codex/pull/53150)、[#53419](https://github.com/openai/codex/pull/53419)、[#53424](https://github.com/openai/codex/pull/53424)） 
  - 网络代理现在会在 DNS 查询前检查权限，拒绝重复的 `Host` 请求头，并防止凭据别名绕过检查钩子。（[#51650](https://github.com/openai/codex/pull/51650)、[#52661](https://github.com/openai/codex/pull/52661)、[#53506](https://github.com/openai/codex/pull/53506)） 
  - 切换线程后，可以使用 `/side` 返回已有的旁支对话。对待答问题的回复也会发回提出问题的线程。（[#52184](https://github.com/openai/codex/pull/52184)、[#53436](https://github.com/openai/codex/pull/53436)） 
  - 在 Windows 上，`Ctrl+V` 和 `Shift+Insert` 现在既能粘贴文本，也能粘贴图像。在 WSL 上，多次粘贴会复用剪贴板读取器，复制操作超时后会结束，避免卡住。（[#53224](https://github.com/openai/codex/pull/53224)、[#52967](https://github.com/openai/codex/pull/52967)、[#53453](https://github.com/openai/codex/pull/53453)） 
  - 即使子进程一直保持输出管道打开，本地命令也能及时结束。远程命令会保留延迟到达的输出，以便在最后一次轮询时收集。（[#52652](https://github.com/openai/codex/pull/52652)、[#53331](https://github.com/openai/codex/pull/53331)、[#53622](https://github.com/openai/codex/pull/53622)） 
  - 执行无关命令后，`codex exec` 不再重复打印同一份文件差异。（[#53444](https://github.com/openai/codex/pull/53444)） 

## 文档

  - 更新了随附的 OpenAI Docs 迁移指南，说明迁移到 GPT-6 系列时应考虑的事项，涵盖各模型的推理、工具使用和数据驻留。（[#51768](https://github.com/openai/codex/pull/51768)） 
  - 更清楚地说明了 Linux 沙盒如何使用 bubblewrap 隔离文件系统，以及如何使用 seccomp 过滤系统调用。（[#52610](https://github.com/openai/codex/pull/52610)） 

## 维护

  - Codex 现已改用其标准 shell 执行器，不再随包提供打过补丁的 `zsh`。如果配置使用了已停用的 shell 标志，Codex 会显示迁移提示。（[#52160](https://github.com/openai/codex/pull/52160)、[#52213](https://github.com/openai/codex/pull/52213)） 
  - 从打包的二进制文件中剥离符号，减小了 Linux 和 macOS 发布包的体积。原始构建产物中仍保留这些符号。（[#52178](https://github.com/openai/codex/pull/52178)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.162.0...rust-v0.163.0](https://github.com/openai/codex/compare/rust-v0.162.0...rust-v0.163.0)

  - [#51539](https://github.com/openai/codex/pull/51539) 实时会话接入时识别完成状态，并支持仅断开指定会话 [@zahan-oai](https://github.com/zahan-oai) 
  - [#51547](https://github.com/openai/codex/pull/51547) 允许选择停用 Windows MXC 沙盒 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51556](https://github.com/openai/codex/pull/51556) 取消时完成动态工具的生命周期清理 [@mikelam-oai](https://github.com/mikelam-oai) 
  - [#51575](https://github.com/openai/codex/pull/51575) 开放软件包组装辅助函数，并支持 gzip 压缩的 DotSlash 产物 [@bolinfest](https://github.com/bolinfest) 
  - [#51595](https://github.com/openai/codex/pull/51595) 允许 `thread/list` 按 ID 排除线程 [@btraut-openai](https://github.com/btraut-openai) 
  - [#51602](https://github.com/openai/codex/pull/51602) 区分线程列表获取失败和历史记录已全部列出的情况 [@btraut-openai](https://github.com/btraut-openai) 
  - [#51611](https://github.com/openai/codex/pull/51611) 发出信号，表明已放弃未获答复的 MCP 引导式提取请求 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#51627](https://github.com/openai/codex/pull/51627) 分离助手上下文，使 Guardian 快照前缀保持稳定 [@jif-oai](https://github.com/jif-oai) 
  - [#51642](https://github.com/openai/codex/pull/51642) 修复带类型的章节内容在处理保留的上下文时出现的问题 [@jif-oai](https://github.com/jif-oai) 
  - [#51650](https://github.com/openai/codex/pull/51650) 要求代理先验证主机名已获授权，再执行 DNS 查询 [@jif-oai](https://github.com/jif-oai) 
  - [#51651](https://github.com/openai/codex/pull/51651) 持久化保存 Guardian 审核失败记录，以便重启后生成报告 [@jif-oai](https://github.com/jif-oai) 
  - [#51652](https://github.com/openai/codex/pull/51652) 为 apply_patch 对 AGENTS.md 所做的更改记录遥测数据 [@jif-oai](https://github.com/jif-oai) 
  - [#51678](https://github.com/openai/codex/pull/51678) 将 Windows 沙盒测试移入专用的集成测试二进制文件 [@jif-oai](https://github.com/jif-oai) 
  - [#51683](https://github.com/openai/codex/pull/51683) 在复用审核器的历史记录前回滚过期的 Guardian 审核 [@olliem-oai](https://github.com/olliem-oai) 
  - [#51689](https://github.com/openai/codex/pull/51689) 在 HTTP 请求头取消测试中等待辅助程序完成 [@jif-oai](https://github.com/jif-oai) 
  - [#51690](https://github.com/openai/codex/pull/51690) 为代码模式下工具描述的排列顺序添加功能开关 [@swastik-oai](https://github.com/swastik-oai) 
  - [#51704](https://github.com/openai/codex/pull/51704) 在代码模式中遵循工具描述优先的排列顺序 [@swastik-oai](https://github.com/swastik-oai) 
  - [#51710](https://github.com/openai/codex/pull/51710) 修复外部身份验证刷新测试中发现阶段的竞态问题 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#51734](https://github.com/openai/codex/pull/51734) 为 Guardian 审核加载已持久化的发送方上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#51755](https://github.com/openai/codex/pull/51755) 复用 MCP 处理程序元数据进行缓存比较 [@owenlin0](https://github.com/owenlin0) 
  - [#51761](https://github.com/openai/codex/pull/51761) 减少代码模式运行时对工具元数据的克隆 [@akira-oai](https://github.com/akira-oai) 
  - [#51768](https://github.com/openai/codex/pull/51768) 将 OpenAI Docs 的迁移指南扩展至 GPT-6 模型系列 [@kkahadze-oai](https://github.com/kkahadze-oai) 
  - [#51775](https://github.com/openai/codex/pull/51775) 防止遥测和 SQLite 日志触发递归的 Tokio 追踪 [@zbarsky-openai](https://github.com/zbarsky-openai) 
  - [#51786](https://github.com/openai/codex/pull/51786) 在多次执行请求之间保留沙盒覆盖设置 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51794](https://github.com/openai/codex/pull/51794) 在 Amazon Bedrock 上标明 GPT-6.1 Sol 支持 Ultrafast [@celia-oai](https://github.com/celia-oai) 
  - [#51800](https://github.com/openai/codex/pull/51800) 移除扩展注册表测试中重复的字段初始化代码 [@anp-oai](https://github.com/anp-oai) 
  - [#51808](https://github.com/openai/codex/pull/51808) 保留 MCP 用户验证失败原因以供诊断 [@berkdeniz-oai](https://github.com/berkdeniz-oai) 
  - [#51812](https://github.com/openai/codex/pull/51812) 默认启用即时中断 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51819](https://github.com/openai/codex/pull/51819) 将 MXC 沙盒迁移至 1.0.0 版 SDK [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51822](https://github.com/openai/codex/pull/51822) 修复 Windows 运行时 ACL 时避免共享冲突 [@johnl-oai](https://github.com/johnl-oai) 
  - [#51823](https://github.com/openai/codex/pull/51823) 与已准备好的调用共享 MCP 绑定工具的元数据 [@owenlin0](https://github.com/owenlin0) 
  - [#51828](https://github.com/openai/codex/pull/51828) 添加基于策略的文件内容完整性检查 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51831](https://github.com/openai/codex/pull/51831) 为 MXC 沙盒添加完整性检查依赖和策略准备步骤 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51835](https://github.com/openai/codex/pull/51835) 默认允许中断代码模式 [@won-openai](https://github.com/won-openai) 
  - [#51840](https://github.com/openai/codex/pull/51840) 为沙盒完整性检查添加 bubblewrap 后端 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51841](https://github.com/openai/codex/pull/51841) 为沙盒完整性检查添加 macOS Seatbelt 后端 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51842](https://github.com/openai/codex/pull/51842) 添加沙盒完整性检查执行器，并记录结果和耗时指标 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51843](https://github.com/openai/codex/pull/51843) 在执行命令和文件系统操作前检查沙盒完整性 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51847](https://github.com/openai/codex/pull/51847) 在 Bazel 的 Rust 构建中保留 Cargo 包名 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51848](https://github.com/openai/codex/pull/51848) 使 Bazel 发布构建与 Cargo 保持一致，并修复平台兼容性问题 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51849](https://github.com/openai/codex/pull/51849) 修复针对 Cargo 和 Bazel 调试符号的软件包冒烟测试 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51850](https://github.com/openai/codex/pull/51850) 为 Bazel 发布流程添加暂存归档包 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51855](https://github.com/openai/codex/pull/51855) 为 Codex 软件包构建操作添加 Bazel 支持 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51856](https://github.com/openai/codex/pull/51856) 在构建 Cargo 产物的同时构建 Bazel 发布产物 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#51857](https://github.com/openai/codex/pull/51857) 添加 app-server 提示词前缀兼容性测试 [@jif-oai](https://github.com/jif-oai) 
  - [#51865](https://github.com/openai/codex/pull/51865) 以易读形式显示插件提及，同时保留同名技能 [@canvrno-oai](https://github.com/canvrno-oai) 
  - [#51866](https://github.com/openai/codex/pull/51866) 保留多行异步问题中的换行和链接 [@pash-openai](https://github.com/pash-openai) 
  - [#51868](https://github.com/openai/codex/pull/51868) 为每个采样请求记录工具注册指标 [@akira-oai](https://github.com/akira-oai) 
  - [#51872](https://github.com/openai/codex/pull/51872) 使 app-server 全局配置独立于启动目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51884](https://github.com/openai/codex/pull/51884) 添加可继承父级上下文的实验性预测派生分支 [@liame-oai](https://github.com/liame-oai) 
  - [#51890](https://github.com/openai/codex/pull/51890) 为 Bazel 补上缺失的 `mxc-sdk` UTF-8 资源补丁 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#51892](https://github.com/openai/codex/pull/51892) 截断记录的参数时保留工具调用的完整性信息 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#51893](https://github.com/openai/codex/pull/51893) 记录工具增量更新的指标 [@akira-oai](https://github.com/akira-oai) 
  - [#51895](https://github.com/openai/codex/pull/51895) 报告 WebSocket 续接失败的具体原因 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51896](https://github.com/openai/codex/pull/51896) 在 Windows 沙盒 ACL 诊断信息中保留原生错误 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#51897](https://github.com/openai/codex/pull/51897) 为网络域名策略使用专用匹配器 [@rafael-oai](https://github.com/rafael-oai) 
  - [#51908](https://github.com/openai/codex/pull/51908) 提出异步问题时遵循用户输入设置 [@mandal-OAI](https://github.com/mandal-OAI) 
  - [#51930](https://github.com/openai/codex/pull/51930) 支持按模型设置函数描述前缀 [@tz-openai](https://github.com/tz-openai) 
  - [#51963](https://github.com/openai/codex/pull/51963) 将压缩分析数据归入对应的语音会话 [@reia-oai](https://github.com/reia-oai) 
  - [#51974](https://github.com/openai/codex/pull/51974) 记录 Windows 沙盒的可用状态及所选后端 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#52034](https://github.com/openai/codex/pull/52034) 卸载空闲的多智能体 v2 子智能体时保留其状态 [@jif-oai](https://github.com/jif-oai) 
  - [#52040](https://github.com/openai/codex/pull/52040) 为取消重新加载智能体的情况添加回归测试 [@jif-oai](https://github.com/jif-oai) 
  - [#52048](https://github.com/openai/codex/pull/52048) 在引导输入持久化测试中覆盖即时中断场景 [@jif-oai](https://github.com/jif-oai) 
  - [#52061](https://github.com/openai/codex/pull/52061) 并发运行 Guardian 对话分类器，并保留操作顺序 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#52062](https://github.com/openai/codex/pull/52062) 添加场景测试，验证工作单元因空闲被逐出后仍能保留上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#52065](https://github.com/openai/codex/pull/52065) 要求 Guardian 解析器的输入包含评估文本 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#52081](https://github.com/openai/codex/pull/52081) 修复已断开连接的多智能体 v2 子智能体的空闲清理逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#52119](https://github.com/openai/codex/pull/52119) 在命令环境中提供发起该命令的工具调用元数据 [@leo-oai](https://github.com/leo-oai) 
  - [#52160](https://github.com/openai/codex/pull/52160) 移除使用补丁版 zsh 的 shell 执行后端 [@jif-oai](https://github.com/jif-oai) 
  - [#52164](https://github.com/openai/codex/pull/52164) 允许配置环境上下文中的日期和时区 [@surajs-oai](https://github.com/surajs-oai) 
  - [#52176](https://github.com/openai/codex/pull/52176) 在启动时显示 AWS GovCloud 指引，并记住用户的确认状态 [@jackz100](https://github.com/jackz100) 
  - [#52177](https://github.com/openai/codex/pull/52177) 为软件包归档下载设置 User-Agent [@bolinfest](https://github.com/bolinfest) 
  - [#52178](https://github.com/openai/codex/pull/52178) 从发布包中由源码构建的二进制文件里剥离符号 [@bolinfest](https://github.com/bolinfest) 
  - [#52182](https://github.com/openai/codex/pull/52182) 向本地 MCP 服务器提供经过验证的沙盒启动器 [@bolinfest](https://github.com/bolinfest) 
  - [#52183](https://github.com/openai/codex/pull/52183) 允许为智能体留言板频道添加说明 [@jif-oai](https://github.com/jif-oai) 
  - [#52184](https://github.com/openai/codex/pull/52184) 切换线程时保留旁支对话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52193](https://github.com/openai/codex/pull/52193) 在 Windows 上强制执行受管理的 MXC 要求 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#52195](https://github.com/openai/codex/pull/52195) 分别跟踪上下文各部分的来源 [@tz-openai](https://github.com/tz-openai) 
  - [#52200](https://github.com/openai/codex/pull/52200) 允许在搜索期间启用或停用插件，并在刷新时保留筛选条件 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52203](https://github.com/openai/codex/pull/52203) 在 iTerm2 会话中提供 Codex 生命周期状态 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52213](https://github.com/openai/codex/pull/52213) Codex 软件包不再随附补丁版 zsh [@jif-oai](https://github.com/jif-oai) 
  - [#52215](https://github.com/openai/codex/pull/52215) 对独立运行的 MCP 命令强制执行应用网络策略 [@lsingh-oai](https://github.com/lsingh-oai) 
  - [#52220](https://github.com/openai/codex/pull/52220) 允许配置插件的默认启用策略 [@stevenlee-oai](https://github.com/stevenlee-oai) 
  - [#52223](https://github.com/openai/codex/pull/52223) 对守护进程更新强制执行应用网络策略 [@jackz100](https://github.com/jackz100) 
  - [#52225](https://github.com/openai/codex/pull/52225) 修复 Windows MXC 偏好设置测试中重建配置的调用 [@virajrai-oai](https://github.com/virajrai-oai) 
  - [#52226](https://github.com/openai/codex/pull/52226) 在 iTerm2 会话状态中包含前台活动 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52228](https://github.com/openai/codex/pull/52228) 在 TUI 中选择 Daybreak 时遵循 API 密钥的功能访问限制 [@julee-oai](https://github.com/julee-oai) 
  - [#52234](https://github.com/openai/codex/pull/52234) 在 exec-server WebSocket 握手中支持请求 ID [@mattj-openai](https://github.com/mattj-openai) 
  - [#52235](https://github.com/openai/codex/pull/52235) 出现会话缺失错误后恢复 gRPC 代码模式会话 [@surajs-oai](https://github.com/surajs-oai) 
  - [#52241](https://github.com/openai/codex/pull/52241) 单独保留子智能体的能力，使其独立于派生时继承的历史记录 [@anp-oai](https://github.com/anp-oai) 
  - [#52245](https://github.com/openai/codex/pull/52245) 允许并行执行只读工具 [@zamoshchin-openai](https://github.com/zamoshchin-openai) 
  - [#52250](https://github.com/openai/codex/pull/52250) 允许用户主动启用 Guardian 对编排器连接器身份的信任 [@ankushg](https://github.com/ankushg) 
  - [#52256](https://github.com/openai/codex/pull/52256) 统一文档、Web 资源和示例脚本的格式 [@anp-oai](https://github.com/anp-oai) 
  - [#52268](https://github.com/openai/codex/pull/52268) 在已执行工具调用的元数据中保留较大的参数 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#52270](https://github.com/openai/codex/pull/52270) 允许在全屏 TUI 的底部栏中选择文本 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52273](https://github.com/openai/codex/pull/52273) 在 TUI 中添加可配置的前缀键快捷方式，并持续显示快捷键提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52274](https://github.com/openai/codex/pull/52274) 为 Guardian 审核和后台评分添加结构化追踪 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#52277](https://github.com/openai/codex/pull/52277) 在网络域名匹配中保留 UTF-8 字节语义 [@rafael-oai](https://github.com/rafael-oai) 
  - [#52278](https://github.com/openai/codex/pull/52278) 停用分析功能时仍遵循自定义 OTLP 指标导出器设置 [@jackz100](https://github.com/jackz100) 
  - [#52288](https://github.com/openai/codex/pull/52288) 移除扩展注册表测试中重复的字段初始化代码 [@anp-oai](https://github.com/anp-oai) 
  - [#52295](https://github.com/openai/codex/pull/52295) 每批命名空间增量更新仅发出一条开发者通知 [@akira-oai](https://github.com/akira-oai) 
  - [#52299](https://github.com/openai/codex/pull/52299) 将 Bazel 发布作业设为仅供参考 [@anp-oai](https://github.com/anp-oai) 
  - [#52302](https://github.com/openai/codex/pull/52302) 允许用户为通过代理连接的沙盒会话主动启用凭据遮蔽 [@winston-openai](https://github.com/winston-openai) 
  - [#52304](https://github.com/openai/codex/pull/52304) 在受管理的守护进程设置中持久化保存远程控制 RPC 偏好 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52325](https://github.com/openai/codex/pull/52325) 在 Responses 轮次元数据中跟踪历史记录的初始化 [@anp-oai](https://github.com/anp-oai) 
  - [#52329](https://github.com/openai/codex/pull/52329) 移除逐项记录内容来源的元数据 [@anp-oai](https://github.com/anp-oai) 
  - [#52330](https://github.com/openai/codex/pull/52330) 重新映射终端超链接前，将换行后的源范围限制在有效边界内 [@bc-openai](https://github.com/bc-openai) 
  - [#52337](https://github.com/openai/codex/pull/52337) 持久化保存线程阅读状态，并在更新时校验修订版本 [@btraut-openai](https://github.com/btraut-openai) 
  - [#52350](https://github.com/openai/codex/pull/52350) 在 App Server 中提供实验性的线程阅读状态持久化功能 [@btraut-openai](https://github.com/btraut-openai) 
  - [#52363](https://github.com/openai/codex/pull/52363) 扩展 realtime v3 的语音支持 [@jacksonmoody-oai](https://github.com/jacksonmoody-oai) 
  - [#52381](https://github.com/openai/codex/pull/52381) 在 gRPC 代码模式中保留各会话的独立路由 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#52384](https://github.com/openai/codex/pull/52384) 在线程阅读状态变更时通知订阅方 [@btraut-openai](https://github.com/btraut-openai) 
  - [#52395](https://github.com/openai/codex/pull/52395) 为 app-server 添加实验性的线程阅读状态更新功能 [@btraut-openai](https://github.com/btraut-openai) 
  - [#52418](https://github.com/openai/codex/pull/52418) 粘贴以换行符结尾的文本时避免多出一行空白引用 [@bc-openai](https://github.com/bc-openai) 
  - [#52535](https://github.com/openai/codex/pull/52535) 完整派生智能体时，允许用户选择保留历史记录前缀 [@jif-oai](https://github.com/jif-oai) 
  - [#52557](https://github.com/openai/codex/pull/52557) 在 Herdr 会话中将剪贴板复制操作转发到终端 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52568](https://github.com/openai/codex/pull/52568) 提供留言板权限信息和结构化的拒绝结果 [@jif-oai](https://github.com/jif-oai) 
  - [#52591](https://github.com/openai/codex/pull/52591) 修复远程环境和会话替换测试中的竞态问题 [@jif-oai](https://github.com/jif-oai) 
  - [#52608](https://github.com/openai/codex/pull/52608) 将 `hyper` 升级至 1.11.1，并测试连接关闭行为 [@jif-oai](https://github.com/jif-oai) 
  - [#52610](https://github.com/openai/codex/pull/52610) 更新 Linux 沙盒的命名和文档，使其与所用的 bubblewrap 和 seccomp 一致 [@bolinfest](https://github.com/bolinfest) 
  - [#52621](https://github.com/openai/codex/pull/52621) 为本地智能体留言板添加模板设置步骤 [@jif-oai](https://github.com/jif-oai) 
  - [#52629](https://github.com/openai/codex/pull/52629) 整合本地留言板的存储辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#52635](https://github.com/openai/codex/pull/52635) 未通过 ChatGPT 身份验证时，跳过对后台工作空间路由信息的读取 [@joesavona](https://github.com/joesavona) 
  - [#52637](https://github.com/openai/codex/pull/52637) 添加按 ID 查询线程条目的实验性功能 [@btraut-openai](https://github.com/btraut-openai) 
  - [#52640](https://github.com/openai/codex/pull/52640) 将中断的目标续行计入无活动次数上限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52648](https://github.com/openai/codex/pull/52648) 仅对通过 CLI 显式覆盖的设置检查守护进程功能兼容性 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52652](https://github.com/openai/codex/pull/52652) 限制进程退出后本地 exec-server 等待读取剩余输出的时间 [@jif-oai](https://github.com/jif-oai) 
  - [#52659](https://github.com/openai/codex/pull/52659) 允许用户主动启用子智能体的模型上下文默认设置 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#52660](https://github.com/openai/codex/pull/52660) 让 shell 快照测试能处理以任一顺序到达的完成事件 [@jif-oai](https://github.com/jif-oai) 
  - [#52661](https://github.com/openai/codex/pull/52661) 防止经中介提供的凭据别名绕过 MITM 钩子 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#52671](https://github.com/openai/codex/pull/52671) 为已提交的工具输出添加保留标注 [@won-openai](https://github.com/won-openai) 
  - [#52674](https://github.com/openai/codex/pull/52674) 将 exec-server 测试夹具移至共享测试支持代码 [@anp-oai](https://github.com/anp-oai) 
  - [#52676](https://github.com/openai/codex/pull/52676) 根据所有者提供的配置刷新已持久化的能力根节点 [@teddywyly-oai](https://github.com/teddywyly-oai) 
  - [#52679](https://github.com/openai/codex/pull/52679) 为 exec-server 配置读取添加超时处理 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#52681](https://github.com/openai/codex/pull/52681) 在代码模式中拒绝 Serde JSON 保留键 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#52682](https://github.com/openai/codex/pull/52682) 修复密码前验证 Windows 沙盒账户 [@zm-oai](https://github.com/zm-oai) 
  - [#52685](https://github.com/openai/codex/pull/52685) 在序列化输出期间保留代码模式的取消状态 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#52686](https://github.com/openai/codex/pull/52686) 允许用户选择保留轮次中的工具输出 [@won-openai](https://github.com/won-openai) 
  - [#52689](https://github.com/openai/codex/pull/52689) 将每个轮次的 Cyber 访问计划转发给 Guardian [@daneschneider-oai](https://github.com/daneschneider-oai) 
  - [#52696](https://github.com/openai/codex/pull/52696) 修复 Windows 目录联接点的市场路径匹配问题 [@zm-oai](https://github.com/zm-oai) 
  - [#52700](https://github.com/openai/codex/pull/52700) 将 exec-server 的稳定兼容性基线更新至 Codex 0.162.1 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#52702](https://github.com/openai/codex/pull/52702) 请求失败后通过系统代理重试引导阶段的 GET 请求 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#52707](https://github.com/openai/codex/pull/52707) 将 Windows MXC 沙盒迁移至拆分后的 MXC crate [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#52721](https://github.com/openai/codex/pull/52721) 说明服务器关闭期间创建会话失败的原因 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52723](https://github.com/openai/codex/pull/52723) 允许用户为代码模式宿主主动启用通过 stdio 传输的 gRPC [@cconger](https://github.com/cconger) 
  - [#52724](https://github.com/openai/codex/pull/52724) 为 exec-server 的初始连接尝试添加观察器 [@aaronl-openai](https://github.com/aaronl-openai) 
  - [#52725](https://github.com/openai/codex/pull/52725) 使用 OSC 7501 报告终端程序状态 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52736](https://github.com/openai/codex/pull/52736) 允许模型目录覆盖工具增量更新通知 [@akira-oai](https://github.com/akira-oai) 
  - [#52742](https://github.com/openai/codex/pull/52742) 允许用户为 OpenAI 请求主动启用输出 Token 重放 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#52748](https://github.com/openai/codex/pull/52748) 使代码模式中的 `exit()` 停止整个单元 [@cconger](https://github.com/cconger) 
  - [#52756](https://github.com/openai/codex/pull/52756) 对语音会话故障进行分类，并记录最终结果 [@bc-openai](https://github.com/bc-openai) 
  - [#52778](https://github.com/openai/codex/pull/52778) 允许点击对话记录中置顶的提示词 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52825](https://github.com/openai/codex/pull/52825) 接受后续请求前报告执行运行时的重置 [@JenZhao](https://github.com/JenZhao) 
  - [#52923](https://github.com/openai/codex/pull/52923) 提高实时引导时间线测试的稳定性 [@anp-oai](https://github.com/anp-oai) 
  - [#52937](https://github.com/openai/codex/pull/52937) 压缩上下文时保留客户端标记的工具输出 [@won-openai](https://github.com/won-openai) 
  - [#52946](https://github.com/openai/codex/pull/52946) 更新进度时保持智能体指挥中心的行位置稳定 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#52952](https://github.com/openai/codex/pull/52952) 验证代码模式宿主恢复期间的重置通知 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52959](https://github.com/openai/codex/pull/52959) 减少异步 TUI 测试的栈空间占用 [@jif-oai](https://github.com/jif-oai) 
  - [#52964](https://github.com/openai/codex/pull/52964) 短时间内连续收到原始粘贴输入时，推迟重绘自身负责的对话记录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52967](https://github.com/openai/codex/pull/52967) 复用并预热 WSL 剪贴板文本读取器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52968](https://github.com/openai/codex/pull/52968) 在等待终端输入排空超时后，继续保护启动时的模态窗口 [@etraut-openai](https://github.com/etraut-openai) 
  - [#52972](https://github.com/openai/codex/pull/52972) 将 `rmcp` 升级至 `3.5.1`，并加强生命周期测试 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#52990](https://github.com/openai/codex/pull/52990) 在 TUI 中添加可搜索的 `/config` 偏好设置面板 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53049](https://github.com/openai/codex/pull/53049) 为 app-server 请求添加与连接绑定的回复句柄 [@bc-openai](https://github.com/bc-openai) 
  - [#53109](https://github.com/openai/codex/pull/53109) 输出插件列表时妥善处理管道断开问题 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53148](https://github.com/openai/codex/pull/53148) 修复存在待处理的 Vim 替换模式按键时启动草稿恢复的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53150](https://github.com/openai/codex/pull/53150) 冷启动恢复线程时还原该线程的权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53152](https://github.com/openai/codex/pull/53152) 允许选择和复制 TUI 中的轮次提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53153](https://github.com/openai/codex/pull/53153) 在 TUI 帮助中显示子智能体导航快捷键 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53155](https://github.com/openai/codex/pull/53155) 确保关闭期间仍可传递远程 app-server 事件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53156](https://github.com/openai/codex/pull/53156) 简化自定义终端绘制 API [@bc-openai](https://github.com/bc-openai) 
  - [#53173](https://github.com/openai/codex/pull/53173) 允许通过 TUI 重启受管理的后台服务器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53201](https://github.com/openai/codex/pull/53201) 归档线程后仍可使用智能体导航 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53224](https://github.com/openai/codex/pull/53224) 在 TUI 中支持 Windows 剪贴板文本粘贴快捷键 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53331](https://github.com/openai/codex/pull/53331) 即使输出流仍处于打开状态，也能完成远程执行的清理 [@jif-oai](https://github.com/jif-oai) 
  - [#53339](https://github.com/openai/codex/pull/53339) 测试输出流仍打开时对远程进程的最后一次轮询 [@jif-oai](https://github.com/jif-oai) 
  - [#53358](https://github.com/openai/codex/pull/53358) 移除部分协议、apply-patch、MCP 和 TUI 测试 [@vb-openai](https://github.com/vb-openai) 
  - [#53369](https://github.com/openai/codex/pull/53369) 即使智能体留言板不可用，也允许执行轮次 [@jif-oai](https://github.com/jif-oai) 
  - [#53382](https://github.com/openai/codex/pull/53382) 在依赖项审计中忽略 unsafe-libyaml 安全通告 [@swastik-oai](https://github.com/swastik-oai) 
  - [#53389](https://github.com/openai/codex/pull/53389) 使用缓存的登录凭据进行 Guardian 决策 [@swastik-oai](https://github.com/swastik-oai) 
  - [#53393](https://github.com/openai/codex/pull/53393) 区分 Guardian 父级上下文压缩失败的不同原因 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#53400](https://github.com/openai/codex/pull/53400) 添加具有固定运行时访问权限的显式本地留言板连接 [@jif-oai](https://github.com/jif-oai) 
  - [#53412](https://github.com/openai/codex/pull/53412) 按操作系统隔离 arg0 辅助程序目录 [@jif-oai](https://github.com/jif-oai) 
  - [#53419](https://github.com/openai/codex/pull/53419) 加载配置时还原已保存的线程权限 [@jif-oai](https://github.com/jif-oai) 
  - [#53424](https://github.com/openai/codex/pull/53424) 为冷启动恢复线程时还原网络授权添加回归测试 [@jif-oai](https://github.com/jif-oai) 
  - [#53426](https://github.com/openai/codex/pull/53426) 保留 Windows 运行时注册失败的诊断信息 [@zm-oai](https://github.com/zm-oai) 
  - [#53429](https://github.com/openai/codex/pull/53429) 使配置开关即时生效，并改进设置导航 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53436](https://github.com/openai/codex/pull/53436) 将 TUI 请求的回复发回发起请求的连接和线程 [@bc-openai](https://github.com/bc-openai) 
  - [#53438](https://github.com/openai/codex/pull/53438) 停止根据 `TERM_SESSION_ID` 识别 Apple 终端 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53440](https://github.com/openai/codex/pull/53440) 在 16 色终端上保留状态行的强调色 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53443](https://github.com/openai/codex/pull/53443) 对原生 Windows Bazel 测试使用本地 MSVC 工具链 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53444](https://github.com/openai/codex/pull/53444) 在 `codex exec` 的人类可读输出中省略重复的轮次差异 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53451](https://github.com/openai/codex/pull/53451) 将不完整的响应视为终止性错误 [@jif-oai](https://github.com/jif-oai) 
  - [#53452](https://github.com/openai/codex/pull/53452) 在轮次完成记录的过程中停止接收新输入 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53453](https://github.com/openai/codex/pull/53453) 在 WSL 上优先使用 Windows 剪贴板，并限制复制尝试的等待时间 [@etraut-openai](https://github.com/etraut-openai) 
  - [#53485](https://github.com/openai/codex/pull/53485) 将 `quinn-proto` 更新至 0.11.18 [@smurching-oai](https://github.com/smurching-oai) 
  - [#53496](https://github.com/openai/codex/pull/53496) 保存后刷新时保留尚待应用的 Effects 开关更改 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53506](https://github.com/openai/codex/pull/53506) 在网络代理中拒绝重复的 Host 请求头 [@jfoo-oai](https://github.com/jfoo-oai) 
  - [#53556](https://github.com/openai/codex/pull/53556) 整合 TUI 中重复的修饰键处理和终端颜色缓存逻辑 [@bc-openai](https://github.com/bc-openai) 
  - [#53595](https://github.com/openai/codex/pull/53595) 添加异步压缩功能配置 [@rka-oai](https://github.com/rka-oai) 
  - [#53606](https://github.com/openai/codex/pull/53606) 调整压缩辅助函数以支持后台请求 [@rka-oai](https://github.com/rka-oai) 
  - [#53614](https://github.com/openai/codex/pull/53614) 为推测性远程 V2 压缩添加基础设施 [@rka-oai](https://github.com/rka-oai) 
  - [#53617](https://github.com/openai/codex/pull/53617) 允许隐藏原生工具，同时保留多智能体 V2 运行时 [@jif-oai](https://github.com/jif-oai) 
  - [#53620](https://github.com/openai/codex/pull/53620) 在远程 V2 压缩中复用后台结果 [@rka-oai](https://github.com/rka-oai) 
  - [#53622](https://github.com/openai/codex/pull/53622) 保留远程执行的输出，直到输出被收集 [@jif-oai](https://github.com/jif-oai) 
  - [#53628](https://github.com/openai/codex/pull/53628) 为 Guardian 审核已接受的输入记录截断指标 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#53631](https://github.com/openai/codex/pull/53631) 在测试已发现的守护进程的重启行为前，先实例化线程 [@jif-oai](https://github.com/jif-oai) 
  - [#53632](https://github.com/openai/codex/pull/53632) 稳定共享留言板场景中的写入顺序 [@jif-oai](https://github.com/jif-oai) 
  - [#53633](https://github.com/openai/codex/pull/53633) 允许 Guardian Decisions 回退使用环境变量中的 API 密钥 [@swastik-oai](https://github.com/swastik-oai) 
  - [#53654](https://github.com/openai/codex/pull/53654) 创建子智能体时，在创建结果返回前保持其临时状态 [@jif-oai](https://github.com/jif-oai) 
  - [#53657](https://github.com/openai/codex/pull/53657) 在克隆的钩子视图之间共享钩子配置 [@jif-oai](https://github.com/jif-oai) 
  - [#53660](https://github.com/openai/codex/pull/53660) 提取多智能体 v2 中共用的线程创建逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#53668](https://github.com/openai/codex/pull/53668) 改进远程 exec-server 测试的启动诊断信息 [@jif-oai](https://github.com/jif-oai) 
  - [#53670](https://github.com/openai/codex/pull/53670) 将不完整响应的 Token 用量计入统计 [@jif-oai](https://github.com/jif-oai) 
  - [#53672](https://github.com/openai/codex/pull/53672) 在启动恢复期间保持已发现的应用工具可用 [@jif-oai](https://github.com/jif-oai) 
  - [#53673](https://github.com/openai/codex/pull/53673) 使用 GitHub CLI 发布 Rust 版本 [@jif-oai](https://github.com/jif-oai) 
  - [#53678](https://github.com/openai/codex/pull/53678) 在预测派生分支中保留继承的上下文 [@keyz](https://github.com/keyz) 
  - [#53689](https://github.com/openai/codex/pull/53689) 将 API 密钥可用的模型访问计划限定在服务器支持的范围内 [@julee-oai](https://github.com/julee-oai) 
  - [#53691](https://github.com/openai/codex/pull/53691) 在加密压缩预算中计入重放缓存 [@ioanbudea-OAI](https://github.com/ioanbudea-OAI) 
  - [#53693](https://github.com/openai/codex/pull/53693) 在对话记录视图中支持使用键盘选择内容 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#53698](https://github.com/openai/codex/pull/53698) 复用套接字前，中断已取消的分类器响应并读完剩余数据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#53699](https://github.com/openai/codex/pull/53699) 取消超出工具调用延迟窗口的 Guardian V2 分类任务 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#53701](https://github.com/openai/codex/pull/53701) 在 CLI 中默认启用 Daybreak，并强制检查后台轮次是否符合使用条件 [@julee-oai](https://github.com/julee-oai) 
  - [#53706](https://github.com/openai/codex/pull/53706) 在迁移外部智能体时保留 URL 和电子邮件地址 [@jif-oai](https://github.com/jif-oai) 
  - [#53709](https://github.com/openai/codex/pull/53709) 将 MCP 沙盒策略与启动器元数据分离 [@bolinfest](https://github.com/bolinfest) 
  - [#53717](https://github.com/openai/codex/pull/53717) 默认为使用 API 密钥的会话启用 Cyber 访问计划 [@julee-oai](https://github.com/julee-oai) 
  - [#53723](https://github.com/openai/codex/pull/53723) 通过 exec-server RPC 接入 V2 能力发现机制 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.163.0) 

<a name="section-72"></a>

###   GPT-5.5 在 Codex 中下线   

自 2026 年 10 月 14 日太平洋夏令时间中午 12 点（UTC 19:00）起，使用 ChatGPT 账号登录 Codex 的用户将无法再使用 GPT-5.5。OpenAI API 和使用 API 密钥进行身份验证的 Codex 会话不受影响。

如果您的套餐和客户端均支持 GPT-6.1 Sol（`gpt-6.1-sol`），请使用该模型。请更新仍选用 `gpt-5.5` 的工作空间默认设置、已保存的模型设置、托管配置、自定义智能体、计划任务和脚本。

有关各套餐的替代模型，请参阅 [GPT-5.5 下线说明](models.md#gpt-55-retirement)。管理员指南请参阅[工作空间模型可用性](enterprise/workspace-model-availability.md#prepare-for-the-gpt-55-retirement)。

<a name="section-73"></a>

###   ChatGPT iOS 版  1.2026.279   

### 新功能

  - 现在，点按文件引用即可直接在文件查看器中打开相应文件。 
  - 您可以收起整个“项目”区域，更快地找到最近的任务。 

### 改进与问题修复

  - 任务和对话线程加载更快。重新连接时，您仍能看到已保存的任务名称和最近的消息。 
  - 已发送的提示现在会按 Markdown 格式显示，您的回复上方会以引用形式显示原问题。 
  - 消息加入队列后会立即显示。当前对话轮次中断时，排队消息也能得到更可靠的处理。 
  - Markdown 文件默认以渲染视图打开。 
  - 技能名称更清晰，输入标点符号后的自动补全效果也有所改善。 
  - 修复了 iPad 上“重命名”提示和用量百分比未显示的问题。 
  - 返回任务列表时，规划模式会保持选中状态。 
  - 自定义权限模式现在会遵循项目中定义的权限。 
  - 任务小组件运行更可靠，即使为 Codex 启用了本地身份验证也是如此。 
  - 用量小组件现在可以适配仅设有每周限额的账户。 
  - 连接出错时，您可以点按“重试”，已保存的消息仍会显示。 
  - 修复了纯图片消息中显示图片原始 URL 的问题。 

<a name="section-74"></a>

###   Codex 的编辑器预测功能   

Codex 桌面应用新增了编辑器预测功能，可为您的下一条消息提供类似自动补全的建议。Codex 回复后，会根据当前对话在消息输入框中建议一条后续提示词。您可以按 Tab 键接受建议，将其作为可编辑的草稿，也可以自行输入消息。接受建议后，草稿不会自动发送。

这项功能目前处于测试阶段，面向受支持地区年满 18 岁且订阅了 ChatGPT Pro 个人套餐的用户。您可以在使用 GPT-6 Astra 或 GPT-6.1 Sol 的本地或 SSH 对话中使用这项功能。

了解有关[编辑器预测功能](features/composer-predictions.md)的更多信息。

<a name="section-75"></a>

###   Codex CLI 0.162.1   

````
$ npm install -g @openai/codex@0.162.1
````

查看详情  

## 问题修复

  - 修复了异步提问包含多行文本时 TUI 崩溃的问题。现在会保留换行符和完整的超链接目标地址。（[#51866](https://github.com/openai/codex/pull/51866)） 
  - 修复了因正在运行的后台服务器的功能设置与 CLI 默认设置不一致而导致的启动失败问题。现在仅对通过命令行显式覆盖的功能设置进行兼容性检查。（[#52648](https://github.com/openai/codex/pull/52648)） 

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.162.0...rust-v0.162.1](https://github.com/openai/codex/compare/rust-v0.162.0...rust-v0.162.1)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.162.1) 

<a name="section-76"></a>

###   Codex App  26.1007   

包含截至 2026 年 10 月 13 日的更新。

### 性能改进与问题修复

  - 修复了队列中的消息一直停留在发送中状态的问题，并恢复了应用辅助窗口中的引导功能。 
  - 改进了更改面板中的滚动体验，让文件间的切换更加顺畅。 
  - 当工具调用需要审批，但当前聊天的权限设置不允许请求审批时，应用现在会更清楚地说明如何继续，并在有可用链接时提供相应权限设置的链接。 
  - 修复了 Windows 上的一个问题：Codex 检查启动策略后，可能会有一个后台进程继续在 WSL 中运行。 
  - 如果自动化任务计划在同一小时内多次运行（例如在 9:00 和 9:30 各运行一次），每次启动时间最多可能比计划时间提前或推迟 2 分钟。 

<a name="section-77"></a>

###   Codex 和 ChatGPT 工作中的 GPT-6.1 Sol 极速模式   

在 Codex 和 ChatGPT 工作中，极速模式可加快 GPT-6.1 Sol 生成 Token 的速度。

极速模式适用于 500 美元档的 Pro 套餐，以及符合条件的 Enterprise 和 Edu 套餐。Enterprise 工作空间默认关闭极速模式，工作空间所有者必须手动启用。GPT-6.1 Sol 极速模式支持在美国和欧洲（欧洲经济区及瑞士）进行推理驻留。

有关套餐和工作空间的要求，请参阅[极速模式](agent-configuration/speed.md#ultrafast-mode)。有关模型使用指南，请参阅[模型](models.md#gpt-61-sol)。有关用量和额度费率，请参阅[定价](pricing.md)。

<a name="section-78"></a>

###   Codex CLI 0.162.0   

````
$ npm install -g @openai/codex@0.162.0
````

查看详情  

## 新功能

  - 启用工作树功能后，可使用新增工具从受信任的本地项目创建托管 Git 工作树，并列出这些工作树。（[#50148](https://github.com/openai/codex/pull/50148)） 
  - 在智能体命令中心按 `p` 可置顶任务。如果服务器支持共享置顶，任务会保存在共享的“已置顶”分组中。（[#51500](https://github.com/openai/codex/pull/51500)） 
  - 使用 `/copy` 可浏览并复制会话记录中的文本块，使用 `Ctrl+Insert` 可复制选中内容，还可通过 `tui.mouse_scroll_speed` 调整鼠标滚轮的滚动速度。（[#50434](https://github.com/openai/codex/pull/50434)、[#50215](https://github.com/openai/codex/pull/50215)、[#50209](https://github.com/openai/codex/pull/50209)） 
  - 审批标题、问题、MCP 提示、警告、横幅和验证提示中的 URL 现在都可以点击，即使链接跨行显示也可以点击。（[#51439](https://github.com/openai/codex/pull/51439)、[#51449](https://github.com/openai/codex/pull/51449)、[#51450](https://github.com/openai/codex/pull/51450)、[#51451](https://github.com/openai/codex/pull/51451)、[#51452](https://github.com/openai/codex/pull/51452)、[#51458](https://github.com/openai/codex/pull/51458)） 
  - 可为兼容 Responses 的自定义模型提供方配置实时网页访问和远程上下文压缩能力。（[#50459](https://github.com/openai/codex/pull/50459)） 
  - 新增 JavaScript 辅助函数，可在每个 Promise 兑现或被拒绝时流式输出其结果。在代码模式中，用户还可主动启用按相关性排序的工具搜索。（[#51126](https://github.com/openai/codex/pull/51126)、[#51209](https://github.com/openai/codex/pull/51209)） 

## 错误修复

  - 新建 TUI 线程时采用服务器默认的模型和推理摘要设置，同时保留启动时显式指定的覆盖设置。（[#50013](https://github.com/openai/codex/pull/50013)、[#50811](https://github.com/openai/codex/pull/50811)、[#50913](https://github.com/openai/codex/pull/50913)） 
  - 使用 `apply_patch` 更新文件时会保留已有的 CRLF 行尾，无需手动启用。（[#51203](https://github.com/openai/codex/pull/51203)） 
  - 修复禁止访问多个文件时 Linux 沙盒无法启动的问题，拒绝使用沙盒内可写的可执行文件构建沙盒，并防止 ripgrep 配置削弱 glob 拒绝规则的限制。（[#50059](https://github.com/openai/codex/pull/50059)、[#51211](https://github.com/openai/codex/pull/51211)、[#51407](https://github.com/openai/codex/pull/51407)、[#51527](https://github.com/openai/codex/pull/51527)） 
  - 恢复 Windows 10 上通过盘符路径正常访问文件的能力，并使 Windows 沙盒的临时目录权限与子进程环境一致。（[#51511](https://github.com/openai/codex/pull/51511)、[#51512](https://github.com/openai/codex/pull/51512)） 
  - 遇到可重试的 Responses 或 WebSocket 故障时，按服务器通过 `Retry-After` 建议的时间重试。（[#50418](https://github.com/openai/codex/pull/50418)、[#51440](https://github.com/openai/codex/pull/51440)） 
  - 修复了在存在 PowerShell 7 模块路径的情况下通过 Windows PowerShell 安装时验证归档文件校验和的问题。（[#51257](https://github.com/openai/codex/pull/51257)） 

## 维护工作

  - 随 Windows 版本发布已签名的 PowerShell 安装程序。（[#51158](https://github.com/openai/codex/pull/51158)） 
  - 防止旧稳定版和预发布版替换较新稳定版的下载目标或安装程序别名。（[#51186](https://github.com/openai/codex/pull/51186)、[#51425](https://github.com/openai/codex/pull/51425)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.161.0...rust-v0.162.0](https://github.com/openai/codex/compare/rust-v0.161.0...rust-v0.162.0)

  - [#50013](https://github.com/openai/codex/pull/50013) 启动新 TUI 线程时采用服务器的默认模型设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50018](https://github.com/openai/codex/pull/50018) 为可执行测试夹具使用能安全处理文件描述符的辅助函数 [@jif-oai](https://github.com/jif-oai) 
  - [#50019](https://github.com/openai/codex/pull/50019) 防止 Guardian Decisions API 密钥随环境变量转发 [@swastik-oai](https://github.com/swastik-oai) 
  - [#50026](https://github.com/openai/codex/pull/50026) 在 Guardian 交接的上下文中保留用户设置的限制 [@jif-oai](https://github.com/jif-oai) 
  - [#50035](https://github.com/openai/codex/pull/50035) 在旧版协议模式下逐页获取 MCP 工具 [@jif-oai](https://github.com/jif-oai) 
  - [#50039](https://github.com/openai/codex/pull/50039) 关闭查询后，会话记录中的查找结果仍清晰可读 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#50045](https://github.com/openai/codex/pull/50045) 在会话记录中查找时，仅展开当前匹配项 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#50046](https://github.com/openai/codex/pull/50046) 重新安装工具后，Windows 语音构建的缓存键保持稳定 [@anp-oai](https://github.com/anp-oai) 
  - [#50050](https://github.com/openai/codex/pull/50050) 将插件和技能快照的作用域限定在各自的步骤内 [@sayan-oai](https://github.com/sayan-oai) 
  - [#50052](https://github.com/openai/codex/pull/50052) 在恢复的 TUI 回答草稿中保留问题上下文 [@imac-oai](https://github.com/imac-oai) 
  - [#50054](https://github.com/openai/codex/pull/50054) 直接在追踪订阅器上检查对 Token 估算值的过滤 [@tamird](https://github.com/tamird) 
  - [#50058](https://github.com/openai/codex/pull/50058) 将 Windows 绑定升级到 `windows-sys` 0.61.2 [@tamird](https://github.com/tamird) 
  - [#50059](https://github.com/openai/codex/pull/50059) 修复禁止访问多个文件时 Linux 沙盒无法启动的问题 [@yuzhu-oai](https://github.com/yuzhu-oai) 
  - [#50066](https://github.com/openai/codex/pull/50066) 为 Guardian 的对比分类添加有界的 Decisions 传输机制 [@swastik-oai](https://github.com/swastik-oai) 
  - [#50082](https://github.com/openai/codex/pull/50082) 为新建的 V2 子智能体启用动态工具继承 [@ke-oai](https://github.com/ke-oai) 
  - [#50083](https://github.com/openai/codex/pull/50083) 支持对线程附件进行分页反向查询 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai) 
  - [#50087](https://github.com/openai/codex/pull/50087) 会话被逐出时保留排队中的智能体消息 [@jif-oai](https://github.com/jif-oai) 
  - [#50093](https://github.com/openai/codex/pull/50093) 防止共享指令提供方将任务委派给自身 [@bryanashley](https://github.com/bryanashley) 
  - [#50094](https://github.com/openai/codex/pull/50094) 为 app-server 添加附件所有者查询功能 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai) 
  - [#50099](https://github.com/openai/codex/pull/50099) 为 Guardian V2 添加由用户主动启用的 Decisions 对比功能 [@swastik-oai](https://github.com/swastik-oai) 
  - [#50105](https://github.com/openai/codex/pull/50105) 将聊天输入框底部的逻辑整合到 `footer_state` 中 [@imac-oai](https://github.com/imac-oai) 
  - [#50109](https://github.com/openai/codex/pull/50109) 限制全屏提示的显示范围并支持滚动 [@imac-oai](https://github.com/imac-oai) 
  - [#50112](https://github.com/openai/codex/pull/50112) 集中管理 TUI 加载动画的符号和帧调度 [@imac-oai](https://github.com/imac-oai) 
  - [#50113](https://github.com/openai/codex/pull/50113) 添加原生 gRPC 客户端，用于恢复和连接云端线程 [@bc-openai](https://github.com/bc-openai) 
  - [#50128](https://github.com/openai/codex/pull/50128) 提供正在运行的轮次为下一步选定的模型信息 [@sayan-oai](https://github.com/sayan-oai) 
  - [#50129](https://github.com/openai/codex/pull/50129) 为远程 MCP 服务器保留 Windows 环境变量 [@aidanv-oai](https://github.com/aidanv-oai) 
  - [#50131](https://github.com/openai/codex/pull/50131) 为 TCP 隧道添加由用户主动启用的 JSON 诊断输出 [@richardopenai](https://github.com/richardopenai) 
  - [#50140](https://github.com/openai/codex/pull/50140) TUI 的权限快捷操作使用服务器权限目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50148](https://github.com/openai/codex/pull/50148) 在 TUI 中添加托管工作树工具 [@bc-openai](https://github.com/bc-openai) 
  - [#50162](https://github.com/openai/codex/pull/50162) 限制 exec-server 中同时进行的文件打开操作数 [@anp-oai](https://github.com/anp-oai) 
  - [#50166](https://github.com/openai/codex/pull/50166) 将 `age` 升级到 0.12.1，并移除已过时的安全公告例外规则 [@michaelm-openai](https://github.com/michaelm-openai) 
  - [#50177](https://github.com/openai/codex/pull/50177) 在 exec-server 中启用文件流式写入 [@anp-oai](https://github.com/anp-oai) 
  - [#50183](https://github.com/openai/codex/pull/50183) 在议题标签工具的指南中添加 `dots` [@etraut-openai](https://github.com/etraut-openai) 
  - [#50189](https://github.com/openai/codex/pull/50189) 将 Figma 的 OAuth 例外规则改为适用于 Mercado Pago [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#50199](https://github.com/openai/codex/pull/50199) 更新账号后恢复 `/status` 中显示的账号邮箱 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50200](https://github.com/openai/codex/pull/50200) 在 `codex doctor` 中报告已配置的 TUI 模式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50207](https://github.com/openai/codex/pull/50207) 在流式输出期间将内容已稳定的 Markdown 表格写入终端回滚缓冲区 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50209](https://github.com/openai/codex/pull/50209) 支持配置会话记录的鼠标滚动速度 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50215](https://github.com/openai/codex/pull/50215) 支持使用 Ctrl+Insert 复制 TUI 中选中的内容 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50216](https://github.com/openai/codex/pull/50216) 在命令中心使用共享文本编辑器重命名任务 [@bc-openai](https://github.com/bc-openai) 
  - [#50219](https://github.com/openai/codex/pull/50219) 将 tmux 选项探测的时限设为 1 秒 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50273](https://github.com/openai/codex/pull/50273) 记录 Guardian V2 与 Decisions 的判断一致性和延迟指标 [@swastik-oai](https://github.com/swastik-oai) 
  - [#50339](https://github.com/openai/codex/pull/50339) 添加端到端测试，覆盖 MCP 沙盒状态的强制执行 [@bolinfest](https://github.com/bolinfest) 
  - [#50345](https://github.com/openai/codex/pull/50345) 使子智能体选择器与线程归档状态保持一致 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50348](https://github.com/openai/codex/pull/50348) 远程控制自动重连时采用带随机抖动的退避策略 [@cooper-oai](https://github.com/cooper-oai) 
  - [#50354](https://github.com/openai/codex/pull/50354) 规范化配置别名时跳过无关子树 [@btraut-openai](https://github.com/btraut-openai) 
  - [#50359](https://github.com/openai/codex/pull/50359) 在 TUI 钩子系统消息中渲染 ANSI 样式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50360](https://github.com/openai/codex/pull/50360) 从会话配置事件中移除初始消息 [@owenlin0](https://github.com/owenlin0) 
  - [#50375](https://github.com/openai/codex/pull/50375) 在 GNU Screen 中使用可打印的 ASCII 字符作为终端标题 [@imac-oai](https://github.com/imac-oai) 
  - [#50380](https://github.com/openai/codex/pull/50380) 修复 MCP 启动期间断开连接后线程卸载的问题 [@yuzhu-oai](https://github.com/yuzhu-oai) 
  - [#50384](https://github.com/openai/codex/pull/50384) 支持在 macOS 签名时主动启用 16 KiB 的 ARM64 代码页 [@chess-oai](https://github.com/chess-oai) 
  - [#50389](https://github.com/openai/codex/pull/50389) 导航会话记录时优先使用已配置的按键绑定 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50396](https://github.com/openai/codex/pull/50396) 会话记录的翻页键遵循分页器的按键绑定 [@bc-openai](https://github.com/bc-openai) 
  - [#50402](https://github.com/openai/codex/pull/50402) 将命令执行输出整合到 `aggregated_output` 中 [@owenlin0](https://github.com/owenlin0) 
  - [#50416](https://github.com/openai/codex/pull/50416) 明确新建和派生对话时可选择的 Git 工作树选项 [@bc-openai](https://github.com/bc-openai) 
  - [#50418](https://github.com/openai/codex/pull/50418) 按 Responses 失败事件中的 Retry-After 响应头重试 [@anp-oai](https://github.com/anp-oai) 
  - [#50427](https://github.com/openai/codex/pull/50427) 将分页历史记录中持久保存的命令输出限制为 64 KiB [@owenlin0](https://github.com/owenlin0) 
  - [#50431](https://github.com/openai/codex/pull/50431) 在智能体概览的预览中保留终端超链接 [@bc-openai](https://github.com/bc-openai) 
  - [#50433](https://github.com/openai/codex/pull/50433) 允许使用 API 密钥的账号在 TUI 中使用 Daybreak [@etraut-openai](https://github.com/etraut-openai) 
  - [#50434](https://github.com/openai/codex/pull/50434) 支持在 TUI 自主管理的会话记录中用键盘选择要复制的内容 [@bc-openai](https://github.com/bc-openai) 
  - [#50435](https://github.com/openai/codex/pull/50435) 在运行历史记录中持久保存额外的工具定义 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50437](https://github.com/openai/codex/pull/50437) 添加用于卸载旧版 Windows 沙盒的 CLI 命令 [@chess-oai](https://github.com/chess-oai) 
  - [#50441](https://github.com/openai/codex/pull/50441) 在世界状态上下文更新中支持有序的响应项 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50442](https://github.com/openai/codex/pull/50442) 在线程用量响应中保留原始美元金额 [@asohrabi-oai](https://github.com/asohrabi-oai) 
  - [#50443](https://github.com/openai/codex/pull/50443) 提高使用暂停时钟的代码模式服务测试的稳定性 [@seanh-oai](https://github.com/seanh-oai) 
  - [#50445](https://github.com/openai/codex/pull/50445) 添加断言，确保只有直接工具调用才会发出计时事件 [@seanh-oai](https://github.com/seanh-oai) 
  - [#50446](https://github.com/openai/codex/pull/50446) 将运行记录的附件打包成 gzip 压缩的 tar 归档文件 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#50447](https://github.com/openai/codex/pull/50447) 移除对工具命名空间的提供方能力检查 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50454](https://github.com/openai/codex/pull/50454) 衡量持久保存的运行记录缩小了多少 [@owenlin0](https://github.com/owenlin0) 
  - [#50458](https://github.com/openai/codex/pull/50458) 在分页线程历史记录中截断过大的 MCP 结果 [@owenlin0](https://github.com/owenlin0) 
  - [#50459](https://github.com/openai/codex/pull/50459) 支持覆盖自定义模型提供方的能力设置 [@celia-oai](https://github.com/celia-oai) 
  - [#50462](https://github.com/openai/codex/pull/50462) 根据委派任务的输入填充线程预览 [@bc-openai](https://github.com/bc-openai) 
  - [#50464](https://github.com/openai/codex/pull/50464) 添加 `incremental_tools` 功能开关 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50465](https://github.com/openai/codex/pull/50465) 在注册表身份验证服务中断后重试，并为执行器重连添加随机抖动 [@apanasenko-oai](https://github.com/apanasenko-oai) 
  - [#50467](https://github.com/openai/codex/pull/50467) 将会话记录中的选中内容按原文复制，同时保留富文本 HTML [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#50470](https://github.com/openai/codex/pull/50470) 截断 MCP 工具结果时计入 JSON 开销 [@owenlin0](https://github.com/owenlin0) 
  - [#50472](https://github.com/openai/codex/pull/50472) 为 Amazon Bedrock Astra 模型启用 Ultrafast 服务层级 [@celia-oai](https://github.com/celia-oai) 
  - [#50477](https://github.com/openai/codex/pull/50477) 对 TUI 工作空间命令使用 app-server 的默认输出上限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50480](https://github.com/openai/codex/pull/50480) 刷新已注册的 Windows 沙盒时跳过托管配置加载 [@zm-oai](https://github.com/zm-oai) 
  - [#50499](https://github.com/openai/codex/pull/50499) 守护进程更新失败时附上安装程序的标准错误输出 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50503](https://github.com/openai/codex/pull/50503) 在会话记录中查找时，按 Enter 接受结果，按 Escape 取消 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#50504](https://github.com/openai/codex/pull/50504) 将 TUI 确认对话框居中显示在保留的背景上 [@bc-openai](https://github.com/bc-openai) 
  - [#50505](https://github.com/openai/codex/pull/50505) 在命令中心移除任务后，选中相邻的任务 [@bc-openai](https://github.com/bc-openai) 
  - [#50507](https://github.com/openai/codex/pull/50507) 记录 Windows 沙盒服务停止时的诊断信息 [@zm-oai](https://github.com/zm-oai) 
  - [#50510](https://github.com/openai/codex/pull/50510) 要求用户在完成 Bedrock 设置后确认已阅读 GovCloud 指南 [@jackz100](https://github.com/jackz100) 
  - [#50516](https://github.com/openai/codex/pull/50516) 添加测试场景，覆盖远程执行 `/compact` 时的上下文保留行为 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50525](https://github.com/openai/codex/pull/50525) 严格验证配置时拒绝未知的 TUI 配置键 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50531](https://github.com/openai/codex/pull/50531) 在未进行推理的情况下关闭会话前，持久保存实时会话记录的末尾内容 [@guinness-oai](https://github.com/guinness-oai) 
  - [#50536](https://github.com/openai/codex/pull/50536) 在代码模式的 exec 描述中保持共享 MCP 类型稳定 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50540](https://github.com/openai/codex/pull/50540) 在 Responses Lite 中发送工具目录的增量更新 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#50546](https://github.com/openai/codex/pull/50546) 在代码模式中保持 MCP 资源辅助函数可用 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50555](https://github.com/openai/codex/pull/50555) 对位于 Windows 挂载卷上的 WSL 主目录跳过守护进程自动启动 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50558](https://github.com/openai/codex/pull/50558) 解析绝对路径时避免读取当前目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50559](https://github.com/openai/codex/pull/50559) 区分守护进程的发布版本标识和可执行文件内容 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50562](https://github.com/openai/codex/pull/50562) 在工具目录发生变化时保持代码模式的工具发现指引稳定 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50564](https://github.com/openai/codex/pull/50564) 底部模态窗口打开时允许选择和复制会话记录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50687](https://github.com/openai/codex/pull/50687) 在严格的仅代码模式下继续延迟加载第三方工具 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50695](https://github.com/openai/codex/pull/50695) 在 TUI 中保留本地 Markdown 链接的文本 [@bc-openai](https://github.com/bc-openai) 
  - [#50700](https://github.com/openai/codex/pull/50700) 由传输层创建 Windows 远程控制套接字目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50720](https://github.com/openai/codex/pull/50720) 解码 Windows Terminal 映射的 Shift+Enter 按键序列 [@bc-openai](https://github.com/bc-openai) 
  - [#50727](https://github.com/openai/codex/pull/50727) 在任务详情靠近顶部的位置显示模型和推理强度 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50741](https://github.com/openai/codex/pull/50741) 当就绪状态变化时，继续提供由环境支持的工具 [@won-openai](https://github.com/won-openai) 
  - [#50756](https://github.com/openai/codex/pull/50756) 在旁支对话中搜索斜杠命令时也显示不可用的命令 [@bc-openai](https://github.com/bc-openai) 
  - [#50764](https://github.com/openai/codex/pull/50764) 允许在轮次运行期间使用 `/archive` [@bc-openai](https://github.com/bc-openai) 
  - [#50781](https://github.com/openai/codex/pull/50781) 将 TUI 的 MCP 启动通知限定在其管理的线程内 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50782](https://github.com/openai/codex/pull/50782) 遇到临时文件锁时重试发布 Windows 守护进程版本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50786](https://github.com/openai/codex/pull/50786) 在下次启动时沿用命令中心的分组设置 [@bc-openai](https://github.com/bc-openai) 
  - [#50788](https://github.com/openai/codex/pull/50788) 支持在 Vim 普通模式下从空白草稿打开斜杠命令 [@bc-openai](https://github.com/bc-openai) 
  - [#50802](https://github.com/openai/codex/pull/50802) Windows 守护进程的目录联接更新被拒绝时，回退到 mklink [@etraut-openai](https://github.com/etraut-openai) 
  - [#50803](https://github.com/openai/codex/pull/50803) 启动符合条件的远程控制会话时使用托管守护进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50804](https://github.com/openai/codex/pull/50804) 发生故障时保持审查生命周期的事件顺序 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50808](https://github.com/openai/codex/pull/50808) 精简 TUI 快照并整合行为测试 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50811](https://github.com/openai/codex/pull/50811) 在新 TUI 线程中采用服务器默认的推理摘要设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50913](https://github.com/openai/codex/pull/50913) TUI 已连接服务器时，启动新线程使用服务器的默认模型设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#50940](https://github.com/openai/codex/pull/50940) 安全恢复 Windows 上格式异常的拒绝读取 ACL 状态 [@zm-oai](https://github.com/zm-oai) 
  - [#50962](https://github.com/openai/codex/pull/50962) 使用功能开关控制是否持续提供环境工具 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50964](https://github.com/openai/codex/pull/50964) 在轮次分析中跟踪推理工具的变化 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#50977](https://github.com/openai/codex/pull/50977) 在测试严格延迟加载第三方工具的行为时隔离追踪机制 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#51061](https://github.com/openai/codex/pull/51061) 仅在捕获分类器请求后运行 Guardian 续行测试 [@jif-oai](https://github.com/jif-oai) 
  - [#51063](https://github.com/openai/codex/pull/51063) 启动 Codex 委派任务前检查是否已取消，若已取消则不再启动 [@jif-oai](https://github.com/jif-oai) 
  - [#51064](https://github.com/openai/codex/pull/51064) 在智能体概览测试中忽略过时的刷新响应 [@jif-oai](https://github.com/jif-oai) 
  - [#51065](https://github.com/openai/codex/pull/51065) 将 Guardian V2 响应计时限定在快照采样范围内 [@swastik-oai](https://github.com/swastik-oai) 
  - [#51067](https://github.com/openai/codex/pull/51067) Guardian 审查 MCP 引导式提取请求时，使用发出请求的步骤的上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#51070](https://github.com/openai/codex/pull/51070) 在 Guardian Decisions 请求中保留受信任工具的上下文 [@swastik-oai](https://github.com/swastik-oai) 
  - [#51117](https://github.com/openai/codex/pull/51117) 将完整上下文写入压缩后用于替换原历史记录的新记录 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51119](https://github.com/openai/codex/pull/51119) 明确 Responses Lite 中工具命名空间的增量更新方式 [@akira-oai](https://github.com/akira-oai) 
  - [#51126](https://github.com/openai/codex/pull/51126) 在代码模式中添加辅助函数，在每个 Promise 兑现或被拒绝时流式输出其结果 [@cconger](https://github.com/cconger) 
  - [#51133](https://github.com/openai/codex/pull/51133) 允许 Guardian Decisions 回退到 `OPENAI_API_KEY` [@swastik-oai](https://github.com/swastik-oai) 
  - [#51137](https://github.com/openai/codex/pull/51137) 从父级检查点恢复 Guardian 审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51139](https://github.com/openai/codex/pull/51139) 从父级检查点恢复时强制创建新的 Guardian 会话 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51140](https://github.com/openai/codex/pull/51140) 为每次审查尝试单独设置 Guardian 检查点恢复标志 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51156](https://github.com/openai/codex/pull/51156) 将基础指令作为 Responses 输入消息发送 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51157](https://github.com/openai/codex/pull/51157) 在模型推理前强制落实环境的技能要求 [@anp-oai](https://github.com/anp-oai) 
  - [#51158](https://github.com/openai/codex/pull/51158) 对 Windows 版本中的 PowerShell 安装程序进行签名 [@chess-oai](https://github.com/chess-oai) 
  - [#51184](https://github.com/openai/codex/pull/51184) 从测试中移除已过时的 Guardian 线程上下文启用设置 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51185](https://github.com/openai/codex/pull/51185) 在 gRPC 代码模式会话暂时无法获准接入时重试 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#51186](https://github.com/openai/codex/pull/51186) 防止稳定版指针回退到旧版本 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#51188](https://github.com/openai/codex/pull/51188) 在工具增量更新历史记录中记录基础指令 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51191](https://github.com/openai/codex/pull/51191) 清理 Unix 上 app-server 控制套接字的启动锁文件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51192](https://github.com/openai/codex/pull/51192) 恢复 TUI 时等待 SIGCONT [@etraut-openai](https://github.com/etraut-openai) 
  - [#51193](https://github.com/openai/codex/pull/51193) 测试首轮开始前归档线程的行为 [@btraut-openai](https://github.com/btraut-openai) 
  - [#51194](https://github.com/openai/codex/pull/51194) 在配置要求中添加浏览器扩展程序的请求头 [@jn-openai](https://github.com/jn-openai) 
  - [#51198](https://github.com/openai/codex/pull/51198) 允许并发构建发布版本，同时按顺序执行发布操作 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#51200](https://github.com/openai/codex/pull/51200) 将 Bazel 升级到 9.2.0 并更新模块锁文件 [@anp-oai](https://github.com/anp-oai) 
  - [#51202](https://github.com/openai/codex/pull/51202) 在工具增量更新中区分命名空间移除操作 [@akira-oai](https://github.com/akira-oai) 
  - [#51203](https://github.com/openai/codex/pull/51203) 使 apply_patch 在所有情况下都保留原有行尾 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51206](https://github.com/openai/codex/pull/51206) 为恢复的子智能体记录初始化分析数据 [@peilin-openai](https://github.com/peilin-openai) 
  - [#51207](https://github.com/openai/codex/pull/51207) 仅在主动启用相应功能后提供 CLI 的 Daybreak 控件和选择项 [@julee-oai](https://github.com/julee-oai) 
  - [#51209](https://github.com/openai/codex/pull/51209) 在 JavaScript 代码模式中支持按相关性排序的工具发现 [@zamoshchin-openai](https://github.com/zamoshchin-openai) 
  - [#51211](https://github.com/openai/codex/pull/51211) 拒绝使用 PATH 中沙盒可写的 bubblewrap 可执行文件 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#51215](https://github.com/openai/codex/pull/51215) 在遥测中统计原始 MCP 工具目录的大小 [@owenlin0](https://github.com/owenlin0) 
  - [#51217](https://github.com/openai/codex/pull/51217) 保留审查目标，并限定出现偏差后继续执行时所用元数据的作用域 [@yunhan-wei](https://github.com/yunhan-wei) 
  - [#51220](https://github.com/openai/codex/pull/51220) 遵循 OTLP 指标的时间聚合偏好设置 [@daniel-oai](https://github.com/daniel-oai) 
  - [#51221](https://github.com/openai/codex/pull/51221) 区分环境请求与运行时选择 [@anp-oai](https://github.com/anp-oai) 
  - [#51223](https://github.com/openai/codex/pull/51223) 移除旧版个性模板元数据 [@rhan-oai](https://github.com/rhan-oai) 
  - [#51230](https://github.com/openai/codex/pull/51230) 使会话查询的分页保持稳定，并报告列出会话时的错误 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51235](https://github.com/openai/codex/pull/51235) 移除 TUI 模型选择器中的默认模型标签 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51241](https://github.com/openai/codex/pull/51241) 为消息添加部分回答阶段 [@rb-oai](https://github.com/rb-oai) 
  - [#51249](https://github.com/openai/codex/pull/51249) 在各智能体工作流中以一致的方式处理部分回答 [@rb-oai](https://github.com/rb-oai) 
  - [#51253](https://github.com/openai/codex/pull/51253) 分别执行 Fast 和 Ultra Fast 策略 [@dpatel-oai](https://github.com/dpatel-oai) 
  - [#51256](https://github.com/openai/codex/pull/51256) 在已注册的 Core 设置过程中启动 Windows 沙盒服务 [@zm-oai](https://github.com/zm-oai) 
  - [#51257](https://github.com/openai/codex/pull/51257) 修复 Windows PowerShell 下安装程序的校验和验证问题 [@zm-oai](https://github.com/zm-oai) 
  - [#51260](https://github.com/openai/codex/pull/51260) 在实时路由和线程搜索中处理部分回答 [@rb-oai](https://github.com/rb-oai) 
  - [#51329](https://github.com/openai/codex/pull/51329) 移除基于部分历史记录派生子智能体的方式 [@jif-oai](https://github.com/jif-oai) 
  - [#51330](https://github.com/openai/codex/pull/51330) 衡量 Guardian 作出审批决定的总耗时 [@jif-oai](https://github.com/jif-oai) 
  - [#51331](https://github.com/openai/codex/pull/51331) 跟踪子智能体结果的交付情况 [@jif-oai](https://github.com/jif-oai) 
  - [#51332](https://github.com/openai/codex/pull/51332) 按结果记录多智能体等待时长 [@jif-oai](https://github.com/jif-oai) 
  - [#51333](https://github.com/openai/codex/pull/51333) 在轮次分析中记录多智能体版本 [@jif-oai](https://github.com/jif-oai) 
  - [#51334](https://github.com/openai/codex/pull/51334) 在遥测中统计 Guardian 因达到拒绝次数上限而中断的次数 [@jif-oai](https://github.com/jif-oai) 
  - [#51335](https://github.com/openai/codex/pull/51335) 更新协作快照，以反映基于完整历史记录派生的指令 [@jif-oai](https://github.com/jif-oai) 
  - [#51347](https://github.com/openai/codex/pull/51347) 按命令衡量 shell 快照使用情况和等待时间 [@jif-oai](https://github.com/jif-oai) 
  - [#51350](https://github.com/openai/codex/pull/51350) 从文件重放时允许使用更大的 shell 快照 [@jif-oai](https://github.com/jif-oai) 
  - [#51355](https://github.com/openai/codex/pull/51355) 为智能体创建失败添加有大小限制的诊断信息 [@jif-oai](https://github.com/jif-oai) 
  - [#51378](https://github.com/openai/codex/pull/51378) 通过并发补充连接，使 Guardian v2 的 WebSocket 连接池随时可用 [@jif-oai](https://github.com/jif-oai) 
  - [#51391](https://github.com/openai/codex/pull/51391) 支持点击异步问题标题中的 URL [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51396](https://github.com/openai/codex/pull/51396) 允许使用延迟到达的低风险评分完成待处理的 Guardian 审查 [@jif-oai](https://github.com/jif-oai) 
  - [#51400](https://github.com/openai/codex/pull/51400) 防止后续 Guardian 评分放行较早的待处理审查 [@jif-oai](https://github.com/jif-oai) 
  - [#51402](https://github.com/openai/codex/pull/51402) 在恢复和压缩过程中保留轮次归属信息 [@eddie-openai](https://github.com/eddie-openai) 
  - [#51407](https://github.com/openai/codex/pull/51407) 在构建 Linux 沙盒时保护 ripgrep 的查找过程 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#51411](https://github.com/openai/codex/pull/51411) 在旧版终端中抑制重复触发的图片粘贴按键事件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51415](https://github.com/openai/codex/pull/51415) 在整个 App Server 中提供并持久保存轮次的派生关系 [@eddie-openai](https://github.com/eddie-openai) 
  - [#51419](https://github.com/openai/codex/pull/51419) 排队中的消息唤醒持久化休眠时保留轮次归属信息 [@eddie-openai](https://github.com/eddie-openai) 
  - [#51420](https://github.com/openai/codex/pull/51420) 在缓慢的关闭过程结束后完成空闲线程的卸载 [@jif-oai](https://github.com/jif-oai) 
  - [#51421](https://github.com/openai/codex/pull/51421) 在由主机管理的应用工具调用中包含根轮次 ID [@eddie-openai](https://github.com/eddie-openai) 
  - [#51422](https://github.com/openai/codex/pull/51422) 在线程和轮次的设置接口接受环境请求 [@anp-oai](https://github.com/anp-oai) 
  - [#51425](https://github.com/openai/codex/pull/51425) 发布预发布版时跳过稳定版安装程序别名的发布 [@zsol-openai](https://github.com/zsol-openai) 
  - [#51426](https://github.com/openai/codex/pull/51426) 移除针对 Windows ARM64 语音构建的 Bazel JVM 覆盖设置 [@anp-oai](https://github.com/anp-oai) 
  - [#51427](https://github.com/openai/codex/pull/51427) 防止已失效的唤醒事件启动轮次 [@jif-oai](https://github.com/jif-oai) 
  - [#51433](https://github.com/openai/codex/pull/51433) 在钩子浏览器中将钩子状态消息显示为标题 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#51439](https://github.com/openai/codex/pull/51439) TUI 审批标题中的 URL 仍可点击 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51440](https://github.com/openai/codex/pull/51440) 按 WebSocket 错误事件中的 Retry-After 指示重试 [@anp-oai](https://github.com/anp-oai) 
  - [#51441](https://github.com/openai/codex/pull/51441) 修复核心集成测试以适配更新后的轮次 API [@anp-oai](https://github.com/anp-oai) 
  - [#51449](https://github.com/openai/codex/pull/51449) 支持点击 TUI 用户输入问题中的 URL [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51450](https://github.com/openai/codex/pull/51450) 支持点击 MCP 引导式提取提示中的 URL [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51451](https://github.com/openai/codex/pull/51451) 支持点击 TUI 警告查看器中的 URL [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51452](https://github.com/openai/codex/pull/51452) 横幅中的 URL 换行后仍可点击 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51457](https://github.com/openai/codex/pull/51457) 状态视图中的用量超链接在 URL 换行后仍然有效 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51458](https://github.com/openai/codex/pull/51458) 支持点击用户验证提示中的 URL [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51459](https://github.com/openai/codex/pull/51459) 保留 Windows 沙盒提示中换行的帮助链接 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51460](https://github.com/openai/codex/pull/51460) 在现有通话激活期间重试建立实时旁带连接 [@bullman-oai](https://github.com/bullman-oai) 
  - [#51463](https://github.com/openai/codex/pull/51463) 在子智能体活动记录中记录最终确定的模型和推理强度 [@sdcoffey](https://github.com/sdcoffey) 
  - [#51465](https://github.com/openai/codex/pull/51465) 为 Guardian 添加可选的 JSON 会话记录格式 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51466](https://github.com/openai/codex/pull/51466) 在预算恢复过程中保留 Guardian 会话记录的结构 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#51467](https://github.com/openai/codex/pull/51467) 保留有助于诊断的提交日志信息，同时避免暴露载荷内容 [@chess-oai](https://github.com/chess-oai) 
  - [#51470](https://github.com/openai/codex/pull/51470) 提高 Unix 上托管 app-server 的文件描述符上限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51471](https://github.com/openai/codex/pull/51471) 待处理输入预览中的 URL 仍可点击 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51472](https://github.com/openai/codex/pull/51472) TUI 选择行中的 URL 仍可点击 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51473](https://github.com/openai/codex/pull/51473) 在换行显示的钩子详情中保留 URL 的目标地址 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51480](https://github.com/openai/codex/pull/51480) 在恢复的上下文窗口中沿用工具声明模式 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51482](https://github.com/openai/codex/pull/51482) 使用 PathUri 标识技能并匹配路径 [@anp-oai](https://github.com/anp-oai) 
  - [#51483](https://github.com/openai/codex/pull/51483) 为会合连接添加可相互关联且不含凭据的诊断信息 [@alexi-openai](https://github.com/alexi-openai) 
  - [#51491](https://github.com/openai/codex/pull/51491) 独立于解析过程对执行器能力根的归属进行分类 [@stevenlee-oai](https://github.com/stevenlee-oai) 
  - [#51492](https://github.com/openai/codex/pull/51492) 从持久保存的轮次上下文中移除已过时的字段 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#51493](https://github.com/openai/codex/pull/51493) 将能力根绑定到选定的环境 [@anp-oai](https://github.com/anp-oai) 
  - [#51499](https://github.com/openai/codex/pull/51499) 使用单个阻塞工作线程加载运行历史记录 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#51500](https://github.com/openai/codex/pull/51500) 在智能体命令中心添加共享的任务置顶功能 [@etraut-openai](https://github.com/etraut-openai) 
  - [#51502](https://github.com/openai/codex/pull/51502) 限制中继连接尝试，并在写入阻塞期间处理 pong 响应 [@alexi-openai](https://github.com/alexi-openai) 
  - [#51503](https://github.com/openai/codex/pull/51503) 向 MCP 贡献方提供选定的环境信息 [@mtsui-oai](https://github.com/mtsui-oai) 
  - [#51510](https://github.com/openai/codex/pull/51510) 配置重新加载失败时保留当前生效的 TUI 设置 [@imac-oai](https://github.com/imac-oai) 
  - [#51511](https://github.com/openai/codex/pull/51511) 修复 Windows 10 上不跟随链接的文件系统操作打开盘符路径时的问题 [@zm-oai](https://github.com/zm-oai) 
  - [#51512](https://github.com/openai/codex/pull/51512) 使 Windows 沙盒的临时目录权限与子进程环境一致 [@zm-oai](https://github.com/zm-oai) 
  - [#51515](https://github.com/openai/codex/pull/51515) 提供智能体树关闭失败的详细报告 [@keitht-openai](https://github.com/keitht-openai) 
  - [#51517](https://github.com/openai/codex/pull/51517) 上传附件时传递线程是否需要持久保存的信息 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#51525](https://github.com/openai/codex/pull/51525) 读取执行器配置时保留 CLI 的 MXC 偏好设置 [@zm-oai](https://github.com/zm-oai) 
  - [#51527](https://github.com/openai/codex/pull/51527) 展开沙盒拒绝规则的 glob 模式时忽略 ripgrep 配置 [@viyatb-oai](https://github.com/viyatb-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.162.0) 

<a name="section-79"></a>

###   Codex App  26.1002   

### 性能改进与问题修复

  - 修复了应用更新后 Windows 沙盒刷新失败的问题。 
  - 修复了 WSL 代码仓库路径与 Windows 目录冲突时无法创建工作树或派生聊天的问题。 
  - 切换聊天时，已折叠的最近聊天分组会保持折叠状态。 
  - 修复了从分组中移除会意外置顶聊天的问题。现在，该操作只会将聊天从其所在的侧边栏分组中移除。 

<a name="section-80"></a>

###   iOS 版 ChatGPT  1.2026.272   

### 新功能

  - 页面预览现在会直接显示在回复中。 
  - 现在可以在 iOS 上直接打开 Codex 任务链接。 

### 改进与问题修复

  - 重新设计了审批选择器，权限选项更加清晰。 
  - 现在可以通过编辑器加号菜单中统一的“插件”入口查找插件。 
  - 在较长的对话中，回复的流式输出更快，卡顿也更少。 
  - 即使您选定的计算机正在重新连接或处于离线状态，新建任务也会保留这一选择。 
  - 改进了对工作树的支持，使文件及其更改与桌面端检出的工作副本保持一致。 
  - 修复了连接成功后任务列表仍为空的问题。 
  - 启动任务或滑动返回时，键盘的过渡动画更加流畅。 
  - 状态更新不再显示为需要回答的问题。 
  - 手动输入配对码的提示更加清晰，现在也支持粘贴带格式的配对码。 

<a name="section-81"></a>

###   Codex CLI 0.161.0   

````
$ npm install -g @openai/codex@0.161.0
````

查看详情  

## 新功能

  - GPT-6.1 Sol 现已成为内置模型目录和 Amazon Bedrock 模型目录中的默认模型。（[#49318](https://github.com/openai/codex/pull/49318)、[#49339](https://github.com/openai/codex/pull/49339)） 
  - Amazon Bedrock 的兼容模型支持多智能体 V2 和 Ultra 推理。Bedrock Mantle 也支持 AWS GovCloud 区域。（[#49345](https://github.com/openai/codex/pull/49345)、[#49813](https://github.com/openai/codex/pull/49813)） 
  - 可以在当前终端会话中使用 `/mcp login <name>` 登录 MCP 服务器。（[#49290](https://github.com/openai/codex/pull/49290)） 
  - 可以为语音对话选择麦克风、扬声器和麦克风输入声道。偏好设置保存在本地。（[#49437](https://github.com/openai/codex/pull/49437)、[#49836](https://github.com/openai/codex/pull/49836)） 
  - 要启用 Daybreak，需要使用 `--enable cli_daybreak` 或设置 `features.cli_daybreak=true`。仅设置 `daybreak=true` 不会启用该功能。默认情况下，控件和状态指示均隐藏，`/daybreak` 不可用，也不会自动进行 Cyber 路由，即使是已保存的 Daybreak 线程也如此。已保存的偏好设置会保留。主动启用后，要使用自动路由，还需以符合条件的 ChatGPT 账号登录，使用 OpenAI 提供商，且模型和访问计划须明确支持该功能。（[#49856](https://github.com/openai/codex/pull/49856)、[#49858](https://github.com/openai/codex/pull/49858)、[#49859](https://github.com/openai/codex/pull/49859)、[#49861](https://github.com/openai/codex/pull/49861)、[#51207](https://github.com/openai/codex/pull/51207)） 
  - 可以使用 `codex exec --cyber-access-program` 或 TypeScript SDK 的 `cyberAccessProgram` 选项，为每一轮选择 Cyber 访问计划。即使禁用了 `cli_daybreak`，也可以通过 exec 为本轮显式指定访问计划，已保存的选择不会改变。（[#49939](https://github.com/openai/codex/pull/49939)、[#51207](https://github.com/openai/codex/pull/51207)） 

## 问题修复

  - 文件系统权限提升获批后，现在可以扩大写入范围，同时继续禁止原先不允许的读取操作，并维持网络限制。后台任务会保留发起该任务的轮次所具有的权限。（[#49353](https://github.com/openai/codex/pull/49353)、[#49880](https://github.com/openai/codex/pull/49880)） 
  - 终端重新连接或启动新会话后，启动时显式指定的权限仍然有效。客户端的隐式设置也不再覆盖服务器或已保存线程的网页搜索设置。（[#49809](https://github.com/openai/codex/pull/49809)、[#49799](https://github.com/openai/codex/pull/49799)） 
  - 以提升的权限运行的 Windows 终端会话可以使用嵌入式服务器启动。在沙盒中运行的 PowerShell 会保留受保护用户配置文件目录下的相对路径。（[#49855](https://github.com/openai/codex/pull/49855)、[#49690](https://github.com/openai/codex/pull/49690)） 
  - 粘贴检测超时后，按 Enter 键可以正确提交缓冲区中的输入，在 Vim 插入模式下也同样有效。（[#49810](https://github.com/openai/codex/pull/49810)） 
  - 恢复线程时会载入最新提交的历史记录。启动时可以更早发现可恢复的 SQLite 数据库损坏，并将损坏的数据库保留为备份。（[#49599](https://github.com/openai/codex/pull/49599)、[#49701](https://github.com/openai/codex/pull/49701)） 
  - Responses 重试及从 WebSocket 回退到 HTTP 时都会遵循服务器的重试建议，从而减少过载时过早判定请求失败的情况。（[#49441](https://github.com/openai/codex/pull/49441)） 

## 文档

  - 身份验证指南现已说明凭据也可以保存在系统密钥环中，避免读者误以为凭据始终存放在 `auth.json` 中。（[#49361](https://github.com/openai/codex/pull/49361)） 

## 维护

  - 发布较早的 alpha 版本或热修复版本时，npm 的 alpha 标签不再回退到旧版本。（[#49704](https://github.com/openai/codex/pull/49704)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.160.0...rust-v0.161.0](https://github.com/openai/codex/compare/rust-v0.160.0...rust-v0.161.0)

  - [#49246](https://github.com/openai/codex/pull/49246) 在内置 bwrap 测试中复制可执行测试样本 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49257](https://github.com/openai/codex/pull/49257) 根上下文不完整时，允许 Guardian 使用缓存的审批结果 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49260](https://github.com/openai/codex/pull/49260) 限制企业 MCP 身份验证，并在配置刷新失败时拒绝访问 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49261](https://github.com/openai/codex/pull/49261) 保留 Windows 沙盒运行器的启动错误 [@zm-oai](https://github.com/zm-oai) 
  - [#49262](https://github.com/openai/codex/pull/49262) 跟踪每轮的各个阶段，并将已接受的输入关联到相应轮次 [@jif-oai](https://github.com/jif-oai) 
  - [#49266](https://github.com/openai/codex/pull/49266) 移除远程智能体留言板客户端的 README [@jif-oai](https://github.com/jif-oai) 
  - [#49267](https://github.com/openai/codex/pull/49267) 在多智能体会话中支持远程智能体留言板 [@jif-oai](https://github.com/jif-oai) 
  - [#49269](https://github.com/openai/codex/pull/49269) 重新加载配置时保留线程的覆盖设置，并维持云端策略的有效性 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49275](https://github.com/openai/codex/pull/49275) 将实时对话测试与 Responses 预热连接隔离 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49276](https://github.com/openai/codex/pull/49276) 支持企业 MCP 登录，并可按账号清理授权 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49277](https://github.com/openai/codex/pull/49277) 避免 Guardian 智能体消息测试在轮次清理阶段出现竞态条件 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49280](https://github.com/openai/codex/pull/49280) 将能力根目录限制在已捕获的轮次环境内 [@miz-openai](https://github.com/miz-openai) 
  - [#49286](https://github.com/openai/codex/pull/49286) 用枚举表示 exec-server 会话的附加状态 [@jif-oai](https://github.com/jif-oai) 
  - [#49290](https://github.com/openai/codex/pull/49290) 在 TUI 中添加 `/mcp login <name>` [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49294](https://github.com/openai/codex/pull/49294) 在审核和分类遥测中记录 Guardian 的上下文模式 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49295](https://github.com/openai/codex/pull/49295) 简化配置指纹的规范化处理 [@jif-oai](https://github.com/jif-oai) 
  - [#49297](https://github.com/openai/codex/pull/49297) 批量查找线程名称时反向扫描会话索引 [@jif-oai](https://github.com/jif-oai) 
  - [#49300](https://github.com/openai/codex/pull/49300) 每处理一个数据块，仅对内联隐藏标签缓冲区执行一次紧缩操作 [@jif-oai](https://github.com/jif-oai) 
  - [#49305](https://github.com/openai/codex/pull/49305) 解析线程名称时批量读取元数据 [@jif-oai](https://github.com/jif-oai) 
  - [#49308](https://github.com/openai/codex/pull/49308) 无需控制台即可运行使用管道的旧版 Windows 沙盒进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49312](https://github.com/openai/codex/pull/49312) Guardian 停止子智能体时通知其父智能体 [@jif-oai](https://github.com/jif-oai) 
  - [#49316](https://github.com/openai/codex/pull/49316) 将 CI 配置中的 taiki-e/install-action 升级到 v2.87.21 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#49318](https://github.com/openai/codex/pull/49318) 添加 GPT-6.1 Sol 并将其设为目录中的默认模型 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49325](https://github.com/openai/codex/pull/49325) Windows 沙盒运行器登录时若遇到错误 1056，则重试一次 [@zm-oai](https://github.com/zm-oai) 
  - [#49330](https://github.com/openai/codex/pull/49330) 远程控制持续重连失败时，仍对重试等待时间设置上限 [@yansenzhou-oai](https://github.com/yansenzhou-oai) 
  - [#49332](https://github.com/openai/codex/pull/49332) 立即清理已取消的 exec-server RPC 请求 [@jif-oai](https://github.com/jif-oai) 
  - [#49339](https://github.com/openai/codex/pull/49339) 将 GPT-6.1 Sol 加入 Bedrock 模型目录并设为默认模型 [@celia-oai](https://github.com/celia-oai) 
  - [#49345](https://github.com/openai/codex/pull/49345) 在 Amazon Bedrock 上启用多智能体 V2 和 Ultra 推理 [@celia-oai](https://github.com/celia-oai) 
  - [#49353](https://github.com/openai/codex/pull/49353) 允许经审批提升文件系统权限，同时继续禁止原先不允许的读取操作 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#49357](https://github.com/openai/codex/pull/49357) 粘贴多行文本时延续 Markdown 块引用格式 [@bc-openai](https://github.com/bc-openai) 
  - [#49360](https://github.com/openai/codex/pull/49360) 传递 shell 调用元数据，并报告执行器 PATH 中的目录 [@anp-oai](https://github.com/anp-oai) 
  - [#49361](https://github.com/openai/codex/pull/49361) 在身份验证界面和文档中明确说明凭据的存储方式 [@celia-oai](https://github.com/celia-oai) 
  - [#49369](https://github.com/openai/codex/pull/49369) 更新 Bedrock GPT-6 Sol 目录测试，将多智能体 V2 设为预期结果 [@celia-oai](https://github.com/celia-oai) 
  - [#49379](https://github.com/openai/codex/pull/49379) 在发现钩子时编译匹配器 [@jif-oai](https://github.com/jif-oai) 
  - [#49384](https://github.com/openai/codex/pull/49384) 跟踪凭据存储结果，并隐去错误信息中的敏感内容 [@celia-oai](https://github.com/celia-oai) 
  - [#49388](https://github.com/openai/codex/pull/49388) 修复 Windows 对带斜杠前缀的不透明 URI 的路径推断 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49389](https://github.com/openai/codex/pull/49389) 串行运行共用 Windows 沙盒账号的测试 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#49392](https://github.com/openai/codex/pull/49392) 为 MCP OAuth 凭据存储添加可追溯来源的遥测数据 [@celia-oai](https://github.com/celia-oai) 
  - [#49395](https://github.com/openai/codex/pull/49395) 移除 TUI 会话标题中的随机问候语 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49401](https://github.com/openai/codex/pull/49401) 跨请求窗口保留正在进行的工具调用的元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#49403](https://github.com/openai/codex/pull/49403) 添加实验性标志，用于在登录 shell 中使用内置工具 [@anp-oai](https://github.com/anp-oai) 
  - [#49406](https://github.com/openai/codex/pull/49406) 使用 OpenAI API 密钥时支持显式指定 Cyber 访问计划 [@julee-oai](https://github.com/julee-oai) 
  - [#49407](https://github.com/openai/codex/pull/49407) 获取环境信息超时后恢复 exec-server 会话 [@vivi](https://github.com/vivi) 
  - [#49408](https://github.com/openai/codex/pull/49408) 在记录器刷新测试中比较工具调用元数据 [@euroelessar](https://github.com/euroelessar) 
  - [#49411](https://github.com/openai/codex/pull/49411) 将 app-server 的时间提供程序绑定到局部变量 [@euroelessar](https://github.com/euroelessar) 
  - [#49414](https://github.com/openai/codex/pull/49414) 从 SQLite 日志中过滤掉与优雅关闭的守卫和触发器有关的跟踪记录 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49415](https://github.com/openai/codex/pull/49415) 截断协议调试输出中的输入文本 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49416](https://github.com/openai/codex/pull/49416) 在多行 ANSI 警告中省略载荷 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49424](https://github.com/openai/codex/pull/49424) 支持从使用正斜杠或混用正反斜杠的路径推断 Windows UNC 路径 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49425](https://github.com/openai/codex/pull/49425) 定期根据日志的存留时间和数据库大小清理诊断日志 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49426](https://github.com/openai/codex/pull/49426) 为守护进程启动的应用服务器默认启用分析功能 [@bc-openai](https://github.com/bc-openai) 
  - [#49432](https://github.com/openai/codex/pull/49432) 身份验证状态变化时保留启动阶段的发现结果 [@cooper-oai](https://github.com/cooper-oai) 
  - [#49437](https://github.com/openai/codex/pull/49437) 在 TUI 语音设置中添加本地音频设备选择功能 [@bc-openai](https://github.com/bc-openai) 
  - [#49441](https://github.com/openai/codex/pull/49441) Responses 重试和回退时均遵循服务器的重试建议 [@anp-oai](https://github.com/anp-oai) 
  - [#49444](https://github.com/openai/codex/pull/49444) 在反向扫描 JSONL 时使用 `memrchr` 查找换行符 [@btraut-openai](https://github.com/btraut-openai) 
  - [#49467](https://github.com/openai/codex/pull/49467) 登录 shell 启动后恢复执行器的工具路径 [@anp-oai](https://github.com/anp-oai) 
  - [#49472](https://github.com/openai/codex/pull/49472) TUI 以服务器确定的权限为准 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49473](https://github.com/openai/codex/pull/49473) 使用 rmcp SDK 处理企业管理的令牌交换 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49475](https://github.com/openai/codex/pull/49475) 在发出终止事件前完成轮次中止回调 [@euroelessar](https://github.com/euroelessar) 
  - [#49478](https://github.com/openai/codex/pull/49478) 在交换 ID-JAG 之前发现并验证 MCP 授权服务器 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49480](https://github.com/openai/codex/pull/49480) 添加实验性线程预测协议类型 [@keyz](https://github.com/keyz) 
  - [#49489](https://github.com/openai/codex/pull/49489) 添加回归测试，覆盖分析数据批次之间切换账号的情况 [@anp-oai](https://github.com/anp-oai) 
  - [#49517](https://github.com/openai/codex/pull/49517) 在 TUI 命令中心添加派生线程的快捷方式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49560](https://github.com/openai/codex/pull/49560) 在多智能体上下文中添加可由用户主动启用的模型目录 [@jif-oai](https://github.com/jif-oai) 
  - [#49564](https://github.com/openai/codex/pull/49564) 在 TUI 中以纯文本形式复制选定的文件路径 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#49584](https://github.com/openai/codex/pull/49584) Guardian 审核时跳过主机上的技能发现步骤 [@jif-oai](https://github.com/jif-oai) 
  - [#49595](https://github.com/openai/codex/pull/49595) 使严格网络审批测试不再依赖请求顺序 [@jif-oai](https://github.com/jif-oai) 
  - [#49598](https://github.com/openai/codex/pull/49598) 将用户对目标的显式修改保存到模型历史记录中 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49599](https://github.com/openai/codex/pull/49599) 恢复线程时返回权威的回放历史记录 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49600](https://github.com/openai/codex/pull/49600) 恢复线程时复用未更改的历史快照 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49624](https://github.com/openai/codex/pull/49624) 对显式远程会话命令使用服务器身份验证 [@cooper-oai](https://github.com/cooper-oai) 
  - [#49642](https://github.com/openai/codex/pull/49642) 允许通过托管要求禁用 Windows MXC 沙盒 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#49675](https://github.com/openai/codex/pull/49675) 先序列化 Responses 路由字段，再序列化大型输入 [@jbeckwith-oai](https://github.com/jbeckwith-oai) 
  - [#49678](https://github.com/openai/codex/pull/49678) 恢复问题答案时对命令草稿进行转义 [@imac-oai](https://github.com/imac-oai) 
  - [#49683](https://github.com/openai/codex/pull/49683) 为应用内语音添加受管理的功能开关 [@vishnu-oai](https://github.com/vishnu-oai) 
  - [#49686](https://github.com/openai/codex/pull/49686) 向正在进行的轮次发送远程留言板通知 [@jif-oai](https://github.com/jif-oai) 
  - [#49689](https://github.com/openai/codex/pull/49689) 通过 OpenTelemetry 导出技能调用事件 [@jif-oai](https://github.com/jif-oai) 
  - [#49690](https://github.com/openai/codex/pull/49690) 在以提升权限运行的 Windows 沙盒中保留 PowerShell 相对路径 [@johnl-oai](https://github.com/johnl-oai) 
  - [#49692](https://github.com/openai/codex/pull/49692) 在同一个阻塞工作线程上搜索压缩的 rollout 片段 [@npancha-openai](https://github.com/npancha-openai) 
  - [#49693](https://github.com/openai/codex/pull/49693) 将线程历史记录的投影操作移入单个阻塞任务 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#49694](https://github.com/openai/codex/pull/49694) 在可取消的阻塞工作线程上批量扫描 rollout 列表 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#49696](https://github.com/openai/codex/pull/49696) 允许 exec-server 在读完一个数据块、尚未开始读取下一块时取消文件读取 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#49701](https://github.com/openai/codex/pull/49701) 启动时检测 SQLite 数据库损坏，并保留可用于恢复的备份 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49702](https://github.com/openai/codex/pull/49702) 重命名 exec-server 中用于管理文件句柄的标识符 [@anp-oai](https://github.com/anp-oai) 
  - [#49704](https://github.com/openai/codex/pull/49704) 防止 npm 的 alpha dist-tags 回退到旧版本 [@imac-oai](https://github.com/imac-oai) 
  - [#49706](https://github.com/openai/codex/pull/49706) 升级参数注释检查工具链和 Dylint [@tamird](https://github.com/tamird) 
  - [#49708](https://github.com/openai/codex/pull/49708) 将会话索引 I/O 移出异步运行时线程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#49710](https://github.com/openai/codex/pull/49710) 使用带类型的错误码对 SQLite 数据库损坏进行分类 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49712](https://github.com/openai/codex/pull/49712) 按 Token 预算截断文本时避免扫描整个字符串 [@jif-oai](https://github.com/jif-oai) 
  - [#49713](https://github.com/openai/codex/pull/49713) 移除代码仓库内的 Codex 指南、技能和环境配置 [@anp-oai](https://github.com/anp-oai) 
  - [#49714](https://github.com/openai/codex/pull/49714) 将 API 密钥对应的 Cyber 访问计划与模型发现机制解耦 [@julee-oai](https://github.com/julee-oai) 
  - [#49715](https://github.com/openai/codex/pull/49715) 在 TUI 中添加账号安全设置提醒 [@dennyku](https://github.com/dennyku) 
  - [#49778](https://github.com/openai/codex/pull/49778) 为流式文件写入定义 exec-server 协议类型 [@anp-oai](https://github.com/anp-oai) 
  - [#49781](https://github.com/openai/codex/pull/49781) 在 MCP 沙盒元数据中包含当前环境的 MXC 后端 [@zm-oai](https://github.com/zm-oai) 
  - [#49782](https://github.com/openai/codex/pull/49782) 捕获 shell 快照失败时清理相关进程组 [@jif-oai](https://github.com/jif-oai) 
  - [#49783](https://github.com/openai/codex/pull/49783) 在 TUI 中派生线程时保留后台线程请求 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49784](https://github.com/openai/codex/pull/49784) 在要求配置中为浏览器批注 API 添加功能开关 [@tepman-oai](https://github.com/tepman-oai) 
  - [#49785](https://github.com/openai/codex/pull/49785) 为空的分页线程命名时将其持久化 [@rd-oai](https://github.com/rd-oai) 
  - [#49786](https://github.com/openai/codex/pull/49786) 明确说明在使用上下文目录时如何覆盖 V2 创建智能体所用的模型 [@jif-oai](https://github.com/jif-oai) 
  - [#49787](https://github.com/openai/codex/pull/49787) 从 Bazel 核心测试数据中移除 `AGENTS.md` [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49792](https://github.com/openai/codex/pull/49792) 在 Guardian 异步采样中支持保留的对话 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49793](https://github.com/openai/codex/pull/49793) 为 Guardian v2 异步分类添加对话模式 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49795](https://github.com/openai/codex/pull/49795) Guardian 分类器继续运行时避免重复执行同步审核 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49796](https://github.com/openai/codex/pull/49796) 对 Guardian 关于省略保留上下文的通知去重 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49798](https://github.com/openai/codex/pull/49798) 通过 Arc 共享缓存的 exec-server 环境信息 [@anp-oai](https://github.com/anp-oai) 
  - [#49799](https://github.com/openai/codex/pull/49799) 在 TUI 中保留服务器的网页搜索设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49800](https://github.com/openai/codex/pull/49800) 当关联线程缺失时，允许清理仅供回放的旁支对话 [@bc-openai](https://github.com/bc-openai) 
  - [#49801](https://github.com/openai/codex/pull/49801) 更新参数注释检查所用的 Rust 工具链操作 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49804](https://github.com/openai/codex/pull/49804) 在 TUI 快捷键提示中使用对应平台的修饰键名称 [@bc-openai](https://github.com/bc-openai) 
  - [#49805](https://github.com/openai/codex/pull/49805) 在 exec-server 客户端中添加可写文件流，仅在支持该能力时启用 [@anp-oai](https://github.com/anp-oai) 
  - [#49806](https://github.com/openai/codex/pull/49806) 在 app-server 协议中接受未知的 Codex 错误变体 [@anp-oai](https://github.com/anp-oai) 
  - [#49807](https://github.com/openai/codex/pull/49807) 默认启用基于 API 密钥的模型发现 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49809](https://github.com/openai/codex/pull/49809) 在 TUI 切换会话或重新连接时保留本地启动权限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49810](https://github.com/openai/codex/pull/49810) 在处理 Enter 键之前，先将已超时的连续粘贴内容写入输入缓冲区 [@bc-openai](https://github.com/bc-openai) 
  - [#49811](https://github.com/openai/codex/pull/49811) 在 exec-server 中处理不受支持的 `fs/writeBlock` 请求 [@anp-oai](https://github.com/anp-oai) 
  - [#49812](https://github.com/openai/codex/pull/49812) 将影子模式下的技能排序移出轮次准备流程 [@vkg-oai](https://github.com/vkg-oai) 
  - [#49813](https://github.com/openai/codex/pull/49813) 为 Amazon Bedrock Mantle 添加对 AWS GovCloud 区域的支持 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#49814](https://github.com/openai/codex/pull/49814) 支持协调关闭本地智能体树中的各个智能体 [@owenlin0](https://github.com/owenlin0) 
  - [#49816](https://github.com/openai/codex/pull/49816) 移除 TUI 中提示浏览器已成功打开的消息 [@bc-openai](https://github.com/bc-openai) 
  - [#49817](https://github.com/openai/codex/pull/49817) 为 Bedrock GovCloud 添加仅作提示的要求检查 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#49818](https://github.com/openai/codex/pull/49818) 在沙盒中打开文件时使用专用参数 [@anp-oai](https://github.com/anp-oai) 
  - [#49819](https://github.com/openai/codex/pull/49819) 当前工作目录被删除后，恢复守护进程启动和更新程序的重新执行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49822](https://github.com/openai/codex/pull/49822) 在智能体概览权限测试中用 Box 封装恢复操作的 Future [@sayan-oai](https://github.com/sayan-oai) 
  - [#49835](https://github.com/openai/codex/pull/49835) 在 TUI 中明确说明保存默认服务层级时遇到的错误 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49836](https://github.com/openai/codex/pull/49836) 支持为语音对话选择麦克风输入声道 [@bc-openai](https://github.com/bc-openai) 
  - [#49843](https://github.com/openai/codex/pull/49843) 保留守护进程诊断信息，并在报告中附上更新程序日志 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49846](https://github.com/openai/codex/pull/49846) 为每一轮捕获主机提供的扩展数据 [@sayan-oai](https://github.com/sayan-oai) 
  - [#49847](https://github.com/openai/codex/pull/49847) 将世界状态快照与渲染后的上下文一并持久化 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#49850](https://github.com/openai/codex/pull/49850) 在专用工作目录中启动 Windows 守护进程的子进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49852](https://github.com/openai/codex/pull/49852) 改进报告附件添加失败时的诊断信息 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49855](https://github.com/openai/codex/pull/49855) 对以提升权限运行的 Windows TUI 会话使用嵌入式模式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49856](https://github.com/openai/codex/pull/49856) 支持在 `codex exec` 中选择 Daybreak [@etraut-openai](https://github.com/etraut-openai) 
  - [#49857](https://github.com/openai/codex/pull/49857) 根据模型目录选择 TUI 中有关 Cyber 拒绝请求的提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49858](https://github.com/openai/codex/pull/49858) 在 TUI 中添加可保存状态的 `/daybreak` 开关 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49859](https://github.com/openai/codex/pull/49859) 在 TUI 中继续执行任务或运行后台任务时遵循 Daybreak 设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49861](https://github.com/openai/codex/pull/49861) 在状态行和终端标题中显示 Daybreak 状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49867](https://github.com/openai/codex/pull/49867) 更新提升权限启动时的警告快照，将复制快捷键改为 `⌃o` [@etraut-openai](https://github.com/etraut-openai) 
  - [#49874](https://github.com/openai/codex/pull/49874) 将用量和额度链接指向 ChatGPT 设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49875](https://github.com/openai/codex/pull/49875) 将 TUI 的启动界面与执行配置解耦 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49876](https://github.com/openai/codex/pull/49876) 移除 TUI 中用于传递个性设置的代码 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49880](https://github.com/openai/codex/pull/49880) 将授予的权限绑定到发起请求的轮次 [@anp-oai](https://github.com/anp-oai) 
  - [#49894](https://github.com/openai/codex/pull/49894) 一并返回世界状态快照和上下文更新 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#49898](https://github.com/openai/codex/pull/49898) 将扩展的文件系统访问范围限制在回调权限内 [@anp-oai](https://github.com/anp-oai) 
  - [#49910](https://github.com/openai/codex/pull/49910) 保留 TUI 快捷键绑定无效时的验证错误 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49912](https://github.com/openai/codex/pull/49912) 在临时结构化线程中遵循审批策略 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49939](https://github.com/openai/codex/pull/49939) 支持在 exec 和 SDK 中按轮次选择 Cyber 访问计划 [@mldangelo-oai](https://github.com/mldangelo-oai) 
  - [#49946](https://github.com/openai/codex/pull/49946) 防止将过期的文件搜索结果标记为新查询的结果 [@jif-oai](https://github.com/jif-oai) 
  - [#49951](https://github.com/openai/codex/pull/49951) Guardian 审核发送方时纳入先前的助手上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#49956](https://github.com/openai/codex/pull/49956) 缓存用于展开 MCP 钩子参数的占位符正则表达式 [@jif-oai](https://github.com/jif-oai) 
  - [#49959](https://github.com/openai/codex/pull/49959) 测试在会话索引中追加和移除线程名称的操作 [@jif-oai](https://github.com/jif-oai) 
  - [#49972](https://github.com/openai/codex/pull/49972) 在 exec-server 的各个输出块之间共享字节缓冲区 [@jif-oai](https://github.com/jif-oai) 
  - [#49987](https://github.com/openai/codex/pull/49987) 添加可续期的 EMA HTTP 身份验证，并支持凭据版本管理 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#49993](https://github.com/openai/codex/pull/49993) 保留的上下文发生变化时，维持 Guardian 异步历史记录的前缀 [@felixxia-oai](https://github.com/felixxia-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.161.0) 

<a name="section-82"></a>

###   Codex CLI 0.160.1   

````
$ npm install -g @openai/codex@0.160.1
````

查看详情  

## 问题修复

  - 使用显式配置的远程环境变量启动远程 stdio MCP 服务器时，保留 `SYSTEMROOT`、`TEMP` 和 `TMP`，以便 Unix 主机保留 Windows 执行器的启动环境。 

## 变更日志

  - [#51121](https://github.com/openai/codex/pull/51121)：将保留 Windows 远程 MCP 环境变量的修复移植到 0.160。 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.160.1) 

<a name="section-83"></a>

###   iOS 版 ChatGPT  1.2026.267   

### 新功能

  - 新增的主屏幕小组件可显示您所选电脑上的最近任务。 
  - 您可以通过主屏幕和锁定屏幕小组件查看剩余用量和重置时间。 
  - 新增一项设置，可让键盘在发送消息后保持展开。 

### 改进与问题修复

  - 返回应用时，任务列表刷新更快，并会保留已有的任务标题。 
  - 修复了加载或滚动浏览任务列表时部分任务未显示的问题。 
  - 切换到首页、发送消息以及展开或收起键盘时，过渡动画更加流畅。 
  - 取消排队中的提示词后，可恢复的文本和附件会回到编辑器中。 
  - 选择文本或加载较早的消息时，对话记录的显示更加稳定。 
  - 现在，创建工作树时会使用您在电脑上设置的存储位置。 

<a name="section-84"></a>

###   Codex App  26.930   

### 新功能

  - 现在可以将选中的聊天批量移至同一个项目。 

### 性能改进与问题修复

  - 改进了将托管工作树关联到聊天时的故障恢复机制。 
  - 修复了代码改动较大时，差异视图在某些缩放比例下显示为空白的问题。 
  - 改进了队列中的消息发送失败或聊天打开失败后的重试机制。 

<a name="section-85"></a>

###   Codex CLI 0.160.0   

````
$ npm install -g @openai/codex@0.160.0
````

查看详情  

## 新功能

  - 在智能体指挥中心，可以用键盘选择“显示更多”，浏览更早的任务。([#49106](https://github.com/openai/codex/pull/49106)) 
  - 在受支持的本地 Linux X11 终端中，可以在全屏模式下选中会话记录中的文本，并用鼠标中键粘贴。([#49112](https://github.com/openai/codex/pull/49112)) 
  - 策略允许时，可以在项目之外使用工作空间的默认设置启动会话。恢复会话时会还原已保存的权限。([#49160](https://github.com/openai/codex/pull/49160)) 
  - Guardian 审查新增了需要用户主动启用的功能。启用后，Guardian 可以检索用户先前给出的指令，并将智能体交接时的上下文纳入审查。([#49036](https://github.com/openai/codex/pull/49036), [#49057](https://github.com/openai/codex/pull/49057)) 

## 问题修复

  - 重新连接后，系统会先确认此前状态不明的提交是否成功，再继续发送队列中尚未发送的消息，避免重复发送。([#49105](https://github.com/openai/codex/pull/49105)) 
  - 终端界面现在会保留服务器的模型提供商、推理摘要和输出详细程度设置，并在用于恢复或派生会话的历史记录中显示正确的会话。([#49144](https://github.com/openai/codex/pull/49144), [#49161](https://github.com/openai/codex/pull/49161), [#49171](https://github.com/openai/codex/pull/49171)) 
  - 修复了 Windows 沙盒中 PowerShell 回退机制和长路径权限修复逻辑的问题，并阻止后台辅助进程弹出不必要的控制台窗口。([#49019](https://github.com/openai/codex/pull/49019), [#49058](https://github.com/openai/codex/pull/49058), [#49098](https://github.com/openai/codex/pull/49098), [#49164](https://github.com/openai/codex/pull/49164), [#49386](https://github.com/openai/codex/pull/49386)) 
  - 子智能体现在会保留仍在启动的环境。环境就绪后，子智能体会收到相应的配置；如果准备失败，则会收到错误信息。([#49075](https://github.com/openai/codex/pull/49075)) 
  - 避免 SQLite 在建立连接和记录日志时卡住，并直接报告初始化错误，以免将其误报为超时。([#49032](https://github.com/openai/codex/pull/49032), [#49102](https://github.com/openai/codex/pull/49102)) 
  - 显式指定的提供商模型目录不再包含提供商不支持的内置模型，刷新失败后也不再沿用过期条目。([#49135](https://github.com/openai/codex/pull/49135)) 

## 文档

  - 说明了提供商凭据如何使用已配置的存储后端，以及 `env_key` 如何指定存放 API 密钥的环境变量。([#49118](https://github.com/openai/codex/pull/49118)) 

## 维护

  - 缓存已解析的插件清单，并为远程插件请求复用 HTTP 连接，减少加载插件时的重复工作。([#49099](https://github.com/openai/codex/pull/49099), [#49100](https://github.com/openai/codex/pull/49100)) 
  - 新增后台回收机制，释放日志数据库中未使用的空间，减少磁盘占用。([#49069](https://github.com/openai/codex/pull/49069)) 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.159.0...rust-v0.160.0](https://github.com/openai/codex/compare/rust-v0.159.0...rust-v0.160.0)

  - [#48983](https://github.com/openai/codex/pull/48983) 更新线程时间戳时避免重写全部元数据 [@jif-oai](https://github.com/jif-oai) 
  - [#49000](https://github.com/openai/codex/pull/49000) 使记忆功能的启动元数据测试独立于 Git 元数据补充流程 [@jif-oai](https://github.com/jif-oai) 
  - [#49019](https://github.com/openai/codex/pull/49019) 为 Windows MXC 沙盒使用兼容的 PowerShell 回退方案 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#49028](https://github.com/openai/codex/pull/49028) 在 macOS 沙盒策略中使用 ioctl 的数值 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#49031](https://github.com/openai/codex/pull/49031) 改进 ChatGPT 登录成功时的提示文案 [@bc-openai](https://github.com/bc-openai) 
  - [#49032](https://github.com/openai/codex/pull/49032) 避免 SQLite 在建立连接和向 stderr 记录跟踪区段时卡住 [@jif-oai](https://github.com/jif-oai) 
  - [#49036](https://github.com/openai/codex/pull/49036) 为 Guardian 审查添加需要用户主动启用的对话历史检索功能 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49037](https://github.com/openai/codex/pull/49037) 在全屏状态栏中显示规划模式的循环切换提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#49038](https://github.com/openai/codex/pull/49038) 在 Guardian 审查中保留加密的智能体消息 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#49041](https://github.com/openai/codex/pull/49041) 以纯文本形式复制行内代码中选中的内容 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#49043](https://github.com/openai/codex/pull/49043) 更新终端界面中 Pro 套餐的显示名称 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49057](https://github.com/openai/codex/pull/49057) 为 Guardian 审查添加包含智能体交接信息的根上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#49058](https://github.com/openai/codex/pull/49058) 修复 Windows 沙盒对较长运行时路径的 ACL 修复逻辑 [@darius-oai](https://github.com/darius-oai) 
  - [#49060](https://github.com/openai/codex/pull/49060) 针对原生智能体消息更新 Guardian 消息快照 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49065](https://github.com/openai/codex/pull/49065) 更新 Guardian 交接快照，以反映单独的智能体消息 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#49067](https://github.com/openai/codex/pull/49067) 避免在 Windows 沙盒策略事件中包含配置值 [@zm-oai](https://github.com/zm-oai) 
  - [#49069](https://github.com/openai/codex/pull/49069) 在后台回收 SQLite 日志数据库中未使用的数据页 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49073](https://github.com/openai/codex/pull/49073) 在终端界面中报告实时语音目录的错误 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49074](https://github.com/openai/codex/pull/49074) 将 Cargo 包版本传递给 Bazel Rust 构建目标 [@tamird](https://github.com/tamird) 
  - [#49075](https://github.com/openai/codex/pull/49075) 启动子智能体时保留尚未就绪的环境 [@sayan-oai](https://github.com/sayan-oai) 
  - [#49076](https://github.com/openai/codex/pull/49076) 在技能分析中避免收集用不到的 Git 元数据 [@tamird](https://github.com/tamird) 
  - [#49079](https://github.com/openai/codex/pull/49079) 更新并集中管理终端界面的订阅标签 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49082](https://github.com/openai/codex/pull/49082) 处理 Guardian 差异中的路径时跳过远程 Git 仓库探测 [@jif-oai](https://github.com/jif-oai) 
  - [#49084](https://github.com/openai/codex/pull/49084) 以增量方式跟踪 app-server 中正在进行的轮次 [@tamird](https://github.com/tamird) 
  - [#49089](https://github.com/openai/codex/pull/49089) 在终端界面和复制的回复中显示后续指令标签 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49093](https://github.com/openai/codex/pull/49093) 精简启动时的推广内容，仅显示适用于当前平台的桌面应用提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49096](https://github.com/openai/codex/pull/49096) 在 Cargo 和 Bazel 锁文件中将 `h2` 从 0.4.16 更新至 0.4.19 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#49097](https://github.com/openai/codex/pull/49097) 将压缩功能的使用限制通知生命周期扩展 [@xli-oai](https://github.com/xli-oai) 
  - [#49098](https://github.com/openai/codex/pull/49098) 在执行服务器上确定 Windows 沙盒使用的 PowerShell 回退方案 [@zm-oai](https://github.com/zm-oai) 
  - [#49099](https://github.com/openai/codex/pull/49099) 缓存已解析的插件清单，供不同插件工作流复用 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49100](https://github.com/openai/codex/pull/49100) 为远程插件请求复用 HTTP 连接池 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#49102](https://github.com/openai/codex/pull/49102) 保留 SQLite 的空间回收模式，并报告连接池初始化错误 [@bc-openai](https://github.com/bc-openai) 
  - [#49103](https://github.com/openai/codex/pull/49103) 根据预计耗时均衡分配 Windows Bazel 测试分片的负载 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#49105](https://github.com/openai/codex/pull/49105) 重新连接后继续发送终端界面中尚未发送的输入 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49106](https://github.com/openai/codex/pull/49106) 在智能体指挥中心支持分页浏览历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#49112](https://github.com/openai/codex/pull/49112) 支持 X11 主选择区和鼠标中键粘贴 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#49114](https://github.com/openai/codex/pull/49114) 让远程压缩测试使用模拟的 ChatGPT 服务器 [@OLI-OAI](https://github.com/OLI-OAI) 
  - [#49117](https://github.com/openai/codex/pull/49117) 按各线程对应的产品 SKU 归集分析请求 [@papayo-oai](https://github.com/papayo-oai) 
  - [#49118](https://github.com/openai/codex/pull/49118) 更正有关提供商身份验证信息存储方式的文档 [@celia-oai](https://github.com/celia-oai) 
  - [#49119](https://github.com/openai/codex/pull/49119) 在因内容过滤而重试时提供恢复指引 [@won-openai](https://github.com/won-openai) 
  - [#49127](https://github.com/openai/codex/pull/49127) 在分配预算前对云端和执行器的技能列表去重 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#49130](https://github.com/openai/codex/pull/49130) 将内容过滤指引移至共用的 Responses 重试处理程序 [@won-openai](https://github.com/won-openai) 
  - [#49135](https://github.com/openai/codex/pull/49135) 以显式指定的提供商模型目录为准 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49136](https://github.com/openai/codex/pull/49136) 移除终端界面按键提示中 Option 符号后的加号分隔符 [@bc-openai](https://github.com/bc-openai) 
  - [#49138](https://github.com/openai/codex/pull/49138) 向参与轮次生命周期处理的组件提供原始错误详情 [@bryanashley](https://github.com/bryanashley) 
  - [#49144](https://github.com/openai/codex/pull/49144) 在终端界面中保留服务器的推理摘要和输出详细程度设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49145](https://github.com/openai/codex/pull/49145) 连接服务器时，在 `/status` 中隐藏推理摘要设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49147](https://github.com/openai/codex/pull/49147) 简化云任务基础 URL 的规范化处理 [@akira-oai](https://github.com/akira-oai) 
  - [#49153](https://github.com/openai/codex/pull/49153) 在终端界面中复制引用块内选中的内容时省略引用标记 [@bc-openai](https://github.com/bc-openai) 
  - [#49160](https://github.com/openai/codex/pull/49160) 支持在项目之外使用工作空间默认设置启动终端界面会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49161](https://github.com/openai/codex/pull/49161) 在终端界面中使用 app-server 的提供商默认设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49164](https://github.com/openai/codex/pull/49164) 阻止后台子进程在 Windows 上弹出控制台窗口 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49171](https://github.com/openai/codex/pull/49171) 修复终端界面历史记录中的模型提供商查找逻辑 [@etraut-openai](https://github.com/etraut-openai) 
  - [#49386](https://github.com/openai/codex/pull/49386) [0.160] 将剩余的 Windows 控制台修复移植到已冻结的 alpha.6 版本 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49763](https://github.com/openai/codex/pull/49763) [0.160] 将维护分支的目录和安全提醒更新移植到 0.160 [@andrewgu-oai](https://github.com/andrewgu-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.160.0) 

<a name="section-86"></a>

##  2026年9月 

<a name="section-87"></a>

###   Codex CLI 0.159.3   

````
$ npm install -g @openai/codex@0.159.3
````

查看详情  

## 新功能

  - 使用 ChatGPT 登录且符合条件的本地会话现在可以显示可选提醒，提示用户完成账户安全设置。（[#49744](https://github.com/openai/codex/pull/49744)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.159.2...rust-v0.159.3](https://github.com/openai/codex/compare/rust-v0.159.2...rust-v0.159.3)

  - [#49744](https://github.com/openai/codex/pull/49744) [0.159] 将账户安全设置提醒功能回移到 0.159.3 版本 [@andrewgu-oai](https://github.com/andrewgu-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.159.3) 

<a name="section-88"></a>

###   Codex App  26.928   

### 性能改进与问题修复

  - 改进了终端在已关联工作树中的启动流程，并修复了因工作树环境设置不可用而导致终端启动失败的问题。 
  - 您在任务进行中发送新指令时，仍能看到之前的回答。 
  - 修复了自动滚动问题。使用键盘浏览消息时，视图不会再跳回最新回复。 
  - 改进了您返回应用窗口时的启动恢复机制。 

<a name="section-89"></a>

###   Codex 和 ChatGPT 工作中的 GPT-6.1 Sol   

处理复杂任务时，GPT-6.1 Sol 的性能接近 Astra，成本也比 Astra 低。如果您需要反复执行涉及代码、应用和文档的长时间任务，可以考虑使用 GPT-6.1 Sol。您能否使用该模型取决于您的套餐、客户端和工作空间设置。

请使用 `gpt-6.1-sol`。有关可用范围，请参阅[模型](models.md#gpt-61-sol)。如需比较不同模型，请参阅[模型选择](https://developers.openai.com/zh-Hans/api/docs/guides/model-selection#when-to-consider-gpt-61-sol)。

<a name="section-90"></a>

###   Codex CLI 0.159.2   

````
$ npm install -g @openai/codex@0.159.2
````

查看详情  

## 问题修复

  - 在 Windows 上，Codex 启动后台进程或在沙盒中执行命令时，控制台窗口不再一闪而过。（[#49385](https://github.com/openai/codex/pull/49385)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.159.1...rust-v0.159.2](https://github.com/openai/codex/compare/rust-v0.159.1...rust-v0.159.2)

  - [#49385](https://github.com/openai/codex/pull/49385) [0.159] 将阻止 Windows 控制台窗口弹出的修复移植到 0.159.2 [@andrewgu-oai](https://github.com/andrewgu-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.159.2) 

<a name="section-91"></a>

###   Codex CLI 0.159.1   

````
$ npm install -g @openai/codex@0.159.1
````

查看详情  

## 新功能

  - 内置模型目录以及 Amazon Bedrock 的 Mantle 和 Runtime 模型目录均已加入 GPT-6.1 Sol，并将其设为默认模型。（[#49323](https://github.com/openai/codex/pull/49323)、[#49342](https://github.com/openai/codex/pull/49342)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.159.0...rust-v0.159.1](https://github.com/openai/codex/compare/rust-v0.159.0...rust-v0.159.1)

  - [#49323](https://github.com/openai/codex/pull/49323) [0.159] 准备回移到 0.159.1 版本的更改 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#49342](https://github.com/openai/codex/pull/49342) [0.159] 回移 Bedrock 模型目录中与 GPT-6.1 Sol 相关的更改 [@celia-oai](https://github.com/celia-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.159.1) 

<a name="section-92"></a>

###   Codex CLI 0.159.0   

````
$ npm install -g @openai/codex@0.159.0
````

查看详情  

## 新功能

  - 主动启用 `instant_interrupt` 后，您可以在模型生成回复期间或代码模式调用长时间运行时输入新内容，引导 Codex 调整方向。（[#48135](https://github.com/openai/codex/pull/48135)、[#48141](https://github.com/openai/codex/pull/48141)） 
  - 新会话采用紧凑的欢迎界面和统一的页眉。在一轮对话进行中和结束后，界面偶尔会显示使用提示。（[#48513](https://github.com/openai/codex/pull/48513)、[#48562](https://github.com/openai/codex/pull/48562)、[#48352](https://github.com/openai/codex/pull/48352)） 
  - 关闭警告查看器时，已查看的警告会自动清除。要保留当前警告以便稍后查看，请按 `k`。（[#48205](https://github.com/openai/codex/pull/48205)、[#48206](https://github.com/openai/codex/pull/48206)） 
  - 在决定是否执行计划时，您可以滚动查看对话记录。（[#48805](https://github.com/openai/codex/pull/48805)） 
  - Mermaid 原生渲染现已支持更多种类的流程图连线、标签和节点分组。（[#48814](https://github.com/openai/codex/pull/48814)、[#48895](https://github.com/openai/codex/pull/48895)） 
  - App Server 客户端可以从指定条目开始，分页读取对话线程的历史记录。（[#48151](https://github.com/openai/codex/pull/48151)） 

## 问题修复

  - 在 Windows 上启动 MCP 服务器、代码模式宿主进程或通过管道执行命令时，不再弹出多余的控制台窗口。启动器受限时可回退到嵌入式模式。（[#48138](https://github.com/openai/codex/pull/48138)、[#48238](https://github.com/openai/codex/pull/48238)、[#48483](https://github.com/openai/codex/pull/48483)、[#48491](https://github.com/openai/codex/pull/48491)） 
  - 复制对话记录中选定的内容时，会保留 Markdown 表格、格式和有意义的空白字符。现在有更多终端默认在选中内容后自动复制。（[#48548](https://github.com/openai/codex/pull/48548)、[#48549](https://github.com/openai/codex/pull/48549)、[#48469](https://github.com/openai/codex/pull/48469)） 
  - 切换任务时，空白会话会保留草稿。对话线程在首轮对话开始前也可以归档并显示在列表中。（[#48628](https://github.com/openai/codex/pull/48628)、[#48828](https://github.com/openai/codex/pull/48828)、[#48199](https://github.com/openai/codex/pull/48199)） 
  - 在本地登录 ChatGPT 时，现在可以正常打开浏览器。首次使用引导也提供了快速复制登录链接的方式。（[#48502](https://github.com/openai/codex/pull/48502)、[#48544](https://github.com/openai/codex/pull/48544)） 
  - 已获批准的命令仍受文件系统显式拒绝规则的约束。可写根目录下的 `.aws` 目录默认受到保护。（[#48155](https://github.com/openai/codex/pull/48155)、[#48176](https://github.com/openai/codex/pull/48176)） 
  - 修复了允许联网的 macOS 沙盒中的 TLS 访问问题，以及必须通过代理联网的远程环境中的访问问题。（[#48565](https://github.com/openai/codex/pull/48565)、[#48198](https://github.com/openai/codex/pull/48198)） 

## 维护更新

  - 移除了自动推荐后续提示词的功能和 `tui.prompt_suggestions` 设置。（[#48621](https://github.com/openai/codex/pull/48621)） 
  - 移除了内置的 `plugin-creator` 技能。（[#48604](https://github.com/openai/codex/pull/48604)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.158.0...rust-v0.159.0](https://github.com/openai/codex/compare/rust-v0.158.0...rust-v0.159.0)

  - [#48135](https://github.com/openai/codex/pull/48135) 新增一项需要主动启用的功能，让代码模式在收到新的用户输入时让出控制权 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#48138](https://github.com/openai/codex/pull/48138) 在 Windows 上启动代码模式宿主进程时阻止控制台窗口弹出 [@zm-oai](https://github.com/zm-oai) 
  - [#48141](https://github.com/openai/codex/pull/48141) 收到新的用户输入时中断当前模型回复 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#48143](https://github.com/openai/codex/pull/48143) 重新连接时保持执行器 MCP 凭据之间的隔离 [@rreichel3-oai](https://github.com/rreichel3-oai) 
  - [#48151](https://github.com/openai/codex/pull/48151) 为 `thread/items/list` 分页添加条目锚点 [@btraut-openai](https://github.com/btraut-openai) 
  - [#48155](https://github.com/openai/codex/pull/48155) 准备执行已获批准的命令时保留文件系统的显式拒绝规则 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#48157](https://github.com/openai/codex/pull/48157) 即使启动进程仍隶属于 Windows 作业对象，也允许启动守护进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48158](https://github.com/openai/codex/pull/48158) 修复 Guardian 保留的上下文中的间距问题，以及对空助手消息的处理问题 [@olliem-oai](https://github.com/olliem-oai) 
  - [#48168](https://github.com/openai/codex/pull/48168) 为每个请求生成唯一的 exec-server 进程 ID [@sdcoffey](https://github.com/sdcoffey) 
  - [#48174](https://github.com/openai/codex/pull/48174) 在对话轮次和上下文压缩的分析数据中保留用量限制的时间窗口 [@rhan-oai](https://github.com/rhan-oai) 
  - [#48176](https://github.com/openai/codex/pull/48176) 保护沙盒可写根目录下的 `.aws` 目录 [@jackz100](https://github.com/jackz100) 
  - [#48187](https://github.com/openai/codex/pull/48187) 修复加载 shell 快照时 zsh 别名的引号处理问题 [@jif-oai](https://github.com/jif-oai) 
  - [#48190](https://github.com/openai/codex/pull/48190) 在解析智能体留言板的 SSE 帧之前限制帧大小 [@jif-oai](https://github.com/jif-oai) 
  - [#48197](https://github.com/openai/codex/pull/48197) 优化 Bazel 快速构建中的 `blake3` [@jif-oai](https://github.com/jif-oai) 
  - [#48198](https://github.com/openai/codex/pull/48198) 遵循执行环境的代理要求 [@seanh-oai](https://github.com/seanh-oai) 
  - [#48199](https://github.com/openai/codex/pull/48199) 让预览为空的已归档对话线程仍显示在列表中 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#48200](https://github.com/openai/codex/pull/48200) 将 Responses 的标头转换逻辑提取到共享模块 [@anp-oai](https://github.com/anp-oai) 
  - [#48205](https://github.com/openai/codex/pull/48205) 关闭查看器时清除已查看的 TUI 警告 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48206](https://github.com/openai/codex/pull/48206) 为警告查看器添加保留当前警告并查看下一条的操作 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48207](https://github.com/openai/codex/pull/48207) 终止代码模式时，为观察者保留已排队的输出 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#48211](https://github.com/openai/codex/pull/48211) 将控制权移交给外部编辑器时保持 Codex 可见 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48213](https://github.com/openai/codex/pull/48213) 在 Linux 上的 CLI 测试中隔离可执行测试文件的各个副本 [@jif-oai](https://github.com/jif-oai) 
  - [#48222](https://github.com/openai/codex/pull/48222) 为被截断的代码模式调用保留稍后返回的结果元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#48224](https://github.com/openai/codex/pull/48224) 在上下文压缩期间保留模型与访问计划的对应关系 [@jamy-OAI](https://github.com/jamy-OAI) 
  - [#48229](https://github.com/openai/codex/pull/48229) 将 Responses 的失败信息解析逻辑提取到专用模块 [@anp-oai](https://github.com/anp-oai) 
  - [#48238](https://github.com/openai/codex/pull/48238) 阻止本地 Windows MCP 服务器弹出控制台窗口 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - [#48272](https://github.com/openai/codex/pull/48272) 防止 Windows 守护进程在启动后继续占用启动器的标准输入输出流 [@zm-oai](https://github.com/zm-oai) 
  - [#48318](https://github.com/openai/codex/pull/48318) 让 TUI 持续尝试重新连接，直到统一的截止时间 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48344](https://github.com/openai/codex/pull/48344) 覆盖 OpenAI 提供方的端点设置时保留工具元数据 [@peilin-openai](https://github.com/peilin-openai) 
  - [#48350](https://github.com/openai/codex/pull/48350) 将重新连接命令单独显示在一行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48352](https://github.com/openai/codex/pull/48352) 在 TUI 中每轮任务执行期间和完成后显示使用提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48353](https://github.com/openai/codex/pull/48353) 在执行器可用性变化时保持技能目录稳定 [@vkg-oai](https://github.com/vkg-oai) 
  - [#48469](https://github.com/openai/codex/pull/48469) 在更多终端中默认自动复制对话记录中选定的内容 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48483](https://github.com/openai/codex/pull/48483) 阻止使用管道的 Windows 子进程弹出控制台窗口 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48489](https://github.com/openai/codex/pull/48489) 修复 Mermaid 对形状、关系和状态描述的解析 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48491](https://github.com/openai/codex/pull/48491) 在 Windows 启动器受限时回退到嵌入式模式 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48502](https://github.com/openai/codex/pull/48502) 修复本地 App Server 通过浏览器登录 ChatGPT 的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48508](https://github.com/openai/codex/pull/48508) 使用新输入引导当前轮次时保留 WebSocket 续接状态 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#48513](https://github.com/openai/codex/pull/48513) 更新新会话的 TUI 欢迎界面 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48531](https://github.com/openai/codex/pull/48531) 为 Windows 沙盒运行时注册错误补充上下文信息 [@zm-oai](https://github.com/zm-oai) 
  - [#48544](https://github.com/openai/codex/pull/48544) 让首次使用引导中的登录链接更易于复制 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48547](https://github.com/openai/codex/pull/48547) 让花朵动画在重播后淡出并回到空闲状态 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48548](https://github.com/openai/codex/pull/48548) 在 TUI 渲染过程中保留表格单元格的来源元数据 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48549](https://github.com/openai/codex/pull/48549) 复制 TUI 回复时保留 Markdown 表格和空白字符 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48551](https://github.com/openai/codex/pull/48551) 修复 TUI 对零值表达式和含大型合取运算符的表达式的数学渲染问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48560](https://github.com/openai/codex/pull/48560) 操作对话记录时保持正在显示的使用提示不变 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48562](https://github.com/openai/codex/pull/48562) 在 TUI 中统一使用无边框的会话页眉 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48565](https://github.com/openai/codex/pull/48565) 在允许联网的 Seatbelt 配置中允许 macOS 评估 TLS 信任状态 [@winston-openai](https://github.com/winston-openai) 
  - [#48568](https://github.com/openai/codex/pull/48568) 允许 exec-server 将对获准访问的私有 IP 地址的请求代理到上游 [@open-matt](https://github.com/open-matt) 
  - [#48574](https://github.com/openai/codex/pull/48574) 在描述之前保留延迟加载工具的命名空间名称 [@adaley-openai](https://github.com/adaley-openai) 
  - [#48575](https://github.com/openai/codex/pull/48575) 给已配置的执行器留出更多上线时间 [@richardopenai](https://github.com/richardopenai) 
  - [#48604](https://github.com/openai/codex/pull/48604) 移除内置的 `plugin-creator` 技能 [@martinauyeung-oai](https://github.com/martinauyeung-oai) 
  - [#48611](https://github.com/openai/codex/pull/48611) 集中检查 Persistent 模式是否已启用 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#48621](https://github.com/openai/codex/pull/48621) 从 TUI 中移除后续提示词建议 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48623](https://github.com/openai/codex/pull/48623) 在 TUI 中保留空 Markdown 列表项的标记 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48626](https://github.com/openai/codex/pull/48626) 切换 TUI 会话时停止显示上一会话的摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48628](https://github.com/openai/codex/pull/48628) 切换任务时保留空白的 TUI 会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48643](https://github.com/openai/codex/pull/48643) 将预配置的 macOS CLI 程序包命名为 ChatGPT [@riley-oai](https://github.com/riley-oai) 
  - [#48646](https://github.com/openai/codex/pull/48646) 修复命令中心测试中对会话启动辅助函数的调用 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48686](https://github.com/openai/codex/pull/48686) 从信息级别日志中移除 WebSocket 标头和工具载荷 [@chess-oai](https://github.com/chess-oai) 
  - [#48724](https://github.com/openai/codex/pull/48724) 避免 MCP 标准输入输出测试在 Linux 上因竞态触发 ETXTBSY 错误 [@jif-oai](https://github.com/jif-oai) 
  - [#48725](https://github.com/openai/codex/pull/48725) 保留已确认的代码模式消息，供 Guardian 审查 [@ankushg](https://github.com/ankushg) 
  - [#48727](https://github.com/openai/codex/pull/48727) 统一创建可执行测试文件，避免在 Linux 上因竞态触发 ETXTBSY 错误 [@jif-oai](https://github.com/jif-oai) 
  - [#48754](https://github.com/openai/codex/pull/48754) 以无边框形式显示 `/status`，并让较长的值自动换行 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48757](https://github.com/openai/codex/pull/48757) 使 TUI 状态微光动画的节奏与桌面端页眉一致 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48761](https://github.com/openai/codex/pull/48761) 在紧凑的终端活动视图中显示已隐藏的输出行数 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48764](https://github.com/openai/codex/pull/48764) 保留 MCP 应用资源的 URI，同时避免设置默认显示模式 [@victor-openai](https://github.com/victor-openai) 
  - [#48772](https://github.com/openai/codex/pull/48772) 修复通过较长的符号链接路径连接 Unix 套接字时出现的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48775](https://github.com/openai/codex/pull/48775) 使置顶的对话记录标题与原提示词的样式一致 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48776](https://github.com/openai/codex/pull/48776) 从 TUI 任务行中移除 `current` 标记 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48779](https://github.com/openai/codex/pull/48779) 在父级上下文压缩时保留 Guardian 的独立历史记录 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48783](https://github.com/openai/codex/pull/48783) 支持复用对话线程的连接来查询单个 MCP 服务器的状态 [@victor-openai](https://github.com/victor-openai) 
  - [#48796](https://github.com/openai/codex/pull/48796) 新增一项需要主动启用的功能，在 Guardian 熔断器触发中断时返回结构化错误 [@won-openai](https://github.com/won-openai) 
  - [#48799](https://github.com/openai/codex/pull/48799) 修复 Windows 终端捕获过程中的 SGR 鼠标事件报告问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48800](https://github.com/openai/codex/pull/48800) 使用终端调色板显示 Markdown 有序列表的标记 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48805](https://github.com/openai/codex/pull/48805) 允许在模态窗口打开时使用滚轮浏览对话记录 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48807](https://github.com/openai/codex/pull/48807) 在 TUI 的轮次完成信息栏中显示较短轮次的耗时 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48812](https://github.com/openai/codex/pull/48812) 根据历史记录对空闲的对话线程进行预热 [@vkg-oai](https://github.com/vkg-oai) 
  - [#48814](https://github.com/openai/codex/pull/48814) 保留 Mermaid 标签中的标点符号，包括分号 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48819](https://github.com/openai/codex/pull/48819) 为工具和技能的上下文指标显式设置直方图分桶 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#48824](https://github.com/openai/codex/pull/48824) 使语音 RTP 时间戳与每个数据包所含的 20 毫秒音频保持对齐 [@bc-openai](https://github.com/bc-openai) 
  - [#48827](https://github.com/openai/codex/pull/48827) 在 Ghostty 和 Kitty 中将鼠标移到对话记录的链接上时显示手形指针 [@bc-openai](https://github.com/bc-openai) 
  - [#48828](https://github.com/openai/codex/pull/48828) 允许在首轮对话开始前归档对话线程 [@bc-openai](https://github.com/bc-openai) 
  - [#48829](https://github.com/openai/codex/pull/48829) 短暂等待 Windows 沙盒预配服务启动 [@zm-oai](https://github.com/zm-oai) 
  - [#48830](https://github.com/openai/codex/pull/48830) 在 TUI 中显示简短、语气中性的中断通知 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48895](https://github.com/openai/codex/pull/48895) 扩展对 Mermaid 流程图语法的原生支持 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48973](https://github.com/openai/codex/pull/48973) 将实时身份验证的回退测试与启动时的预热过程隔离 [@jif-oai](https://github.com/jif-oai) 
  - [#48982](https://github.com/openai/codex/pull/48982) 防止留言板通知重新打开最终答复 [@eknight-oai](https://github.com/eknight-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.159.0) 

<a name="section-93"></a>

###   Codex CLI 0.158.0   

````
$ npm install -g @openai/codex@0.158.0
````

查看详情  

## 新功能

  - 在全屏 TUI 中，可以配置选中即复制和右键粘贴。复制对话记录中的选定内容时，现在会保留 Markdown 格式。（[#47639](https://github.com/openai/codex/pull/47639)、[#47896](https://github.com/openai/codex/pull/47896)、[#48118](https://github.com/openai/codex/pull/48118)） 
  - 现在可以连接到要求使用预先注册的 OAuth 客户端密钥的 MCP 服务器，也可以通过 `codex mcp add --oauth-client-secret` 进行连接。（[#47891](https://github.com/openai/codex/pull/47891)） 
  - 可以使用持有者令牌保护直连 exec-server 的 WebSocket 连接，包括通过 app-server 配置的连接。（[#47601](https://github.com/openai/codex/pull/47601)、[#47648](https://github.com/openai/codex/pull/47648)） 
  - 图像生成和编辑请求可以明确指定透明背景。编辑请求现在也支持对话中以文件形式存储的图像。（[#47484](https://github.com/openai/codex/pull/47484)、[#47956](https://github.com/openai/codex/pull/47956)） 
  - 对于以提升的权限运行的命令，现在默认启用终端输入审批。仅在运行时授予的权限不再触发不必要的审查。（[#47799](https://github.com/openai/codex/pull/47799)、[#48073](https://github.com/openai/codex/pull/48073)） 

## 错误修复

  - 修复了常规 Windows 10 路径、已存储的凭据被拒绝以及权限策略过大导致的 Windows 沙盒故障。（[#47672](https://github.com/openai/codex/pull/47672)、[#47695](https://github.com/openai/codex/pull/47695)、[#47919](https://github.com/openai/codex/pull/47919)） 
  - 修复了存在嵌套可写根目录时 Linux 沙盒的启动问题，并确保 Linux 和 macOS 上各个可写根目录中的 Git 元数据均受到保护。（[#47623](https://github.com/openai/codex/pull/47623)、[#47974](https://github.com/openai/codex/pull/47974)） 
  - macOS 上的补丁操作现在能识别现有权限涵盖的系统路径别名，避免不必要的审批提示。（[#47879](https://github.com/openai/codex/pull/47879)） 
  - 收到新的用户输入时，系统现在会重新审查待审批的操作，因此询问状态不会自动中止该操作。（[#47819](https://github.com/openai/codex/pull/47819)） 
  - Mermaid 流程图现在能正确渲染带引号的标签和 & 符号。对于不支持的图表，界面会说明改为显示源码的原因。（[#47572](https://github.com/openai/codex/pull/47572)、[#47678](https://github.com/openai/codex/pull/47678)） 
  - 命令完成事件现在包含命令执行初期的输出，并会向客户端报告进程启动失败。（[#47529](https://github.com/openai/codex/pull/47529)、[#47665](https://github.com/openai/codex/pull/47665)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.157.0...rust-v0.158.0](https://github.com/openai/codex/compare/rust-v0.157.0...rust-v0.158.0)

  - [#47441](https://github.com/openai/codex/pull/47441) 对话记录底部的快捷键提示采用次要文本样式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47447](https://github.com/openai/codex/pull/47447) 将 WebSocket 身份验证逻辑提取到 `codex-websocket-auth` [@euroelessar](https://github.com/euroelessar) 
  - [#47458](https://github.com/openai/codex/pull/47458) 并行刷新指令和准备工具 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47484](https://github.com/openai/codex/pull/47484) 支持在图像生成时明确指定背景 [@alicec-oai](https://github.com/alicec-oai) 
  - [#47520](https://github.com/openai/codex/pull/47520) 通过 `AgentControl` 处理会话中的智能体操作 [@jif-oai](https://github.com/jif-oai) 
  - [#47529](https://github.com/openai/codex/pull/47529) 统一执行机制启动命令失败时，发出命令生命周期事件 [@steipete-oai](https://github.com/steipete-oai) 
  - [#47536](https://github.com/openai/codex/pull/47536) 通过 `AgentControl` 处理智能体查找和 V2 上下文 [@jif-oai](https://github.com/jif-oai) 
  - [#47539](https://github.com/openai/codex/pull/47539) 测试发生中断时一次性命令的启动失败记录能否持久保存 [@jif-oai](https://github.com/jif-oai) 
  - [#47540](https://github.com/openai/codex/pull/47540) 添加禁用多智能体 v2 直接消息的选项 [@jif-oai](https://github.com/jif-oai) 
  - [#47565](https://github.com/openai/codex/pull/47565) 按原因和进度对运行记录读取失败进行分类 [@jif-oai](https://github.com/jif-oai) 
  - [#47568](https://github.com/openai/codex/pull/47568) 在命令执行分析数据中记录沙盒后端 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#47571](https://github.com/openai/codex/pull/47571) 在远程压缩测试中，等待系统空闲后再注入历史记录 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47572](https://github.com/openai/codex/pull/47572) 在 TUI 中说明 Mermaid 图表改为显示源码的原因 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47582](https://github.com/openai/codex/pull/47582) 为 Guardian 授权审查保留助手上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47584](https://github.com/openai/codex/pull/47584) 在保留的上下文中维持助手流式消息的原有顺序 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47585](https://github.com/openai/codex/pull/47585) 在 Guardian 保留的上下文中包含已送达的助手消息 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47589](https://github.com/openai/codex/pull/47589) 在流式富文本预览中隐藏尚未完整输出的链接地址 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47590](https://github.com/openai/codex/pull/47590) 将数值型自定义推理强度序列化为 JSON 数字 [@dylan-hurd-oai](https://github.com/dylan-hurd-oai) 
  - [#47591](https://github.com/openai/codex/pull/47591) 在异步运行时之外以流式方式计算守护进程可执行文件的哈希值 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47596](https://github.com/openai/codex/pull/47596) 每次请求模型时刷新实时上下文 [@reia-oai](https://github.com/reia-oai) 
  - [#47597](https://github.com/openai/codex/pull/47597) 防止预发布渠道和金丝雀更新安装旧版本 [@imac-oai](https://github.com/imac-oai) 
  - [#47601](https://github.com/openai/codex/pull/47601) 为 exec-server 添加需主动启用的 WebSocket 身份验证 [@euroelessar](https://github.com/euroelessar) 
  - [#47603](https://github.com/openai/codex/pull/47603) 添加释放子进程对象时仅回收子进程的策略 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47604](https://github.com/openai/codex/pull/47604) 为子进程命令添加会话和描述符控制 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47605](https://github.com/openai/codex/pull/47605) 通过共享的子进程启动器启动管道进程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47610](https://github.com/openai/codex/pull/47610) 使用原生 POSIX 进程启动机制运行命令钩子 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47611](https://github.com/openai/codex/pull/47611) 为 Unix shell 快照使用共享进程启动器 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47612](https://github.com/openai/codex/pull/47612) 通过新启动的初始化辅助程序启动 Linux 管道进程 [@freeqaz-openai](https://github.com/freeqaz-openai) 
  - [#47613](https://github.com/openai/codex/pull/47613) 扩大 Linux 进程启动辅助程序的生命周期测试覆盖范围 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47617](https://github.com/openai/codex/pull/47617) 通过进程初始化辅助程序启动 Linux PTY [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47618](https://github.com/openai/codex/pull/47618) 优先提示使用 Shift 加方向键操作排队的消息和问题 [@imac-oai](https://github.com/imac-oai) 
  - [#47619](https://github.com/openai/codex/pull/47619) 为全局操作指标添加有容量上限的缓冲区 [@celia-oai](https://github.com/celia-oai) 
  - [#47620](https://github.com/openai/codex/pull/47620) 添加可跨平台查询项目信任状态的 API [@seanh-oai](https://github.com/seanh-oai) 
  - [#47623](https://github.com/openai/codex/pull/47623) 修复可写根目录嵌套时只读元数据的挂载顺序 [@jif-oai](https://github.com/jif-oai) 
  - [#47624](https://github.com/openai/codex/pull/47624) 在 Guardian 授权上下文中识别 `user_message` 工具 [@ankushg](https://github.com/ankushg) 
  - [#47625](https://github.com/openai/codex/pull/47625) 允许在没有实验性上下文能力时使用历史记录和备注 [@pmccrary-oai](https://github.com/pmccrary-oai) 
  - [#47629](https://github.com/openai/codex/pull/47629) 通过 `AgentControl` 加载 V2 子智能体 [@jif-oai](https://github.com/jif-oai) 
  - [#47630](https://github.com/openai/codex/pull/47630) 将 Guardian 审查绑定到操作的目标环境 [@jif-oai](https://github.com/jif-oai) 
  - [#47633](https://github.com/openai/codex/pull/47633) 通过选定的控制器解析消息板上的智能体 [@jif-oai](https://github.com/jif-oai) 
  - [#47635](https://github.com/openai/codex/pull/47635) 启动时在预连接 WebSocket 的同时发现工具 [@bromano-oai](https://github.com/bromano-oai) 
  - [#47638](https://github.com/openai/codex/pull/47638) 按类型区分 exec-server 准备阶段可重试的错误 [@mtsui-oai](https://github.com/mtsui-oai) 
  - [#47639](https://github.com/openai/codex/pull/47639) 为对话记录添加可配置的选中即复制功能 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47641](https://github.com/openai/codex/pull/47641) 遵循 Retry-After 并保留服务器指定的重试期限 [@anp-oai](https://github.com/anp-oai) 
  - [#47642](https://github.com/openai/codex/pull/47642) 为间接调用的工具描述添加模型专属前缀 [@rhan-oai](https://github.com/rhan-oai) 
  - [#47647](https://github.com/openai/codex/pull/47647) 对 Browser 连接器应用 Guardian 的计算机使用审查 [@johnl-oai](https://github.com/johnl-oai) 
  - [#47648](https://github.com/openai/codex/pull/47648) 支持在 app-server 的执行器连接中使用持有者令牌 [@euroelessar](https://github.com/euroelessar) 
  - [#47649](https://github.com/openai/codex/pull/47649) 支持主动启用 OTLP 日志以记录智能体的最终回复 [@xli-oai](https://github.com/xli-oai) 
  - [#47653](https://github.com/openai/codex/pull/47653) 将继承的运行历史记录附加到诊断报告中 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#47654](https://github.com/openai/codex/pull/47654) 确保 Linux 描述符清理在派生子进程时也能安全执行 [@yuzhu-oai](https://github.com/yuzhu-oai) 
  - [#47655](https://github.com/openai/codex/pull/47655) 将 exec-server 稳定版兼容性测试所用的 Codex 版本升级到 0.156.1 [@imac-oai](https://github.com/imac-oai) 
  - [#47657](https://github.com/openai/codex/pull/47657) 限制默认 Bedrock GovCloud 模型目录的范围 [@jackz100](https://github.com/jackz100) 
  - [#47662](https://github.com/openai/codex/pull/47662) 让扩展程序能够获取工具分派和耗时的观测数据 [@euroelessar](https://github.com/euroelessar) 
  - [#47663](https://github.com/openai/codex/pull/47663) 在可感知路由的传输层中保留托管网络策略 [@jackz100](https://github.com/jackz100) 
  - [#47665](https://github.com/openai/codex/pull/47665) 在完成事件中保留统一执行机制的早期输出 [@sdcoffey](https://github.com/sdcoffey) 
  - [#47670](https://github.com/openai/codex/pull/47670) 支持为智能体消息板工具提供模型专属描述 [@eknight-oai](https://github.com/eknight-oai) 
  - [#47672](https://github.com/openai/codex/pull/47672) 修复 Windows 10 上以不处理重解析点的方式打开目录时出现的问题 [@zm-oai](https://github.com/zm-oai) 
  - [#47673](https://github.com/openai/codex/pull/47673) 改进已注册的 Windows 沙盒的设置错误说明 [@zm-oai](https://github.com/zm-oai) 
  - [#47677](https://github.com/openai/codex/pull/47677) 支持通过模型目录覆盖 MCP 资源工具规范 [@rhan-oai](https://github.com/rhan-oai) 
  - [#47678](https://github.com/openai/codex/pull/47678) 在 Mermaid 流程图中支持带引号的标签和 & 符号 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47679](https://github.com/openai/codex/pull/47679) 为模型请求和响应流添加扩展钩子 [@euroelessar](https://github.com/euroelessar) 
  - [#47680](https://github.com/openai/codex/pull/47680) 添加 exec-server RPC 计时和进程启动跟踪 [@anp-oai](https://github.com/anp-oai) 
  - [#47683](https://github.com/openai/codex/pull/47683) 添加用于发现执行器能力的 V2 基础设施 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#47686](https://github.com/openai/codex/pull/47686) 始终启用线程自有的 Guardian 上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47688](https://github.com/openai/codex/pull/47688) 移除 Guardian 收集授权依据的旧路径 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47689](https://github.com/openai/codex/pull/47689) 无条件采集 Guardian 线程上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47690](https://github.com/openai/codex/pull/47690) 移除 Guardian 上下文采集模式中过时的逻辑分支 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47691](https://github.com/openai/codex/pull/47691) 为待处理的智能体间消息创建持久化运行记录 [@dermanyang-oai](https://github.com/dermanyang-oai) 
  - [#47693](https://github.com/openai/codex/pull/47693) 为 CI 中安装 DotSlash 的 curl 请求配置重试 [@anp-oai](https://github.com/anp-oai) 
  - [#47695](https://github.com/openai/codex/pull/47695) 在预配期间修复被拒绝的 Windows 沙盒凭据 [@zm-oai](https://github.com/zm-oai) 
  - [#47696](https://github.com/openai/codex/pull/47696) 避免事件滞后测试在关闭时超时 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#47698](https://github.com/openai/codex/pull/47698) 允许 WebSocket 测试服务器在等待请求时关闭 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#47701](https://github.com/openai/codex/pull/47701) 允许空闲线程预热和修复 WebSocket 连接 [@vkg-oai](https://github.com/vkg-oai) 
  - [#47703](https://github.com/openai/codex/pull/47703) 对 ChatGPT 后端请求保留账户网络策略 [@jackz100](https://github.com/jackz100) 
  - [#47704](https://github.com/openai/codex/pull/47704) 修复进程启动标志的类型，并隔离项目配置测试 [@seanh-oai](https://github.com/seanh-oai) 
  - [#47709](https://github.com/openai/codex/pull/47709) 恢复时通过缓存的 WebSocket 会话进行预热 [@vkg-oai](https://github.com/vkg-oai) 
  - [#47712](https://github.com/openai/codex/pull/47712) 以原子方式更新统一执行机制的输出缓冲区 [@sdcoffey](https://github.com/sdcoffey) 
  - [#47713](https://github.com/openai/codex/pull/47713) 减少共享配置 crate 之间的依赖耦合 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47714](https://github.com/openai/codex/pull/47714) 在大小受限时更有针对性地保留工具结果的元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#47717](https://github.com/openai/codex/pull/47717) 避免在选择模型时递归分派 TUI 事件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47741](https://github.com/openai/codex/pull/47741) 将工具遥测数据归入发起调用的轮次所对应的产品 SKU [@rennie-openai](https://github.com/rennie-openai) 
  - [#47742](https://github.com/openai/codex/pull/47742) 在历史备注和图像生成扩展程序中遵循网络策略 [@jackz100](https://github.com/jackz100) 
  - [#47745](https://github.com/openai/codex/pull/47745) WebSocket 已就绪时跳过启动预热的准备步骤 [@vkg-oai](https://github.com/vkg-oai) 
  - [#47748](https://github.com/openai/codex/pull/47748) 统一 Cargo 和 Bazel 的 Rust 调试信息默认设置 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47751](https://github.com/openai/codex/pull/47751) 减少 RPC 和 Markdown 渲染中的重复泛型代码 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47755](https://github.com/openai/codex/pull/47755) 集中处理有类型的 app-server 响应解码 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47757](https://github.com/openai/codex/pull/47757) 重构工具遥测中的产品 SKU 匹配逻辑，改用允许列表 [@rennie-openai](https://github.com/rennie-openai) 
  - [#47758](https://github.com/openai/codex/pull/47758) 在待发送消息的容量限额内保留更多工具元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#47773](https://github.com/openai/codex/pull/47773) 在处理异步用户输入时遵循目录中的模式定义 [@rhan-oai](https://github.com/rhan-oai) 
  - [#47797](https://github.com/openai/codex/pull/47797) 支持在执行新程序时关闭附加的描述符，同时保持 PTY 语义不变 [@jif-oai](https://github.com/jif-oai) 
  - [#47799](https://github.com/openai/codex/pull/47799) 默认启用终端输入审批 [@jif-oai](https://github.com/jif-oai) 
  - [#47808](https://github.com/openai/codex/pull/47808) 允许宿主通过 ThreadManager 提供智能体控制器 [@jif-oai](https://github.com/jif-oai) 
  - [#47811](https://github.com/openai/codex/pull/47811) 在 Guardian 授权过程中保留用户明确提出的目标更新 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47813](https://github.com/openai/codex/pull/47813) 修复休眠中断测试中的事件处理和测试夹具生命周期问题 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47814](https://github.com/openai/codex/pull/47814) 修复统一执行机制终止测试中丢失唤醒信号的问题 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47817](https://github.com/openai/codex/pull/47817) 提高线程恢复测试和记忆双写测试的稳定性 [@jif-oai](https://github.com/jif-oai) 
  - [#47819](https://github.com/openai/codex/pull/47819) 授权发生变化时重新进行 Guardian 审查 [@teddywyly-oai](https://github.com/teddywyly-oai) 
  - [#47820](https://github.com/openai/codex/pull/47820) 为宿主提供的智能体控制器添加集成测试 [@jif-oai](https://github.com/jif-oai) 
  - [#47824](https://github.com/openai/codex/pull/47824) 允许在多智能体恢复测试中并发运行 4 个线程 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47828](https://github.com/openai/codex/pull/47828) 在推荐插件测试中等待登录完成 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47830](https://github.com/openai/codex/pull/47830) 将 Guardian 的异步评分绑定到目标环境的权限 [@jif-oai](https://github.com/jif-oai) 
  - [#47832](https://github.com/openai/codex/pull/47832) 提高 Rosetta 测试时序和重试延迟遥测的稳定性 [@jif-oai](https://github.com/jif-oai) 
  - [#47847](https://github.com/openai/codex/pull/47847) 向剪贴板复制内容时保持 TUI 可响应 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47851](https://github.com/openai/codex/pull/47851) 收到重复的心跳指令时保留人工覆盖设置 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47852](https://github.com/openai/codex/pull/47852) 避免系统代理缓存阻塞异步代理解析 [@jif-oai](https://github.com/jif-oai) 
  - [#47856](https://github.com/openai/codex/pull/47856) 在全局缓存锁之外初始化媒体估算值 [@jif-oai](https://github.com/jif-oai) 
  - [#47858](https://github.com/openai/codex/pull/47858) 在缓存锁之外验证已加载的插件 [@jif-oai](https://github.com/jif-oai) 
  - [#47861](https://github.com/openai/codex/pull/47861) 渲染浏览器登录界面时避免嵌套获取读锁 [@jif-oai](https://github.com/jif-oai) 
  - [#47867](https://github.com/openai/codex/pull/47867) 根据执行器上下文显示远程权限路径 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#47870](https://github.com/openai/codex/pull/47870) 支持主动启用 OTLP 日志以记录 Guardian 评估结果 [@jif-oai](https://github.com/jif-oai) 
  - [#47871](https://github.com/openai/codex/pull/47871) 修复 PID 预留测试中的竞态条件，并更新 Guardian 心跳快照 [@jif-oai](https://github.com/jif-oai) 
  - [#47873](https://github.com/openai/codex/pull/47873) 在截断前后测量延迟加载的工具命名空间片段的大小 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#47879](https://github.com/openai/codex/pull/47879) 修复补丁权限检查中对 macOS 系统路径别名的匹配 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47881](https://github.com/openai/codex/pull/47881) 使用 Tokio 时钟为 TUI 粘贴操作计时 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47886](https://github.com/openai/codex/pull/47886) SQLite 日志记录失败时保留诊断日志 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#47887](https://github.com/openai/codex/pull/47887) 向 SQLite 写入诊断日志失败时提醒用户 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#47889](https://github.com/openai/codex/pull/47889) 在上传的诊断数据中包含 TUI 客户端日志 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47891](https://github.com/openai/codex/pull/47891) 为预先注册的 MCP OAuth 客户端提供客户端密钥支持 [@willwang-openai](https://github.com/willwang-openai) 
  - [#47894](https://github.com/openai/codex/pull/47894) 在 TUI 测试后清理临时 Codex 主目录 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47896](https://github.com/openai/codex/pull/47896) 复制对话记录中的选定内容时保留 Markdown 格式 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47898](https://github.com/openai/codex/pull/47898) 在环境网络策略中保留本地绑定的继承关系 [@seanh-oai](https://github.com/seanh-oai) 
  - [#47899](https://github.com/openai/codex/pull/47899) 在 MCP 归因错误中补充原因，以便诊断 [@peilin-openai](https://github.com/peilin-openai) 
  - [#47900](https://github.com/openai/codex/pull/47900) 本地线程默认使用分页历史记录 [@owenlin0](https://github.com/owenlin0) 
  - [#47901](https://github.com/openai/codex/pull/47901) 添加限制遥测数据量的凭据存储辅助函数 [@celia-oai](https://github.com/celia-oai) 
  - [#47902](https://github.com/openai/codex/pull/47902) 避免在合并配置时反复克隆配置表 [@imac-oai](https://github.com/imac-oai) 
  - [#47903](https://github.com/openai/codex/pull/47903) 在合并配置前规范化配置键别名 [@imac-oai](https://github.com/imac-oai) 
  - [#47904](https://github.com/openai/codex/pull/47904) 在配置键别名中支持嵌套的规范路径 [@imac-oai](https://github.com/imac-oai) 
  - [#47908](https://github.com/openai/codex/pull/47908) 将 `tui.whimsy` 设为 `tui.effects.starfield` 的别名 [@imac-oai](https://github.com/imac-oai) 
  - [#47912](https://github.com/openai/codex/pull/47912) 修复线程启动时的证明请求路由 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47913](https://github.com/openai/codex/pull/47913) 添加需主动启用的标志，用于推迟邮箱抢占 [@jif-oai](https://github.com/jif-oai) 
  - [#47915](https://github.com/openai/codex/pull/47915) 复用制品缓存中已验证的 V8 校验和清单 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47918](https://github.com/openai/codex/pull/47918) 将轮次开始时的发起方请求头测试参数化 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47919](https://github.com/openai/codex/pull/47919) 通过环境变量传递较大的 Windows 沙盒启动载荷 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - [#47920](https://github.com/openai/codex/pull/47920) 在 Seatbelt 按基本名称实施全局拒绝规则时允许移动目录 [@chess-oai](https://github.com/chess-oai) 
  - [#47922](https://github.com/openai/codex/pull/47922) 允许 Windows 在配置完全访问权限时通过已注册的 Core 完成预配 [@zm-oai](https://github.com/zm-oai) 
  - [#47924](https://github.com/openai/codex/pull/47924) 明确项目信任状态的查找路径，并推迟解析根目录 [@seanh-oai](https://github.com/seanh-oai) 
  - [#47926](https://github.com/openai/codex/pull/47926) 文件 Blob 上传遇到 HTTP 502 或 504 时重试 [@mtsui-oai](https://github.com/mtsui-oai) 
  - [#47927](https://github.com/openai/codex/pull/47927) 使用 `127.0.0.1` 进行本地登录重定向 [@willwang-openai](https://github.com/willwang-openai) 
  - [#47932](https://github.com/openai/codex/pull/47932) 从随附的目录中移除 GPT-5.4，并保留迁移提示 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47934](https://github.com/openai/codex/pull/47934) 所有来源的会话在模型未变更时均可使用简化的压缩流程 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47935](https://github.com/openai/codex/pull/47935) 允许 MCP 在启动时使用缓存的目录满足就绪条件 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47936](https://github.com/openai/codex/pull/47936) 支持配置 MCP 和代码模式的输入模式容量限额 [@vivi](https://github.com/vivi) 
  - [#47937](https://github.com/openai/codex/pull/47937) 支持直接回复线程设置更新请求 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47939](https://github.com/openai/codex/pull/47939) 将选定插件的标识与插件提供的 MCP 内容分开 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47943](https://github.com/openai/codex/pull/47943) 移除 Windows 上用于审计所有用户均可写入权限的未使用代码 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#47945](https://github.com/openai/codex/pull/47945) 将发起方作为线程初始化分析测试的参数 [@eddie-openai](https://github.com/eddie-openai) 
  - [#47946](https://github.com/openai/codex/pull/47946) 为临时会话添加内存中的智能体消息板 [@jif-oai](https://github.com/jif-oai) 
  - [#47947](https://github.com/openai/codex/pull/47947) 将根授权上下文扩展至 16 条消息 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47951](https://github.com/openai/codex/pull/47951) 在 macOS 和 GNU Linux 上使用预构建的 V8 归档包进行 Bazel 构建 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47952](https://github.com/openai/codex/pull/47952) 清理内存中消息板注册表的过期条目 [@jif-oai](https://github.com/jif-oai) 
  - [#47954](https://github.com/openai/codex/pull/47954) 将全屏模式的启动提示移至对话记录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47956](https://github.com/openai/codex/pull/47956) 在图像编辑请求中支持文件引用 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#47957](https://github.com/openai/codex/pull/47957) 将工具调用观测数据的大小限制在待发送 Responses 消息的容量限额内 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#47962](https://github.com/openai/codex/pull/47962) 为 Cargo 和符合条件的 Bazel rustc 任务请求透明大页 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47964](https://github.com/openai/codex/pull/47964) 为 Amazon Bedrock Runtime 保留 client-agent 请求头 [@celia-oai](https://github.com/celia-oai) 
  - [#47967](https://github.com/openai/codex/pull/47967) 将 Flex 容量不足单独报告为终止性错误 [@sdcoffey](https://github.com/sdcoffey) 
  - [#47968](https://github.com/openai/codex/pull/47968) 屏蔽守护进程套接字时处理 Btrfs 设备不匹配的情况 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47970](https://github.com/openai/codex/pull/47970) 提供正在运行的轮次当前所选的环境信息 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47971](https://github.com/openai/codex/pull/47971) 添加对 Pro Max 套餐的支持，并更新 Pro 套餐的显示名称 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47974](https://github.com/openai/codex/pull/47974) 在各个可写根目录中保留对 Git 目录的保护 [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#47975](https://github.com/openai/codex/pull/47975) 防止在语音恢复期间重新显示过时的语音回答 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47981](https://github.com/openai/codex/pull/47981) 直接根据 MCP 声明的工具标识准备调用 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47984](https://github.com/openai/codex/pull/47984) 添加多智能体启动延迟和失败指标 [@owenlin0](https://github.com/owenlin0) 
  - [#47988](https://github.com/openai/codex/pull/47988) 在等效的绑定之间复用 MCP 处理程序 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47989](https://github.com/openai/codex/pull/47989) 为 exec-server 添加仅在启动时继承 PID 命名空间的功能 [@open-matt](https://github.com/open-matt) 
  - [#48004](https://github.com/openai/codex/pull/48004) 在线程管理器示例中遵循已配置的身份验证设置 [@celia-oai](https://github.com/celia-oai) 
  - [#48015](https://github.com/openai/codex/pull/48015) 在显示应用链接前验证推荐工具的安装 URL [@aionescu-oai](https://github.com/aionescu-oai) 
  - [#48017](https://github.com/openai/codex/pull/48017) 测试代码模式中同一代码单元内的权限授予和严格审查 [@anp-oai](https://github.com/anp-oai) 
  - [#48035](https://github.com/openai/codex/pull/48035) 从发现结果和摘要中移除插件扩展元数据 [@victor-openai](https://github.com/victor-openai) 
  - [#48060](https://github.com/openai/codex/pull/48060) 对多次 Guardian 审查中保留的指令去重 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48069](https://github.com/openai/codex/pull/48069) 在 Guardian 网络审批测试中处理命令提前交还控制权的情况 [@jif-oai](https://github.com/jif-oai) 
  - [#48072](https://github.com/openai/codex/pull/48072) 没有接收方时跳过消息板通知预览 [@jif-oai](https://github.com/jif-oai) 
  - [#48073](https://github.com/openai/codex/pull/48073) 对于仅在运行时授予的权限，跳过标准输入审批 [@jif-oai](https://github.com/jif-oai) 
  - [#48077](https://github.com/openai/codex/pull/48077) 为智能体消息板请求类型添加 Serde 支持 [@jif-oai](https://github.com/jif-oai) 
  - [#48078](https://github.com/openai/codex/pull/48078) 通过未命名文件重放 exec-server 的 shell 快照 [@jif-oai](https://github.com/jif-oai) 
  - [#48098](https://github.com/openai/codex/pull/48098) 为 Guardian 审查保留近期的授权上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48099](https://github.com/openai/codex/pull/48099) 在旧版快照中遵循 shell 环境策略 [@jif-oai](https://github.com/jif-oai) 
  - [#48100](https://github.com/openai/codex/pull/48100) 为远程智能体消息板添加 HTTP 客户端 [@jif-oai](https://github.com/jif-oai) 
  - [#48101](https://github.com/openai/codex/pull/48101) 在 `/ps` 中显示多行命令预览 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48109](https://github.com/openai/codex/pull/48109) 将保留的指令与 Guardian 对话记录比对，去除重复指令 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48110](https://github.com/openai/codex/pull/48110) 对 Guardian 异步上下文中保留的指令去重 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48115](https://github.com/openai/codex/pull/48115) 在本地压缩期间保留用户消息中的文本部分 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48116](https://github.com/openai/codex/pull/48116) 支持使用快捷键将推理强度调至 Max [@etraut-openai](https://github.com/etraut-openai) 
  - [#48118](https://github.com/openai/codex/pull/48118) 为全屏 TUI 添加可配置的右键粘贴功能 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#48119](https://github.com/openai/codex/pull/48119) 防止 Guardian 授权测试中的工作进程在完成时发生竞态 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48121](https://github.com/openai/codex/pull/48121) 在命令中心交接会话期间保持启动草稿可见 [@etraut-openai](https://github.com/etraut-openai) 
  - [#48123](https://github.com/openai/codex/pull/48123) 支持在代码模式下提前交还控制权以提供观测结果 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#48130](https://github.com/openai/codex/pull/48130) 在云配置加载器的生命周期测试中使用请求通知 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#48132](https://github.com/openai/codex/pull/48132) 支持在只读对话中按左方向键打开命令中心 [@etraut-openai](https://github.com/etraut-openai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.158.0) 

<a name="section-94"></a>

###   Codex CLI 0.157.1   

````
$ npm install -g @openai/codex@0.157.1
````

查看详情  

## 维护工作

  - 由于提供的 PR 索引为空，且在 GitHub 上比较标签时返回了 404，因此无法确定本次发布的主要变更。 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.157.0...rust-v0.157.1](https://github.com/openai/codex/compare/rust-v0.157.0...rust-v0.157.1)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.157.1) 

<a name="section-95"></a>

###   macOS 安全更新  26.924   

<a name="section-96"></a>

### 安全修复

  - 26.924.20706 版本修复了 macOS 上的 CVE-2026-100754 漏洞。感谢 Objective-See 基金会的 Patrick Wardle。 

<a name="section-97"></a>

###   Codex CLI 0.157.0   

````
$ npm install -g @openai/codex@0.157.0
````

查看详情  

## 新功能

  - 新增 GPT-6 Sol 和 Luna，支持在 Amazon Bedrock 上使用这两款模型，并为使用旧模型的用户提供迁移提示。（[#47332](https://github.com/openai/codex/pull/47332)、[#47347](https://github.com/openai/codex/pull/47347)） 
  - 默认以全屏模式显示对话记录，支持按住 Shift 并单击以扩展文本选区。（[#47178](https://github.com/openai/codex/pull/47178)、[#47414](https://github.com/openai/codex/pull/47414)） 
  - 符合条件的交互式会话现在会自动启动后台服务器。若服务器设置不兼容，用户可选择恢复方式。（[#47179](https://github.com/openai/codex/pull/47179)、[#47318](https://github.com/openai/codex/pull/47318)） 
  - 新增 `f` 快捷键，可从已在其他应用中打开的对话派生新对话，同时保留草稿和已排队的提示词。（[#47185](https://github.com/openai/codex/pull/47185)） 
  - 远程会话和使用本地后台服务器的会话现在均可使用 `/import`。（[#47317](https://github.com/openai/codex/pull/47317)） 
  - 改进终端渲染，支持 Unicode 项目符号、复选框、对齐的公式和最优化问题的数学记号。（[#47191](https://github.com/openai/codex/pull/47191)、[#47322](https://github.com/openai/codex/pull/47322)） 

## 错误修复

  - 切换线程时，正在进行的语音对话会继续。（[#47381](https://github.com/openai/codex/pull/47381)） 
  - 每轮交互结束时，尚未发送的回答会恢复到编辑器中，正在进行的历史记录搜索也能继续。（[#47422](https://github.com/openai/codex/pull/47422)、[#47423](https://github.com/openai/codex/pull/47423)） 
  - 遵循 tmux 的鼠标设置。在自动屏幕模式下通过 SSH 使用 Terminal.app 时，可再次使用终端原生的回滚功能查看先前的输出。（[#47399](https://github.com/openai/codex/pull/47399)、[#47417](https://github.com/openai/codex/pull/47417)） 
  - 修复了实时连接和独立网页搜索的代理路由问题，搜索重定向现在也会使用配置的代理。（[#47101](https://github.com/openai/codex/pull/47101)、[#47142](https://github.com/openai/codex/pull/47142)、[#47204](https://github.com/openai/codex/pull/47204)） 
  - 文件上传因暂时性故障失败时会重试，上传超时时间延长至 5 分钟。（[#47122](https://github.com/openai/codex/pull/47122)、[#47393](https://github.com/openai/codex/pull/47393)） 
  - 对重定向以及进行中的 HTTP 和 WebSocket 通信持续执行网络限制。策略变更导致访问权限被撤销时，会取消相关请求。（[#47389](https://github.com/openai/codex/pull/47389)、[#47407](https://github.com/openai/codex/pull/47407)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.157.0](https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.157.0)

  - [#47063](https://github.com/openai/codex/pull/47063) 为智能体留言板的顶层帖子添加部分索引 [@jif-oai](https://github.com/jif-oai) 
  - [#47064](https://github.com/openai/codex/pull/47064) 当限额降至 1 时停止重复读取留言板 [@jif-oai](https://github.com/jif-oai) 
  - [#47065](https://github.com/openai/codex/pull/47065) 去除 TUI 对话记录中重复的弃用通知 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47068](https://github.com/openai/codex/pull/47068) 在对话记录视图中高亮显示选中的换行符 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47073](https://github.com/openai/codex/pull/47073) 在 Guardian 上下文预算测试中等待线程进入空闲状态 [@jif-oai](https://github.com/jif-oai) 
  - [#47074](https://github.com/openai/codex/pull/47074) 在每轮交互开始时刷新主机提供的云端技能 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#47075](https://github.com/openai/codex/pull/47075) 在智能体留言板通知中显示注明作者的预览 [@jif-oai](https://github.com/jif-oai) 
  - [#47077](https://github.com/openai/codex/pull/47077) 串行处理环境更新，并在移除待处理附件时取消相关操作 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47079](https://github.com/openai/codex/pull/47079) 屏蔽通过上级目录的绑定挂载暴露的守护进程套接字路径 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#47081](https://github.com/openai/codex/pull/47081) 跨请求和线程历史记录跟踪累计的 MCP 归因信息 [@peilin-openai](https://github.com/peilin-openai) 
  - [#47082](https://github.com/openai/codex/pull/47082) 在 TUI 快捷键浮层中显示语音开关 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47083](https://github.com/openai/codex/pull/47083) 将为各线程补充信息的逻辑提取到专用异步辅助函数中 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47084](https://github.com/openai/codex/pull/47084) 避免为 SQLx 宏构建宿主机 SQLite 驱动程序 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47085](https://github.com/openai/codex/pull/47085) 更新模型目录中的描述和 GPT-5.6-Sol 的优先级 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47086](https://github.com/openai/codex/pull/47086) 在分析数据中以统一的小数位数显示额度用量 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47088](https://github.com/openai/codex/pull/47088) 禁用依赖项中未使用的默认功能 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47089](https://github.com/openai/codex/pull/47089) 通过载荷统一处理 JSON-RPC 响应的序列化 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#47094](https://github.com/openai/codex/pull/47094) 将 Unix 本地 MCP 服务器可用的描述符限制为标准输入输出描述符 [@yuzhu-oai](https://github.com/yuzhu-oai) 
  - [#47095](https://github.com/openai/codex/pull/47095) 移除 `rust-release-prepare` 工作流 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47096](https://github.com/openai/codex/pull/47096) 让 TUI 提示始终紧贴编辑器上方 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47100](https://github.com/openai/codex/pull/47100) 在有长度限制的 TUI 任务响应中保留助手的回答 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47101](https://github.com/openai/codex/pull/47101) 实时 WebSocket 连接使用配置的代理 [@celia-oai](https://github.com/celia-oai) 
  - [#47106](https://github.com/openai/codex/pull/47106) 在技能调用让出执行权时保留发起该调用的交互轮次的元数据 [@eddie-openai](https://github.com/eddie-openai) 
  - [#47108](https://github.com/openai/codex/pull/47108) 为文件系统辅助程序保留必需的 Windows 运行时变量 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#47112](https://github.com/openai/codex/pull/47112) 将对话已在其他应用中打开时显示的重试提示改为小写 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47113](https://github.com/openai/codex/pull/47113) 在 rollout 记录和 SQLite 中保存线程创建者的身份 [@nornagon-openai](https://github.com/nornagon-openai) 
  - [#47114](https://github.com/openai/codex/pull/47114) 保留线程条目在生命周期各阶段的时间戳，并提供访问接口 [@chiam-oai](https://github.com/chiam-oai) 
  - [#47116](https://github.com/openai/codex/pull/47116) 在远程插件请求中使用配置的产品 SKU [@jessedu-oai](https://github.com/jessedu-oai) 
  - [#47118](https://github.com/openai/codex/pull/47118) 支持为代码模式的工具消息覆盖模型目录设置 [@rhan-oai](https://github.com/rhan-oai) 
  - [#47121](https://github.com/openai/codex/pull/47121) 上传附件时传入线程 ID [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#47122](https://github.com/openai/codex/pull/47122) 将 OpenAI 文件 Blob 的上传超时时间从 60 秒延长至 5 分钟 [@wilkes-oai](https://github.com/wilkes-oai) 
  - [#47125](https://github.com/openai/codex/pull/47125) 为 Guardian 审查添加额外的策略配置 [@won-openai](https://github.com/won-openai) 
  - [#47129](https://github.com/openai/codex/pull/47129) 在扩展工具环境中保留来自其他环境的工作目录 [@anp-oai](https://github.com/anp-oai) 
  - [#47130](https://github.com/openai/codex/pull/47130) 移除 `ultrafast` 服务层级对 `gpt-5.6-sol` 的支持 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47132](https://github.com/openai/codex/pull/47132) 网络代理支持调用方提供的中间人（MITM）CA 证书 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#47137](https://github.com/openai/codex/pull/47137) 防止在对话记录中横向选择文本时触发自动滚动 [@imac-oai](https://github.com/imac-oai) 
  - [#47142](https://github.com/openai/codex/pull/47142) 独立网页搜索遵循系统代理设置 [@celia-oai](https://github.com/celia-oai) 
  - [#47143](https://github.com/openai/codex/pull/47143) 将 exec-server CLI 的启动逻辑提取到专用模块中 [@anp-oai](https://github.com/anp-oai) 
  - [#47149](https://github.com/openai/codex/pull/47149) 更新代码模式目录快照的哈希值 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47155](https://github.com/openai/codex/pull/47155) 恢复线程后忽略已过时的线程关闭通知 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47158](https://github.com/openai/codex/pull/47158) 加强网关 OAuth 凭据的持久化存储和错误信息脱敏处理 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#47159](https://github.com/openai/codex/pull/47159) 在 MCP 服务器状态中显示 HTTP 源 [@frantic-openai](https://github.com/frantic-openai) 
  - [#47162](https://github.com/openai/codex/pull/47162) 对 Guardian v2 分类器请求应用工作空间路由 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47170](https://github.com/openai/codex/pull/47170) 新增供用户主动登录网关的控件，并显示身份验证状态 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#47174](https://github.com/openai/codex/pull/47174) 在待处理工具调用积压时保留空单元格的元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#47178](https://github.com/openai/codex/pull/47178) 默认以全屏模式显示对话记录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47179](https://github.com/openai/codex/pull/47179) 默认自动启动守护进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47185](https://github.com/openai/codex/pull/47185) 支持在 TUI 中从被其他应用锁定的对话派生新对话 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47191](https://github.com/openai/codex/pull/47191) 在 TUI 中渲染数学内容时支持对齐的公式和最优化问题的数学记号 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47199](https://github.com/openai/codex/pull/47199) 将线程准备与执行记录的持久化分开处理 [@dermanyang-oai](https://github.com/dermanyang-oai) 
  - [#47204](https://github.com/openai/codex/pull/47204) 为独立网页搜索中的重定向解析代理路由 [@celia-oai](https://github.com/celia-oai) 
  - [#47207](https://github.com/openai/codex/pull/47207) 在 app-server 中支持主动发起网关 OAuth 登录 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#47212](https://github.com/openai/codex/pull/47212) 在不同传输工作进程之间保留 MCP 请求的跟踪上下文 [@bromano-oai](https://github.com/bromano-oai) 
  - [#47235](https://github.com/openai/codex/pull/47235) 通过 `SpawnRequest` 处理多智能体创建请求 [@jif-oai](https://github.com/jif-oai) 
  - [#47236](https://github.com/openai/codex/pull/47236) 智能体留言板不再向发帖人发送其帖子的通知 [@jif-oai](https://github.com/jif-oai) 
  - [#47240](https://github.com/openai/codex/pull/47240) 防止移除 V2 智能体时与排队消息的处理发生竞态 [@jif-oai](https://github.com/jif-oai) 
  - [#47244](https://github.com/openai/codex/pull/47244) 在 `LocalAgentControl` 中统一处理智能体恢复操作 [@jif-oai](https://github.com/jif-oai) 
  - [#47248](https://github.com/openai/codex/pull/47248) 读取 MCP 资源时显式指定目标应用和账户 [@victor-openai](https://github.com/victor-openai) 
  - [#47249](https://github.com/openai/codex/pull/47249) 从远程压缩 v2 保留的历史记录中剔除下级频道的帖子 [@jif-oai](https://github.com/jif-oai) 
  - [#47252](https://github.com/openai/codex/pull/47252) 让 `close_agent` 返回智能体快照 [@jif-oai](https://github.com/jif-oai) 
  - [#47257](https://github.com/openai/codex/pull/47257) 发帖时保留用户对留言板频道的显式退订设置 [@jif-oai](https://github.com/jif-oai) 
  - [#47258](https://github.com/openai/codex/pull/47258) 测试移除子智能体后能否正确报告创建设置 [@jif-oai](https://github.com/jif-oai) 
  - [#47259](https://github.com/openai/codex/pull/47259) 当发帖操作创建留言板频道时，让发帖人自动订阅该频道 [@jif-oai](https://github.com/jif-oai) 
  - [#47263](https://github.com/openai/codex/pull/47263) 在 app-server 摘要中列出托管的插件扩展 [@victor-openai](https://github.com/victor-openai) 
  - [#47267](https://github.com/openai/codex/pull/47267) 通过本地状态订阅流式传送智能体快照 [@jif-oai](https://github.com/jif-oai) 
  - [#47271](https://github.com/openai/codex/pull/47271) 为 `AgentControl` 提供基于 `LocalAgentControl` 的实现 [@jif-oai](https://github.com/jif-oai) 
  - [#47272](https://github.com/openai/codex/pull/47272) 允许 Guardian 在压缩哈希值不一致时进行同步审查 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47275](https://github.com/openai/codex/pull/47275) 默认启用 Guardian 线程上下文 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47281](https://github.com/openai/codex/pull/47281) 添加回归测试，验证留言板退订设置能够持久保存 [@jif-oai](https://github.com/jif-oai) 
  - [#47287](https://github.com/openai/codex/pull/47287) 更新 Guardian 附加策略快照，以反映保留的指令 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#47292](https://github.com/openai/codex/pull/47292) 在 `AgentControl` 实现中整合智能体操作 [@jif-oai](https://github.com/jif-oai) 
  - [#47301](https://github.com/openai/codex/pull/47301) 将本地智能体的运行时状态与控制器句柄分离 [@jif-oai](https://github.com/jif-oai) 
  - [#47302](https://github.com/openai/codex/pull/47302) 为 Guardian 审查线程使用精简的显示元数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47303](https://github.com/openai/codex/pull/47303) 清理 SQLite 中旧版 Guardian 线程的元数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47317](https://github.com/openai/codex/pull/47317) 在远程会话和本地守护进程会话中启用 `/import` [@etraut-openai](https://github.com/etraut-openai) 
  - [#47318](https://github.com/openai/codex/pull/47318) 后台服务器不兼容时提供明确的恢复选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47319](https://github.com/openai/codex/pull/47319) 使智能体状态符号与所选行的样式一致 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47320](https://github.com/openai/codex/pull/47320) 修复在只读智能体会话中按 Escape 键导航的问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47321](https://github.com/openai/codex/pull/47321) 让更多 TUI 时间戳遵循系统时钟格式偏好 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47322](https://github.com/openai/codex/pull/47322) 在 TUI 中使用 Unicode 项目符号和复选框渲染 Markdown 列表 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47323](https://github.com/openai/codex/pull/47323) 在压缩检查点保存恢复所需的元数据 [@owenlin0](https://github.com/owenlin0) 
  - [#47325](https://github.com/openai/codex/pull/47325) 确保报告原因标签符合 Sentry 的限制 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#47326](https://github.com/openai/codex/pull/47326) 将 MCP OAuth 授权端点限制为 HTTP(S) [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#47327](https://github.com/openai/codex/pull/47327) 图像生成失败时保留请求 ID [@chrisdong-oai](https://github.com/chrisdong-oai) 
  - [#47329](https://github.com/openai/codex/pull/47329) 统一 TUI 菜单描述的措辞和标点 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47330](https://github.com/openai/codex/pull/47330) 在 `codex doctor` 的输出中标明发生故障的 SQLite 数据库 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#47331](https://github.com/openai/codex/pull/47331) 去除对话记录编辑器上方多余的空白 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47332](https://github.com/openai/codex/pull/47332) 将 GPT-6 Sol 和 Luna 添加到模型目录 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47338](https://github.com/openai/codex/pull/47338) 将活动查看提示移至键盘快捷键帮助中 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47340](https://github.com/openai/codex/pull/47340) 支持在满足条件时中断当前轮次，同时保留待处理的输入 [@pmccrary-oai](https://github.com/pmccrary-oai) 
  - [#47342](https://github.com/openai/codex/pull/47342) 对于临时派生的对话，跳过已保存标题的查询 [@keyz](https://github.com/keyz) 
  - [#47347](https://github.com/openai/codex/pull/47347) 将 GPT-6 Sol 和 Luna 添加到 Amazon Bedrock 模型目录 [@celia-oai](https://github.com/celia-oai) 
  - [#47348](https://github.com/openai/codex/pull/47348) 并行保存子智能体的创建记录，并清理已取消的子智能体 [@owenlin0](https://github.com/owenlin0) 
  - [#47349](https://github.com/openai/codex/pull/47349) 将插件推荐移入开发者上下文 [@adaley-openai](https://github.com/adaley-openai) 
  - [#47350](https://github.com/openai/codex/pull/47350) 在不同交互轮次间复用云端技能目录，直到目录失效 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#47353](https://github.com/openai/codex/pull/47353) 保留 `invalid_prompt` 这一独立的错误类别 [@rennie-openai](https://github.com/rennie-openai) 
  - [#47355](https://github.com/openai/codex/pull/47355) 在对话记录末尾的回顾摘要后预留空白 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47358](https://github.com/openai/codex/pull/47358) 在 `codex doctor` 中按检查状态为路径和 URL 着色 [@dkovalenko-oai](https://github.com/dkovalenko-oai) 
  - [#47360](https://github.com/openai/codex/pull/47360) 确保终端宽度变化时，用户提示词中 URL 的链接目标保持不变 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47361](https://github.com/openai/codex/pull/47361) 将 Windows 沙盒对象的默认访问范围限制在当前登录会话内 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#47362](https://github.com/openai/codex/pull/47362) 对经各种客户端传输方式发往 exec-server 的请求施加限制 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#47365](https://github.com/openai/codex/pull/47365) 从最近一次压缩的边界恢复模型上下文 [@owenlin0](https://github.com/owenlin0) 
  - [#47369](https://github.com/openai/codex/pull/47369) 恢复 V2 根智能体时并行读取智能体元数据 [@vkg-oai](https://github.com/vkg-oai) 
  - [#47375](https://github.com/openai/codex/pull/47375) 添加偏好设置，供用户主动启用本地 MXC 沙盒 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#47377](https://github.com/openai/codex/pull/47377) 允许用户主动启用实时 V3 委派的推理状态显示 [@guinness-oai](https://github.com/guinness-oai) 
  - [#47380](https://github.com/openai/codex/pull/47380) 通过应用处理 TUI 语音控制操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47381](https://github.com/openai/codex/pull/47381) 在 TUI 中切换线程时让正在进行的语音对话继续 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47382](https://github.com/openai/codex/pull/47382) 在智能体概览中显示语音标记 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47384](https://github.com/openai/codex/pull/47384) 在对话记录底部清除选区后恢复编辑器提示 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47389](https://github.com/openai/codex/pull/47389) 在 HTTP 和 WebSocket 请求的整个过程中执行网络策略 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47393](https://github.com/openai/codex/pull/47393) 在 OpenAI 文件 Blob 上传因暂时性故障失败时重试 [@mtsui-oai](https://github.com/mtsui-oai) 
  - [#47397](https://github.com/openai/codex/pull/47397) 更新随软件提供的模型元数据和指令 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#47399](https://github.com/openai/codex/pull/47399) 在全屏模式和浮层中遵循 tmux 的鼠标设置 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47407](https://github.com/openai/codex/pull/47407) 对 app-server 的各类请求执行应用网络策略 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47408](https://github.com/openai/codex/pull/47408) 对 AWS 身份验证和遥测执行应用网络策略 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47410](https://github.com/openai/codex/pull/47410) 在远程控制中遵循网络策略，并恢复远程执行 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47411](https://github.com/openai/codex/pull/47411) 在嵌入式 Codex 启动的整个过程中应用共享网络策略 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#47413](https://github.com/openai/codex/pull/47413) 按后端分别缓存已解密的网关 OAuth 密钥 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#47414](https://github.com/openai/codex/pull/47414) 支持按住 Shift 并单击以扩展对话记录中的选区 [@etraut-openai](https://github.com/etraut-openai) 
  - [#47417](https://github.com/openai/codex/pull/47417) 在自动模式下通过 SSH 使用 Terminal.app 时，使用终端原生的回滚功能查看先前的输出 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#47422](https://github.com/openai/codex/pull/47422) 在 TUI 中每轮交互结束时恢复尚未发送的回答草稿 [@imac-oai](https://github.com/imac-oai) 
  - [#47423](https://github.com/openai/codex/pull/47423) 在后台恢复草稿时保留正在进行的历史记录搜索 [@imac-oai](https://github.com/imac-oai) 
  - [#47424](https://github.com/openai/codex/pull/47424) 在每轮交互结束时清除待处理的异步问题通知 [@imac-oai](https://github.com/imac-oai) 
  - [#47428](https://github.com/openai/codex/pull/47428) 在交互轮次交替时应用继承的环境设置 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47435](https://github.com/openai/codex/pull/47435) 允许在当前轮次进行期间更改所选环境 [@sayan-oai](https://github.com/sayan-oai) 
  - [#47437](https://github.com/openai/codex/pull/47437) 提高重试时序和 WebSocket 测试的稳定性 [@anp-oai](https://github.com/anp-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.157.0) 

<a name="section-98"></a>

###   ChatGPT iOS 版  1.2026.258   

### 新功能

  - 重新设计了主屏幕。 
  - iPad 新增分栏视图，横屏时可并排查看任务列表和当前打开的任务。 
  - 现在可以查看嵌套 Git 代码仓库中的更改。 

### 改进与问题修复

  - 旁聊现在会保留原聊天中的附件、选中的文本和审查评论。 
  - 修复了开始处理队列中的下一条提示词时，回复显示为空白或内容不完整的问题。 
  - 新任务会沿用您选定的计算机，也能更准确地识别项目的检出目录和工作树。 
  - 文件链接更加可靠，打开文件和新任务时，加载状态也更清晰。 
  - 任务历史记录加载失败时，错误提示会更清楚地说明原因，并给出下一步可尝试的操作。 
  - 使用相机拍照或从照片图库中选取照片时，添加照片的动画更加流畅。 
  - 修复了设备时间不准确导致的配对失败问题，以及 Mac 和 Linux 上的 SSH 连接问题。 

<a name="section-99"></a>

###   Codex CLI 0.156.1   

````
$ npm install -g @openai/codex@0.156.1
````

查看详情  

## 新功能

  - 现在可以在模型选择器中选择 GPT-6 Sol 或 GPT-6 Luna。达到速率限制时，系统现在会提示您切换模型，并推荐 GPT-6 Luna。（[#47405](https://github.com/openai/codex/pull/47405)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.156.1](https://github.com/openai/codex/compare/rust-v0.156.0...rust-v0.156.1)

  - [#47405](https://github.com/openai/codex/pull/47405) [0.156.0 热修复] 将 GPT-6 Sol 和 Luna 添加到模型目录中 ([#47332](https://github.com/openai/codex/pull/47332)) [@imac-oai](https://github.com/imac-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.156.1) 

<a name="section-100"></a>

###   Codex App  26.917   

### 新功能

  - 新增通知音效设置，适用于任务完成、权限请求和提问。您可以选择默认、经典或无。在 macOS 上，您还可以选择系统音效或导入音频文件。 

### 性能改进与问题修复

  - 新增登录恢复对话框。当会话错误导致应用无法启动时，您可以通过该对话框恢复登录。 
  - 工作树设置完成后，重命名对话框现在会保留聊天标题。 

<a name="section-101"></a>

###   GPT-6 Sol 和 Luna 在 Codex 和 ChatGPT 工作中陆续上线   

GPT-6 Sol 和 GPT-6 Luna 正在 Codex 和 ChatGPT 工作中陆续上线，Token 单价均低于上一代 GPT-5.6 模型。对于复杂的编程任务和智能体工作流，请使用 Sol。需要批量处理目标明确的任务时，请使用 Luna。

这两款模型正陆续向 Plus、Pro、Business、Enterprise 和 Edu 用户开放。免费版和 Go 用户可以在桌面应用中使用 Luna。模型是否可用取决于推出进度和工作空间设置。Enterprise 管理员必须启用新模型，其工作空间的用户才能使用。在 ChatGPT 中，您可以在“工作”模式和 Codex 中使用这两款模型，但“聊天”模式不支持这两款模型。

模型可用后，您可以在模型选择器中选择所需模型。在 CLI 中，您可以使用 `/model` 选择模型，也可以使用 `codex --model gpt-6-sol` 或 `codex --model gpt-6-luna` 启动任务。

有关模型选择和迁移的指南，请参阅[模型](models.md)。有关额度费率和用量的信息，请参阅[定价](pricing.md)。要了解管理员如何控制模型访问权限，请参阅[工作空间中的模型可用性](enterprise/workspace-model-availability.md#gpt-6-sol-and-luna-in-enterprise)。

<a name="section-102"></a>

###   Codex CLI 0.156.0   

````
$ npm install -g @openai/codex@0.156.0
````

查看详情  

## 新功能

  - 使用 `/tui` 可选择在下次启动时进入全屏界面，支持搜索对话记录、用鼠标选择文本以及右键复制。（[#46732](https://github.com/openai/codex/pull/46732)、[#46734](https://github.com/openai/codex/pull/46734)、[#46883](https://github.com/openai/codex/pull/46883)、[#46895](https://github.com/openai/codex/pull/46895)） 
  - 语音对话现已默认启用。可按 F8 开启或关闭语音对话，使用 `/voice settings` 选择声音。Linux 和 Windows 版本均内置音频运行时。（[#44921](https://github.com/openai/codex/pull/44921)、[#46071](https://github.com/openai/codex/pull/46071)、[#44622](https://github.com/openai/codex/pull/44622)、[#44714](https://github.com/openai/codex/pull/44714)、[#44922](https://github.com/openai/codex/pull/44922)） 
  - 在 `/usage` 分析面板中查看账号用量、Token 总数以及插件和技能的使用情况。（[#45764](https://github.com/openai/codex/pull/45764)、[#45769](https://github.com/openai/codex/pull/45769)） 
  - 在智能体指挥中心按状态筛选任务并创建工作树会话。工作树支持现已默认启用。（[#46839](https://github.com/openai/codex/pull/46839)、[#45276](https://github.com/openai/codex/pull/45276)、[#44870](https://github.com/openai/codex/pull/44870)） 
  - 使用六款新主题自定义终端外观，并直接在回复中查看受支持的 Mermaid 图表和独立成行的公式。（[#46504](https://github.com/openai/codex/pull/46504)、[#46054](https://github.com/openai/codex/pull/46054)、[#45612](https://github.com/openai/codex/pull/45612)） 
  - 通过 `/daemon` 更新本地后台服务器，或使用 `--no-daemon` 绕过该服务器。（[#45854](https://github.com/openai/codex/pull/45854)、[#46088](https://github.com/openai/codex/pull/46088)） 

## 错误修复

  - 当轮次失败、中断或收到子智能体完成事件时，保留已流式输出的回答和计划。（[#45549](https://github.com/openai/codex/pull/45549)、[#46867](https://github.com/openai/codex/pull/46867)） 
  - 修复 tmux 和 SSH 会话中的剪贴板转发问题，并在终端以逐键输入的形式发送粘贴文本时保留制表符缩进。（[#45457](https://github.com/openai/codex/pull/45457)、[#45454](https://github.com/openai/codex/pull/45454)） 
  - 恢复会话时还原规划模式，编辑先前的提示词时保留原线程的标识和设置。（[#45519](https://github.com/openai/codex/pull/45519)、[#45845](https://github.com/openai/codex/pull/45845)） 
  - 修复通过系统代理登录的问题，并在 OAuth 元数据发现返回 503 错误时刷新 MCP 凭据。（[#46562](https://github.com/openai/codex/pull/46562)、[#44636](https://github.com/openai/codex/pull/44636)） 
  - 防止播放暂停或短时间内收到大量音频时丢失语音。（[#46880](https://github.com/openai/codex/pull/46880)） 
  - 修复沙盒隔离漏洞，涉及 Windows 入站连接、Linux/macOS 特权套接字以及通过 macOS 只读文件句柄写入数据。（[#44639](https://github.com/openai/codex/pull/44639)、[#45984](https://github.com/openai/codex/pull/45984)、[#46500](https://github.com/openai/codex/pull/46500)） 

## 文档

  - 明确说明已弃用的 `friendly` 和 `pragmatic` 个性设置不再决定回复风格。（[#45809](https://github.com/openai/codex/pull/45809)） 
  - 说明在网络代理的允许和拒绝模式中，`?` 如何匹配单个字符。（[#46027](https://github.com/openai/codex/pull/46027)） 

## 维护

  - 更新随包提供的 TLS 依赖项，其中 Linux musl 构建使用 OpenSSL 3.6.4。（[#45149](https://github.com/openai/codex/pull/45149)、[#45489](https://github.com/openai/codex/pull/45489)） 

## 变更日志

完整变更日志：[https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.156.0](https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.156.0)

  - [#44606](https://github.com/openai/codex/pull/44606) 保留完整的诊断附件，并报告未完成的上传 [@chess-oai](https://github.com/chess-oai) 
  - [#44611](https://github.com/openai/codex/pull/44611) 在轮次开始事件中保留根轮次的归属信息 [@owenlin0](https://github.com/owenlin0) 
  - [#44613](https://github.com/openai/codex/pull/44613) 为本地 Codex 桌面端会话启用用户验证 [@riley-oai](https://github.com/riley-oai) 
  - [#44615](https://github.com/openai/codex/pull/44615) 在 `codex doctor` 中将非交互式哑终端作为警告处理 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44616](https://github.com/openai/codex/pull/44616) 简化企业 OAuth 登录辅助函数，并扩充回调测试 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#44617](https://github.com/openai/codex/pull/44617) 对于未经评分的权限扩大操作，使 Guardian 缓存的审批结果失效 [@jif-oai](https://github.com/jif-oai) 
  - [#44619](https://github.com/openai/codex/pull/44619) 允许垃圾回收器回收已丢弃的代码模式工具响应 [@jif-oai](https://github.com/jif-oai) 
  - [#44620](https://github.com/openai/codex/pull/44620) 在 MXC 中支持临时和最小范围的文件系统授权 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#44622](https://github.com/openai/codex/pull/44622) 添加 `/voice settings`，用于为后续对话选择声音 [@bc-openai](https://github.com/bc-openai) 
  - [#44626](https://github.com/openai/codex/pull/44626) 为 MXC 启动请求添加有界的环境信息传输机制 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#44628](https://github.com/openai/codex/pull/44628) 在 Responses 的轮次元数据中提供会话分析状态 [@marksteinbrick-oai](https://github.com/marksteinbrick-oai) 
  - [#44629](https://github.com/openai/codex/pull/44629) 在 MCP OAuth 登录流程中支持手动输入回调信息 [@willwang-openai](https://github.com/willwang-openai) 
  - [#44631](https://github.com/openai/codex/pull/44631) 重新打开智能体指挥中心时，将焦点移至任务列表 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44636](https://github.com/openai/codex/pull/44636) OAuth 元数据发现收到 503 响应时，通过 OIDC 恢复发现流程 [@malsamiri-oai](https://github.com/malsamiri-oai) 
  - [#44639](https://github.com/openai/codex/pull/44639) 阻止非回环入站流量进入 Windows 离线沙盒 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#44646](https://github.com/openai/codex/pull/44646) 使用共享客户端时也遵循各线程停用分析的设置 [@priyanshusingh-de](https://github.com/priyanshusingh-de) 
  - [#44650](https://github.com/openai/codex/pull/44650) 强制执行托管配置指定的模型提供方选择和定义 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#44651](https://github.com/openai/codex/pull/44651) 让指挥中心持续显示错误，并保留草稿 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44654](https://github.com/openai/codex/pull/44654) 在 Codex Doctor 中保留有关缺失环境变量的诊断信息 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44655](https://github.com/openai/codex/pull/44655) 让各项运行时能力均遵循线程级插件排除设置 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#44656](https://github.com/openai/codex/pull/44656) 将轮次指标归入该轮次实际使用的模型 [@eternal-openai](https://github.com/eternal-openai) 
  - [#44658](https://github.com/openai/codex/pull/44658) 辅助进程退出后，保持 Windows 沙盒的专用桌面运行 [@chess-oai](https://github.com/chess-oai) 
  - [#44659](https://github.com/openai/codex/pull/44659) 在委派给智能体的工作中保留轮次触发来源 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai) 
  - [#44661](https://github.com/openai/codex/pull/44661) 跟踪工具调用的接收、结果就绪和代码模式分派 [@anp-oai](https://github.com/anp-oai) 
  - [#44666](https://github.com/openai/codex/pull/44666) 让 TUI 遵循系统的减少动态效果偏好 [@imac-oai](https://github.com/imac-oai) 
  - [#44669](https://github.com/openai/codex/pull/44669) 使用明确的路径上下文解析文件系统访问拒绝规则 [@seanh-oai](https://github.com/seanh-oai) 
  - [#44670](https://github.com/openai/codex/pull/44670) 将登录设置的重定向限制在已知的平台来源内 [@hintz-openai](https://github.com/hintz-openai) 
  - [#44671](https://github.com/openai/codex/pull/44671) 在静音或音频积压期间保持语音会话运行 [@bc-openai](https://github.com/bc-openai) 
  - [#44675](https://github.com/openai/codex/pull/44675) 在模型请求的边界处刷新全局指令 [@vkg-oai](https://github.com/vkg-oai) 
  - [#44676](https://github.com/openai/codex/pull/44676) 使用明确的执行主机路径上下文解析权限配置文件 [@seanh-oai](https://github.com/seanh-oai) 
  - [#44691](https://github.com/openai/codex/pull/44691) 对被忽略的配置项发出警告 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#44693](https://github.com/openai/codex/pull/44693) 让所选配置文件的设置优先于新线程的托管默认设置 [@alexr-oai](https://github.com/alexr-oai) 
  - [#44694](https://github.com/openai/codex/pull/44694) 在发布产物中包含 Windows 沙盒服务 [@johnl-oai](https://github.com/johnl-oai) 
  - [#44701](https://github.com/openai/codex/pull/44701) 添加线程级指令提供方 [@vkg-oai](https://github.com/vkg-oai) 
  - [#44711](https://github.com/openai/codex/pull/44711) 取消或删除会话后返回指挥中心 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44714](https://github.com/openai/codex/pull/44714) 为 Linux 版本内置语音运行时，并提高音频可靠性 [@bc-openai](https://github.com/bc-openai) 
  - [#44732](https://github.com/openai/codex/pull/44732) 明确文件夹信任提示，并支持受限界面组件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44742](https://github.com/openai/codex/pull/44742) 新建会话或切换线程时保留编辑器中已复制的文本 [@bc-openai](https://github.com/bc-openai) 
  - [#44744](https://github.com/openai/codex/pull/44744) 让归档确认界面的数字快捷键立即生效 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44746](https://github.com/openai/codex/pull/44746) 解析启动目标后检查文件夹信任状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44747](https://github.com/openai/codex/pull/44747) 更新 `quinn-proto`，并允许使用已锁定版本的 H3 Git 源 [@richardopenai](https://github.com/richardopenai) 
  - [#44749](https://github.com/openai/codex/pull/44749) 回放 TUI 历史记录时保留语音字幕的顺序 [@bc-openai](https://github.com/bc-openai) 
  - [#44752](https://github.com/openai/codex/pull/44752) 在智能体概览的任务详情中渲染 Markdown [@etraut-openai](https://github.com/etraut-openai) 
  - [#44755](https://github.com/openai/codex/pull/44755) 创建或恢复 TUI 任务前，检查用户是否已同意访问文件夹 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44814](https://github.com/openai/codex/pull/44814) 测试禁用托管统一执行功能时运行已获批准的命令 [@jif-oai](https://github.com/jif-oai) 
  - [#44826](https://github.com/openai/codex/pull/44826) 在状态响应中提供 MCP 服务器声明的能力 [@gpeal](https://github.com/gpeal) 
  - [#44832](https://github.com/openai/codex/pull/44832) 添加受信任的企业 MCP 身份验证配置 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#44857](https://github.com/openai/codex/pull/44857) 在整个 TUI 中按主题统一线程配色 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44862](https://github.com/openai/codex/pull/44862) 让临时派生线程保留父线程的缓存亲和性 [@jif-oai](https://github.com/jif-oai) 
  - [#44865](https://github.com/openai/codex/pull/44865) 将代码模式回调委托的作用域限定为单次执行 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#44866](https://github.com/openai/codex/pull/44866) 为已让出执行权的代码模式工具调用保留其原始上下文 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#44867](https://github.com/openai/codex/pull/44867) 为代码模式通知保留其来源对应的预算 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#44870](https://github.com/openai/codex/pull/44870) 默认启用工作树，并明确本地守护进程的错误提示 [@bc-openai](https://github.com/bc-openai) 
  - [#44872](https://github.com/openai/codex/pull/44872) 在 Windows MXC 沙盒中支持托管网络策略 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#44877](https://github.com/openai/codex/pull/44877) 注册用户验证时返回公钥元数据 [@riley-oai](https://github.com/riley-oai) 
  - [#44879](https://github.com/openai/codex/pull/44879) 让 Astra 编辑器中的星星淡出，并使光标重绘更稳定 [@imac-oai](https://github.com/imac-oai) 
  - [#44883](https://github.com/openai/codex/pull/44883) 如果起始模型不受支持，拒绝有关 Token 预算的历史备注 [@jif-oai](https://github.com/jif-oai) 
  - [#44893](https://github.com/openai/codex/pull/44893) 在模型发现结果中提供可用的访问计划 [@faizan-oai](https://github.com/faizan-oai) 
  - [#44903](https://github.com/openai/codex/pull/44903) 接入 Windows 原生 MXC 辅助程序入口 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#44905](https://github.com/openai/codex/pull/44905) 在 App Server API 中提供已禁用插件的设置 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#44915](https://github.com/openai/codex/pull/44915) 移除已弃用的 `thread/rollback` API [@owenlin0](https://github.com/owenlin0) 
  - [#44921](https://github.com/openai/codex/pull/44921) 默认启用 TUI 语音对话 [@bc-openai](https://github.com/bc-openai) 
  - [#44922](https://github.com/openai/codex/pull/44922) 在 Windows 发行版中内置原生语音运行时 [@bc-openai](https://github.com/bc-openai) 
  - [#44924](https://github.com/openai/codex/pull/44924) 重新启动语音输出时刷新扬声器格式 [@bc-openai](https://github.com/bc-openai) 
  - [#44925](https://github.com/openai/codex/pull/44925) 在安静的轮次中，允许先于字幕接收语音回复音频 [@bc-openai](https://github.com/bc-openai) 
  - [#44928](https://github.com/openai/codex/pull/44928) 收到低音量采样时保留语音电平表的历史记录 [@bc-openai](https://github.com/bc-openai) 
  - [#44930](https://github.com/openai/codex/pull/44930) 在随包提供的 GPT-5.4 和 GPT-5.5 中嵌入友好风格指令 [@rhan-oai](https://github.com/rhan-oai) 
  - [#44931](https://github.com/openai/codex/pull/44931) 停止在托管代理环境中设置 `YARN_NO_PROXY` [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#44932](https://github.com/openai/codex/pull/44932) 统一上下文快照，并按窗口对请求分组 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#44933](https://github.com/openai/codex/pull/44933) 从 TUI 中移除 Windows 上针对所有用户均可写位置的扫描和警告 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44934](https://github.com/openai/codex/pull/44934) 为远程压缩和代码模式工具添加场景快照 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#44935](https://github.com/openai/codex/pull/44935) 从 TUI 中移除个性选择功能 [@rhan-oai](https://github.com/rhan-oai) 
  - [#44938](https://github.com/openai/codex/pull/44938) 在没有安装 URL 时也能检测连接器身份验证失败 [@priyanshusingh-de](https://github.com/priyanshusingh-de) 
  - [#44939](https://github.com/openai/codex/pull/44939) 设置 Windows 沙盒时遵循执行主机配置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44942](https://github.com/openai/codex/pull/44942) 明确语音包有关 Windows Visual C++ 运行时的提示 [@bc-openai](https://github.com/bc-openai) 
  - [#44944](https://github.com/openai/codex/pull/44944) 对已有的 App Server 线程强制执行托管提供方要求 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#44945](https://github.com/openai/codex/pull/44945) 通过 App Server 处理 TUI 中的 Windows 沙盒设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44946](https://github.com/openai/codex/pull/44946) 移除“友好”和“务实”两种个性的选择功能 [@rhan-oai](https://github.com/rhan-oai) 
  - [#44948](https://github.com/openai/codex/pull/44948) 为异步提问和插件刷新添加上下文快照 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#44952](https://github.com/openai/codex/pull/44952) 在扬声器更新和历史记录交接时保持语音字幕可见 [@bc-openai](https://github.com/bc-openai) 
  - [#44957](https://github.com/openai/codex/pull/44957) 在智能体指挥中心支持按模型分组 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44969](https://github.com/openai/codex/pull/44969) 在指挥中心以只读历史记录形式打开由其他位置管理的任务 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44970](https://github.com/openai/codex/pull/44970) 在智能体指挥中心显示任务的 Token 数和用量估算 [@etraut-openai](https://github.com/etraut-openai) 
  - [#44976](https://github.com/openai/codex/pull/44976) 统一上下文快照文本的渲染方式 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#45035](https://github.com/openai/codex/pull/45035) 直接在 Ubuntu 运行器上执行 DotSlash 发布 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45039](https://github.com/openai/codex/pull/45039) 对 Codex 软件包归档使用 gzip 压缩级别 6 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45051](https://github.com/openai/codex/pull/45051) 整合 Rust 发布产物的下载流程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45089](https://github.com/openai/codex/pull/45089) 延后自动生成回顾摘要，并使摘要在 TUI 中的布局更紧凑 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45090](https://github.com/openai/codex/pull/45090) 在回顾摘要中保留对话上下文，并单独列出后续操作 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45094](https://github.com/openai/codex/pull/45094) 改为根据实际内容而非序列化封装估算历史记录的 Token 数 [@won-openai](https://github.com/won-openai) 
  - [#45108](https://github.com/openai/codex/pull/45108) 手动重命名线程后，取消尚未完成的标题生成任务 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45112](https://github.com/openai/codex/pull/45112) 在实时后台智能体的测试夹具中使用 blueberry [@anp-oai](https://github.com/anp-oai) 
  - [#45116](https://github.com/openai/codex/pull/45116) 防止多行报告备注被提前提交 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45124](https://github.com/openai/codex/pull/45124) 为异步用户消息添加功能开关 [@alishobeiri-oai](https://github.com/alishobeiri-oai) 
  - [#45135](https://github.com/openai/codex/pull/45135) 让 TUI 在收到换行符前即可预览流式文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45137](https://github.com/openai/codex/pull/45137) 从 TUI 编辑器中移除 Astra 闪烁动画 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45149](https://github.com/openai/codex/pull/45149) 在 musl 构建中使用 OpenSSL 3.6.4 [@zm-oai](https://github.com/zm-oai) 
  - [#45169](https://github.com/openai/codex/pull/45169) 将 Windows 沙盒设置和安装存储逻辑提取到库中 [@zm-oai](https://github.com/zm-oai) 
  - [#45176](https://github.com/openai/codex/pull/45176) 将 Windows MXC 沙盒接入命令执行流程 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45178](https://github.com/openai/codex/pull/45178) 将 Windows 沙盒清理拆分为准备和完成两个阶段 [@zm-oai](https://github.com/zm-oai) 
  - [#45180](https://github.com/openai/codex/pull/45180) 提取共享的网络配置和环境策略辅助函数 [@seanh-oai](https://github.com/seanh-oai) 
  - [#45182](https://github.com/openai/codex/pull/45182) 复制 SID 前验证 Windows 沙盒的访问令牌组 [@zm-oai](https://github.com/zm-oai) 
  - [#45185](https://github.com/openai/codex/pull/45185) 将直接工具调用的元数据绑定到相应调用的输出 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#45224](https://github.com/openai/codex/pull/45224) 设置沙盒前登记 Windows 桌面端的卸载归属信息 [@chess-oai](https://github.com/chess-oai) 
  - [#45248](https://github.com/openai/codex/pull/45248) 在请求元数据和工具钩子中使用已捕获的步骤设置 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#45255](https://github.com/openai/codex/pull/45255) 直接从指挥中心打开新会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45262](https://github.com/openai/codex/pull/45262) 将粘贴的内容插入当前历史搜索查询 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45271](https://github.com/openai/codex/pull/45271) 扩大 TUI 视口时保留终端回滚缓冲区的内容 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45276](https://github.com/openai/codex/pull/45276) 在智能体概览中支持创建工作树会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45312](https://github.com/openai/codex/pull/45312) 将 Windows 沙盒配置的准备逻辑提取为辅助函数 [@seanh-oai](https://github.com/seanh-oai) 
  - [#45345](https://github.com/openai/codex/pull/45345) 随 Rust 发行版发布可由用户主动选用的预配置 macOS 软件包 [@riley-oai](https://github.com/riley-oai) 
  - [#45399](https://github.com/openai/codex/pull/45399) 清除定时器或单元执行完毕时取消代码模式的定时任务 [@jif-oai](https://github.com/jif-oai) 
  - [#45409](https://github.com/openai/codex/pull/45409) 在 MCP 请求元数据中添加会话 ID 和来源窗口 ID [@jif-oai](https://github.com/jif-oai) 
  - [#45413](https://github.com/openai/codex/pull/45413) 重置父线程历史记录后，使 Guardian 审核会话失效 [@jif-oai](https://github.com/jif-oai) 
  - [#45417](https://github.com/openai/codex/pull/45417) 将 Guardian 对话记录的选择逻辑提取到 `guardian-context` [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45418](https://github.com/openai/codex/pull/45418) 将 Guardian 对话状态的记录逻辑提取到审核器 crate 中 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45420](https://github.com/openai/codex/pull/45420) 将 Guardian 采样器的执行逻辑提取到专用模块中 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45428](https://github.com/openai/codex/pull/45428) 避免克隆 MCP 服务器状态快照数据 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45439](https://github.com/openai/codex/pull/45439) 共享工具输出模式，并延迟构建 MCP 消息封装 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45440](https://github.com/openai/codex/pull/45440) 共享应用工具目录，同时避免保留未使用的快照 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45441](https://github.com/openai/codex/pull/45441) 在多次采样请求之间保留 Guardian 的父响应 ID [@jif-oai](https://github.com/jif-oai) 
  - [#45445](https://github.com/openai/codex/pull/45445) 将命令和插件的分析数据归入发起调用的模型 [@jwang-openai](https://github.com/jwang-openai) 
  - [#45454](https://github.com/openai/codex/pull/45454) 在未使用括号粘贴模式的连续粘贴输入中保留制表符 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45455](https://github.com/openai/codex/pull/45455) 重构 Windows 沙盒设置和服务辅助函数 [@zm-oai](https://github.com/zm-oai) 
  - [#45457](https://github.com/openai/codex/pull/45457) 修复 tmux 和 SSH 会话的剪贴板路由 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45459](https://github.com/openai/codex/pull/45459) 在目录中解析由企业管理的 MCP 注册项 [@nicksteele-oai](https://github.com/nicksteele-oai) 
  - [#45461](https://github.com/openai/codex/pull/45461) 按阶段和 I/O 错误类型标记运行记录压缩失败事件 [@jif-oai](https://github.com/jif-oai) 
  - [#45463](https://github.com/openai/codex/pull/45463) 允许为托管网络代理使用专用监听器 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45475](https://github.com/openai/codex/pull/45475) 修复 Unicode 字符转为小写后展开为多个字符时的模糊匹配评分 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45487](https://github.com/openai/codex/pull/45487) 取消会话时保持线程持久化资源的获取流程 [@jif-oai](https://github.com/jif-oai) 
  - [#45489](https://github.com/openai/codex/pull/45489) 在 Cargo 和 Bazel 锁文件中更新 `rustls` 和 AWS-LC 依赖项 [@zm-oai](https://github.com/zm-oai) 
  - [#45491](https://github.com/openai/codex/pull/45491) 移除 Guardian 中用于启动子智能体的底层连接逻辑 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45492](https://github.com/openai/codex/pull/45492) 将 Guardian V2 异步评分拆分为职责明确的模块 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45493](https://github.com/openai/codex/pull/45493) 将 Guardian 的截止时间取消辅助函数限制为 crate 内可见 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45495](https://github.com/openai/codex/pull/45495) 在配置要求中提供实际生效的登录方式 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#45496](https://github.com/openai/codex/pull/45496) 跟踪全局用户指令的加载过程 [@vkg-oai](https://github.com/vkg-oai) 
  - [#45499](https://github.com/openai/codex/pull/45499) 将本地 TUI 图像作为可移植附件发送到远程 App Server [@etraut-openai](https://github.com/etraut-openai) 
  - [#45501](https://github.com/openai/codex/pull/45501) 在 TUI 中将行内 TeX 数学表达式渲染为 Unicode [@etraut-openai](https://github.com/etraut-openai) 
  - [#45502](https://github.com/openai/codex/pull/45502) 添加托管线程生命周期，确保启动过程可安全取消 [@jif-oai](https://github.com/jif-oai) 
  - [#45503](https://github.com/openai/codex/pull/45503) 为 HTTP 客户端添加可撤销的网络策略原语 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#45504](https://github.com/openai/codex/pull/45504) 允许 ConPTY 输出在最后一个控制台客户端退出后关闭 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45505](https://github.com/openai/codex/pull/45505) 为统一执行功能添加生命周期跟踪 [@anp-oai](https://github.com/anp-oai) 
  - [#45506](https://github.com/openai/codex/pull/45506) 允许在后台持久化用于调整任务方向的用户输入 [@bryanashley](https://github.com/bryanashley) 
  - [#45509](https://github.com/openai/codex/pull/45509) 在选定搜索结果前共享 MCP 工具规范 [@owenlin0](https://github.com/owenlin0) 
  - [#45513](https://github.com/openai/codex/pull/45513) 允许在启动线程时设置 `daybreakEnabled` [@faizan-oai](https://github.com/faizan-oai) 
  - [#45515](https://github.com/openai/codex/pull/45515) 按事件类型筛选插件安装测试的分析数据 [@zm-oai](https://github.com/zm-oai) 
  - [#45516](https://github.com/openai/codex/pull/45516) 允许配置 Guardian 提示词模板 [@won-openai](https://github.com/won-openai) 
  - [#45517](https://github.com/openai/codex/pull/45517) 在提供方约束测试中使用专用模拟服务器 [@zm-oai](https://github.com/zm-oai) 
  - [#45518](https://github.com/openai/codex/pull/45518) 对于内联父线程，通过 ThreadManager 路由 Guardian 审核器 [@jif-oai](https://github.com/jif-oai) 
  - [#45519](https://github.com/openai/codex/pull/45519) 恢复线程时还原协作模式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45520](https://github.com/openai/codex/pull/45520) 为 Windows 沙盒服务添加依赖项 [@zm-oai](https://github.com/zm-oai) 
  - [#45521](https://github.com/openai/codex/pull/45521) 将 Guardian 审核器的启动逻辑移入审核器池 [@jif-oai](https://github.com/jif-oai) 
  - [#45524](https://github.com/openai/codex/pull/45524) 在执行服务器中启用 MXC TTY 启动和托管网络 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45526](https://github.com/openai/codex/pull/45526) 直接从软件包目录准备 Python 运行时 wheel 包 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45528](https://github.com/openai/codex/pull/45528) 优先压缩较大的 Windows 发布产物 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45529](https://github.com/openai/codex/pull/45529) 在 App Server 读取账号信息时提供所选工作空间的路由信息 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#45533](https://github.com/openai/codex/pull/45533) 加固并共享 Windows 沙盒身份辅助函数 [@zm-oai](https://github.com/zm-oai) 
  - [#45534](https://github.com/openai/codex/pull/45534) 在 Linux 托管沙盒中遵循显式 Unix 套接字授权 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#45535](https://github.com/openai/codex/pull/45535) 按调用来源对工具分析事件进行分类 [@eddie-openai](https://github.com/eddie-openai) 
  - [#45537](https://github.com/openai/codex/pull/45537) 将 Guardian 审核器的生命周期管理移入扩展 [@jif-oai](https://github.com/jif-oai) 
  - [#45542](https://github.com/openai/codex/pull/45542) 为 Windows 沙盒账号添加由服务管理的软件包注册功能 [@zm-oai](https://github.com/zm-oai) 
  - [#45543](https://github.com/openai/codex/pull/45543) 重构图像内容，使其使用共享的 `ImageReference` 类型 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#45544](https://github.com/openai/codex/pull/45544) 建议避免将完整的图像生成结果写入日志 [@Gan-Tu](https://github.com/Gan-Tu) 
  - [#45546](https://github.com/openai/codex/pull/45546) 将守护进程软件包移出独立 CLI 安装包 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45548](https://github.com/openai/codex/pull/45548) 在 Seatbelt 中遵循预先准备的 Unix 套接字权限 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#45549](https://github.com/openai/codex/pull/45549) 轮次终止时保留已流式输出的回答和计划 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45550](https://github.com/openai/codex/pull/45550) 允许用户主动启用在 Windows 沙盒中执行已注册软件包的功能 [@zm-oai](https://github.com/zm-oai) 
  - [#45554](https://github.com/openai/codex/pull/45554) 在 SDK CI 中使用共享的 Bazel 缓存准备流程 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#45556](https://github.com/openai/codex/pull/45556) 添加附件上传和解析 API，并将存储实例传入会话 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#45558](https://github.com/openai/codex/pull/45558) 缺少守护进程时，从完整的本地 CLI 软件包初始化安装 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45559](https://github.com/openai/codex/pull/45559) 服务重启后继续刷新 Windows 沙盒注册信息 [@zm-oai](https://github.com/zm-oai) 
  - [#45579](https://github.com/openai/codex/pull/45579) 将当前线程的附件复制到非临时派生线程 [@joeytrasatti-openai](https://github.com/joeytrasatti-openai) 
  - [#45580](https://github.com/openai/codex/pull/45580) 支持通过 CLI 显式替换守护进程软件包 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45602](https://github.com/openai/codex/pull/45602) 修复限流和配额错误的重试分类 [@sdcoffey](https://github.com/sdcoffey) 
  - [#45612](https://github.com/openai/codex/pull/45612) 在 TUI 中渲染独立成行的数学公式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45649](https://github.com/openai/codex/pull/45649) 在应用和 MCP 分析中支持对引导式提取进行分类 [@priyanshusingh-de](https://github.com/priyanshusingh-de) 
  - [#45669](https://github.com/openai/codex/pull/45669) 在智能体模块中集中管理子智能体配置 [@jif-oai](https://github.com/jif-oai) 
  - [#45670](https://github.com/openai/codex/pull/45670) 将 V2 智能体消息投递逻辑移入 `AgentControl` [@jif-oai](https://github.com/jif-oai) 
  - [#45672](https://github.com/openai/codex/pull/45672) 统一管理 Guardian 审核器的生命周期 [@jif-oai](https://github.com/jif-oai) 
  - [#45676](https://github.com/openai/codex/pull/45676) 将已启动智能体的中断规则移入 `AgentControl` [@jif-oai](https://github.com/jif-oai) 
  - [#45677](https://github.com/openai/codex/pull/45677) 将 Guardian 审核报告和拒绝统计移入扩展 [@jif-oai](https://github.com/jif-oai) 
  - [#45679](https://github.com/openai/codex/pull/45679) 停用未使用的 Guardian 扩展原型 API [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45680](https://github.com/openai/codex/pull/45680) 限制 Guardian 评估解析逻辑和熔断器的可见范围 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45683](https://github.com/openai/codex/pull/45683) 在 `guardian-context` 中整合 Guardian 对话记录测试 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45684](https://github.com/openai/codex/pull/45684) 在 Guardian 审核会话中传递 `ReviewModel` [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45693](https://github.com/openai/codex/pull/45693) 将 Guardian 审批请求的路由逻辑移入审核器扩展 [@jif-oai](https://github.com/jif-oai) 
  - [#45711](https://github.com/openai/codex/pull/45711) 为线程添加启动时的工具允许列表 [@jif-oai](https://github.com/jif-oai) 
  - [#45716](https://github.com/openai/codex/pull/45716) 在分析中对 MCP 身份验证和审批结果进行分类 [@priyanshusingh-de](https://github.com/priyanshusingh-de) 
  - [#45729](https://github.com/openai/codex/pull/45729) 将 Guardian 审核器配置移入扩展 [@jif-oai](https://github.com/jif-oai) 
  - [#45730](https://github.com/openai/codex/pull/45730) 将执行器沙盒的选择与 Windows 沙盒级别分开 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45736](https://github.com/openai/codex/pull/45736) 通过 `/responses` 路由 Guardian 请求，并附上标识请求来源的请求头 [@jif-oai](https://github.com/jif-oai) 
  - [#45737](https://github.com/openai/codex/pull/45737) 将 Windows 沙盒实现与旧版设置模式分开 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45739](https://github.com/openai/codex/pull/45739) 为后端客户端添加具有明确类型的账号分析报告 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45740](https://github.com/openai/codex/pull/45740) 在 TUI 中添加账号分析数据的规范化处理 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45741](https://github.com/openai/codex/pull/45741) 为分析功能添加 Token 历史记录和额度格式化辅助函数 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45742](https://github.com/openai/codex/pull/45742) 为分析请求添加与账号绑定的身份验证 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45746](https://github.com/openai/codex/pull/45746) 明确要求发布成功后才执行 DotSlash 发布 [@chess-oai](https://github.com/chess-oai) 
  - [#45749](https://github.com/openai/codex/pull/45749) 提取可复用的 Bash 和 Zsh 启动脚本 [@jif-oai](https://github.com/jif-oai) 
  - [#45755](https://github.com/openai/codex/pull/45755) 让共享连接器遵循插件的规范禁用设置 [@mzeng-openai](https://github.com/mzeng-openai) 
  - [#45757](https://github.com/openai/codex/pull/45757) 将 Windows 沙盒的选择接入托管代理路由 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#45760](https://github.com/openai/codex/pull/45760) 禁用受数组排序错误影响的 V8 优化路径 [@kliu128](https://github.com/kliu128) 
  - [#45762](https://github.com/openai/codex/pull/45762) 根据服务端套餐信息加载分析报告，并检查账号身份 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45763](https://github.com/openai/codex/pull/45763) 为账号分析添加堆叠图表基础组件 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45764](https://github.com/openai/codex/pull/45764) 在 `/usage` 中添加账号分析面板 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45765](https://github.com/openai/codex/pull/45765) 在用量分析中添加用量排名靠前的对话 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45766](https://github.com/openai/codex/pull/45766) 在 TUI 分析中添加受开关控制的套餐用量历史记录 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45768](https://github.com/openai/codex/pull/45768) 为个人用户添加用量排名靠前的对话分析 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45769](https://github.com/openai/codex/pull/45769) 在分析面板中添加账号概览标签页 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45770](https://github.com/openai/codex/pull/45770) 改进分析图表的可读性和导航 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45772](https://github.com/openai/codex/pull/45772) 提供实验性的套餐历史分析，并改进导航 [@fcoury-oai](https://github.com/fcoury-oai) 
  - [#45779](https://github.com/openai/codex/pull/45779) 对通过 PID 管理的守护进程使用原生进程标识 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45780](https://github.com/openai/codex/pull/45780) 允许守护进程更新将锁定版本的软件包恢复到最新稳定版 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45781](https://github.com/openai/codex/pull/45781) 统一图像准备阶段断开连接时所生成快照中的项目符号 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#45782](https://github.com/openai/codex/pull/45782) 迁移检查点时保留 Guardian 授权依据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45789](https://github.com/openai/codex/pull/45789) 迁移检查点时保留 Guardian 的审核依据 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45794](https://github.com/openai/codex/pull/45794) 在输入和工具输出中支持通过文件 ID 引用图像 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#45796](https://github.com/openai/codex/pull/45796) 在 Python SDK 中保留 `ImageUserInput` [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#45799](https://github.com/openai/codex/pull/45799) 完善 Windows 沙盒卸载后的清理 [@chess-oai](https://github.com/chess-oai) 
  - [#45805](https://github.com/openai/codex/pull/45805) 在工具调用事件和历史记录中保留 MCP App 的界面元数据 [@victor-openai](https://github.com/victor-openai) 
  - [#45806](https://github.com/openai/codex/pull/45806) 只允许根线程发出插件安装请求 [@rennie-openai](https://github.com/rennie-openai) 
  - [#45807](https://github.com/openai/codex/pull/45807) 在托管守护进程的恢复快照中记录已中断的轮次 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45809](https://github.com/openai/codex/pull/45809) 停用个性功能开关，并在文档中说明已弃用的设置 [@rhan-oai](https://github.com/rhan-oai) 
  - [#45811](https://github.com/openai/codex/pull/45811) 为 WSL 终端检测设置上限，并安全处理无法得出结论的探测结果 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45812](https://github.com/openai/codex/pull/45812) 为 Responses 请求添加工作空间路由支持 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#45813](https://github.com/openai/codex/pull/45813) 在 TUI 中跟踪 Windows 沙盒策略及各线程的执行器主机 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45817](https://github.com/openai/codex/pull/45817) 添加有资源上限的 Mermaid 文本渲染器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45820](https://github.com/openai/codex/pull/45820) 托管守护进程重启后继续已中断的工作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45821](https://github.com/openai/codex/pull/45821) 根据 App Server 状态在 TUI 中作出 Windows 沙盒相关决策 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45822](https://github.com/openai/codex/pull/45822) 在 HTTP 传输层支持按需启用响应体大小限制 [@sergio-oai](https://github.com/sergio-oai) 
  - [#45823](https://github.com/openai/codex/pull/45823) 发布所依赖的任务成功后执行 R2 发布 [@dkumar-oai](https://github.com/dkumar-oai) 
  - [#45825](https://github.com/openai/codex/pull/45825) 允许主动启用非致命错误处理，以便在时钟读取失败后继续运行 [@vivi](https://github.com/vivi) 
  - [#45830](https://github.com/openai/codex/pull/45830) 在 TUI 中使用 App Server 配置确定 Windows 沙盒状态 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45831](https://github.com/openai/codex/pull/45831) 允许在 TUI 中仅为当前会话选择模型和推理设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45837](https://github.com/openai/codex/pull/45837) 在受限 Linux 沙盒中隐藏 WSLg 重复的根目录 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45845](https://github.com/openai/codex/pull/45845) 在 TUI 中编辑先前的提示词时回退当前线程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45849](https://github.com/openai/codex/pull/45849) 在多次循环迭代之间保留等待 App Server 关闭信号的 future [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#45852](https://github.com/openai/codex/pull/45852) 在权限摘要中保留执行器的路径约定 [@seanh-oai](https://github.com/seanh-oai) 
  - [#45854](https://github.com/openai/codex/pull/45854) 添加 `/daemon` 菜单，用于更新本地后台服务器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45863](https://github.com/openai/codex/pull/45863) 在权限配置文件的工作空间根目录中保留执行器路径 URI [@seanh-oai](https://github.com/seanh-oai) 
  - [#45865](https://github.com/openai/codex/pull/45865) 拒绝在项目文档的备用文件名中包含路径 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45900](https://github.com/openai/codex/pull/45900) 添加隐藏的 HTTP/3 TCP 隧道命令 [@richardopenai](https://github.com/richardopenai) 
  - [#45915](https://github.com/openai/codex/pull/45915) 让 Guardian 模型策略可以透过代码模式包装器作用于底层调用 [@jif-oai](https://github.com/jif-oai) 
  - [#45928](https://github.com/openai/codex/pull/45928) 限制模型目录解码错误的输出，并对请求超时进行分类 [@jif-oai](https://github.com/jif-oai) 
  - [#45933](https://github.com/openai/codex/pull/45933) 复用 Guardian 审核器时避免重复查询模型目录 [@jif-oai](https://github.com/jif-oai) 
  - [#45956](https://github.com/openai/codex/pull/45956) 成功整合记忆后记录其存储大小 [@jif-oai](https://github.com/jif-oai) 
  - [#45957](https://github.com/openai/codex/pull/45957) 在配置和协议中集中处理 Guardian 策略解析 [@jif-oai](https://github.com/jif-oai) 
  - [#45960](https://github.com/openai/codex/pull/45960) 为记忆用量遥测数据标注记忆版本 [@jif-oai](https://github.com/jif-oai) 
  - [#45964](https://github.com/openai/codex/pull/45964) 在运行记录压缩指标中反映部分完成的情况 [@jif-oai](https://github.com/jif-oai) 
  - [#45966](https://github.com/openai/codex/pull/45966) 测量运行记录的读取和物化耗时 [@jif-oai](https://github.com/jif-oai) 
  - [#45978](https://github.com/openai/codex/pull/45978) 在智能体概览中隐藏任务后，将选中项移至相邻任务 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45980](https://github.com/openai/codex/pull/45980) 对只读对话回退使用历史摘要 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45981](https://github.com/openai/codex/pull/45981) 切换线程权限配置文件时保留会话配置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45982](https://github.com/openai/codex/pull/45982) 在 macOS 上为网络代理使用原生 DNS 解析 [@jdkula-openai](https://github.com/jdkula-openai) 
  - [#45983](https://github.com/openai/codex/pull/45983) 从智能体概览打开任务时显示加载提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45984](https://github.com/openai/codex/pull/45984) 将 App Server 的 Unix 套接字与文件系统访问受限的命令隔离 [@etraut-openai](https://github.com/etraut-openai) 
  - [#45985](https://github.com/openai/codex/pull/45985) 将 Guardian 审核结果的元组替换为具名结构体 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#45987](https://github.com/openai/codex/pull/45987) 集中处理 Guardian 在审核前对操作的准备工作 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46002](https://github.com/openai/codex/pull/46002) 将按路由执行 HTTP 请求的逻辑提取到独立模块中 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#46004](https://github.com/openai/codex/pull/46004) 未指定控制器策略时保留附件的 Unix 套接字授权 [@open-matt](https://github.com/open-matt) 
  - [#46006](https://github.com/openai/codex/pull/46006) 时钟恢复后，若再次出现故障则重新报告 [@anp-oai](https://github.com/anp-oai) 
  - [#46008](https://github.com/openai/codex/pull/46008) 通过 App Server 处理内置权限选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46009](https://github.com/openai/codex/pull/46009) 集中处理压缩检查点的选择和验证 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46010](https://github.com/openai/codex/pull/46010) 启用应用工具结果元数据，并提供分析控制选项 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#46011](https://github.com/openai/codex/pull/46011) 创建 API 提供方时强制执行托管数据驻留要求 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#46013](https://github.com/openai/codex/pull/46013) 通过共享选择流程处理权限快捷操作 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46015](https://github.com/openai/codex/pull/46015) 允许调用方按环境禁用执行器技能 [@vkg-oai](https://github.com/vkg-oai) 
  - [#46019](https://github.com/openai/codex/pull/46019) 允许托管应用提供的 MCP 扩展项覆盖协议模式 [@teddywyly-oai](https://github.com/teddywyly-oai) 
  - [#46020](https://github.com/openai/codex/pull/46020) 添加实验性的运行记录压缩端点 [@jif-oai](https://github.com/jif-oai) 
  - [#46026](https://github.com/openai/codex/pull/46026) 在 `codex-prompts` 中集中处理模型消息的解析和渲染 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46027](https://github.com/openai/codex/pull/46027) 在文档中说明网络代理域名模式中 `?` 通配符的用法，并添加相应测试 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#46029](https://github.com/openai/codex/pull/46029) 允许在中断时运行浏览器应用的清理钩子 [@syuan-oai](https://github.com/syuan-oai) 
  - [#46031](https://github.com/openai/codex/pull/46031) 多次握手失败后仍保持 Noise 中继流运行 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#46032](https://github.com/openai/codex/pull/46032) 要求托管配置使用 macOS 强制偏好设置 [@joeflorencio-openai](https://github.com/joeflorencio-openai) 
  - [#46033](https://github.com/openai/codex/pull/46033) 更新 MCP 运行时时保留编排器的技能缓存 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#46035](https://github.com/openai/codex/pull/46035) 支持按应用配置对外提供的工具 [@ptiet-oai](https://github.com/ptiet-oai) 
  - [#46036](https://github.com/openai/codex/pull/46036) 保存审批审核器设置时保留配置错误的原因 [@darius-oai](https://github.com/darius-oai) 
  - [#46038](https://github.com/openai/codex/pull/46038) 测试 Windows 沙盒 bin 目录的 DACL 修改权限 [@zm-oai](https://github.com/zm-oai) 
  - [#46040](https://github.com/openai/codex/pull/46040) 检测到屏幕阅读器时默认关闭 TUI 动画 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46041](https://github.com/openai/codex/pull/46041) 在 Guardian 审批测试中更严格地处理请求 [@jgershen-oai](https://github.com/jgershen-oai) 
  - [#46042](https://github.com/openai/codex/pull/46042) 为 MCP 工具请求添加只读策略支持 [@rennie-openai](https://github.com/rennie-openai) 
  - [#46043](https://github.com/openai/codex/pull/46043) 设置 Windows 沙盒时修复已过期的沙盒账号密码 [@zm-oai](https://github.com/zm-oai) 
  - [#46044](https://github.com/openai/codex/pull/46044) 在压缩提示词中包含代码模式工具的元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#46047](https://github.com/openai/codex/pull/46047) 按触发来源标记运行记录压缩指标 [@jif-oai](https://github.com/jif-oai) 
  - [#46051](https://github.com/openai/codex/pull/46051) 跟踪 WebSocket 续接模式以及发送完整输入的原因 [@vkg-oai](https://github.com/vkg-oai) 
  - [#46054](https://github.com/openai/codex/pull/46054) 在 TUI 中将 Mermaid 代码块渲染为图表 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46058](https://github.com/openai/codex/pull/46058) 将分析事件归入相应的实时语音会话 [@chrisdong-oai](https://github.com/chrisdong-oai) 
  - [#46063](https://github.com/openai/codex/pull/46063) 精简 Guardian 测试，并加强对请求结构的断言 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46064](https://github.com/openai/codex/pull/46064) 在共享策略和上下文的边界处整合 Guardian 测试 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46065](https://github.com/openai/codex/pull/46065) 通过附件存储处理已准备好的图像 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#46066](https://github.com/openai/codex/pull/46066) 将 MCP 用户交互保留在根线程上 [@rennie-openai](https://github.com/rennie-openai) 
  - [#46067](https://github.com/openai/codex/pull/46067) 从 TUI 完成时间戳中移除 `done` 前缀 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46069](https://github.com/openai/codex/pull/46069) 对行内代码和文件路径使用语法主题配色 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46070](https://github.com/openai/codex/pull/46070) 缩短技能描述时不再显示警告 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46071](https://github.com/openai/codex/pull/46071) 为语音对话添加可配置的 F8 快捷键 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46072](https://github.com/openai/codex/pull/46072) 在上下文预算和 Guardian 审核中计入来自文件的图像 [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#46073](https://github.com/openai/codex/pull/46073) 对跨多个结果块的代码模式输出预览设置总量上限 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46075](https://github.com/openai/codex/pull/46075) 启动子智能体时使用已捕获的步骤设置 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46077](https://github.com/openai/codex/pull/46077) 在指挥中心创建会话期间保持编辑器可响应 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46081](https://github.com/openai/codex/pull/46081) 将已生成完毕但为空的代码模式工具清单标记为完成 [@nf-openai](https://github.com/nf-openai) 
  - [#46088](https://github.com/openai/codex/pull/46088) 添加 `--no-daemon` 以绕过共享后台服务器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46096](https://github.com/openai/codex/pull/46096) 为新建 Astra 任务的编辑器添加仅显示一次的星空效果 [@imac-oai](https://github.com/imac-oai) 
  - [#46104](https://github.com/openai/codex/pull/46104) 在智能体概览回归测试中暂停 TUI 事件 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46107](https://github.com/openai/codex/pull/46107) 将 App Server 请求处理器的 future 装箱以减少栈使用量 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46108](https://github.com/openai/codex/pull/46108) 用运行时兼容性检查替代站点迁移状态 [@jiwon-oai](https://github.com/jiwon-oai) 
  - [#46112](https://github.com/openai/codex/pull/46112) 当前工作目录消失时保留文件系统沙盒策略上下文 [@anp-oai](https://github.com/anp-oai) 
  - [#46116](https://github.com/openai/codex/pull/46116) 让 TUI 中的网页和图像活动摘要更紧凑，描述更清晰 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46117](https://github.com/openai/codex/pull/46117) 允许用户主动启用后台服务器自动启动功能 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46122](https://github.com/openai/codex/pull/46122) 分别根据读取权限和写入权限路由沙盒中的文件系统操作 [@anp-oai](https://github.com/anp-oai) 
  - [#46123](https://github.com/openai/codex/pull/46123) 允许模型目录覆盖 V2 `spawn_agent` 的描述 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46125](https://github.com/openai/codex/pull/46125) 修复对私有 tmp 挂载点的守护进程套接字隔离检查 [@open-matt](https://github.com/open-matt) 
  - [#46126](https://github.com/openai/codex/pull/46126) 根据用户同意情况记录守护进程启动和更新的遥测数据 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46179](https://github.com/openai/codex/pull/46179) 在 Guardian 委派审核中包含发送方的用户消息 [@jif-oai](https://github.com/jif-oai) 
  - [#46230](https://github.com/openai/codex/pull/46230) 即使目录或快速模式不提供支持，也保留已配置的 Flex 层级 [@sdcoffey](https://github.com/sdcoffey) 
  - [#46237](https://github.com/openai/codex/pull/46237) 改进 Windows 沙盒的错误详情和注册表清理 [@chess-oai](https://github.com/chess-oai) 
  - [#46239](https://github.com/openai/codex/pull/46239) 自动设置 Windows 沙盒时优先使用预配服务 [@zm-oai](https://github.com/zm-oai) 
  - [#46241](https://github.com/openai/codex/pull/46241) 修复 Windows 沙盒对现有运行时子项的访问 [@chess-oai](https://github.com/chess-oai) 
  - [#46245](https://github.com/openai/codex/pull/46245) 以原子操作发布 Guardian 缓存的评分和覆盖范围 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46258](https://github.com/openai/codex/pull/46258) 在用户消息的显示历史中保留已上传图像的文件 ID [@kchainani-oai](https://github.com/kchainani-oai) 
  - [#46264](https://github.com/openai/codex/pull/46264) 放宽 v2 `spawn_agent` 描述中的委派指导 [@surajs-oai](https://github.com/surajs-oai) 
  - [#46266](https://github.com/openai/codex/pull/46266) 扩展 Unicode 数学渲染，支持重音记号、数学符号和定界符 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46268](https://github.com/openai/codex/pull/46268) 添加与环境权限绑定的文件系统访问器 [@anp-oai](https://github.com/anp-oai) 
  - [#46271](https://github.com/openai/codex/pull/46271) 支持通过 Windows 沙盒配置选择 MXC [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#46278](https://github.com/openai/codex/pull/46278) 降低 R2 发布上传的并发量，并启用标准重试机制 [@anp-oai](https://github.com/anp-oai) 
  - [#46279](https://github.com/openai/codex/pull/46279) 在多个审批请求之间保留 Guardian 可复用的历史前缀 [@jif-oai](https://github.com/jif-oai) 
  - [#46281](https://github.com/openai/codex/pull/46281) 将 App Server 的工作空间发现接入模型请求路由 [@acrognale-oai](https://github.com/acrognale-oai) 
  - [#46288](https://github.com/openai/codex/pull/46288) 允许主动启用计时，在代码模式响应中报告额外开销所用的时间 [@cassirer-openai](https://github.com/cassirer-openai) 
  - [#46291](https://github.com/openai/codex/pull/46291) 禁用推理覆盖设置时，从请求中过滤掉已保存的覆盖值 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46292](https://github.com/openai/codex/pull/46292) 为同步 Guardian 审核保留所选的推理强度 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46293](https://github.com/openai/codex/pull/46293) 通过 `EnvironmentAccess` 发现和加载技能 [@anp-oai](https://github.com/anp-oai) 
  - [#46294](https://github.com/openai/codex/pull/46294) 将线程启动元数据与回放历史记录分开 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46297](https://github.com/openai/codex/pull/46297) 允许所有多智能体 V2 工具使用目录中的描述 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46300](https://github.com/openai/codex/pull/46300) 集中处理 OAuth 登录和刷新，并改进诊断信息的安全性 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#46302](https://github.com/openai/codex/pull/46302) 根据执行器的操作系统验证网络套接字策略 [@seanh-oai](https://github.com/seanh-oai) 
  - [#46303](https://github.com/openai/codex/pull/46303) 串行上传发布资源以避免触发次级速率限制 [@imac-oai](https://github.com/imac-oai) 
  - [#46305](https://github.com/openai/codex/pull/46305) 在 App Server 中查询活动轮次时避免克隆轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46306](https://github.com/openai/codex/pull/46306) 将生物安全策略错误保留为单独的不可重试错误类型 [@rennie-openai](https://github.com/rennie-openai) 
  - [#46309](https://github.com/openai/codex/pull/46309) 刷新显示元数据时保留插件缓存 [@vkg-oai](https://github.com/vkg-oai) 
  - [#46310](https://github.com/openai/codex/pull/46310) 将环境选择的变更推迟到下一轮生效 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46318](https://github.com/openai/codex/pull/46318) 为模型提供方网关添加 OAuth 凭据管理 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#46319](https://github.com/openai/codex/pull/46319) 在 exec 的 JSON 输出中保留网页搜索操作及结果 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46322](https://github.com/openai/codex/pull/46322) 在待生效环境的测试中设置 Windows 沙盒类型 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46323](https://github.com/openai/codex/pull/46323) 在轮次分析中记录活跃插件清单 [@marksteinbrick-oai](https://github.com/marksteinbrick-oai) 
  - [#46324](https://github.com/openai/codex/pull/46324) 扩展压缩回退机制，使其可使用当前模型 [@aibrahim-oai](https://github.com/aibrahim-oai) 
  - [#46328](https://github.com/openai/codex/pull/46328) 避免为不属于项目的目录持久化项目信任状态 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#46330](https://github.com/openai/codex/pull/46330) 将重试退避逻辑移入 `codex-async-utils` [@bolinfest](https://github.com/bolinfest) 
  - [#46331](https://github.com/openai/codex/pull/46331) 在组合环境网络策略后再对其进行验证 [@seanh-oai](https://github.com/seanh-oai) 
  - [#46332](https://github.com/openai/codex/pull/46332) 在 TUI 中降低对话回顾摘要的显示亮度 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46333](https://github.com/openai/codex/pull/46333) 在清理过程中处理已禁用的 Windows 沙盒账号 [@chess-oai](https://github.com/chess-oai) 
  - [#46334](https://github.com/openai/codex/pull/46334) 在路径、网络和沙盒配置之间共享平台标识 [@seanh-oai](https://github.com/seanh-oai) 
  - [#46335](https://github.com/openai/codex/pull/46335) 让 MCP 策略评估与轮次环境保持一致 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46482](https://github.com/openai/codex/pull/46482) 处理未知的错误分类，并支持配置网关 OAuth [@etraut-openai](https://github.com/etraut-openai) 
  - [#46486](https://github.com/openai/codex/pull/46486) 让 TUI 中对异步问题的回复与桌面端兼容 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46487](https://github.com/openai/codex/pull/46487) 即使中间出现推理或非零退出码，也保持 TUI 中探索活动的分组 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46488](https://github.com/openai/codex/pull/46488) 将分析测试拆分为职责明确的测试套件 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46490](https://github.com/openai/codex/pull/46490) 将网关 OAuth 与主要提供方的身份验证组合使用 [@alexsong-oai](https://github.com/alexsong-oai) 
  - [#46492](https://github.com/openai/codex/pull/46492) 统一 TUI 工具输出预览，并将其限制为三行 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46493](https://github.com/openai/codex/pull/46493) 允许在 MCP 启动期间使用 `/review` [@etraut-openai](https://github.com/etraut-openai) 
  - [#46494](https://github.com/openai/codex/pull/46494) 让远程工作空间根目录始终由服务器控制 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46495](https://github.com/openai/codex/pull/46495) 保留预配置 macOS CLI 的代码签名身份 [@riley-oai](https://github.com/riley-oai) 
  - [#46498](https://github.com/openai/codex/pull/46498) 允许工作树会话使用现有的本地守护进程 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46499](https://github.com/openai/codex/pull/46499) 在网络策略由环境管理时允许执行已获批准的提权操作 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46500](https://github.com/openai/codex/pull/46500) 在受限的 macOS Seatbelt 策略中阻止会修改状态的 fcntl 操作 [@nornagon-openai](https://github.com/nornagon-openai) 
  - [#46501](https://github.com/openai/codex/pull/46501) 在报告元数据中添加配置和功能诊断信息 [@pakrym-oai](https://github.com/pakrym-oai) 
  - [#46503](https://github.com/openai/codex/pull/46503) 在整个 TUI 中使用目录中的模型显示名称 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46504](https://github.com/openai/codex/pull/46504) 添加六款内置 TUI 主题，以及随主题调整的强调色 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46505](https://github.com/openai/codex/pull/46505) 允许多智能体 V2 工具使用目录中的参数模式 [@rhan-oai](https://github.com/rhan-oai) 
  - [#46506](https://github.com/openai/codex/pull/46506) 在 HTTP 和 WebSocket 传输之间共享 ChatGPT Cookie [@jif-oai](https://github.com/jif-oai) 
  - [#46507](https://github.com/openai/codex/pull/46507) 在本地运行 Windows 沙盒测试时采用独占执行方式 [@jif-oai](https://github.com/jif-oai) 
  - [#46508](https://github.com/openai/codex/pull/46508) 身份验证信息发生变化后，在轮次开始前刷新模型目录 [@jif-oai](https://github.com/jif-oai) 
  - [#46509](https://github.com/openai/codex/pull/46509) 投递决定前，先写出已完成的 Guardian 审核结果 [@jif-oai](https://github.com/jif-oai) 
  - [#46510](https://github.com/openai/codex/pull/46510) 仅恢复线程元数据时避免克隆活动轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46511](https://github.com/openai/codex/pull/46511) 恢复线程时避免克隆已排除的轮次条目 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46512](https://github.com/openai/codex/pull/46512) 从实时上下文中捕获 Guardian 审核检查点 [@jif-oai](https://github.com/jif-oai) 
  - [#46513](https://github.com/openai/codex/pull/46513) 将 `AgentControl` 重命名为 `LocalAgentControl` [@jif-oai](https://github.com/jif-oai) 
  - [#46514](https://github.com/openai/codex/pull/46514) 在测试中将 Guardian 检查点回放到新会话中 [@jif-oai](https://github.com/jif-oai) 
  - [#46516](https://github.com/openai/codex/pull/46516) 在多智能体恢复测试中处理完成时序 [@jif-oai](https://github.com/jif-oai) 
  - [#46517](https://github.com/openai/codex/pull/46517) 提高 TUI 退出中断测试的稳定性 [@jif-oai](https://github.com/jif-oai) 
  - [#46518](https://github.com/openai/codex/pull/46518) 在 Guardian 网络审批测试中处理进程延迟启动的情况 [@jif-oai](https://github.com/jif-oai) 
  - [#46519](https://github.com/openai/codex/pull/46519) 在采样器和模型目录超时测试中使用暂停的时钟 [@jif-oai](https://github.com/jif-oai) 
  - [#46521](https://github.com/openai/codex/pull/46521) 在共享的进程组终止辅助函数中为 macOS 使用按成员终止的回退方式 [@jif-oai](https://github.com/jif-oai) 
  - [#46522](https://github.com/openai/codex/pull/46522) 默认允许 Guardian 复用父线程的压缩结果 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46523](https://github.com/openai/codex/pull/46523) 在 MXC 托管网络中将本地绑定默认设为 true [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#46524](https://github.com/openai/codex/pull/46524) 在打包的守护进程测试中，可执行文件繁忙时重试启动 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46527](https://github.com/openai/codex/pull/46527) 在发布工作流中锁定 WinGet 发布依赖项的版本 [@imac-oai](https://github.com/imac-oai) 
  - [#46528](https://github.com/openai/codex/pull/46528) 将执行器的插件度量值绑定到受信任的插件版本 [@papayo-oai](https://github.com/papayo-oai) 
  - [#46529](https://github.com/openai/codex/pull/46529) 启动共享守护进程时允许兼容的功能覆盖设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46530](https://github.com/openai/codex/pull/46530) 仅在模型明确支持时允许更新推理强度 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46531](https://github.com/openai/codex/pull/46531) 为记忆和标题工作进程保留请求级推理强度 [@felixxia-oai](https://github.com/felixxia-oai) 
  - [#46532](https://github.com/openai/codex/pull/46532) 从 Seatbelt 平台默认设置中移除 `com.apple.runningboard` [@nornagon-openai](https://github.com/nornagon-openai) 
  - [#46533](https://github.com/openai/codex/pull/46533) 默认对新 TUI 线程禁用推理摘要 [@celia-oai](https://github.com/celia-oai) 
  - [#46534](https://github.com/openai/codex/pull/46534) 添加对 `env_inherit` 的支持，以便在 `workspace_root_test` 中使用此设置 [@bolinfest](https://github.com/bolinfest) 
  - [#46535](https://github.com/openai/codex/pull/46535) 在 Linux 沙盒套接字检查中允许无关的命名空间挂载 [@pash-openai](https://github.com/pash-openai) 
  - [#46539](https://github.com/openai/codex/pull/46539) 为工具生命周期扩展添加命令启动回调 [@papayo-oai](https://github.com/papayo-oai) 
  - [#46540](https://github.com/openai/codex/pull/46540) 在 `CodexErr` 中集中管理重试决策和延迟 [@anp-oai](https://github.com/anp-oai) 
  - [#46541](https://github.com/openai/codex/pull/46541) 允许用户主动启用最终回复后的上下文压缩 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#46542](https://github.com/openai/codex/pull/46542) 添加经过身份验证的远程插件度量引用 [@papayo-oai](https://github.com/papayo-oai) 
  - [#46543](https://github.com/openai/codex/pull/46543) 为 `codex doctor` 添加有输出上限的文件系统路径诊断 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46544](https://github.com/openai/codex/pull/46544) 在插件详情中提供已声明的入门技能 [@victor-openai](https://github.com/victor-openai) 
  - [#46546](https://github.com/openai/codex/pull/46546) 向已初始化的线程注入条目时跳过技能发现 [@hlevy-openai](https://github.com/hlevy-openai) 
  - [#46547](https://github.com/openai/codex/pull/46547) 提供与后端无关的智能体控制接口约定 [@jif-oai](https://github.com/jif-oai) 
  - [#46548](https://github.com/openai/codex/pull/46548) 公布控制套接字的 WebSocket 消息大小上限 [@konsti-openai](https://github.com/konsti-openai) 
  - [#46551](https://github.com/openai/codex/pull/46551) 添加用于构建 Codex 软件包并进行冒烟测试的组合操作 [@anp-oai](https://github.com/anp-oai) 
  - [#46552](https://github.com/openai/codex/pull/46552) 将子智能体完成事件的路由逻辑移入智能体控制器 [@jif-oai](https://github.com/jif-oai) 
  - [#46553](https://github.com/openai/codex/pull/46553) 列出智能体时返回 `LiveAgent` 记录 [@jif-oai](https://github.com/jif-oai) 
  - [#46554](https://github.com/openai/codex/pull/46554) 始终为旧版 Windows 沙盒使用专用桌面 [@iceweasel-oai](https://github.com/iceweasel-oai) 
  - [#46555](https://github.com/openai/codex/pull/46555) 在连接刷新和恢复过程中跟踪执行器注册信息 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#46556](https://github.com/openai/codex/pull/46556) 让步骤设置与审批环境保持一致 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46557](https://github.com/openai/codex/pull/46557) 修复当前活动轮次的环境选择查询 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46558](https://github.com/openai/codex/pull/46558) 添加共享的插件目录发现 API [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#46559](https://github.com/openai/codex/pull/46559) 在 `LocalAgentControl` 中封装运行记录预算的核算逻辑 [@jif-oai](https://github.com/jif-oai) 
  - [#46560](https://github.com/openai/codex/pull/46560) 修复网络审批测试中环境配置过时的问题 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46561](https://github.com/openai/codex/pull/46561) 支持显式指定提供方模型目录的 URL [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#46562](https://github.com/openai/codex/pull/46562) 为登录和启动请求添加回退到系统代理的机制 [@abhinav-oai](https://github.com/abhinav-oai) 
  - [#46564](https://github.com/openai/codex/pull/46564) 重命名插件的 MCP 和应用扩展 API [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#46565](https://github.com/openai/codex/pull/46565) 在 TUI 活动分组中保留推理顺序 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46566](https://github.com/openai/codex/pull/46566) 当前线程不可用时允许使用恢复命令 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46567](https://github.com/openai/codex/pull/46567) 将列出插件目录与解析软件包的操作分开 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#46568](https://github.com/openai/codex/pull/46568) 使用已捕获的环境状态处理权限和守护进程恢复 [@sayan-oai](https://github.com/sayan-oai) 
  - [#46569](https://github.com/openai/codex/pull/46569) 为 exec 和 TUI 请求显式设置轮次触发来源 [@eddie-openai](https://github.com/eddie-openai) 
  - [#46570](https://github.com/openai/codex/pull/46570) 按身份验证模式标记获取远程模型信息的耗时 [@andrewgu-oai](https://github.com/andrewgu-oai) 
  - [#46571](https://github.com/openai/codex/pull/46571) 在临时工作目录中保留 macOS Seatbelt 排除项 [@nornagon-openai](https://github.com/nornagon-openai) 
  - [#46572](https://github.com/openai/codex/pull/46572) 在 MCP 扩展中添加轮次开始时发现云端插件的功能 [@TAFOYA-OAI](https://github.com/TAFOYA-OAI) 
  - [#46573](https://github.com/openai/codex/pull/46573) 添加使用 JSON 配置的独立网络代理可执行文件 [@viyatb-oai](https://github.com/viyatb-oai) 
  - [#46574](https://github.com/openai/codex/pull/46574) 在 TUI 收到异步问题时通知用户 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46575](https://github.com/openai/codex/pull/46575) 为沙盒内的后代进程保留 Windows 软件包标识 [@zm-oai](https://github.com/zm-oai) 
  - [#46577](https://github.com/openai/codex/pull/46577) 允许线程指令提供方与子智能体共享更新 [@vinh-gpt](https://github.com/vinh-gpt) 
  - [#46578](https://github.com/openai/codex/pull/46578) 修复独立网络代理的策略初始化 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46579](https://github.com/openai/codex/pull/46579) 启动时智能体指挥中心最多列出最近 10 个会话 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46580](https://github.com/openai/codex/pull/46580) 让 Guardian 审核始终使用实际应用的指令快照 [@jif-oai](https://github.com/jif-oai) 
  - [#46583](https://github.com/openai/codex/pull/46583) 在 macOS Seatbelt 配置文件中拒绝 XPC 服务查找 [@nornagon-openai](https://github.com/nornagon-openai) 
  - [#46659](https://github.com/openai/codex/pull/46659) 将本地子进程的启动逻辑移入 `codex-utils-pty` [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46660](https://github.com/openai/codex/pull/46660) 显式指定本地子进程的启动设置 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46661](https://github.com/openai/codex/pull/46661) 启动 macOS 文件系统辅助程序时避免使用 fork [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46673](https://github.com/openai/codex/pull/46673) 向预发布版和本地客户端也提供服务器版本提示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46680](https://github.com/openai/codex/pull/46680) 改进 TUI 的对比度、键盘提示和选择器布局 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46691](https://github.com/openai/codex/pull/46691) 统一 TUI 选择器的呈现方式，并修复换行边界问题 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46692](https://github.com/openai/codex/pull/46692) 统一 TUI 选择器样式，并改进紧凑布局 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46694](https://github.com/openai/codex/pull/46694) 统一 TUI 补全弹窗样式，并保留结果标识 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46695](https://github.com/openai/codex/pull/46695) 为 TUI 提示界面统一采用共享的选择器样式和布局 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46697](https://github.com/openai/codex/pull/46697) 统一 TUI 选择器样式，并改进紧凑的会话布局 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46708](https://github.com/openai/codex/pull/46708) 在 TUI 自动换行时保留逻辑上的原始文本及其样式 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46709](https://github.com/openai/codex/pull/46709) 以紧凑布局渲染活动，并保留对话记录的原始文本 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46710](https://github.com/openai/codex/pull/46710) 在持久化的 TUI 对话记录中恢复详细的工具信息 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46711](https://github.com/openai/codex/pull/46711) 让持久化的 TUI 活动分组和推理内容与实时输出一致 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46712](https://github.com/openai/codex/pull/46712) 记录器容量紧张时恢复已执行工具调用的元数据 [@ningyi-oai](https://github.com/ningyi-oai) 
  - [#46714](https://github.com/openai/codex/pull/46714) 在外部队列生命周期测试中跳过轮询延迟 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46715](https://github.com/openai/codex/pull/46715) 将 shell 快照凭据测试拆分为各有侧重的测试用例 [@charliemarsh-oai](https://github.com/charliemarsh-oai) 
  - [#46719](https://github.com/openai/codex/pull/46719) 将 TUI 对话记录浮层提取到独立模块 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46720](https://github.com/openai/codex/pull/46720) 在测量和渲染阶段之间缓存对话记录布局 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46721](https://github.com/openai/codex/pull/46721) 将对话记录的滚动位置锚定到条目，并限制视口渲染范围 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46722](https://github.com/openai/codex/pull/46722) 后续导航时取消对话记录中尚未执行的 Home 键跳转 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46731](https://github.com/openai/codex/pull/46731) 渲染动态工具活动，并保留 TUI 历史记录的顺序 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46732](https://github.com/openai/codex/pull/46732) 在对话记录查看器中添加选择和复制功能 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46733](https://github.com/openai/codex/pull/46733) 将交互式对话记录集成到使用备用屏幕的 TUI 中 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46734](https://github.com/openai/codex/pull/46734) 支持搜索对话记录，并可分别控制各项活动的详情显示 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46739](https://github.com/openai/codex/pull/46739) 在 TUI 中支持紧凑浏览对话记录，以及在提示词之间导航 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46749](https://github.com/openai/codex/pull/46749) 提高 TUI 中对话记录与编辑器交互的稳定性 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46750](https://github.com/openai/codex/pull/46750) 保留启动时的草稿，并在会话就绪后提交 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46751](https://github.com/openai/codex/pull/46751) 在 TUI 中添加底部警告栏和专用警告查看器 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46752](https://github.com/openai/codex/pull/46752) 在新对话和入门引导中添加动态 Codex 标志 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46832](https://github.com/openai/codex/pull/46832) 为 TUI 视觉效果添加独立控制选项 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46835](https://github.com/openai/codex/pull/46835) 让语音界面遵循减少动态效果的设置 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46837](https://github.com/openai/codex/pull/46837) 改进智能体指挥中心的列表行和翻页导航 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46838](https://github.com/openai/codex/pull/46838) 改进智能体指挥中心的布局和元数据编辑功能 [@etraut-openai](https://github.com/etraut-openai) 
  - [#46839](https://github.com/openai/codex/pull/46839) 为智能体指挥中心添加按状态筛选的标签页 [@etraut-openai](https://github.com/etraut-openai) 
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

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.156.0) 

<a name="section-103"></a>

###   ChatGPT iOS 版  1.2026.251   

### 新功能

  - 现在可以直接在文件选择器中创建文件夹。 
  - 新增对写作块的支持，可查看备选草稿并复制内容。 

### 改进与问题修复

  - 新建任务时，会沿用您上次为该项目选择的工作树模式和设置环境。 
  - 队列中较长的提示会以简短预览形式显示，轻点即可展开。 
  - 修复了重新打开任务后，队列中的提示消失或仍显示旧内容的问题。 
  - 设置完成后，工作树任务卡片现在可以正常打开。 
  - 恢复了仅包含工作树任务的项目中的新建任务按钮。 
  - 提高了连接短暂中断时语音通话的稳定性。 
  - 改进了 iPad 上项目、环境和 Git 控件的对齐方式。 
  - 修复了启动新任务时思考计时器重置的问题。 

<a name="section-104"></a>

###   Codex CLI 0.155.1   

````
$ npm install -g @openai/codex@0.155.1
````

查看详情

---

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-2.md) · [下一章 · 完整更新日志](changelog--part-4.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/changelog)
