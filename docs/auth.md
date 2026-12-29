# 登录与身份验证

[全书目录](../CATALOG.md) · [上一章 · 开始使用 ChatGPT](get-started-with-chatgpt.md) · [下一章 · 从其他助手迁移](import.md)

<details>
<summary>本章目录</summary>

- [OpenAI 身份验证](#section-1)
- [保护您的 Codex 云端账号](#section-10)
- [登录缓存](#section-11)
- [凭据存储](#section-12)
- [强制使用指定的登录方式或工作空间](#section-13)
- [登录诊断](#section-14)
- [自定义 CA 证书包](#section-15)
- [在无头设备上登录](#section-16)
- [其他模型提供商](#section-20)

</details>

无论您是否使用 ChatGPT 登录，都可以将本地客户端连接到组织的网关。具体步骤请参阅[连接到网关](enterprise/connect-to-a-gateway.md)。
直接访问 Bedrock 时，请使用 [Amazon Bedrock 身份验证选项](amazon-bedrock.md#authentication-options)。

<a name="section-1"></a>

## OpenAI 身份验证

<a id="sign-in-with-chatgpt"></a>

**app,cli,ide**

使用 OpenAI 模型时，Codex 支持两种用户登录方式：

- 使用 ChatGPT 登录，按订阅方案访问
- 使用 API 密钥登录，按用量付费

在本地工作时，ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序都支持这两种登录方式。使用 Codex 云端必须通过 ChatGPT 登录。

您的登录方式还决定了适用的管理控制措施和数据处理策略。

- 使用 ChatGPT 登录时，您在 Codex 中的活动受 ChatGPT 工作空间权限、基于角色的访问控制 (RBAC) 以及 ChatGPT Enterprise 数据保留和数据驻留设置的约束。
- 使用 API 密钥时，适用的是您所在 API 组织的数据保留和数据共享设置。

在受管理的工作空间中，身份验证只是访问控制的一环。工作空间成员资格和账号预配决定谁可以登录，席位和工作空间角色决定成员可以使用哪些产品界面和功能。在 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序中进行本地工作时，权限配置文件会限制智能体在设备上可以执行的操作。规划这些控制措施时，请参阅[群组和账号预配](enterprise/groups-and-provisioning.md)以及[角色和工作空间权限](enterprise/roles-and-workspace-permissions.md)。

<a name="section-2"></a>

### 使用 ChatGPT 登录

要在桌面端、移动端和网页端通过工作云端访问本地计算机，请按以下步骤操作：

1. 使用 ChatGPT 登录符合条件的工作空间。

1. 请工作空间所有者先启用工作云端，再在工作云端设置中开启**允许访问本地计算机**。无需先启用**在 ChatGPT 桌面应用中本地使用 Codex**。

API 密钥和 Codex 访问令牌无法启用工作云端的本地计算机访问功能。有关使用条件，请参阅[角色和工作空间权限](enterprise/roles-and-workspace-permissions.md)和[工作模式管理员常见问题](enterprise/work-admin-faq.md)。有关设置步骤，请参阅[为工作云端和 dot 设置本地计算机访问](enterprise/cloud-local-access.md)。

从 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序使用 ChatGPT 登录时，系统会打开浏览器窗口。登录后，浏览器会将您的凭据传回 Codex。

**web**

<a name="section-3"></a>

### ChatGPT 网页版

打开 [ChatGPT](https://chatgpt.com)，登录并选择您要使用的工作空间。ChatGPT 网页版会在您的浏览器中保持登录会话。

**app**

<a name="section-4"></a>

#### ChatGPT 桌面应用

在未登录界面选择**继续登录**，然后在浏览器中完成登录。

**cli**

<a name="section-5"></a>

#### Codex CLI

运行 `codex login`，然后在浏览器中完成登录。没有有效会话时，默认使用这种身份验证方式。

**ide**

<a name="section-6"></a>

#### IDE 扩展程序

在未登录界面选择**使用 ChatGPT 登录**，然后在浏览器中完成登录。

<a id="sign-in-with-an-api-key"></a>

**app,cli,ide**

<a name="section-7"></a>

### 使用 API 密钥登录

您也可以使用 API 密钥登录 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序。您可以从 [OpenAI 控制台](https://platform.openai.com/api-keys)获取 API 密钥。

**app**

#### ChatGPT 桌面应用

在未登录界面选择**使用其他方式登录**，输入密钥，然后选择**继续**。

**cli**

#### Codex CLI

通过管道将密钥传给 `codex login` 的标准输入：

```shell
printenv OPENAI_API_KEY | codex login --with-api-key
```

**ide**

#### IDE 扩展程序

在未登录界面选择**使用 API 密钥**，输入密钥，然后选择**确定**。

**app,cli,ide**

OpenAI 会按标准 API 费率，将使用 API 密钥产生的费用计入您的 OpenAI Platform 账号。请参阅 [API 定价页面](https://openai.com/api/pricing/)。

API 密钥身份验证支持本地 Codex 工作流，但某些依赖 ChatGPT 工作空间访问权限或云服务的功能会受到限制或无法使用。要比较各方案支持的功能，请参阅[功能可用性](pricing.md#feature-availability)。

在 Codex CLI 或 ChatGPT 桌面应用中使用 Codex 时，您可以使用 API 密钥登录并访问支持这种登录方式的 OpenAI 精选插件。部分插件的连接流程需要使用此登录方式不支持的 OAuth 功能，因此无法使用。请参阅[使用插件](plugins.md#api-key-availability)。

使用 API 密钥登录时，Codex 按标准 API 费率计费，不会消耗 ChatGPT 方案自带的额度。

对于以程序方式运行的 Codex CLI 工作流（例如 CI/CD 作业），请使用 API 密钥进行身份验证。请勿在不受信任的环境或公共环境中开放 Codex 执行权限。

<a name="section-8"></a>

### 检查身份验证状态或退出登录

**web**

打开个人资料菜单，确认当前使用的账号和工作空间。要结束当前浏览器中的 ChatGPT 网页版会话，请选择**退出登录**。

**app**

打开个人资料菜单，查看当前使用的账号或 API 密钥的状态。选择**退出登录**即可清除当前凭据。

**cli**

运行 `codex login status` 可查看当前使用的身份验证方式。如果使用的是已保存的凭据，请运行 `codex logout` 清除当前凭据。如果进程选择使用工作负载身份，Codex 会拒绝执行 `codex login` 和 `codex logout`，因为此时身份验证由进程环境控制。

**ide**

打开个人资料菜单，查看当前使用的账号或 API 密钥的状态。选择**退出登录**即可清除当前凭据。

**app,cli,ide**

<a name="section-9"></a>

### 使用 Codex 访问令牌实现企业自动化

在 ChatGPT Enterprise 工作空间中，管理员可以授予访问令牌权限。获得权限的成员可以创建 Codex 访问令牌，用于受信任的非交互式 Codex 本地工作流。如果自动化流程需要在不通过浏览器登录的情况下访问 ChatGPT 工作空间、使用由 ChatGPT 管理的 Codex 权益或应用企业工作空间的控制措施，请使用访问令牌。

访问令牌适用于受信任的脚本、调度程序和私有 CI 运行器。对于常规 OpenAI API 调用，请继续使用 Platform API 密钥。

有关设置步骤、权限以及如何轮换和撤销令牌，请参阅[访问令牌](enterprise/access-tokens.md)。

**cli**

如果您的环境已提供 Codex 访问令牌，请通过管道将其传给 CLI：

```shell
printenv CODEX_ACCESS_TOKEN | codex login --with-access-token
```

**app,cli,ide**

<a name="section-10"></a>

## 保护您的 Codex 云端账号

Codex 云端会直接与您的代码库交互，因此比许多其他 ChatGPT 功能需要更严格的安全措施。请启用多因素身份验证（MFA）。

如果您使用第三方账号（Google、Microsoft 或 Apple）登录，无需在 ChatGPT 账号上启用 MFA，但可以在相应的第三方账号上设置 MFA。

设置说明请参阅：

- [Google](https://support.google.com/accounts/answer/185839)
- [Microsoft](https://support.microsoft.com/en-us/topic/what-is-multifactor-authentication-e5e39437-121c-be60-d123-eda06bddf661)
- [Apple](https://support.apple.com/en-us/102660)

如果您通过单点登录（SSO）访问 ChatGPT，您组织的 SSO 管理员应要求所有用户使用 MFA。

如果您使用电子邮箱和密码登录，则必须先为账号设置 MFA，才能访问 Codex 云端。

如果您的账号支持多种登录方式，其中一种是使用电子邮箱和密码登录，那么即使您使用其他方式登录，也必须先设置 MFA，才能访问 Codex。

<a id="login-caching"></a>

**app,cli,ide**

<a name="section-11"></a>

## 登录缓存

无论您使用 ChatGPT 还是 API 密钥登录 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序，Codex 都会缓存您的登录信息，供后续使用。CLI 和扩展程序共用同一份登录缓存。如果您从其中一个退出登录，下次启动 CLI 或扩展程序时都需要重新登录。

Codex 会将登录信息缓存在本地明文文件 `~/.codex/auth.json` 中，或保存在操作系统的凭据存储中。

对于使用 ChatGPT 登录的会话，Codex 会在使用期间自动刷新即将过期的令牌，因此活跃会话通常可以继续使用，无需再次通过浏览器登录。

<a id="credential-storage"></a>
<a id="enforce-a-login-method-or-workspace"></a>

**app,cli,ide**

<a name="section-12"></a>

## 凭据存储

使用 `cli_auth_credentials_store` 可以指定 Codex CLI 缓存凭据的位置：

```toml
# file | keyring | auto | ephemeral
cli_auth_credentials_store = "keyring"
```

- `file` 将凭据保存在 `auth.json` 文件中，该文件位于 `CODEX_HOME` 目录（默认为 `~/.codex`）下。
- `keyring` 将凭据保存在操作系统的凭据存储中。如果凭据存储不可用，操作会失败。
- `auto` 优先使用操作系统的凭据存储，如果不可用，则改用 `auth.json`。
- `ephemeral` 仅在当前进程的内存中保存凭据。

请参阅[配置参考](config-file/config-reference.md)，了解完整的 `config.toml` 模式。

管理员可以对 `cli_auth_credentials_store` 和 `chatgpt_base_url` 设置[本地身份验证要求](enterprise/managed-configuration.md#manage-authentication-locally)并强制执行。用户无法通过 `config.toml` 或 CLI 覆盖选项更改这些要求。

如果您使用文件存储凭据，请像保护密码一样保护 `~/.codex/auth.json`，因为其中包含访问令牌。请勿将该文件提交到代码仓库、将其内容粘贴到工单中，或在聊天中分享。

<a name="section-13"></a>

## 强制使用指定的登录方式或工作空间

在受管理的环境中，管理员可以限制用户进行身份验证的方式：

```toml
# Only allow ChatGPT login or only allow API key login.
forced_login_method = "chatgpt" # or "api"

# When using ChatGPT login, restrict users to a specific workspace.
forced_chatgpt_workspace_id = "00000000-0000-0000-0000-000000000000"
```

如果当前凭据不符合配置的限制，Codex 会注销用户会话并退出。

您也可以通过旧版托管配置提供这些设置。有关管理员强制执行的登录限制，请参阅[在本地管理身份验证](enterprise/managed-configuration.md#manage-authentication-locally)。

**cli**

<a name="section-14"></a>

## 登录诊断

直接运行 `codex login` 时，Codex 会在您配置的日志目录中写入专用日志文件 `codex-login.log`。排查浏览器登录或设备代码登录失败的问题时，或在支持团队要求提供登录日志时，请使用该文件。

<a name="section-15"></a>

## 自定义 CA 证书包

如果您的网络使用企业 TLS 代理或私有根 CA，请在登录前将 `CODEX_CA_CERTIFICATE` 设置为 PEM 证书包的路径。如果未设置 `CODEX_CA_CERTIFICATE`，Codex 会改用 `SSL_CERT_FILE`。登录、常规 HTTPS 请求和安全 WebSocket 连接都使用同一套自定义 CA 设置。

```shell
export CODEX_CA_CERTIFICATE=/path/to/corporate-root-ca.pem
codex login
```

<a name="section-16"></a>

## 在无头设备上登录

使用 Codex CLI 登录 ChatGPT 时，以下情况可能会导致浏览器登录界面无法正常工作：

- 您在远程环境或无头环境中运行 CLI。
- 您的本地网络配置阻止了 localhost 回调。登录后，Codex 需要通过该回调将 OAuth 令牌传回 CLI。

遇到这些情况时，请优先使用设备代码身份验证（测试版）。在交互式登录界面中选择**使用设备代码登录**，或直接运行 `codex login --device-auth`。如果设备代码身份验证在您的环境中无法正常工作，请使用下文介绍的备选方式之一。

<a name="section-17"></a>

### 首选方式：设备代码身份验证（测试版）

1. 如果您使用个人账号，请在 ChatGPT 安全设置中启用设备代码登录。如果您是工作空间管理员，请在 ChatGPT 工作空间权限设置中启用此功能。
2. 在运行 Codex 的终端中，任选以下一种方式：
   - 在交互式登录界面中选择**使用设备代码登录**。
   - 运行 `codex login --device-auth`。
3. 在浏览器中打开链接，登录后输入一次性代码。

如果您的环境不支持设备代码登录，请使用以下备选方式之一。

<a name="section-18"></a>

### 备选方式：在本地完成身份验证并复制登录缓存

如果您能在配有浏览器的计算机上完成登录，就可以将缓存的凭据复制到无头设备上。

1. 在可以通过浏览器登录的计算机上运行 `codex login`。
2. 确认登录缓存文件 `~/.codex/auth.json` 已存在。
3. 将 `~/.codex/auth.json` 复制到无头设备上的 `~/.codex/auth.json`。

请像保护密码一样保护 `~/.codex/auth.json`，因为其中包含访问令牌。请勿将该文件提交到代码仓库、将其内容粘贴到工单中，或在聊天中分享。

如果您的操作系统将凭据保存在凭据存储中，而非 `~/.codex/auth.json` 中，此方法可能不适用。有关如何配置基于文件的存储，请参阅[凭据存储](auth.md#credential-storage)。

通过 SSH 将文件复制到远程计算机：

```shell
ssh user@remote 'mkdir -p ~/.codex'
scp ~/.codex/auth.json user@remote:~/.codex/auth.json
```

您也可以使用以下单行命令，无需调用 `scp`：

```shell
ssh user@remote 'mkdir -p ~/.codex && cat > ~/.codex/auth.json' < ~/.codex/auth.json
```

将文件复制到 Docker 容器中：

```shell
# Replace MY_CONTAINER with the name or ID of your container.
CONTAINER_HOME=$(docker exec MY_CONTAINER printenv HOME)
docker exec MY_CONTAINER mkdir -p "$CONTAINER_HOME/.codex"
docker cp ~/.codex/auth.json MY_CONTAINER:"$CONTAINER_HOME/.codex/auth.json"
```

要在受信任的 CI/CD 运行器上使用这一方法，请参阅[在 CI/CD 中维持 Codex 账号的登录状态（进阶）](https://learn.chatgpt.com/zh-Hans/docs/auth/ci-cd-auth)。该指南介绍了如何让 Codex 在正常运行期间刷新 `auth.json`，并保存更新后的文件供下一个作业使用。对于自动化流程，仍建议默认使用 API 密钥。

<a name="section-19"></a>

### 备选方式：通过 SSH 转发 localhost 回调

如果可以在本地计算机和远程主机之间转发端口，您就可以通过 SSH 隧道连接 Codex 的本地回调服务器（默认地址为 `localhost:1455`），使用标准的浏览器登录流程。

1. 在本地计算机上启动端口转发：

```shell
ssh -L 1455:localhost:1455 user@remote
```

2. 在该 SSH 会话中运行 `codex login`，然后在本地计算机上打开命令输出的地址。

**app,cli,ide**

<a name="section-20"></a>

## 其他模型提供商

在配置文件中定义[自定义模型提供商](config-file/config-advanced.md#custom-model-providers)时，您可以选择以下身份验证方式之一：

- **OpenAI 身份验证**：设置 `requires_openai_auth = true` 以使用 OpenAI 身份验证。随后，您可以使用 ChatGPT 或 API 密钥登录。此方式适用于通过 LLM 代理服务器访问 OpenAI 模型的情况。通过 `env_key` 或 `experimental_bearer_token` 提供的凭据优先于 ChatGPT 登录凭据。
- **环境变量身份验证**：设置 `env_key = "<ENV_VARIABLE_NAME>"`，即可从名为 `<ENV_VARIABLE_NAME>` 的本地环境变量中读取该提供商的 API 密钥。
- **原生网关 OAuth**：配置 `[model_providers.<id>.gateway_oauth]`，即可在浏览器中通过您组织的身份提供商登录。无论您是否使用 ChatGPT 登录，都可以使用此方式。有关网关要求和配置方法，请参阅[原生网关 OAuth](enterprise/connect-to-a-gateway.md#use-native-gateway-oauth)。
- **通过命令进行身份验证**：配置 `[model_providers.<id>.auth]`，以从已安装的[凭据助手](config-file/config-advanced.md#custom-model-providers)获取令牌。
- **无需身份验证**：对于不需要凭据的本地模型，请省略 `requires_openai_auth` 或将其设为 `false`，并省略凭据设置，包括 `env_key`、`experimental_bearer_token`、`auth` 和 `gateway_oauth`。

---

[全书目录](../CATALOG.md) · [上一章 · 开始使用 ChatGPT](get-started-with-chatgpt.md) · [下一章 · 从其他助手迁移](import.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/auth)
