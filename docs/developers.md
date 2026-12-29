# 开发者概览

[全书目录](../CATALOG.md) · [上一章 · 用量和费用](sites/usage-and-cost.md) · [下一章 · Codex CLI](codex/cli.md)

在您的代码库和开发环境中使用 Codex，将其用于自动化任务，并与团队工具集成。 

[探索开发工作流](code-review.md)       

<a name="section-1"></a>

### 输出

- ![](images/b91c8e7ae6ed6d6fef9f8415.svg)src/app/page.tsx
- ![](images/b91c8e7ae6ed6d6fef9f8415.svg)src/components/Header.tsx
- ![](images/b91c8e7ae6ed6d6fef9f8415.svg)src/styles/globals.css
- ![](images/b91c8e7ae6ed6d6fef9f8415.svg)package.json
- homepage-preview.png

<a name="section-2"></a>

### 子智能体

已完成 2 个![](images/6bbf19d3c1d252c8a263f84e.svg)![](images/730990ff070c77eb41ac586f.svg)

<a name="section-3"></a>

### 来源

- 
- 
- 
- 

![](images/2c2f34a3a76d55410fd34a76.svg)代码审查![](images/a582a41280136351be094509.svg)![](images/496489dafd2212c963be3f4d.svg)![](images/94233f5f9d80632668cc0f53.svg)![](images/5e45cc4f19641d047a4e078b.svg)分支![](images/9569292ad2404f61c545209a.svg)+148-36![](images/013fcc11848680ca980b00f1.svg)![](images/595ddfd72a806bbc269d4485.svg)![](images/3a802b50ac2aa4f68dd77617.svg)![](images/2bd0067b0517ff30c15d3b0a.svg)![](images/12758973cebcab359de4c10f.svg)![](images/3c7446daf48f7c9d504521ac.svg)提交或推送![](images/9569292ad2404f61c545209a.svg)codex/updates→origin/main![](images/9569292ad2404f61c545209a.svg)M↓src/app/page.tsx+148-36

1. 12 export default function HomePage() {
1. 13+  return <main className="page-shell">
1. 14+  <Header title="Acme Studio" />
1. 15+  <section className="hero">
1. 16+  <h1>Build better products.</h1>
1. 17+  </section>
![](images/4763b73f1f93795279e1dc02.svg)筛选文件…![](images/9569292ad2404f61c545209a.svg)src

- M↓src/app/page.tsxM
- M↓src/components/Header.tsxM
- M↓src/components/Button.tsxA
- M↓src/styles/globals.cssM
- M↓package.jsonM

![](images/71f11b4c7b87e85e9e16a831.svg)user@com-97985+➜webappgit:(codex/updates)✗

 Codex 支持日常编码，也支持在本地和云端环境中进行更深入的集成。您可以审查代码、使用集成终端、复用技能和插件、通过 SDK 和 App Server 实现自动化，也可以集成团队工具，查阅各开发工具的参考资料。 

-  

 开发工作流   在 ChatGPT 中审查更改并使用开发工具。   

  -  [代码审查](code-review.md)  
  -  [集成终端](integrated-terminal.md)   

-  

 扩展与自动化   封装开发工作流，运行确定性的自动化流程。   

  -  [构建技能](build-skills.md)  
  -  [构建插件](build-plugins.md)  
  -  [站点工具（WebMCP）](webmcp.md)  
  -  [扩展浏览器标注功能](annotations-extensibility.md)  
  -  [钩子](hooks.md)   

-  

 环境   选择运行开发任务的位置和隔离方式。   

  -  [环境](environments/modes.md)  
  -  [本地环境](environments/local-environment.md)  
  -  [Git 工作树](environments/git-worktrees.md)  
  -  [开发机](environments/dev-box.md)   

-  

 Codex 云端   在云端运行编码任务，使用项目工具并访问所需服务。   

  -  [云端环境](environments/cloud-environments.md)   

-  

 使用 Codex 进行开发   将 Codex 集成到产品、系统和自动化工作流中。   

  -  [Codex SDK](codex-sdk.md)  
  -  [App Server](app-server.md)  
  -  [GitHub Action](github-action.md)  
  -  [非交互模式](non-interactive-mode.md)   

-  

 第三方集成   在团队已有的工具中委派任务并跟踪进度。   

  -  [GitHub](third-party/github.md)  
  -  [GitLab（测试版）](third-party/gitlab.md)  
  -  [Slack](third-party/slack.md)  
  -  [Linear](third-party/linear.md)   

-  

 参考资料   查阅各开发工具的命令、设置和插件提交错误说明。   

  -  [自定义 CLI](cli-customization.md)  
  -  [开发者命令](developer-commands--cli.md)  
  -  [开发者设置](developer-settings.md)

---

[全书目录](../CATALOG.md) · [上一章 · 用量和费用](sites/usage-and-cost.md) · [下一章 · Codex CLI](codex/cli.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/developers)
