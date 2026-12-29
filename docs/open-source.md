# 开源项目

[全书目录](../CATALOG.md) · [上一章 · 在 Linear 使用 Codex](third-party/linear.md) · [下一章 · 配置总览](configuration.md)

<details>
<summary>本章目录</summary>

- [开源组件](#section-1)
- [在哪里报告问题和提出功能需求](#section-2)

</details>

OpenAI 在 GitHub 上公开开发 Codex 的关键组件。您可以在那里关注开发进展、报告问题并提出改进建议。

如果您维护着一个广泛使用的开源项目，或希望提名重要开源项目的维护者，也可以[申请加入 Codex for OSS 计划](https://developers.openai.com/community/codex-for-oss?translationFallback=zh-Hans)，获取 API 额度和包含 Codex 的 ChatGPT Pro 订阅。部分申请者还可获得 Codex Security 的访问权限。

<a name="section-1"></a>

## 开源组件

| 组件 | 代码位置 | 说明 |
| ----------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Codex CLI | [openai/codex](https://github.com/openai/codex) | Codex 开源开发的主要代码仓库 |
| Codex SDK | [openai/codex/codex-sdk](https://github.com/openai/codex/tree/main/sdk) | SDK 源代码位于 Codex 代码仓库中 |
| Codex Security CLI | [openai/codex-security](https://github.com/openai/codex-security) | 用于发现和验证安全漏洞的 CLI |
| Codex Security TypeScript SDK | [openai/codex-security/sdk/typescript](https://github.com/openai/codex-security/tree/main/sdk/typescript) | 用于运行 Codex Security 扫描的 TypeScript SDK |
| Codex App Server | [openai/codex/codex-rs/app-server](https://github.com/openai/codex/tree/main/codex-rs/app-server) | App Server 源代码位于 Codex 代码仓库中 |
| 技能 | [openai/skills](https://github.com/openai/skills) | 可扩展 ChatGPT 和 Codex 功能的可复用技能 |
| 插件 | [openai/plugins](https://github.com/openai/plugins) | 适用于 ChatGPT 和 Codex 的可复用插件 |
| IDE 扩展程序 | - | 未开源 |
| Codex 云端 | - | 未开源 |
| 通用云端环境 | [openai/codex-universal](https://github.com/openai/codex-universal) | Codex 云端使用的基础环境 |

<a name="section-2"></a>

## 在哪里报告问题和提出功能需求

请在相应的 GitHub 代码仓库中报告缺陷或提出功能需求：

- Codex 缺陷报告和功能需求：[openai/codex/issues](https://github.com/openai/codex/issues)
- Codex Security CLI 和 TypeScript SDK 的缺陷报告和功能需求：[openai/codex-security/issues](https://github.com/openai/codex-security/issues)
- 讨论区：[openai/codex/discussions](https://github.com/openai/codex/discussions)

提交议题时，请注明您使用的组件（CLI、SDK、IDE 扩展程序、Codex 云端或 Codex Security），并尽可能提供版本号。

`openai/codex` 代码仓库接受社区通过议题提交的贡献，包括缺陷报告、复现步骤和根因分析。该代码仓库不接受外部代码贡献或 Pull Request。详情请参阅[贡献指南](https://github.com/openai/codex/blob/main/docs/contributing.md)。

---

[全书目录](../CATALOG.md) · [上一章 · 在 Linear 使用 Codex](third-party/linear.md) · [下一章 · 配置总览](configuration.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/open-source)
