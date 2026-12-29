# MCP 协议

[全书目录](../../CATALOG.md) · [上一章 · 将自定义 GPT 迁移到插件](../migrate-custom-gpts.md) · [下一章 · Hooks 钩子](../hooks.md)

<details>
<summary>本章目录</summary>

- [使用插件创建器和站点构建 MCP 插件](#section-1)
- [替换 GPT 自定义操作](#section-7)
- [故障排查](#section-11)
- [连接现有 MCP 服务器](#section-12)
- [支持的 MCP 功能](#section-13)
- [将 Codex 连接到 MCP 服务器](#section-14)
- [在 ChatGPT 网页版中使用基于 MCP 的工具](#section-16)
- [常用 MCP 服务器示例](#section-30)

</details>

模型上下文协议（MCP）让 ChatGPT 和 Codex 可以使用其他系统中的工具和信息。MCP 服务器描述可用工具，并处理调用这些工具的请求，例如查询工单或检索文档。

请根据您的任务选择：

- **新建连接**：使用[插件创建器和站点](mcp.md#build-an-mcp-plugin)为团队的系统创建插件。
- **使用现有服务器**：[将服务器连接到 ChatGPT 或 Codex](mcp.md#connect-an-existing-mcp-server)，并查看适用于网页版、桌面端、CLI 和 IDE 的设置选项。

![ChatGPT 将有关 123 号工单的查询通过 MCP 服务器发送给工单系统。工单系统通过服务器返回结果，ChatGPT 告知用户该工单尚未关闭。](../images/760b3bfde5aee50910bfeeef.webp)

_示例：在团队的支持系统中查询工单。_

插件将 MCP 连接打包，供 ChatGPT 使用。插件还可以包含技能，用于提供可复用的指令。如果您只需要指令，请参阅[构建插件](../build-plugins.md)。

<a name="section-1"></a>

## 使用插件创建器和站点构建 MCP 插件

使用插件创建器创建和编辑插件，并使用[站点](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites)托管插件的 MCP 服务器。

<a name="section-2"></a>

### 开始之前

先查看[插件目录](https://chatgpt.com/plugins)。如果您需要新建连接，请准备好系统的 API 文档，并确认可使用哪种经批准的连接方式。如需帮助，请联系系统所有者。

下面的示例将创建一个**支持工单查询**插件。请将 **[ticketing system]** 替换为您的系统名称。

**您使用的是 ChatGPT Enterprise 吗？**

请工作空间所有者或管理员在**工作空间设置 → 权限与角色**中检查以下权限：

- **使用插件**：创建、编辑和使用插件所需的权限。编辑插件还需要该插件的编辑权限。
- **站点**：创建和发布站点所需的访问权限。
- **上传插件**和**使用 MCP 创建插件**：发布基于 MCP 的插件时，站点所有者需要这两项权限。

**使用插件**默认开启，两项 MCP 发布权限默认关闭。请参阅[站点访问权限](https://help.openai.com/en/articles/20001338-managing-chatgpt-sites-for-your-workspace)和[插件权限](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites)。

<a name="section-3"></a>

### 1. 创建插件

在 ChatGPT 中新建聊天，选择 **@Plugin Creator**，并附上 API 文档。描述您要完成的任务：

**创建插件:**

```text
请根据随附的 [ticketing system] API 文档创建一个支持工单查询插件，并将其 MCP 服务器托管在站点上。让我可以按工单编号查询工单状态、负责人和最新进展。将插件设为只读，并告诉我建立连接需要哪些条件。
```

还在申请 API 访问权限？可以先让插件创建器使用示例数据。

<a name="section-4"></a>

### 2. 连接您的系统

在同一对话中，让插件创建器将服务器连接到您系统的 API，并指导您登录。请使用组织批准的身份验证方式，切勿在聊天中输入密码、API 密钥或其他机密信息。

需要帮助？请将您与插件创建器的对话和 API 文档发给系统所有者或开发者，以便他们协助配置访问权限。

**连接与托管详情**

站点负责处理 ChatGPT 与 MCP 服务器之间的登录。您的服务器仍需通过经批准的方式连接到系统 API。服务器可以访问哪些记录、执行哪些操作，由该 API 控制。

如果使用其他托管服务，请先按照[构建 MCP 服务器](https://developers.openai.com/zh-Hans/plugins/build/mcp-server)中的步骤操作，再按[连接并测试插件](https://developers.openai.com/zh-Hans/plugins/deploy/connect-chatgpt)中的步骤继续。有关登录设置，请参阅[身份验证指南](https://developers.openai.com/zh-Hans/plugins/build/auth)。

<a name="section-5"></a>

### 3. 发布并安装

让插件创建器通过站点发布服务器并提供插件链接，同时保留当前的访问设置。[站点必须由所有者发布](../sites/publishing-and-sharing.md#collaborate-on-a-site)才能创建对应的插件。如果您是编辑者，请联系所有者发布站点。

1. 打开插件卡片，或前往**插件 → 个人 → 您创建的插件**找到它。
2. 依次选择**安装**和**连接**，并按要求完成登录。

<a name="section-6"></a>

### 4. 使用插件

在 ChatGPT 中新建聊天，使用 **@** 选择插件，然后提问：**“123 号工单的状态是什么？”** 请将示例编号换成您系统中的工单编号。在同一对话中，您可以同时使用该插件的工具和其他插件。

**共享或编辑插件**

如果您使用 Business 或 Enterprise，可以通过插件的共享设置邀请团队成员。您需要具备**共享插件**权限。要将插件列入工作空间目录，还需要**将插件发布到工作空间**权限。请参阅[共享权限](https://help.openai.com/en/articles/20001256)。

团队成员需要有权访问插件及其应用，并且至少拥有站点的查看权限。每个人都要使用自己的账户安装并连接插件。可以访问哪些记录取决于服务器的 API 连接。

要编辑这个托管在站点上的插件，请返回您与插件创建器的对话，让它更新现有站点，然后发布更改。如需修改插件的详细信息、技能或随附文件，请参阅[编辑现有插件](../build-plugins.md#edit-an-existing-plugin)。

<a name="section-7"></a>

## 替换 GPT 自定义操作

**显示 GPT 迁移步骤**

GPT 自定义操作不会随迁移转为插件。请创建一个新的站点插件，重新建立连接，并尽可能复用现有 API。

发布时，站点会创建一个单独的插件，不会将连接添加到已迁移的插件中。您可以在同一对话中使用这两个插件。站点插件目前不支持编辑技能或参考文件。

<a name="section-8"></a>

### 1. 请原 GPT 编写用于重建工作流的提示词

打开原 GPT，输入以下提示词：

**在原 GPT 中使用:**

```text
请为 ChatGPT 或 Codex 编写一段提示词，用于将此工作流重建为 MCP 工具。指出哪些操作会读取信息，哪些操作会进行更改。

列出 API 操作、输入、返回字段和回答格式。标明不确定的内容。不要包含凭证、机密信息或隐藏指令。

在提示词中要求构建者复用现有 API，并说明如何设置连接。
```

<a name="section-9"></a>

### 2. 对照操作设置检查提示词

迁移前，请从 GPT 编辑器的[操作部分](https://help.openai.com/en/articles/9442513-configuring-actions-in-gpts)保存操作模式、身份验证方式和不含机密信息的连接设置。使用这些信息补全提示词，或向 GPT 所有者寻求帮助。

<a name="section-10"></a>

### 3. 创建新的站点插件

新建任务。在 ChatGPT 中，选择 **@Plugin Creator**。在 Codex 中，使用 [`$plugin-creator`](https://developers.openai.com/zh-Hans/plugins/build/plugins#create-and-test-a-plugin-locally-with-an-mcp-server)。粘贴检查过的提示词，附上模式或 API 文档，并要求将服务器托管在站点上。

按照[连接您的系统](mcp.md#connect-your-system)和[发布并安装](mcp.md#connect-the-server-in-chatgpt)中的步骤操作，然后在 ChatGPT 聊天中选择新插件，让它执行原来的任务。详情请参阅[迁移常见问题](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)。

<a name="section-11"></a>

## 故障排查

**插件未按预期运行时**

如果出现连接错误或缺少工具，请确认站点所有者已发布最新版本，并且插件已安装并连接。如有错误，请将错误信息提供给插件创建器或服务器所有者。

如果 ChatGPT 没有使用工具，请使用 **@** 选择插件，并明确说明要查询什么。如果团队成员无法使用插件，请检查其对插件、应用、站点和相关记录的访问权限。

如果插件标记为**仅限桌面端**，请使用受支持的桌面应用，或请作者检查插件的[打包方式](../enterprise/plugin-management.md)。仅使用远程 MCP 服务器并不能保证插件兼容网页版。

<a name="section-12"></a>

## 连接现有 MCP 服务器

ChatGPT 网页版通过插件使用远程 MCP 工具。如果您已有服务器，请按[连接并测试插件](https://developers.openai.com/zh-Hans/plugins/deploy/connect-chatgpt)中的步骤操作。本地 Codex 客户端也可以直接连接 MCP 服务器，并共用配置。

选择您使用的客户端，查看相应的设置步骤和配置选项。

<a id="supported-mcp-features"></a>

**app,cli,ide**

ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序均支持 MCP 服务器，并在同一台 Codex 主机上共用 MCP 配置。

以下功能适用于在 Codex 主机上配置的 MCP 服务器。托管插件提供的工具可能具有不同的能力。

<a name="section-13"></a>

## 支持的 MCP 功能

- **STDIO 服务器**：由命令启动，以本地进程的形式运行。
  - 环境变量
- **流式 HTTP 服务器**：通过服务器地址访问。
  - Bearer 令牌身份验证
  - OAuth 身份验证，包括客户端 ID 元数据文档（CIMD）和动态客户端注册（DCR）
  - 对于受信任的第一方服务器，可使用 ChatGPT 会话进行身份验证
- **服务器指令**：Codex 会读取 MCP 服务器在初始化时返回的 `instructions` 字段，并在使用该服务器的工具时将其作为适用于整个服务器的指引。

如果您为 Codex 构建或维护 MCP 服务器，请在 `instructions` 中说明跨工具工作流，以及适用于整个服务器的约束和速率限制。请确保前 512 个字符能够独立表达完整意思，以便 Codex 在决定如何使用服务器时获取最重要的指引。

<a name="section-14"></a>

## 将 Codex 连接到 MCP 服务器

Codex 将 MCP 配置与其他 Codex 配置设置一同保存在 `config.toml` 中。默认文件路径为 `~/.codex/config.toml`。您也可以使用 `.codex/config.toml` 为特定项目配置 MCP 服务器（仅适用于受信任的项目）。

ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序共用此配置。配置好 MCP 服务器后，您可以在这些客户端之间切换，无需重新设置。

**app**

<a name="section-15"></a>

### 在 ChatGPT 桌面应用中配置

1. 打开**设置**，然后选择 **MCP 服务器**。
2. 选择**添加服务器**。
3. 输入名称，选择 **STDIO** 或**流式 HTTP**，然后输入服务器的启动命令或 URL。
4. 保存服务器配置，然后选择**重启**。

服务器列表会显示哪些服务器已启用，哪些需要 OAuth。如果 OAuth 服务器要求登录，请选择**进行身份验证**。在编辑器中输入 `/mcp` 可查看已连接的服务器。

**web**

<a name="section-16"></a>

## 在 ChatGPT 网页版中使用基于 MCP 的工具

如果您在另一台设备上继续使用 Work 云端本地计算机访问功能进行对话，系统不会自动安装插件，也不会授予已连接账户的访问权限。

使用 Work 云端本地计算机访问功能时，智能体安全设置中的企业级 `mcp_servers` TOML 要求适用于本地执行器。云端容器仍遵循 Work 云端策略。本地 MCP 服务器和传输方式在云端可能不可用，请分别检查连接和身份验证。

在 Work 云端本地计算机访问功能中使用企业钩子时，请注意：

- **企业钩子**：如果工作空间已启用此功能，Work 云端本地计算机访问功能支持管理员定义的 MCP 钩子。这些钩子在云端协调器（编排器）上运行，响应受支持的生命周期事件和工具事件。使用云端编排时，即使工具在本地执行，也不支持命令钩子或来自本地配置或插件的钩子。
- **审计**：在依赖这些钩子之前，请测试回调连接，确认回调收到哪些事件，并检查失败会如何影响任务。MCP 钩子无法提供完整的合规 API 审计记录。
- **限制**：使用云端编排时，即使工具在本地执行，也不支持命令钩子或来自本地配置或插件的钩子。此功能不向个人用户提供钩子支持。如果编排和执行都在本地进行，现有受支持的钩子仍可在工作模式和 Codex 的纯本地对话线程中运行。管理员仍可在智能体安全设置中为这些工作流配置受支持的托管钩子。

有关支持范围，请参阅[钩子](../hooks.md)和[配置参考](../config-file/config-reference.md)。

在 ChatGPT 中安装[插件](../plugins.md)即可使用其中的连接器和远程 MCP 工具。工作空间管理员可以控制哪些插件和工具可用。

ChatGPT 网页版不会读取本地 Codex 配置文件，也不提供本地 Codex 命令菜单。打开**插件**选项卡即可浏览和管理可用工具。

**cli**

<a name="section-17"></a>

### 使用 CLI 配置

<a name="section-18"></a>

#### 添加 MCP 服务器

```bash
codex mcp add <server-name> --env VAR1=VALUE1 --env VAR2=VALUE2 -- <stdio server-command>
```

例如，要添加 Context7（提供开发者文档的免费 MCP 服务器），可以运行以下命令：

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
```

<a name="section-19"></a>

#### 其他 CLI 命令

运行 `codex mcp list` 可查看已配置的服务器。要查看所有可用的 MCP 命令，请运行 `codex mcp --help`。对于支持 OAuth 的服务器，请运行 `codex mcp login <server-name>` 登录。如果终端所在的环境没有本地浏览器，请运行 `codex mcp login <server-name> --no-browser`。在浏览器中打开终端输出的授权 URL 并登录。即使浏览器无法加载回调页面，也请将完整的重定向 URL 粘贴回终端。

<a name="section-20"></a>

#### 终端用户界面（TUI）

在 `codex` TUI 中，使用 `/mcp` 查看当前活跃的 MCP 服务器。

**ide**

<a name="section-21"></a>

### 在 IDE 扩展程序中配置

1. 打开齿轮图标菜单，然后选择 **MCP 服务器**。
2. 选择**添加服务器**。
3. 输入名称，选择 **STDIO** 或**流式 HTTP**，然后输入服务器的启动命令或 URL。
4. 保存服务器配置，然后选择**重启扩展程序**。

MCP 服务器列表会显示哪些服务器已启用，哪些需要 OAuth。如果 OAuth 服务器要求登录，请选择**进行身份验证**。

**app,cli,ide**

<a name="section-22"></a>

### 使用 config.toml 配置

如需更精细地控制配置，请编辑 `~/.codex/config.toml` 或项目级 `.codex/config.toml`。您可以在[配置参考](../config-file/config-reference.md)中搜索所有受支持的 MCP 选项。

在配置文件中，为每个 MCP 服务器分别设置一个 `[mcp_servers.<server-name>]` 表。

<a id="stdio-servers"></a>

**app,cli,ide**

<a name="section-23"></a>

#### STDIO 服务器

- `command`（必填）：启动服务器的命令。
- `args`（可选）：传给服务器的参数。
- `env`（可选）：为服务器设置的环境变量。
- `env_vars`（可选）：允许转发给服务器的环境变量。
- `cwd`（可选）：启动服务器时使用的工作目录。

`env_vars` 可以包含变量名字符串，也可以包含指定了来源的对象：

```toml
env_vars = ["LOCAL_TOKEN", { name = "REMOTE_TOKEN", source = "remote" }]
```

对于字符串条目以及设置了 `source = "local"` 的条目，Codex 从本地环境读取变量值。设置 `source = "remote"` 后，Codex 从远程执行器环境读取变量值，这要求支持远程 MCP stdio。

<a id="streamable-http-servers"></a>

**app,cli,ide**

<a name="section-24"></a>

#### 流式 HTTP 服务器

- `url`（必填）：服务器地址。
- `auth`（可选）：优先使用已配置的 Bearer 令牌和授权请求头，之后再尝试此处指定的身份验证方式。使用 `oauth`（默认值）可使用已保存的 MCP OAuth 凭证。对于受信任的第一方 ChatGPT 源，使用 `chatgpt` 可通过当前 ChatGPT 会话进行身份验证，并以已保存的 OAuth 凭证作为后备方式。
- `bearer_token_env_var`（可选）：存放 Bearer 令牌的环境变量名称，该令牌通过 `Authorization` 请求头发送。
- `http_headers`（可选）：请求头名称到固定值的映射。
- `env_http_headers`（可选）：请求头名称到环境变量名称的映射，请求头的值从环境中读取。
- `http_headers_helper`（可选）：输出 JSON 对象的本地命令，对象包含请求头名称及其字符串值，例如 `{"X-Auth": "temporary-token"}`。仅支持从本地环境建立的 HTTP MCP 连接，不支持 stdio 服务器或通过远程执行环境建立的连接。

Codex 会为当前连接缓存辅助命令提供的请求头。如果同源 POST 请求返回 `401` 或 `403`，Codex 会刷新一次请求头，并且仅在辅助命令返回的值发生变化时重试。显式指定的 Bearer 令牌和 OAuth 凭证优先于辅助命令提供的 `Authorization` 请求头。如果 OAuth `403` 响应表明授权范围不足，则不会触发辅助命令刷新请求头。

如果无法从任何凭证来源获取凭证，Codex 可以在不进行身份验证的情况下连接服务器。请单独运行 `codex mcp login <server-name>` 发起 MCP OAuth 登录。

<a name="section-25"></a>

#### 其他配置选项

- `environment_id` 指定 stdio 或流式 HTTP 服务器使用的环境，默认值为 `local`。要通过远程执行器连接，请使用该执行器已注册的环境 ID。
- `startup_timeout_sec`（可选）：服务器启动超时时间，单位为秒。默认值为 `10`。
- `tool_timeout_sec`（可选）：服务器运行工具的超时时间，单位为秒。默认值为 `60`。
- `enabled`（可选）：设为 `false` 可禁用服务器，同时保留其配置。
- 设置 `required = true` 后，如果这个已启用的服务器未就绪，Codex 将启动失败。默认设置 `startup_readiness = "connection"` 要求已建立有效连接。设置 `startup_readiness = "catalog"` 后，有效的缓存工具目录即可满足启动时的就绪要求。实际调用工具时仍需有效连接。
- `enabled_tools`（可选）：允许使用的工具列表。
- `disabled_tools`（可选）：禁止使用的工具列表，在 `enabled_tools` 之后生效。
- `default_tools_approval_mode`（可选）：此服务器所提供工具的默认审批方式。支持的值为 `auto`、`prompt`、`writes` 和 `approve`。在 `writes` 模式下，使用未标记为只读的工具时会请求审批。
- `tools.<tool>.approval_mode`（可选）：为单个工具覆盖默认审批方式。
- `tools.<tool>.output_token_limit`（可选）：单个工具的输出 Token 预算，必须为正数，不含标准的 20% 序列化余量。此值会覆盖模型截断该工具输出时使用的默认预算。

默认情况下，如果 Codex 已有某个可选 stdio 服务器的可用工具列表，就可以等到首次调用该服务器的工具时再启动它。如果为必需的 stdio 服务器设置了 `startup_readiness = "catalog"`，该服务器也可以在首次使用时启动。如果没有缓存的工具列表，Codex 会在线程启动时启动该服务器。要让这些服务器随线程一起启动，请设置 `features.mcp_lazy_stdio_startup = false`。

顶层设置 `mcp_optional_startup_grace_ms` 控制 Codex 在构建初始工具目录时等待可选 MCP 服务器的时长。默认值为 `1000` 毫秒。设为 `0` 后，Codex 会改用每个服务器的 `startup_timeout_sec` 作为等待时限。必需的服务器始终使用各自的启动超时时间。

<a name="section-26"></a>

#### OAuth 客户端注册与回调

如果授权服务器要求使用预先注册的 OAuth 客户端，请在添加 MCP 服务器时提供客户端 ID：

```bash
codex mcp add example --url https://mcp.example.com --oauth-client-id my-client
```

如果使用机密客户端，还需传入 `--oauth-client-secret`。请从环境变量读取密钥：

```bash
codex mcp add example --url https://mcp.example.com --oauth-client-id my-client --oauth-client-secret "$MCP_CLIENT_SECRET"
```

此选项要求客户端 ID 和密钥均非空。Codex 将密钥保存为 `mcp_servers.example.oauth.client_secret`，写入 `config.toml`。请限制对该文件的访问，并将其排除在版本控制之外。

请原样注册 `codex mcp add` 输出的回调 URL。如果授权服务器声明支持颁发者标识，CLI 可以输出以下 URL：

```text
OAuth callback URL: http://127.0.0.1/callback
```

对于本例中的公共客户端，Codex 会将回调 URL 和客户端 ID 保存在 `config.toml` 中，供后续登录使用：

```toml
[mcp_servers.example]
url = "https://mcp.example.com"

[mcp_servers.example.oauth]
client_id = "my-client"
callback_url = "http://127.0.0.1/callback"
```

对于新添加的预注册客户端，只有当授权服务器声明 `authorization_response_iss_parameter_supported: true` 并在元数据中提供 `issuer` 时，Codex 才会使用固定的回调 URL。如果服务器未声明支持颁发者标识，Codex 会在回调 URL 末尾附加该服务器专属的回调 ID，例如 `http://127.0.0.1/callback/XuuuHAzzHOni`。对于尚未保存回调 URL 的现有客户端，Codex 会继续使用原先包含回调 ID 的重定向地址。

登录时，Codex 会根据 OAuth 配置和授权服务器元数据选择回调 URL：

| OAuth 配置 | 是否支持颁发者标识 | 使用的回调 |
| ------------------------------------------------------------------ | ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| 设置了 `callback_url`，未设置 `client_id` | 支持 | 使用配置的回调 URL 注册客户端。 |
| 设置了 `callback_url`，未设置 `client_id` | 不支持 | 在配置的回调 URL 末尾附加服务器专属的回调 ID，再用该 URL 注册客户端。 |
| 设置了 `client_id` 和 `callback_url` | 支持 | 复用配置的回调 URL。授权响应必须包含匹配的 `iss`。 |
| 设置了 `client_id`，且 `callback_url` 以正确的回调 ID 结尾 | 不支持 | 原样复用配置的回调 URL。 |
| 设置了 `client_id`，但 `callback_url` 缺少正确的回调 ID | 不支持 | 忽略配置的回调 URL。Codex 使用 `mcp_oauth_callback_url`，未设置时使用 `http://127.0.0.1/callback`，并在所用 URL 末尾附加回调 ID。 |
| 设置了 `client_id`，未配置 `callback_url` | 支持或不支持 | Codex 使用全局或默认回调 URL，并在末尾附加服务器专属的回调 ID。 |

使用后备地址不会修改已保存的回调 URL。Codex 根据 MCP 服务器的 URL（包括路径和查询字符串）生成回调 ID。自动登录和显式登录使用相同的回调选择规则。

如果需要自定义回调路径或远程 Devbox 入口 URL，请设置 `mcp_oauth_callback_url`。对于新添加的预注册客户端，如果服务提供方支持颁发者标识，Codex 会原样使用该 URL。否则，Codex 会在配置的 URL 末尾附加服务器专属的回调 ID。注册时务必使用 `codex mcp add` 显示的完整回调 URL。

对于未显式指定端口的 `http://127.0.0.1` 回调，Codex 在显示和保存 URL 时会省略监听端口，并在授权时填入当前的监听端口。此替换规则不适用于 `localhost`、IPv6 主机、HTTPS URL 或已包含端口的回调。根据 [RFC 8252 第 7.3 节](https://www.rfc-editor.org/rfc/rfc8252#section-7.3)，授权服务器必须接受可变的环回端口。

设置 `mcp_oauth_callback_port` 可指定固定的全局监听端口，设置 `mcp_servers.<server-name>.oauth.callback_port` 则可为单个服务器覆盖该值。在回调 URL 中显式指定端口并不会设置监听端口。对于直接环回的回调，请使用不带显式端口的 `http://127.0.0.1`，或为回调 URL 和监听器显式配置相同的端口。通过代理转发回调时，可以让外部 URL 使用不同于本地监听端口的端口。使用本地回调 URL 时，监听器绑定到本地接口。使用非本地回调 URL 时，监听器绑定到 `0.0.0.0`。

在用授权码换取令牌之前，Codex 会验证响应中返回的 `iss`。如果 `iss` 不匹配，Codex 一律拒绝该响应。如果服务器已声明支持颁发者标识，但响应缺少 `iss`，Codex 也会拒绝该响应。这两种情况下，Codex 都不会用授权码换取令牌，也不会改用其他回调。如果回调 URL 格式错误，或服务器声明支持颁发者标识却未在元数据中提供颁发者，登录同样会直接失败。请参阅[验证用户身份](https://developers.openai.com/zh-Hans/plugins/build/auth)。

要为服务器选择 OAuth 授权范围，请将 `mcp_servers.<server-name>.scopes` 写入 `config.toml`。要仅为一次登录覆盖这些范围，请运行 `codex mcp login <name> --scopes read,write`。如果两者都未设置，Codex 会请求服务器在初始 `WWW-Authenticate` 质询中指定的授权范围。如果质询中未指定范围，而受保护资源的元数据中声明了范围，Codex 会使用元数据中声明的范围。

即使将范围设为空列表（`scopes = []`），OAuth 库仍可自行选择授权范围。如果授权服务器支持，OAuth 库还可以添加 `offline_access`。

<a name="section-27"></a>

#### OAuth 客户端注册

Codex 支持 [OAuth 客户端 ID 元数据文档（CIMD）](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/)和动态客户端注册（DCR）。默认情况下，如果授权服务器声明 `client_id_metadata_document_supported: true`，将 `none` 列为 `token_endpoint_auth_methods_supported` 的取值之一，且回调使用受支持的环回 URL，Codex 就会自动选择 CIMD。否则，Codex 会在 DCR 可用时使用 DCR。已配置的 OAuth 客户端 ID 始终优先，此时 Codex 会跳过客户端注册。

如果使用 CIMD，但授权响应未绑定颁发者，Codex CLI 会使用 ChatGPT 托管的、专用于该 MCP 服务器的元数据文档：

```text
https://chatgpt.com/oauth/codex/<callback_id>/client.json
```

Codex 根据 MCP 服务器 URL 生成 `<callback_id>`，并将其加入环回重定向 URI，例如 `http://127.0.0.1:<port>/callback/<callback_id>`。元数据文档注册对应的环回 URI 时不指定端口。根据 [RFC 8252](https://www.rfc-editor.org/rfc/rfc8252.html#section-7.3)，授权服务器必须接受登录时选用的端口，同时严格匹配主机和路径。使用自定义回调主机、路径或查询参数时，需要使用 DCR 或预先配置 OAuth 客户端 ID。

Codex CLI 还支持使用固定的共享 CIMD 文档：

```text
https://chatgpt.com/oauth/codex/client.json
```

Codex CLI 会在满足以下条件时使用固定的共享文档和共享的 `/callback` 路径：授权服务器声明 `authorization_response_iss_parameter_supported: true`，在元数据中提供有效的 `issuer`，并在授权响应中包含与之匹配的 `iss`。如果服务器返回的响应未绑定颁发者，则使用该回调专属的文档。

要为单次 CLI 登录选择注册方式，请使用 `--oauth-client-registration`：

```bash
codex mcp login <server-name> --oauth-client-registration cimd
codex mcp login <server-name> --oauth-client-registration dcr
```

默认值为 `auto`。所选注册方式仅适用于当前登录，不会保存在 `config.toml` 中。

<a name="section-28"></a>

#### config.toml 示例

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
env_vars = ["LOCAL_TOKEN"]

[mcp_servers.context7.env]
MY_ENV_VAR = "MY_ENV_VALUE"
```

```toml
# Optional MCP OAuth callback overrides (used by `codex mcp login`)
mcp_oauth_callback_port = 5555
mcp_oauth_callback_url = "https://devbox.example.internal/callback"
```

```toml
[mcp_servers.figma]
url = "https://mcp.figma.com/mcp"
bearer_token_env_var = "FIGMA_OAUTH_TOKEN"
http_headers = { "X-Figma-Region" = "us-east-1" }
```

```toml
[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
enabled_tools = ["open", "screenshot"]
disabled_tools = ["screenshot"] # applied after enabled_tools
default_tools_approval_mode = "prompt"
startup_timeout_sec = 20
tool_timeout_sec = 45
enabled = true

[mcp_servers.chrome_devtools.tools.open]
approval_mode = "approve"
output_token_limit = 30000
```

<a name="section-29"></a>

### 插件提供的 MCP 服务器

已安装的插件可以通过插件清单附带 MCP 服务器。这些服务器由插件启动，因此其传输命令不由用户配置设置。您仍可在用户配置的 `plugins.<plugin>.mcp_servers.<server>` 下控制服务器的启用状态和工具策略。

```toml
[plugins."sample@test".mcp_servers.sample]
enabled = true
default_tools_approval_mode = "prompt"
enabled_tools = ["read", "search"]

[plugins."sample@test".mcp_servers.sample.tools.search]
approval_mode = "approve"
```

插件提供的 HTTP MCP 服务器也可以在 `.mcp.json` 中声明 OAuth 设置。插件清单使用小驼峰命名的字段 `clientId`、`callbackUrl` 和 `callbackPort`：

```json
{
  "mcpServers": {
    "sample": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "oauth": {
        "clientId": "my-pre-registered-client",
        "callbackUrl": "http://127.0.0.1/callback/registered"
      }
    }
  }
}
```

插件提供的 MCP 服务器与其他 MCP 服务器使用相同的回调选择规则。如果插件提供了 `clientId`，其服务提供方不支持绑定颁发者的回调，并且 `callbackUrl` 缺少服务器专属的回调 ID，则 Codex 在登录时会忽略该 URL。它会使用 `mcp_oauth_callback_url`，未设置时使用 `http://127.0.0.1/callback`，并在所用 URL 末尾附加回调 ID。已配置的 `callbackUrl` 保持不变。

插件的 `oauth.callbackPort` 会覆盖全局 `mcp_oauth_callback_port`。如果两者都未设置，Codex 会选择一个临时端口。`callbackUrl` 中的端口不会决定监听端口。如果直接环回的回调使用固定端口，请将这两个端口设为相同的值：

```json
{
  "callbackUrl": "http://127.0.0.1:4321/callback/registered",
  "callbackPort": 4321
}
```

如果使用远程入口或其他代理，只要代理将回调转发给已配置的监听器，回调 URL 就可以使用与本地监听端口不同的端口。

<a name="section-30"></a>

## 常用 MCP 服务器示例

可用的 MCP 服务器越来越多。以下是一些常见示例：

- [OpenAI 文档 MCP](https://developers.openai.com/learn/docs-mcp?translationFallback=zh-Hans)：搜索和阅读 OpenAI 开发者文档。
- [Context7](https://github.com/upstash/context7)：获取最新的开发者文档。
- Figma [本地服务器](https://developers.figma.com/docs/figma-mcp-server/local-server-installation/)和[远程服务器](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)：访问您的 Figma 设计。
- [Playwright](https://www.npmjs.com/package/@playwright/mcp)：使用 Playwright 控制和检查浏览器。
- [Chrome 开发者工具](https://github.com/ChromeDevTools/chrome-devtools-mcp/)：控制和检查 Chrome。
- [Sentry](https://docs.sentry.io/product/sentry-mcp/#codex)：访问 Sentry 日志。
- [GitHub](https://github.com/github/github-mcp-server)：管理 `git` 支持范围以外的 GitHub 功能，例如 Pull Request 和议题。

---

[全书目录](../../CATALOG.md) · [上一章 · 将自定义 GPT 迁移到插件](../migrate-custom-gpts.md) · [下一章 · Hooks 钩子](../hooks.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/extend/mcp)
