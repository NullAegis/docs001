# 高级部署

[全书目录](../../CATALOG.md) · [上一章 · 云端任务的本机访问](cloud-local-access.md) · [下一章 · Amazon Bedrock](../amazon-bedrock.md)

<details>
<summary>本章目录</summary>

- [通过网关连接](#section-1)
- [直接连接到模型提供商](#section-2)
- [测试并向团队部署](#section-3)

</details>

Codex 在每位开发者的工作站上运行。作为管理员，您可以选择模型端点，指定开发者可用的模型及其身份验证方式。您可以让 Codex 通过组织的网关连接到模型提供商，也可以让它直接连接到模型提供商。

<a name="section-1"></a>

## 通过网关连接

在每个客户端上配置网关地址。开发者可以使用网关原生支持的 OAuth、限定了权限范围的 API 密钥或凭据辅助程序[向网关验证身份](connect-to-a-gateway.md#choose-an-authentication-method)。网关会将模型请求路由到您配置的提供商。

![在开发者的工作站上，Codex CLI 或桌面应用使用网关地址和开发者凭据连接到网关。网关将模型请求路由到 OpenAI、Amazon Bedrock 或 Azure OpenAI。](../images/ae87eb9eacf9977e22161d36.webp)

开发者可以[使用 ChatGPT 登录](connect-to-a-gateway.md#sign-in-with-chatgpt-through-a-gateway)，并按照所属工作空间的策略使用 Codex，包括[智能体安全](agent-security.md#where-settings-apply)策略和适用的[用量限制](usage-limits.md#know-when-these-controls-apply)。只有在使用 [OpenAI 直接提供的推理服务](connect-to-a-gateway.md#handle-credentials-at-the-gateway)时，才支持通过网关使用 ChatGPT 登录。网关必须使用开发者的 ChatGPT 凭据将模型请求发送到 `https://chatgpt.com/backend-api/codex`。

如果使用 Amazon Bedrock、Azure OpenAI 或 Google Cloud 等第三方提供商，请将网关配置为使用相应提供商的 API 凭据。

<a name="section-2"></a>

## 直接连接到模型提供商

如果开发者在自己的工作站上向提供商验证身份，请使用直连方式。客户端会将模型请求发送到您配置的提供商端点。

![Codex CLI 或桌面应用直接连接到 OpenAI、Amazon Bedrock 或 Azure OpenAI。](../images/8a3db89074a93148ac563d98.webp)

| 提供商 | 配置指南 |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI | [使用 ChatGPT 登录](../auth.md#sign-in-with-chatgpt)即可通过订阅访问 Codex，也可以[使用 OpenAI API 密钥](../auth.md#sign-in-with-an-api-key)访问。 |
| Amazon Bedrock | [配置 Bedrock 访问权限](../amazon-bedrock.md)。如果使用 AWS GovCloud，请参阅 [GovCloud 部署指南](https://learn.chatgpt.com/zh-Hans/docs/enterprise/govcloud-configuration)。 |
| Azure OpenAI | [配置 Azure 端点和 API 密钥](../config-file/config-advanced.md#azure-provider-and-per-provider-tuning)。 |

<a name="section-3"></a>

## 测试并向团队部署

1. **配置一个试点客户端。** 按照所选连接方式对应的指南进行配置。如果客户端已配置为使用预期的提供商和模型，可直接进入验证步骤。
2. **验证模型请求。** 确认当前使用的提供商和模型，然后从试点工作站发送一条简短的提示词。如果使用 Bedrock，请[验证端点、AWS 区域和模型访问权限](../amazon-bedrock.md#verify-your-connection)。如果使用网关，请[检查请求记录](connect-to-a-gateway.md#verify-the-connection)，确认用户和模型路由均符合预期。逐一测试您计划支持的每个客户端。
3. **分发设置。** 为目标开发者应用[托管配置](managed-configuration.md)。如果通过网关部署，请按照[部署指南](roll-out-a-gateway.md)分发提供商设置，并验证凭据的处理方式。

---

[全书目录](../../CATALOG.md) · [上一章 · 云端任务的本机访问](cloud-local-access.md) · [下一章 · Amazon Bedrock](../amazon-bedrock.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/self-managed-overview)
