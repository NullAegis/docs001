# 安全管理

[全书目录](../CATALOG.md) · [上一章 · 分析 API](enterprise/analytics-api.md) · [下一章 · 治理](enterprise/governance.md)

控制 ChatGPT 和 Codex 开发者工具可以访问哪些资源，了解任务如何隔离，并为涉及安全的敏感任务采取防护措施。 

[ 了解权限 ](permissions.md)      

<a name="section-1"></a>

### 如何审批 ChatGPT 的操作？

了解更多

- ![](https://learn.chatgpt.com/images/codex/icons/app-hand.svg)请求审批编辑外部文件或访问互联网前，始终请求审批
- ![](https://learn.chatgpt.com/images/codex/icons/app-shield-code.svg)代我审批仅在检测到操作可能不安全时请求审批![](https://learn.chatgpt.com/images/codex/icons/app-check-md.svg)
- ![](https://learn.chatgpt.com/images/codex/icons/app-shield-exclamation.svg)完全访问权限已在 requirements.toml 中禁用
- ![](https://learn.chatgpt.com/images/codex/icons/app-settings-cog.svg)自定义（config.toml）使用 config.toml 中定义的权限

 安全控制措施决定了 ChatGPT 和 Codex 开发者工具可以访问哪些资源，以及如何审查敏感操作。权限、沙盒、审批和网络访问控制共同划定信任边界。Codex Security 可帮助您发现并修复漏洞，网络安全指南则说明如何处理涉及安全的敏感任务。 

-  

 权限   控制文件系统访问、网络访问和命令执行，并设置审批和审查方式。   

  -  [ 权限  ](permissions.md) 
  -  [ 沙盒  ](sandboxing.md) 
  -  [ 自动审查  ](sandboxing/auto-review.md) 
  -  [ 智能体审批与安全  ](agent-approvals-security.md) 
  -  [ 互联网访问  ](cloud/internet-access.md)  

-  

 Codex Security   发现、分析并修复漏洞。   

  -  [ Codex Security 概览  ](security.md) 
  -  [ Codex Security 插件  ](security/plugin.md) 
  -  [ Codex Security CLI  ](security/cli.md) 
  -  [ Codex Security TypeScript SDK  ](security/sdk.md) 
  -  [ Daybreak Defense Factory 设置  ](security/setup.md) 
  -  [ 审查扫描结果和修复方案  ](security/findings-and-fixes.md) 
  -  [ 安全审查  ](security/security-review.md) 
  -  [ 威胁模型  ](security/threat-model.md) 
  -  [ Daybreak Defense Factory 常见问题  ](security/faq.md)  

-  

 网络安全   选择获批的模型，并为网络安全任务配置防护措施。   

  -  [ 模型与受信任访问  ](cyber-safety.md) 
  -  [ 推荐配置  ](cyber-safety/recommended-configuration.md)

---

[全书目录](../CATALOG.md) · [上一章 · 分析 API](enterprise/analytics-api.md) · [下一章 · 治理](enterprise/governance.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security-administration)
