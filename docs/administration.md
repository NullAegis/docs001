# 管理概览

[全书目录](../CATALOG.md) · [上一章 · App Server](app-server.md) · [下一章 · 部署指南](enterprise/admin-setup.md)

为 ChatGPT、Codex 开发者工具、API、插件和已连接的系统设定访问权限和策略边界。 

[ 开始部署 ](enterprise/admin-setup.md)      

<a name="section-1"></a>

### OpenAI

- 成员
- 群组
- 访问令牌

<a name="section-2"></a>

### 成员

所有角色

- Maya Brooks
- Theo Martin
- Nina Patel

- All roles
- Member
- Analytics Viewer
- Admin
- Owner

 先阅读管理员部署指南，再设置身份和访问权限。有关应用安装、更新和工作空间策略，请参阅“配置”。如需通过云服务提供商或组织网关建立连接，请参阅“高级部署”。浏览各部分，了解如何管理功能、查看用量和配置安全措施。 

-  

 入门   规划部署，了解日常管理所需的工具。   

  -  [ 管理员部署指南  ](enterprise/admin-setup.md) 
  -  [ 管理插件  ](enterprise/admin-plugin.md)  

-  

 功能配置   选择一项配置任务，然后查看相应的访问和安全要求。   

  -  [ 配置 dot 权限  ](enterprise/dots-admin-guide.md) 
  -  [ 管理 ChatGPT 资料空间的共享和访问权限  ](space/collaboration.md#for-workspace-admins) 
  -  [ 站点管理  ](enterprise/sites.md) 
  -  [ 设置团队和团队任务  ](enterprise/teams.md#for-workspace-admins) 
  -  [ 在 Slack 或 Teams 中设置 @ChatGPT  ](enterprise/chatgpt-slack-and-teams.md) 
  -  [ 设置工作空间连接  ](enterprise/shared-connections.md#set-up-a-connection) 
  -  [ 工作模式云端和 dot 的本地计算机访问权限  ](enterprise/cloud-local-access.md#how-to-set-up-local-computer-access)  

-  

 身份和访问管理   管理登录、账号预配、角色和凭据。   

  -  [ 身份验证概览  ](auth.md) 
  -  [ 群组和预配  ](enterprise/groups-and-provisioning.md) 
  -  [ 动态群组  ](enterprise/dynamic-groups.md) 
  -  [ 用户生命周期管理  ](enterprise/user-lifecycle.md) 
  -  [ 角色和工作空间权限  ](enterprise/roles-and-workspace-permissions.md) 
  -  [ 个人访问令牌  ](enterprise/access-tokens.md) 
  -  [ 服务账号  ](enterprise/service-accounts.md)  

-  

 配置   管理应用的安装和更新、运行时设置、远程连接以及工作空间中的可用模型。   

  -  [ 部署 Windows 应用和 CLI  ](enterprise/windows-deployment.md) 
  -  [ 使用 NFS 主目录运行 Codex  ](environments/network-file-systems.md) 
  -  [ 管理应用更新  ](enterprise/manage-app-updates.md) 
  -  [ 受管理的配置  ](enterprise/managed-configuration.md) 
  -  [ 桌面浏览器策略  ](enterprise/desktop-browser-policies.md) 
  -  [ 自行托管团队的 Codex 配置  ](enterprise/configuration-server.md) 
  -  [ Codex 安全配置实用指南  ](enterprise/security-cookbook.md) 
  -  [ 远程连接  ](remote-connections.md) 
  -  [ 工作空间中的可用模型  ](enterprise/workspace-model-availability.md)  

-  

 高级部署   配置云端直连或组织网关，然后选择用户可以访问的模型。   

  -  [ 高级部署方案  ](enterprise/self-managed-overview.md) 
  -  [ Amazon Bedrock  ](amazon-bedrock.md) 
  -  [ Google Cloud  ](enterprise/connect-to-vertex-ai.md) 
  -  [ GovCloud 部署  ](https://learn.chatgpt.com/zh-Hans/docs/enterprise/govcloud-configuration) 
  -  [ 连接到网关  ](enterprise/connect-to-a-gateway.md) 
  -  [ 部署网关  ](enterprise/roll-out-a-gateway.md)  

-  

 ChatGPT EDU   比较教育套餐，并为您的教育机构配置访问权限。   

  -  [ 教育套餐  ](enterprise/education-plans.md) 
  -  [ 高等院校配置指南  ](enterprise/higher-education-roles-and-permissions.md)  

-  

 ChatGPT   查看 ChatGPT 任务概览和管理参考资料。   

  -  [ 概览  ](enterprise/chatgpt-work-overview.md) 
  -  [ 云端安全  ](enterprise/chatgpt-work-cloud-security.md) 
  -  [ 本地安全  ](enterprise/chatgpt-work-local-security.md) 
  -  [ 用量和费用  ](enterprise/chatgpt-work-usage-and-cost.md) 
  -  [ 管理员常见问题  ](enterprise/work-admin-faq.md)  

-  

 协作与共享   管理 GPT 的共享权限和所有权。   

  -  [ GPT 与共享  ](enterprise/gpts-and-sharing.md)  

-  

 插件与连接   管理插件安装、插件附带的技能、由连接器提供的功能，以及已连接服务的访问权限。   

  -  [ 插件控制设置  ](enterprise/apps-and-connectors.md) 
  -  [ 从 GitHub 导入并同步插件  ](enterprise/plugin-management.md) 
  -  [ 技能控制设置  ](enterprise/skills.md) 
  -  [ 将自定义 GPT 迁移到插件  ](migrate-custom-gpts.md)  

-  

 用量与分析   查看工作空间的用量和普及情况，并自动生成报告。   

  -  [ 工作空间分析  ](enterprise/workspace-analytics.md) 
  -  [ 用量洞察  ](enterprise/usage-insights.md) 
  -  [ 分析 API  ](enterprise/analytics-api.md)  

-  

 安全与合规   查看工作空间的安全策略、治理方式和审计控制措施。   

  -  [ 治理  ](enterprise/governance.md) 
  -  [ 智能体安全  ](enterprise/agent-security.md) 
  -  [ dot 的使用安全与安全防护  ](enterprise/dots-security.md) 
  -  [ Prisma AIRS  ](enterprise/prisma-airs.md) 
  -  [ HIPAA 配置  ](https://learn.chatgpt.com/zh-Hans/docs/hipaa-configuration) 
  -  [ 合规 API 和审计事件  ](enterprise/compliance-api.md)

---

[全书目录](../CATALOG.md) · [上一章 · App Server](app-server.md) · [下一章 · 部署指南](enterprise/admin-setup.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/administration)
