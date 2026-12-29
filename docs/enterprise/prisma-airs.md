# Prisma AIRS

[全书目录](../../CATALOG.md) · [上一章 · 合规与审计 API](compliance-api.md) · [下一章 · 模型与可信访问](../cyber-safety.md)

<details>
<summary>本章目录</summary>

- [准备工作](#section-1)
- [连接 Prisma AIRS](#section-2)
- [选择端点](#section-3)
- [选择提示词处理方式](#section-4)
- [了解扫描范围](#section-5)
- [管理连接](#section-6)

</details>

连接 Palo Alto Networks Prisma AIRS 后，Codex 提示词会在发送给模型之前接受安全策略检查。工作空间管理员只需为自己的工作空间配置一次此集成。

Prisma AIRS 可以实施安全配置文件中设置的防护措施，例如防止数据丢失、检测提示词注入和检测恶意 URL。

<a name="section-1"></a>

## 准备工作

您需要具备以下条件：

- 已开通 Prisma AIRS 访问权限的 ChatGPT 工作空间。请联系您的 OpenAI 客户团队申请访问权限。
- 工作空间管理员权限。
- Prisma AIRS API 密钥、已配置的安全配置文件，以及您的部署所使用的服务端点。

<a name="section-2"></a>

## 连接 Prisma AIRS

1. 以工作空间管理员身份打开[管理控制台](https://admin.openai.com)，然后选择您的工作空间。
2. 在**策略与安全**下选择**外部防护措施**，然后找到 **Prisma AIRS**。如果没有此条目，请联系您的 OpenAI 客户团队，为您的工作空间开通访问权限。
3. 输入您的 **API 密钥**、**安全配置文件**的名称或 ID，以及**端点 URL**。
4. 选择**执行模式**，并指定**当 AIRS 发生故障时**应采取的操作。
5. 选择**保存连接**。Codex 会验证连接并加密您的 API 密钥。
6. 选择**测试连接**，验证已保存的配置。
7. 打开**启用 Prisma AIRS** 开关，开始扫描整个工作空间的提示词。

仅保存连接不会启动扫描。您还必须打开**启用 Prisma AIRS** 开关。

<a name="section-3"></a>

## 选择端点

请使用获准用于您的 Prisma AIRS 部署的端点：

| 地区 | 端点 |
| ------------- | -------------------------------------------------------- |
| 美国 | `https://service.api.aisecurity.paloaltonetworks.com` |
| 德国 | `https://service-de.api.aisecurity.paloaltonetworks.com` |
| 印度 | `https://service-in.api.aisecurity.paloaltonetworks.com` |
| 新加坡 | `https://service-sg.api.aisecurity.paloaltonetworks.com` |

Codex 默认使用美国端点。工作空间的数据驻留要求可能会限制您可使用的端点。

<a name="section-4"></a>

## 选择提示词处理方式

**执行模式**决定如何处理 Prisma AIRS 标记的提示词：

- **阻止**：阻止将提示词发送给模型。这是默认设置。
- **仅告警**：记录检测结果，并允许将提示词发送给模型。

如果 Prisma AIRS 不可用或未响应，Codex 会根据**当 AIRS 发生故障时**这一设置处理提示词：

- **允许提示词通过**：即使扫描未完成，也允许提示词通过。这是默认设置。
- **阻止提示词**：暂时阻止提示词通过，直到 Prisma AIRS 能够对其进行扫描。

如果您的安全策略要求根据扫描结果决定是否放行扫描范围内的每一条提示词，请选择**阻止提示词**。

<a name="section-5"></a>

## 了解扫描范围

Codex 会将新提交的提示词文本发送到已配置的 Prisma AIRS 端点进行检查。当用户登录已配置的 ChatGPT 工作空间时，扫描适用于此集成覆盖的 Codex 工作流，包括 Codex App、CLI、IDE 扩展程序和 Codex 云端。使用平台 API 密钥进行身份验证的会话不在扫描范围内。如需强制用户使用指定的登录方式和工作空间，请参阅[强制使用指定的登录方式或工作空间](../auth.md#enforce-a-login-method-or-workspace)。

Prisma AIRS 不会通过此集成扫描助手回复、工具调用、工具结果、文件或图像。您设置的安全配置文件决定 Prisma AIRS 会检测哪些威胁和敏感数据。

Codex 会加密您的 API 密钥。保存后，Codex 不会再显示该密钥。启用提示词检查前，请查阅 Palo Alto Networks 的数据处理、保留和驻留政策。这些政策适用于发送到 Prisma AIRS 的提示词。

<a name="section-6"></a>

## 管理连接

返回[管理控制台](https://admin.openai.com)，选择您的工作空间，然后打开**策略与安全** > **外部防护措施**来管理此集成：

- 选择**测试连接**，验证已保存的 API 密钥、安全配置文件和端点。
- 输入新密钥，然后选择**轮换 API 密钥**。这会替换已保存的密钥，并保留其他设置。
- 关闭**启用 Prisma AIRS** 开关，即可停止扫描并保留已保存的配置。
- 选择**断开连接**并确认，即可停止扫描并删除已保存的连接和 API 密钥。

<a name="section-7"></a>

### 侧边栏中没有相应条目时如何停用或断开连接

如果工作空间已有保存的配置，但侧边栏中没有**外部防护措施**，工作空间管理员可以访问 `https://admin.openai.com/workspace/<workspace-id>/external-guardrails`，打开功能受限的恢复页面。请将 `<workspace-id>` 替换为管理控制台 URL 中的工作空间 ID。

在此页面上，您可以查看已保存的配置、关闭**启用 Prisma AIRS** 开关，或选择**断开连接**并确认。您无法在此页面上设置集成、更改配置、测试连接、轮换密钥或重新启用集成。请联系您的 OpenAI 客户团队恢复配置权限。

如需进一步了解工作空间设置和策略管理，请参阅[管理员部署指南](admin-setup.md)和[托管配置](managed-configuration.md)。

---

[全书目录](../../CATALOG.md) · [上一章 · 合规与审计 API](compliance-api.md) · [下一章 · 模型与可信访问](../cyber-safety.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/prisma-airs)
