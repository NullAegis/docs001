# Amazon Bedrock

[全书目录](../CATALOG.md) · [上一章 · 高级部署](enterprise/self-managed-overview.md) · [下一章 · Google Cloud Vertex AI](enterprise/connect-to-vertex-ai.md)

<details>
<summary>本章目录</summary>

- [工作原理](#section-27)
- [开始之前](#section-28)
- [配置 Codex 以使用 Amazon Bedrock](#section-29)
- [支持的模型](#section-42)
- [功能可用性](#section-48)
- [故障排查](#section-50)
- [支持范围](#section-51)

</details>

配置 ChatGPT 和 Codex 中的本地任务，即可使用 Amazon Bedrock 提供的 OpenAI 模型。在此配置下，本地客户端向 Bedrock 发送模型请求，身份验证和访问控制由 AWS 管理。

本页介绍如何直接访问 Bedrock。如果您的组织已提供模型网关，请按照[无需登录 ChatGPT 即可连接网关](enterprise/connect-to-a-gateway.md) 中的说明操作。这种方式支持通过组织的身份提供商使用网关原生 OAuth，Bedrock 凭证由网关管理。有关部署说明，请参阅[部署网关](enterprise/roll-out-a-gateway.md) 。

通过 AWS Marketplace 购买的 ChatGPT Enterprise 是一项独立服务，与本文介绍的 Bedrock 客户端配置不同。有关该服务的驻留要求，请参阅 

[帮助中心的数据驻留和推理驻留指南](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt) 

。

<a name="工作原理"></a>

<a name="section-27"></a>

## 工作原理

在本地 ChatGPT 或 Codex 客户端中将 Amazon Bedrock 配置为模型提供商后，请求不会经过 OpenAI 托管的 Responses API。本地客户端将模型请求发送到 Amazon Bedrock。对于受支持的 OpenAI 模型，Bedrock 提供与 OpenAI 兼容的 Responses API 实现。

此配置使用 AWS 原生身份验证。用户通过 Bedrock API 密钥或 AWS IAM 凭证进行身份验证。使用此提供商时，用户不通过 ChatGPT 登录，也不使用 `OPENAI_API_KEY`。

<a name="开始之前"></a>

<a name="section-28"></a>

## 开始之前

请确保您具备以下条件：

- 持有要使用的 AWS 账户的凭证。 
- 有权访问 Amazon Bedrock 中受支持的 OpenAI 模型。 
- 有权访问提供所选模型的 AWS 区域。 
- 具有调用所选模型或推理配置文件所需的 AWS 权限。 

请检查所选模型的 IAM 要求。例如，通过 Runtime 调用 GPT-6 Sol 时，还需要拥有对该账户默认项目执行 `bedrock:InvokeModel` 的权限。请参阅 AWS 的 [GPT-6 Sol 设置说明](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-sol.html) 。

<a name="配置-codex-以使用-amazon-bedrock"></a>

<a name="section-29"></a>

## 配置 Codex 以使用 Amazon Bedrock

<a name="选择-amazon-bedrock-作为提供商"></a>

<a name="section-30"></a>

### 选择 Amazon Bedrock 作为提供商

<a name="bedrock-client-setup-label"></a>

 按客户端查看 Bedrock 设置步骤         

如果 Codex 已使用您的 AWS 凭证访问 Bedrock，请直接[验证连接](amazon-bedrock.md) 。如果是首次设置，或当前 CLI 会话尚未登录，请按以下步骤操作：

1. 启动 `codex`。在登录界面上，选择使用 Amazon Bedrock。 
1. 选择 Codex 检测到的 AWS 配置文件或凭证，也可以自行选择凭证方式。如果 Codex 未检测到凭证，请选择 AWS 配置文件、AWS 访问密钥、环境变量或 Bedrock API 密钥。 
1. 按照所选凭证方式的提示操作，并在系统提示时输入 AWS 区域。如果选择了环境变量，请在 shell 中设置相应变量，然后重启 Codex。 

![Codex CLI 未检测到 AWS 凭证时，界面上显示四种 Amazon Bedrock 凭证选项。](images/0f707649be080efdc824107b.webp)

1. 在通过其他方式登录界面上，选择使用 Amazon Bedrock。 

![桌面应用的登录界面上显示“使用 Amazon Bedrock”选项。](images/6d5c9bea6458eb75335cb253.webp)

1. 在设置 Amazon Bedrock 界面上，打开选择登录方式。选择 AWS 配置文件、AWS 访问密钥或 Bedrock API 密钥。如果选择 AWS 配置文件，请输入配置文件名称和 AWS 区域，然后选择继续。 

![Amazon Bedrock 设置界面已选中“AWS 配置文件”，并显示配置文件名称和 AWS 区域输入框。](images/27609e159546b7bd69b4ed3c.webp)

1. 打开一个新任务并[验证配置](amazon-bedrock.md) 。如果您的组织提供了配置文件，请按照[手动配置步骤](amazon-bedrock.md) 操作。 

<a name="手动配置-bedrock"></a>

<a name="section-31"></a>

### 手动配置 Bedrock

ChatGPT 桌面应用、Codex CLI、IDE 扩展程序和 SDK 均读取同一组分层的本地配置。如需手动配置提供商或更改端点，请编辑 `~/.codex/config.toml`。

请根据要使用的 Amazon Bedrock 端点选择提供商：跨区域推理（CRIS）使用 Bedrock Runtime，区域内推理使用 Bedrock Mantle。

新建配置时，请使用 Bedrock Runtime。如果要使用 Daybreak Blue 或 Daybreak Red，请按照 [Daybreak 模型配置说明](amazon-bedrock.md) 配置 Mantle。

对于 Runtime，请使用以下配置：

````
model_provider = "amazon-bedrock-runtime"
web_search = "disabled"
````

如需在 Codex 中使用托管网页搜索，请使用 [Bedrock Mantle](amazon-bedrock.md) （`amazon-bedrock`）。Codex 的 Runtime 提供商（`amazon-bedrock-runtime`）不支持托管网页搜索。

<a name="配置-aws-凭证"></a>

<a name="section-32"></a>

#### 配置 AWS 凭证

ChatGPT 和 Codex 中的本地任务支持两种 Bedrock 身份验证方式，并按以下顺序检查：

1. Bedrock API 密钥。 
1. AWS SDK 凭证链。 

<a name="bedrock-api-密钥"></a>

<a name="section-33"></a>

##### Bedrock API 密钥

在本地客户端能读取的环境中设置 Bedrock API 密钥。使用 API 密钥进行身份验证时，必须指定区域。

````
export AWS_BEARER_TOKEN_BEDROCK="<your-bedrock-api-key>"
export AWS_REGION=us-east-2
````

在 Windows PowerShell 中：

````
$env:AWS_BEARER_TOKEN_BEDROCK = "<your-bedrock-api-key>"
$env:AWS_REGION = "us-east-2"
````

<a name="共享-aws-配置文件"></a>

<a name="section-34"></a>

##### 共享 AWS 配置文件

配置共享的 AWS `config` 和 `credentials` 文件：

````
aws configure
````

<a name="aws-访问密钥"></a>

<a name="section-35"></a>

##### AWS 访问密钥

通过环境变量设置 AWS 访问密钥：

````
export AWS_ACCESS_KEY_ID="<your-access-key-id>"
export AWS_SECRET_ACCESS_KEY="<your-secret-access-key>"
````

如果使用临时凭证，还需设置会话令牌：

````
export AWS_SESSION_TOKEN="<your-session-token>"
````

<a name="aws-管理控制台凭证"></a>

<a name="section-36"></a>

##### AWS 管理控制台凭证

使用 AWS 管理控制台凭证登录：

````
aws login
````

<a name="aws-sso-或命名配置文件"></a>

<a name="section-37"></a>

##### AWS SSO 或命名配置文件

使用 AWS SSO 登录，并选择指定名称的配置文件：

````
aws sso login --profile codex-bedrock
export AWS_PROFILE=codex-bedrock
````

<a name="联合身份"></a>

<a name="section-38"></a>

##### 联合身份

如果使用企业 SSO 或 OIDC 身份联合，请在本地客户端之外通过 `credential_process` 配置联合身份，让 AWS SDK 获取凭证。在 AWS 配置文件的 `credential_process` 辅助程序中实现浏览器登录、令牌交换、缓存和刷新。

<a name="桌面应用和-ide-扩展程序"></a>

<a name="section-39"></a>

#### 桌面应用和 IDE 扩展程序

桌面应用和 IDE 扩展程序可能不会继承 shell 中的环境变量。请将所需的值写入 `~/.codex/.env`，然后重启应用或扩展程序。在 Windows 上，默认路径为 `%USERPROFILE%\.codex\.env`。

````
export AWS_BEARER_TOKEN_BEDROCK="<your-bedrock-api-key>"
export AWS_REGION=us-east-2
````

<a name="选择模型"></a>

<a name="section-40"></a>

### 选择模型

Codex 根据 `model_provider` 的配置决定在模型选择器中显示哪些模型：设为 `amazon-bedrock-runtime` 时，显示 Bedrock Runtime 端点支持的模型；设为 `amazon-bedrock` 时，显示 Bedrock Mantle 端点支持的模型。

您也可以在配置文件中指定一个[受支持的模型](amazon-bedrock.md) 。内置提供商自带模型目录。切换端点时，请更改提供商，并同步更新所有显式指定的模型 ID。

可用模型因 AWS 区域而异。请参阅 AWS 文档[各模型的可用区域](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html#model-regions-openai) 。

<a name="验证连接"></a>

<a name="section-41"></a>

### 验证连接

- 在 Codex CLI 中打开 `/status`，确认模型提供商与端点匹配：Mantle 区域内推理对应 `amazon-bedrock`，Runtime 全球或地理范围跨区域推理对应 `amazon-bedrock-runtime`。 
- 重启 ChatGPT 桌面应用，然后在 ChatGPT 或 Codex 中开始一个新的本地任务。 
- 重启 IDE 扩展程序后，在扩展程序中开始新会话。 
- 确认所选模型在配置的 AWS 区域中可用，且您的 AWS 身份有权访问该模型。 

然后在新任务中发送以下简短提示词：

````
请只回复以下内容：bedrock-ok
````

预期回复为 `bedrock-ok`。仅凭回复无法判断请求经过的路由，请在客户端中确认提供商和模型。上线前验证时，请使用权限设为只读的临时文件夹，验证客户端能否完成一项无害的本地工具任务，并继续进行下一轮交互。

<a name="支持的模型"></a>

<a name="section-42"></a>

## 支持的模型

使用 Bedrock Runtime 提供商时，请指定推理配置文件 ID；使用 Bedrock Mantle 提供商时，请指定模型 ID。所选模型或推理配置文件必须在您的 AWS 区域中可用，且您的 AWS 身份必须有权访问它。

<a name="使用-bedrock-runtime-端点进行全球或地理范围跨区域推理"></a>

<a name="section-43"></a>

### 使用 Bedrock Runtime 端点进行全球或地理范围跨区域推理

全球 CRIS 可以将请求路由到全球范围内受支持的 AWS 商业区域，而地理范围 CRIS 仅在推理配置文件指定的地理范围内路由请求。请选择符合您的 AWS 权限和数据驻留要求的路由范围。

使用 `model_provider = "amazon-bedrock-runtime"`。如果设置可选的 `model` 配置项，请使用以下列表中的推理配置文件 ID。提供商使用 `https://bedrock-runtime.{region}.amazonaws.com/openai/v1`，其中 `{region}` 是您发送请求时使用的受支持 AWS 源区域。全球 CRIS 和地理范围 CRIS 均使用此端点地址。

<a name="全球-cris"></a>

<a name="section-44"></a>

#### 全球 CRIS

支持的模型及其推理配置文件 ID：

- GPT-6 Astra：`global.openai.gpt-6-astra` 
- GPT-6 Sol：`global.openai.gpt-6-sol` 
- GPT-6 Luna：`global.openai.gpt-6-luna` 

例如，要让 Astra 使用全球 CRIS，请在 `~/.codex/config.toml` 中添加以下配置：

````
model_provider = "amazon-bedrock-runtime"
model = "global.openai.gpt-6-astra"
````

<a name="美国地理范围-cris"></a>

<a name="section-45"></a>

#### 美国地理范围 CRIS

支持的模型及其推理配置文件 ID：

- GPT-6 Astra：`us.openai.gpt-6-astra` 
- GPT-6 Sol：`us.openai.gpt-6-sol` 
- GPT-6 Luna：`us.openai.gpt-6-luna` 

Codex 内置的 Runtime 模型选择器会列出美国地理范围和全球范围的模型版本。

可用模型和 CRIS 选项因 AWS 源区域而异。选择提供商和模型之前，请参阅 AWS 文档[推理配置文件支持的区域和模型](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html) ，其中的链接可用于查看各模型的确切推理配置文件 ID 和可用区域。另请参阅 AWS 文档[各模型的可用区域](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html#model-regions-openai) 。

<a name="使用-bedrock-mantle-端点进行区域内推理"></a>

<a name="section-46"></a>

### 使用 Bedrock Mantle 端点进行区域内推理

使用 `model_provider = "amazon-bedrock"`，也可以指定模型 ID。提供商使用 `https://bedrock-mantle.{region}.api.aws/openai/v1`。

支持的模型及其模型 ID：

- GPT-6 Astra：`openai.gpt-6-astra` 
- GPT-6 Sol：`openai.gpt-6-sol` 
- GPT-6 Luna：`openai.gpt-6-luna` 

在 `us-east-1`（弗吉尼亚北部）区域，您可以通过 Mantle 使用 GPT-6 Sol 和 Luna。可用模型因 AWS 区域而异。选择提供商和模型之前，请参阅 AWS 文档[各模型的可用区域](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html#model-regions-openai) 。有关 GPT-6 Astra 的信息，请参阅 [GPT-6 Astra 的 Bedrock 模型页面](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-astra.html) 。

<a name="daybreak-blue-和-daybreak-red"></a>

<a name="section-47"></a>

#### Daybreak Blue 和 Daybreak Red

获批客户可以在 `us-east-2`（俄亥俄州）区域通过 Mantle 使用以下 Daybreak 模型：

- Daybreak Blue：`openai.gpt-daybreak-blue-5.6-sol` 
- Daybreak Red：`openai.gpt-5.6-cyber` 

注意： 在 [OpenAI 托管的服务](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access-for-cyber-overview) 中，您可以分别选择 Daybreak 和模型。在 Bedrock 上，使用上述模型 ID 即会默认启用 Daybreak 功能，无需额外配置 Daybreak。

这些模型支持通过 `amazon-bedrock` 进行区域内推理，不支持 Runtime，也不支持地理范围或全球范围的跨区域推理。请原样使用上述模型 ID，不要添加 `us.` 或 `global.` 前缀。请参阅 AWS 提供的 [Daybreak Blue](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-daybreak-blue-56-sol.html)  和 [Daybreak Red](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-cyber.html)  模型卡。

请通过 [Daybreak 企业申请表](https://openai.com/form/enterprise-trusted-access-for-cyber/) 或您的 OpenAI 客户团队申请访问权限。获批后，请与您的 AWS 客户团队合作，在 Amazon Bedrock 上开通模型。

模型开通后，请在 `~/.codex/config.toml` 中显式选择 Daybreak Blue：

````
model_provider = "amazon-bedrock"
model = "openai.gpt-daybreak-blue-5.6-sol"

[model_providers.amazon-bedrock.aws]
region = "us-east-2"
````

如果已获准通过 Daybreak Red 访问 GPT-5.6 Cyber，请将模型 ID 替换为 `openai.gpt-5.6-cyber`，并沿用相同的提供商和区域。请保留 [AWS 身份验证配置](amazon-bedrock.md) ，然后[验证所选提供商和模型](amazon-bedrock.md) 。

<a name="功能可用性"></a>

<a name="section-48"></a>

## 功能可用性

此配置支持 ChatGPT 和 Codex 的本地工作流。目前无法使用托管的 ChatGPT 网页版、Codex 云端，以及依赖 OpenAI 托管的云端服务或由云端管理的发现机制的功能。如需在 Codex 中使用托管网页搜索，请[使用 Mantle](amazon-bedrock.md) 。

Codex Security CLI 使用独立的提供商配置。配置时请遵循其 [Amazon Bedrock 设置说明](security/cli/reference.md) ，上文的原生客户端设置不适用于该 CLI。

Amazon Bedrock 不支持快速模式。快速模式使用优先处理，而 Amazon Bedrock 初期仅支持按需推理。

各项功能的可用性

| 功能 | Amazon Bedrock |
| --- | --- |
| 访问方式与客户端 |
| [ChatGPT 网页版](use-chatgpt-for-work.md)  | Amazon Bedrock · 不可用 |
| [Codex 云端](cloud.md)  | Amazon Bedrock · 不可用 |
| [ChatGPT 桌面应用中的 ChatGPT 或 Codex](app.md)  | Amazon Bedrock · 可用 |
| [Codex CLI](codex/cli.md)  | Amazon Bedrock · 可用 |
| [Codex Security CLI](security/cli.md)  | Amazon Bedrock · 可用 |
| [IDE 扩展程序](codex/ide.md)  | Amazon Bedrock · 可用 |
| [Codex SDK、`codex exec` 和可通过脚本运行的工作流](codex-sdk.md)  | Amazon Bedrock · 可用 |
| 模型与多模态功能 |
| [通过 Bedrock 使用受支持的 OpenAI 模型进行推理](amazon-bedrock.md)  | Amazon Bedrock · 可用 |
| [快速模式](agent-configuration/speed.md)  | Amazon Bedrock · 不可用 |
| [图像生成与编辑](image-generation.md)  | Amazon Bedrock · 不可用 |
| [语音听写](prompting.md)  | Amazon Bedrock · 不可用 |
| [通过 Codex 的 Runtime 提供商进行托管网页搜索](web-search.md)  | Amazon Bedrock · 不可用 |
| 本地功能 |
| [Codex Security 插件与本地扫描](security/plugin.md)  | Amazon Bedrock · 可用 |
| [使用 `/review` 进行本地代码审查](prompting.md)  | Amazon Bedrock · 可用 |
| [自动审查审批请求](sandboxing/auto-review.md)  | Amazon Bedrock · 可用 |
| [沙盒与权限控制](permissions.md)  | Amazon Bedrock · 可用 |
| [项目计划任务与独立计划任务](automations.md)  | Amazon Bedrock · 可用 |
| [工作树与内置 Git 工具](environments/git-worktrees.md)  | Amazon Bedrock · 可用 |
| [本地环境与可重复执行的操作](environments/local-environment.md)  | Amazon Bedrock · 可用 |
| [应用快照](appshots.md)  | Amazon Bedrock · 可用 |
| 浏览器与远程控制 |
| [内置浏览器的预览与评论功能](browser.md)  | Amazon Bedrock · 可用 |
| [浏览器中的计算机使用功能](browser.md)  | [Amazon Bedrock · 受限*](amazon-bedrock.md) |
| [配合 Chrome 使用 ChatGPT](chrome-extension.md)  | [Amazon Bedrock · 受限*](amazon-bedrock.md) |
| [计算机使用](computer-use.md)  | [Amazon Bedrock · 受限*](amazon-bedrock.md) |
| [SSH 远程连接](remote-connections.md)  | Amazon Bedrock · 可用 |
| [通过移动设备远程控制](remote-connections.md)  | Amazon Bedrock · 不可用 |
| 自定义与扩展 |
| [使用 `AGENTS.md` 自定义指令](agent-configuration/agents-md.md)  | Amazon Bedrock · 可用 |
| [技能](build-skills.md)  | Amazon Bedrock · 可用 |
| [插件](plugins.md)  | [Amazon Bedrock · 受限†](amazon-bedrock.md) |
| [插件共享](https://developers.openai.com/zh-Hans/plugins/build/plugins#share-a-local-plugin-with-your-workspace)  | Amazon Bedrock · 不可用 |
| [连接器](plugins.md)  | Amazon Bedrock · 不可用 |
| [MCP](extend/mcp.md)  | Amazon Bedrock · 可用 |
| [子智能体与自定义智能体](agent-configuration/subagents.md)  | Amazon Bedrock · 可用 |
| [记忆](customization/memories.md)  | [Amazon Bedrock · 受限*](amazon-bedrock.md) |
| [计算机历史记录](customization/computer-history.md)  | Amazon Bedrock · 不可用 |
| 云端与集成 |
| [Codex 云端聊天](cloud.md)  | Amazon Bedrock · 不可用 |
| [站点](sites.md)  | Amazon Bedrock · 不可用 |
| [GitHub 代码审查与自动 PR 审查](third-party/github.md)  | Amazon Bedrock · 不可用 |
| [Slack 云端集成](third-party/slack.md)  | Amazon Bedrock · 不可用 |
| [Linear 云端集成](third-party/linear.md)  | Amazon Bedrock · 不可用 |
| 管理、安全与分析 |
| [SAML SSO、MFA 与工作空间用户管理](enterprise/admin-setup.md)  | Amazon Bedrock · 不可用 |
| [通过 `requirements.toml` 管理配置](enterprise/managed-configuration.md)  | Amazon Bedrock · 可用 |
| [由云端管理的配置策略](enterprise/managed-configuration.md)  | Amazon Bedrock · 不可用 |
| [ChatGPT 工作空间的 RBAC 与自定义角色](enterprise/roles-and-workspace-permissions.md)  | Amazon Bedrock · 不可用 |
| [SCIM、EKM 与域名验证](enterprise/admin-setup.md#enterprise-grade-security-and-privacy)  | Amazon Bedrock · 不可用 |
| [企业数据保留与驻留控制](enterprise/admin-setup.md#enterprise-grade-security-and-privacy)  | Amazon Bedrock · 不可用 |
| [默认不使用 API 或业务数据训练模型](https://openai.com/business-data/)  | Amazon Bedrock · 可用 |
| [分析仪表板](enterprise/workspace-analytics.md)  | Amazon Bedrock · 不可用 |
| [分析 API](enterprise/analytics-api.md)  | Amazon Bedrock · 不可用 |
| [合规 API 与审计日志](enterprise/compliance-api.md)  | Amazon Bedrock · 不可用 |
| [用于已连接 GitHub 代码仓库的 Daybreak Defense Factory](security/setup.md)  | Amazon Bedrock · 不可用 |

* 此功能目前仅在特定区域可用。有关区域限制的详情，请查阅相应功能的文档。

† 您可以使用本地插件包，以及无需 ChatGPT 身份验证的 OpenAI 精选插件，其中包括 Codex Security。需要 ChatGPT 身份验证、连接器或云端托管共享功能的插件均不可用。

<a name="使用-mantle-进行托管网页搜索"></a>

<a name="section-49"></a>

### 使用 Mantle 进行托管网页搜索

在部分 AWS 区域，[Bedrock Runtime API](https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html)  支持通过美国和全球跨区域推理配置文件进行网页搜索。Codex 使用 Mantle 进行托管网页搜索。

请在 `~/.codex/config.toml` 中进行以下设置：

````
model_provider = "amazon-bedrock"
web_search = "cached"
````

<a name="故障排查"></a>

<a name="section-50"></a>

## 故障排查

如果配置失败，请检查以下各项：

- 模型 ID 是否与某个受支持模型的 ID 完全一致。 
- 模型提供商是否与端点匹配：Runtime 端点使用 `amazon-bedrock-runtime`，Mantle 端点使用 `amazon-bedrock`。 
- 指定的 AWS 区域是否提供该模型。 
- Bedrock API 密钥或 AWS 凭证是否有效且未过期。 
- AWS 身份是否有权访问所选 Bedrock 模型。 
- `AWS_BEARER_TOKEN_BEDROCK` 是否误设为已过期或不打算使用的密钥。 
- 如果使用桌面应用或 IDE 扩展程序，`~/.codex/.env` 中是否包含所需的环境变量。 

如果使用 AWS SDK 配置文件进行身份验证，请运行 `aws sts get-caller-identity --profile codex-bedrock`，确认所选配置文件对应的身份。请将 `codex-bedrock` 替换为您的配置文件名称；如果使用默认凭证链，请省略 `--profile`。此命令仅检查 AWS 身份，无法确认该身份是否有权调用 Bedrock 模型。请单独检查 `AWS_BEARER_TOKEN_BEDROCK`，以免误用 API 密钥而切换到另一种身份验证方式。

<a name="支持范围"></a>

<a name="section-51"></a>

## 支持范围

对于 ChatGPT 和 Codex 的客户端设置与配置、本地 CLI、桌面应用或 IDE 扩展程序的运行问题，以及本地产品使用体验，您可以联系 OpenAI 支持团队。

对于 AWS 凭证、IAM 权限、Bedrock 模型访问、配额、计费、区域可用性、Bedrock 请求失败、AWS 服务日志或 Bedrock 服务运行方面的问题，请联系客户方的 AWS 管理员或 AWS 支持团队。

---

[全书目录](../CATALOG.md) · [上一章 · 高级部署](enterprise/self-managed-overview.md) · [下一章 · Google Cloud Vertex AI](enterprise/connect-to-vertex-ai.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/amazon-bedrock)
