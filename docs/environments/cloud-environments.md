# 云端环境

[全书目录](../../CATALOG.md) · [上一章 · NFS 主目录](network-file-systems.md) · [下一章 · 旧版云环境](cloud-environment.md)

<details>
<summary>本章目录</summary>

- [在 Codex 云端启动任务](#section-1)
- [创建并发布环境](#section-3)
- [自定义安装和启动过程](#section-4)
- [重用和更新已保存的状态](#section-5)
- [配置环境变量和网络密钥](#section-6)
- [在 Enterprise 工作空间内共享环境](#section-8)
- [智能体安全](#section-9)
- [连接到服务](#section-10)
- [专用网络连接（VPN）](#section-13)
- [使用 OIDC 访问云资源](#section-15)
- [运行和继续任务](#section-20)
- [虚拟机规格](#section-24)
- [当前限制](#section-25)
- [排查环境配置和运行时访问问题](#section-26)

</details>

Codex 云端在云端运行编码任务，即使您的计算机进入睡眠状态，任务也能继续运行。您可以在网页端、移动端或桌面应用中使用 Codex 云端编辑代码、运行命令并查看结果。

每个云任务都在独立的工作空间中运行。如果默认环境可用，您无需选择代码仓库即可启动任务。要在多个任务中使用同一套配置，请选择[**创建环境**](cloud-environments.md#create-and-publish-an-environment)，选择任务所需的代码仓库、依赖项、工具和访问设置，然后发布环境。

如需了解基本信息，请参阅 [Codex 云端概览](../cloud.md)。

**Codex 云端（旧版）** 仍支持代码审查以及与 Linear 和 GitHub 的集成。我们计划弃用旧版。如需为这些工作流创建和管理环境，请参阅[旧版指南](cloud-environment.md)。

<a name="section-1"></a>

## 在 Codex 云端启动任务

在网页端或[桌面应用](../app.md)中，选择**工作位置** > **云端**。在移动端，打开 **Codex**。如果环境选择器中显示**默认环境**，请选择它并描述任务。

> Illustration: 桌面应用的“工作位置”菜单中已展开“云端”，并突出显示了“默认环境”

- **不使用项目时**，您无需选择代码仓库即可启动任务。例如，可以让 Codex 使用示例数据编写并测试脚本。如果任务后续需要用到现有代码，请告诉 Codex 要克隆哪个代码仓库。
- **从桌面应用中的项目启动任务时**，如果项目关联的代码仓库托管在 GitHub.com 上，并且您已连接 GitHub 账号，默认环境就可以自动使用这些代码仓库。这种自动配置方式不适用于 GitLab 代码仓库。

向正在运行的任务添加代码仓库是一项独立操作，不依赖于项目的自动配置。您可以让 Codex 克隆环境有权访问的代码仓库，即使任务是在移动端启动的也可以。要通过代码仓库选择器检出 GitLab.com 上的代码仓库，请在网页端或桌面应用中[创建可重复使用的环境](cloud-environments.md#create-and-publish-an-environment)。

如果要使用您已准备好的配置或他人与您共享的配置，请选择相应的已发布环境。在 Enterprise 工作空间中，请使用您有权访问的已发布环境。管理员可以[检查工作空间访问权限](../enterprise/admin-setup.md#step-5-configure-codex-cloud)。

<a name="section-2"></a>

### 复用正在运行的任务的设置

在桌面应用中，如果**环境**下的**云端**旁边显示**编辑**，您就可以直接在当前聊天中配置任务。

1. 选择**编辑**，检查代码仓库、脚本和访问设置。
2. 选择**应用到此聊天**，让更改在当前任务中生效。
3. 要在后续聊天中复用**默认环境**的设置，请选择**保存以供后续聊天使用**，输入名称，然后选择**保存环境**。

启动其他任务时，选择刚刚命名的环境。要继续处理原任务中的文件，请重新打开原来的聊天。

要查看正在运行的任务可以使用哪些插件工具，请参阅[在现有 Codex 云端聊天中检查插件](../plugins.md#check-a-plugin-in-an-existing-codex-cloud-chat)。

<a name="section-3"></a>

## 创建并发布环境

如果要在多个任务中使用相同的代码仓库、工具或访问设置，您可以在网页端或[桌面应用](../app.md)中创建可重复使用的环境。使用您的 ChatGPT 账号登录后，按以下步骤操作：

1. 在新任务中选择**工作位置** > **云端**，打开**选择环境**，然后选择**创建环境**。
2. 选择要检出的代码仓库。如果出现提示，请连接 GitHub。如果代码仓库选择器中有 GitLab 选项，请选择您的 GitLab.com 连接，然后搜索所需的代码仓库。
3. 选择**开始**。Codex 会检查代码仓库、安装依赖项和工具，并测试工作流。
4. 按提示授予缺少的访问权限或补充信息。您也可以指定所需的版本、命令或服务。
5. 检查环境设置报告、配置和文件。完成剩余工作，保存更改，然后选择**发布**。
6. 看到**环境已发布**后，选择**启动新任务**，并描述您希望 Codex 完成的工作。

您也可以从**设置** > **Codex 云端** > **环境** > **创建环境**开始。

> Illustration: 桌面应用中的环境选择器，已保存的环境下方有“创建环境”和“管理环境”选项

保存操作会存储配置，部分设置会立即对当前正在配置的环境生效。发布操作会保存准备好的文件系统，供新任务使用。共享设置决定谁可以使用该环境。

<a id="default-universal-image"></a>
<a id="automatic-setup"></a>
<a id="manual-setup"></a>

<a name="section-4"></a>

## 自定义安装和启动过程

Codex 会根据您的代码仓库识别所需的运行时、软件包版本、工具和服务。您可以在对话中调整配置，无需自行编写安装脚本。

Codex 可以将测试过的配置记录在以下两个字段中：

- **安装脚本：** 用于安装依赖项和准备开发资源的命令。
- **启动技能：** 用于启动服务并检查服务是否就绪的指令。

如果可以使用[浏览器或计算机使用](../browser.md#use-the-cloud-browser-or-computer)功能，您可以让 Codex 在云端计算机上操作网站或应用。使用这两种工具都无需安装 Playwright。

如果需要重复执行浏览器测试，您也可以[运行 Playwright 测试](../browser.md#run-playwright-tests)。如果选择 Playwright，请安装 Playwright、配套的浏览器二进制文件、所需的系统依赖项以及应用自身的依赖项。

> Illustration: 云端环境配置对话，旁边是代码仓库、脚本、网络、密钥、变量、隐私和高级设置，以及“保存草稿”和“发布”按钮

<a id="container-caching"></a>

<a name="section-5"></a>

## 重用和更新已保存的状态

- **已发布环境中的新任务：** 从该环境准备好的文件系统启动。
- **现有任务：** 继续使用自己保存的文件，包括未提交的更改和已安装的工具。
- **代码仓库刷新：** 在后台自动运行，保留依赖项缓存，不会重新运行安装或启动命令。

要更新可重复使用的配置，请打开**设置** > **Codex 云端** > **环境**。在环境的 **…** 菜单中选择**编辑**。描述所需的更改，让 Codex 准备并测试更改，然后保存更改并选择**重新发布**。启动新任务即可使用更新后的配置，现有任务会保留各自的状态。

> Illustration: Codex 云端设置中显示“环境”和“个人保管库”选项卡，并已打开一个已发布环境的“编辑”菜单

请提交重要更改，或保存您需要的输出。保存任务状态不能替代版本控制。

<a id="give-setup-access-to-private-dependencies"></a>
<a id="prepare-access-to-dependencies-and-services"></a>
<a id="environment-variables-and-secrets"></a>

<a name="section-6"></a>

## 配置环境变量和网络密钥

Codex 会识别缺少的配置，并请您提供它无法推断的值。在环境配置中，选择**管理**，该选项位于**环境变量**或 **HTTP 密钥**旁边。根据用途选择各个值的提供方式：

| 配置 | 用途 | 传递方式 |
| -------------------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| 环境变量 | 程序必须直接读取的值 | 直接传递给环境中的程序。 |
| 网络密钥 | 发送给特定 HTTPS 服务的凭据 | 程序收到的是占位符。对于发往允许的目标的请求，代理会将占位符替换为真实值。 |

对于网络密钥，请设置**键**、**值**和**允许的域名**。网络密钥的键不能与任何直接传递的环境变量同名。在配置环境和运行任务期间，代理都会对符合条件的 443 端口 HTTPS 请求执行替换，原始凭据不会出现在本地进程或文件中。

保存归环境所有的网络密钥时，其目标域名会加入受限互联网访问的允许列表。直接传递的环境变量和个人值不会添加目标域名。测试前，请检查[已保存的网络策略](cloud-environments.md#connect-to-services)。有关工作空间的要求，请参阅[智能体安全](cloud-environments.md#agent-security)。

> Illustration: “管理密钥”对话框中显示了一个已遮蔽的软件包注册表令牌，归属为“环境”，允许的目标为 packages.example.com

<a name="section-7"></a>

### 提供个人值

您可以在个人保管库中保存自己的环境变量和网络密钥，供工作空间中的云端环境使用。

共享环境可以要求每位使用者通过自己的账号提供相应的值。共享环境时，这些要求也会一并共享，您的个人凭据则不会共享。

出现提示时，在**添加个人密钥**中输入必填值，然后选择**保存并启动**。可选值可以留空。

要提前管理这些值，请按以下步骤操作：

1. 打开**设置** > **Codex 云端**，然后选择**个人保管库**选项卡。
2. 选择**添加**，再选择**环境变量**或**网络密钥**作为**类型**，然后输入与环境要求匹配的**键**和您自己的**值**。
3. 在**适用于**下选择**所有环境**或**选定的环境**，然后选择**保存**。

> Illustration: 在个人保管库对话框中为所有环境添加 APP_MODE 环境变量，并将其值设为 development

任务只会收到它请求的值。为特定环境设置的值优先于通用默认值。对于个人网络密钥，代理也只会在发往环境所允许目标的请求中，以相同方式替换占位符。

<a id="share-an-environment-with-your-workspace"></a>

<a name="section-8"></a>

## 在 Enterprise 工作空间内共享环境

共享准备好的环境后，同事可以基于该环境启动自己的任务：

1. 打开环境配置。
2. 在**隐私** > **谁可以使用**下选择您的工作空间。
3. 保存更改。如果环境尚未发布，请发布环境。

选择**仅自己**作为**谁可以使用**的设置，即可将环境设为私有。每个任务都有独立的工作文件。获得环境的使用权限并不意味着可以访问他人的任务或编辑环境。

共享前，请检查准备好的文件以及归环境所有的凭据。云身份和 VPN 连接也可能让使用者共同访问某些服务。代码仓库的访问权限和可用的个人连接取决于运行任务的账号。

**在云端使用 Codex** 权限决定谁可以访问任务。**管理工作空间环境**权限决定谁可以创建和编辑与工作空间共享的环境。请参阅[角色和工作空间权限](../enterprise/roles-and-workspace-permissions.md#review-codex-cloud-access-and-environment-administration)。

<a name="section-9"></a>

## 智能体安全

环境的[互联网访问设置](cloud-environments.md#connect-to-services)决定其虚拟机可以访问哪些公共互联网目标。VPN 设置独立生效，用于将该虚拟机连接到专用网络上的服务。

在 Enterprise 工作空间中，管理员通过[智能体安全](../enterprise/agent-security.md)设置工作空间对智能体行为、托管执行环境的网络访问以及受支持工具的使用要求。这些要求与各环境保存的域名设置同时生效。有关全局策略以及 Codex 云端支持覆盖的设置，请参阅智能体安全文档。

<a id="internet-access-and-network-proxy"></a>

<a name="section-10"></a>

## 连接到服务

要配置对工作流所需的软件包注册表、API 和其他服务的访问，请按以下步骤操作：

1. 在环境配置中，前往**网络访问**。
2. 选择允许访问的公共互联网范围。
   - 要允许完全访问，请开启**允许不受限制地访问互联网**。这会允许访问所有公共互联网目标，并禁用域名控制选项。
   - 要限制访问，请关闭**允许不受限制地访问互联网**。根据需要开启**允许访问软件包管理器域名**，或在**其他允许的域名**下添加主机。您还可以[限制对 GitHub 代码仓库的访问](cloud-environments.md#limit-github-repository-access)。
3. 保存配置，并在配置环境期间测试服务。发布或重新发布环境，然后在新任务中验证访问是否正常。

公共互联网访问和 [VPN 访问](cloud-environments.md#private-networking-vpn)彼此独立。您可以只使用其中一种，也可以同时使用两种。公共互联网设置适用于 Tailscale 之外的连接，即使 Tailscale 子网路由使用公共 IP 地址也是如此。限制公共互联网访问不会禁用已配置的 VPN。

有关工作空间的要求，请参阅[智能体安全](cloud-environments.md#agent-security)。允许访问某个目标不会自动提供凭据，也不会授予该服务中的权限。

<a name="section-11"></a>

### “软件包管理器”预设包含的域名

选择**软件包管理器**预设后，环境可以访问以下注册表、软件仓库和下载主机：

- **npm 和 Yarn：** `registry.npmjs.org`、`registry.yarnpkg.com`
- **PyPI 和 PyTorch：** `pypi.org`、`files.pythonhosted.org`、`download.pytorch.org`、`download-r2.pytorch.org`
- **Rust：** `crates.io`、`index.crates.io`、`static.crates.io`、`static.rust-lang.org`
- **Go：** `proxy.golang.org`、`sum.golang.org`
- **Maven 和 Gradle：** `repo.maven.apache.org`、`repo1.maven.org`、`plugins.gradle.org`、`plugins-artifacts.gradle.org`、`services.gradle.org`、`downloads.gradle.org`
- **Bazel：** `bcr.bazel.build`、`mirror.bazel.build`
- **Buf：** `buf.build`
- **CPAN：** `cpan.metacpan.org`
- **Ubuntu 和 Debian 软件仓库：** `archive.ubuntu.com`、`security.ubuntu.com`、`ports.ubuntu.com`、`ppa.launchpadcontent.net`、`deb.debian.org`、`security.debian.org`
- **供应商软件仓库：** `packages.microsoft.com`、`apt.buildkite.com`、`developer.download.nvidia.com`、`deb.nodesource.com`
- **GitHub 源代码、归档文件、发布版本和 LFS：** `github.com`、`codeload.github.com`、`github-cloud.githubusercontent.com`、`github-cloud.s3.amazonaws.com`、`release-assets.githubusercontent.com`
- **其他下载：** `dl.google.com`、`pkgconfig.freedesktop.org`

对于已注册的根域名，Codex 也允许访问对应的 `www` 主机名。其他子域名需要单独加入允许列表。请在**其他允许的域名**下添加依赖项所需的其他主机。

如果您通过公共互联网访问某项服务，并且在配置该服务的 IP 允许列表时需要帮助，请联系您的 OpenAI 客户团队。如果您没有专属客户团队，请联系 [OpenAI 支持团队](https://help.openai.com/en/articles/6614161-how-can-i-contact-support)。请保留该服务的身份验证和授权控制。

<a name="section-12"></a>

### 限制对 GitHub 代码仓库的访问

在环境配置中，选择**代码仓库**旁边的**管理**，然后选择要检出的 GitHub 代码仓库。在**网络访问**下，关闭**允许不受限制地访问互联网**，然后开启**仅允许 Git 访问选定的代码仓库**（如果有此选项）。

启用此限制后，使用该环境的聊天将无法使用 GitHub 连接器，即使要访问的是选定的代码仓库也不例外。

在云端终端中，`git` 和 GitHub CLI（`gh`）只能访问选定的 GitHub 代码仓库。您的 GitHub 权限和环境的网络设置仍然适用。

请使用 `git clone` 和 HTTPS URL 克隆代码仓库，不要使用 `gh repo clone`。您可以使用 `gh` 查看选定代码仓库中的 pull request 和议题，但 `gh` 无法跨代码仓库搜索。

<a id="connect-to-private-services-with-tailscale"></a>

<a name="section-13"></a>

## 专用网络连接（VPN）

通过 VPN 连接，云任务可以访问您专用网络中的服务。Tailscale 会使用您配置的专用 DNS、子网路由和访问规则。对于通过 Tailscale 访问的目标，包括 HTTP、HTTPS 和其他 TCP 服务，您无需另行配置 Codex IP 或域名允许列表。

1. 在环境配置中，选择 **Tailscale** 旁边的铅笔图标。
2. 输入 VPN 提供商提供的连接凭据。
3. 在 Tailscale 中配置所需的路由、DNS 和访问规则，使环境的 VPN 身份能够访问目标服务。
4. 保存配置，然后发布或重新发布环境。启动新任务并测试服务。

目前支持的 VPN 提供商是 Tailscale。创建 Tailscale 身份验证密钥时，请同时启用**可重复使用**和**临时设备**选项。可重复使用的密钥允许新的云任务虚拟机加入您的网络。临时设备离线后，Tailscale 会自动将其移除。我们计划支持更多 VPN 提供商。

云任务支持专用 IPv4 子网路由，也可以使用 Tailscale 的分流 DNS 和 MagicDNS，通过主机名访问专用服务。

如果服务使用组织的内部 DNS，请在 Tailscale 管理控制台中配置分流 DNS，将内部域名的查询发送到您的 DNS 服务器。请使用服务的完全限定主机名，例如 `api.corp.example.com`，并确保它能解析为 IPv4 地址。您配置的 Tailscale 路由必须能够到达该目标，Tailscale 访问规则也必须允许访问该目标。

共享环境中的任务使用该环境配置的 VPN 身份。

<a name="section-14"></a>

### 连接到 TCP 服务

使用 VPN 可以连接到数据库或 SSH 等 TCP 服务。TCP 目标必须使用通过 Tailscale 路由的 IPv4 地址。如果使用主机名，解析出的每个 IPv4 地址都必须经由这些路由访问。平台保护的地址仍会被阻止访问。

TCP 客户端必须通过环境中地址为 `proxy:8088` 的 HTTP CONNECT 代理建立连接，可以直接连接代理，也可以使用本地转发工具。如果目标使用主机名，请保留主机名，让代理执行 DNS 解析。TCP 隧道不会拦截 TLS 或注入网络密钥。客户端必须提供服务凭据，并在适用时验证服务的 TLS 证书。需要[替换网络密钥](cloud-environments.md#configure-environment-variables-and-network-secrets)的请求必须使用已配置的 HTTPS 代理，并符合该密钥的允许域名规则。替换仅在 443 端口生效。

更改 VPN 配置后，请保存更改，然后发布或重新发布环境。要让正在运行的环境使用更新后的 VPN 配置，请替换这些环境。启动新任务并测试访问是否正常。从草稿中移除 VPN 不会撤销已有连接。要撤销访问权限，请替换或终止受影响的环境。

<a id="connect-a-cloud-identity"></a>
<a id="configure-an-aws-role-connection"></a>
<a id="attach-an-azure-connection"></a>

<a name="section-15"></a>

## 使用 OIDC 访问云资源

通过 OpenID Connect（OIDC），任务可以获取访问云资源的短期凭据。您的组织需要在云提供商处配置信任关系，并向该身份授予工作流所需的权限。

1. 在已保存的环境中打开**高级** > **OIDC** 设置。
2. 选择**添加**，然后选择可用连接，或选择**创建连接…**，为受支持的提供商创建连接。
3. 如果是新连接，请输入提供商的身份信息并创建连接。在提供商端，使用显示的**签发者**、**受众**和**主体**或声明条件配置信任关系，并授予资源访问权限。
4. 确认连接已关联到环境，并检查其别名。保存配置，然后发布或重新发布环境。
5. 启动新任务，分别测试一项允许的操作和一项被拒绝的操作。

不同提供商的配置方式有所不同，环境只能关联受支持的连接。访问范围由该身份的权限决定，您在提供商处的个人权限不会转移给该身份。请在网络策略中分别允许访问所需的提供商端点和目标服务。

更改连接的关联设置或别名后，请保存更改，使其在环境配置期间生效。要在新任务中使用这些更改，请发布或重新发布环境。编辑共享身份连接可能会影响使用该连接的其他环境。

<a id="oidc-compatibility"></a>

<a name="section-16"></a>

### 各提供商的 OIDC 兼容性

兼容性取决于您使用的服务、操作和客户端。支持范围限于下表列出的操作和客户端。

<a name="section-17"></a>

### AWS

| 服务或工作流 | 状态 | 范围和限制 |
| ----------------------------- | ----------------- | ---------------------------------------------------------------------------------------------------- |
| AWS CLI 和 boto3 | 支持 | 身份验证和凭据续期。 |
| Amazon S3 | 支持 | 对象读取和上传、Terraform 状态，以及从 Codex 环境内发起的预签名请求。 |
| Amazon ECR | 支持 | 从私有注册表拉取镜像和向其推送镜像。 |
| AWS CodeArtifact | 支持 | 安装和发布 npm 和 Python 软件包。 |
| Amazon EKS | 支持 | `kubectl`、Helm、日志、exec 和端口转发。 |
| Amazon ECS | 支持 | Fargate exec 和端口转发。 |
| Amazon Bedrock | 支持 | Nova Micro 文本推理和流式输出。支持范围不包括其他模型。 |
| 使用 IAM 登录 Amazon RDS 数据库 | 暂不支持 | PostgreSQL 和 MySQL 的 IAM 数据库身份验证。 |

<a name="section-18"></a>

### Google Cloud

| 服务或工作流 | 状态 | 范围和限制 |
| ---------------------------------- | ----------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `gcloud` 和 Cloud Storage | 支持 | `gcloud`、Terraform 状态、对象读取和上传，包括可续传上传。 |
| Artifact Registry 容器 | 支持 | 拉取和推送 Docker 镜像，已测试的镜像层最大为 1 GiB。 |
| Artifact Registry 软件包 | 支持 | 安装和发布 npm、Python 和 Maven 软件包。上传大小上限为 10 MiB。Maven 使用 `gcloud` 凭据。 |
| Google Kubernetes Engine（GKE） | 支持 | `kubectl`、部署、日志、exec 和端口转发。 |
| IAM、Secret Manager 和 Cloud KMS | 支持 | 服务账号管理、密钥操作，以及 KMS 加密和签名。不包括服务账号密钥导出。 |
| 使用 IAM 登录 Cloud SQL 数据库 | 暂不支持 | IAM 数据库身份验证。 |

<a name="section-19"></a>

### Azure

| 服务或工作流 | 状态 | 范围和限制 |
| ---------------------------------------- | ----------------- | -------------------------------------------------------- |
| Azure CLI 和身份配置文件 | 支持 | 身份验证和配置文件选择。 |
| Resource Manager、Blob Storage 和 ADLS | 暂不支持 | 这些服务尚不支持 OIDC 工作流。 |
| 从 Container Registry 拉取镜像 | 暂不支持 | 尚不支持拉取镜像。 |
| 向 Container Registry 推送镜像 | 暂不支持 | 镜像推送功能尚不可用。 |

<a id="how-codex-cloud-tasks-run"></a>
<a id="how-codex-cloud-chats-run"></a>

<a name="section-20"></a>

## 运行和继续任务

在聊天中描述您的目标。Codex 可以编辑文件、运行命令并检查结果。在提交更改或创建 pull request 前，请检查更改和测试结果。

<a name="section-21"></a>

### 在网页端或移动端继续任务

在网页端，选择**工作位置** > **云端**，然后选择环境。在移动端，打开 **Codex** 并选择一个可用环境。您可以在网页端或桌面应用中创建新环境。

重新打开同一个任务，即可在不同设备上继续该任务。每个新任务都在独立的工作空间中启动。即使您的计算机进入睡眠状态，Codex 云端任务也能继续运行。

<a name="section-22"></a>

### 预览应用或通过 SSH 连接

可用控件取决于您的应用版本、工作空间和环境。要[观看 Codex 操作应用](../browser.md#use-the-cloud-browser-or-computer)，请打开**桌面**。如果 **HTTP 预览**可用，您可以在自己的浏览器中试用应用：

1. 请 Codex 启动服务器并告诉您它使用的端口。
2. 如果列表中没有该端口，请编辑任务的环境。在 **HTTP 预览**下添加端口，按 Enter 键，选择**应用**，然后选择**应用到此聊天**。
3. 在任务的 **HTTP 预览**下打开该端口。只有您可以访问对应的专用 HTTPS 链接。移除端口即可阻止发往该链接的新请求。

如果已启用 **SSH 访问**，要从本地终端或编辑器连接，请在桌面应用中选择 **SSH** 旁边的**设置 SSH**。选定配置名称，然后选择**创建并复制命令**。Codex 会将该配置添加到本地 SSH 配置中。在终端中运行复制的命令，或在编辑器中选择该配置。关闭 SSH 访问后，已有连接可能仍然有效。

<a id="start-work-from-a-team-conversation"></a>

<a name="section-23"></a>

### 从 Slack 或 Microsoft Teams 启动任务

如果您的 Enterprise 工作空间已启用云端任务委派，您可以在 Slack 或 Microsoft Teams 中请 `@ChatGPT` 处理某个代码仓库中的工作。Codex 会根据对话上下文选择一个环境，该环境必须已与工作空间共享，并且运行任务的账号有权使用。您可以在提示词中指定首选环境或补充说明。

对于 Slack，如果工作空间启用了 Codex 云端基于角色的访问控制，则必须同时向部署所用的服务账号和发起请求的用户授予 Codex 云端访问权限。有关管理员配置步骤，请参阅[为 Slack 启用 Codex 云端](../enterprise/chatgpt-slack-and-teams.md#enable-codex-cloud-for-slack)。

按提示完成连接和审批，然后在对话中查看结果。请使用同一个已连接的账号发送后续请求以继续任务。其他参与者发起的请求不会自动继续您的任务。

有关工作空间配置，请参阅[在 Slack 和 Teams 中管理 ChatGPT](../enterprise/chatgpt-slack-and-teams.md#before-you-start)。有关如何在 Slack 中控制任务，请参阅[在 Slack 中使用 ChatGPT](../third-party/slack.md#review-approvals-and-results)。

<a name="section-24"></a>

## 虚拟机规格

每个云任务都在虚拟机中运行，默认资源如下：

| ChatGPT 套餐 | vCPU 数量 | 内存 | 磁盘空间 |
| ------------------------- | ----: | -----: | ---------: |
| Plus、Edu Plus | 2 | 8 GiB | 8 GiB |
| Pro、Business、Enterprise | 4 | 16 GiB | 32 GiB |
| Edu、Edu Pro | 4 | 16 GiB | 32 GiB |

默认情况下，从您上次发起一轮对话或恢复任务时算起，任务已保存的虚拟机状态最多可保留 7 天供恢复。

Enterprise 客户可以使用更大规格的虚拟机，也可以自定义规格。请联系您的 OpenAI 客户团队，了解可用配置和价格。

<a name="section-25"></a>

## 当前限制

只有部分云任务支持[浏览器和计算机使用](../browser.md#use-the-cloud-browser-or-computer)功能。能否打开**桌面**查看器也取决于应用版本和工作空间。

云端环境不支持自行托管的 GitHub Enterprise Server。

云任务可以使用存储在代码仓库中的技能。本地计算机上的个人技能不会同步到云端环境。

<a name="section-26"></a>

## 排查环境配置和运行时访问问题

<a name="section-27"></a>

### 环境配置失败或缺少必需的工具

在环境配置对话中找到执行失败的命令。请 Codex 诊断错误，修复后重新运行该命令。例如：“安装 pnpm 并运行项目测试。”

- 如果初始配置失败，请选择**重试**，使用本次配置会话中已选定的代码仓库再次尝试。
- 如果修复需要更改源文件、软件包清单或锁文件，请先在编码任务中进行更改，然后返回环境配置。

Codex 验证配置后，请发布或重新发布环境。

<a name="section-28"></a>

### 软件包下载或 HTTPS 请求失败

请分别检查目标主机名和身份验证配置：

1. 确认环境的[互联网访问设置](cloud-environments.md#connect-to-services)允许访问该主机。如果私有注册表位于 `packages.example.com`，请检查允许列表中是否包含这个确切的主机名。如果下载时还会用到 `downloads.example.com`，也需要允许访问该主机。
2. 检查软件包管理器或客户端配置的 URL 和凭据。允许访问域名不会授予服务的访问权限。
3. 如果使用网络密钥进行身份验证，请确认其**允许的域名**包含目标域名，并确认请求通过 443 端口使用 HTTPS。
4. 在 Enterprise 工作空间中，请管理员同时检查适用的[智能体安全](../enterprise/agent-security.md)要求和环境设置。

保存所有配置更改，并在配置环境期间测试请求。发布或重新发布环境，然后在新任务中验证访问是否正常。

<a name="section-29"></a>

### 缺少必填值或无法使用该值

请检查是否已在环境配置中的正确位置添加该值：

- **环境变量：** 适用于程序需要直接读取的值，例如 `APP_MODE=development`。
- **HTTP 密钥：** 适用于发送给允许访问的 HTTPS 服务的凭据，例如私有注册表令牌。程序收到的是占位符，代理会在匹配的请求中将占位符替换为凭据。如果程序需要读取原始值，请将其添加到**环境变量**中。

如果使用个人值，请检查其**键**是否与环境请求的键匹配，并确认**适用于**的范围包含该环境。为特定环境设置的值优先于通用默认值。

有关设置步骤，请参阅[环境变量和网络密钥](cloud-environments.md#configure-environment-variables-and-network-secrets)。

<a name="section-30"></a>

### VPN 已连接，但无法访问 HTTP 或 HTTPS 服务

1. 确认客户端使用环境中配置的 HTTP/HTTPS 代理。使用 `curl` 测试时，请省略 `--noproxy`，以便请求通过该代理发送。
2. 对于 Tailscale 目标，请检查 VPN 的路由和访问规则。对于公共互联网目标，请检查环境允许的域名。
3. 如果可以通过 IP 地址访问服务，但无法通过主机名访问，请检查 Tailscale DNS 设置。对于公司内部域名，请确认分流 DNS 指向正确的 DNS 服务器，并且可以通过您的 Tailscale 网络访问该服务器。使用服务的完全限定主机名，并确认它能解析为 IPv4 地址。

有关连接配置，请参阅[专用网络连接](cloud-environments.md#private-networking-vpn)。

<a name="section-31"></a>

### 任务无法使用某个环境或其更新

在**设置** > **Codex 云端** > **环境**中检查该环境。如果环境带有**未发布**标记，请完成配置并选择**发布**，使任务可以使用该环境。

要更改已发布的环境，请打开该环境的**编辑**界面，让 Codex 准备并测试更改，然后选择**重新发布**。从更新后的环境启动新任务即可使用新配置。现有任务会保留各自的工作状态。

---

[全书目录](../../CATALOG.md) · [上一章 · NFS 主目录](network-file-systems.md) · [下一章 · 旧版云环境](cloud-environment.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/environments/cloud-environments)
