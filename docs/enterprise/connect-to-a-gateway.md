# 连接网关

[全书目录](../../CATALOG.md) · [上一章 · Google Cloud Vertex AI](connect-to-vertex-ai.md) · [下一章 · 网关兼容性](gateway-compatibility.md)

<details>
<summary>本章目录</summary>

- [检查现有配置](#section-1)
- [获取网关连接信息](#section-2)
- [配置模型提供方](#section-3)
- [配置模型目录](#section-4)
- [选择身份验证方式](#section-5)
- [通过网关使用 ChatGPT 登录](#section-10)
- [启动客户端](#section-14)
- [验证连接](#section-18)
- [排查连接问题](#section-19)
- [使用现有网关部署](#section-20)
- [相关文档](#section-21)

</details>

使用网关团队提供的模型提供方设置和身份验证方式，将 Codex 连接到您组织的模型网关。网关可以使用提供方的凭据向 Amazon Bedrock 等服务发送请求。如果网关将模型请求发送到 `https://chatgpt.com/backend-api/codex`，由 OpenAI 直接提供推理服务，请[通过网关使用 ChatGPT 登录](connect-to-a-gateway.md#sign-in-with-chatgpt-through-a-gateway)，以应用工作空间策略。

如需在整个组织中部署网关，请参阅[部署网关](roll-out-a-gateway.md)。有关 API 必须支持的行为，请参阅[网关兼容性](gateway-compatibility.md)。如需直接连接 Bedrock 而不经过网关，请参阅 [Amazon Bedrock](../amazon-bedrock.md)。

<a name="section-1"></a>

## 检查现有配置

安装管理员测试过的 Codex 客户端，并确保版本与测试时一致。如果您的组织统一管理设置，请打开该客户端，按照管理员提供的说明完成登录。您可以跳过下文中的提供方配置示例。

- 对于 CLI，请检查当前选用的配置方案并运行 `codex doctor`。启动 CLI 后，使用 `/status` 确认当前生效的模型和提供方。 
- 对于 macOS 应用，请检查 `~/.codex/config.toml` 或组织下发的托管配置。 
- 对于 Windows 应用，请检查 `%USERPROFILE%\.codex\config.toml` 或组织下发的系统配置。 

如果预期的网关提供方和模型已经生效，请先完成管理员要求的登录步骤，然后[验证连接](connect-to-a-gateway.md#verify-the-connection)。避免在受管理的计算机上再添加一份提供方配置。如果当前设置与管理员提供的说明不符，请先向管理员确认这些设置应由哪一层配置提供，再编辑本地文件。

<a name="section-2"></a>

## 获取网关连接信息

手动配置前，请确认网关使用哪种身份验证方式，以及由哪项服务处理推理请求。

如果您要自行配置 Codex，请向网关团队获取以下信息：

- 网关的 HTTPS 基础 URL，需包含 API 路径，例如 `https://gateway.example.com/v1`。 
- 要使用的模型名称和提供方 ID。 
- 身份验证方式：[网关原生 OAuth](connect-to-a-gateway.md#use-native-gateway-oauth)、限定权限范围的 API 密钥及其对应的环境变量，或已安装的凭据助手。 
- 对于 OAuth，需要授权 URL、令牌 URL、公共客户端 ID，以及所需的授权范围（如有）。如果网关使用 cookie 或自定义请求头，还需要相应的 cookie 名称或请求头名称。 
- 所需的模型目录 URL，或者模型目录文件及其在本地的绝对路径。 

<a name="section-3"></a>

## 配置模型提供方

 按客户端查看网关提供方配置步骤         

1. 运行 `/config`，打开会话 > 模型提供方。 

![CLI 提供方列表中高亮显示了 Company gateway，可按空格键将其设为默认提供方。](../images/5938029c45fc465fc0ac98f7.webp)

1. 如果列表中没有您的网关，请选择创建自定义提供方或网关。输入网关的名称和基础 URL。如果网关使用 API 密钥，请在 API 密钥变量中输入环境变量名称。选择保存。 

![CLI 网关表单包含名称、基础 URL 和 API 密钥变量字段。](../images/41dca5df146e738dab0333ff.webp)

1. 如果组织允许您更改默认提供方，请将光标移到您的网关上，然后按空格键。 
1. 使用 `/new` 开始聊天，并[验证连接](connect-to-a-gateway.md#verify-the-connection)。 

要编辑已保存的网关，请打开网关详情。如果有编辑配置选项，请选择该选项。

要在登录 CLI 时设置网关，请运行 `codex --enable gateway_setup_wizard`，然后选择使用其他方式登录 > 使用自定义提供方或网关。此可选登录流程默认关闭。启用后，只有在 CLI 尚未登录、使用内嵌的 App Server，且同时满足以下条件时，才会显示此流程：默认提供方为 OpenAI，允许使用 API 密钥登录，且托管设置和启动时的覆盖设置均未指定提供方。

打开设置，选择模型提供商。如果列表中已有您的网关，请打开该网关的菜单，并在有切换提供方选项时选择该选项。如果网关已经是当前提供方，请跳过切换步骤。然后开始新的聊天并[验证连接](connect-to-a-gateway.md#verify-the-connection)。

如果列表中没有您的网关，且您有权添加提供方，请按以下步骤操作。

1. 在模型提供商与网关页面，选择添加 > 网关或自定义提供方。 

![“模型提供商与网关”页面上的“添加”菜单已展开，底部是“网关或自定义提供方”选项。](../images/042f6af02ee3b66a10d15143.webp)

1. 输入网关的名称和管理员提供的基础 URL，确保 URL 包含 API 路径。 
1. 在身份验证下，选择管理员指定的方式。如果选择环境变量，请将变量名称（例如 `COMPANY_GATEWAY_API_KEY`）填入 API 密钥环境变量字段。 
1. 如果要在新聊天中使用该网关，且有设为当前提供方选项，请将其开启。选择保存。 

![已填写的网关表单使用示例基础 URL 和环境变量身份验证，并已开启“设为当前提供方”。](../images/0db6e33781d8f65fd0dd7bdf.webp)

1. 使用该网关开始新的聊天，并[验证连接](connect-to-a-gateway.md#verify-the-connection)。 

如需手动配置或设置其他身份验证选项，请打开 `config.toml`。在 macOS 或 Linux 上，文件路径为 `~/.codex/config.toml`，在 Windows 上则为 `%USERPROFILE%\.codex\config.toml`。

将以下示例合并到现有配置中，并将 URL 和模型名称替换为管理员提供的值。不要重复定义已有的键或表。本示例使用 `gpt-6-sol`。只有当管理员确认您使用的 Codex 版本能够识别该模型，且内置的模型元数据与网关匹配时，才可以省略自定义模型目录。

请将 `model`、`model_provider`、`model_catalog_json` 和 `web_search` 放在第一个 TOML 表之前。表头之后的键属于该表，Codex 不会将其作为顶层设置读取。

````
model = "gpt-6-sol"
model_provider = "enterprise-gateway"
web_search = "disabled"

[model_providers.enterprise-gateway]
name = "Organization Gateway"
base_url = "https://gateway.example.com/v1"
wire_api = "responses"
requires_openai_auth = false
````

然后添加网关团队提供的[身份验证设置](connect-to-a-gateway.md#choose-an-authentication-method)。

`enterprise-gateway` 是示例提供方 ID。请在 `model_provider`、对应的提供方表和身份验证表中使用同一个 ID。本示例在首次测试连接时禁用了网页搜索。管理员应先确认网关支持此功能，再将其启用。

<a name="section-4"></a>

## 配置模型目录

请与网关团队确认 Codex 通过哪种方式获取所选模型的能力信息和指令：

- 内置名称： 如果网关接受当前 Codex 版本内置的完整模型名称，并将请求路由到与该名称匹配的模型，请将 `model` 设为该名称。Codex 已内置该模型的元数据。 
- 目录端点： 如果网关提供与 Codex 兼容的元数据，请使用完整的目录 URL。该 URL 可以指向 `/v1/models` 端点，前提是该端点按 [Codex 目录响应格式](roll-out-a-gateway.md#implement-the-catalog-endpoint)返回数据。仅列出模型 ID 的响应无法满足自定义别名的要求。 
- 目录文件： 如果网关使用自定义别名，且管理员分发了目录文件，请参照[本地 models.json 示例](roll-out-a-gateway.md#start-with-a-local-modelsjson-file)进行配置。 

如果管理员提供了模型目录 URL，请将其添加到已有的 `[model_providers.enterprise-gateway]` 表中：

````
model_catalog_url = "https://gateway.example.com/codex/models.json"
````

如果您通过 `Authorization` 发送网关令牌，或使用网关凭据导出命令，目录 URL 的协议、主机和端口必须与 `base_url` 一致。如果使用网关原生 OAuth，请先登录网关，以便 Codex 使用您的网关会话获取目录。

移除所有已生效的 `model_catalog_json` 设置，因为它们的优先级高于目录 URL。管理员可在[设置远程模型目录](roll-out-a-gateway.md#serve-a-remote-catalog)中查看端点要求。

如果管理员提供的是本地模型目录文件，请先保存文件，再将 `model_catalog_json` 添加到第一个 TOML 表之前，并将其值设为文件的绝对路径。自定义模型别名必须有相匹配的目录元数据。例如：

````
model_catalog_json = "/etc/codex/gateway-models.json"
````

请使用管理员配套提供的模型名称和目录。只有确认文件位于指定位置后，才可添加目录路径。

<a name="section-5"></a>

## 选择身份验证方式

如需通过浏览器或设备代码登录，请使用网关原生 OAuth。如需使用限定权限范围的凭据，请使用 API 密钥。如果组织提供了获取凭据的命令，请使用凭据助手。

 网关身份验证方式         

<a name="section-6"></a>

### 使用网关原生 OAuth

网关 OAuth 独立于 ChatGPT 登录。如果网关接受由您组织的身份提供方（例如 Microsoft Entra ID）签发的访问令牌，即可使用此方式。Codex 负责处理浏览器登录并加密存储凭据。如果授权服务器签发了刷新令牌，Codex 还会负责刷新访问令牌。

如果只使用网关身份验证，Codex CLI 0.166.0 及更高版本默认通过 `Authorization: Bearer <gateway access token>` 发送访问令牌。请移除此提供方的 `Authorization` 条目，无论该条目位于 `http_headers` 还是 `env_http_headers` 中。

网关团队必须注册一个支持 PKCE 授权码流程的公共 OAuth 客户端。将以下表添加到 `config.toml` 的提供方配置中，并将 URL 和客户端 ID 替换为网关团队提供的值：

````
[model_providers.enterprise-gateway.gateway_oauth]
authorization_url = "https://login.example.com/oauth/authorize"
token_url = "https://login.example.com/oauth/token"
client_id = "YOUR_PUBLIC_CLIENT_ID"
# redirect_port = 43127
# device_authorization_url = "https://login.example.com/oauth/device"
````

在此表中添加 `scopes`，并按需添加 `resource`，使用身份提供方和网关要求的值。如果身份提供方要求特定的授权范围才能签发刷新令牌，请请求相应的授权范围。Codex 默认使用可用的回环端口。如果身份提供方要求固定的重定向 URI，请设置 `redirect_port`。对于本示例，请注册 `http://127.0.0.1:43127/callback`。

如果网关要求通过 cookie 或自定义请求头接收令牌，请在 OAuth 表中设置可选字段 `delivery`。根据网关验证令牌的方式，选择以下一种配置：

````
delivery = { kind = "cookie", name = "auth-openid" }
````

````
delivery = { kind = "header", name = "X-Gateway-Token", scheme = "Bearer" }
````

如果您还使用 ChatGPT 登录，请[配置向网关发送凭据的方式](connect-to-a-gateway.md#configure-how-credentials-are-sent-to-the-gateway)。

如果网关仅接受静态 API 密钥，必须先让网关支持 OAuth 令牌及其传递方式，才能使用此流程。网关仍自行管理上游凭据，例如用于访问 Bedrock 的 AWS 凭据。

如果 OAuth 是您唯一的凭据来源，请保留 `requires_openai_auth = false`，并移除之前用于配置网关凭据的 `env_key`、`experimental_bearer_token` 或 `auth` 设置。

重新启动桌面应用，按照网关登录提示打开浏览器。如果您使用 CLI，请启动 `codex` 并按提示登录。完成组织要求的登录和 MFA 后，返回 Codex。如果授权已过期或 Codex 无法刷新授权，请在收到提示时重新登录。

如果通过 SSH 连接或使用没有浏览器的终端，请将 `device_authorization_url` 设为身份提供方给出的设备授权端点。需要登录时，交互式 CLI 会显示验证 URL 和一次性代码。在浏览器中打开该 URL 并输入代码即可。此流程无需端口转发。

如果身份提供方仅支持浏览器登录，且您通过 SSH 运行 CLI，请设置 `redirect_port = 43127`，并注册相应的重定向 URI。启动 Codex 之前，请在浏览器所在的计算机上运行以下命令，转发该端口：

````
ssh -L 43127:127.0.0.1:43127 user@remote
````

在该 SSH 会话中启动 `codex`，并在本地浏览器中打开网关登录 URL。在容器中使用浏览器登录流程时，也需要确保浏览器可以访问回调地址。如果浏览器无法访问该地址，请使用设备授权、API 密钥或凭据助手。

<a name="section-7"></a>

### 使用 API 密钥

如果网关要求通过 `Authorization` 请求头传递 API 密钥，请使用此设置。

在已有的 `[model_providers.enterprise-gateway]` 表中添加以下设置：

````
env_key = "CODEX_GATEWAY_API_KEY"
````

通过组织的机密分发机制，在启动 Codex 的进程环境中设置 `CODEX_GATEWAY_API_KEY`，将其值设为网关凭据。不要将凭据写入 TOML 文件或代码仓库。从桌面启动的应用可能无法读取在终端中设置的变量。

<a name="section-8"></a>

### 使用自定义身份验证请求头

如果网关要求通过 `X-API-Key` 等请求头传递密钥，而不是使用 Bearer 令牌，请将提供方表中的 `env_key` 替换为以下设置：

````
env_http_headers = { "X-API-Key" = "CODEX_GATEWAY_API_KEY" }
````

请求头名称必须与管理员提供的名称完全一致。Codex 会从指定的环境变量中读取值，请勿将凭据写入配置文件。请参阅[配置参考](../config-file/config-reference.md)，了解 `model_providers.<id>.env_http_headers` 的用法。

使用 ChatGPT 登录时，请通过自定义请求头传递网关密钥，以便 Codex 在 `Authorization` 中发送用户的 ChatGPT 凭据。

如果自定义请求头是您唯一的身份验证方式，请使用 `model_catalog_json`。在这种情况下，Codex 不会执行远程目录发现。

<a name="section-9"></a>

### 使用组织提供的凭据助手

如果凭据助手为提供方提供主要身份验证凭据，请使用管理员安装的助手及其配置，不要设置 `env_key`。不要同时配置这两种方式。您的计算机上必须已安装该助手，Codex 不会代为安装。例如，请在不设置 `env_key` 的情况下添加以下表，并使用管理员提供的凭据获取程序路径和参数：

````
[model_providers.enterprise-gateway.auth]
command = "/usr/local/bin/fetch-codex-gateway-token"
args = ["print-token"]
timeout_ms = 30000
refresh_interval_ms = 300000
````

[自定义提供方身份验证参考](../config-file/config-advanced.md#custom-model-providers)说明了命令、参数、超时时间、刷新间隔及令牌输出要求。如果助手无法再获取令牌，请向管理员询问如何重新登录。

如果您使用 ChatGPT 登录，同时通过助手获取网关令牌，请省略提供方的 `auth` 表，并设置 `requires_openai_auth = true`。配置网关凭据导出命令，并指定网关接受的请求头或 cookie：

````
[model_providers.enterprise-gateway.gateway_oauth]
delivery = { kind = "cookie", name = "gateway_session" }

[model_providers.enterprise-gateway.gateway_oauth.credential_export]
command = "/usr/local/bin/fetch-codex-gateway-token"
args = ["print-token"]
````

该命令必须向标准输出写入一个访问令牌。首次需要令牌时，Codex 会运行该命令，并将令牌缓存在内存中。如果网关返回 HTTP 401 拒绝推理请求，Codex 会再次运行该命令，然后重试一次请求。使用 `credential_export` 时，请省略 OAuth 客户端 ID 和端点设置。

您也可以在启动 Codex 之前运行助手，并通过[自定义网关请求头](connect-to-a-gateway.md#use-a-custom-authentication-header)传递令牌。令牌过期后，请更新令牌并重新启动 Codex。

助手可执行文件和模型目录文件都应使用解析后的绝对路径。

<a name="section-10"></a>

## 通过网关使用 ChatGPT 登录

使用 ChatGPT 登录后，工作空间的管控设置会生效，开发者可以使用其工作空间提供的功能，例如第一方插件。[比较可用功能](../pricing.md#feature-availability)。

只有由 OpenAI 直接提供推理服务时，才支持 ChatGPT 登录。 网关必须将模型请求发送到 `https://chatgpt.com/backend-api/codex`，并[转发开发者的 ChatGPT 凭据](connect-to-a-gateway.md#handle-credentials-at-the-gateway)。

使用第三方提供方或 OpenAI 项目 API 密钥时，不支持 ChatGPT 登录。在这些情况下，请将网关配置为使用提供方的 API 凭据。

<a name="section-11"></a>

### 配置向网关发送凭据的方式

如果您使用 ChatGPT 登录，同时使用[网关原生 OAuth](connect-to-a-gateway.md#use-native-gateway-oauth) 或[网关凭据导出命令](connect-to-a-gateway.md#use-an-organization-credential-helper)，Codex 会在每次发送模型请求时，将您的网关访问令牌和 ChatGPT 访问令牌一并发送给网关。

要继续通过 `Authorization` 发送网关令牌，请使用 `openai_delivery`，通过单独的请求头发送 ChatGPT 令牌。

如果您手动配置 Codex，请在登录前更新已有的 `[model_providers.enterprise-gateway]` 表：

1. 设置 `requires_openai_auth = true`，并确保 `base_url` 仍指向您的网关。移除已有的 `env_key`、`experimental_bearer_token` 以及提供方的 `auth` 设置，以便 Codex 使用您的 ChatGPT 凭据进行主要身份验证。 
1. 使用 `openai_delivery` 或 `delivery` 其中一项，在 `[model_providers.enterprise-gateway.gateway_oauth]` 表中指定通过 `Authorization` 发送哪个令牌。如果您已使用 `delivery` 配置了 cookie 或自定义请求头，切换时请将该行替换为 `openai_delivery` 设置。 

通过 `Authorization` 发送网关令牌（Codex CLI 0.178.0 或更高版本）

````
# Authorization: Bearer <gateway token>
# X-Inference-Authorization: Bearer <ChatGPT token>
openai_delivery = { kind = "header", name = "X-Inference-Authorization" }
````

请选择网关接受的请求头。以 `X-OpenAI-`、`X-Codex-` 或 `Sec-WebSocket-` 开头的名称均为 Codex 保留名称。

改用自定义请求头或 cookie 发送网关令牌

````
# Authorization: Bearer <ChatGPT token>
# X-Gateway-Token: Bearer <gateway token>
delivery = { kind = "header", name = "X-Gateway-Token" }

# To send the gateway token in a cookie, replace the line above.
# delivery = { kind = "cookie", name = "auth-openid" }
````

如果使用静态网关 API 密钥，请使用[自定义身份验证请求头](connect-to-a-gateway.md#use-a-custom-authentication-header)。请将 `Authorization` 请求头专用于传递 ChatGPT 凭据。

登录管理员指定的 ChatGPT 工作空间。如果系统提示您登录网关，请先完成网关登录，然后[验证连接](connect-to-a-gateway.md#verify-the-connection)。

管理员可以[分发托管的提供方设置](roll-out-a-gateway.md#distribute-the-configuration)，并[验证凭据是否正确转发](roll-out-a-gateway.md#test-codex-through-the-gateway)。

<a name="section-12"></a>

### 在网关上处理凭据

使用上面的 `openai_delivery` 示例配置时，网关会收到 Codex 发送的以下请求头。

````
Authorization: Bearer <gateway token>
X-Inference-Authorization: Bearer <ChatGPT token>
ChatGPT-Account-ID: <workspace ID, when available>
````

先验证网关令牌，将 `Authorization` 的值替换为 `X-Inference-Authorization` 的完整值，然后移除 `X-Inference-Authorization`。网关会将以下请求头转发给 OpenAI。

````
Authorization: Bearer <ChatGPT token>
ChatGPT-Account-ID: <workspace ID, when available>
````

如果改用 `delivery`，Codex 会通过 `Authorization` 发送 ChatGPT 令牌。例如，网关可能会通过 cookie 收到自己的令牌。

````
POST /backend-api/codex/responses
Authorization: Bearer <ChatGPT token>
ChatGPT-Account-ID: <workspace ID, when available>
Cookie: auth-openid=<gateway token>
````

如果通过 cookie 或自定义请求头收到了网关令牌，请验证该令牌，然后移除相应的 cookie 或请求头。保持 `Authorization` 不变。

对日志中的凭据和敏感请求数据进行脱敏。

将 `/models` 和 `/responses` 请求代理到 `https://chatgpt.com/backend-api/codex`。原样转发 `Authorization` 请求头中的用户 ChatGPT 凭据，以及请求中已有的 `ChatGPT-Account-ID` 请求头。这样，OpenAI 就能将用量计入该用户，并应用该用户的推理设置。

下图展示了网关如何处理这两份凭据。

网关密钥如何与 ChatGPT 登录配合使用

![通过启动助手复用获取凭据的命令。同一个网关密钥改由 X-Gateway-Key 传递，原先传递该密钥的 Authorization 请求头现在携带 ChatGPT 登录凭据。](../images/8e1a9b83cfecbfb115a4f22a.webp) ![通过启动助手复用获取凭据的命令。同一个网关密钥改由 X-Gateway-Key 传递，原先传递该密钥的 Authorization 请求头现在携带 ChatGPT 登录凭据。](../images/d35b0efd3b63579ae3dc31bf.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

![网关验证并移除 X-Gateway-Key，然后将携带 ChatGPT 凭据的 Authorization 请求头和请求中已有的账户 ID 原样转发到 Codex 后端。](../images/33c4baaa52b2877cfa99f927.webp) ![网关验证并移除 X-Gateway-Key，然后将携带 ChatGPT 凭据的 Authorization 请求头和请求中已有的账户 ID 原样转发到 Codex 后端。](../images/24e70f0b35e5e6429f9fedcc.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

网关 OAuth 如何与 ChatGPT 登录配合使用

![在使用 ChatGPT 登录的同时，将网关的身份验证方式从 API 密钥改为网关原生 OAuth。](../images/da5cf17f6354ecf75f2f3f78.webp) ![在使用 ChatGPT 登录的同时，将网关的身份验证方式从 API 密钥改为网关原生 OAuth。](../images/6384ca14cfd02d1cc0906425.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

![网关验证并移除自身的 OAuth cookie，然后将 ChatGPT 凭据转发到 Codex 后端。](../images/24bb6a95904ba243ecb3a384.webp) ![网关验证并移除自身的 OAuth cookie，然后将 ChatGPT 凭据转发到 Codex 后端。](../images/1dc170fbbf6888124032d4dd.webp)  

Scroll or swipe to explore. Select Fit image to see the whole screenshot.

<a name="section-13"></a>

### 添加路由请求头（可选）

请使用管理员提供的路由设置。网关运维人员可以[分发这些设置](roll-out-a-gateway.md#distribute-the-configuration)，并在网关日志中查看实际选用的路由。

只有发往模型提供方的请求才使用这条网关路由。[语音会话](../features/voice.md)使用单独的路由。工作空间登录、MCP 服务器和插件也可能使用其他网络路径。

<a name="section-14"></a>

## 启动客户端

如果使用 ChatGPT 登录，请启动客户端并登录提供托管配置的工作空间。如果还使用网关原生 OAuth，请在收到提示时完成组织的网关登录流程。然后[验证连接](connect-to-a-gateway.md#verify-the-connection)。

如果您手动编辑了 `config.toml`，请按照对应客户端的说明操作。

<a name="section-15"></a>

### 配置 CLI

在 macOS 或 Linux 上，CLI 默认读取 `~/.codex/config.toml`。保存提供方设置后，运行 `codex`。在 WSL 中，请使用 Linux 配置和路径，除非 `CODEX_HOME` 指向其他位置。

<a name="section-16"></a>

### 配置 macOS 应用

macOS 应用读取同一个 `~/.codex/config.toml` 文件。保存提供方设置后，请重新启动应用。如果使用环境变量传递凭据，请确保应用进程能够读取该变量。

<a name="section-17"></a>

### 配置 Windows 应用

将提供方设置写入 `%USERPROFILE%\.codex\config.toml`，然后重新启动应用。如果通过命令进行身份验证，请使用管理员安装的凭据获取程序。例如，将 Unix 身份验证表替换为：

````
[model_providers.enterprise-gateway.auth]
command = 'C:\Program Files\OpenAI\Codex\fetch-codex-gateway-token.exe'
args = ["print-token"]
timeout_ms = 30000
refresh_interval_ms = 300000
````

在 Windows 的 TOML 配置中，使用单引号括起的字面字符串会保留反斜杠。也请将 Unix 模型目录路径替换为管理员提供的实际路径，例如 `'C:\ProgramData\OpenAI\Codex\models.json'`。

请单独配置 MCP 服务器和插件。模型网关凭据不授予访问工具或已连接系统的权限。

<a name="section-18"></a>

## 验证连接

请使用管理员提供的提供方 ID 和模型别名。提供方 ID 标识已配置的连接，模型别名标识通过该连接访问的模型。如果部署中使用 ChatGPT 登录，请确认已成功登录工作空间并通过网关身份验证。

在 CLI 中，使用 `/status` 查看当前生效的模型和提供方。在桌面应用中，请检查选用的模型和配置。

在新任务中发送以下提示词：

````
请只回复以下内容：gateway-ok
````

预期回复为 `gateway-ok`。仅凭回复无法确定处理请求的路由。请让管理员确认网关已记录您的用户身份、模型别名和预期的上游路由。不要通过询问模型自身的名称来判断其身份。

<a name="section-19"></a>

## 排查连接问题

| 问题 | 检查方法 |
| --- | --- |
| 预期的提供方未生效。 | 检查当前选用的配置方案和配置优先级。确认顶层键没有被放入提供方表中。 |
| OAuth 登录或令牌传递失败。 | 检查公共客户端注册信息、重定向 URI、授权范围，以及配置的 cookie 或请求头。确认网关接受已签发的访问令牌。 |
| 使用 API 密钥或凭据助手进行身份验证时失败。 | 检查客户端进程能否读取存储凭据的环境变量，或已安装的助手能否获取有效令牌。请管理员确认失败的是网关身份验证还是上游身份验证。 |
| 找不到模型。 | 核实管理员提供的模型名称，并请管理员检查该模型的路由。 |
| 模型使用的功能与预期不符。 | 请管理员检查目录元数据是否与别名指向的模型匹配。 |
| 流式响应停滞或后续对话失败。 | 请网关负责人检查代理缓冲设置、标志响应结束的 `response.completed` 事件，以及[网关兼容性](gateway-compatibility.md)。 |
| 模型目录或凭据助手的路径无效。 | 确认在运行 Codex 的环境中，配置的绝对路径下确实存在相应文件。 |

请求帮助时，请说明客户端版本、操作系统、预期使用的提供方和模型别名、身份验证方式，以及具体在哪一步失败。请附上错误消息和请求时间，以便网关负责人查找该请求。发送前请移除令牌、cookie、授权请求头和敏感提示词。不要发送凭据文件或含有机密信息的配置转储。

<a name="section-20"></a>

## 使用现有网关部署

请向网关团队获取 Codex 的提供方设置和已获批准的模型别名。如果团队还需要启用 Codex 路由，请将[管理员迁移检查清单](roll-out-a-gateway.md#reuse-an-existing-gateway-deployment)发给他们。

<a name="section-21"></a>

## 相关文档

- [Codex CLI](../codex/cli.md) 
- [MCP 服务器](../extend/mcp.md) 
- [插件](../plugins.md)

---

[全书目录](../../CATALOG.md) · [上一章 · Google Cloud Vertex AI](connect-to-vertex-ai.md) · [下一章 · 网关兼容性](gateway-compatibility.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/connect-to-a-gateway)
