# 完整更新日志（4/5）

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-3.md) · [下一章 · 完整更新日志](changelog--part-5.md)

<details>
<summary>本章目录</summary>

- [配置和 API 更新](#section-123)
- [2026年8月](#section-128)
- [2026年7月](#section-152)
- [2026年6月](#section-166)
- [2026年5月](#section-181)
- [2026年4月](#section-194)
- [2026年3月](#section-212)
- [2026年2月](#section-233)
- [2026年1月](#section-252)
- [2025年12月](#section-257)
- [2025年11月](#section-264)
- [2025年10月](#section-270)
- [2025年9月](#section-278)

</details>

## 问题修复

  - 新建的本地 TUI 会话现在默认关闭推理摘要，避免不支持推理摘要的提供商因此拒绝请求。显式指定的推理摘要设置仍然有效。([#46467](https://github.com/openai/codex/pull/46467)) 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.155.1](https://github.com/openai/codex/compare/rust-v0.155.0...rust-v0.155.1)

  - [#46467](https://github.com/openai/codex/pull/46467) 将 TUI 推理摘要的默认值恢复为 none ([@celia-oai](https://github.com/celia-oai)) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.155.1) 

<a name="section-105"></a>

###   Codex App  26.915   

### 性能改进与问题修复

  - 修复了 WSL 终端在错误的 Linux 发行版或项目文件夹中启动的问题。 
  - 修复了添加 WSL 项目文件夹时出现的问题，包括添加映射驱动器上的文件夹时遇到的问题。 
  - 更新了登录界面，现在仅显示您所在组织的策略允许的登录方式。 

<a name="section-106"></a>

###   Codex CLI 0.155.0   

````
$ npm install -g @openai/codex@0.155.0
````

查看详情  

## 新功能

  - 在支持此功能的构建版本中，实验性 `/voice` 语音对话提供实时转写和麦克风控制，可通过 `/experimental` 启用。（[#43581](https://github.com/openai/codex/pull/43581)、[#43651](https://github.com/openai/codex/pull/43651)、[#44331](https://github.com/openai/codex/pull/44331)） 
  - TUI 现在会在状态行实时显示推理摘要，并在每轮成功结束后显示完成时间。（[#43558](https://github.com/openai/codex/pull/43558)、[#43921](https://github.com/openai/codex/pull/43921)） 
  - 现在可以在智能体概览中隐藏、归档和删除任务。还可以查看工作树的所有者信息，并在确认后删除没有未提交更改的托管工作树。（[#43942](https://github.com/openai/codex/pull/43942)、[#44424](https://github.com/openai/codex/pull/44424)、[#44433](https://github.com/openai/codex/pull/44433)） 
  - 在支持此功能的 Mac 上，本地 TUI 会话现在可使用 Touch ID 验证 MCP 请求。（[#43624](https://github.com/openai/codex/pull/43624)、[#43712](https://github.com/openai/codex/pull/43712)、[#43715](https://github.com/openai/codex/pull/43715)） 
  - 现在可以配置守护进程的更新计划，也可以通过 `codex app-server daemon update` 手动更新。守护进程重启后，可恢复已保存的线程和进行中的目标。（[#43542](https://github.com/openai/codex/pull/43542)、[#43562](https://github.com/openai/codex/pull/43562)、[#44314](https://github.com/openai/codex/pull/44314)） 
  - Amazon Bedrock 现在可以通过配置的命令获取 AWS 凭据，并支持缓存凭据、按到期时间刷新凭据以及在身份验证失败后恢复。（[#44028](https://github.com/openai/codex/pull/44028)） 

## 错误修复

  - 即使在轮次开始前压缩失败，已接受的提示词也会保存。（[#44487](https://github.com/openai/codex/pull/44487)） 
  - 修复了 TUI 遗漏 tmux 窗口大小变更、对话记录的可视区域未正确恢复，以及切换线程后仍显示旧记录的问题。（[#43603](https://github.com/openai/codex/pull/43603)、[#43889](https://github.com/openai/codex/pull/43889)、[#43994](https://github.com/openai/codex/pull/43994)） 
  - MCP 服务器现在能准确报告 OAuth 凭据已过期，并在令牌刷新失败时提供重新连接指引。（[#43947](https://github.com/openai/codex/pull/43947)、[#44359](https://github.com/openai/codex/pull/44359)） 
  - 自动审批审查现在能更可靠地保留完整的操作和授权依据，遇到暂时性故障时会重试，并能区分审查本身失败和审查发现操作不安全这两种情况。（[#44482](https://github.com/openai/codex/pull/44482)、[#44569](https://github.com/openai/codex/pull/44569)、[#44570](https://github.com/openai/codex/pull/44570)） 
  - 切换账户后，属于先前身份的远程控制会话、缓存的 WebSocket 状态和模型目录都会失效。（[#43906](https://github.com/openai/codex/pull/43906)、[#44341](https://github.com/openai/codex/pull/44341)、[#44489](https://github.com/openai/codex/pull/44489)） 
  - 阻止了通过 Windows 进程逃逸受限 WSL 沙盒的行为，并加强了对使用凭据代理的 shell 快照的保护，以防凭据泄露。（[#44286](https://github.com/openai/codex/pull/44286)、[#43909](https://github.com/openai/codex/pull/43909)、[#44040](https://github.com/openai/codex/pull/44040)） 

## 维护

  - Python SDK 和运行时现在配合 CLI 稳定版发布，使用与 CLI 一致的版本号，并在发布 SDK 前验证运行时资源。（[#44067](https://github.com/openai/codex/pull/44067)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.154.0...rust-v0.155.0](https://github.com/openai/codex/compare/rust-v0.154.0...rust-v0.155.0)

  - [#43521](https://github.com/openai/codex/pull/43521) 更新守护进程时保留独立发行版的版本锁定设置 [@copyberry](https://github.com/copyberry) 
  - [#43524](https://github.com/openai/codex/pull/43524) 限制 MCP 用户验证的范围，并添加仅在对应工作空间内有效的身份 [@copyberry](https://github.com/copyberry) 
  - [#43527](https://github.com/openai/codex/pull/43527) 计算 Guardian 评分滞后时，排除审批请求自身的代码模式包装层 [@copyberry](https://github.com/copyberry) 
  - [#43529](https://github.com/openai/codex/pull/43529) 确保托管守护进程启动时运行独立更新程序 [@copyberry](https://github.com/copyberry) 
  - [#43533](https://github.com/openai/codex/pull/43533) 修复 Bazel musl 构建使用的 jemalloc 工具和编译器标志 [@copyberry](https://github.com/copyberry) 
  - [#43534](https://github.com/openai/codex/pull/43534) 保留 Guardian 上下文章节，并复用计划操作的渲染逻辑 [@copyberry](https://github.com/copyberry) 
  - [#43538](https://github.com/openai/codex/pull/43538) 将 Guardian 权限上下文移入共享章节注册表 [@copyberry](https://github.com/copyberry) 
  - [#43540](https://github.com/openai/codex/pull/43540) 在轮次截止点派生线程时保留多智能体版本 [@copyberry](https://github.com/copyberry) 
  - [#43542](https://github.com/openai/codex/pull/43542) 支持配置 app-server 守护进程的自动更新 [@copyberry](https://github.com/copyberry) 
  - [#43545](https://github.com/openai/codex/pull/43545) 无需加载完整模型上下文即可保留派生线程的运行时版本 [@copyberry](https://github.com/copyberry) 
  - [#43547](https://github.com/openai/codex/pull/43547) 添加用户验证提供方的抽象接口和 RPC 适配器 [@copyberry](https://github.com/copyberry) 
  - [#43552](https://github.com/openai/codex/pull/43552) 在 PID 文件中记录已启动的 app-server 可执行文件的标识信息 [@copyberry](https://github.com/copyberry) 
  - [#43558](https://github.com/openai/codex/pull/43558) 在 TUI 中显示成功轮次的完成时间 [@copyberry](https://github.com/copyberry) 
  - [#43562](https://github.com/openai/codex/pull/43562) 添加用于显式更新 app-server 守护进程的命令 [@copyberry](https://github.com/copyberry) 
  - [#43568](https://github.com/openai/codex/pull/43568) 将 app-server 用户验证 RPC 接入原生验证提供方 [@copyberry](https://github.com/copyberry) 
  - [#43570](https://github.com/openai/codex/pull/43570) 通过线程管理器管理同步 Guardian 审查器 [@copyberry](https://github.com/copyberry) 
  - [#43572](https://github.com/openai/codex/pull/43572) 支持配置托管 app-server 的关闭宽限期 [@copyberry](https://github.com/copyberry) 
  - [#43576](https://github.com/openai/codex/pull/43576) 在 TUI 中将相邻的计算机操作分组 [@copyberry](https://github.com/copyberry) 
  - [#43581](https://github.com/openai/codex/pull/43581) 在 TUI 中添加基于 WebRTC 的实时语音对话 [@copyberry](https://github.com/copyberry) 
  - [#43584](https://github.com/openai/codex/pull/43584) 移除 TUI 中对已废弃对话记录字段的赋值 [@copyberry](https://github.com/copyberry) 
  - [#43595](https://github.com/openai/codex/pull/43595) 在 guardian-context 中集中管理有大小限制的 Guardian 审查依据 [@copyberry](https://github.com/copyberry) 
  - [#43597](https://github.com/openai/codex/pull/43597) 将可信工具元数据移入共享 Guardian 上下文 [@copyberry](https://github.com/copyberry) 
  - [#43599](https://github.com/openai/codex/pull/43599) 将可信技能依据移入 Guardian 上下文注册表 [@copyberry](https://github.com/copyberry) 
  - [#43601](https://github.com/openai/codex/pull/43601) 将 Guardian 图像选择逻辑移入共享上下文章节 [@copyberry](https://github.com/copyberry) 
  - [#43602](https://github.com/openai/codex/pull/43602) 将 Guardian 的 REPL 依据渲染逻辑移入共享上下文注册表 [@copyberry](https://github.com/copyberry) 
  - [#43603](https://github.com/openai/codex/pull/43603) 在 TUI 中补处理遗漏的 tmux 窗口大小变更通知 [@copyberry](https://github.com/copyberry) 
  - [#43604](https://github.com/openai/codex/pull/43604) 从随附的模型目录中排除基础指令 [@copyberry](https://github.com/copyberry) 
  - [#43619](https://github.com/openai/codex/pull/43619) 添加用于稳定比较 TUI 和 app-server 版本的辅助函数 [@copyberry](https://github.com/copyberry) 
  - [#43621](https://github.com/openai/codex/pull/43621) 在线程遥测数据中添加工作树分类 [@copyberry](https://github.com/copyberry) 
  - [#43622](https://github.com/openai/codex/pull/43622) 当连接的 Codex 服务版本低于 CLI 版本时发出警告 [@copyberry](https://github.com/copyberry) 
  - [#43624](https://github.com/openai/codex/pull/43624) 添加使用安全隔区签名的 macOS 用户验证 [@copyberry](https://github.com/copyberry) 
  - [#43645](https://github.com/openai/codex/pull/43645) 扩大 TUI 实时语音对话的回归测试覆盖范围 [@copyberry](https://github.com/copyberry) 
  - [#43651](https://github.com/openai/codex/pull/43651) 添加语音静音快捷键和录音活动指示器 [@copyberry](https://github.com/copyberry) 
  - [#43656](https://github.com/openai/codex/pull/43656) 为实时语音转写添加翻牌动画 [@copyberry](https://github.com/copyberry) 
  - [#43676](https://github.com/openai/codex/pull/43676) 设置口述提示词的显示样式，并在语音转写中为工作空间文件添加链接 [@copyberry](https://github.com/copyberry) 
  - [#43683](https://github.com/openai/codex/pull/43683) 将语音控件移到编辑器的专用工具栏 [@copyberry](https://github.com/copyberry) 
  - [#43690](https://github.com/openai/codex/pull/43690) 支持在 TUI 中配置语音静音快捷键 [@copyberry](https://github.com/copyberry) 
  - [#43695](https://github.com/openai/codex/pull/43695) 使实时语音电平表在重绘时保持稳定采样 [@copyberry](https://github.com/copyberry) 
  - [#43698](https://github.com/openai/codex/pull/43698) 支持在 TUI 中配置有关 app-server 版本过旧的提示 [@copyberry](https://github.com/copyberry) 
  - [#43699](https://github.com/openai/codex/pull/43699) 滚动语音转写文本时保留翻牌动画状态 [@copyberry](https://github.com/copyberry) 
  - [#43702](https://github.com/openai/codex/pull/43702) 添加 TUI 用户验证提示组件 [@copyberry](https://github.com/copyberry) 
  - [#43704](https://github.com/openai/codex/pull/43704) 在语音音频输出端禁用时钟同步 [@copyberry](https://github.com/copyberry) 
  - [#43708](https://github.com/openai/codex/pull/43708) 在 TUI 中添加用户验证请求跟踪 [@copyberry](https://github.com/copyberry) 
  - [#43712](https://github.com/openai/codex/pull/43712) 在 TUI 中启用 MCP 用户验证 [@copyberry](https://github.com/copyberry) 
  - [#43715](https://github.com/openai/codex/pull/43715) 在支持的设备上为随附的 TUI 启用用户验证 [@copyberry](https://github.com/copyberry) 
  - [#43790](https://github.com/openai/codex/pull/43790) 将 app-server 的存储指标限定在会话目录内 [@copyberry](https://github.com/copyberry) 
  - [#43795](https://github.com/openai/codex/pull/43795) 在配置覆盖生效期间固定请求的推理强度 [@copyberry](https://github.com/copyberry) 
  - [#43796](https://github.com/openai/codex/pull/43796) 在压缩期间保留推理强度，并在压缩成功后将其重置 [@copyberry](https://github.com/copyberry) 
  - [#43797](https://github.com/openai/codex/pull/43797) 支持配置记忆版本，并为各版本提供隔离存储 [@copyberry](https://github.com/copyberry) 
  - [#43798](https://github.com/openai/codex/pull/43798) 批量移除非用户历史记录，以保留 Guardian 对话记录的增量内容 [@copyberry](https://github.com/copyberry) 
  - [#43799](https://github.com/openai/codex/pull/43799) 在记忆 v2 提取过程中优先采用来自用户的依据 [@copyberry](https://github.com/copyberry) 
  - [#43800](https://github.com/openai/codex/pull/43800) 为记忆 v2 添加仅提取摘要的模式 [@copyberry](https://github.com/copyberry) 
  - [#43805](https://github.com/openai/codex/pull/43805) 集中管理 Guardian 上下文的组装逻辑 [@copyberry](https://github.com/copyberry) 
  - [#43806](https://github.com/openai/codex/pull/43806) 在上下文配置中集中管理 Guardian 对话记录策略 [@copyberry](https://github.com/copyberry) 
  - [#43808](https://github.com/openai/codex/pull/43808) 将 v2 提取时的分块逻辑移入记忆写入器 [@copyberry](https://github.com/copyberry) 
  - [#43813](https://github.com/openai/codex/pull/43813) 添加记忆 v2 专用的整合和读取提示词 [@copyberry](https://github.com/copyberry) 
  - [#43827](https://github.com/openai/codex/pull/43827) 支持同时写入两个记忆版本，并报告 v2 的就绪状态 [@copyberry](https://github.com/copyberry) 
  - [#43842](https://github.com/openai/codex/pull/43842) 在 Guardian 派生测试中等待父线程空闲后再回滚 [@copyberry](https://github.com/copyberry) 
  - [#43844](https://github.com/openai/codex/pull/43844) 添加分阶段的企业 OIDC 登录和协调登出机制 [@copyberry](https://github.com/copyberry) 
  - [#43846](https://github.com/openai/codex/pull/43846) 在 `/copy` 选择器中包含已完成的进度说明 [@copyberry](https://github.com/copyberry) 
  - [#43848](https://github.com/openai/codex/pull/43848) 恢复线程时保留运行时的工作空间根目录 [@copyberry](https://github.com/copyberry) 
  - [#43853](https://github.com/openai/codex/pull/43853) 为 MXC 执行请求添加标准权限转换逻辑 [@copyberry](https://github.com/copyberry) 
  - [#43870](https://github.com/openai/codex/pull/43870) 在客户端清理时关闭 MCP 标准错误流读取器 [@copyberry](https://github.com/copyberry) 
  - [#43873](https://github.com/openai/codex/pull/43873) 在代码模式下先处理未定义值，再进行 JSON 序列化 [@copyberry](https://github.com/copyberry) 
  - [#43876](https://github.com/openai/codex/pull/43876) 让 Unix 钩子命令脱离控制终端 [@copyberry](https://github.com/copyberry) 
  - [#43884](https://github.com/openai/codex/pull/43884) 在清理时关闭活动的网络代理连接 [@copyberry](https://github.com/copyberry) 
  - [#43889](https://github.com/openai/codex/pull/43889) 修复对话记录查看器的状态恢复和半页滚动 [@copyberry](https://github.com/copyberry) 
  - [#43894](https://github.com/openai/codex/pull/43894) 在代码模式的工具调度跟踪记录中保留线程标识 [@copyberry](https://github.com/copyberry) 
  - [#43895](https://github.com/openai/codex/pull/43895) 在 ChatGPT HTTP 客户端中保留 `__oailb` 路由 Cookie [@copyberry](https://github.com/copyberry) 
  - [#43897](https://github.com/openai/codex/pull/43897) 缓存模型目录时一并保存提供方和认证身份信息 [@copyberry](https://github.com/copyberry) 
  - [#43900](https://github.com/openai/codex/pull/43900) 将应用工具的刷新结果同步到现有线程 [@copyberry](https://github.com/copyberry) 
  - [#43903](https://github.com/openai/codex/pull/43903) 将 Windows 拒绝读取规则的通配符扫描规划逻辑提取到协议层 [@copyberry](https://github.com/copyberry) 
  - [#43906](https://github.com/openai/codex/pull/43906) 按当前提供方和认证身份限定模型目录缓存的范围 [@copyberry](https://github.com/copyberry) 
  - [#43907](https://github.com/openai/codex/pull/43907) 在过滤和回放过程中保留 shell 快照中完整的导出内容 [@copyberry](https://github.com/copyberry) 
  - [#43909](https://github.com/openai/codex/pull/43909) 在启用凭据代理时保护 shell 快照 [@copyberry](https://github.com/copyberry) 
  - [#43912](https://github.com/openai/codex/pull/43912) 让 Guardian 审查器继续使用基于摘要的压缩 [@copyberry](https://github.com/copyberry) 
  - [#43913](https://github.com/openai/codex/pull/43913) 为项目指令和文件系统沙盒操作添加跟踪 [@copyberry](https://github.com/copyberry) 
  - [#43915](https://github.com/openai/codex/pull/43915) 移除代码仓库的开发容器配置 [@copyberry](https://github.com/copyberry) 
  - [#43918](https://github.com/openai/codex/pull/43918) 通过 `CodexThread` 提供队列中的事件数量 [@copyberry](https://github.com/copyberry) 
  - [#43921](https://github.com/openai/codex/pull/43921) 在 TUI 状态行中流式显示推理摘要 [@copyberry](https://github.com/copyberry) 
  - [#43925](https://github.com/openai/codex/pull/43925) 支持取消原生用户验证 RPC [@copyberry](https://github.com/copyberry) 
  - [#43927](https://github.com/openai/codex/pull/43927) 将状态数据库中的线程产物重命名为附件 [@copyberry](https://github.com/copyberry) 
  - [#43930](https://github.com/openai/codex/pull/43930) 避免因无关的代理端口变更而配置 Windows 沙盒 [@copyberry](https://github.com/copyberry) 
  - [#43934](https://github.com/openai/codex/pull/43934) 在 TUI 中跟踪语音会话生命周期指标 [@copyberry](https://github.com/copyberry) 
  - [#43936](https://github.com/openai/codex/pull/43936) 提高子智能体和统一执行测试夹具的稳定性 [@copyberry](https://github.com/copyberry) 
  - [#43937](https://github.com/openai/codex/pull/43937) 为 TUI 启动指标添加终端和多路复用器类别标签 [@copyberry](https://github.com/copyberry) 
  - [#43939](https://github.com/openai/codex/pull/43939) 添加用于处理执行器上下文中文件系统权限的辅助函数 [@copyberry](https://github.com/copyberry) 
  - [#43942](https://github.com/openai/codex/pull/43942) 显示工作树所有者信息，并支持确认后删除工作树 [@copyberry](https://github.com/copyberry) 
  - [#43943](https://github.com/openai/codex/pull/43943) 根据主机关闭期间的准入状态决定是否接受新轮次 [@copyberry](https://github.com/copyberry) 
  - [#43947](https://github.com/openai/codex/pull/43947) 在过期的 OAuth 令牌无法刷新时提示需要重新连接 MCP [@copyberry](https://github.com/copyberry) 
  - [#43948](https://github.com/openai/codex/pull/43948) 在 doctor 中显示已配置的 app-server 更新程序设置 [@copyberry](https://github.com/copyberry) 
  - [#43949](https://github.com/openai/codex/pull/43949) 在状态运行时中支持以事务方式修改线程附件 [@copyberry](https://github.com/copyberry) 
  - [#43950](https://github.com/openai/codex/pull/43950) 让 app-server 线程 RPC 保持活动状态，直到委派的工作完成 [@copyberry](https://github.com/copyberry) 
  - [#43953](https://github.com/openai/codex/pull/43953) 在图像生成分析数据中保留每张图像的生成 ID [@copyberry](https://github.com/copyberry) 
  - [#43954](https://github.com/openai/codex/pull/43954) 缓存受保护的 shell 快照，并加强快照采集后的清理 [@copyberry](https://github.com/copyberry) 
  - [#43956](https://github.com/openai/codex/pull/43956) 将 TUI 线程能力测试的栈大小增至 12 MiB [@copyberry](https://github.com/copyberry) 
  - [#43959](https://github.com/openai/codex/pull/43959) 在平滑关闭期间限制 app-server 接受新任务 [@copyberry](https://github.com/copyberry) 
  - [#43961](https://github.com/openai/codex/pull/43961) 在协议错误消息中使用弯撇号 [@copyberry](https://github.com/copyberry) 
  - [#43966](https://github.com/openai/codex/pull/43966) 在旧版历史记录测试中，为恢复操作的 Future 在堆上分配内存 [@copyberry](https://github.com/copyberry) 
  - [#43983](https://github.com/openai/codex/pull/43983) 在 macOS 发行版中打包已签名的语音资源 [@copyberry](https://github.com/copyberry) 
  - [#43994](https://github.com/openai/codex/pull/43994) 切换线程时清除过时的对话记录 [@copyberry](https://github.com/copyberry) 
  - [#44002](https://github.com/openai/codex/pull/44002) 封装已执行工具调用的元数据记录逻辑 [@copyberry](https://github.com/copyberry) 
  - [#44025](https://github.com/openai/codex/pull/44025) 在构建支持语音的 macOS 发行版之前刷新工作空间锁文件 [@copyberry](https://github.com/copyberry) 
  - [#44027](https://github.com/openai/codex/pull/44027) 在智能体概览的后台任务中支持图像附件 [@copyberry](https://github.com/copyberry) 
  - [#44028](https://github.com/openai/codex/pull/44028) 为 Amazon Bedrock 添加 AWS 凭据导出命令 [@copyberry](https://github.com/copyberry) 
  - [#44032](https://github.com/openai/codex/pull/44032) 根据代码仓库中的 app-server 模式定义生成 Python SDK 类型 [@copyberry](https://github.com/copyberry) 
  - [#44038](https://github.com/openai/codex/pull/44038) 在凭据代理和 shell 快照中处理复制的凭据 [@copyberry](https://github.com/copyberry) 
  - [#44040](https://github.com/openai/codex/pull/44040) 加强 shell 快照及其回放过程中的凭据保护 [@copyberry](https://github.com/copyberry) 
  - [#44043](https://github.com/openai/codex/pull/44043) 在线程派生 API 中统一使用 `StartThreadOptions` [@copyberry](https://github.com/copyberry) 
  - [#44049](https://github.com/openai/codex/pull/44049) 提取凭据代理的环境和注册表辅助函数 [@copyberry](https://github.com/copyberry) 
  - [#44053](https://github.com/openai/codex/pull/44053) 使用构建出的 CLI 和已安装的运行时测试 Python SDK [@copyberry](https://github.com/copyberry) 
  - [#44055](https://github.com/openai/codex/pull/44055) 仅在运行时可用时发布 Python SDK，并验证 PyPI 文件 [@copyberry](https://github.com/copyberry) 
  - [#44056](https://github.com/openai/codex/pull/44056) 为网络代理添加可配置的凭据提供方 [@copyberry](https://github.com/copyberry) 
  - [#44060](https://github.com/openai/codex/pull/44060) 将 Guardian 的操作审查上限提高到 200,000 字节 [@copyberry](https://github.com/copyberry) 
  - [#44061](https://github.com/openai/codex/pull/44061) 在发布运行时之前构建 Python SDK 产物 [@copyberry](https://github.com/copyberry) 
  - [#44062](https://github.com/openai/codex/pull/44062) 修复语音运行时发行版的构建和打包 [@copyberry](https://github.com/copyberry) 
  - [#44066](https://github.com/openai/codex/pull/44066) 将已配置的凭据代理机制扩展到嵌入式别名 [@copyberry](https://github.com/copyberry) 
  - [#44067](https://github.com/openai/codex/pull/44067) 在 CLI 稳定版发布后发布 Python 软件包 [@copyberry](https://github.com/copyberry) 
  - [#44068](https://github.com/openai/codex/pull/44068) 在过滤环境变量时保留凭据代理的目标地址 [@copyberry](https://github.com/copyberry) 
  - [#44070](https://github.com/openai/codex/pull/44070) 拒绝音频载荷为空的数据 URL [@copyberry](https://github.com/copyberry) 
  - [#44072](https://github.com/openai/codex/pull/44072) 在 shell 快照中支持已配置的凭据提供方 [@copyberry](https://github.com/copyberry) 
  - [#44077](https://github.com/openai/codex/pull/44077) 重构凭据代理的隧道协议检测逻辑 [@copyberry](https://github.com/copyberry) 
  - [#44080](https://github.com/openai/codex/pull/44080) 在打包前将暂存的 macOS 语音运行时设为可写 [@copyberry](https://github.com/copyberry) 
  - [#44084](https://github.com/openai/codex/pull/44084) 在 Python SDK 中提供历史记录选择和逐轮选项 [@copyberry](https://github.com/copyberry) 
  - [#44086](https://github.com/openai/codex/pull/44086) 在 Python SDK 中添加对不受信任的外部消息的支持 [@copyberry](https://github.com/copyberry) 
  - [#44089](https://github.com/openai/codex/pull/44089) 支持在明文 HTTP 隧道中使用凭据代理 [@copyberry](https://github.com/copyberry) 
  - [#44101](https://github.com/openai/codex/pull/44101) 在 macOS 发行版打包过程中处理空的语音参数 [@copyberry](https://github.com/copyberry) 
  - [#44121](https://github.com/openai/codex/pull/44121) 在缓存的服务器保持休眠时复用 MCP 绑定 [@copyberry](https://github.com/copyberry) 
  - [#44138](https://github.com/openai/codex/pull/44138) 在线程写入器处于活动状态时协调会话日志压缩 [@copyberry](https://github.com/copyberry) 
  - [#44164](https://github.com/openai/codex/pull/44164) 添加 Guardian 上下文开销和请求 Token 数量的遥测数据 [@copyberry](https://github.com/copyberry) 
  - [#44166](https://github.com/openai/codex/pull/44166) 对 Guardian 上下文实施总预算限制 [@copyberry](https://github.com/copyberry) 
  - [#44175](https://github.com/openai/codex/pull/44175) 以 JSONL 格式将压缩的会话日志附加到诊断报告 [@copyberry](https://github.com/copyberry) 
  - [#44176](https://github.com/openai/codex/pull/44176) 减少 TUI 在会话切换期间的栈空间用量 [@copyberry](https://github.com/copyberry) 
  - [#44181](https://github.com/openai/codex/pull/44181) 为 Guardian 上下文指标显式设置直方图分桶 [@copyberry](https://github.com/copyberry) 
  - [#44183](https://github.com/openai/codex/pull/44183) 在会话启动被取消时释放持久化写入器 [@copyberry](https://github.com/copyberry) 
  - [#44198](https://github.com/openai/codex/pull/44198) 在编辑器显示闪烁特效时保留语音指示器的样式 [@copyberry](https://github.com/copyberry) 
  - [#44200](https://github.com/openai/codex/pull/44200) 在构建模型上下文时使用已记录的步骤设置 [@copyberry](https://github.com/copyberry) 
  - [#44202](https://github.com/openai/codex/pull/44202) 在扩展程序的上下文中使用为该步骤记录的模型设置 [@copyberry](https://github.com/copyberry) 
  - [#44207](https://github.com/openai/codex/pull/44207) 测量 exec-server 请求的总耗时，包括排队时间 [@copyberry](https://github.com/copyberry) 
  - [#44226](https://github.com/openai/codex/pull/44226) 遇到无法搜索的压缩会话日志时继续搜索其他日志 [@copyberry](https://github.com/copyberry) 
  - [#44227](https://github.com/openai/codex/pull/44227) 将 Guardian 审查策略提取到专用 crate [@copyberry](https://github.com/copyberry) 
  - [#44238](https://github.com/openai/codex/pull/44238) 修复 MCP 引导式提取的取消逻辑，并在重新连接时重置状态 [@copyberry](https://github.com/copyberry) 
  - [#44241](https://github.com/openai/codex/pull/44241) 处理不同配置层之间的凭据提供方来源重映射 [@copyberry](https://github.com/copyberry) 
  - [#44242](https://github.com/openai/codex/pull/44242) 在规划和执行工具调用时使用已记录的步骤设置 [@copyberry](https://github.com/copyberry) 
  - [#44243](https://github.com/openai/codex/pull/44243) 记录对话历史时使用发起该轮对话的模型 [@copyberry](https://github.com/copyberry) 
  - [#44248](https://github.com/openai/codex/pull/44248) 在恢复和派生线程时保留工具输出的截断预算 [@copyberry](https://github.com/copyberry) 
  - [#44249](https://github.com/openai/codex/pull/44249) 根据接收图像的模型规范化图像细节级别 [@copyberry](https://github.com/copyberry) 
  - [#44250](https://github.com/openai/codex/pull/44250) 移除已停用模型的条目，并保留迁移提示 [@copyberry](https://github.com/copyberry) 
  - [#44252](https://github.com/openai/codex/pull/44252) 将 Guardian 的同步调度逻辑移入审查器扩展程序 [@copyberry](https://github.com/copyberry) 
  - [#44255](https://github.com/openai/codex/pull/44255) 对支持流式远程压缩的提供方始终使用该方式 [@copyberry](https://github.com/copyberry) 
  - [#44259](https://github.com/openai/codex/pull/44259) 移除 Windows 上的 `/sandbox-add-read-dir` 斜杠命令 [@copyberry](https://github.com/copyberry) 
  - [#44273](https://github.com/openai/codex/pull/44273) 移除已不再使用的旧版远程压缩实现 [@copyberry](https://github.com/copyberry) 
  - [#44276](https://github.com/openai/codex/pull/44276) 避免在轮次恢复期间重复更新推理强度 [@copyberry](https://github.com/copyberry) 
  - [#44277](https://github.com/openai/codex/pull/44277) 向模型提供环境启动失败的原因 [@copyberry](https://github.com/copyberry) 
  - [#44281](https://github.com/openai/codex/pull/44281) 对 Guardian 审查的完整请求实施预算限制 [@copyberry](https://github.com/copyberry) 
  - [#44283](https://github.com/openai/codex/pull/44283) 在托管守护进程关闭前持久化已加载的线程 [@copyberry](https://github.com/copyberry) 
  - [#44284](https://github.com/openai/codex/pull/44284) 为 Windows 系统配置命名空间添加遥测 [@copyberry](https://github.com/copyberry) 
  - [#44285](https://github.com/openai/codex/pull/44285) 在回放和早期回滚时保留预热阶段的推理强度 [@copyberry](https://github.com/copyberry) 
  - [#44286](https://github.com/openai/codex/pull/44286) 阻止通过 WSL 互操作机制逃逸受限文件系统沙盒 [@copyberry](https://github.com/copyberry) 
  - [#44288](https://github.com/openai/codex/pull/44288) 防止命令钩子因标准输入阻塞而挂起 [@copyberry](https://github.com/copyberry) 
  - [#44289](https://github.com/openai/codex/pull/44289) 扩展 MXC 卷授权并解析拒绝规则中的通配符模式 [@copyberry](https://github.com/copyberry) 
  - [#44290](https://github.com/openai/codex/pull/44290) 允许通过 `update_goal` 按用户要求暂停目标 [@copyberry](https://github.com/copyberry) 
  - [#44293](https://github.com/openai/codex/pull/44293) 对异步 Guardian 分类器的完整输入实施预算限制 [@copyberry](https://github.com/copyberry) 
  - [#44297](https://github.com/openai/codex/pull/44297) 将钩子管道 I/O 超时测试与 shell 启动文件隔离 [@copyberry](https://github.com/copyberry) 
  - [#44298](https://github.com/openai/codex/pull/44298) 为 Guardian 和记忆请求设置轮次触发条件 [@copyberry](https://github.com/copyberry) 
  - [#44299](https://github.com/openai/codex/pull/44299) 在托管守护进程关闭时记录可供恢复的候选线程 [@copyberry](https://github.com/copyberry) 
  - [#44307](https://github.com/openai/codex/pull/44307) 提供预先配置的 macOS CLI 候选发行版，供用户主动启用 [@copyberry](https://github.com/copyberry) 
  - [#44311](https://github.com/openai/codex/pull/44311) 远程控制遵循共享的 Retry-After 重试时间 [@copyberry](https://github.com/copyberry) 
  - [#44314](https://github.com/openai/codex/pull/44314) 在托管守护进程重启时恢复已保存的线程 [@copyberry](https://github.com/copyberry) 
  - [#44318](https://github.com/openai/codex/pull/44318) 允许托管的 Codex Apps 独立选择启用 MCP 协议 [@copyberry](https://github.com/copyberry) 
  - [#44320](https://github.com/openai/codex/pull/44320) 连续三个自动继续执行的轮次均为空时，将目标标记为受阻 [@copyberry](https://github.com/copyberry) 
  - [#44325](https://github.com/openai/codex/pull/44325) 在上传响应中返回提示词的哈希值 [@copyberry](https://github.com/copyberry) 
  - [#44327](https://github.com/openai/codex/pull/44327) 防止在 Windows 沙盒中对文件系统根目录设置拒绝读取规则 [@copyberry](https://github.com/copyberry) 
  - [#44328](https://github.com/openai/codex/pull/44328) 接受新提示词时清除 TUI 中待回答的问题 [@copyberry](https://github.com/copyberry) 
  - [#44330](https://github.com/openai/codex/pull/44330) 在状态运行时中支持分页列出线程附件 [@copyberry](https://github.com/copyberry) 
  - [#44331](https://github.com/openai/codex/pull/44331) 在实验性功能中提供语音对话选项 [@copyberry](https://github.com/copyberry) 
  - [#44332](https://github.com/openai/codex/pull/44332) 在线程设置中持久化已禁用插件的 ID [@copyberry](https://github.com/copyberry) 
  - [#44336](https://github.com/openai/codex/pull/44336) 支持为已执行的工具调用记录有大小上限的工具结果元数据 [@copyberry](https://github.com/copyberry) 
  - [#44337](https://github.com/openai/codex/pull/44337) 在共享服务器上归档任务后返回智能体指挥中心 [@copyberry](https://github.com/copyberry) 
  - [#44341](https://github.com/openai/codex/pull/44341) 将远程控制会话绑定到建立会话时的认证身份 [@copyberry](https://github.com/copyberry) 
  - [#44344](https://github.com/openai/codex/pull/44344) 在智能体概览中按向右方向键打开任务 [@copyberry](https://github.com/copyberry) 
  - [#44346](https://github.com/openai/codex/pull/44346) 在 MCP 工具调用的后续处理中支持原生验证 [@copyberry](https://github.com/copyberry) 
  - [#44349](https://github.com/openai/codex/pull/44349) 在会话启动钩子中区分派生会话 [@copyberry](https://github.com/copyberry) 
  - [#44350](https://github.com/openai/codex/pull/44350) 添加线程附件操作，并协调相关的删除操作 [@copyberry](https://github.com/copyberry) 
  - [#44352](https://github.com/openai/codex/pull/44352) 从 Guardian 审查分析数据中移除含路径的字段 [@copyberry](https://github.com/copyberry) 
  - [#44354](https://github.com/openai/codex/pull/44354) 提取 TUI 中共用的底部提示换行逻辑 [@copyberry](https://github.com/copyberry) 
  - [#44359](https://github.com/openai/codex/pull/44359) 在 MCP 状态快照中报告 OAuth 身份验证失败 [@copyberry](https://github.com/copyberry) 
  - [#44360](https://github.com/openai/codex/pull/44360) 按 Escape 键时将焦点移回智能体概览的编辑器 [@copyberry](https://github.com/copyberry) 
  - [#44377](https://github.com/openai/codex/pull/44377) 更新派生线程的钩子测试，使其使用 `StartThreadOptions` [@copyberry](https://github.com/copyberry) 
  - [#44392](https://github.com/openai/codex/pull/44392) 支持用户为 OpenAI API 密钥主动启用模型发现功能 [@copyberry](https://github.com/copyberry) 
  - [#44400](https://github.com/openai/codex/pull/44400) 让 Python SDK 的轮次订阅从订阅接入时开始接收事件 [@copyberry](https://github.com/copyberry) 
  - [#44424](https://github.com/openai/codex/pull/44424) 在智能体概览中添加隐藏任务的快捷键 [@copyberry](https://github.com/copyberry) 
  - [#44433](https://github.com/openai/codex/pull/44433) 在智能体概览中添加归档和删除操作 [@copyberry](https://github.com/copyberry) 
  - [#44472](https://github.com/openai/codex/pull/44472) 改进代码模式对工具调用完整性的跟踪 [@copyberry](https://github.com/copyberry) 
  - [#44482](https://github.com/openai/codex/pull/44482) 改进 Guardian 的重试机制和审查失败报告 [@copyberry](https://github.com/copyberry) 
  - [#44487](https://github.com/openai/codex/pull/44487) 在轮次开始前压缩失败时保留收到的提示词 [@copyberry](https://github.com/copyberry) 
  - [#44489](https://github.com/openai/codex/pull/44489) 在认证身份的归属发生变化时重置缓存的 WebSocket 状态 [@copyberry](https://github.com/copyberry) 
  - [#44492](https://github.com/openai/codex/pull/44492) 区分 HTTP 配额错误和速率限制 [@copyberry](https://github.com/copyberry) 
  - [#44493](https://github.com/openai/codex/pull/44493) 分别限制 MCP 描述和 Guardian 操作 JSON 的大小 [@copyberry](https://github.com/copyberry) 
  - [#44521](https://github.com/openai/codex/pull/44521) 将会话隔离与子智能体归属判定解耦 [@copyberry](https://github.com/copyberry) 
  - [#44523](https://github.com/openai/codex/pull/44523) 限制 app-server 标准输入输出的关闭等待时间，并在 Unix 上平滑处理 SIGTERM [@copyberry](https://github.com/copyberry) 
  - [#44536](https://github.com/openai/codex/pull/44536) 将 Guardian 审查器的设置和执行逻辑移入审查器 crate [@copyberry](https://github.com/copyberry) 
  - [#44544](https://github.com/openai/codex/pull/44544) 将 Guardian 的报告和拒绝统计逻辑移入扩展程序 [@copyberry](https://github.com/copyberry) 
  - [#44548](https://github.com/openai/codex/pull/44548) 支持按 MIME 类型筛选 Codex Apps 的资源列表 [@copyberry](https://github.com/copyberry) 
  - [#44564](https://github.com/openai/codex/pull/44564) 添加用于访问已存储线程附件的 app-server API [@copyberry](https://github.com/copyberry) 
  - [#44569](https://github.com/openai/codex/pull/44569) 在 Guardian 审批审查中保留完整操作 [@copyberry](https://github.com/copyberry) 
  - [#44570](https://github.com/openai/codex/pull/44570) 在为请求分配预算之前保留 Guardian 的授权依据 [@copyberry](https://github.com/copyberry) 
  - [#44571](https://github.com/openai/codex/pull/44571) 允许扩展程序为每个 HTTP 服务器选择 MCP 协议模式 [@copyberry](https://github.com/copyberry) 
  - [#44574](https://github.com/openai/codex/pull/44574) 在 Guardian 审查中使用已记录的操作设置 [@copyberry](https://github.com/copyberry) 
  - [#44575](https://github.com/openai/codex/pull/44575) 将网络审批审查关联到发起请求的执行过程 [@copyberry](https://github.com/copyberry) 
  - [#44580](https://github.com/openai/codex/pull/44580) 在 MXC 中支持使用符号 `:root` 的文件系统策略 [@copyberry](https://github.com/copyberry) 
  - [#44586](https://github.com/openai/codex/pull/44586) 从技能调用分析事件中移除 `repo_url` [@copyberry](https://github.com/copyberry) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.155.0) 

<a name="section-107"></a>

###   Codex App  26.911   

### 性能改进与问题修复

  - 修复了使用返回功能时会卡在设置页和聊天页之间的问题。 
  - 应用启动或窗口重新加载后，配置警告会继续显示。 
  - 改进了回答 Codex 提问时输入框的焦点处理和对齐方式。 

<a name="section-108"></a>

###   GPT-5.3-Codex-Spark 已弃用   

GPT-5.3-Codex-Spark 已于 2026 年 9 月 14 日弃用。ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序均已停止提供该模型的研究预览版。

请改用[推荐模型](models.md#recommended-models)中的一款，并更新所有指定了 `gpt-5.3-codex-spark` 的已保存配置、自定义智能体和脚本。

如果您希望在使用受支持的模型时获得更快的响应，请参阅[快速模式](agent-configuration/speed.md#fast-mode)。

<a name="section-109"></a>

###   ChatGPT、ChatGPT 工作和 Codex 将于 10 月 14 日下线 GPT-5.5   

2026 年 10 月 14 日，ChatGPT、ChatGPT 工作和 Codex 将下线 GPT-5.5。此次下线涉及所有套餐，包括个人套餐以及 Business、Enterprise 和 Edu 套餐。OpenAI API 不受此次下线影响。

如果您使用 ChatGPT 账号登录 Codex，请根据您的套餐和客户端选择可用的替代模型。有关迁移说明，请参阅 [GPT-5.5 下线说明](models.md#gpt-55-retirement)。

如果工作空间默认设置、已保存的模型设置、托管配置、自定义智能体、计划任务或脚本中仍指定了 `gpt-5.5`，请更新相应项目。

有关迁移说明，请参阅 [GPT-5.5 下线说明](models.md#gpt-55-retirement)和[工作空间中的可用模型](enterprise/workspace-model-availability.md#prepare-for-the-gpt-55-retirement)。

<a name="section-110"></a>

###   通过智能伙伴快速对话，在 Windows 上分享应用窗口快照  26.908   

<a name="section-111"></a>

### 工作时随时聊天

在其他应用中工作时，您也可以随时与 ChatGPT 聊天。在 macOS 和 Windows 版 ChatGPT 桌面应用中，您现在可以在智能伙伴的悬浮控件中输入消息，按 Enter 发送。使用 `@` 添加上下文，使用 `$` 选择技能。选择铃铛图标可查看各个对话的进展，再选择其中一个即可打开完整对话。

在设置 > 智能伙伴中，您可以选择一个伙伴，也可以只显示控件。在 macOS 上按 Option+Space，在 Windows 上按 Windows+Alt+P，即可显示控件并将光标移到快速对话输入框。再次按下快捷键，快速对话仍会保持打开状态。要更改显示智能伙伴的快捷键，请前往设置 > 键盘快捷键。要隐藏控件，请选择隐藏智能伙伴，此选项位于命令菜单或设置 > 智能伙伴中。

在 macOS 上，您还可以将应用窗口快照发送到悬浮控件。请让 ChatGPT 主窗口保持在后台，并选择自动作为应用窗口快照发送目标。

详细了解[智能伙伴](pets.md)。

<a name="section-112"></a>

### 在 Windows 上分享应用窗口

Windows 版 ChatGPT 桌面应用现已支持[应用窗口快照](appshots.md)。同时按下左右两个 Alt 键，即可将最前方的应用窗口以快照形式分享给 ChatGPT，然后提问或描述您想做什么。快照包含该窗口的屏幕截图以及能从窗口中获取的文本。您可以在设置中自定义快捷键，并选择将快照发送到哪个聊天。

<a name="section-113"></a>

### 其他改进和问题修复

  - 您可以直接从对话的来源面板打开文件，也可以下载 ChatGPT 无法预览的文件。 
  - 将 [Codex Micro](features/codex-micro.md) 的某个按键设为插入文本，即可在当前提示词中插入您自己准备的常用文本，而不会发送提示词。 
  - 您可以在设置中将智能伙伴恢复为默认大小。更新自定义智能伙伴的图像时，它也会保持在原来的位置。 
  - 切换到其他聊天再返回时，您在回复文本上尚未写完的评论会保留下来。 
  - ChatGPT 听写现在会使用您保存的主要语言设置。 
  - 在完整视图和分屏视图中关闭浏览器标签页时，标签页宽度和滚动位置现在更稳定。 

<a name="section-114"></a>

###   Codex CLI 0.154.0   

````
$ npm install -g @openai/codex@0.154.0
````

查看详情  

## 新功能

  - GPT-6-Astra 现已加入模型选择器和 Amazon Bedrock 目录。（[#42879](https://github.com/openai/codex/pull/42879)、[#42619](https://github.com/openai/codex/pull/42619)） 
  - 借助实验性工作树支持，您可以使用 `--worktree` 或 `/worktree` 为新建或派生的会话创建独立的检出目录，之后还可以浏览和恢复这些会话。（[#42652](https://github.com/openai/codex/pull/42652)、[#43069](https://github.com/openai/codex/pull/43069)、[#43120](https://github.com/openai/codex/pull/43120)、[#43286](https://github.com/openai/codex/pull/43286)） 
  - 在 Codex 继续工作时，您可以直接在问题下选择建议答案或输入自己的回答，同时保留主输入框中的草稿。（[#42891](https://github.com/openai/codex/pull/42891)、[#42894](https://github.com/openai/codex/pull/42894)、[#42897](https://github.com/openai/codex/pull/42897)） 
  - Windows 会话现在可以共享后台 Codex 服务器，并支持守护进程生命周期管理命令和托管更新。（[#42405](https://github.com/openai/codex/pull/42405)、[#42392](https://github.com/openai/codex/pull/42392)） 
  - Vim 编辑新增 `R` 替换模式，支持撤销，也可以按句点键（.）重复上一次更改。旧版终端现在也能更可靠地处理 Escape 键输入。（[#42194](https://github.com/openai/codex/pull/42194)、[#42584](https://github.com/openai/codex/pull/42584)） 
  - 将回复复制到富文本应用时会保留格式，`/copy` 还可以复制状态输出或单个会话字段。（[#42847](https://github.com/openai/codex/pull/42847)、[#43055](https://github.com/openai/codex/pull/43055)） 

## 问题修复

  - 现有会话可以识别新安装的插件工具，并在插件通过外部进程升级或回滚后刷新技能和钩子。（[#42284](https://github.com/openai/codex/pull/42284)、[#42593](https://github.com/openai/codex/pull/42593)、[#42990](https://github.com/openai/codex/pull/42990)） 
  - MCP 连接会协调 OAuth 令牌的刷新。刷新失败时会显示登录验证请求，不会自动重放被拒绝的工具调用。（[#42413](https://github.com/openai/codex/pull/42413)、[#42552](https://github.com/openai/codex/pull/42552)） 
  - 启动时，只有在工作空间获得信任后才允许运行由它控制的辅助程序。macOS 沙盒会阻止终端输入注入。（[#42324](https://github.com/openai/codex/pull/42324)、[#42590](https://github.com/openai/codex/pull/42590)） 
  - 远程恢复和派生操作会保留已保存的权限。除非显式覆盖，否则新建和派生的会话都会使用服务器的默认模型设置。（[#43330](https://github.com/openai/codex/pull/43330)、[#43177](https://github.com/openai/codex/pull/43177)、[#43355](https://github.com/openai/codex/pull/43355)） 
  - 恢复已在其他应用中打开的对话时，现在会显示只读对话记录，并提供重试选项，同时保留您的草稿。（[#43253](https://github.com/openai/codex/pull/43253)） 
  - 自动审批审查现在能在上下文压缩后更完整地保留授权信息，并拒绝因用户的新指令或回答而失效的审批。（[#42844](https://github.com/openai/codex/pull/42844)、[#42852](https://github.com/openai/codex/pull/42852)、[#43442](https://github.com/openai/codex/pull/43442)） 

## 文档

  - 更新了内置的 OpenAI Docs 技能，补充了 GPT-6-Astra 的迁移指南、兼容性说明和提示词编写建议。（[#42931](https://github.com/openai/codex/pull/42931)） 

## 维护

  - 已移除先前弃用的 `codex mcp-server` 入口。（[#42993](https://github.com/openai/codex/pull/42993)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.154.0](https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.154.0)

  - [#42188](https://github.com/openai/codex/pull/42188) 修正 npm 打包文档中的标点 [@copyberry](https://github.com/copyberry) 
  - [#42192](https://github.com/openai/codex/pull/42192) 对不带路径的 macOS MCP 命令使用原生进程启动方式 [@copyberry](https://github.com/copyberry) 
  - [#42194](https://github.com/openai/codex/pull/42194) 为 TUI 编辑器添加 Vim 替换模式 [@copyberry](https://github.com/copyberry) 
  - [#42196](https://github.com/openai/codex/pull/42196) 添加托管工作树创建功能 [@copyberry](https://github.com/copyberry) 
  - [#42199](https://github.com/openai/codex/pull/42199) 重构共享的 TUI 输入路由 [@copyberry](https://github.com/copyberry) 
  - [#42202](https://github.com/openai/codex/pull/42202) 将 TUI 偏好设置与服务器配置分离 [@copyberry](https://github.com/copyberry) 
  - [#42204](https://github.com/openai/codex/pull/42204) 添加 macOS 语音运行时投影 [@copyberry](https://github.com/copyberry) 
  - [#42207](https://github.com/openai/codex/pull/42207) 在线程关闭期间重试 TUI 重连 [@copyberry](https://github.com/copyberry) 
  - [#42208](https://github.com/openai/codex/pull/42208) 添加 GNU Linux 语音运行时准备流程 [@copyberry](https://github.com/copyberry) 
  - [#42209](https://github.com/openai/codex/pull/42209) 添加 Windows 语音运行时准备流程 [@copyberry](https://github.com/copyberry) 
  - [#42247](https://github.com/openai/codex/pull/42247) 跟踪历史笔记中的线程提示结果 [@copyberry](https://github.com/copyberry) 
  - [#42256](https://github.com/openai/codex/pull/42256) 在用户审批模式下跳过 Guardian 评分 [@copyberry](https://github.com/copyberry) 
  - [#42270](https://github.com/openai/codex/pull/42270) 在环境信息中报告 exec-server 的发布版本 [@copyberry](https://github.com/copyberry) 
  - [#42284](https://github.com/openai/codex/pull/42284) 在外部进程更改插件版本后刷新插件技能 [@copyberry](https://github.com/copyberry) 
  - [#42288](https://github.com/openai/codex/pull/42288) 从 Ubuntu 快照获取 rules_rs 的 zlib 软件包 [@copyberry](https://github.com/copyberry) 
  - [#42290](https://github.com/openai/codex/pull/42290) 扩大 Guardian 历史记录对恢复和回滚操作的覆盖范围 [@copyberry](https://github.com/copyberry) 
  - [#42293](https://github.com/openai/codex/pull/42293) 在压缩历史记录时保留已验证的回答 [@copyberry](https://github.com/copyberry) 
  - [#42298](https://github.com/openai/codex/pull/42298) 回滚引导消息时保留此前留存的回答 [@copyberry](https://github.com/copyberry) 
  - [#42306](https://github.com/openai/codex/pull/42306) 提高已分离的 exec-server 会话恢复测试的稳定性 [@copyberry](https://github.com/copyberry) 
  - [#42309](https://github.com/openai/codex/pull/42309) 将 Windows 沙盒预配与 ACL 刷新分离 [@copyberry](https://github.com/copyberry) 
  - [#42314](https://github.com/openai/codex/pull/42314) 在权限审批请求中保留目标平台原生格式的 cwd [@copyberry](https://github.com/copyberry) 
  - [#42316](https://github.com/openai/codex/pull/42316) 重构 exec-server 启动过程中的 Future [@copyberry](https://github.com/copyberry) 
  - [#42318](https://github.com/openai/codex/pull/42318) 支持打包后的托管 Codex 二进制文件路径 [@copyberry](https://github.com/copyberry) 
  - [#42319](https://github.com/openai/codex/pull/42319) 在 TUI 中实时显示上下文压缩状态 [@copyberry](https://github.com/copyberry) 
  - [#42320](https://github.com/openai/codex/pull/42320) 支持配置 app-server 的线程卸载延迟 [@copyberry](https://github.com/copyberry) 
  - [#42324](https://github.com/openai/codex/pull/42324) 在工作空间获得信任之前避免执行 PATH 中的辅助程序 [@copyberry](https://github.com/copyberry) 
  - [#42325](https://github.com/openai/codex/pull/42325) 在重放过程中直接渲染已完成的助手消息 [@copyberry](https://github.com/copyberry) 
  - [#42326](https://github.com/openai/codex/pull/42326) 加固 Windows 控制套接字的会合机制 [@copyberry](https://github.com/copyberry) 
  - [#42328](https://github.com/openai/codex/pull/42328) 支持持久保存推理配置的更新 [@copyberry](https://github.com/copyberry) 
  - [#42330](https://github.com/openai/codex/pull/42330) 防止 Windows 沙盒二进制文件因权限继承而变得可写 [@copyberry](https://github.com/copyberry) 
  - [#42332](https://github.com/openai/codex/pull/42332) 将准备好的运行时与语音宿主程序一起打包 [@copyberry](https://github.com/copyberry) 
  - [#42334](https://github.com/openai/codex/pull/42334) 添加 Windows 沙盒预配协议 [@copyberry](https://github.com/copyberry) 
  - [#42337](https://github.com/openai/codex/pull/42337) 添加支持身份验证的 Windows 沙盒预配客户端 [@copyberry](https://github.com/copyberry) 
  - [#42341](https://github.com/openai/codex/pull/42341) 添加 Windows 沙盒服务生命周期管理的基础框架 [@copyberry](https://github.com/copyberry) 
  - [#42342](https://github.com/openai/codex/pull/42342) 加强 Windows 沙盒预配流程中的文件处理安全性 [@copyberry](https://github.com/copyberry) 
  - [#42344](https://github.com/openai/codex/pull/42344) 为 Windows 沙盒预配准备托管策略验证 [@copyberry](https://github.com/copyberry) 
  - [#42348](https://github.com/openai/codex/pull/42348) 添加 Windows 沙盒客户端身份验证 [@copyberry](https://github.com/copyberry) 
  - [#42351](https://github.com/openai/codex/pull/42351) 启用带身份验证的 Windows 沙盒预配 [@copyberry](https://github.com/copyberry) 
  - [#42353](https://github.com/openai/codex/pull/42353) 添加实验性 Windows 沙盒服务预配功能 [@copyberry](https://github.com/copyberry) 
  - [#42354](https://github.com/openai/codex/pull/42354) 支持用户异步发送自由格式的消息 [@copyberry](https://github.com/copyberry) 
  - [#42356](https://github.com/openai/codex/pull/42356) 初始化缓冲重放测试消息中的问题 [@copyberry](https://github.com/copyberry) 
  - [#42358](https://github.com/openai/codex/pull/42358) 读取速率限制时一并返回用量功能信息 [@copyberry](https://github.com/copyberry) 
  - [#42364](https://github.com/openai/codex/pull/42364) 支持在 Windows 上平稳关闭守护进程 [@copyberry](https://github.com/copyberry) 
  - [#42366](https://github.com/openai/codex/pull/42366) 列出代码仓库的托管工作树 [@copyberry](https://github.com/copyberry) 
  - [#42369](https://github.com/openai/codex/pull/42369) 让 SQLite 历史记录投影在遇到无效记录后仍能继续处理后续记录 [@copyberry](https://github.com/copyberry) 
  - [#42370](https://github.com/openai/codex/pull/42370) 改进 MCP 服务器启动错误的日志记录 [@copyberry](https://github.com/copyberry) 
  - [#42372](https://github.com/openai/codex/pull/42372) 为 TUI 添加 Luna Reserve 用量的回退机制 [@copyberry](https://github.com/copyberry) 
  - [#42373](https://github.com/openai/codex/pull/42373) 添加带归因信息的 exec 进程生命周期遥测 [@copyberry](https://github.com/copyberry) 
  - [#42374](https://github.com/openai/codex/pull/42374) 将 PID 启动逻辑提取到专用模块 [@copyberry](https://github.com/copyberry) 
  - [#42375](https://github.com/openai/codex/pull/42375) 在卸载应用时清理 Windows 沙盒资源 [@copyberry](https://github.com/copyberry) 
  - [#42377](https://github.com/openai/codex/pull/42377) 使 app-server 实时会话始终可用 [@copyberry](https://github.com/copyberry) 
  - [#42378](https://github.com/openai/codex/pull/42378) 通过统一的 JSON 解码器读取 rollout [@copyberry](https://github.com/copyberry) 
  - [#42380](https://github.com/openai/codex/pull/42380) 要求对因安全机制而暂缓的重试进行确认 [@copyberry](https://github.com/copyberry) 
  - [#42381](https://github.com/openai/codex/pull/42381) 支持在 Windows 上管理 app-server 生命周期 [@copyberry](https://github.com/copyberry) 
  - [#42383](https://github.com/openai/codex/pull/42383) 将 rmcp 更新至 3.2.0 [@copyberry](https://github.com/copyberry) 
  - [#42384](https://github.com/openai/codex/pull/42384) 添加 RMCP OAuth 凭据存储适配器 [@copyberry](https://github.com/copyberry) 
  - [#42385](https://github.com/openai/codex/pull/42385) 支持启用实验性上下文管理功能 [@copyberry](https://github.com/copyberry) 
  - [#42386](https://github.com/openai/codex/pull/42386) 在 app-server 响应中提供已加载的线程环境 [@copyberry](https://github.com/copyberry) 
  - [#42388](https://github.com/openai/codex/pull/42388) 在预配失败后恢复延后处理的环境 [@copyberry](https://github.com/copyberry) 
  - [#42391](https://github.com/openai/codex/pull/42391) 在执行器路径上下文中授权 `apply_patch` [@copyberry](https://github.com/copyberry) 
  - [#42392](https://github.com/openai/codex/pull/42392) 支持在 Windows 上管理守护进程更新 [@copyberry](https://github.com/copyberry) 
  - [#42395](https://github.com/openai/codex/pull/42395) 向命令和轮次元数据提供 Codex 版本 [@copyberry](https://github.com/copyberry) 
  - [#42397](https://github.com/openai/codex/pull/42397) 将职责明确的 TUI 逻辑提取到子模块 [@copyberry](https://github.com/copyberry) 
  - [#42399](https://github.com/openai/codex/pull/42399) 在解决偏离意图错误后保留已恢复的输入 [@copyberry](https://github.com/copyberry) 
  - [#42401](https://github.com/openai/codex/pull/42401) 从 App Server 获取 TUI 支持的协作模式 [@copyberry](https://github.com/copyberry) 
  - [#42403](https://github.com/openai/codex/pull/42403) 提供最近一次被接受的环境就绪报告 [@copyberry](https://github.com/copyberry) 
  - [#42404](https://github.com/openai/codex/pull/42404) 读取语音辅助程序的数据帧时不依赖管道分块边界 [@copyberry](https://github.com/copyberry) 
  - [#42405](https://github.com/openai/codex/pull/42405) 在 Windows 上支持 app-server 守护进程 [@copyberry](https://github.com/copyberry) 
  - [#42406](https://github.com/openai/codex/pull/42406) MCP 启动时遵循用户对插件的明确指定 [@copyberry](https://github.com/copyberry) 
  - [#42408](https://github.com/openai/codex/pull/42408) 增强嵌入式编辑器输入处理的稳健性 [@copyberry](https://github.com/copyberry) 
  - [#42410](https://github.com/openai/codex/pull/42410) 允许审查并继续因偏离意图而暂停的聊天 [@copyberry](https://github.com/copyberry) 
  - [#42413](https://github.com/openai/codex/pull/42413) 启用 MCP 连接之间的 OAuth 令牌协调刷新机制 [@copyberry](https://github.com/copyberry) 
  - [#42417](https://github.com/openai/codex/pull/42417) 提供托管应用的网络要求 [@copyberry](https://github.com/copyberry) 
  - [#42419](https://github.com/openai/codex/pull/42419) 为智能体指挥中心添加会话恢复功能 [@copyberry](https://github.com/copyberry) 
  - [#42422](https://github.com/openai/codex/pull/42422) 在 Guardian 计算机使用评分中遵循模型要求 [@copyberry](https://github.com/copyberry) 
  - [#42425](https://github.com/openai/codex/pull/42425) 从服务器获取 TUI 支持的实验性功能 [@copyberry](https://github.com/copyberry) 
  - [#42428](https://github.com/openai/codex/pull/42428) 在智能体指挥中心使用共享编辑器 [@copyberry](https://github.com/copyberry) 
  - [#42432](https://github.com/openai/codex/pull/42432) 将 TUI 会话恢复选择器的 Future 装箱 [@copyberry](https://github.com/copyberry) 
  - [#42445](https://github.com/openai/codex/pull/42445) 在插件测量分析中包含发起方信息 [@copyberry](https://github.com/copyberry) 
  - [#42451](https://github.com/openai/codex/pull/42451) 按提交 ID 确认待处理的 TUI 引导消息 [@copyberry](https://github.com/copyberry) 
  - [#42453](https://github.com/openai/codex/pull/42453) 从 App Server 获取可用的权限配置方案 [@copyberry](https://github.com/copyberry) 
  - [#42455](https://github.com/openai/codex/pull/42455) 在智能体指挥中心显示实时任务详情 [@copyberry](https://github.com/copyberry) 
  - [#42458](https://github.com/openai/codex/pull/42458) 通过 app-server API 提供线程发起方信息 [@copyberry](https://github.com/copyberry) 
  - [#42529](https://github.com/openai/codex/pull/42529) 注册 Guardian 线程上下文功能标志 [@copyberry](https://github.com/copyberry) 
  - [#42552](https://github.com/openai/codex/pull/42552) 保留工具调用中的 MCP 身份验证质询 [@copyberry](https://github.com/copyberry) 
  - [#42577](https://github.com/openai/codex/pull/42577) 在命令审批中保留目标平台原生路径 [@copyberry](https://github.com/copyberry) 
  - [#42579](https://github.com/openai/codex/pull/42579) 在 Guardian 线程上下文中持久保存已验证的用户回答 [@copyberry](https://github.com/copyberry) 
  - [#42584](https://github.com/openai/codex/pull/42584) 恢复旧版终端对 Vim Escape 键输入的处理 [@copyberry](https://github.com/copyberry) 
  - [#42588](https://github.com/openai/codex/pull/42588) 要求对不兼容的压缩检查点进行 Guardian 审查 [@copyberry](https://github.com/copyberry) 
  - [#42590](https://github.com/openai/codex/pull/42590) 加强 macOS 沙盒对终端输入注入的防护 [@copyberry](https://github.com/copyberry) 
  - [#42593](https://github.com/openai/codex/pull/42593) 在本地安装插件后重新加载用户配置 [@copyberry](https://github.com/copyberry) 
  - [#42596](https://github.com/openai/codex/pull/42596) 记录 Windows 沙盒专用桌面的使用情况 [@copyberry](https://github.com/copyberry) 
  - [#42598](https://github.com/openai/codex/pull/42598) 在服务器状态中报告 MCP 工具发现错误 [@copyberry](https://github.com/copyberry) 
  - [#42602](https://github.com/openai/codex/pull/42602) 弃用分离式审查交付 [@copyberry](https://github.com/copyberry) 
  - [#42603](https://github.com/openai/codex/pull/42603) 在 `codex-otel` 中提供全局指标安装接口 [@copyberry](https://github.com/copyberry) 
  - [#42606](https://github.com/openai/codex/pull/42606) 为远程 exec WebSocket 连接添加对受信任请求头的支持 [@copyberry](https://github.com/copyberry) 
  - [#42607](https://github.com/openai/codex/pull/42607) 将 GPT-6-Astra 添加到内置模型目录 [@copyberry](https://github.com/copyberry) 
  - [#42609](https://github.com/openai/codex/pull/42609) 精简 TUI 启动警告 [@copyberry](https://github.com/copyberry) 
  - [#42619](https://github.com/openai/codex/pull/42619) 将 GPT-6-Astra 添加到 Amazon Bedrock 目录 [@copyberry](https://github.com/copyberry) 
  - [#42623](https://github.com/openai/codex/pull/42623) 使用 exec 服务器的初始化超时限制 Noise 握手时长 [@copyberry](https://github.com/copyberry) 
  - [#42624](https://github.com/openai/codex/pull/42624) 集中管理提示词中的图像细节模式 [@copyberry](https://github.com/copyberry) 
  - [#42631](https://github.com/openai/codex/pull/42631) 在语音宿主程序中初始化随包提供的 GStreamer 运行时 [@copyberry](https://github.com/copyberry) 
  - [#42634](https://github.com/openai/codex/pull/42634) 为 ThreadManager 添加可注入的附件存储 [@copyberry](https://github.com/copyberry) 
  - [#42638](https://github.com/openai/codex/pull/42638) 更新 GPT-6-Astra 快速层级的速度说明 [@copyberry](https://github.com/copyberry) 
  - [#42639](https://github.com/openai/codex/pull/42639) 在已保存的模型默认设置被覆盖时发出警告 [@copyberry](https://github.com/copyberry) 
  - [#42640](https://github.com/openai/codex/pull/42640) 提高 TUI 解析助手消息标记的可靠性 [@copyberry](https://github.com/copyberry) 
  - [#42641](https://github.com/openai/codex/pull/42641) 在全屏覆盖层关闭后恢复内联 TUI [@copyberry](https://github.com/copyberry) 
  - [#42650](https://github.com/openai/codex/pull/42650) 将助手的文件引用渲染为本地链接 [@copyberry](https://github.com/copyberry) 
  - [#42652](https://github.com/openai/codex/pull/42652) 为 `codex exec` 添加托管工作树支持 [@copyberry](https://github.com/copyberry) 
  - [#42654](https://github.com/openai/codex/pull/42654) 将稳定版 exec-server 测试更新为使用 Codex 0.153.1 [@copyberry](https://github.com/copyberry) 
  - [#42657](https://github.com/openai/codex/pull/42657) 在状态测试中使用通用的回退模型名称 [@copyberry](https://github.com/copyberry) 
  - [#42667](https://github.com/openai/codex/pull/42667) 根据 Daybreak 使用资格调整 TUI 中的网络安全请求拒绝提示 [@copyberry](https://github.com/copyberry) 
  - [#42668](https://github.com/openai/codex/pull/42668) 在 stdio 关闭时取消远程控制注册 [@copyberry](https://github.com/copyberry) 
  - [#42671](https://github.com/openai/codex/pull/42671) 在启动替代线程时保留 TUI 会话 [@copyberry](https://github.com/copyberry) 
  - [#42674](https://github.com/openai/codex/pull/42674) 在 TUI 中持久保存服务器公布的实验性功能 [@copyberry](https://github.com/copyberry) 
  - [#42676](https://github.com/openai/codex/pull/42676) 为语音宿主程序添加 WebRTC 协商支持 [@copyberry](https://github.com/copyberry) 
  - [#42677](https://github.com/openai/codex/pull/42677) 缩小异步用户消息指导的适用范围 [@copyberry](https://github.com/copyberry) 
  - [#42682](https://github.com/openai/codex/pull/42682) 修复工作树实验性功能的测试夹具 [@copyberry](https://github.com/copyberry) 
  - [#42716](https://github.com/openai/codex/pull/42716) 在 macOS 上允许 CODEX_HOME 下的受信任符号链接 [@copyberry](https://github.com/copyberry) 
  - [#42718](https://github.com/openai/codex/pull/42718) 通过功能标志控制统一执行的 TTY 支持 [@copyberry](https://github.com/copyberry) 
  - [#42741](https://github.com/openai/codex/pull/42741) 使 TUI 符号链接启动测试兼容 Bazel [@copyberry](https://github.com/copyberry) 
  - [#42744](https://github.com/openai/codex/pull/42744) 遵循模型提供的 Guardian 审查策略 [@copyberry](https://github.com/copyberry) 
  - [#42746](https://github.com/openai/codex/pull/42746) 在进程结束后处理待完成的网络审查 [@copyberry](https://github.com/copyberry) 
  - [#42749](https://github.com/openai/codex/pull/42749) 改进 TUI 中的线程自动命名 [@copyberry](https://github.com/copyberry) 
  - [#42752](https://github.com/openai/codex/pull/42752) 为快速发生的协作者工具事件保留响应 ID [@copyberry](https://github.com/copyberry) 
  - [#42755](https://github.com/openai/codex/pull/42755) 提高交互式 tmux 启动安全测试的稳定性 [@copyberry](https://github.com/copyberry) 
  - [#42758](https://github.com/openai/codex/pull/42758) 将响应票据传递给 Guardian 审查 [@copyberry](https://github.com/copyberry) 
  - [#42762](https://github.com/openai/codex/pull/42762) 在 Guardian 线程上下文中保留用户指令 [@copyberry](https://github.com/copyberry) 
  - [#42767](https://github.com/openai/codex/pull/42767) 避免流式 HTTP 测试中的端口竞争 [@copyberry](https://github.com/copyberry) 
  - [#42770](https://github.com/openai/codex/pull/42770) 在保留的线程上下文中维持原有的接受顺序 [@copyberry](https://github.com/copyberry) 
  - [#42773](https://github.com/openai/codex/pull/42773) 避免在冷恢复加载配置期间持有元数据许可 [@copyberry](https://github.com/copyberry) 
  - [#42781](https://github.com/openai/codex/pull/42781) 为 exec-server 添加直接 SigV4 传输支持 [@copyberry](https://github.com/copyberry) 
  - [#42791](https://github.com/openai/codex/pull/42791) 保持 TUI 提示词历史记录与本地设置关联 [@copyberry](https://github.com/copyberry) 
  - [#42792](https://github.com/openai/codex/pull/42792) 将备注输入视图提取到独立模块中 [@copyberry](https://github.com/copyberry) 
  - [#42798](https://github.com/openai/codex/pull/42798) 在用户报告对话框中添加数据使用说明 [@copyberry](https://github.com/copyberry) 
  - [#42801](https://github.com/openai/codex/pull/42801) 使 Windows 沙盒命令运行器保持隐藏 [@copyberry](https://github.com/copyberry) 
  - [#42807](https://github.com/openai/codex/pull/42807) 将 Guardian 审批决定的作用范围限定为单个请求 [@copyberry](https://github.com/copyberry) 
  - [#42811](https://github.com/openai/codex/pull/42811) 允许在打包构建中覆盖预发布环境的登录签发方 [@copyberry](https://github.com/copyberry) 
  - [#42814](https://github.com/openai/codex/pull/42814) 支持自定义报告事件标题 [@copyberry](https://github.com/copyberry) 
  - [#42819](https://github.com/openai/codex/pull/42819) 将 Guardian 审批路由与异步评分分开处理 [@copyberry](https://github.com/copyberry) 
  - [#42821](https://github.com/openai/codex/pull/42821) 在 `codex doctor` 中报告托管文件系统策略 [@copyberry](https://github.com/copyberry) 
  - [#42823](https://github.com/openai/codex/pull/42823) 通过 App Server 提供托管 WebMCP 策略 [@copyberry](https://github.com/copyberry) 
  - [#42824](https://github.com/openai/codex/pull/42824) 改进 GPT-6 的用户输入指导 [@copyberry](https://github.com/copyberry) 
  - [#42832](https://github.com/openai/codex/pull/42832) 在 Guardian 审查中保留根级授权上下文 [@copyberry](https://github.com/copyberry) 
  - [#42833](https://github.com/openai/codex/pull/42833) 在设置 Windows 沙盒封装程序时保留 SystemRoot [@copyberry](https://github.com/copyberry) 
  - [#42835](https://github.com/openai/codex/pull/42835) 在沙盒 CLI 中保留 Windows 托管策略中的读取拒绝规则 [@copyberry](https://github.com/copyberry) 
  - [#42836](https://github.com/openai/codex/pull/42836) 为 GPT-6-Astra 的用户输入指导添加适用条件 [@copyberry](https://github.com/copyberry) 
  - [#42838](https://github.com/openai/codex/pull/42838) 在 Guardian 审批审查中保留执行器路径 [@copyberry](https://github.com/copyberry) 
  - [#42841](https://github.com/openai/codex/pull/42841) 添加原生 Windows MXC 沙盒适配器 [@copyberry](https://github.com/copyberry) 
  - [#42842](https://github.com/openai/codex/pull/42842) 为 TUI 编辑器添加 Astra 闪光效果 [@copyberry](https://github.com/copyberry) 
  - [#42844](https://github.com/openai/codex/pull/42844) 在 Guardian 上下文中保留用户指令 [@copyberry](https://github.com/copyberry) 
  - [#42847](https://github.com/openai/codex/pull/42847) 复制 TUI 回复时保留 Markdown 格式 [@copyberry](https://github.com/copyberry) 
  - [#42850](https://github.com/openai/codex/pull/42850) 为 Linux musl 二进制文件使用 jemalloc [@copyberry](https://github.com/copyberry) 
  - [#42852](https://github.com/openai/codex/pull/42852) 提高上下文压缩后 Guardian 审查的可靠性 [@copyberry](https://github.com/copyberry) 
  - [#42854](https://github.com/openai/codex/pull/42854) 将 Daybreak 偏好设置持久保存到线程元数据中 [@copyberry](https://github.com/copyberry) 
  - [#42863](https://github.com/openai/codex/pull/42863) 保留功能要求各别名之间的优先级 [@copyberry](https://github.com/copyberry) 
  - [#42870](https://github.com/openai/codex/pull/42870) 避免重复解析文件系统沙盒路径 [@copyberry](https://github.com/copyberry) 
  - [#42879](https://github.com/openai/codex/pull/42879) 在模型选择器中列出 GPT-6-Astra [@copyberry](https://github.com/copyberry) 
  - [#42883](https://github.com/openai/codex/pull/42883) 在客户端记录 exec-server RPC 调用尝试的指标 [@copyberry](https://github.com/copyberry) 
  - [#42889](https://github.com/openai/codex/pull/42889) 添加用于内联编辑异步问题的 TUI 基础组件 [@copyberry](https://github.com/copyberry) 
  - [#42891](https://github.com/openai/codex/pull/42891) 将异步问题集成到 TUI 中 [@copyberry](https://github.com/copyberry) 
  - [#42894](https://github.com/openai/codex/pull/42894) 支持在 TUI 中选择答案来回答异步问题 [@copyberry](https://github.com/copyberry) 
  - [#42897](https://github.com/openai/codex/pull/42897) 为异步问题添加可就地填写答案的“其他”选项 [@copyberry](https://github.com/copyberry) 
  - [#42900](https://github.com/openai/codex/pull/42900) 为独立任务和记忆请求建立根轮次标识 [@copyberry](https://github.com/copyberry) 
  - [#42903](https://github.com/openai/codex/pull/42903) 保留 TUI 问题状态，并整合历史记录和队列的导航功能 [@copyberry](https://github.com/copyberry) 
  - [#42904](https://github.com/openai/codex/pull/42904) 为默认协作模式使用静态指令 [@copyberry](https://github.com/copyberry) 
  - [#42931](https://github.com/openai/codex/pull/42931) 更新 OpenAI Docs 技能中针对 GPT-6 Astra 的指导 [@copyberry](https://github.com/copyberry) 
  - [#42933](https://github.com/openai/codex/pull/42933) 在关闭 Guardian v2 测试前等待轮次分析完成 [@copyberry](https://github.com/copyberry) 
  - [#42990](https://github.com/openai/codex/pull/42990) 在外部更新插件后刷新会话钩子 [@copyberry](https://github.com/copyberry) 
  - [#42993](https://github.com/openai/codex/pull/42993) 移除已弃用的 `codex mcp-server` 命令 [@copyberry](https://github.com/copyberry) 
  - [#43000](https://github.com/openai/codex/pull/43000) 在还原线程时保留已解析的多智能体版本 [@copyberry](https://github.com/copyberry) 
  - [#43002](https://github.com/openai/codex/pull/43002) 用父响应 ID 替换 Guardian 票据 [@copyberry](https://github.com/copyberry) 
  - [#43005](https://github.com/openai/codex/pull/43005) 添加 Guardian V2 失败原因和连接耗时指标 [@copyberry](https://github.com/copyberry) 
  - [#43031](https://github.com/openai/codex/pull/43031) 将刷新后的 MCP 工具目录与对应客户端一并保留 [@copyberry](https://github.com/copyberry) 
  - [#43039](https://github.com/openai/codex/pull/43039) 通过 `app/installed` 刷新活动线程的工具 [@copyberry](https://github.com/copyberry) 
  - [#43043](https://github.com/openai/codex/pull/43043) 在初始化智能体概览时避免扫描文件系统 [@copyberry](https://github.com/copyberry) 
  - [#43055](https://github.com/openai/codex/pull/43055) 允许 `/copy` 复制状态输出和单个字段 [@copyberry](https://github.com/copyberry) 
  - [#43069](https://github.com/openai/codex/pull/43069) 为交互式会话及其派生会话提供托管工作树支持 [@copyberry](https://github.com/copyberry) 
  - [#43070](https://github.com/openai/codex/pull/43070) 改进 CI 设置和 Rust 工作流程中的注释，使其更清晰 [@copyberry](https://github.com/copyberry) 
  - [#43074](https://github.com/openai/codex/pull/43074) 在应用弹窗加载失败时显示错误提示并允许重试 [@copyberry](https://github.com/copyberry) 
  - [#43079](https://github.com/openai/codex/pull/43079) 为语音辅助程序添加需要用户主动启用的本地音频设备支持 [@copyberry](https://github.com/copyberry) 
  - [#43083](https://github.com/openai/codex/pull/43083) 使用 Bazel 管理的 CMake 和 Ninja 构建随包提供的 Opus [@copyberry](https://github.com/copyberry) 
  - [#43090](https://github.com/openai/codex/pull/43090) 在 voice-host 中通过 RTP 发送处理后的麦克风音频 [@copyberry](https://github.com/copyberry) 
  - [#43097](https://github.com/openai/codex/pull/43097) 添加由辅助程序支持的实时 WebRTC 会话 API [@copyberry](https://github.com/copyberry) 
  - [#43099](https://github.com/openai/codex/pull/43099) 添加经过回执验证的原生语音 SDK 导出功能 [@copyberry](https://github.com/copyberry) 
  - [#43100](https://github.com/openai/codex/pull/43100) 为语音宿主程序添加有界处理机制，用于接收 Opus RTP 数据 [@copyberry](https://github.com/copyberry) 
  - [#43102](https://github.com/openai/codex/pull/43102) 在语音 SDK 和原生运行时中包含 GIO [@copyberry](https://github.com/copyberry) 
  - [#43104](https://github.com/openai/codex/pull/43104) 将 Guardian 线程上下文移入 `guardianv2` 配置 [@copyberry](https://github.com/copyberry) 
  - [#43109](https://github.com/openai/codex/pull/43109) 为原生语音构建添加显式工具链输入 [@copyberry](https://github.com/copyberry) 
  - [#43110](https://github.com/openai/codex/pull/43110) 添加功能标志，启用后会在对话历史中记录推理强度的变化 [@copyberry](https://github.com/copyberry) 
  - [#43111](https://github.com/openai/codex/pull/43111) 为原生语音依赖项添加 Bazel 目标 [@copyberry](https://github.com/copyberry) 
  - [#43113](https://github.com/openai/codex/pull/43113) 通过 App Server 保存用户主动启用子智能体和记忆功能的设置 [@copyberry](https://github.com/copyberry) 
  - [#43114](https://github.com/openai/codex/pull/43114) 添加使用 Bazel 准备原生语音运行时的流程 [@copyberry](https://github.com/copyberry) 
  - [#43117](https://github.com/openai/codex/pull/43117) 将 Unix Bazel 绑定链接到已准备好的语音运行时 [@copyberry](https://github.com/copyberry) 
  - [#43120](https://github.com/openai/codex/pull/43120) 为 TUI 会话命令添加托管工作树创建功能 [@copyberry](https://github.com/copyberry) 
  - [#43121](https://github.com/openai/codex/pull/43121) 要求在组装语音辅助程序包时使用已准备好的运行时 [@copyberry](https://github.com/copyberry) 
  - [#43125](https://github.com/openai/codex/pull/43125) 支持为原生语音构建显式选择 Windows 工具 [@copyberry](https://github.com/copyberry) 
  - [#43126](https://github.com/openai/codex/pull/43126) 通过 Bazel 目标提供原生 Windows 构建工具 [@copyberry](https://github.com/copyberry) 
  - [#43144](https://github.com/openai/codex/pull/43144) 为原生语音库添加 Windows MSVC Bazel 目标 [@copyberry](https://github.com/copyberry) 
  - [#43147](https://github.com/openai/codex/pull/43147) 在会话启动时根据模型能力决定是否启用实验性上下文功能 [@copyberry](https://github.com/copyberry) 
  - [#43177](https://github.com/openai/codex/pull/43177) 在全新启动 TUI 时使用服务器的模型默认设置 [@copyberry](https://github.com/copyberry) 
  - [#43178](https://github.com/openai/codex/pull/43178) 在启用后台迁移时允许通过受保护的旧版流程恢复会话 [@copyberry](https://github.com/copyberry) 
  - [#43244](https://github.com/openai/codex/pull/43244) 为语音宿主程序添加有界 GStreamer 播放组件 [@copyberry](https://github.com/copyberry) 
  - [#43248](https://github.com/openai/codex/pull/43248) 将 voice-host 的 RTP 音频接入扬声器播放流程 [@copyberry](https://github.com/copyberry) 
  - [#43253](https://github.com/openai/codex/pull/43253) 恢复会话时，如果已有进程在写入，则以只读方式显示对话 [@copyberry](https://github.com/copyberry) 
  - [#43261](https://github.com/openai/codex/pull/43261) 在启动 TUI 后台任务时使用服务器默认设置 [@copyberry](https://github.com/copyberry) 
  - [#43265](https://github.com/openai/codex/pull/43265) 添加实验性用户验证 API 契约 [@copyberry](https://github.com/copyberry) 
  - [#43279](https://github.com/openai/codex/pull/43279) 在 TUI 查找会话时纳入关联工作树 [@copyberry](https://github.com/copyberry) 
  - [#43281](https://github.com/openai/codex/pull/43281) 将 npm 包暂存步骤移至发布工作流程中的独立作业 [@copyberry](https://github.com/copyberry) 
  - [#43282](https://github.com/openai/codex/pull/43282) 允许用户主动启用 Bazel 的二进制文件构建信息嵌入功能，默认关闭 [@copyberry](https://github.com/copyberry) 
  - [#43286](https://github.com/openai/codex/pull/43286) 为 TUI 添加托管工作树浏览器 [@copyberry](https://github.com/copyberry) 
  - [#43289](https://github.com/openai/codex/pull/43289) 支持处理 MCP 用户验证请求，并根据能力声明决定是否启用 [@copyberry](https://github.com/copyberry) 
  - [#43298](https://github.com/openai/codex/pull/43298) 将托管工作树的切换推迟到新一轮 TUI 循环中执行 [@copyberry](https://github.com/copyberry) 
  - [#43304](https://github.com/openai/codex/pull/43304) 将 Bazel 构建的提交元数据与 Rust 编译输入隔离 [@copyberry](https://github.com/copyberry) 
  - [#43308](https://github.com/openai/codex/pull/43308) 在 Windows 上改用套接字请求关闭 app-server，取代原来的关闭文件 [@copyberry](https://github.com/copyberry) 
  - [#43315](https://github.com/openai/codex/pull/43315) 在执行操作前确保会话标签解析到唯一会话 [@copyberry](https://github.com/copyberry) 
  - [#43325](https://github.com/openai/codex/pull/43325) 对 JSON 模式的对象键排序，确保 Cargo 和 Bazel 输出一致 [@copyberry](https://github.com/copyberry) 
  - [#43330](https://github.com/openai/codex/pull/43330) 在恢复或派生远程任务时保留已保存的权限 [@copyberry](https://github.com/copyberry) 
  - [#43340](https://github.com/openai/codex/pull/43340) 支持在 TUI 中选择远程命名权限配置方案 [@copyberry](https://github.com/copyberry) 
  - [#43352](https://github.com/openai/codex/pull/43352) 添加需要主动启用的 MCP 用户验证传输功能 [@copyberry](https://github.com/copyberry) 
  - [#43355](https://github.com/openai/codex/pull/43355) 让 App Server 为 CLI 派生会话解析隐式模型设置 [@copyberry](https://github.com/copyberry) 
  - [#43359](https://github.com/openai/codex/pull/43359) 在 TUI 状态中显示服务器的模型提供商 ID [@copyberry](https://github.com/copyberry) 
  - [#43360](https://github.com/openai/codex/pull/43360) 使用 app-server 元数据恢复 TUI 会话 [@copyberry](https://github.com/copyberry) 
  - [#43376](https://github.com/openai/codex/pull/43376) 将打开会话恢复选择器和更改目录的操作推迟到新的 TUI 调用栈中执行 [@copyberry](https://github.com/copyberry) 
  - [#43408](https://github.com/openai/codex/pull/43408) 在 Guardian v2 分类过程中避免等待 WebSocket 连接 [@copyberry](https://github.com/copyberry) 
  - [#43419](https://github.com/openai/codex/pull/43419) 在 TUI 恢复和派生会话的测试夹具中初始化 `cwd` [@copyberry](https://github.com/copyberry) 
  - [#43421](https://github.com/openai/codex/pull/43421) 移除 app-server 的 README 及贡献者指南中对它的引用 [@copyberry](https://github.com/copyberry) 
  - [#43423](https://github.com/openai/codex/pull/43423) 从 `AGENTS.md` 中移除更新 app-server 文档的要求 [@copyberry](https://github.com/copyberry) 
  - [#43426](https://github.com/openai/codex/pull/43426) 在 Guardian 历史记录测试中处理 Luna HTTP 请求 [@copyberry](https://github.com/copyberry) 
  - [#43428](https://github.com/openai/codex/pull/43428) 将身份验证变更通知主动启用此功能的 stdio MCP 服务器 [@copyberry](https://github.com/copyberry) 
  - [#43432](https://github.com/openai/codex/pull/43432) 通过扩展程序决策 API 处理审批 [@copyberry](https://github.com/copyberry) 
  - [#43442](https://github.com/openai/codex/pull/43442) 保持 Guardian 审查证据一致，并拒绝已失效的审批 [@copyberry](https://github.com/copyberry) 
  - [#43444](https://github.com/openai/codex/pull/43444) 固定 V8 发布清单，并防止替换已发布的版本 [@copyberry](https://github.com/copyberry) 
  - [#43447](https://github.com/openai/codex/pull/43447) 通过共享的审批决策路径处理 MCP 引导式提取请求 [@copyberry](https://github.com/copyberry) 
  - [#43454](https://github.com/openai/codex/pull/43454) 为 shell 快照捕获指标添加诊断标签 [@copyberry](https://github.com/copyberry) 
  - [#43456](https://github.com/openai/codex/pull/43456) 在模型切换测试中，等待线程空闲后再回滚 [@copyberry](https://github.com/copyberry) 
  - [#43458](https://github.com/openai/codex/pull/43458) 集中管理 Guardian 上下文模式和检查点策略 [@copyberry](https://github.com/copyberry) 
  - [#43462](https://github.com/openai/codex/pull/43462) 移除旧版 Guardian 审批审查路径 [@copyberry](https://github.com/copyberry) 
  - [#43472](https://github.com/openai/codex/pull/43472) 按接受顺序恢复缺失的 Guardian 根指令 [@copyberry](https://github.com/copyberry) 
  - [#43478](https://github.com/openai/codex/pull/43478) 在独立派生会话中保留继承的 Guardian 指令 [@copyberry](https://github.com/copyberry) 
  - [#43490](https://github.com/openai/codex/pull/43490) 通过 `guardian_review` 提供共享的 Guardian 审查器辅助函数 [@copyberry](https://github.com/copyberry) 
  - [#43491](https://github.com/openai/codex/pull/43491) 在多智能体 v2 环境上下文中纳入已卸载的子智能体 [@copyberry](https://github.com/copyberry) 
  - [#43494](https://github.com/openai/codex/pull/43494) 读取归档运行记录时只读取所请求线程的记录 [@copyberry](https://github.com/copyberry) 
  - [#43495](https://github.com/openai/codex/pull/43495) 允许内部会话从选定的历史记录派生 [@copyberry](https://github.com/copyberry) 
  - [#43504](https://github.com/openai/codex/pull/43504) 在 Unix PID 后端中将僵尸进程视为非活动进程 [@copyberry](https://github.com/copyberry) 
  - [#43513](https://github.com/openai/codex/pull/43513) 在环境元数据中提供稳定的执行器构建标识 [@copyberry](https://github.com/copyberry) 
  - [#43519](https://github.com/openai/codex/pull/43519) 将 app-server、exec 和 TUI 的 `recursion_limit` 设为 256 [@copyberry](https://github.com/copyberry) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.154.0) 

<a name="section-115"></a>

###   Codex App  26.903   

### 新功能

  - 您现在可以自定义快捷键，用默认浏览器打开网页链接。 
  - 文件差异视图新增了打开方式 > 新标签页选项，您可以在应用中打开源文件并跳转到所选行。 

### 性能改进和问题修复

  - 重新打开聊天或在聊天恢复期间发送消息时，聊天恢复更可靠，应用响应也更快。 
  - 修复了聊天记录恢复后，后续消息重复显示的问题。 

<a name="section-116"></a>

###   ChatGPT iOS 版  1.2026.244   

### 新功能

  - 在编辑器中使用 `@` 提及即可直接引用其他任务。 
  - 您可以实时回答 Codex 提出的问题。Codex 会继续工作，您的草稿也会保留。 
  - 浏览文件时，您可以返回上一页、打开最近查看的文件，也可以从上次阅读的位置继续。 
  - 创建工作树时，您可以选择起始分支，也可以将当前的本地更改包含在新工作树中。 
  - 在 iOS 26 上，工作树设置现在可以在后台继续，您可以通过实时活动查看进度。 

### 改进和问题修复

  - 语音功能现在会使用您选择的模型和推理强度。 
  - 恢复了委派任务中缺失的消息，并修复了在关联任务之间跳转时出现的问题。 
  - 代码审查现在能更稳定地完成，不会再出现活动重复或审查一直停留在运行状态的问题。 
  - 修复了从排队发送消息切换为引导当前任务时应用崩溃或旧消息滞留在队列中的问题。 
  - 提高了重新连接的可靠性，服务暂时中断时也会保留设备配对关系。 
  - 修复了插件技能在编辑器建议中重复出现的问题。 

<a name="section-117"></a>

###   Codex MCP 服务器已移除   

`codex mcp-server` 命令和独立的 `codex-mcp-server` 可执行文件于 2026 年 8 月 24 日被标记为弃用，现已移除。如果您的集成会调用其中任意一项，请先更新集成，再升级 Codex。

开发集成时，请使用 [Codex App Server](app-server.md)。app-server 命令仍处于实验阶段，尚不支持生产工作负载。

详情请参阅[迁移指南](mcp-server.md)。Codex 仍支持[连接到外部 MCP 服务器](extend/mcp.md)，您可以使用 `codex mcp` 建立连接。

<a name="section-118"></a>

###   Codex CLI 0.153.4   

````
$ npm install -g @openai/codex@0.153.4
````

查看详情  

## 错误修复

  - 修复了内置模型选择器不显示 Astra 的问题。未显式配置模型时，内置默认模型现为 Astra。（[#42874](https://github.com/openai/codex/pull/42874)） 
  - 更新了 Astra 的指导说明，明确要求仅在当前会话中可使用相应工具时才进行异步提问。（[#42878](https://github.com/openai/codex/pull/42878)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.3...rust-v0.153.4](https://github.com/openai/codex/compare/rust-v0.153.3...rust-v0.153.4)

  - [#42874](https://github.com/openai/codex/pull/42874) [0.153 热修复] 在内置模型选择器中显示 Astra [@rhan-oai](https://github.com/rhan-oai) 
  - [#42878](https://github.com/openai/codex/pull/42878) [0.153 热修复] 在 Astra 的指导说明中明确异步提问的前提是相应工具可用 [@rhan-oai](https://github.com/rhan-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.153.4) 

<a name="section-119"></a>

###   Codex CLI 0.153.3   

````
$ npm install -g @openai/codex@0.153.3
````

查看详情  

## 新功能

  - 使用 Mantle 和 Runtime 的全球或美国路由时，现在可以在 Amazon Bedrock 模型选择器中选择 GPT-6-Astra。（[#42805](https://github.com/openai/codex/pull/42805)） 

## 错误修复

  - 修正了 GPT-6-Astra 关于异步提出澄清问题的指引，明确应使用受支持的工具，并说明该工具仅接受文本。（[#42809](https://github.com/openai/codex/pull/42809)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.2...rust-v0.153.3](https://github.com/openai/codex/compare/rust-v0.153.2...rust-v0.153.3)

  - [#42805](https://github.com/openai/codex/pull/42805) [0.153 热修复] 将 GPT-6-Astra 添加到 Amazon Bedrock 模型目录 [@celia-oai](https://github.com/celia-oai) 
  - [#42809](https://github.com/openai/codex/pull/42809) [0.153 热修复] 更新 Astra 的异步提问指引 [@rhan-oai](https://github.com/rhan-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.153.3) 

<a name="section-120"></a>

###   Codex CLI 0.153.2   

````
$ npm install -g @openai/codex@0.153.2
````

查看详情  

## 问题修复

  - 修正了 GPT-6-Astra Fast 档位的说明，将“1.5 倍”改为“2 倍速度，用量增加”。此更改仅涉及显示文本，不影响请求的实际运行方式。（[#42632](https://github.com/openai/codex/pull/42632)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.1...rust-v0.153.2](https://github.com/openai/codex/compare/rust-v0.153.1...rust-v0.153.2)

  - [#42632](https://github.com/openai/codex/pull/42632) 修正 0.153.2 中 GPT-6-Astra Fast 档位的说明 [@anp-oai](https://github.com/anp-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.153.2) 

<a name="section-121"></a>

###   Codex CLI 0.153.1   

````
$ npm install -g @openai/codex@0.153.1
````

查看详情  

## 新功能

  - 现可通过 API 配置 GPT-6-Astra。这不会更改默认模型，GPT-6-Astra 也不会出现在模型选择器中。（[#42605](https://github.com/openai/codex/pull/42605)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.153.1](https://github.com/openai/codex/compare/rust-v0.153.0...rust-v0.153.1)

  - [#42605](https://github.com/openai/codex/pull/42605) 将 GPT-6-Astra 模型目录回移至 0.153 [@anp-oai](https://github.com/anp-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.153.1) 

<a name="section-122"></a>

###   Codex CLI 0.153.0   

````
$ npm install -g @openai/codex@0.153.0
````

查看详情  

## 新功能

  - Vim 模式现支持使用 `u` 撤销、使用 `Ctrl+R` 重做，并保留完整草稿，包括粘贴的内容和附件。（[#41941](https://github.com/openai/codex/pull/41941)、[#42140](https://github.com/openai/codex/pull/42140)） 
  - 插件 CLI 支持列出、安装和移除来自远程市场的插件。（[#42150](https://github.com/openai/codex/pull/42150)） 
  - 设置 `tui.auto_recap = false` 可禁用自动回顾，同时仍可手动使用 `/recap`。（[#42101](https://github.com/openai/codex/pull/42101)） 
  - TUI 历史记录会显示完整补丁、发送到后台终端的输入，并逐条显示已完成的命令。（[#41893](https://github.com/openai/codex/pull/41893)、[#42107](https://github.com/openai/codex/pull/42107)） 
  - 在约 5 小时的用量窗口内，当剩余额度不足一半时，Plus 和 Team 用户会比以往更早收到提醒。（[#42142](https://github.com/openai/codex/pull/42142)） 

## 错误修复

  - 与外部 App Server 的连接断开后，TUI 会话会自动重新连接，并保留草稿和对话记录。状态不确定或仍在队列中的提交会继续暂停，等待审查。（[#41911](https://github.com/openai/codex/pull/41911)、[#41916](https://github.com/openai/codex/pull/41916)、[#41918](https://github.com/openai/codex/pull/41918)） 
  - 在完全访问权限下，仅需确认的操作会跳过 Guardian 审查。用户审批模式会跳过 Guardian 的后台评分和预热。敏感操作检查和用户输入请求仍按原有方式处理。（[#42147](https://github.com/openai/codex/pull/42147)、[#42256](https://github.com/openai/codex/pull/42256)） 
  - 压缩上下文或重启后，Guardian 审查历史记录仍会保留。用户派生线程时也会保留这些记录。历史记录的保留遵循回滚边界，子智能体的历史记录单独保存。（[#41879](https://github.com/openai/codex/pull/41879)、[#42065](https://github.com/openai/codex/pull/42065)） 
  - 已记住的 MCP 工具审批仅适用于所选应用账户。在 macOS 上，通过相对路径启动 MCP 可执行文件也更加可靠。（[#42133](https://github.com/openai/codex/pull/42133)、[#42117](https://github.com/openai/codex/pull/42117)） 
  - 压缩运行记录时会一并压缩共享历史记录。使用 `codex exec resume` 按工作目录选择运行记录时，也可处理已压缩的记录。通过符号链接访问会话根目录时，也可正常派生线程。（[#42039](https://github.com/openai/codex/pull/42039)、[#42135](https://github.com/openai/codex/pull/42135)） 

<a name="section-123"></a>

## 配置和 API 更新

  - App Server 线程元数据包含可为空的 `model` 和 `reasoningEffort` 字段。如果模型目录启用了相应功能，可通过 `request_user_input_async` 异步提出结构化问题。（[#42151](https://github.com/openai/codex/pull/42151)、[#42178](https://github.com/openai/codex/pull/42178)） 
  - `tui.disable_paste_burst` 取代了原有的顶层设置。未指定新设置时，仍可使用原有设置。（[#41976](https://github.com/openai/codex/pull/41976)） 
  - 新增 `features.context_management.experimental_mode` 配置，默认禁用。对于使用 Codex 后端且符合条件的 ChatGPT Plus、Pro 或 Pro Lite 会话，启用此配置后即可使用 Token 预算上下文、历史笔记和 `new_context` 工具。此配置仍不适用于使用 API 密钥的会话、自定义提供商和临时结构化线程。（[#42385](https://github.com/openai/codex/pull/42385)） 

## 更新日志

[完整更新日志](https://github.com/openai/codex/compare/rust-v0.152.1...rust-v0.153.0)

  - [#41870](https://github.com/openai/codex/pull/41870) 在 Guardian 审查中使用共享的对话记录收集逻辑 
  - [#41879](https://github.com/openai/codex/pull/41879) 在上下文压缩前后保留 Guardian 审查证据 
  - [#41884](https://github.com/openai/codex/pull/41884) 新增准备固定版本原生语音源码的流程 
  - [#41890](https://github.com/openai/codex/pull/41890) 新增原生语音依赖项的构建规则 
  - [#41892](https://github.com/openai/codex/pull/41892) 为事件流保留 MCP 客户端 
  - [#41893](https://github.com/openai/codex/pull/41893) 逐条显示成功执行的 TUI 命令 
  - [#41894](https://github.com/openai/codex/pull/41894) 修复 Windows 原生语音依赖项的构建问题 
  - [#41897](https://github.com/openai/codex/pull/41897) 为管理语音辅助程序的生命周期提供基础支持 
  - [#41899](https://github.com/openai/codex/pull/41899) 在任务卸载后保持 MCP 事件订阅有效 
  - [#41901](https://github.com/openai/codex/pull/41901) 在空唤醒轮次后加载限定范围的上下文 
  - [#41902](https://github.com/openai/codex/pull/41902) 支持管理已安装语音主机的生命周期 
  - [#41906](https://github.com/openai/codex/pull/41906) 新增 MCP 事件流管理器 
  - [#41908](https://github.com/openai/codex/pull/41908) 归档线程时避免扫描已归档的运行记录 
  - [#41909](https://github.com/openai/codex/pull/41909) 转换权限时考虑执行器的路径上下文 
  - [#41911](https://github.com/openai/codex/pull/41911) 在 App Server 断开连接后保留 TUI 草稿 
  - [#41912](https://github.com/openai/codex/pull/41912) 在运行历史记录中持久保存响应的 Token 用量 
  - [#41913](https://github.com/openai/codex/pull/41913) 状态行隐藏时保留 TUI 状态计时 
  - [#41915](https://github.com/openai/codex/pull/41915) 将配置模式生成器移至专用 crate 
  - [#41916](https://github.com/openai/codex/pull/41916) 自动重新连接 TUI 的 App Server 会话 
  - [#41917](https://github.com/openai/codex/pull/41917) 从空白编辑器打开智能体概览 
  - [#41918](https://github.com/openai/codex/pull/41918) 在 TUI 重新连接后恢复智能体导航 
  - [#41923](https://github.com/openai/codex/pull/41923) 允许为每个现有实时通话单独设置旁路端点 
  - [#41924](https://github.com/openai/codex/pull/41924) 在 Core 中记录实时对话历史 
  - [#41925](https://github.com/openai/codex/pull/41925) 测试在整个代码仓库中查找 Rust 格式化工具的机制 
  - [#41928](https://github.com/openai/codex/pull/41928) 在权限预审批中使用执行器的路径上下文 
  - [#41929](https://github.com/openai/codex/pull/41929) 在重新连接测试中直接打开智能体概览 
  - [#41933](https://github.com/openai/codex/pull/41933) 统一已配置沙盒策略的报告方式 
  - [#41934](https://github.com/openai/codex/pull/41934) 在代码模式中省略过小的 WAV 输出 
  - [#41936](https://github.com/openai/codex/pull/41936) 将失败的 Guardian 审查附加到诊断报告中 
  - [#41937](https://github.com/openai/codex/pull/41937) 限制后台终端输入的预览范围 
  - [#41938](https://github.com/openai/codex/pull/41938) 在退出摘要中更清楚地说明如何恢复会话 
  - [#41940](https://github.com/openai/codex/pull/41940) 在选择回溯位置时保留对话记录的布局缓存 
  - [#41941](https://github.com/openai/codex/pull/41941) 为 TUI 编辑器新增 Vim 撤销功能 
  - [#41944](https://github.com/openai/codex/pull/41944) 上报 ChatGPT 会话每轮的成本遥测数据 
  - [#41946](https://github.com/openai/codex/pull/41946) 扩大扩展程序权限的回归测试覆盖范围 
  - [#41949](https://github.com/openai/codex/pull/41949) 新增用于协调插件状态的 App Server API 
  - [#41950](https://github.com/openai/codex/pull/41950) 改进嵌套工具调用和 exec 进程的追踪 
  - [#41953](https://github.com/openai/codex/pull/41953) 对精选插件强制执行市场来源策略 
  - [#41974](https://github.com/openai/codex/pull/41974) 按 App Server 模式跟踪 TUI 启动情况 
  - [#41976](https://github.com/openai/codex/pull/41976) 将 `disable_paste_burst` 移至 `[tui]` 下 
  - [#41980](https://github.com/openai/codex/pull/41980) 保留响应的原始用量元数据 
  - [#42003](https://github.com/openai/codex/pull/42003) 在轮次分析中报告轮次的触发因素和来源 
  - [#42031](https://github.com/openai/codex/pull/42031) 共用 Guardian 用户消息保留逻辑 
  - [#42033](https://github.com/openai/codex/pull/42033) 改进 Guardian 报告的诊断信息 
  - [#42039](https://github.com/openai/codex/pull/42039) 压缩运行记录时一并压缩共享历史记录 
  - [#42043](https://github.com/openai/codex/pull/42043) 为 Codex 主目录大小指标添加压缩状态标签 
  - [#42047](https://github.com/openai/codex/pull/42047) 为应用添加按账户配置的审批设置 
  - [#42054](https://github.com/openai/codex/pull/42054) 调用应用工具时使用显式指定的账户选择器 
  - [#42056](https://github.com/openai/codex/pull/42056) 在 MCP 工具审批中遵循应用关联设置 
  - [#42065](https://github.com/openai/codex/pull/42065) 在线程重建时保留 Guardian 历史记录 
  - [#42066](https://github.com/openai/codex/pull/42066) 移除部分核心测试用例 
  - [#42068](https://github.com/openai/codex/pull/42068) 通过 macOS CLI 捆绑包识别独立安装的版本 
  - [#42069](https://github.com/openai/codex/pull/42069) 移除重复覆盖相同功能的测试 
  - [#42071](https://github.com/openai/codex/pull/42071) 识别由 Vite+ 管理的 Codex 安装 
  - [#42076](https://github.com/openai/codex/pull/42076) 统一 Guardian 上下文各部分的收集逻辑 
  - [#42082](https://github.com/openai/codex/pull/42082) 将嵌套 REPL 审查关联到对应的工具调用 
  - [#42085](https://github.com/openai/codex/pull/42085) 集中处理 Guardian 上下文的组装逻辑 
  - [#42086](https://github.com/openai/codex/pull/42086) 将 Guardian 审查关联到对应的 OpenAI 应用工具 
  - [#42094](https://github.com/openai/codex/pull/42094) 记录 Windows MXC 的可用性 
  - [#42096](https://github.com/openai/codex/pull/42096) 提高慢速网络下诊断报告上传的可靠性 
  - [#42100](https://github.com/openai/codex/pull/42100) 在远程站点和捆绑插件之间，优先使用远程站点 
  - [#42101](https://github.com/openai/codex/pull/42101) 添加用于禁用自动回顾的 TUI 设置 
  - [#42102](https://github.com/openai/codex/pull/42102) 将用于 OTEL 追踪的 WebSocket 提取到可复用的 crate 中 
  - [#42104](https://github.com/openai/codex/pull/42104) 在智能体指挥中心显示最近的会话 
  - [#42107](https://github.com/openai/codex/pull/42107) 在 TUI 历史记录中显示完整补丁和终端输入 
  - [#42109](https://github.com/openai/codex/pull/42109) 格式化整个代码仓库中的 Python 脚本 
  - [#42110](https://github.com/openai/codex/pull/42110) 将捆绑的清理钩子视为内置钩子 
  - [#42113](https://github.com/openai/codex/pull/42113) 在 exec 安全检查中应用远程平台语义 
  - [#42114](https://github.com/openai/codex/pull/42114) 在 `PluginsManager` 中集中处理远程插件变更 
  - [#42117](https://github.com/openai/codex/pull/42117) 修复 macOS 上通过相对路径启动 MCP 服务器的问题 
  - [#42118](https://github.com/openai/codex/pull/42118) 改进 TUI 中钩子活动的显示方式 
  - [#42121](https://github.com/openai/codex/pull/42121) 支持在轮次进行期间更改负责审批的审查者 
  - [#42123](https://github.com/openai/codex/pull/42123) 保留本地文件链接的描述性标签 
  - [#42126](https://github.com/openai/codex/pull/42126) 在插件目录测试辅助程序中忽略非 JSON 文件 
  - [#42128](https://github.com/openai/codex/pull/42128) 为在多个 MCP 连接间协调 OAuth 刷新做好准备 
  - [#42132](https://github.com/openai/codex/pull/42132) 在补充元数据时限制 Git 根目录的查找范围 
  - [#42133](https://github.com/openai/codex/pull/42133) 将会话中的 MCP 审批限定在对应的应用账户关联范围内 
  - [#42134](https://github.com/openai/codex/pull/42134) 在 MCP 审批的引导式提取请求中包含应用关联元数据 
  - [#42135](https://github.com/openai/codex/pull/42135) 支持从通过符号链接访问的会话根目录派生线程 
  - [#42137](https://github.com/openai/codex/pull/42137) 为符合条件的轮次预热 shell 快照 
  - [#42140](https://github.com/openai/codex/pull/42140) 为 Vim 编辑器历史记录添加重做支持 
  - [#42142](https://github.com/openai/codex/pull/42142) 为 Plus 和 Team 套餐提前发出速率限制提醒 
  - [#42144](https://github.com/openai/codex/pull/42144) 添加 Guardian V2 分析事件 
  - [#42146](https://github.com/openai/codex/pull/42146) 在执行器上下文中处理权限请求 
  - [#42147](https://github.com/openai/codex/pull/42147) 在完全访问权限下跳过 Guardian 审查 
  - [#42149](https://github.com/openai/codex/pull/42149) 根据合并后的配置升级 Git 市场 
  - [#42150](https://github.com/openai/codex/pull/42150) 在插件 CLI 中支持远程市场 
  - [#42151](https://github.com/openai/codex/pull/42151) 在 App Server 线程元数据中提供模型设置 
  - [#42161](https://github.com/openai/codex/pull/42161) 将工具的 JSON Schema 代码拆分为职责明确的模块 
  - [#42164](https://github.com/openai/codex/pull/42164) 在应用工具分析中记录结果来源 
  - [#42173](https://github.com/openai/codex/pull/42173) 在网络要求中支持标头注入 
  - [#42174](https://github.com/openai/codex/pull/42174) 添加可缓存的 Bazel App Server 模式包 
  - [#42178](https://github.com/openai/codex/pull/42178) 添加结构化异步用户输入请求 
  - [#42256](https://github.com/openai/codex/pull/42256) 在用户审批模式下跳过 Guardian 评分 
  - [#42385](https://github.com/openai/codex/pull/42385) 支持启用实验性上下文管理功能 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.153.0) 

<a name="section-124"></a>

###   Codex App  26.901   

包含截至 2026 年 9 月 5 日的更新。

### 性能改进和问题修复

  - 修复了刷新设置时模型选择器意外关闭的问题。 
  - 现在会分别提示反馈提交成功和诊断数据上传失败这两种状态。 
  - 修复了主机变更后重新打开远程聊天时聊天卡住的问题。 
  - 应用重启后会保留自动连接 SSH 主机的偏好设置。 

<a name="section-125"></a>

###   ChatGPT iOS 版  1.2026.237   

### 新功能

  - 现在，所有已连接的主机（包括 Windows 和 Linux 主机）都支持附件，您也可以从照片图库中添加视频。 
  - 长按附件按钮即可添加最近的照片。 
  - 新增的“优先”视图会在任务列表顶部显示正在运行的任务、未读更新以及等待您回复的任务。 
  - 排队中的提示现在会与已连接的主机同步。您仍可编辑这些提示，即使应用在后台运行，这些提示也会照常发送。 
  - 对于长时间运行的任务，您现在可以实时查看任务已运行多久。 
  - 现在可以从任务菜单复制线程 ID。 

### 改进和问题修复

  - 任务列表的加载和整理更快、更可靠。按日期分组更简单，列表卡顿或项目消失的情况也更少了。 
  - 重新连接现在更可靠，修复了发送状态卡住、审批请求缺失以及任务动态未及时刷新的问题。 
  - 长回复逐步显示时，画面更连贯。 
  - 即使侧边聊天已无法重新连接，您仍可查看其中的消息，直到您主动关闭这些消息。 

<a name="section-126"></a>

###   Codex CLI 0.152.1   

````
$ npm install -g @openai/codex@0.152.1
````

查看详情  

## 错误修复

  - Guardian 在审查审批请求时，现会遵循通过模型元数据提供的 Node REPL 策略。 

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.152.0...rust-v0.152.1](https://github.com/openai/codex/compare/rust-v0.152.0...rust-v0.152.1)

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.152.1) 

<a name="section-127"></a>

###   Codex CLI 0.152.0   

````
$ npm install -g @openai/codex@0.152.0
````

查看详情  

## 新功能

  - 在 Vim 模式下，可使用 `/` 和 `?` 在草稿中搜索。匹配项会高亮显示，可使用 `n` 和 `N` 继续在匹配项之间跳转。（[#41586](https://github.com/openai/codex/pull/41586)） 
  - 速率限制横幅提供查看用量、管理额度、重置限制和管理套餐的操作选项。（[#41742](https://github.com/openai/codex/pull/41742)） 
  - 终端界面和 `codex exec` 会显示凭据刷新进度，包括 Amazon Bedrock 的重新身份验证进度。（[#41239](https://github.com/openai/codex/pull/41239)） 
  - MCP 服务器名称可以包含 `:`、`@`、`/` 和 `.`，因此在 CLI 命令和身份验证流程中均可使用包名格式的名称。（[#41700](https://github.com/openai/codex/pull/41700)） 
  - 每个 MCP 工具都支持单独配置 `output_token_limit`，恢复会话前后的截断行为保持一致。（[#41421](https://github.com/openai/codex/pull/41421)） 
  - App Server 客户端可以配置 `thread/shellCommand` 的超时时间，也可以将其设为超过一小时。（[#41384](https://github.com/openai/codex/pull/41384)） 

## 问题修复

启用 Vim 的编辑器现在会以插入模式开始新草稿，提交消息或发出斜杠命令后也是如此。（[#41921](https://github.com/openai/codex/pull/41921)）

自动审批审查可以保留更长的消息和更长的对话记录。（[#41931](https://github.com/openai/codex/pull/41931)）

自动审批审查在历史记录压缩后仍会保留用户指令、回答和有效授权。（[#41660](https://github.com/openai/codex/pull/41660)、[#41846](https://github.com/openai/codex/pull/41846)、[#41852](https://github.com/openai/codex/pull/41852)）

恢复线程时，如果未提供工作目录，则使用该线程已保存的工作目录。更新客户端元数据时会保留文件系统权限。（[#41567](https://github.com/openai/codex/pull/41567)、[#41464](https://github.com/openai/codex/pull/41464)）

刷新缓存或远程插件发生变更时，MCP 工具仍然可用。重试身份验证时会使用辅助程序提供的最新请求头。（[#41336](https://github.com/openai/codex/pull/41336)、[#41344](https://github.com/openai/codex/pull/41344)、[#41396](https://github.com/openai/codex/pull/41396)、[#41400](https://github.com/openai/codex/pull/41400)）

打开模型选择器时，会刷新可用模型列表，同时保留当前高亮的选项。（[#41467](https://github.com/openai/codex/pull/41467)）

修复了使用 Microsoft Store 版 PowerShell 时的 Windows 沙盒执行问题、子进程因终端查询而挂起的问题，以及旧版 JediTerm 终端中与光标相关的显示异常。（[#41227](https://github.com/openai/codex/pull/41227)、[#41436](https://github.com/openai/codex/pull/41436)、[#41673](https://github.com/openai/codex/pull/41673)）

云任务请求会拒绝不受信任的后端 URL 并禁用重定向，以保护已保存的凭据。（[#41403](https://github.com/openai/codex/pull/41403)）

## 维护工作

  - 计划工具默认禁用。要启用该工具，请设置 `tools.update_plan.enabled = true`。（[#41744](https://github.com/openai/codex/pull/41744)） 
  - 插件推荐在启动期间就开始加载，减少了首轮交互前的等待时间。（[#41375](https://github.com/openai/codex/pull/41375)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.151.0...rust-v0.152.0](https://github.com/openai/codex/compare/rust-v0.151.0...rust-v0.152.0)

  - [#41210](https://github.com/openai/codex/pull/41210) 根据模型元数据启用时钟工具 [@copyberry](https://github.com/copyberry) 
  - [#41215](https://github.com/openai/codex/pull/41215) 在后续审查前轮换 Guardian 上下文 [@copyberry](https://github.com/copyberry) 
  - [#41218](https://github.com/openai/codex/pull/41218) 在 TUI 中复用带链接的工具提及解析逻辑 [@copyberry](https://github.com/copyberry) 
  - [#41219](https://github.com/openai/codex/pull/41219) 在确认远程注册冲突后重试 [@copyberry](https://github.com/copyberry) 
  - [#41221](https://github.com/openai/codex/pull/41221) 在 Guardian 审查上下文轮换时遵循每轮的 Token 预算 [@copyberry](https://github.com/copyberry) 
  - [#41223](https://github.com/openai/codex/pull/41223) 为 `project/list` 添加按时间由近及远排序的功能 [@copyberry](https://github.com/copyberry) 
  - [#41226](https://github.com/openai/codex/pull/41226) 将 Guardian 审查会话测试移至单独的文件 [@copyberry](https://github.com/copyberry) 
  - [#41227](https://github.com/openai/codex/pull/41227) 使用兼容的 PowerShell 执行需要提升权限的 Windows 沙盒命令 [@copyberry](https://github.com/copyberry) 
  - [#41230](https://github.com/openai/codex/pull/41230) 对未经身份验证的插件读取操作实施应用路由策略 [@copyberry](https://github.com/copyberry) 
  - [#41231](https://github.com/openai/codex/pull/41231) 为已加载的插件缓存添加监测 [@copyberry](https://github.com/copyberry) 
  - [#41232](https://github.com/openai/codex/pull/41232) 在环境上下文中提供 PowerShell 版本 [@copyberry](https://github.com/copyberry) 
  - [#41235](https://github.com/openai/codex/pull/41235) 对历史备注后端返回的错误信息进行安全处理 [@copyberry](https://github.com/copyberry) 
  - [#41239](https://github.com/openai/codex/pull/41239) 显示模型提供商的身份验证恢复进度 [@copyberry](https://github.com/copyberry) 
  - [#41243](https://github.com/openai/codex/pull/41243) 为 sleep 工具添加可配置的启用条件 [@copyberry](https://github.com/copyberry) 
  - [#41250](https://github.com/openai/codex/pull/41250) 在实时连接元数据中包含线程来源 [@copyberry](https://github.com/copyberry) 
  - [#41260](https://github.com/openai/codex/pull/41260) 由历史记录后端强制实施工具输出预算限制 [@copyberry](https://github.com/copyberry) 
  - [#41285](https://github.com/openai/codex/pull/41285) 根据操作注册表检查按键映射冲突 [@copyberry](https://github.com/copyberry) 
  - [#41292](https://github.com/openai/codex/pull/41292) 将历史备注中的图像传递给模型 [@copyberry](https://github.com/copyberry) 
  - [#41308](https://github.com/openai/codex/pull/41308) 让子智能体沿用根智能体的服务层级 [@copyberry](https://github.com/copyberry) 
  - [#41309](https://github.com/openai/codex/pull/41309) 复用 Guardian 评分时仍执行必需的审查 [@copyberry](https://github.com/copyberry) 
  - [#41313](https://github.com/openai/codex/pull/41313) 将 HTTP 重试退避与过载集成测试解耦 [@copyberry](https://github.com/copyberry) 
  - [#41322](https://github.com/openai/codex/pull/41322) 将要求使用指定模型的 Guardian 审批测试单独列出 [@copyberry](https://github.com/copyberry) 
  - [#41328](https://github.com/openai/codex/pull/41328) 依据保留的权限审查终端输入 [@copyberry](https://github.com/copyberry) 
  - [#41331](https://github.com/openai/codex/pull/41331) 将时钟工具归类为内置控制工具 [@copyberry](https://github.com/copyberry) 
  - [#41336](https://github.com/openai/codex/pull/41336) 捕获绑定时保留缓存的 MCP 工具 [@copyberry](https://github.com/copyberry) 
  - [#41344](https://github.com/openai/codex/pull/41344) 捕获绑定时使用刷新后的 MCP 工具缓存 [@copyberry](https://github.com/copyberry) 
  - [#41349](https://github.com/openai/codex/pull/41349) 为生成的 Responses 输入项分配稳定的 ID [@copyberry](https://github.com/copyberry) 
  - [#41354](https://github.com/openai/codex/pull/41354) 在终端输入审查中拒绝 NUL 字节 [@copyberry](https://github.com/copyberry) 
  - [#41357](https://github.com/openai/codex/pull/41357) 支持压缩共享运行记录的衍生链 [@copyberry](https://github.com/copyberry) 
  - [#41360](https://github.com/openai/codex/pull/41360) 在 App Server 启动时统计 Codex 主目录的空间占用 [@copyberry](https://github.com/copyberry) 
  - [#41364](https://github.com/openai/codex/pull/41364) 测试已压缩共享运行记录的恢复 [@copyberry](https://github.com/copyberry) 
  - [#41365](https://github.com/openai/codex/pull/41365) 将发给用户的异步消息限定为提问 [@copyberry](https://github.com/copyberry) 
  - [#41368](https://github.com/openai/codex/pull/41368) 使 Windows shell 指引与执行器平台保持一致 [@copyberry](https://github.com/copyberry) 
  - [#41375](https://github.com/openai/codex/pull/41375) 在会话启动时预加载插件推荐 [@copyberry](https://github.com/copyberry) 
  - [#41380](https://github.com/openai/codex/pull/41380) 明确主动进行多智能体任务委派的指引 [@copyberry](https://github.com/copyberry) 
  - [#41384](https://github.com/openai/codex/pull/41384) 支持为线程中的 shell 命令配置超时时间 [@copyberry](https://github.com/copyberry) 
  - [#41385](https://github.com/openai/codex/pull/41385) 为 Guardian 的每次分类分配独立的轮次标识 [@copyberry](https://github.com/copyberry) 
  - [#41392](https://github.com/openai/codex/pull/41392) 添加共享的 Guardian 上下文原语 [@copyberry](https://github.com/copyberry) 
  - [#41393](https://github.com/openai/codex/pull/41393) 禁用 unified exec 时仍支持单次 exec 执行 [@copyberry](https://github.com/copyberry) 
  - [#41396](https://github.com/openai/codex/pull/41396) 在远程插件状态变化时刷新运行时 [@copyberry](https://github.com/copyberry) 
  - [#41400](https://github.com/openai/codex/pull/41400) 授权失败后刷新 MCP HTTP 辅助程序提供的请求头 [@copyberry](https://github.com/copyberry) 
  - [#41403](https://github.com/openai/codex/pull/41403) 将云任务凭据的使用范围限制为受信任的源 [@copyberry](https://github.com/copyberry) 
  - [#41413](https://github.com/openai/codex/pull/41413) 优化历史记录条目查找 [@copyberry](https://github.com/copyberry) 
  - [#41416](https://github.com/openai/codex/pull/41416) 为 App Server 通知添加媒体过滤功能 [@copyberry](https://github.com/copyberry) 
  - [#41421](https://github.com/openai/codex/pull/41421) 支持为每个 MCP 工具单独设置输出限制 [@copyberry](https://github.com/copyberry) 
  - [#41422](https://github.com/openai/codex/pull/41422) 添加共用的 Guardian 对话记录收集功能 [@copyberry](https://github.com/copyberry) 
  - [#41424](https://github.com/openai/codex/pull/41424) 在嵌套智能体派生过程中保留上下文基线 [@copyberry](https://github.com/copyberry) 
  - [#41427](https://github.com/openai/codex/pull/41427) 从函数调用输出通知中过滤掉媒体内容 [@copyberry](https://github.com/copyberry) 
  - [#41429](https://github.com/openai/codex/pull/41429) 保留每个轮次最后选定的步骤上下文 [@copyberry](https://github.com/copyberry) 
  - [#41432](https://github.com/openai/codex/pull/41432) 为中断的轮次运行执行器钩子 [@copyberry](https://github.com/copyberry) 
  - [#41435](https://github.com/openai/codex/pull/41435) 允许在子智能体停止时运行内置浏览器清理钩子 [@copyberry](https://github.com/copyberry) 
  - [#41436](https://github.com/openai/codex/pull/41436) 响应 TTY 子进程发出的终端查询 [@copyberry](https://github.com/copyberry) 
  - [#41447](https://github.com/openai/codex/pull/41447) 支持 `openai/elicitation` 表单请求 [@copyberry](https://github.com/copyberry) 
  - [#41448](https://github.com/openai/codex/pull/41448) 明确默认协作模式下的问题处理方式 [@copyberry](https://github.com/copyberry) 
  - [#41449](https://github.com/openai/codex/pull/41449) 重命名 Seatbelt 的只读平台默认策略 [@copyberry](https://github.com/copyberry) 
  - [#41452](https://github.com/openai/codex/pull/41452) 报告代码模式主机请求的耗时 [@copyberry](https://github.com/copyberry) 
  - [#41454](https://github.com/openai/codex/pull/41454) 在执行主机反复发生故障后将目标标记为受阻 [@copyberry](https://github.com/copyberry) 
  - [#41456](https://github.com/openai/codex/pull/41456) 在执行器插件钩子中支持应用目标 [@copyberry](https://github.com/copyberry) 
  - [#41457](https://github.com/openai/codex/pull/41457) 从模型目录获取主动使用多智能体的指令 [@copyberry](https://github.com/copyberry) 
  - [#41461](https://github.com/openai/codex/pull/41461) 从模型目录获取异步用户消息的描述 [@copyberry](https://github.com/copyberry) 
  - [#41464](https://github.com/openai/codex/pull/41464) 更新会话元数据时保留权限 [@copyberry](https://github.com/copyberry) 
  - [#41467](https://github.com/openai/codex/pull/41467) 使用 App Server 提供的模型列表刷新 TUI 模型选择器 [@copyberry](https://github.com/copyberry) 
  - [#41476](https://github.com/openai/codex/pull/41476) 为发布版二进制文件使用 rules_rs 平台 [@copyberry](https://github.com/copyberry) 
  - [#41477](https://github.com/openai/codex/pull/41477) 将内置 Rust 资源整理到资源目录下 [@copyberry](https://github.com/copyberry) 
  - [#41562](https://github.com/openai/codex/pull/41562) 在继续执行目标时保留各轮次之间的承接关系 [@copyberry](https://github.com/copyberry) 
  - [#41567](https://github.com/openai/codex/pull/41567) 从线程持有的设置快照中恢复其工作目录 [@copyberry](https://github.com/copyberry) 
  - [#41569](https://github.com/openai/codex/pull/41569) 加固诊断报告上传机制 [@copyberry](https://github.com/copyberry) 
  - [#41570](https://github.com/openai/codex/pull/41570) 修正主动使用多智能体的指令中的语法错误 [@copyberry](https://github.com/copyberry) 
  - [#41586](https://github.com/openai/codex/pull/41586) 为编辑器添加 Vim 搜索跳转功能 [@copyberry](https://github.com/copyberry) 
  - [#41613](https://github.com/openai/codex/pull/41613) 将 Vim 历史记录测试移至历史记录搜索模块 [@copyberry](https://github.com/copyberry) 
  - [#41630](https://github.com/openai/codex/pull/41630) 更新测试以适配默认启用的 update_plan [@copyberry](https://github.com/copyberry) 
  - [#41660](https://github.com/openai/codex/pull/41660) 在历史记录压缩过程中保留 Guardian 授权 [@copyberry](https://github.com/copyberry) 
  - [#41666](https://github.com/openai/codex/pull/41666) 无需等待 Guardian 即可批准首次 Node REPL 执行 [@copyberry](https://github.com/copyberry) 
  - [#41673](https://github.com/openai/codex/pull/41673) 修复旧版 JediTerm 终端上的光标样式渲染问题 [@copyberry](https://github.com/copyberry) 
  - [#41683](https://github.com/openai/codex/pull/41683) 为环境 MCP 测试设置工作目录 [@copyberry](https://github.com/copyberry) 
  - [#41700](https://github.com/openai/codex/pull/41700) 支持采用包名格式的 MCP 服务器名称 [@copyberry](https://github.com/copyberry) 
  - [#41742](https://github.com/openai/codex/pull/41742) 在 TUI 的速率限制横幅中提供操作选项 [@copyberry](https://github.com/copyberry) 
  - [#41743](https://github.com/openai/codex/pull/41743) 在轮次元数据中标记历史记录摄取请求 [@copyberry](https://github.com/copyberry) 
  - [#41744](https://github.com/openai/codex/pull/41744) 将 update_plan 工具改为由用户主动启用 [@copyberry](https://github.com/copyberry) 
  - [#41803](https://github.com/openai/codex/pull/41803) 允许模型默认启用 Token 预算 [@copyberry](https://github.com/copyberry) 
  - [#41840](https://github.com/openai/codex/pull/41840) 在审批审查中使用异步栈预算 [@copyberry](https://github.com/copyberry) 
  - [#41846](https://github.com/openai/codex/pull/41846) 在压缩过程中保留 Guardian 审查证据 [@copyberry](https://github.com/copyberry) 
  - [#41852](https://github.com/openai/codex/pull/41852) 在压缩过程中保留用户对 Guardian 的回答 [@copyberry](https://github.com/copyberry) 
  - [#41853](https://github.com/openai/codex/pull/41853) 在 API 边界处对会话启动所用的 future 进行装箱 [@copyberry](https://github.com/copyberry) 
  - [#41857](https://github.com/openai/codex/pull/41857) 保留当前历史记录中用户对 Guardian 的回答 [@copyberry](https://github.com/copyberry) 
  - [#41858](https://github.com/openai/codex/pull/41858) 在 Guardian 从历史记录中丢弃过大的图像时保留用户文本 [@copyberry](https://github.com/copyberry) 
  - [#41861](https://github.com/openai/codex/pull/41861) 从 Guardian 审查中排除历史记录扩展工具 [@copyberry](https://github.com/copyberry) 
  - [#41921](https://github.com/openai/codex/pull/41921) 以插入模式开始新的 Vim 草稿 
  - [#41931](https://github.com/openai/codex/pull/41931) 提高 Guardian 对单条消息和对话记录的长度限制 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.152.0) 

<a name="section-128"></a>

##  2026年8月 

<a name="section-129"></a>

###   Codex App  26.831   

### 性能改进与问题修复

  - 修复了在新聊天中粘贴大量文本后聊天会卡住的问题。 
  - 改进了 Windows 上的启动恢复机制，重新连接后会清除已失效的启动错误提示。 
  - 修复了应用窗口隐藏时回复的流式输出会停滞的问题。 

<a name="section-130"></a>

###   Codex CLI 0.151.0   

````
$ npm install -g @openai/codex@0.151.0
````

查看详情  

## 新功能

  - 现在可以配置从可选 MCP 服务器发现工具时的宽限期（[#41199](https://github.com/openai/codex/pull/41199)）。 
  - 扩展程序现在可以在 MCP 工具结果传递给模型之前检查或替换这些结果（[#41202](https://github.com/openai/codex/pull/41202)）。 
  - 插件目录现在会整合各代码仓库的配置，并在报告无效的项目市场时继续显示有效插件（[#41208](https://github.com/openai/codex/pull/41208)）。 

## 错误修复

  - 在 TUI 的后续轮次中保留已恢复的权限配置方案，并防止 `/cd` 削弱沙盒限制（[#41192](https://github.com/openai/codex/pull/41192)）。 
  - 切换模型或回退到其他模型时，现在会根据所用模型正确设置可用工具和推理强度（[#41195](https://github.com/openai/codex/pull/41195)、[#41206](https://github.com/openai/codex/pull/41206)）。 
  - 远程沙盒现在会根据执行器实际使用的主目录、操作系统和路径约定来实施限制（[#41196](https://github.com/openai/codex/pull/41196)、[#41204](https://github.com/openai/codex/pull/41204)、[#41207](https://github.com/openai/codex/pull/41207)、[#41209](https://github.com/openai/codex/pull/41209)）。 
  - 在 app-server 响应中保留 MCP 工具和资源错误的结构化信息（[#41196](https://github.com/openai/codex/pull/41196)）。 
  - 将嵌套子智能体的 Token 用量计入根目标的预算（[#41183](https://github.com/openai/codex/pull/41183)）。 
  - 防止在权限状态变化后使用过期的 Guardian 分类结果授权操作（[#41196](https://github.com/openai/codex/pull/41196)）。 

## 维护工作

  - 新增了两项遥测，分别用于跟踪升级处理的 stdin 审查和远程执行器的 MCP 发现过程（[#41189](https://github.com/openai/codex/pull/41189)、[#41205](https://github.com/openai/codex/pull/41205)）。 
  - 提高了 Guardian WebSocket 测试和核心夹具测试在运行缓慢或并发度高的 CI 环境中的稳定性（[#41191](https://github.com/openai/codex/pull/41191)、[#41194](https://github.com/openai/codex/pull/41194)）。 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.151.0](https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.151.0)

  - [#41183](https://github.com/openai/codex/pull/41183) 将子智能体的 Token 用量计入根目标的预算 [@copyberry](https://github.com/copyberry) 
  - [#41189](https://github.com/openai/codex/pull/41189) 为 stdin 审查中的大小检查添加遥测 [@copyberry](https://github.com/copyberry) 
  - [#41191](https://github.com/openai/codex/pull/41191) 提高 Guardian WebSocket 测试的稳定性 [@copyberry](https://github.com/copyberry) 
  - [#41192](https://github.com/openai/codex/pull/41192) 在 TUI 会话中保留已恢复的权限配置方案 [@copyberry](https://github.com/copyberry) 
  - [#41193](https://github.com/openai/codex/pull/41193) 报告受远程插件同步影响的能力 [@copyberry](https://github.com/copyberry) 
  - [#41194](https://github.com/openai/codex/pull/41194) 加强核心测试夹具的启动断言 [@copyberry](https://github.com/copyberry) 
  - [#41195](https://github.com/openai/codex/pull/41195) 在 `ToolRouter` 中确定各模型最终使用的工具计划 [@copyberry](https://github.com/copyberry) 
  - [#41196](https://github.com/openai/codex/pull/41196) 改进沙盒、MCP 错误处理和审批结果缓存 [@copyberry](https://github.com/copyberry) 
  - [#41199](https://github.com/openai/codex/pull/41199) 支持配置可选 MCP 服务器的启动宽限期 [@copyberry](https://github.com/copyberry) 
  - [#41202](https://github.com/openai/codex/pull/41202) 允许扩展程序处理 MCP 工具结果 [@copyberry](https://github.com/copyberry) 
  - [#41204](https://github.com/openai/codex/pull/41204) 将执行器的主目录传递到沙盒上下文 [@copyberry](https://github.com/copyberry) 
  - [#41205](https://github.com/openai/codex/pull/41205) 跟踪执行器 MCP 发现过程的遥测数据 [@copyberry](https://github.com/copyberry) 
  - [#41206](https://github.com/openai/codex/pull/41206) 根据模型调整 Ultra 推理的回退逻辑 [@copyberry](https://github.com/copyberry) 
  - [#41207](https://github.com/openai/codex/pull/41207) 将执行器的操作系统信息传递到轮次环境 [@copyberry](https://github.com/copyberry) 
  - [#41208](https://github.com/openai/codex/pull/41208) 在目录请求中遵循各代码仓库的插件配置 [@copyberry](https://github.com/copyberry) 
  - [#41209](https://github.com/openai/codex/pull/41209) 按照执行器的路径语义匹配拒绝读取规则 [@copyberry](https://github.com/copyberry) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.151.0) 

<a name="section-131"></a>

###   Codex App  26.825   

### 性能改进和问题修复

  - 重命名 SSH 连接时，现在会保留已保存的聊天和项目。 

<a name="section-132"></a>

###   Codex CLI 0.150.1   

````
$ npm install -g @openai/codex@0.150.1
````

查看详情  

## 错误修复

  - 远程压缩现在默认将保留的图像计入 Token 预算，并根据需要移除较早的图像。（[#41003](https://github.com/openai/codex/pull/41003)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.150.1](https://github.com/openai/codex/compare/rust-v0.150.0...rust-v0.150.1)

  - [#41003](https://github.com/openai/codex/pull/41003) 将保留图像计入压缩预算的改动向后移植到 0.150 [@rhan-oai](https://github.com/rhan-oai) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.150.1) 

<a name="section-133"></a>

###   ChatGPT iOS 版  1.2026.230   

### 新功能

  - 现在可以按任务标题和对话内容搜索已连接主机上的任务。 
  - 编辑器中新增了小型指示器，可用于查看和调整推理强度。 
  - 新增全屏编辑器，方便编写较长的提示词。 
  - 现在可以为 ChatGPT、工作模式和 Codex 远程配置主屏幕快捷方式。 
  - 现在可以按需为选中的回复批注添加评论。 

### 改进和问题修复

  - 优化了长对话的加载方式，较早的消息会按需加载。 
  - 调整了任务列表的布局、排序和置顶方式，使其与桌面版更一致。 
  - 内嵌可视化内容现在会遵循 iOS 的外观和强调色设置。 

<a name="section-134"></a>

###   Codex CLI 0.150.0   

````
$ npm install -g @openai/codex@0.150.0
````

查看详情  

## 新功能

  - 在终端中，可使用 `@` 提及其他 Codex 任务，也可让智能体读取任务、创建任务或向任务发送消息。（[#40308](https://github.com/openai/codex/pull/40308)、[#40315](https://github.com/openai/codex/pull/40315)） 
  - 使用 `/copy` 时，现在可以选择复制完整回复、单个代码块或块引用。（[#39997](https://github.com/openai/codex/pull/39997)） 
  - 未命名的终端任务会自动获得能概括内容的标题，`/rename` 则会根据对话推荐一个可编辑的标题。（[#40492](https://github.com/openai/codex/pull/40492)、[#40495](https://github.com/openai/codex/pull/40495)） 
  - Markdown 链接在支持的终端中显示为可点击的标签，在其他环境中仍会显示 URL。（[#40471](https://github.com/openai/codex/pull/40471)） 
  - 可绑定快捷键来循环切换权限模式。在 Vim 模式中，按 `.` 可重复上一次编辑操作。（[#39873](https://github.com/openai/codex/pull/39873)、[#40521](https://github.com/openai/codex/pull/40521)） 
  - 正在执行的顶层轮次被中断时，新增的 `Interrupt` 钩子可运行命令或 MCP 处理程序。（[#40511](https://github.com/openai/codex/pull/40511)） 

## 问题修复

  - 不再从不受信任的项目加载项目级 `AGENTS.md` 指令。权限更改后，受管的拒绝读取规则仍会强制执行。（[#39837](https://github.com/openai/codex/pull/39837)、[#40004](https://github.com/openai/codex/pull/40004)） 
  - 改进了 app-server 诊断信息中的凭据脱敏，涵盖提供商、身份验证刷新和证明相关字段。（[#39993](https://github.com/openai/codex/pull/39993)） 
  - 修复了远程 MCP 的持有者令牌查找问题和必需 MCP 服务器的启动问题，同时保留对旧版执行器的兼容性。（[#39926](https://github.com/openai/codex/pull/39926)、[#39952](https://github.com/openai/codex/pull/39952)、[#39979](https://github.com/openai/codex/pull/39979)） 
  - 修复了以提升的权限设置 Windows 沙盒时的问题，以及用户路径包含 Unicode 字符时的启动别名问题。（[#39971](https://github.com/openai/codex/pull/39971)、[#40570](https://github.com/openai/codex/pull/40570)） 
  - 修复了 Unix 上分离进程仍占用终端或终端输出缓冲区已满时，运行时在关闭过程中卡住的问题。（[#40460](https://github.com/openai/codex/pull/40460)） 
  - 修复了 Amazon Bedrock 模型的对话压缩和多智能体兼容性问题。（[#39804](https://github.com/openai/codex/pull/39804)、[#39825](https://github.com/openai/codex/pull/39825)） 

## 更新日志

完整更新日志：[https://github.com/openai/codex/compare/rust-v0.149.0...rust-v0.150.0](https://github.com/openai/codex/compare/rust-v0.149.0...rust-v0.150.0)

  - [#39667](https://github.com/openai/codex/pull/39667) 跟踪 MCP 运行时刷新协调过程 [@copyberry](https://github.com/copyberry) 
  - [#39691](https://github.com/openai/codex/pull/39691) 支持配置 Guardian v2 复用父级压缩结果的行为 [@copyberry](https://github.com/copyberry) 
  - [#39700](https://github.com/openai/codex/pull/39700) 在配置或 sed 解析不安全时拒绝继续执行 [@copyberry](https://github.com/copyberry) 
  - [#39702](https://github.com/openai/codex/pull/39702) 在多智能体恢复测试中等待轮次完成事件 [@copyberry](https://github.com/copyberry) 
  - [#39703](https://github.com/openai/codex/pull/39703) 将全局作用域检查移至代码模式运行时 [@copyberry](https://github.com/copyberry) 
  - [#39706](https://github.com/openai/codex/pull/39706) 强化 Seatbelt 可写根目录的路径绑定 [@copyberry](https://github.com/copyberry) 
  - [#39707](https://github.com/openai/codex/pull/39707) 移除代码模式中多余的图像辅助函数测试 [@copyberry](https://github.com/copyberry) 
  - [#39709](https://github.com/openai/codex/pull/39709) 记录 TUI 应用事件的变体，但不记录其载荷 [@copyberry](https://github.com/copyberry) 
  - [#39712](https://github.com/openai/codex/pull/39712) 减少 unified exec 输出缓冲区的内存分配次数 [@copyberry](https://github.com/copyberry) 
  - [#39717](https://github.com/openai/codex/pull/39717) 通过环境变量传递 CI 工作流输入 [@copyberry](https://github.com/copyberry) 
  - [#39719](https://github.com/openai/codex/pull/39719) 停止在 V8 工作流中持久化检出凭据 [@copyberry](https://github.com/copyberry) 
  - [#39720](https://github.com/openai/codex/pull/39720) 提供浏览器设置导入的受管策略 [@copyberry](https://github.com/copyberry) 
  - [#39722](https://github.com/openai/codex/pull/39722) 在分析数据中跟踪多智能体 v2 创建智能体的调用 [@copyberry](https://github.com/copyberry) 
  - [#39726](https://github.com/openai/codex/pull/39726) 将用于建立 WebSocket 连接的 future 装箱 [@copyberry](https://github.com/copyberry) 
  - [#39731](https://github.com/openai/codex/pull/39731) 避免为已配置的 TUI 会话读取会话记录 [@copyberry](https://github.com/copyberry) 
  - [#39736](https://github.com/openai/codex/pull/39736) 移除执行器私有目录的创建逻辑 [@copyberry](https://github.com/copyberry) 
  - [#39738](https://github.com/openai/codex/pull/39738) 遵循模型默认值中的 Guardian 运行时设置 [@copyberry](https://github.com/copyberry) 
  - [#39741](https://github.com/openai/codex/pull/39741) 根据模型使用相应的自动审查结果指令 [@copyberry](https://github.com/copyberry) 
  - [#39744](https://github.com/openai/codex/pull/39744) 跳过对编辑器中较短输入的后处理 [@copyberry](https://github.com/copyberry) 
  - [#39746](https://github.com/openai/codex/pull/39746) 使用执行器信息刷新已恢复线程的能力根目录 [@copyberry](https://github.com/copyberry) 
  - [#39749](https://github.com/openai/codex/pull/39749) 要求文件系统后端实现目录遍历 [@copyberry](https://github.com/copyberry) 
  - [#39752](https://github.com/openai/codex/pull/39752) 支持选择未编译的权限配置方案 [@copyberry](https://github.com/copyberry) 
  - [#39755](https://github.com/openai/codex/pull/39755) 将受管开发者指令纳入要求 [@copyberry](https://github.com/copyberry) 
  - [#39756](https://github.com/openai/codex/pull/39756) 在 exec 服务器中缓存 shell 快照 [@copyberry](https://github.com/copyberry) 
  - [#39757](https://github.com/openai/codex/pull/39757) 统一使用 unified exec 执行 shell 命令 [@copyberry](https://github.com/copyberry) 
  - [#39761](https://github.com/openai/codex/pull/39761) 为 app-server 添加 MCP 事件流支持 [@copyberry](https://github.com/copyberry) 
  - [#39765](https://github.com/openai/codex/pull/39765) 在插件安装元数据中包含建议 ID [@copyberry](https://github.com/copyberry) 
  - [#39770](https://github.com/openai/codex/pull/39770) 更新内置的模型定义 [@copyberry](https://github.com/copyberry) 
  - [#39772](https://github.com/openai/codex/pull/39772) 统一使用 unified exec 执行 shell 命令 [@copyberry](https://github.com/copyberry) 
  - [#39776](https://github.com/openai/codex/pull/39776) 在启动或安装前验证 Codex App 的签名 [@copyberry](https://github.com/copyberry) 
  - [#39777](https://github.com/openai/codex/pull/39777) 首次建立 exec 连接时，遇到注册表临时故障会重试 [@copyberry](https://github.com/copyberry) 
  - [#39779](https://github.com/openai/codex/pull/39779) 支持配置工具结果遥测的限制 [@copyberry](https://github.com/copyberry) 
  - [#39782](https://github.com/openai/codex/pull/39782) 支持独立的具名函数调用输出 [@copyberry](https://github.com/copyberry) 
  - [#39784](https://github.com/openai/codex/pull/39784) 对会话记录迁移失败进行分类 [@copyberry](https://github.com/copyberry) 
  - [#39785](https://github.com/openai/codex/pull/39785) 支持自定义模型提供商的轮次成本遥测 [@copyberry](https://github.com/copyberry) 
  - [#39786](https://github.com/openai/codex/pull/39786) 支持由主机接受的 exec-server WebSocket 连接 [@copyberry](https://github.com/copyberry) 
  - [#39790](https://github.com/openai/codex/pull/39790) 移除 zsh 进程派生测试中重复的准备步骤 [@copyberry](https://github.com/copyberry) 
  - [#39791](https://github.com/openai/codex/pull/39791) 将独立的工具输出作为外部上下文处理 [@copyberry](https://github.com/copyberry) 
  - [#39792](https://github.com/openai/codex/pull/39792) 拒绝更新归父智能体所有的子智能体的设置 [@copyberry](https://github.com/copyberry) 
  - [#39794](https://github.com/openai/codex/pull/39794) 在完整的 Rust CI 流程中安装构建工具 [@copyberry](https://github.com/copyberry) 
  - [#39795](https://github.com/openai/codex/pull/39795) 在可配置的 TUI 状态行中添加主机名 [@copyberry](https://github.com/copyberry) 
  - [#39797](https://github.com/openai/codex/pull/39797) 在线程归档分析数据中加入线程上下文 [@copyberry](https://github.com/copyberry) 
  - [#39798](https://github.com/openai/codex/pull/39798) 将 rmcp 更新至 3.1.3 [@copyberry](https://github.com/copyberry) 
  - [#39802](https://github.com/openai/codex/pull/39802) 优化线程历史记录中不区分大小写的匹配 [@copyberry](https://github.com/copyberry) 
  - [#39804](https://github.com/openai/codex/pull/39804) 为 Amazon Bedrock 模型使用多智能体 V1 [@copyberry](https://github.com/copyberry) 
  - [#39807](https://github.com/openai/codex/pull/39807) 使用创建上下文完成预留的 PDF 上传 [@copyberry](https://github.com/copyberry) 
  - [#39809](https://github.com/openai/codex/pull/39809) 在核心 Windows shell 环境中保留 WINDIR [@copyberry](https://github.com/copyberry) 
  - [#39811](https://github.com/openai/codex/pull/39811) 仅在全磁盘策略下允许读取 macOS 偏好设置 [@copyberry](https://github.com/copyberry) 
  - [#39812](https://github.com/openai/codex/pull/39812) 检查路径是否存在时，避免生成可写根目录的例外项 [@copyberry](https://github.com/copyberry) 
  - [#39813](https://github.com/openai/codex/pull/39813) 推迟旧版文件系统策略的映射 [@copyberry](https://github.com/copyberry) 
  - [#39822](https://github.com/openai/codex/pull/39822) 保留未截断的 Guardian 分类器指令 [@copyberry](https://github.com/copyberry) 
  - [#39825](https://github.com/openai/codex/pull/39825) 为 Amazon Bedrock 使用 Responses 压缩 [@copyberry](https://github.com/copyberry) 
  - [#39827](https://github.com/openai/codex/pull/39827) 为设有 Token 预算的会话添加历史记录和笔记工具 [@copyberry](https://github.com/copyberry) 
  - [#39830](https://github.com/openai/codex/pull/39830) 重命名历史记录笔记扩展程序的配置选项 [@copyberry](https://github.com/copyberry) 
  - [#39837](https://github.com/openai/codex/pull/39837) 忽略不受信任项目中的项目指令 [@copyberry](https://github.com/copyberry) 
  - [#39847](https://github.com/openai/codex/pull/39847) 在响应元数据中包含上下文窗口 ID [@copyberry](https://github.com/copyberry) 
  - [#39852](https://github.com/openai/codex/pull/39852) 刷新 Noise 包时重置注册表重试状态 [@copyberry](https://github.com/copyberry) 
  - [#39864](https://github.com/openai/codex/pull/39864) 限制待处理输入预览的换行处理量 [@copyberry](https://github.com/copyberry) 
  - [#39870](https://github.com/openai/codex/pull/39870) 允许通过 `codex agents` 配置会话 [@copyberry](https://github.com/copyberry) 
  - [#39873](https://github.com/openai/codex/pull/39873) 添加用于循环切换 TUI 权限模式的快捷键 [@copyberry](https://github.com/copyberry) 
  - [#39876](https://github.com/openai/codex/pull/39876) 支持接入现有实时通话 [@copyberry](https://github.com/copyberry) 
  - [#39917](https://github.com/openai/codex/pull/39917) 在 exec-server 的 shell 快照中使用请求中的 PATH [@copyberry](https://github.com/copyberry) 
  - [#39926](https://github.com/openai/codex/pull/39926) 在执行器环境中解析 HTTP MCP 持有者令牌 [@copyberry](https://github.com/copyberry) 
  - [#39930](https://github.com/openai/codex/pull/39930) 跟踪远程 MCP 请求头使用的环境变量 [@copyberry](https://github.com/copyberry) 
  - [#39935](https://github.com/openai/codex/pull/39935) 对 MCP OAuth 端点强制执行颁发者绑定 [@copyberry](https://github.com/copyberry) 
  - [#39937](https://github.com/openai/codex/pull/39937) 限制 unified exec 输出增量帧的大小 [@copyberry](https://github.com/copyberry) 
  - [#39940](https://github.com/openai/codex/pull/39940) 为本地代码模式主机的启动预留更多时间 [@copyberry](https://github.com/copyberry) 
  - [#39941](https://github.com/openai/codex/pull/39941) 从选定的执行器中发现 HTTP MCP 服务器 [@copyberry](https://github.com/copyberry) 
  - [#39952](https://github.com/openai/codex/pull/39952) 遵循选定执行器对必需 MCP 服务器的要求 [@copyberry](https://github.com/copyberry) 
  - [#39953](https://github.com/openai/codex/pull/39953) 支持适配语音功能的配置和存在版本差异的构建 [@copyberry](https://github.com/copyberry) 
  - [#39957](https://github.com/openai/codex/pull/39957) 为 unified exec 添加内存中的 shell 快照 [@copyberry](https://github.com/copyberry) 
  - [#39958](https://github.com/openai/codex/pull/39958) 本地 exec 服务器不再通告 shell 快照 [@copyberry](https://github.com/copyberry) 
  - [#39961](https://github.com/openai/codex/pull/39961) 通过执行器的 WebSocket 连接测试浏览器 MCP 持有者令牌 [@copyberry](https://github.com/copyberry) 
  - [#39962](https://github.com/openai/codex/pull/39962) 保持 Guardian 审查与执行器 MCP 服务器隔离 [@copyberry](https://github.com/copyberry) 
  - [#39967](https://github.com/openai/codex/pull/39967) 将 pnpm 升级至 10.34.5 [@copyberry](https://github.com/copyberry) 
  - [#39969](https://github.com/openai/codex/pull/39969) 整合代码模式输出辅助函数的测试 [@copyberry](https://github.com/copyberry) 
  - [#39971](https://github.com/openai/codex/pull/39971) 修复以提升的权限设置 Windows 沙盒时的激活问题 [@copyberry](https://github.com/copyberry) 
  - [#39975](https://github.com/openai/codex/pull/39975) 在子智能体的 Guardian 审查中保留顶层用户授权 [@copyberry](https://github.com/copyberry) 
  - [#39976](https://github.com/openai/codex/pull/39976) 允许在 macOS 沙盒中查询信号量上限 [@copyberry](https://github.com/copyberry) 
  - [#39979](https://github.com/openai/codex/pull/39979) 保持 MCP 与旧版执行器的兼容性 [@copyberry](https://github.com/copyberry) 
  - [#39980](https://github.com/openai/codex/pull/39980) 在远程执行中强制执行环境网络策略 [@copyberry](https://github.com/copyberry) 
  - [#39981](https://github.com/openai/codex/pull/39981) 对需要自动审查的模型跳过风险评分 [@copyberry](https://github.com/copyberry) 
  - [#39985](https://github.com/openai/codex/pull/39985) 渲染策略后再截断 Guardian 指令 [@copyberry](https://github.com/copyberry) 
  - [#39991](https://github.com/openai/codex/pull/39991) 处理活动线程的剩余事件时保持 TUI 事件顺序 [@copyberry](https://github.com/copyberry) 
  - [#39992](https://github.com/openai/codex/pull/39992) 在导航时保持按键映射的操作描述一致 [@copyberry](https://github.com/copyberry) 
  - [#39993](https://github.com/openai/codex/pull/39993) 防止凭据写入 app-server 日志 [@copyberry](https://github.com/copyberry) 
  - [#39994](https://github.com/openai/codex/pull/39994) 添加对 Guardian 内部会话的支持 [@copyberry](https://github.com/copyberry) 
  - [#39995](https://github.com/openai/codex/pull/39995) 扩展浏览器和计算机使用的要求 [@copyberry](https://github.com/copyberry) 
  - [#39997](https://github.com/openai/codex/pull/39997) 为 `/copy` 添加选择器，以选择要复制的回复内容 [@copyberry](https://github.com/copyberry) 
  - [#39999](https://github.com/openai/codex/pull/39999) 对不受支持的模型隐藏快速模式状态 [@copyberry](https://github.com/copyberry) 
  - [#40000](https://github.com/openai/codex/pull/40000) 通过 app-server 提供浏览器和计算机使用的要求 [@copyberry](https://github.com/copyberry) 
  - [#40004](https://github.com/openai/codex/pull/40004) 权限更新后仍保留受管的拒绝读取规则 [@copyberry](https://github.com/copyberry) 
  - [#40005](https://github.com/openai/codex/pull/40005) 将申请提升权限的命令交由 Guardian 同步审查 [@copyberry](https://github.com/copyberry) 
  - [#40006](https://github.com/openai/codex/pull/40006) 显式同步 Git 信息补充功能的测试 [@copyberry](https://github.com/copyberry) 
  - [#40007](https://github.com/openai/codex/pull/40007) 在 App Server 中实现 Amazon Bedrock 设置 [@copyberry](https://github.com/copyberry) 
  - [#40009](https://github.com/openai/codex/pull/40009) 运行允许列表中的执行器插件停止钩子 [@copyberry](https://github.com/copyberry) 
  - [#40011](https://github.com/openai/codex/pull/40011) 显式同步 Git 信息补充功能的并发测试 [@copyberry](https://github.com/copyberry) 
  - [#40012](https://github.com/openai/codex/pull/40012) 为 MCP 停止钩子保留执行器上下文 [@copyberry](https://github.com/copyberry) 
  - [#40013](https://github.com/openai/codex/pull/40013) 在异步风险评分中复用 Guardian 审查结果 [@copyberry](https://github.com/copyberry) 
  - [#40015](https://github.com/openai/codex/pull/40015) 强化远程已安装插件的缓存一致性处理 [@copyberry](https://github.com/copyberry) 
  - [#40017](https://github.com/openai/codex/pull/40017) 跟踪轮次上下文创建和实时状态检查 [@copyberry](https://github.com/copyberry) 
  - [#40018](https://github.com/openai/codex/pull/40018) 添加浏览器和计算机使用配置 [@copyberry](https://github.com/copyberry) 
  - [#40020](https://github.com/openai/codex/pull/40020) 为执行器 Stop 钩子添加端到端测试 [@copyberry](https://github.com/copyberry) 
  - [#40021](https://github.com/openai/codex/pull/40021) 在取消工具调用时同时取消对应的 Guardian 审查 [@copyberry](https://github.com/copyberry) 
  - [#40024](https://github.com/openai/codex/pull/40024) 在 unified exec 中遵循细粒度沙盒审批结果 [@copyberry](https://github.com/copyberry) 
  - [#40028](https://github.com/openai/codex/pull/40028) 记录 Guardian V2 分类结果 [@copyberry](https://github.com/copyberry) 
  - [#40031](https://github.com/openai/codex/pull/40031) 保留 MCP 自动审查中的严格判定结果 [@copyberry](https://github.com/copyberry) 
  - [#40038](https://github.com/openai/codex/pull/40038) 支持挂起未完成的根轮次 [@copyberry](https://github.com/copyberry) 
  - [#40068](https://github.com/openai/codex/pull/40068) 报告运行时 MCP 连接状态 [@copyberry](https://github.com/copyberry) 
  - [#40150](https://github.com/openai/codex/pull/40150) 在 Guardian 分类器中使用线程来源元数据 [@copyberry](https://github.com/copyberry) 
  - [#40161](https://github.com/openai/codex/pull/40161) 允许 exec 调用方对新线程进行分类 [@copyberry](https://github.com/copyberry) 
  - [#40166](https://github.com/openai/codex/pull/40166) 在显示 TUI 光标前先移动光标 [@copyberry](https://github.com/copyberry) 
  - [#40169](https://github.com/openai/codex/pull/40169) 为补丁审批的分页功能添加回归测试 [@copyberry](https://github.com/copyberry) 
  - [#40174](https://github.com/openai/codex/pull/40174) 在消息元数据中保留内容项类型 [@copyberry](https://github.com/copyberry) 
  - [#40177](https://github.com/openai/codex/pull/40177) 要求扩展程序的提示词片段指定内容类型 [@copyberry](https://github.com/copyberry) 
  - [#40179](https://github.com/openai/codex/pull/40179) 归档线程树时关闭已恢复运行的后代线程 [@copyberry](https://github.com/copyberry) 
  - [#40180](https://github.com/openai/codex/pull/40180) 按内容类型对上下文片段进行分类 [@copyberry](https://github.com/copyberry) 
  - [#40184](https://github.com/openai/codex/pull/40184) 在合并后的消息中保留上下文标注 [@copyberry](https://github.com/copyberry) 
  - [#40186](https://github.com/openai/codex/pull/40186) 将独立运行的记忆请求标识为记忆整合 [@copyberry](https://github.com/copyberry) 
  - [#40196](https://github.com/openai/codex/pull/40196) 为用户输入和上下文片段标注内容类型 [@copyberry](https://github.com/copyberry) 
  - [#40200](https://github.com/openai/codex/pull/40200) 移除编辑器中的规划模式提醒 [@copyberry](https://github.com/copyberry) 
  - [#40221](https://github.com/openai/codex/pull/40221) 区分 Guardian 审查线程和子智能体 [@copyberry](https://github.com/copyberry) 
  - [#40257](https://github.com/openai/codex/pull/40257) 支持将 `cua_repl` 用作基于 Node REPL 的 MCP 服务器 [@copyberry](https://github.com/copyberry) 
  - [#40264](https://github.com/openai/codex/pull/40264) 截断消息时保留内容元数据 [@copyberry](https://github.com/copyberry) 
  - [#40266](https://github.com/openai/codex/pull/40266) 筛选派生智能体的历史记录时保留内容标注 [@copyberry](https://github.com/copyberry) 
  - [#40271](https://github.com/openai/codex/pull/40271) 回滚模型切换时保留内容标注 [@copyberry](https://github.com/copyberry) 
  - [#40273](https://github.com/openai/codex/pull/40273) 规范化压缩后的用户消息标注 [@copyberry](https://github.com/copyberry) 
  - [#40275](https://github.com/openai/codex/pull/40275) 对更多生成的上下文片段进行分类 [@copyberry](https://github.com/copyberry) 
  - [#40277](https://github.com/openai/codex/pull/40277) 省略不支持的媒体时保留标注 [@copyberry](https://github.com/copyberry) 
  - [#40280](https://github.com/openai/codex/pull/40280) 在远程压缩时为保留的图像分配预算 [@copyberry](https://github.com/copyberry) 
  - [#40281](https://github.com/openai/codex/pull/40281) 在图像准备过程中保留内容类型 [@copyberry](https://github.com/copyberry) 
  - [#40292](https://github.com/openai/codex/pull/40292) 为组装后的 Codex 软件包添加冒烟测试 [@copyberry](https://github.com/copyberry) 
  - [#40294](https://github.com/openai/codex/pull/40294) 按来源对模型内部上下文进行分类 [@copyberry](https://github.com/copyberry) 
  - [#40295](https://github.com/openai/codex/pull/40295) 将权限指令归类到 permissions 命名空间下 [@copyberry](https://github.com/copyberry) 
  - [#40296](https://github.com/openai/codex/pull/40296) 为 Responses Lite 基础指令添加标注 [@copyberry](https://github.com/copyberry) 
  - [#40297](https://github.com/openai/codex/pull/40297) 在派生子智能体时保留开发者指令标注 [@copyberry](https://github.com/copyberry) 
  - [#40301](https://github.com/openai/codex/pull/40301) 将 Business Pro Lite 套餐标记为 Business Premium [@copyberry](https://github.com/copyberry) 
  - [#40302](https://github.com/openai/codex/pull/40302) 加强 bubblewrap 合成挂载注册表的隔离 [@copyberry](https://github.com/copyberry) 
  - [#40308](https://github.com/openai/codex/pull/40308) 添加用于管理 Codex 任务的 TUI 工具 [@copyberry](https://github.com/copyberry) 
  - [#40315](https://github.com/openai/codex/pull/40315) 为 TUI 编辑器添加任务提及功能 [@copyberry](https://github.com/copyberry) 
  - [#40321](https://github.com/openai/codex/pull/40321) 更新无帧实时模式的默认模型 [@copyberry](https://github.com/copyberry) 
  - [#40343](https://github.com/openai/codex/pull/40343) 缓存初始化时获取的执行器元数据 [@copyberry](https://github.com/copyberry) 
  - [#40363](https://github.com/openai/codex/pull/40363) 将本地环境变量转发到智能体插件 MCP 服务器 [@copyberry](https://github.com/copyberry) 
  - [#40368](https://github.com/openai/codex/pull/40368) 使用快照中的会话来源进行 MCP 投影 [@copyberry](https://github.com/copyberry) 
  - [#40376](https://github.com/openai/codex/pull/40376) 在 Unix 上声明支持 shell 快照 v2 [@copyberry](https://github.com/copyberry) 
  - [#40381](https://github.com/openai/codex/pull/40381) 在会话初始化过程中保留沙盒错误 [@copyberry](https://github.com/copyberry) 
  - [#40382](https://github.com/openai/codex/pull/40382) 向扩展程序工具提供调用来源 [@copyberry](https://github.com/copyberry) 
  - [#40393](https://github.com/openai/codex/pull/40393) 使用单个 Token 进行 Guardian V2 风险分类 [@copyberry](https://github.com/copyberry) 
  - [#40398](https://github.com/openai/codex/pull/40398) 提高执行器不匹配场景下 Stop 钩子测试的稳定性 [@copyberry](https://github.com/copyberry) 
  - [#40403](https://github.com/openai/codex/pull/40403) 预热更多 Guardian 采样 WebSocket 连接 [@copyberry](https://github.com/copyberry) 
  - [#40410](https://github.com/openai/codex/pull/40410) 加强智能体插件 MCP 环境覆盖层测试 [@copyberry](https://github.com/copyberry) 
  - [#40413](https://github.com/openai/codex/pull/40413) 列出技能时遵守响应预算 [@copyberry](https://github.com/copyberry) 
  - [#40420](https://github.com/openai/codex/pull/40420) 将 Guardian 策略表示为上下文片段 [@copyberry](https://github.com/copyberry) 
  - [#40422](https://github.com/openai/codex/pull/40422) 加强 Windows 更新程序命令执行的安全性 [@copyberry](https://github.com/copyberry) 
  - [#40423](https://github.com/openai/codex/pull/40423) 加强 Windows 文件 URI 转换的安全性 [@copyberry](https://github.com/copyberry) 
  - [#40431](https://github.com/openai/codex/pull/40431) 渲染 Guardian 审查证据时采用异步评分器的截断逻辑 [@copyberry](https://github.com/copyberry) 
  - [#40436](https://github.com/openai/codex/pull/40436) 为应用内本地自动化添加受管的控制开关 [@copyberry](https://github.com/copyberry) 
  - [#40437](https://github.com/openai/codex/pull/40437) 在父级轮次中报告已完成的子智能体活动 [@copyberry](https://github.com/copyberry) 
  - [#40438](https://github.com/openai/codex/pull/40438) 在 Bazel 的 Windows MSVC Rust 链接步骤中使用 rust-lld [@copyberry](https://github.com/copyberry) 
  - [#40441](https://github.com/openai/codex/pull/40441) 应用拒绝读取规则时，保留对 Windows 根目录的读取权限 [@copyberry](https://github.com/copyberry) 
  - [#40443](https://github.com/openai/codex/pull/40443) 在沙盒中批量发现能力根目录 [@copyberry](https://github.com/copyberry) 
  - [#40447](https://github.com/openai/codex/pull/40447) 重试失败的 shell 快照捕获操作 [@copyberry](https://github.com/copyberry) 
  - [#40449](https://github.com/openai/codex/pull/40449) 将同级智能体的完成事件发送到发起任务的轮次 [@copyberry](https://github.com/copyberry) 
  - [#40450](https://github.com/openai/codex/pull/40450) 通过功能标志控制是否启用内容项类型 [@copyberry](https://github.com/copyberry) 
  - [#40460](https://github.com/openai/codex/pull/40460) 防止 Unix PTY I/O 阻塞运行时关闭 [@copyberry](https://github.com/copyberry) 
  - [#40464](https://github.com/openai/codex/pull/40464) 在所有 app-server 输入中强制执行子智能体归属约束 [@copyberry](https://github.com/copyberry) 
  - [#40465](https://github.com/openai/codex/pull/40465) 记录 Guardian 分类器输入截断指标 [@copyberry](https://github.com/copyberry) 
  - [#40466](https://github.com/openai/codex/pull/40466) 在网络代理功能配置中添加凭据代理支持 [@copyberry](https://github.com/copyberry) 
  - [#40471](https://github.com/openai/codex/pull/40471) 在支持的终端中将 Markdown 链接渲染为可点击的标签 [@copyberry](https://github.com/copyberry) 
  - [#40472](https://github.com/openai/codex/pull/40472) 为扩展程序添加结构化的完整审批审查支持 [@copyberry](https://github.com/copyberry) 
  - [#40475](https://github.com/openai/codex/pull/40475) 更新 Windows 沙盒 ACL 时请求读取控制权限 [@copyberry](https://github.com/copyberry) 
  - [#40477](https://github.com/openai/codex/pull/40477) 通过父智能体重新加载多智能体 V2 的子智能体 [@copyberry](https://github.com/copyberry) 
  - [#40480](https://github.com/openai/codex/pull/40480) 添加仅限计算机使用的 Guardian v2 审查范围 [@copyberry](https://github.com/copyberry) 
  - [#40481](https://github.com/openai/codex/pull/40481) 支持为 Amazon Bedrock 使用受管的 AWS 访问密钥 [@copyberry](https://github.com/copyberry) 
  - [#40484](https://github.com/openai/codex/pull/40484) 在子环境中代理凭据别名 [@copyberry](https://github.com/copyberry) 
  - [#40486](https://github.com/openai/codex/pull/40486) 在轮次和工具分析数据中添加根轮次 ID [@copyberry](https://github.com/copyberry) 
  - [#40487](https://github.com/openai/codex/pull/40487) 将智能体角色加载逻辑提取到专用 crate 中 [@copyberry](https://github.com/copyberry) 
  - [#40488](https://github.com/openai/codex/pull/40488) 将轮次成本导出为 OTEL 指标 [@copyberry](https://github.com/copyberry) 
  - [#40489](https://github.com/openai/codex/pull/40489) 遵循受管网络配置的禁用设置 [@copyberry](https://github.com/copyberry) 
  - [#40490](https://github.com/openai/codex/pull/40490) 在启用凭据代理时加强项目配置的安全性 [@copyberry](https://github.com/copyberry) 
  - [#40491](https://github.com/openai/codex/pull/40491) 读取技能资源时遵守响应预算限制 [@copyberry](https://github.com/copyberry) 
  - [#40492](https://github.com/openai/codex/pull/40492) 为 TUI 线程生成能概括内容的标题 [@copyberry](https://github.com/copyberry) 
  - [#40494](https://github.com/openai/codex/pull/40494) 在 TUI 路由中隐藏临时系统线程 [@copyberry](https://github.com/copyberry) 
  - [#40495](https://github.com/openai/codex/pull/40495) 在 `/rename` 中根据对话内容推荐线程标题 [@copyberry](https://github.com/copyberry) 
  - [#40496](https://github.com/openai/codex/pull/40496) 将历史记录、笔记和异步消息作为控制工具进行跟踪 [@copyberry](https://github.com/copyberry) 
  - [#40497](https://github.com/openai/codex/pull/40497) 加强 Guardian 内部会话的隔离 [@copyberry](https://github.com/copyberry) 
  - [#40498](https://github.com/openai/codex/pull/40498) 延长 app-server 的模型刷新间隔 [@copyberry](https://github.com/copyberry) 
  - [#40499](https://github.com/openai/codex/pull/40499) 防止并发更新干扰启动时的会话记录迁移 [@copyberry](https://github.com/copyberry) 
  - [#40501](https://github.com/openai/codex/pull/40501) 在统一提及功能中移除重复的插件技能 [@copyberry](https://github.com/copyberry) 
  - [#40502](https://github.com/openai/codex/pull/40502) 在 AGENTS.md 状态摘要中简写主目录路径 [@copyberry](https://github.com/copyberry) 
  - [#40504](https://github.com/openai/codex/pull/40504) 根据套餐类型将网络安全 Trusted Access 链接指向相应目标 [@copyberry](https://github.com/copyberry) 
  - [#40508](https://github.com/openai/codex/pull/40508) 在线程时间线中持久化保存实时事件 [@copyberry](https://github.com/copyberry) 
  - [#40509](https://github.com/openai/codex/pull/40509) 新增线程产物的持久化模型 [@copyberry](https://github.com/copyberry) 
  - [#40511](https://github.com/openai/codex/pull/40511) 为被中断的轮次添加钩子 [@copyberry](https://github.com/copyberry) 
  - [#40521](https://github.com/openai/codex/pull/40521) 在 Vim 模式中支持按点号键重复上一次编辑操作 [@copyberry](https://github.com/copyberry) 
  - [#40523](https://github.com/openai/codex/pull/40523) 在首次失败后重试提供商身份验证命令 [@copyberry](https://github.com/copyberry) 
  - [#40528](https://github.com/openai/codex/pull/40528) 在审批审查中呈现终端输入 [@copyberry](https://github.com/copyberry) 
  - [#40533](https://github.com/openai/codex/pull/40533) 将扩展程序提示传入上下文窗口元数据 [@copyberry](https://github.com/copyberry) 
  - [#40539](https://github.com/openai/codex/pull/40539) 向上下文窗口注入历史记录笔记的相关提示 [@copyberry](https://github.com/copyberry) 
  - [#40544](https://github.com/openai/codex/pull/40544) 在图像生成分析数据中包含透明背景信息 [@copyberry](https://github.com/copyberry) 
  - [#40551](https://github.com/openai/codex/pull/40551) 根据轮次环境推导沙盒上下文 [@copyberry](https://github.com/copyberry) 
  - [#40554](https://github.com/openai/codex/pull/40554) 注册对话记录 v2 功能标志 [@copyberry](https://github.com/copyberry) 
  - [#40570](https://github.com/openai/codex/pull/40570) 在 Windows 批处理别名中保留 Unicode 路径 [@copyberry](https://github.com/copyberry) 
  - [#40585](https://github.com/openai/codex/pull/40585) 在分析数据中跟踪其余多智能体 v2 工具 [@copyberry](https://github.com/copyberry) 
  - [#40587](https://github.com/openai/codex/pull/40587) 限定记忆整合所用停止钩子的作用范围 [@copyberry](https://github.com/copyberry) 
  - [#40594](https://github.com/openai/codex/pull/40594) 在 Guardian 对话记录中保留对话上下文 [@copyberry](https://github.com/copyberry) 

[ GitHub 上的完整发布信息 ](https://github.com/openai/codex/releases/tag/rust-v0.150.0) 

<a name="section-135"></a>

###   浏览器扩展程序、站点工具和云端浏览器登录  26.820   

支持更多浏览器： 除 Chrome 外，您现在还可以在 Microsoft Edge、Brave、Opera 和 Vivaldi 中使用 [ChatGPT 浏览器扩展程序](chrome-extension.md)。请在 ChatGPT 桌面应用中打开设置 > 计算机使用，配置您的浏览器。这五款浏览器都支持在聊天中提及标签页，也都支持浏览器控制。Opera 不支持侧边栏聊天。

站点工具（WebMCP）： 在桌面应用的内置浏览器中，ChatGPT 工作和 Codex 可以使用[网站提供的工具](webmcp.md)与网页交互。请使用 GPT-5.6 Sol 或 GPT-5.6 Terra，并将桌面应用更新至最新版本。GPT-5.6 Luna 不支持站点工具，Enterprise 和 Edu 工作空间也无法使用此功能。

云端浏览器登录： 如果您的套餐支持此功能，在网页版、iOS 版或 Android 版中使用 ChatGPT 工作时，您可能会收到提示，请您通过云端浏览器[登录受支持的网站](browser.md#web-sign-in-to-a-website)。请在登录过程中填写登录信息，切勿在聊天中输入。云端浏览器会话与您的本地浏览器会话相互独立。Enterprise 和 Edu 工作空间无法使用网站登录功能。

这些功能是否可用取决于推出进度和工作空间设置。有关网站访问和操作确认的要求仍然适用。

### 性能改进和错误修复

  - 修复了从首页发起聊天时浏览器标签页提及信息丢失的问题。 
  - 改进了从右向左书写的聊天标题的显示效果，也改进了在编辑器中使用 Command 键配合方向键导航的体验。 

<a name="section-136"></a>

###   通过 Gmail、Slack 和 GitHub 事件触发计划任务   

现在，当 Gmail、Slack 或 GitHub 中发生受支持的事件时，ChatGPT 计划任务即可运行。您可以按发件人或主题筛选 Gmail 邮件，监控选定的 Slack 频道，或响应 pull request 的审查、评论、提交更新和合并等活动。

使用符合条件的套餐时，您可以在 ChatGPT 网页版和移动版中使用事件触发的任务。创建任务前，请先连接相应的应用，并授予其请求的访问权限。 Slack 上的 ChatGPT 应用必须加入每个受监控的频道，已连接的 GitHub 应用也必须有权访问每个受监控的代码仓库。

由事件触发的任务无法同时设置为定时运行。如果短时间内收到多个符合条件的事件，ChatGPT 可能会在一次运行中一并处理这些事件。 打开计划任务查看待处理的事件，或选择立即运行。

[了解如何通过应用事件触发计划任务](automations.md#web-trigger-tasks-from-app-events)。

<a name="section-137"></a>

###   Codex MCP 服务器命令已弃用   

`codex mcp-server` 命令现已弃用。请改用 [Codex App Server](app-server.md)。

2026 年 9 月 5 日更新： 该命令和独立的 `codex-mcp-server` 可执行文件均已移除。请参阅[迁移指南](mcp-server.md)。

<a name="section-138"></a>

###   Codex 和 ChatGPT 更新   

### 新功能

Apple 信息： 使用 [Apple 信息插件](plugins.md#app-use-apple-messages-from-codex)，您可以在 Mac 上阅读和搜索“信息”中的聊天记录，也可以起草或发送消息。macOS 版 ChatGPT 桌面应用的所有套餐均支持此插件。您可以在 ChatGPT 工作和 Codex 中使用此插件。默认情况下，ChatGPT 只有在您批准消息内容和收件人后才会发送消息。有关持续授权的风险、撤销授权的步骤，以及任务禁用审批提示时存在的已知问题，请参阅插件指南。

协作编辑站点： 在支持站点协作的情况下，所有者可以[邀请同一工作空间的活跃成员担任编辑者](sites.md#collaborate-on-a-site)。编辑者可以读取站点数据库中的实时数据、更新站点并保存版本。所有者首次发布站点后，编辑者还可以发布更改。站点的访问范围、设置、数据分析、所有权、版本恢复和编辑者访问权限仍由所有者管理。

可编辑的站点网址： 在支持编辑网址的情况下，所有者可以[更改现有站点由 ChatGPT 托管的网址](sites.md#change-a-site-url)，无需创建新的部署。旧网址会重定向到新网址。自定义域名是已有的独立功能，不受此设置影响。

计算机历史记录在欧洲上线： 欧洲经济区、瑞士和英国的 ChatGPT Pro、Business 和 Enterprise 用户现可在 macOS 版 ChatGPT 桌面应用中使用[计算机历史记录](customization/computer-history.md)。此功能默认关闭，使用前需启用记忆功能。Business 和 Enterprise 管理员必须先开放访问权限，工作空间成员才能自行决定是否开启此功能。

分享会话快照： 所有 Codex 套餐的用户都可以从 macOS 版 ChatGPT 桌面应用[分享本地 Codex 会话的只读快照](get-started-with-chatgpt.md#share-a-read-only-snapshot-of-a-codex-thread)。原会话发生变化时，快照不会随之更新。任何获得个人账户分享链接的人都可以打开链接。工作空间账户分享的链接仅限该工作空间的成员打开。Codex 会遮盖符合已知模式的机密信息，但快照中可能仍有敏感内容，请检查您分享的内容。要查看或撤销链接，请打开 [ChatGPT 数据控件](https://chatgpt.com/#settings/DataControls)，进入共享链接。

同步置顶会话： 您在 ChatGPT 桌面应用和 iOS 版应用中可以看到相同的[置顶聊天](projects.md#app-organize-projects-and-chats)。

<a name="section-139"></a>

###   Codex App  26.818   

包含截至 2026 年 8 月 23 日的更新。

### 性能改进和问题修复

  - 因应用更新而中断的本地聊天，只要符合条件，现在就会在应用重启后自动恢复。 
  - 切换聊天时，现在会保留草稿中的格式和提及内容。 
  - 修复了 Windows 虚拟桌面上编辑器背景显示为蓝色的问题。 

<a name="section-140"></a>

###   Codex 云端支持 GitLab（测试版）   

所有 ChatGPT 套餐均可试用 GitLab 集成。您可以将 GitLab 项目连接到 Codex 云端，为项目创建环境，然后在议题或合并请求中使用 `@codex` 启动任务。您还可以请求 Codex 对合并请求进行一次性审查或自动审查。

该集成在 Codex 云端运行。受管理工作空间的管理员可以禁用此连接器。要从 GitLab 触发活动，您必须有权配置相应的 webhook。如果您使用 GitLab Self-Managed 或 GitLab Dedicated，则必须由工作空间管理员配置连接，且通过 webhook 触发活动需要 GitLab 19.0 或更高版本。

如果 GitLab 省略了已折叠或过大的代码差异，Codex 就无法完成审查。

了解如何[将 Codex 与 GitLab 配合使用](third-party/gitlab.md)。

<a name="section-141"></a>

###   iOS 版 ChatGPT  1.2026.223   

### 新功能

  - 新增一项设置，可让 ChatGPT 在启动时直接进入 Codex 远程模式。 
  - 现已支持标准 MCP 表单和可编辑的消息审批请求。 
  - 已关联的文件夹现在会直接在文件面板中打开。 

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

<a name="section-142"></a>

###   将公开插件目录导出为 CSV 文件   

符合条件的 ChatGPT Enterprise 工作空间所有者和管理员可以下载 CSV 文件，查看其工作空间可见的公开插件。文件中包含插件、应用和聊天技能的名称和描述，以及开发者、版本、添加日期（UTC）和 OpenAI 验证元数据。

打开[管理 > 插件](https://chatgpt.com/admin/plugins)，选择公开，然后选择下载图标（导出 CSV）。导出数据来自公开目录的快照，该快照最多可能滞后 48 小时。导出文件不包含专为该工作空间创建的插件。 FedRAMP 工作空间不支持此导出功能。

详细了解[插件管理设置](enterprise/apps-and-connectors.md)。

<a name="section-143"></a>

###   Codex App  26.814   

### 性能改进与问题修复

  - 聊天活动发生变化时，侧边栏中的项目仍按已保存的顺序排列。 

<a name="section-144"></a>

###   计算机历史记录  26.810   

[计算机历史记录](customization/computer-history.md)是 macOS 版 ChatGPT 桌面应用中的一项需要用户主动启用的功能。它会根据您在不同应用和网站上的活动生成记忆和时间线，供 ChatGPT 和 Codex 使用。您可以选择记录哪些应用和网站上的活动，也可以暂停收集，并随时查看或删除历史记录。

计算机历史记录面向 ChatGPT Pro、Business 和 Enterprise 用户开放。Business 和 Enterprise 工作空间的管理员必须先开放访问权限，成员才能启用这项功能。首批开放地区不包括欧洲经济区（EEA）、瑞士和英国。

### 性能改进和问题修复

  - 切换聊天时，Markdown 编辑器现在会保留撤销和重做记录。 
  - 修复了刷新 pull request 评论时会出现重复评论的问题。 

<a name="section-145"></a>

###   Linux 桌面应用预览版与智能体配置导入   

<a name="section-146"></a>

### 在 Linux 上安装 ChatGPT 桌面应用

[Linux 版 ChatGPT 桌面应用](linux/linux-app.md)现已推出预览版，适用于搭载 x64 或 ARM64 处理器且运行受支持的 Ubuntu、Debian 或 Fedora 桌面发行版的设备。请下载与您的发行版对应的 `.deb` 或 `.rpm` 安装包，然后登录，即可处理项目和本地文件，并使用 Codex。

<a name="section-147"></a>

### 从其他智能体导入配置和近期工作内容

桌面应用支持 Claude Code、Claude Cowork 和 Cursor。您可以[导入指令、设置、技能、插件、项目和近期工作内容](import.md)，然后在设置 > 导入中开启自动更新，让已导入的内容保持同步。

在 Codex CLI 中，您也可以使用 `/import` 从 Claude Code 和 Cursor 导入受支持的配置和近期聊天记录。

<a name="section-148"></a>

###   推出 Daybreak Blue 和 Daybreak Red   

Daybreak 现为获批的安全防御人员提供两个访问级别：Daybreak Blue 和 Daybreak Red。在获得明确授权的安全工作中，您可以使用它们发现安全问题、实施修复并验证修复效果。

对于大多数安全防御工作，请先使用 Daybreak Blue。您可以通过它访问 GPT-5.6 Sol 等通用模型，用于漏洞发现、代码安全审查、检测工程、事件响应、恶意软件分析和补丁验证。

Daybreak Red 需单独审批。获批后，您可以访问 GPT-5.6 Cyber 等经过专项训练的模型，在授权范围内开展漏洞复现、漏洞利用验证、渗透测试、红队测试和复杂系统分析。

您必须通过[网络安全可信访问计划](cyber-safety.md#trusted-access-for-cyber)的审批才能获得访问权限。访问权限仅适用于获批的身份、工作空间或 API 组织及其项目，并且仅限于获批的模型和产品界面。Daybreak Red 需要单独审批和开通。即使您已有 Daybreak Blue 访问权限，也不会自动获得 Daybreak Red 访问权限。

请在隔离环境中工作，明确本次工作的范围，并使用遵循最小权限原则的[权限配置文件](permissions.md)。对于符合条件的操作，请配置[自动审查](sandboxing/auto-review.md)，以便在操作跨越沙盒边界前进行审查。

如需了解更多信息，请参阅[网络安全](cyber-safety.md)、[Codex 额度费率](pricing.md#credits-overview)和 [API Token 价格](https://developers.openai.com/zh-Hans/api/docs/pricing)。

<a name="section-149"></a>

###   ChatGPT iOS 版  1.2026.209   

### 改进与问题修复

  - 任务重新连接时，现在可以看到重连进度。检查连接期间，您仍可继续使用现有任务。 
  - 新任务在启动时会保留第一条提示词和附件，避免生成无法重新打开的空任务。 
  - 提升了编辑长提示词时的性能。 
  - 语音对话现在会按您的“后台对话”设置运行。 
  - 重新连接后，审批请求和需要用户输入的请求现在都能可靠恢复。对话记录中的审批详情也更清晰。 
  - 修复了完成目标后使用 `/goal` 发送后续提示词时出现的问题。 
  - 修复了任务列表卡死、任务标题消失、思考摘要闪烁以及对话记录崩溃的问题。 

<a name="section-150"></a>

###   Codex App  26.803   

### 性能改进与问题修复

  - 修复了在查找框中输入文字时可能意外修改当前打开的代码文件的问题。 
  - 将聊天移至工作树时，现在会保留所选的模型和思考级别。 
  - 搜索 @ 提及时，现在不区分大小写。 

<a name="section-151"></a>

###   Codex App  26.730   

### 新功能

  - 对于包含多个文件夹的项目，终端现在提供源文件夹的快捷方式。 

### 性能改进和问题修复

  - 修复了置顶聊天在侧边栏中重复显示的问题。 
  - 修复工作树配置时，其他项目文件夹仍可正常使用。 

<a name="section-152"></a>

##  2026年7月 

<a name="section-153"></a>

###   Codex 将于 8 月 31 日下线 GPT-5.4 和 GPT-5.4 mini   

自 2026 年 8 月 31 日起，如果您使用 ChatGPT 账号登录 Codex，将无法在 Codex 中使用 GPT-5.4 和 GPT-5.4 mini。您仍可通过 OpenAI API 使用这两个模型，也可在使用 API 密钥认证的 Codex 会话中继续使用它们。

请切换到以下推荐的替代模型：

  - 将 `gpt-5.4` 替换为 `gpt-5.6-terra`（GPT-5.6 Terra）。 
  - 将 `gpt-5.4-mini` 替换为 `gpt-5.6-luna`（GPT-5.6 Luna）。 

请在模型下线前更新所有使用其中任一模型的工作空间默认设置、已保存的模型设置、受管配置、自定义智能体和计划任务。

详情请参阅 [Codex 模型](models.md#deprecated-codex-models)和[工作空间模型可用性](enterprise/workspace-model-availability.md)。

<a name="section-154"></a>

###   录制与回放功能现已向欧盟、英国和瑞士开放   

[录制与回放](extend/record-and-replay.md)功能现已向欧盟、英国和瑞士开放。在 macOS 上，您可以演示一个工作流程，并将其转化为可复用的技能。要使用此功能，“计算机使用”功能也必须可用且已启用。

<a name="section-155"></a>

###   浏览器升级、跨代码仓库审查和图像编辑  26.727   

更新到最新版 ChatGPT 桌面应用后，浏览网页、审查代码和编辑生成的图像都更快捷、更方便。

<a name="section-156"></a>

### 更快地浏览网页和查找上下文

  - 在内置浏览器的地址栏中输入内容，即可重新打开浏览历史记录中匹配的网页。如果没有匹配项，可以用 Google 搜索。 
  - 在设置中管理浏览历史记录。如果某项任务需要找到您之前访问过的网页，可以让 ChatGPT 搜索浏览历史记录。 
  - 使用 Chrome 扩展程序，可以在侧边聊天中提及已打开的标签页，也可以将网页上选中的文本添加到聊天中。 
  - 在 Chrome 扩展程序中就任意 YouTube 视频提问，几秒钟内即可获得回答。 
  - 右键点击网页，选择询问 ChatGPT。 

详细了解[内置浏览器](browser.md)和 [Chrome 扩展程序](chrome-extension.md)。

<a name="section-157"></a>

### 跨代码仓库审查更改

您可以查看[多文件夹项目](projects.md#use-local-projects-for-folders-and-codebases)中的所有代码仓库，以及每个仓库中哪些行发生了更改。选择审查即可查看这些代码仓库中的代码差异，无需在各个审查视图之间切换。

<a name="section-158"></a>

### 细调生成的图像

在展开的查看器中打开生成的图像，即可在专注视图和画布视图之间切换。您可以为多张图像添加评论，选中要采用的评论，然后直接在当前对话中发送相应的修改请求。详细了解[图像生成](image-generation.md)。

### 其他改进和问题修复

  - 侧边栏新增了“活动视图”，方便您查看最近参与且需要关注的聊天。点击铃铛图标或按 Cmd/Ctrl+Opt+U 即可切换到新视图。 
  - 浏览器设置现在仅显示受支持的浏览器。 
  - 提高了程序包文件路径较长时在 Windows 上安装应用的可靠性。 
  - 改进了性能，并修复了其他问题。 

<a name="section-159"></a>

###   使用 ChatGPT 登录（测试版）   

“使用 ChatGPT 登录”功能的测试版正逐步向部分插件和合作伙伴站点开放，首批支持的服务包括 Airtable、GitLab、HubSpot、Notion、Supabase 和 Vercel。

从 ChatGPT 插件目录连接支持此功能的插件时，您可以通过“使用 ChatGPT 登录”功能，用更少的步骤创建或关联该服务的账户。在参与测试的合作伙伴站点上，您也可以选择使用 ChatGPT 登录来创建账户或登录已有账户。

这样，您就能更轻松地在 ChatGPT 和 Codex 中开始使用支持此功能的工具。

登录时，合作伙伴只会收到您的姓名、电子邮件地址和头像（如有）。您仍须单独查看并批准每个插件请求的访问权限。

<a name="section-160"></a>

###   iOS 版 ChatGPT  1.2026.202   

### 改进和问题修复

  - 语音对话现在会使用您选择的 ChatGPT 语音，并显示用量限制警告。 
  - 返回应用或使用面容 ID 解锁后，任务能更可靠地重新连接并继续运行。 
  - 在编辑器中提及插件时，自动补全现在与桌面版一致，补全建议也包含已安装插件提供的技能。 
  - 发送消息后，您仍可再次预览消息中引用的选中文本。 
  - 改进了目标控制功能，暂停或恢复目标时，进度显示更清晰。 
  - 内嵌可视化内容中的表格和视觉主题现在能更稳定地渲染。 
  - 查看工作空间中的大规模变更差异时，界面响应更快。 
  - 修复了恢复任务时所选模型发生变化的问题。 
  - 修复了开始处理提示词后编辑器可能卡住的问题。 
  - 修正了浏览器工具和计算机工具的标签、图标及占位输出。 

<a name="section-161"></a>

###   ChatGPT 语音和多文件夹项目  26.715   

ChatGPT 语音由 GPT-Live 提供支持。您可以在 ChatGPT 桌面应用中通过语音讨论工作，并协调聊天、工作和 Codex 三种模式中的任务。

在语音模式下开始新的聊天或任务，然后让 ChatGPT 在其他会话中启动任务、查看进度或调整任务方向。在 macOS 上，开启屏幕上下文即可分享[当前位于最前方的窗口快照](appshots.md)。

Plus、Pro、Business、Edu 和 Enterprise 套餐的用户可以在桌面应用中使用语音功能，也可以通过 [iOS 上的远程连接](remote-connections.md#set-up-mobile-access)使用。

现在，ChatGPT 桌面应用中的一个本地项目可以包含多个相关文件夹。在项目菜单中选择编辑项目，即可添加文件夹并选择主文件夹。新聊天和 Git 操作都使用主文件夹，应用也会在主文件夹中自动查找 `AGENTS.md`、技能和 `config.toml`。您仍然可以在项目的其他文件夹中搜索、读取和编辑文件。

了解如何开始使用 [ChatGPT 语音](features/voice.md)和[多文件夹本地项目](projects.md#use-local-projects-for-folders-and-codebases)。

### 性能改进和问题修复

本次更新还包含 26.721 版本中的修复。

  - 改进了使用屏幕阅读器在消息之间导航的体验。 
  - 修复了 Windows 上的 Git 检测问题。 
  - 修复了打开方式菜单因图标缺失而导致应用卡死的问题。 

<a name="section-162"></a>

###   ChatGPT iOS 版  1.2026.195   

### 新功能

  - 任务记录现支持内嵌显示 Mermaid 图表。 
  - Codex 任务现支持交互式表单。 
  - 在任务、主机或工作空间之间切换时，现在可以恢复尚未发送的提示。 

### 改进和问题修复

  - 任务列表现按最近活动排序，创建任务时也会显示不可用的主机。 
  - 编辑器现可预览选中的文本，切换到新任务时也更流畅。 
  - 使用目标功能时，现在可以恢复因遇到阻碍或达到用量上限而暂停的运行。 
  - 改进了计划进度的显示、快速模式控件和内嵌听写功能。 
  - 改进了远程功能的入门引导、编辑器内的操作提示和 iPad 上的导航体验。 
  - 修复了启动任务时任务列表出现重复条目可能导致应用意外关闭的问题。 
  - 修复了 iOS 18 上的任务操作和任务列表样式问题。 
  - 修复了编辑器间距和附件菜单内边距问题，以及转写状态指示重复显示的问题。 

<a name="section-163"></a>

###   ChatGPT iOS 版  1.2026.188   

### 新功能

  - Codex 任务现已支持内嵌可视化内容。 

### 改进与问题修复

  - 改进了在对话中创建和管理任务的体验，指向新建任务的链接也更加可靠。 
  - 优化了工具活动的显示样式和进度指示器。 
  - 改进了打开文件时的反馈。 
  - 优化了编辑器。即使提示较长或字号较大，控件也会始终显示在键盘上方。 
  - 修复了各个任务无法正确选择或恢复快速模式的问题。 
  - 修复了首次发送提示时所选审批预设未生效的问题。 
  - 修复了自动补全建议的背景显示问题，以及滑动时任务行失去响应的问题。 

<a name="section-164"></a>

###   Codex 现已集成到 ChatGPT 桌面应用中  26.707   

macOS 和 Windows 版 ChatGPT 桌面应用现已集成 Codex。如果您已经在使用 Codex App，可以像往常一样更新，原有的项目、设置和工作流都会保留。您可以将 Codex 设为默认视图。在 macOS 上，您还可以保留 Codex App 图标。

### 新功能

  - 您可以直接在应用中编辑 Markdown 和代码，添加行内批注，并让 Codex 修改选中的内容。 
  - 您可以通过 PR 聊天审查 GitHub 上的 pull requests，并结合上下文向 Codex 询问相关改动。您可以直接在应用中针对具体行提交审查意见，查看建议的补丁，并编辑、接受或拒绝这些补丁。 
  - 您可以为已发布的站点绑定自定义域名。 

### 性能改进和问题修复

  - 使用 GPT-5.6 时，计算机使用功能运行得更快了。 
  - Codex 工作时，您可以更轻松地跟踪任务进度和子智能体的活动。 
  - 插件管理已移至“设置”，管理起来更方便。 
  - 改进了恢复任务或发送后续消息时的权限处理。 
  - 完全访问权限的警告现在更清晰。同时启用完全访问权限和 Ultra 时，应用会显示一个对话框。 
  - 改进了 macOS 和 Windows 上的设置流程，涉及 macOS 上的安装、基于 Git 的工作流和 Windows 上的计算机使用功能。 
  - 修复了本地项目中的任务恢复问题，以及新用户引导流程中反复重试的问题。 
  - 修复了审查 pull request 时的滚动问题，并扩大了 Mermaid 图表中标签的显示区域。 
  - 提高了移动端连接的可靠性，并修复了 SSH 项目中的视频渲染问题。 
  - 另有其他性能改进和问题修复。 

<a name="section-165"></a>

###   ChatGPT iOS 版  1.2026.181   

### 新功能

  - 现在可以直接在对话中创建、搜索、打开和管理 Codex 任务，也可以从现有任务派生新任务。 
  - 新增筛选选项，可分别查看已暂存的更改、未暂存的更改、分支上的更改和上一轮对话中的更改，还可以选择分支进行比较。 
  - 现在可以将对话记录中选定的文本直接添加到编辑器。 
  - 发送前可以预览图片和文件附件。 
  - 现在可以直接在附件菜单中选择照片或使用相机拍摄。 
  - 新增连接快捷入口，并支持连接使用私钥认证的 SSH 主机或无需凭据的 SSH 主机。 
  - 现在可以在任务菜单中查看使用量限制和额度详情。 

### 改进与问题修复

  - 统一了任务列表中的术语，使委派任务的标题更清晰，并新增“需要输入”状态。 
  - 改进了任务首次加载以及应用回到前台时的恢复过程。 
  - 自动补全现在会自动选中第一条结果，按回车键即可采用。 
  - 调整模型、推理和快速模式设置时，更改仅对当前任务生效。 
  - 改进了任务管理操作和动态工具活动的展示方式。 
  - 侧边聊天中只有一个可用对话时，现在会直接打开该对话。 
  - 插件自动补全现在会列出已安装的插件并显示其图标。 
  - 工作空间的差异对比更准确，展开和折叠更改时也更便于浏览。 
  - 重新连接后会保留对话线程的状态，退出登录后也会保留主机配对信息。 
  - 修复了对话线程列表卡在加载状态、提示词模式死锁、图片未及时更新以及麦克风权限提醒异常的问题。 
  - 修复了摇动撤销功能异常，以及发送提示词后输入框无法重新获得键盘焦点的问题。 

<a name="section-166"></a>

##  2026年6月 

<a name="section-167"></a>

###   Codex 远程功能现已全面开放  26.623   

Codex 远程功能现已全面开放。您可以在 ChatGPT 移动应用中使用 Codex，在已连接的 Mac 或 Windows 主机上开始或继续工作，并在手机上查看进度、审批操作。

远程控制现在采用带身份验证的一对一二维码配对方式。每台 iOS 或 Android 设备都需要与要连接的每台主机单独配对。连接前，请将 ChatGPT 移动应用和 Codex App 更新至最新版本。自 2026 年 6 月 8 日起使用过的连接会保持配对状态。此前建立且自该日起未使用过的连接需要重新配对。

使用新的 [DigitalOcean 插件](https://chatgpt.com/plugins/share/5dc672c7116c44ff92595d48e72df522)，Codex 可以创建 DigitalOcean Droplet，配置 SSH 访问，并将该 Droplet 作为远程工作空间连接到 Codex App。

有关设置和故障排查的说明，请参阅[远程连接](remote-connections.md)。

### 性能改进和错误修复

  - 改进了远程连接中断并重新连接后的恢复机制。 
  - 连接应用后，消息输入框现在会立即恢复。 
  - 减少了 Codex 截屏时浏览器画面闪烁的情况。 

<a name="section-168"></a>

###   iOS 版 ChatGPT  1.2026.167   

### 新功能

  - 现在可以为每台主机单独设置个性风格，可选“友好”或“务实”。 
  - 现在可以直接在编辑器中修改目标。 
  - 在派生对话中新增了返回原对话的链接。 

### 改进与问题修复

  - 旁聊现在以独立对话的形式显示在编辑器上方，更容易找到。 
  - 改进了编辑器的自动补全功能，输入任意前缀即可补全匹配的命令、技能和插件。 
  - 现在可以更清楚地查看子智能体和任务的运行进度，以及工作树的创建进度。 
  - 修复了长对话的加载问题。 
  - 改进了工作空间内的文件搜索、代码审查草稿和运行过程中调整任务方向的体验，也改进了主机设置和恢复流程。 
  - 修复了使用面容 ID 解锁、停止生成回复、已折叠的区块以及深色模式下的主机指示标记等方面的问题。 

<a name="section-169"></a>

###   录制与回放及远程任务交接  26.616   

### 新功能

  - macOS 新增[录制与回放](extend/record-and-replay.md)功能，可将您演示的工作流程转化为可复用的技能。首批开放地区不包括欧洲经济区、英国和瑞士。您或您的管理员还必须启用“计算机使用”。 
  - [自动化](automations.md)运行历史记录新增批量操作。您可以将所有运行记录标为已读，也可以归档符合条件的记录。 
  - 现在支持[在本地主机与远程主机之间移交对话](remote-connections.md#hand-off-a-task-between-hosts)。您可以将对话转移到已连接主机上的对应项目，并在那里继续对话。Codex 也可以为您协调交接。 

<a name="section-170"></a>

### 性能改进与错误修复

  - 新增用于管理 SSH 连接的[深层链接](reference/commands.md#section-10)。 
  - 改进了浏览器功能。将草稿状态的浏览器会话转移到服务器时，可见标签页的路由和批注都会保留。 
  - 另有其他性能改进与错误修复。 

<a name="section-171"></a>

###   Codex 向欧洲经济区、英国和瑞士开放更多功能  26.611   

Codex App 正逐步向欧洲经济区、英国和瑞士的用户开放以下功能：

  - 这些地区的用户现在可以在 macOS 和 Windows 上使用[计算机使用](computer-use.md)功能。Codex 可以查看屏幕内容，通过点击和键入文字来操作桌面应用。 
  - 对于需要使用 Chrome 登录状态的浏览器任务，您现在可以使用 [Codex Chrome 扩展程序](chrome-extension.md)。Codex 可以在后台跨标签页执行任务，无需接管您的浏览器。 
  - 启用[记忆](customization/memories.md)后，Codex 可以记住有用的偏好设置、常用工作流程、技术栈和代码仓库约定。在欧洲经济区、英国和瑞士，记忆功能默认关闭。 
  - 使用 macOS 的 ChatGPT Pro 订阅用户可以主动启用 [Chronicle](customization/computer-history.md) 的研究预览版。这项功能可帮助 Codex 根据近期的屏幕内容形成记忆。 

<a name="section-172"></a>

###   ChatGPT iOS 版  1.2026.160   

### 新功能

  - 新增工作空间文件浏览器，您可以预览文件，并在提示中插入指向工作空间路径的链接。 
  - 新增目录选择器，您可以在新建线程时选择工作空间文件夹。 
  - 审查有改动的文件时，现在可以一次展开或折叠所有差异。 
  - 新增 MCP 审批选项，您可以选择仅在当前聊天中允许所请求的操作，也可以让授权适用于多个聊天。 
  - Codex 消息和计划现在支持 LaTeX 渲染。 

### 改进与问题修复

  - 改进了运行中的线程、排队中的提示、旁支聊天和子智能体的状态指示。 
  - 改进了配对和入门引导流程。错误提示更清晰，支持手动输入配对码，配对后的主机选择也更可靠。 
  - 改进了任务列表恢复、重连时的状态处理以及按主机刷新的功能，并提升了线程性能。 
  - 改进了 Codex 个人资料分享功能、活动记录和设置页面布局。 
  - 改进了目标工作流程。编辑器中新增了快捷入口，目标消息支持的操作与桌面端保持一致，恢复任务后也能更好地处理问题。 
  - 改进了助手消息的操作选项、聊天记录布局以及向用户显示的速率限制名称。 
  - 修复了线程列表中的滑动操作卡住、重新打开新线程时消息重复、创建的子智能体被列为顶级任务，以及发送提示时出现误导性连接错误提示的问题。 

<a name="section-173"></a>

###   用量上限重置与浏览器开发者模式  26.609   

### 新功能

  - Plus 和 Pro 用户现在可以累积重置速率限制的次数。功能上线时可免费重置一次，当前活动期间还可通过[邀请好友和同事](pricing.md#invite-friends-and-coworkers)获得更多重置次数。符合条件的 Business 成员可通过另一项推荐计划邀请同事，为工作空间获得共享额度。 
  - 在 Chrome 或 Codex 应用内浏览器中使用浏览器功能时，现可启用[开发者模式](browser.md#app-developer-mode)。在此模式下，Codex 可在受控范围内访问 Chrome 开发者工具协议（CDP），进行性能分析，并深入排查与网络流量、控制台输出、运行时错误和页面状态有关的问题。 
  - 应用的编辑器新增 `/init` 命令，可按与 Codex CLI 相同的初始化流程创建项目指令。 
  - 现在可以自定义 macOS 程序坞中的 Codex 图标，可选浅色或深色样式。 
  - 欧洲经济区、英国和瑞士以外的 Enterprise 用户现可使用“计算机使用”功能。 
  - 在 Windows 上，您现在可以按应用配置“计算机使用”功能的访问权限。 
  - 命令菜单新增未读聊天区域，默认选中最近更新的未读聊天。 

### 性能改进与问题修复

  - 优化了 CDP 和 DOM 快照，减少了与浏览器的往返通信，使浏览器操作速度最高可达原来的两倍。 
  - 命令、浏览器、集成和来源的活动摘要现在更易理解。已完成的聊天也能更清楚地展示文件、自动化及其他可长期保留的产出。 
  - 插件管理现在也涵盖工作空间插件。安装或移除插件后，插件状态能更可靠地刷新。您还可以为已共享的插件上传新版本，并保留原有的访问权限。 
  - 达到用量上限时，错误提示现在会直接显示有关套餐和工作空间的指引。如果重置时间已知，提示中也会显示该时间。 
  - 新增 Cmd+Enter 和 Ctrl+Enter 快捷键，可用于提交自定义审批反馈。 
  - 修复了浏览器功能处理下载时的问题，并改进了开发者模式的故障恢复和诊断功能。 
  - 修复了定时自动化未按所选审批模式运行的问题。还修复了手动调整项目顺序、拖动浏览器标签页、切换右侧面板后调整 MCP 应用大小，以及点击 ChatGPT 对话引用时的问题。 
  - 修复了影响以下操作或功能的问题：恢复后台智能体标签页、生成提交和 pull request 消息、更新侧边栏中的 pull request 状态、通过二维码配对 Codex 移动版、远程控制的 MFA、远程 SSH 安装与连接、更新程序提示，以及非默认缩放比例下的浮层定位。 
  - 其他性能改进与问题修复。 

<a name="section-174"></a>

###   Codex App  26.608   

### 新功能

  - 新增[导入到 Codex](import.md) 流程，支持从 Claude Code 和 Claude Cowork 导入兼容的配置。首次使用时也可在引导流程中完成导入。 
  - 重新设计了插件页面，新增独立标签页，支持按市场和类别筛选插件，也可使用键盘导航，安装入口更加清晰。 
  - 扩大了“设置”的搜索范围，现在可以找到更多面板中的选项，包括 Git 和宠物设置。 

### 性能改进和错误修复

  - 修复了窄布局下目标计时器与其他界面元素重叠的问题。 
  - 减少了当前目标持续运行期间的未读通知。 
  - 让代码审查中的文件差异按文件树中的顺序显示。 
  - 改进了窗口在 Windows 10 等不支持半透明背景效果的系统上的渲染表现。 
  - 另有其他性能改进和错误修复。 

<a name="section-175"></a>

###   ChatGPT iOS 版  1.2026.153   

### 新功能

  - 新建会话时，您现在可以选择分支、创建工作树并运行环境配置脚本。 
  - 新增 Codex 个人资料页面，可查看使用情况统计和 Token 使用情况图表。 
  - 现在可以在 Codex 移动版中使用 `/goal` 创建和管理目标。 
  - 查看有改动的文件时，您现在可以在相应代码行添加审查评论。 
  - 现在可以选中对话记录中的文本，针对所选内容在侧边聊天中提问。 
  - 现在可以编辑最近发送的一条提示词。 

### 改进和问题修复

  - 改进了对 Windows 主机上附件的支持。 
  - 技能和插件现在直接显示在编辑器的输入内容中。 
  - 会话运行期间，侧边聊天和排队中的提示词现在更容易看到。 
  - 改进了消息样式、导航、工具活动显示和面容 ID 的使用体验，优化了已归档会话的浏览体验，并完善了会话界面的细节。 

<a name="section-176"></a>

###   Codex App 更新  26.602   

### 新功能

  - [个人资料](reference/settings.md#section-2)新增了活动概览和分享卡片。您可以查看自己使用 Codex 的亮点，并保存个人资料卡片。如果您使用的是面向个人用户的 ChatGPT 套餐，还可以分享卡片。 

### 性能改进与问题修复

  - 改进了计算机使用功能的启动准备流程，以及应用窗口快照的错误报告机制。 
  - 修复了浏览器和审查界面的多项问题，涉及浏览器全屏时的编辑器控件、十六进制颜色值对应的色块，以及终端滚动条和动画中的差异统计信息的对齐问题。 
  - 在新用户引导流程中增加了更多角色选项，以便 Codex 在您首次使用时提供更符合您角色的建议。 
  - 修复了安装插件后写入配置时的问题。 
  - 进一步提升了性能，并修复了其他问题。 

<a name="section-177"></a>

###   使用“站点”构建和部署网站   

[站点](sites.md)现已在 Codex App 中开放预览。您可以使用“站点”插件创建、保存、部署和检查由 OpenAI 托管的网站、仪表板、内部工具、Web 应用和游戏。

在应用侧边栏中打开站点，即可返回您的项目，并管理托管环境中的环境变量和密钥。

ChatGPT Business 工作空间默认包含“站点”功能。ChatGPT Enterprise 管理员可以通过基于角色的访问控制 (RBAC) 为相应角色启用“站点”。

<a name="section-178"></a>

###   ChatGPT iOS 版  1.2026.146   

### 新功能

  - 现在可以为 Codex 启用面容 ID 或密码锁。 
  - 新增设置页面，您可以选择让后续消息默认排队等待或立即引导当前任务，也可以开启或关闭代码差异视图中的自动换行。 
  - 现在支持通过 SSH 连接到 Windows 计算机。 

### 改进与问题修复

  - 现在可以使用 `/side <prompt>` 提出第一个问题并开启旁支对话。 
  - 改进了后续提示词和 Codex 主屏幕，也优化了查看已更改文件的体验。 
  - 修复了重新连接、归档对话线程、加载任务和连接主机时出现的问题。 

<a name="section-179"></a>

###   在 Codex 中使用 Amazon Bedrock   

Codex 现在可以通过 Amazon Bedrock 使用受支持的 OpenAI 模型。 您可以[将 Amazon Bedrock 配置为模型提供商](amazon-bedrock.md)，在本地运行 Codex，并使用由 AWS 管理的身份验证、账户控制和计费功能。

<a name="section-180"></a>

###   终端位置设置  26.601   

### 新功能

  - 新增了默认终端位置选项，可在[常规设置](reference/settings.md#section-1)中找到。 启用底部面板后，您可以选择通过终端快捷键或环境操作打开终端标签页时，将其显示在底部面板还是右侧面板。 

### 性能改进与问题修复

  - 进一步优化了性能，并修复了其他问题。 

<a name="section-181"></a>

##  2026年5月 

<a name="section-182"></a>

###   Windows 现已支持计算机使用和移动端访问  26.527   

### 新功能

  - Windows 现已支持[计算机使用](computer-use.md)。Codex 执行任务时，可以查看屏幕内容、点击和输入文字，在前台操作 Windows 桌面应用。 
  - [远程控制](remote-connections.md)现已支持 Windows 设备。您可以通过 iOS 或 Android 版 ChatGPT，也可以通过运行 Codex 的 Mac，在 Windows 设备上启动 Codex 任务并远程查看进度。 
  - [个人资料部分](reference/settings.md#section-2)现在会显示您的个人资料详情、使用情况统计和 Token 活动记录。 
  - 本地项目和工作树现已支持线程协调。您明确要求时，Codex 可以启动单独的后台线程。 
  - 在 Codex App 中搜索历史线程时，现在也可以按对话内容和 Git 分支名称搜索。 
  - 在整个应用中，每个后台子智能体现在都有固定的标识图标。 
  - 在键盘快捷键设置中，现在可以按下按键来查找对应的快捷键，也可以一次重置所有快捷键。 
  - 改进了从 Chrome 中的 Google 文档、表格和幻灯片标签页获取上下文的功能。 

### 性能改进和错误修复

  - 进一步提升了性能，并修复了一些错误。 

<a name="section-183"></a>

###   GPT-5.3-Codex 和 GPT-5.2 已弃用   

如果您使用 ChatGPT 账号登录 Codex，GPT-5.3-Codex 和 GPT-5.2 这两个可选模型现已弃用。使用 API 密钥的工作流不受影响。

请使用当前的 Codex 模型，例如 GPT-5.5、GPT-5.4 或 GPT-5.4 mini。请参阅 [Codex 模型](models.md#deprecated-codex-models)了解哪些模型可用，并参阅 [Codex 定价](pricing.md#credits-overview)了解额度费率。

<a name="section-184"></a>

###   iOS 版 ChatGPT  1.2026.139   

### 新功能

  - 现在可以通过聚焦搜索或快捷指令直接打开 Codex 移动版。 
  - 现在可以浏览已归档的 Codex 对话。 
  - 新增 `/side` 命令，可用于开启旁支对话。 
  - 新增保存或复制已渲染图像的选项。 

### 改进与问题修复

  - 改进了 iPad 键盘快捷键。 
  - 提高了初始设置和重新启动时的可靠性。 
  - 修复了与任务进度、加载已归档的对话、预览代码更改和切换主机有关的问题。 

<a name="section-185"></a>

###   应用快照、目标模式等更新  26.519   

macOS 版 Codex App 现已支持[应用快照](appshots.md)。同时按下左右两个 Command 键，即可将最前方应用窗口的截图和可获取的文本发送给 Codex。这样，Codex 就能根据另一个应用中的上下文开展工作，您无需手动复制、粘贴或描述窗口内容。

本次更新还包括以下内容：

  - [目标模式](prompting.md#goal-mode)已结束实验阶段，现可在 Codex App、IDE 扩展程序和 CLI 中使用。在目标模式下，您可以让 Codex 围绕一个明确的目标持续工作数小时，甚至数天。 
  - [远程计算机使用](computer-use.md#locked-use)让 Codex 能在您的 Mac 锁定后继续使用桌面应用。您也可以通过 Codex 移动版远程使用这项功能。Codex 仅允许正在进行且受信任的计算机使用轮次在锁屏状态下继续，并提供多项保护措施，包括短时授权、遮蔽屏幕内容、检测到本地输入时重新锁屏，以及必要时要求手动解锁。 
  - ChatGPT Business 现已支持通过市场来源[共享插件](https://developers.openai.com/zh-Hans/plugins/build/plugins#share-a-local-plugin-with-your-workspace)，ChatGPT Enterprise 也将很快支持这项功能。团队可以分发可重复使用的插件包，其中包含技能、MCP 服务器和生命周期钩子。 
  - 使用[应用内浏览器的高级标注功能](browser.md#app-styling-feedback)，您可以直接通过标注调整字号、颜色和间距等样式，让 Codex 更清楚地了解您希望如何修改页面。 
  - 应用内浏览器和 Chrome 均有以下改进： 

    - Codex 下载并提取网页上所有图像资源的速度现已大幅提升。 
    - Codex 现在可以利用只读 JS 沙盒，更有效地从网页中提取结构化数据，也能更快地找到所需信息。 

  - 使用 Chrome 扩展程序时，标签栏会更加简洁。Codex 接管已有标签页时，以及在任务结束后将标签页交还给您时，都不再创建标签页组，而是通过标签页图标显示状态。 
  - 浏览器操作的可靠性显著提升。我们修复了 Windows 上的错误，解决了插件在不受地理限制的地区有时无法使用的问题，也修复了许多其他影响性能的问题。 

<a name="section-186"></a>

###   ChatGPT iOS 版  1.2026.132   

### 新功能

  - 现在可以直接从 iOS 通知打开已完成的 Codex 任务。 
  - 查看任务时，现在可以直接打开已修改的文件。 

### 改进与问题修复

  - 恢复任务和重新连接更加可靠，应用在前台运行时也更加稳定。 
  - 改进了任务进度更新、代码审查和消息撰写体验。 

<a name="section-187"></a>

###   随时随地使用 Codex  26.513   

现在，您可以将 ChatGPT 移动应用连接到运行 Codex App 的 Mac，然后在手机上使用 Codex。Codex 在所连接的主机上运行，因此您在手机上也能使用主机上的项目、文件、凭据、插件、技能和配置。

请参阅[远程连接](remote-connections.md)，了解如何在手机上设置连接、如何选择主机、可以使用所连接主机上的哪些资源，以及如何使用 SSH 主机。此次发布还正式推出了[钩子](hooks.md)功能，并提供了用于可信自动化的 [Codex 访问令牌](enterprise/access-tokens.md)和[企业管理员设置指南](enterprise/admin-setup.md)。

<a name="section-188"></a>

###   扩充自动审查文档   

新增了[自动审查](sandboxing/auto-review.md)专题页面，介绍审查器的生命周期、自动审查的触发条件、审查失败时的处理方式，以及本地配置和托管配置。

[智能体审批与安全](agent-approvals-security.md)和[沙盒](sandboxing.md)文档也已更新，更清楚地说明了自动审查与沙盒边界之间的关系。

<a name="section-189"></a>

###   Codex App  26.506   

### 新功能

  - 新增了在应用内审查并确认是否信任钩子的流程。即使钩子尚未配置完成，也可以打开钩子设置。 

### 性能改进和问题修复

  - 修复了工具提示功能重写后，带工具提示的下拉菜单有时无法展开的问题。 
  - 切换对话线程后，仍会保留尚未完成的消息修改。 
  - 修复了桌面端工作流程中的几处回归问题。现在可以在 Windows 终端中使用 `Ctrl+V` 粘贴，按住修饰键点击外部链接时会在应用内浏览器之外打开链接，用于提交反馈的斜杠命令也会关联到正确的对话线程。 
  - 恢复对话线程时，现在会显示模型加载状态，并在加载期间隐藏不可用的模型控件。同时修复了摘要面板的布局和悬停交互问题。 
  - 即使尚未安装计算机使用功能，也会显示其设置控件。此外，已停用存在问题的扩展程序悬停面板。 
  - 还改进了其他方面的性能，并修复了其他问题。 

<a name="section-190"></a>

###   Codex Chrome 扩展程序   

有了新的 Chrome 扩展程序，Codex 能更好地使用您浏览器中的应用和网站。Codex 可以在后台同时操作多个标签页，无需接管您的浏览器。您始终可以决定 Codex 能使用哪些网站。

详情请参阅 [Codex Chrome 扩展程序文档](chrome-extension.md)。

<a name="section-191"></a>

###   Codex 企业治理指南更新：数据分析   

Codex 企业治理指南现已更详细地介绍了数据分析仪表板中的图表、数据导出选项以及企业数据分析 API 端点。

<a name="section-192"></a>

###   创建 Codex 访问令牌   

ChatGPT Enterprise 工作空间的所有者和管理员可以允许具备相应权限的成员创建 Codex 访问令牌，用于受信任的非交互式 Codex 本地工作流。成员可以使用访问令牌，以自己的 ChatGPT 工作空间身份通过脚本、调度器和私有 CI 运行器运行 Codex。

详情请参阅[访问令牌](enterprise/access-tokens.md)。

<a name="section-193"></a>

###   Codex App  26.429   

### 新功能

  - 新增听写文本整理功能，并支持自定义听写词典，可添加名称、文件路径和代码符号。 
  - 图片预览窗口新增缩放和下载控件。 

### 性能改进和问题修复

  - 语音和听写功能遇到麦克风、连接或配额问题时，错误提示更清楚了。 
  - 修复了应用内浏览器中评论标记错位的问题。现在，滚动或缩放页面时，以及响应式布局发生变化时，标记都能与对应内容保持对齐。 
  - 提高了 pull request 创建和恢复流程的可靠性。现在会保留新建 pull request 的状态，将更多 App Server 故障归为需要重启的情况，并在远程重连次数达到上限时停止重试。 
  - 进一步改进了性能，并修复了其他问题。 

<a name="section-194"></a>

##  2026年4月 

<a name="section-195"></a>

###   Codex App  26.423   

### 新功能

  - 为实时任务委派消息添加了工具提示，说明 Codex 会将相关的语音对话内容用作上下文。 

### 性能改进和问题修复

  - 修复了审查较长文件时的搜索问题。现在跳转到下一个或上一个匹配项时，即使匹配项位于当前可视区域之外，也能准确定位。 
  - 修复了切换全屏模式或重新加载对话线程时，嵌入的 MCP 应用面板会重启或丢失状态的问题。 
  - 修复了桌面端的多项回归问题，包括本地连接缺失时系统托盘崩溃、macOS 上的全屏菜单项重复出现，以及旧版 macOS 上的全局听写快捷键失效。 
  - 进一步改进了性能并修复了其他问题。 

<a name="section-196"></a>

###   GPT-5.5 和 Codex App 更新  26.422   

[GPT-5.5 现已在 Codex 中推出](https://openai.com/index/introducing-gpt-5-5/)。这是 OpenAI 最新的前沿模型，适用于复杂编程、计算机使用、知识工作和研究工作流。

<a name="section-197"></a>

#### 在 Codex 中使用 GPT-5.5

如果您的模型选择器中已有 GPT-5.5，建议您在处理大多数 Codex 任务时选用它。它尤其适合实现功能、重构代码、调试、测试、验证，以及生成知识工作所需的交付物。

您可以通过以下方式切换到 GPT-5.5：

  - 在 CLI 中，使用以下命令开启新的对话线程： 

````
codex --model gpt-5.5
````

 您也可以在会话中使用 `/model`。 
  - 在 IDE 扩展程序中，从编辑器的模型选择器中选择 GPT-5.5。 
  - 在 Codex App 中，从编辑器的模型选择器中选择 GPT-5.5。 

如果您还看不到 GPT-5.5，请将您使用的 CLI、IDE 扩展程序或 Codex App 更新到最新版本。在逐步推出期间，如果 GPT-5.5 尚不可用，请继续使用 GPT-5.4。

<a name="section-198"></a>

#### Codex App 中的浏览器

现在，您可以让 Codex 操作应用内浏览器，访问本地开发服务器或打开基于文件的页面。如果 Codex 需要在渲染后的界面中逐步点击操作、复现显示问题或在应用内验证本地修复，您可以让它使用浏览器。

浏览器功能由应用自带的 Browser 插件提供。您可以在设置中管理该插件，并查看哪些网站允许访问、哪些已被屏蔽。

<a name="section-199"></a>

#### 自动审查审批请求

在执行请求前，Codex 可以将符合条件的审批请求交给智能体自动审查。配置此功能后，Codex App 会显示自动审查条目，列出审查状态和风险等级。您可以看到智能体批准还是拒绝了请求，也可以看到审查是否在作出决定前停止或超时。

#### 性能改进和问题修复

  - 修复了排队等待发送的后续消息在多个应用窗口中重复出现的问题。 
  - 修复了新聊天恢复使用旧模型设置和思考设置的问题。 
  - 重新打开聊天后，对同一文件的修改仍会归在一起。 

<a name="section-200"></a>

###   Codex App  26.417   

### 新功能

  - 现在可以在编辑器中搜索本地分支，也可以粘贴非图片文件。 
  - 侧边栏中的分区现在可以折叠。您还可以在系统托盘中查看用量限制，在命令面板中切换主题。 

### 性能改进与问题修复

  - 优化了代码差异的批量处理，并保留了差异视图和搜索的状态，使代码审查更快、更稳定。 
  - 修复了未打开项目时处理当前工作目录和权限的问题，以及文件默认打开方式、电子表格建议和远程控制重连方面的问题。 
  - 进一步改进了性能，并修复了其他问题。 

<a name="section-201"></a>

###   Codex 现在能帮您完成更多工作  26.415   

在 Codex 工作空间中，您能借助 AI 完成的工作越来越多。本次更新减少了开始工作前的准备步骤，也让您更容易验证 Codex 正在构建的内容、生成更多样的成果，并持续推进耗时较长的任务。

<a name="section-202"></a>

#### 验证更多工作成果

Codex App 现已提供早期版本的[应用内浏览器](browser.md)。您可以打开无需登录的本地页面或公开网页，直接在渲染后的页面上添加评论，并让 Codex 根据反馈修改页面。

![Codex App 在浏览器中预览本地网页应用，页面上显示了一条评论](images/b45885e5e9127496ca468e6e.webp) ![Codex App 在浏览器中预览本地网页应用，页面上显示了一条评论](images/424ed91a39a1fc74db0cf604.webp)    

[电脑操控](computer-use.md)让 Codex 能够通过查看屏幕、点击和输入文字来操作 macOS 应用。它可以协助测试原生应用、在模拟器中执行操作流程、调整低风险的应用设置，以及排查仅在图形界面中出现的问题。

该功能推出时暂不向欧洲经济区、英国和瑞士开放。

<a name="section-203"></a>

#### 开始、跟进和引导任务

您可以直接发起[聊天](projects.md#start-without-a-project)，开启新的对话线程，无需先选择项目文件夹。聊天适合研究、写作、规划、分析和资料收集，也适合使用工具完成无需从代码库入手的工作。

如果某项工作需要稍后跟进，[线程自动化](automations.md#schedule-work-from-a-task)可以按计划唤醒同一线程，并保留对话上下文。您可以用它检查长时间运行的进程、留意更新，或继续定期跟进，无需从头开始。

Codex 工作时，您可以通过[任务侧边栏](artifacts-viewer.md#follow-artifact-work)随时查看计划、资料来源、生成的产物和摘要。每次启动或返回 Codex 时，[基于上下文的建议](reference/settings.md#context-aware-suggestions)也能帮您找到值得跟进的事项。

<a name="section-204"></a>

#### 更全面地支持软件开发

现在，您可以在 Codex App 中完成 pull request 工作流程中的更多步骤。您可以在侧边栏中查看 [GitHub pull requests](code-review.md#app-pull-request-reviews)，在差异视图中阅读评论，审查有改动的文件，然后让 Codex 解释反馈、进行修改并检查改动，继续推进审查。

<a name="section-205"></a>

#### 查看更多类型的工作成果

提交或分享文件之前，您可以使用[产物查看器](artifacts-viewer.md)在侧边栏中预览生成的文件，包括 PDF 文件、电子表格、文档和演示文稿。如果您可以使用[记忆](customization/memories.md)功能，Codex 还可以在今后的线程中沿用过去任务里的有用上下文，例如长期偏好、项目约定和常用的工作方式。

<a name="section-206"></a>

#### 其他功能

  - [远程连接](remote-connections.md)：我们正在逐步开放 Alpha 版 SSH 远程连接功能 
  - 支持[多个终端](integrated-terminal.md) 
  - 支持 macOS 菜单栏和 [Windows 系统托盘](windows/windows-app.md) 
  - [支持多窗口](reference/settings.md#keep-a-task-near-your-work) 
  - [支持搭载 Intel 处理器的 Mac](app.md) 
  - [新增插件](plugins.md) 
  - 改进了线程和工具的显示效果 

<a name="section-207"></a>

###   Codex App  26.410   

### 新功能

  - 命令菜单新增文件搜索功能。按 `Cmd+P` 即可搜索工作空间中的文件。 
  - 侧边栏文件查看器现在支持以富内容形式预览图像、PDF 和 Markdown 文件。 
  - 每个对话线程现在都有独立的终端标签页。选中文本后，可通过浮层向 Codex 提问。“帮助”菜单也新增了反馈入口。 

### 性能改进与问题修复

  - 改进了代码审查时差异视图对空白字符的处理，以及搜索结果的高亮显示。 
  - 修复了应用内浏览器地址栏和在外部浏览器中打开链接时的问题，以及文件查看器和侧面板中的几个问题。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-208"></a>

###   Codex App  26.409   

### 新功能

  - 现在支持通过 Windows 应用商店更新应用。 
  - pull request 工作流新增了活动时间线。您现在可以在 PR 页面发表评论，也可以在推送对话框中选择推送方式。 
  - 对话侧面板新增了工作空间文件标签页，支持拖放调整标签页顺序。您现在还可以编辑运行操作，退出登录时会看到确认对话框。 

### 性能改进和问题修复

  - 提升了 pull request 看板的性能，并改进了评论弹出面板。 
  - 提高了更新和导航的稳定性，并修复了某些情况下未归属项目的对话显示异常、未读状态错误和置顶行异常的问题。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-209"></a>

###   Codex App  26.406   

### 新功能

  - 行内审查评论现可折叠，审查时可选择内嵌或独立显示模式。 
  - 对话侧面板新增了 Git 摘要和“来源”部分。 
  - 应用新增了“新建快速对话”命令，并支持嵌入本地视频。 

### 性能改进与问题修复

  - 现在会分别记住每个对话的滚动位置，并在不同窗口之间保留未读状态。 
  - 提高了审查视图刷新的可靠性，并修复了听写内容丢失、右侧面板意外重置以及重新连接 GitHub 时的提示问题。 
  - 进一步改善了性能，并修复了其他问题。 

<a name="section-210"></a>

###   Codex 可用模型更新   

我们正在调整通过 ChatGPT 登录 Codex 的用户可以使用的模型。自 4 月 7 日起，模型选择器不再显示 `gpt-5.2-codex`、`gpt-5.1-codex-mini`、`gpt-5.1-codex-max`、`gpt-5.1-codex`、`gpt-5.1` 或 `gpt-5`。自 4 月 14 日起，通过 ChatGPT 登录的用户将无法在 Codex 中使用这些模型。

您仍可选择 `gpt-5.4`、`gpt-5.4-mini`、`gpt-5.3-codex` 或 `gpt-5.2`。如果您是 ChatGPT Pro 用户，还可以选择 `gpt-5.3-codex-spark`。

要在 Codex 中使用 API 支持的其他模型，请使用 API 密钥登录或配置模型提供商。

<a name="section-211"></a>

###   Codex App  26.325, 26.331, 26.401   

### 新功能

  - 应用中新增了工作空间设置。 
  - 自定义 MCP 审批面板现在支持“不再询问”选项，面板的交互体验也有所改进。 
  - 新增对 Windows 原生更新程序的支持，包括对 MSIX 的支持。Windows 系统托盘中也新增了菜单，关闭最后一个窗口后，Codex 仍可在后台运行。 
  - 自动化编辑器现在支持通过 `@` 提及应用和文件。编辑器还会显示子智能体的代码变更统计信息，并以产物卡片展示对生成文件的引用。 
  - 应用菜单中新增了快速对话的快捷入口，审查视图的文件树中也新增了用于打开文件的菜单。线程中初步加入了心跳自动化控件，远程连接现在也支持图像。 

### 性能改进和错误修复

  - 修复了审查面板滚动位置突然跳动的问题，以及对话仍在进行时 PR 状态操作异常的问题。 
  - 修复了多窗口使用中的若干问题，还修复了 `@` 提及结果异常、项目标签重复、Windows 上 `runGit` 行为异常，以及还原更改、取消暂存和暂存全部更改时出现的问题。 
  - 改进了远程线程和侧边栏的界面细节，完善了 Windows 更新失败后的恢复机制，让版本不受支持时的提示更清晰，并提升了线程搜索的整体速度。 
  - 修复了审查界面中一些持续存在的问题，包括差异区块展开异常、标题栏重叠、归档线程时应用崩溃，以及缩放窗口时应用外框尺寸异常。 
  - 其他性能改进和错误修复。 

<a name="section-212"></a>

##  2026年3月 

<a name="section-213"></a>

###   在 Codex 中构建和安装插件   

Codex 现已支持插件。插件将技能、应用集成和 MCP 服务器配置打包在一起，安装后即可复用相应的工作流。

您可以在 Codex App、CLI 和 IDE 扩展程序中使用插件。

您可以从插件目录安装精选插件，也可以使用 `@plugin-creator` 搭建本地插件的基本结构，再通过工作空间级或用户主目录级的插件市场进行测试。

详情请参阅[插件文档](plugins.md)。

![None](images/7988de8b78490daa78065f9a.webp) 

<a name="section-214"></a>

#### 插件结构

每个插件都是一个文件夹，其中必须包含 `.codex-plugin/plugin.json` 清单文件，还可以包含其他配套文件：

````
my-plugin/
  .codex-plugin/
    plugin.json   # Required: plugin manifest
  skills/         # Optional: packaged skills
  .app.json       # Optional: app or connector mappings
  .mcp.json       # Optional: MCP server configuration
  assets/         # Optional: icons, logos, screenshots
````

<a name="section-215"></a>

#### 按用户或代码仓库安装插件

如果只有您自己使用插件，可以通过 `~/.agents/plugins/marketplace.json` 和 `~/.codex/plugins/` 安装。如果要让项目中的所有人都能使用插件，可以通过 `.agents/plugins/marketplace.json` 和代码仓库内的插件目录（例如 `./plugins/`）安装。

<a name="section-216"></a>

#### 精选插件与本地开发

Codex 在插件目录中展示精选的公开插件。Codex 还内置了 `@plugin-creator` 技能，可帮助您搭建插件的基本结构、在本地插件市场中添加条目，并在与团队成员分享插件之前完成测试。

<a name="section-217"></a>

###   Codex App  26.324   

### 新功能

  - 重新设计了用于浏览和管理技能与插件的页面。 
  - 现在可以单独调整每个窗口的缩放比例，审查更改时也能更清楚地看出哪些文件已被编辑。 
  - 侧边栏现在会显示自动化任务的标题和图标，应用也内置了 Raycast 主题。 

### 性能改进和问题修复

  - 重新连接时，已加载的对话和项目仍然可见，导航也更加流畅。 
  - 修复了归档时卡死、Markdown 文本换行异常和快捷键窗口的回归问题，以及多项与权限、终端和工作树有关的问题。 
  - 进一步改善了性能，并修复了其他问题。 

<a name="section-218"></a>

###   Codex App  26.323   

### 新功能

  - Codex App 现已支持搜索历史对话。您可以从侧边栏快速打开搜索，也可以使用键盘快捷键跳转到最近的对话。 
  - 新增一键归档选项，可归档项目中的所有本地对话。 
  - Codex App 与 VS Code 扩展程序现在会同步关键设置。扩展程序中也新增了设置入口。 

### 性能改进与问题修复

  - 进一步提升了性能，并修复了其他问题。 

<a name="section-219"></a>

###   Codex App  26.320   

### 新功能

  - 新增悬浮编辑器 v2。 
  - 新增终端快捷键，可按词或按行移动光标。 
  - 改进了用于发现插件的界面，以及已保存图片的文件路径显示方式。 

### 性能改进和问题修复

  - 修复了子智能体的对话轮次缺少条目时侧边栏崩溃的问题。 
  - 修复了在独立窗口中打开对话时的路由问题，并保留了编辑器中图片附件的本地路径。 
  - 改进了其他方面的性能，并修复了其他问题。 

<a name="section-220"></a>

###   Codex App  26.318, 26.319   

### 新功能

  - `@` 菜单新增了技能。您可以像插入其他提及项一样，在编辑器中插入技能。 
  - 按下 `Cmd/Ctrl+F` 时，搜索框会自动填入当前选中的文本，让您更快地搜索审查内容和代码差异。审查视图的导航也有所改进，文件树已更新，现在可以按百分比调整其宽度。 
  - 应用启动时会显示带有品牌特色的流光加载动画。 

### 性能改进与问题修复

  - 改进了审查视图中代码差异折叠时显示的摘要。 
  - 修复了斜杠命令的焦点问题和编辑器的对齐问题，并改进了插件卡片和步骤详情的显示效果。 
  - 进一步提升了性能，并修复了其他问题。 

<a name="section-221"></a>

###   Codex App  26.317   

### 新功能

  - 现在，您也可以从更早的消息派生新对话，此前只能从最新一轮对话派生。 
  - 新增了用于切换模型和调整推理级别的斜杠命令。现在，您也可以在提示词草稿中间使用斜杠命令。 
  - 当 Codex 在计划模式下提问时，您现在会收到通知，以便及时看到需要您回答的问题。 

### 性能改进和问题修复

  - 修复了在工作树和 VS Code 扩展程序中交接线程和导航至子智能体时遇到的问题。 
  - 进一步提升了性能，并修复了其他问题。 

<a name="section-222"></a>

###   Codex 推出 GPT-5.4 mini   

GPT-5.4 mini 现已在 Codex 中推出。这款模型快速高效，适合处理轻量级编程任务，也适合供子智能体使用。

GPT-5.4 mini 在编程、推理、图像理解和工具使用方面均优于 GPT-5 mini，运行速度超过后者的两倍。在 Codex 中处理同类任务时，GPT-5.4 mini 消耗的套餐内额度仅为 GPT-5.4 的 30%。因此，在用完相同额度前，您处理这类任务的时间可达到使用 GPT-5.4 时的约 3.3 倍。

您可以在 Codex App、CLI、IDE 扩展程序和 Codex Web 中使用 GPT-5.4 mini，也可以通过 API 调用它。

您可以让子智能体使用 GPT-5.4 mini 探索代码库、审查大型文件、处理配套文档，或执行其他对推理能力要求较低的任务。对于更复杂的规划、协调和最终判断，建议先使用 GPT-5.4。

您可以按以下方式切换到 GPT-5.4 mini：

  - 在 CLI 中，运行以下命令开始新对话： 

````
codex --model gpt-5.4-mini
````

 您也可以在会话中使用 `/model`。 
  - 在 IDE 扩展程序中，从编辑器的模型选择器中选择 GPT-5.4 mini。 
  - 在 Codex App 中，从编辑器的模型选择器中选择 GPT-5.4 mini。 

如果您还没有看到 GPT-5.4 mini，请将 CLI、IDE 扩展程序或 Codex App 更新到最新版本。

<a name="section-223"></a>

###   Codex App  26.313   

### 新功能

  - 顶部栏新增了后退和前进按钮，方便您在最近浏览过的页面之间快速切换。 
  - 对话菜单新增了在访达中打开、在文件资源管理器中打开或在文件管理器中打开选项，方便您直接打开该对话的项目文件夹。 

### 性能改进和错误修复

  - 改进了恢复对话失败或对话出错时弹出的提示，让您更清楚地了解具体问题。 
  - 进一步优化了性能，并修复了其他错误。 

<a name="section-224"></a>

###   Codex App  26.312   

<a name="section-225"></a>

### 主题

您可以在设置中自定义 Codex App 的外观，包括选择基础主题、调整强调色、背景色和前景色，以及更改界面和代码字体。您还可以与朋友分享自定义主题。

![Codex App 的主题设置，显示自定义主题、颜色调节控件和字体设置](images/1c977c9dc9542778ba9f3c3f.webp) ![Codex App 的主题设置，显示自定义主题、颜色调节控件和字体设置](images/1c977c9dc9542778ba9f3c3f.webp)    

<a name="section-226"></a>

### 自动化功能更新

现在，您可以选择在本地或工作树中运行自动化任务，也可以为任务自定义推理级别和模型。您还可以参考模板，为创建新的自动化任务寻找灵感。

![自动化设置，显示本地和工作树运行选项，以及用于安排运行时间的控件](images/517c5417987ba7cead250d25.webp) ![自动化设置，显示本地和工作树运行选项，以及用于安排运行时间的控件](images/6b74b5d988502bb4d02fbc55.webp)    

### 性能改进和问题修复

修复了多个问题，并改进了性能。

<a name="section-227"></a>

###   Codex App  26.311   

本次更新说明也涵盖 26.309 版本。

### 新功能

  - Codex 现在可以读取当前对话的集成终端输出。在与您协作时，它可以查看正在运行的开发服务器的状态，也可以回看构建失败时的输出。 

### 性能改进和错误修复

  - 重启应用后，仍会保留您上次选择的环境（本地、工作树或云端）。 
  - 恢复了差异视图行号旁用于添加行内评论的按钮。 
  - 创建分支后，应用会刷新分支信息。 
  - 另有其他性能改进和错误修复。 

<a name="section-228"></a>

###   GPT-5.4 登陆 Codex   

您现在可以在 Codex 中使用 GPT-5.4。这是 OpenAI 面向专业工作推出的能力最强、效率最高的前沿模型。

GPT-5.4 融合了推理、编程和智能体工作流方面的最新进展，是大多数 Codex 任务的推荐模型。

GPT-5.4 是 Codex 中首个具备原生计算机使用能力的通用模型。在 Codex 中，GPT-5.4 对 100 万 Token 的上下文窗口提供实验性支持。它支持跨应用的复杂工作流和需要长时间执行的任务。其工具使用和搜索能力也有所增强，能帮助智能体更高效地找到并使用合适的工具。

您可以在所有支持 Codex 的平台上使用 GPT-5.4，包括 Codex App、CLI、IDE 扩展程序和网页版 Codex 云端。您也可以通过 API 使用 GPT-5.4。

要切换到 GPT-5.4，请按所用平台选择相应的方法：

  - 在 CLI 中，使用以下命令开启新对话： 

````
codex --model gpt-5.4
````

 您也可以在会话中使用 `/model` 切换模型。 
  - 在 IDE 扩展程序中，通过编辑器中的模型选择器选择 GPT-5.4。 
  - 在 Codex App 中，通过编辑器中的模型选择器选择 GPT-5.4。 

如果您还没有看到 GPT-5.4，请将您使用的 CLI、IDE 扩展程序或 Codex App 更新到最新版本。

<a name="section-229"></a>

###   Codex App  26.305   

### 性能改进与问题修复

  - 改进了远程连接体验。连接错误提示更清楚，连接状态更新也有所改进，对话视图和设置视图中的主机标签更易辨认。 
  - 修复了 Windows 集成终端中复制和粘贴快捷键失效的问题。 
  - 修复了置顶对话归档后可能再次出现在侧边栏的问题。 
  - 修复了应用已打开时，反复打开 `codex://new` 链接可能导致新对话不再自动填入内容的问题。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-230"></a>

###   Codex App  26.304   

<a name="section-231"></a>

#### Windows 版 Codex App

![Windows 版 Codex App 界面，显示项目侧边栏、当前对话和审查面板](images/5997a49996a1407bb7c5aedb.webp) ![Windows 版 Codex App 界面，显示项目侧边栏、当前对话和审查面板](images/158fbc8c67da948b6152472b.webp)    

Codex App 现已支持 Windows。您可以在同一界面中处理多个项目，并行运行多个智能体对话，并集中审查结果。

Codex App 通过 PowerShell 在 Windows 上原生运行，并使用 Windows 原生沙盒限制权限。您无需将工作流程迁移到 WSL 或虚拟机，也无需停用沙盒，即可在 Windows 上使用 Codex。

Windows 版与其他平台的 Codex App 提供相同的核心功能：

  - 使用[技能](build-skills.md)发现并扩展 Codex 的能力。 
  - 使用[自动化](automations.md)在后台运行任务。 
  - 使用[工作树](environments/git-worktrees.md)处理同一项目中彼此独立的任务。 

如果您更习惯在 WSL 中开发，也可以将 Codex 智能体和集成终端都切换到 WSL 中运行。

请从 [Microsoft Store](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi) 下载应用，然后使用您的 ChatGPT 账号或 API 密钥登录。有关安装和配置的详细说明，请参阅[安装](windows/windows-app.md#download-the-chatgpt-desktop-app)、[在 Codex App 中使用 WSL](windows/windows-app.md#windows-subsystem-for-linux-wsl) 和[根据您的开发环境自定义应用](windows/windows-app.md#customize-for-your-dev-setup)。

<a name="section-232"></a>

###   Codex App  26.303   

### 新功能

  - 新增“工作树”设置，可选择是否自动清理 Codex 管理的工作树。 
  - 新增交接功能，支持在本地与[工作树](environments/git-worktrees.md)之间转移对话线程。 
  - 语言菜单中新增了“英语”选项，可直接选择英语。 

### 性能改进与问题修复

  - 改进了 GitHub 和 pull request 工作流。 
  - 改进了审批提示和连接应用时的登录流程。 
  - 进一步提升了性能，并修复了其他问题。 

<a name="section-233"></a>

##  2026年2月 

<a name="section-234"></a>

###   Codex App  26.228   

### 性能改进与问题修复

  - 修复了一个回归问题：Codex 流式输出回复时，对话视图和任务视图可能会停止更新。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-235"></a>

###   Codex App  26.227   

### 新功能

  - 任务行和 PR 按钮现在会显示 pull request 状态徽章，包括草稿、开放、已合并和已关闭四种状态。 
  - 新增工作树设置，您可以指定最多保留多少个由 Codex 管理的工作树。超过上限时，Codex 会清理较旧的工作树。 

### 性能改进与问题修复

  - 改进了长对话和代码审查中的滚动与导航体验，修复了对话滚动位置跳动、侧边栏抖动以及查看代码差异时的滚动问题。 
  - 提高了应用启动的可靠性，并改进了使用键盘缩放时的表现。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-236"></a>

###   Codex App  26.226   

### 新功能

  - 编辑器新增了 MCP 快捷操作，包括安装关键词建议和添加上下文菜单中的 MCP 服务器子菜单。 
  - 行内审查评论现已支持 `@mentions`，也可以在评论中提及技能。 

### 性能改进与问题修复

  - 改进了 MCP 工具调用的显示效果和 Mermaid 图表的错误处理方式。 
  - 修复了终端命令停止后仍可能显示为正在运行的问题。 
  - 还改进了其他方面的性能，并修复了其他问题。 

<a name="section-237"></a>

###   Codex App  26.224   

### 新功能

  - 新增了运行位置选项，您可以在专用工作树中运行自动化任务，也可以直接在项目文件夹中运行。 

### 性能改进和问题修复

  - 配置警告现已移至设置页面，并附有指向受影响文件的链接。 
  - 改进了浏览提示词历史记录的体验。消息草稿现在也会保留换行。 

<a name="section-238"></a>

###   Codex App  26.217   

### 新功能

  - 现在可以通过拖放调整队列中消息的顺序。 
  - 所选模型降级时，应用会显示警告。 

### 改进和问题修复

  - 改进了文件处理流程，支持模糊搜索文件，重启后也能更可靠地恢复附件。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-239"></a>

###   推出 GPT-5.3-Codex-Spark   

[今天，我们发布了 GPT-5.3-Codex-Spark 的研究预览版](https://openai.com/index/introducing-gpt-5-3-codex-spark/)。它是 GPT-5.3-Codex 的较小版本，也是我们首款专为实时编程设计的模型。经过优化，Codex-Spark 几乎能即时响应，每秒可生成超过 1000 个 Token，在实际编程任务中也表现出色。

ChatGPT Pro 用户现可在最新版 Codex App、CLI 和 IDE 扩展程序中使用 Codex-Spark 研究预览版。此次发布也是我们与 Cerebras 合作的首个里程碑。

发布时，Codex-Spark 仅支持文本，上下文窗口为 128k。研究预览期间，该模型有独立的使用限额，其用量不计入 Codex 的标准限额。需求高峰期，为了让所有用户都能获得可靠的服务，访问速度可能会变慢，您也可能需要排队等候。

要切换到 GPT-5.3-Codex-Spark，请按您使用的工具操作：

  - 在 CLI 中，使用以下命令开启新对话： 

````
codex --model gpt-5.3-codex-spark
````

 您也可以在会话中使用 `/model`。 
  - 在 IDE 扩展程序中，从编辑器的模型选择器中选择 GPT-5.3-Codex-Spark。 
  - 在 Codex App 中，从编辑器的模型选择器中选择 GPT-5.3-Codex-Spark。 

如果您还没有看到 GPT-5.3-Codex-Spark，请将 CLI、IDE 扩展程序或 Codex App 更新到最新版本。

发布时，GPT-5.3-Codex-Spark 暂不支持通过 API 访问。如果您的工作流使用 API 密钥，请继续使用 `gpt-5.2-codex`。

<a name="section-240"></a>

###   Codex App  26.212   

### 新功能

  - 支持 GPT-5.3-Codex-Spark 
  - 支持从现有对话派生新对话 
  - 新增[独立悬浮窗口](reference/settings.md#keep-a-task-near-your-work)，方便您在切换到其他窗口时继续对话 

### 问题修复

  - 提升了性能，并修复了一些问题 

Windows 版 Codex App 的 Alpha 测试也将启动。您可以[在此报名](https://openai.com/form/codex-app/)，申请参与测试。

<a name="section-241"></a>

###   Codex App  26.210   

### 新功能

  - 现在可以在分支选择器中搜索分支。 
  - 在编辑器中输入 `plan` 时，您会看到更清晰的提示，说明如何进入计划模式。 
  - 现在支持并行审批。 

### 改进与问题修复

  - 进一步优化了性能，并修复了一些问题。 

<a name="section-242"></a>

###   Cursor 和 VS Code 现已支持 GPT-5.3-Codex   

即日起，Cursor 和 VS Code 原生支持 GPT-5.3-Codex。

API 访问将分阶段开放，首批面向少数客户。

根据准备框架，GPT-5.3-Codex 是首个按高等级安全能力管理的模型。

我们将继续扩大安全措施的覆盖范围，并在接下来几周内向更多客户开放 API 访问。

<a name="section-243"></a>

###   Codex App  26.208   

### 新功能

  - 命令面板新增了与 MCP 和个性设置相关的操作。 
  - 后续消息现在默认加入队列。 

### 改进与问题修复

  - 进一步优化了性能，并修复了更多问题。 

<a name="section-244"></a>

###   Codex App  26.206   

### 新功能

  - 文件引用新增了一项操作，您可以用它直接在系统文件管理器中定位文件。 

<a name="section-245"></a>

### 改进与错误修复

  - 审查面板取消了对差异总大小的限制，可以更好地处理大规模代码审查。 
  - 进一步优化了性能，并修复了其他错误。 

<a name="section-246"></a>

###   GPT-5.3-Codex 正式发布   

[今天，我们发布了 GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/)。在处理实际软件工程中的复杂任务时，它是迄今能力最强的智能体编程模型。

GPT-5.3-Codex 继承了 GPT-5.2-Codex 的前沿编程能力，在推理和运用专业知识方面也更强。对于 Codex 用户，模型的运行速度提升了 25%。智能体在执行任务时也能更好地与您协作，更频繁地报告进度，并实时响应您的指导。

如果您订阅了 ChatGPT 付费套餐，就可以在所有支持 Codex 的平台上使用 GPT-5.3-Codex，包括 Codex App、CLI、IDE 扩展程序和网页版 Codex 云端。该模型即将开放 API 访问。

要切换到 GPT-5.3-Codex，请根据您使用的平台操作：

  - 在 CLI 中，运行以下命令开始新对话： 

````
codex --model gpt-5.3-codex
````

 您也可以在会话中使用 `/model`。 
  - 在 IDE 扩展程序中，确认您已使用 ChatGPT 账号登录，然后在编辑器的模型选择器中选择 GPT-5.3-Codex。 
  - 在 Codex App 中，确认您已使用 ChatGPT 账号登录，然后在编辑器的模型选择器中选择 GPT-5.3-Codex。 
  - 如果您没有看到 GPT-5.3-Codex，请将 CLI、IDE 扩展程序或 Codex App 更新到最新版本。 

如果您的工作流使用 API 密钥，请在 API 支持逐步开放期间继续使用 `gpt-5.2-codex`。

<a name="section-247"></a>

###   Codex App  26.205   

### 新功能

  - 支持 [GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/)。 
  - 现在，您可以在 Codex 执行任务时发送消息，指导它接下来的操作。 
  - 您可以将任意类型的文件添加为附件，也可以直接拖放文件。 

### 问题修复

  - 修复了应用界面闪烁的问题。 

<a name="section-248"></a>

###   Codex App  26.204   

### 新功能

  - 现在可以使用 Zed 或 Textmate 打开文件和文件夹。 
  - 现在可以在审查面板中预览 PDF 文件。 

### 问题修复

  - 改进了性能。 

<a name="section-249"></a>

###   Codex App  26.203   

### 新功能

  - 现在可以双击会话列表中的会话来重命名。 

### 改进和问题修复

  - 已将同步更名为交接。交接界面现在更清楚地展示了来源端和目标端的统计数据。 
  - 进一步优化了性能，并修复了其他问题。 

<a name="section-250"></a>

###   Codex App 正式推出   

<a name="section-251"></a>

#### Codex App

![Codex App 界面，显示项目侧边栏、线程列表和审查面板](images/a47813010848b3bf0e047df0.webp) ![Codex App 界面，显示项目侧边栏、线程列表和审查面板](images/b3672199cb80806e44c05e10.webp)    

macOS 版 Codex App 提供桌面界面，您可以在其中并行运行多个智能体线程，也可以与智能体协作处理耗时较长的任务。通过项目侧边栏、线程列表和审查面板，您可以跟踪各个项目的工作进展。

主要功能：

  - [同时处理多个项目中的任务](projects.md) 
  - [内置工作树支持](environments/git-worktrees.md) 
  - [语音听写](prompting.md#use-voice-dictation) 
  - [内置 Git 工具](environments/local-environment.md#use-built-in-git-tools) 
  - [技能](build-skills.md) 
  - [自动化](automations.md) 

限时活动期间，ChatGPT 免费版和 Go 套餐均包含 Codex，Plus、Pro、Business、Enterprise 和 Edu 套餐的速率限制提高至原来的两倍。提高后的上限适用于 Codex App、CLI、您的 IDE 和云端。

详情请阅读博文[《Codex App 正式推出》](https://openai.com/index/introducing-the-codex-app/)。

如需了解更多信息，请参阅 [Codex App 文档](app.md)。

[ 开始使用 Codex App ](https://persistent.oaistatic.com/codex-app-prod/Codex.dmg)    

<a name="section-252"></a>

##  2026年1月 

<a name="section-253"></a>

###   网页搜索现已默认启用   

在 Codex CLI 和 IDE 扩展程序中运行本地任务时，Codex 现已默认启用网页搜索。 默认情况下，Codex 使用网页搜索缓存，即由 OpenAI 维护的网页搜索结果索引。缓存模式返回已编入索引的结果，无需实时抓取网页。实时模式则从网上获取最新数据。如果您使用 `--yolo` 或其他[授予完全访问权限的沙盒设置](agent-approvals-security.md)，网页搜索默认返回实时结果。要禁用网页搜索或切换模式，请设置 `web_search` 配置选项：

  - `web_search = "cached"`（默认值，从网页搜索缓存中返回结果） 
  - `web_search = "live"`（从网上获取最新数据，效果与 `--search` 相同） 
  - `web_search = "disabled"`（移除网页搜索工具） 

如需了解详情，请参阅[配置文档](config-file/config-basic.md)。

<a name="section-254"></a>

###   使用团队配置共享 Codex 设置   

团队配置将相关文件归集在一起，方便团队在不同代码仓库和机器上统一 Codex 配置。您可以用它共享以下内容：

  - `config.toml` 中的默认设置 
  - `rules/` 中用于控制沙盒外命令执行的规则 
  - `skills/` 中可复用的工作流 

Codex 从当前工作目录、各级父目录和代码仓库根目录下的 `.codex/` 文件夹加载各层配置，也会从用户目录（`~/.codex/`）和系统目录（`/etc/codex/`）加载配置。优先级较高的位置中的设置会覆盖优先级较低的位置中的同名设置。

管理员仍可通过 `requirements.toml` 强制实施约束。无论默认设置来自哪个位置，该文件中的约束都优先于默认设置。

详情请参阅[团队配置](enterprise/admin-setup.md#step-4-standardize-local-configuration-with-team-config)。

<a name="section-255"></a>

###   自定义提示已弃用   

自定义提示现已弃用。如需复用指令和工作流，请改用[技能](build-skills.md)。

<a name="section-256"></a>

###   现可通过 API 调用 GPT-5.2-Codex   

您现在可以通过 API 调用 GPT-5.2-Codex。如果您通过 API 登录 Codex，也可以在 Codex 中使用该模型。

如需了解如何使用 GPT-5.2-Codex，请参阅我们的 [API 文档](https://platform.openai.com/docs/models/gpt-5.2-codex)。

<a name="section-257"></a>

##  2025年12月 

<a name="section-258"></a>

###   Codex 中的智能体技能   

Codex 现已支持智能体技能。每项技能都包含一组可复用的指令，还可以附带脚本和资源，帮助 Codex 可靠地完成特定任务。

Codex CLI 和 IDE 扩展程序均支持技能。

您可以输入 `$skill-name` 来显式调用技能，例如输入 `$skill-installer`，或在安装实验性技能 `$create-plan` 后输入其名称。您也可以让 Codex 根据提示词自动选择技能。

详情请参阅[技能文档](build-skills.md)。

![None](images/d488496033ca1495f27e5ae9.webp)![None](images/9d802959a9b5a66a9d578595.webp)![None](images/26cf1cbe04b65324533718a2.webp)![None](images/0d59d86457c65085f8596cae.webp) 

<a name="section-259"></a>

#### 基于文件夹的标准（agentskills.io）

根据开放的[智能体技能规范](https://agentskills.io/specification)，每项技能都对应一个文件夹，其中必须包含 `SKILL.md`，还可以包含其他配套文件。

````
my-skill/
  SKILL.md       # Required: instructions + metadata
  scripts/       # Optional: executable code
  references/    # Optional: documentation
  assets/        # Optional: templates, resources
````

<a name="section-260"></a>

#### 按用户或代码仓库安装技能

如果技能仅供您自己使用，可以将其安装到 `~/.codex/skills`。如果要让项目中的所有人都能使用，可以将技能提交到代码仓库的 `.codex/skills` 目录。

Codex 还内置了几项可供您入门使用的系统技能，包括 `$skill-creator` 和 `$skill-installer`。`$create-plan` 是一项实验性技能，需要先安装（例如，输入 `$skill-installer 从 .experimental 文件夹安装 create-plan 技能`）。

<a name="section-261"></a>

#### 精选技能目录

Codex 提供了[一小组精选技能](https://github.com/openai/skills)，灵感来自 OpenAI 内部广泛使用的工作流。您可以使用 `$skill-installer` 安装这些技能，后续还会推出更多技能。

<a name="section-262"></a>

###   推出 GPT-5.2-Codex   

[今天，我们发布了 GPT-5.2-Codex](https://openai.com/index/gpt-5-2-codex)。这是迄今为止最先进的智能体编程模型，面向实际软件工程中的复杂任务。

GPT-5.2-Codex 基于 [GPT-5.2](https://openai.com/index/introducing-gpt-5-2/)，针对 Codex 中的智能体编程做了进一步优化。通过压缩上下文，新模型能更好地处理耗时较长的任务。它在重构、迁移等大规模代码变更中也表现得更好。此外，它在 Windows 环境下的性能有所提升，网络安全能力也显著增强。

从今天起，如果您使用 ChatGPT 账号登录，CLI 和 IDE 扩展程序将默认使用 `gpt-5.2-codex`。您很快也可以通过 API 使用该模型。

如果您已在 [`config.toml` 配置文件](config-file/config-basic.md)中指定了模型，可以使用以下命令在新的 Codex CLI 会话中试用 `gpt-5.2-codex`：

````
codex --model gpt-5.2-codex
````

您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 扩展程序中，您可以从下拉菜单中选择 GPT-5.2-Codex。

如果您希望所有会话都使用 `gpt-5.2-codex`，可以按如下方式更新 `config.toml` [配置文件](config-file/config-basic.md)，将该模型设为默认模型：

````
model = "gpt-5.2-codex”
````

<a name="section-263"></a>

###   Codex 推出 Linear 集成   

将 Linear 工单分配给 @Codex，或在工单中提及 @Codex，即可启动 Codex 云任务。Codex 会在工单中更新进度，并在任务完成后提供任务链接。您可以通过链接审查结果、创建 PR 或继续处理任务。

![从 Linear 发起并成功完成的 Codex 任务截图](images/e3c103167dde403300b196e5.png)

您可以在本地通过 MCP 将 Codex 连接到 Linear，也可以通过新的集成功能连接两者。具体步骤请参阅 [Codex 的 Linear 集成文档](third-party/linear.md)。

<a name="section-264"></a>

##  2025年11月 

<a name="section-265"></a>

###   用量和额度问题修复   

本次小幅更新解决了 Codex 用量和额度方面的几个问题：

  - 所有用量面板现在都统一显示“剩余限额”。此前，CLI 显示的是“已用限额”。 
  - 修复了通过 iOS 或 Google Play 订阅 ChatGPT 的用户无法购买额度的问题。 
  - 修复了 CLI 有时会显示过时用量信息的问题。现在，用量信息会自动刷新，无需先发送消息。 
  - 优化了后端，让用户在一天中各个时段的可用量更加稳定，无论 Codex 的整体负载如何，也无论流量如何路由。此前，如果碰巧连续几次未命中缓存，用户实际可用的量就会大幅减少。 

<a name="section-266"></a>

###   GPT-5.1-Codex-Max 正式发布   

[今天，我们发布了 GPT-5.1-Codex-Max](https://openai.com/index/gpt-5-1-codex-max)，这是我们最新的前沿智能体编程模型。

GPT‑5.1-Codex-Max 基于新版基础推理模型构建。我们使用软件工程、数学、科研等领域的智能体任务训练了这一基础模型。在开发周期的每个阶段，GPT‑5.1-Codex-Max 都更快、更智能，使用 Token 的效率也更高。这让它朝着成为可靠编程伙伴的目标又迈进了一步。

从今天起，如果您使用 ChatGPT 账号登录，CLI 和 IDE 扩展程序都会默认使用 `gpt-5.1-codex-max`。该模型即将开放 API 访问。

对于对延迟不敏感的任务，我们还新增了“极高”（`xhigh`）推理强度，让模型有更长的时间思考，从而给出更好的答案。对于大多数日常任务，我们仍建议您将推理强度设为“中”。

如果您已在 [`config.toml` 配置文件](config-file/config-basic.md)中指定了模型，可以使用以下命令启动新的 Codex CLI 会话，试用 `gpt-5.1-codex-max`：

````
codex --model gpt-5.1-codex-max
````

您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 扩展程序中，您可以从下拉菜单中选择 GPT-5.1-Codex。

如果您希望所有会话都默认使用 `gpt-5.1-codex-max`，可以按如下方式更新 `config.toml` [配置文件](config-file/config-basic.md)：

````
model = "gpt-5.1-codex-max”
````

<a name="section-267"></a>

###   推出 GPT-5.1-Codex 和 GPT-5.1-Codex-Mini   

随着 [GPT-5.1 在 API 中上线](https://openai.com/index/gpt-5-1-for-developers/)，我们也在 Codex 中新增了 `gpt-5.1-codex-mini` 和 `gpt-5.1-codex` 两个模型选项。这两个 GPT-5.1 版本都针对长时间运行的智能体编程任务，以及在 Codex 的编程智能体执行框架或类似执行框架中运行的场景进行了优化。

从今天起，CLI 和 IDE 扩展程序在 macOS 和 Linux 上默认使用 `gpt-5.1-codex`，在 Windows 上默认使用 `gpt-5.1`。

如果您已在 [`config.toml` 配置文件](config-file/config-basic.md)中指定模型，可以使用以下命令在新的 Codex CLI 会话中试用 `gpt-5.1-codex`：

````
codex --model gpt-5.1-codex
````

您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 扩展程序中，您可以从下拉菜单中选择 GPT-5.1-Codex。

如果您想为所有会话切换模型，可以将 `gpt-5.1-codex` 设为默认模型。请按如下方式更新 `config.toml` [配置文件](config-file/config-basic.md)：

````
model = "gpt-5.1-codex”
````

<a name="section-268"></a>

###   推出 GPT-5-Codex-Mini   

今天，我们在 Codex CLI 和 IDE 扩展程序中推出了新的模型选项 `gpt-5-codex-mini`。与 `gpt-5-codex` 相比，新模型规模更小、性价比更高，但能力较弱。在同一 ChatGPT 订阅下，新模型的可用额度约为原模型的 4 倍。

从今天起，当您的用量达到 5 小时使用限额的 90% 时，CLI 和 IDE 扩展程序会自动建议您切换到 `gpt-5-codex-mini`，以便您能连续工作更长时间。

您可以运行以下命令，在新的 Codex CLI 会话中试用该模型：

````
codex --model gpt-5-codex-mini
````

您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 扩展程序中，您可以从下拉菜单中选择 GPT-5-Codex-Mini。

您还可以将默认模型设为 `gpt-5-codex-mini`，只需更新 `config.toml` [配置文件](config-file/config-basic.md)：

````
model = "gpt-5-codex-mini”
````

<a name="section-269"></a>

###   GPT-5-Codex 模型更新   

我们为 GPT-5-Codex 发布了一次小幅更新：

  - 使用 `apply_patch` 编辑文件时更加可靠。 
  - 执行 `git reset` 等破坏性操作的次数更少。 
  - 遇到您对文件所做的修改时，能更好地与您配合。 
  - 在耗时和用量方面，效率提升了 3%。 

<a name="section-270"></a>

##  2025年10月 

<a name="section-271"></a>

###   ChatGPT Pro 和 Plus 支持按需使用额度   

如果您订阅了 ChatGPT Plus 或 Pro，现在可以在用完套餐内的 Codex 用量后，按需使用额外额度继续使用 Codex。[了解详情。](pricing.md)

<a name="section-272"></a>

###   在 GitHub 议题和 PR 中提及 @Codex   

现在，您可以在团队成员的 pull request 中提及 `@codex`，请 Codex 解答疑问、跟进事项或进行修改。GitHub 议题现在也支持提及 `@codex`，因此您可以直接从任何议题发起任务，无需离开当前工作流程。

![在 GitHub 的 pull request 和议题中，有人提及 @Codex 后，Codex 作出了回复。](images/09e8fdf09e7f316f37894bf9.png)

<a name="section-273"></a>

###   Codex 现已正式发布   

Codex 现已正式发布，并推出三项新功能：Slack 中的 @Codex、Codex SDK 和新的管理工具。

<a name="section-274"></a>

#### Slack 中的 @Codex

![None](images/8dc8c4fa50edfc1f171074da.png)

现在，您可以直接在 Slack 中向 Codex 提问，也可以给它分配任务。请参阅 [Slack 指南](third-party/slack.md)，了解如何开始使用。

<a name="section-275"></a>

#### Codex SDK

使用 TypeScript 版 Codex SDK，您可以将 Codex CLI 使用的智能体集成到自己的工具和工作流中。通过新推出的 Codex GitHub Action，您可以将 Codex 添加到 CI/CD 工作流中。请参阅 [Codex SDK 指南](codex-sdk.md)，了解如何开始使用。

TypeScript

````
import { Codex } from "@openai/codex-sdk";

const agent = new Codex();
const thread = agent.startThread();

const result = await thread.run("Explore this repo");
console.log(result);

const result2 = await thread.run("Propose changes");
console.log(result2);
````

Python

````
import subprocess
import tempfile
from pathlib import Path
from openai_codex import Codex, CodexConfig, Sandbox

def run_example(directory):
    with Codex(CodexConfig(cwd=directory)) as agent:
        thread = agent.thread_start(cwd=directory, sandbox=Sandbox.read_only)
        result = thread.run("Explore this repo")
        print(result)

        result2 = thread.run("Propose changes")
        print(result2)

with tempfile.TemporaryDirectory(prefix="codex-docs-example-") as directory:
    Path(directory, "README.md").write_text(
        "A small example repository. Add a greeting function and a test.\n"
    )
    subprocess.run(["git", "init", "--quiet", directory], check=True)
    run_example(directory)
````

<a name="section-276"></a>

#### 新增管理和分析功能

![None](images/ccab9f0e8c57c392ec5e389d.png)

ChatGPT 工作空间管理员现在可以编辑或删除 Codex 云端环境。管理员可以通过托管配置文件为 CLI 和 IDE 设置安全的默认配置，并监控 Codex 在本地执行命令的情况。新的分析仪表板可帮助您跟踪 Codex 使用情况和代码审查反馈。详情请参阅[企业管理员指南](enterprise/admin-setup.md)。

<a name="section-277"></a>

#### 可用范围和定价更新

即日起，使用 ChatGPT Plus、Pro、Business、Edu 和 Enterprise 套餐的开发者均可使用 Slack 集成和 Codex SDK。新的管理功能将向 Business、Edu 和 Enterprise 套餐用户开放。 从 10 月 20 日起，Codex 云端任务将计入您的 Codex 用量。有关各套餐的详细信息，请参阅 [Codex 定价指南](pricing.md)。

<a name="section-278"></a>

##  2025年9月 

<a name="section-279"></a>

###   现可通过 API 使用 GPT-5-Codex   

您现在可以通过 Responses API 调用 GPT-5-Codex，也可以在 Codex CLI 中使用您的 API 密钥调用该模型。 我们计划定期更新此模型快照。 GPT-5-Codex 的价格与 GPT-5 相同。有关该模型定价和速率限制的详情，请参阅[模型页面](https://platform.openai.com/docs/models/gpt-5-codex)。

<a name="section-280"></a>

###   推出 GPT-5-Codex   

<a name="section-281"></a>

#### 新模型：GPT-5-Codex

![在 Codex 中切换模型](images/367ef8c38387a5f213166172.png)

GPT-5-Codex 是 GPT-5 的一个版本，针对 Codex 中的智能体编程做了进一步优化。 使用 ChatGPT 账号登录后，您就可以在 IDE 扩展程序和 CLI 中使用该模型。 Codex 的云端智能体和 GitHub 中的代码审查功能也使用该模型。

要进一步了解 GPT-5-Codex，以及它与 GPT-5 在软件工程任务上的表现有何差异，请参阅我们的[发布公告](https://openai.com/index/introducing-upgrades-to-codex/)。

<a name="section-282"></a>

#### 图像输出

![Codex 中的图像输出](images/44326892d19a70cc82e84761.png)

当您在云端处理前端工程任务时，GPT-5-Codex 现在可以在 Codex Web 中显示界面截图，供您查看。有了图像输出，您无需在本地检出分支，就能反复调整设计。

<a name="section-283"></a>

#### Codex CLI 新功能

  - 您现在可以使用 `codex resume` 从上次中断的地方继续会话。 
  - 当会话内容接近上下文窗口上限时，上下文压缩功能会自动生成会话摘要。 

详情请参阅[最新版本说明](https://github.com/openai/codex/releases/tag/rust-v0.36.0)。

---

[全书目录](../CATALOG.md) · [上一章 · 完整更新日志](changelog--part-3.md) · [下一章 · 完整更新日志](changelog--part-5.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/changelog)
