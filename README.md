# ChatGPT 与 Codex 中文手册

[从第一章开始](guide/01.md)　·　[九卷文档索引](CATALOG.md)　·　[官方更新日志](https://learn.chatgpt.com/zh-Hans/docs/changelog)　·　[同步记录](https://github.com/NullAegis/docs001/actions/workflows/sync.yml)

用十个问题串起一次 Codex 项目实践。点章名读中文导读，点「原文」打开官方简体中文文档。每章末尾都能直接跳到官方小节，或者继续读下一章。

<!-- stats -->
**214** 个官方入口 · **10** 篇导读 · **77** 个小节直达链接 · 最近检测到内容变化 **2026-12-29**
<!-- /stats -->

## 选读目录

| 章 | 导读 | 官方文档 |
| --- | --- | --- |
| 01 | [与智能体协作](guide/01.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/working-with-agents) |
| 02 | [编写提示词](guide/02.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/prompting) |
| 03 | [在终端中使用 Codex](guide/03.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/codex/cli) |
| 04 | [配置文件与优先级](guide/04.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/config-file/config-basic) |
| 05 | [用 AGENTS.md 约定协作方式](guide/05.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/agents-md) |
| 06 | [命令规则与审批](guide/06.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/rules) |
| 07 | [把重复工作整理成技能](guide/07.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/build-skills) |
| 08 | [使用 MCP 连接工具](guide/08.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/extend/mcp) |
| 09 | [用 Hooks 检查工作流程](guide/09.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/hooks) |
| 10 | [拆分任务与使用子智能体](guide/10.md) | [原文](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/subagents) |

**按任务选读**

- 刚开始使用 Codex，可以从 [任务怎么说清楚](guide/02.md) 读到 [第一次打开仓库](guide/03.md)。
- 想让团队规范长期生效，先看 [AGENTS.md](guide/05.md)，再看 [命令审批](guide/06.md)。
- 想减少重复操作，可以对照 [Skills](guide/07.md)、[MCP](guide/08.md) 和 [Hooks](guide/09.md) 的适用场景。

## 按主题查阅

1. [基础入门](CATALOG.md#vol-1)
2. [客户端与日常操作](CATALOG.md#vol-2)
3. [协作与发布](CATALOG.md#vol-3)
4. [Codex 开发工具](CATALOG.md#vol-4)
5. [配置与运行环境](CATALOG.md#vol-5)
6. [扩展与自动化](CATALOG.md#vol-6)
7. [组织管理与部署](CATALOG.md#vol-7)
8. [安全与治理](CATALOG.md#vol-8)
9. [更新与附录](CATALOG.md#vol-9)

[查看新发现的页面与待核对条目](CATALOG.md#updates)

## 每日同步

[GitHub Actions](.github/workflows/sync.yml) 每天北京时间 04:37 计划运行，也可以在 Actions 页面手动运行。工作流从官方索引和站点地图发现页面，读取十篇中文文档及其网页小节，检查英文合订本是否变化。只有目录、章节或内容摘要发生变化时才提交。

本项目是非官方阅读指南。公开仓库保留原创导读、来源链接和校验信息。来源内容归原权利人所有，正文、图片和交互示例以 [OpenAI 文档](https://learn.chatgpt.com/zh-Hans/docs) 为准。

<details>
<summary>在本地生成可连续阅读的中文 Markdown 选集</summary>

在允许使用这些内容的范围内，用 Python 3.10 或更高版本在仓库根目录运行，无需安装依赖。

```sh
python -B sync.py --book
```

打开生成的 `book/README.md` 即可阅读。选集保留代码块和表格，图片及部分跨页引用需要联网。该目录已加入 Git 忽略列表。省略 `--book` 可只刷新公开索引与校验信息。

</details>
