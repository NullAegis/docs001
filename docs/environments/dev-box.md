# 远程开发机

[全书目录](../../CATALOG.md) · [上一章 · 远程连接](../remote-connections.md) · [下一章 · NFS 主目录](network-file-systems.md)

<details>
<summary>本章目录</summary>

- [示例：Amazon EC2](#section-1)
- [可选后续步骤：计算机使用和 EC2 设置技能](#section-11)

</details>

您可以在自己的计算机上使用桌面应用，同时在远程 Linux 开发主机上运行 Codex。开发主机为代码仓库、依赖项和测试提供持久环境。Codex 的远程 App Server 和工具在主机上运行，推理由您配置的模型服务负责。

如果项目需要专用计算资源、Linux 环境或访问私有网络中的资源，可以使用开发主机。请根据构建和测试的需要选择主机资源。如果推理由远程服务托管，主机就无需配备 GPU 来运行模型。

如需使用 OpenAI 托管的执行环境，请参阅 [Codex 云端环境](cloud-environments.md)。

<a name="section-1"></a>

## 示例：Amazon EC2

本示例将设置一个私有 Amazon EC2 实例，通过 NAT 网关出站访问互联网，并通过 AWS Systems Manager Session Manager 建立 SSH 连接。您负责管理实例并承担运行费用。本示例中的资源预置和网络设置仅适用于 AWS。

<a name="section-2"></a>

### 开始之前

请准备好以下各项：

- 获准用于开发主机的 AWS 账户和区域。
- 一个支持 DNS 解析且具有获准的出站 HTTPS 路径的私有子网。在本指南中，该子网通过单独出口子网中的公有 NAT 网关转发出站 IPv4 流量。如果需要新建网络，请先按照 [AWS NAT 网关设置指南](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-scenarios.html)进行配置。
- 通过获准的身份验证方式访问 Codex 的权限，例如使用 ChatGPT 登录、OpenAI API 密钥或受支持的模型提供商。
- 在运行桌面应用的计算机上安装 AWS CLI 和 Session Manager 插件，并准备好有权连接到该实例的 AWS 身份。
- 最新版桌面应用，以及项目在 Linux 上所需的工具。

分别配置开发者的 AWS 身份和实例角色：

| 身份 | 所需权限 |
| --- | --- |
| 本机上的开发者 | 有权启动和管理与目标实例的 Session Manager 连接，包括使用 `AWS-StartSSHSession` 文档的权限。 |
| EC2 实例角色 | 有权连接 Systems Manager。仅当所选工作负载或模型提供商需要时，才添加其他 AWS 权限。 |

使用附有 `AmazonSSMManagedInstanceCore` 策略的实例角色。仅为工作负载所需的 AWS 资源添加权限。此实例角色与 Codex 身份验证相互独立。如果选择 Amazon Bedrock 进行推理，请按照其[设置指南](../amazon-bedrock.md)配置所需的 AWS 权限。

<a name="section-3"></a>

### 架构

> Illustration: 在此 Amazon EC2 示例中，您计算机上的桌面应用通过 AWS Systems Manager Session Manager 建立连接。私有 EC2 主机上的 SSM Agent 通过 NAT 网关和互联网网关向外连接到所在区域的 Session Manager 服务，该服务位于 VPC 外部。EC2 主机存储代码仓库并运行 Codex 工具，没有公有地址，使用加密的 EBS 存储。私有子网的路由表指向单独出口子网中的 NAT 网关，出口子网的路由表指向互联网网关。任务上下文也通过同一条出站路径经 TLS 传输至配置的模型服务。NAT 网关的公有弹性 IP 地址始终不会分配给 EC2，出口子网中也没有运行 EC2 开发主机。

桌面应用提供操作界面。Codex 的远程 App Server 和工具在 EC2 上运行。代码仓库文件保存在实例上，Codex 将任务上下文发送到配置的模型服务进行推理。

开发主机没有公有 IP 地址。出站 IPv4 流量使用 NAT 网关的弹性 IP 地址，该地址不会分配给 EC2。Session Manager 通过出站连接传输 SSH 流量，因此开发主机无需入站 SSH 规则。“私有”描述的是主机对外部网络的暴露情况，此架构仍会通过 NAT 访问公有服务端点。数据处理方式和推理位置取决于所选模型服务和账户配置。

<a name="section-4"></a>

### 启动实例

在 EC2 控制台中，将实例启动到获准的私有子网中。以下设置可作为起点，请根据项目需要选择实例规格和存储容量。

| 设置 | 配置 |
| --- | --- |
| 操作系统 | Amazon Linux 2023，`x86_64`。 |
| 实例类型 | 按需 `t3.xlarge` 实例。如果构建需要持续占用 CPU，请检查 CPU 积分设置。 |
| 根卷 | 50 GiB 的 gp3 卷，启用加密。 |
| 公有地址 | 禁用公有 IPv4 地址分配。不要分配公有 IPv6 地址或弹性 IP 地址。 |
| 安全组 | 不设入站规则。允许 Systems Manager、Codex 身份验证、配置的模型服务和开发工具所需的出站 HTTPS 流量。 |
| 实例配置文件 | 使用已审核的 Systems Manager 角色，仅在工作负载需要时添加权限。 |
| 实例元数据 | 要求使用 IMDSv2。 |
| 关机行为 | 停止。 |

选择一个 SSH 密钥对，并将私钥保存在自己的计算机上。根据数据保留要求，决定是否启用终止保护，以及是否在实例终止时删除根卷。不要将凭证写入实例的用户数据。

Amazon Linux 默认账户 `ec2-user` 可以使用 `sudo`。即使启用 IMDSv2，主机上的进程仍可能通过实例元数据获取实例角色的凭证。如果工作负载需要更强的隔离，请使用受限的执行账户，缩小权限范围，并使用该账户验证连接。

<a name="section-5"></a>

### 验证已保存的配置

打开已启动实例的详情，检查保存的资源配置：

1. 确认实例使用预期的 VPC 和私有子网。检查对子网实际生效的路由表。如果没有显式关联，请检查子网默认关联的主路由表。其默认 IPv4 路由必须指向获准的 NAT 网关。
2. 确认实例没有公有 IPv4 地址、公有 IPv6 地址或弹性 IP 地址。
3. 检查实例关联的每个安全组。即使开发主机的安全组没有入站规则，其他已关联安全组的规则仍可能允许入站访问。自动化流程可能在最初的启动检查之后关联其他安全组，因此请在组织的资源预置流程完成后、建立连接之前再次检查。
4. 确认实例配置文件和 IMDSv2 设置，并确认根卷已加密。
5. 确认 Systems Manager 显示实例已在线，且 SSH 服务 `sshd` 正在运行。

如果组织的自动化流程关联了带有入站规则的托管安全组，请在使用主机前与网络负责人一同检查这些规则允许的来源和协议。未经相应负责人的授权，不要为解决配置不匹配问题而更改共享安全组或路由表。

有关连接要求，请参阅 [Session Manager 先决条件](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-prerequisites.html)。

<a name="section-6"></a>

### 配置通过 Session Manager 建立的 SSH 连接

在自己的计算机上，验证本地工具以及准备用于 Session Manager 的 AWS 配置：

```bash snippet=setup reason="Check local tools and the AWS identity used by the SSH proxy"
aws --version
session-manager-plugin --version
aws sts get-caller-identity --profile devbox-admin --region us-east-1
```

确认返回的账户是获准使用的 AWS 账户。在浏览器中登录 AWS 控制台不会让独立的 CLI 环境获得身份验证。在 SSH 配置中使用刚刚验证的同一份 AWS 配置。它对应的身份可以与 EC2 上用于推理的身份不同。

在 `~/.ssh/config` 中为主机添加一个明确的别名。本例中的本地 AWS 配置名为 `devbox-admin`，私钥位于 `~/.ssh/codex-devbox.pem`。从已核实的 EC2 实例详情中获取实例 ID 和区域。

```ssh-config snippet=configuration reason="OpenSSH host configuration for SSH over Session Manager"
Host codex-devbox
    HostName i-0123456789abcdef0
    User ec2-user
    IdentityFile ~/.ssh/codex-devbox.pem
    IdentitiesOnly yes
    ProxyCommand aws ssm start-session --profile devbox-admin --region us-east-1 --target %h --document-name AWS-StartSSHSession --parameters portNumber=%p
```

运行 `chmod 400 ~/.ssh/codex-devbox.pem`，仅允许所有者读取私钥。运行 `chmod 600 ~/.ssh/config`，仅允许所有者读写配置文件。使用 `ssh -G codex-devbox` 查看解析后的设置。

如果桌面应用找不到 AWS CLI 或 Session Manager 插件，请在 `ProxyCommand` 中使用 AWS CLI 的绝对路径，并确保 `PATH` 包含插件目录。不要将凭证写入 SSH 配置。

首次接受 SSH 主机密钥之前，请先打开可信的 Session Manager shell，运行 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`。将得到的 SHA256 指纹与本机运行 `ssh codex-devbox` 时提示中显示的指纹进行比对。如果两者不同，请停止连接。

连接后，运行 `whoami`。在此配置下，预期输出为 `ec2-user`。浏览器中的 Session Manager shell 可能使用另一个账户 `ssm-user`。有关传输方式和 IAM 的详细信息，请参阅 [AWS 关于通过 Session Manager 建立 SSH 连接的指南](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-getting-started-enable-ssh-connections.html)。

<a name="section-7"></a>

### 在 EC2 上安装和配置 Codex

在 EC2 上安装 Git 和 Codex CLI：

```bash snippet=setup reason="Install Git and the official Codex CLI on the EC2 host"
sudo dnf install -y git
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

以 `ec2-user` 身份运行 Codex 安装程序，不要使用 `sudo`。按需安装项目所用的语言运行时和构建工具。在新打开的登录 shell 中验证安装结果：

```bash snippet=setup reason="Verify that a fresh remote login shell can find the installed tools"
command -v codex
codex --version
git --version
```

桌面应用通过远程用户的登录 shell 启动 App Server。

在 EC2 上使用获准的方式完成 Codex 身份验证。要在无图形界面的主机上使用 ChatGPT 登录，请运行：

```bash snippet=setup reason="Start user-operated device-code authentication on the remote host"
codex login --device-auth
```

您的账户或工作空间必须允许使用设备代码进行身份验证。如果相关策略禁止使用设备代码，请改用常规的浏览器登录方式，通过 SSH 转发 localhost 回调。在运行浏览器的计算机上打开一个新的 SSH 会话：

```bash snippet=setup reason="Forward the remote browser sign-in callback over a loopback-only SSH tunnel"
ssh -L 127.0.0.1:1455:localhost:1455 codex-devbox
```

在该 SSH 会话中运行 `codex login`，然后在本地浏览器中打开命令输出的登录地址。回调通过 SSH 传输，因此 EC2 无需在公网上监听，也无需添加入站规则。有关使用 API 密钥登录以及其他受支持的方式，请参阅[身份验证指南](../auth.md)。

将凭证保存在目标远程用户的凭证存储区或获准的环境中。不要从其他主机复制 Codex 身份验证缓存。如果选择 Amazon Bedrock，请按照 [Bedrock 设置指南](../amazon-bedrock.md)配置 AWS 凭证、模型访问权限和区域。使用 EC2 开发主机无需启用 Bedrock。

启动新的 CLI 会话，打开 `/status`，确认身份验证方式、模型提供商和模型均符合预期。发送一条简短的测试提示词。仅凭成功回复无法确定是哪个账户或提供商处理了请求，还需检查客户端状态。

<a name="section-8"></a>

### 连接桌面应用并验证远程执行

在桌面应用中打开**设置 > 连接 > SSH**，添加或启用 `codex-devbox`，然后选择远程主机上的项目文件夹。首次检查时，请创建一个空文件夹，例如 `/home/ec2-user/codex-smoke`。

为该文件夹新建聊天，并输入以下提示词：

```text snippet=reference reason="A prompt for a scoped read-only remote connection check"
仅使用以下命令执行只读连接检查：
pwd
id -un
codex --version
git --version

报告各命令的输出。不要更改文件、发起网络请求，也不要查看凭证或实例元数据。
```

预期输出依次为所选的远程目录、`ec2-user`、已安装的 Codex 和 Git 的版本号。确认远程会话使用的模型提供商和模型。然后使用实际代码仓库获准的身份验证方式选择或克隆该仓库，在限定范围内完成一项更改，运行相关测试并检查差异。

有关远程项目的一般使用方式，请参阅[连接到 SSH 主机](../remote-connections.md#connect-to-an-ssh-host)。

<a name="section-9"></a>

### 故障排查

| 现象 | 检查事项 |
| --- | --- |
| Session Manager 无法连接。 | 检查实例角色、SSM Agent 状态、DNS、NAT 路由、出站 HTTPS 连接以及开发者的会话权限。 |
| 终端中的 SSH 连接正常，但桌面应用无法连接。 | 检查具体的主机别名、AWS 配置、可执行文件的绝对路径、包含插件目录的 `PATH`，以及远程登录 shell 中是否可使用 `codex`。 |
| 会话显示当前用户为 `ssm-user`。 | 确认当前处于 SSH 会话中，且主机别名解析出的 Linux 用户符合预期。 |
| Codex 身份验证或模型请求失败。 | 检查所选的身份验证方式、账户访问权限、模型提供商和模型，并确认远程主机上的凭证可用、出站连接正常。按照身份验证指南中与您的登录方式对应的说明操作。 |
| 构建或依赖项下载失败。 | 在扩大权限范围之前，先检查已安装的工具、存储空间、DNS、软件包注册表访问权限和获准的出站流量控制设置。 |

<a name="section-10"></a>

### 停止或移除开发主机

不需要实例的计算资源时，可以停止实例。停止实例会保留 EBS 卷，也会保留 NAT 网关及其公有 IPv4 地址。估算费用时，请计入保留的存储、NAT 网关运行时间和数据处理、公有 IPv4 地址、数据传输，以及所选模型服务可能收取的使用费。请参阅 [NAT 网关定价](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html)。

终止实例前，请保存需要保留的代码仓库更改和数据，并检查哪些卷会随实例终止而删除。确认没有其他工作负载使用专用网络资源后，再移除这些资源。清理共享资源时，请与相应负责人协调。

<a name="section-11"></a>

## 可选后续步骤：计算机使用和 EC2 设置技能

手动连接成功后，如果桌面客户端支持[计算机使用](../computer-use.md)，下次设置实例时可以使用此功能辅助检查 AWS 控制台。请亲自完成登录和 MFA，并将私钥保存在自己的计算机上。

下载 [EC2 设置技能包](https://cdn.openai.com/devhub/docs/codex/ec2-private-codex-devbox.zip)，并将其解压到 `~/.agents/skills/` 下。确保 `references` 文件夹与 `private-ec2-development-host/SKILL.md` 位于同一目录中。下次设置实例时，新建 Codex 聊天并调用 `$private-ec2-development-host`，即可获得设置指导。有关技能发现和自定义的说明，请参阅[构建技能](../build-skills.md)。

即使不使用计算机使用功能或该技能，也可以通过 SSH 使用 Codex 桌面项目。

---

[全书目录](../../CATALOG.md) · [上一章 · 远程连接](../remote-connections.md) · [下一章 · NFS 主目录](network-file-systems.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/environments/dev-box)
