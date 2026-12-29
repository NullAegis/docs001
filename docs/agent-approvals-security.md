# 审批与安全

[全书目录](../CATALOG.md) · [上一章 · 配置项参考](config-file/config-reference.md) · [下一章 · 权限配置](permissions.md)

<details>
<summary>本章目录</summary>

- [从已停用的 `untrusted` 审批策略迁移](#section-1)
- [沙盒与审批](#section-2)
- [安全监控与任务暂停](#section-3)
- [网络访问<ElevatedRiskBadge class="ml-2"></ElevatedRiskBadge>](#section-4)
- [默认设置与建议](#section-11)
- [操作系统级沙盒](#section-18)
- [版本控制](#section-20)
- [监控与遥测](#section-21)
- [托管配置](#section-26)

</details>

Codex 有助于保护您的代码和数据，并降低滥用风险。

本页介绍如何安全地运行 Codex，涵盖沙盒、审批和网络访问。如果您想了解用于扫描已连接的 GitHub 代码仓库的产品 Codex Security，请参阅 [Codex Security](security.md)。

默认情况下，智能体在网络访问关闭的状态下运行。在本地，Codex 使用由操作系统强制实施的沙盒，限制对文件和网络资源的访问。您的审批设置决定 Codex 何时需要获得许可，以及由谁审查请求。

要了解沙盒在 ChatGPT 桌面应用、Codex CLI 和 IDE 扩展程序中的基本工作原理，请参阅[沙盒](sandboxing.md)。有关更全面的企业安全概述，请参阅 [Codex 安全白皮书](https://trust.openai.com/?itemUid=382f924d-54f3-43a8-a9df-c39e6c959958&source=click)。

<a name="section-1"></a>

## 从已停用的 `untrusted` 审批策略迁移

Codex 和 ChatGPT 均不再支持 `approval_policy = "untrusted"`。这项设置可能导致任一客户端无法启动。请从用户或项目配置、配置档案文件、启动脚本和托管默认设置中移除该设置。如需以只读方式交互使用，请采用以下配置：

```toml
sandbox_mode = "read-only"
approval_policy = "on-request"
```

或者运行 `codex --sandbox read-only --ask-for-approval on-request`。

使用 `on-request` 时，沙盒允许的命令无需审批即可运行，可以读取有权访问的文件，并在网络访问已启用时使用网络。

如需保留更严格的命令审批规则，请省略显式的 `approval_policy` 设置，并在用户级 `~/.codex/config.toml` 中添加项目条目：

```toml
[projects."/path/to/project"]
trust_level = "untrusted"
```

这样，除非执行策略中的规则允许，否则命令都需要审批。此设置还会禁用项目本地配置。显式设置 `on-request` 会覆盖根据项目设置确定的审批策略。要允许使用该项目策略，托管设置 `allowed_approval_policies` 必须包含 `untrusted`。

<a name="section-2"></a>

## 沙盒与审批

通过工作云端访问本地计算机时，本地执行和云端执行分别使用各自的策略：

- **云端执行：** 工作模式的云端容器使用现有的工作云端策略。
- **本地执行：** 已连接的计算机受本地执行要求约束。MDM 和旧版托管设备要求的优先级高于智能体安全要求，后者又优先于设备的系统要求文件。

对于具有本地访问权限的工作模式以及 dot，启用托管策略后，受支持的全局策略会应用于共享的云端编排器。工作模式的云端容器和 dot 的云端计算机分别使用各自的执行配置和要求。请分别测试本地和云端控制措施。在“全局”设置中配置编排器的控制项，包括审批和网页搜索。如果有用于设置审批策略、审批请求审查者和网页搜索模式的控制项，请使用这些控制项。其他受支持的字段请使用 TOML 配置。在将 Codex 示例用于通过工作云端访问本地计算机的场景之前，请在[配置参考](config-file/config-reference.md)中查看字段列表和执行范围。

在桌面端、网页端和移动端之间切换不会授予访问另一台计算机的权限。在启用同步或扩大访问范围之前，请检查智能体安全基线，并在每个执行环境中分别测试一项允许的操作和一项被阻止的操作。请参阅[托管配置](enterprise/managed-configuration.md)。

Codex 的安全控制分为相互配合的两层：

- **沙盒模式**决定 Codex 在执行模型生成的命令时可以执行哪些操作，例如可以写入哪些位置，以及能否访问网络。
- **审批策略**决定 Codex 在运行命令、访问网络或在沙盒外执行操作时，何时需要获得批准。您可以自行审查请求，也可以对符合条件的请求使用[自动审查](agent-approvals-security.md#automatic-approval-reviews)。

Codex 使用的沙盒模式取决于运行位置：

- **[Codex 云端（旧版）](environments/cloud-environment.md)** 在由 OpenAI 管理的隔离容器中运行，无法访问您的主机系统或无关数据。运行过程分为两个阶段。设置阶段先运行，可以访问网络以安装指定的依赖项。随后进入智能体阶段，除非您为该环境启用了互联网访问，否则默认离线运行。为云端环境配置的密钥仅在设置阶段可用，并会在智能体阶段开始前移除。
- **当前版本的 Codex 云端**在设置和执行任务期间处理凭据的方式见[环境变量和网络密钥](environments/cloud-environments.md#environment-variables-and-secrets)。
- **Codex CLI / IDE 扩展程序**通过操作系统强制实施沙盒策略。默认情况下，网络访问关闭，写入权限仅限于当前工作空间。您可以根据可接受的风险配置沙盒、审批策略和网络设置。

使用 `Auto` 预设（例如 `--sandbox workspace-write --ask-for-approval on-request`）时，Codex 可以自动在工作目录中读取文件、进行编辑和运行命令。

如果要编辑工作空间外的文件，或运行需要访问网络的命令，Codex 会请求审批。如果您只想聊天或制定计划而不做任何更改，可以切换到 `read-only`（只读）模式，方法是运行 `/permissions` 命令。

即使某项操作不涉及 shell 命令或文件更改，只要应用（连接器）工具声明其调用会产生副作用，Codex 也可以请求审批。如果应用或 MCP 工具声明了破坏性操作注解，破坏性工具调用始终需要审批，除非该工具也声明了读取注解，因为读取注解优先。

<a name="section-3"></a>

## 安全监控与任务暂停

GPT-6 Astra 在 Codex 和 ChatGPT 中提供安全监控。监控异步运行，如果检测到模型行为可能不安全，可以暂停任务。任务暂停时，触发暂停的活动可能已经发生。安全监控不能替代沙盒、权限控制或对结果的审查。

如果任务暂停，请阅读通知，并在有监控结果可供查看时仔细检查。只有确认任务可以安全继续后，才恢复任务。如果通知显示任务已结束，或未提供恢复选项，您就无法从当前界面恢复任务。

| GPT-6 Astra 的使用界面和数据控制设置 | 监控结果与任务恢复 |
| -------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 支持查看监控结果并恢复任务的 Codex 和 ChatGPT 客户端，且未启用此表列出的数据控制设置 | 恢复任务前请查看监控结果。 |
| Codex CLI 和移动端 | 无法查看完整的监控结果或恢复任务。任务结束。 |
| 零数据保留、修改版滥用监控或数据存储驻留地在美国境外 | 无法查看完整的监控结果或恢复任务。任务结束。 |

安全监控评估模型在任务执行期间的行为。[审批请求自动审查](sandboxing/auto-review.md)则在需要审批的操作执行前逐项评估。即使某项操作已通过自动审查，监控仍可能在之后暂停该操作所属的任务。

<a name="section-4"></a>

## 网络访问<ElevatedRiskBadge class="ml-2"></ElevatedRiskBadge>

有关当前版本 Codex 云端的网络设置，请参阅[连接到服务](environments/cloud-environments.md#connect-to-services)。如果使用 Codex 云端（旧版），请参阅[智能体互联网访问](cloud/internet-access.md)，了解如何启用完整的互联网访问权限或配置域名允许列表。

在 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序中，默认的 `workspace-write` 沙盒模式会关闭网络访问，除非您在配置中启用它：

```toml
[sandbox_workspace_write]
network_access = true
```

<a name="section-5"></a>

### 网络隔离

在支持此功能的托管 Codex 云端执行路径上，智能体安全要求限制命令的网络访问。Codex 云端环境的互联网设置单独生效。即使智能体安全要求允许某个域名，云端环境的互联网设置仍可限制对该域名的访问。这些针对命令的网络控制措施本身不会禁用托管的网页搜索、应用或 MCP。ChatGPT 云端单独管理功能权限，不会继承这些智能体安全要求。

托管的命令网络允许列表适用于使用托管代理的命令。如果策略允许完全提升沙盒权限，并且该请求已获批准，此次执行就可以绕过命令代理。授予有限的网络访问权限与完全提升沙盒权限适用不同的权限范围。请根据预期的安全边界配置强制执行的审批和沙盒要求，并分别测试普通命令和提升权限后运行的命令。请参阅[托管配置](enterprise/managed-configuration.md#configure-network-access-requirements)。

网络访问通过目标地址规则控制，这些规则适用于命令启动的脚本、程序和子进程。在命令已能访问网络的情况下，启用 `network_proxy` 功能即可按照您配置的网络策略限制这些流量。仅添加域名规则不会启用代理。

```toml
[features.network_proxy]
enabled = true
domains = { "api.openai.com" = "allow", "example.com" = "deny" }
```

对于一次性 CLI 会话，如果只需启用或关闭该功能，请使用布尔值简写形式。如果还要设置策略选项，请使用表形式：

```bash
codex \
  -c 'features.network_proxy=true' \
  -c 'sandbox_workspace_write.network_access=true'

codex \
  -c 'features.network_proxy.enabled=true' \
  -c 'features.network_proxy.domains={ "api.openai.com" = "allow", "example.com" = "deny" }' \
  -c 'sandbox_workspace_write.network_access=true'
```

此功能决定如何对已启用的网络访问实施限制，本身不授予网络访问权限。请使用 `sandbox_workspace_write.network_access` 决定 `workspace-write` 配置下的命令能否访问网络：

- 网络关闭，`network_proxy` 开启：网络仍然关闭，此功能不生效。
- 网络开启，`network_proxy` 关闭：网络保持开启，命令可以直接访问外部网络，出站流量不受限制。
- 网络开启，`network_proxy` 开启：网络保持开启，出站流量受所配置的网络策略约束。

代理功能也适用于[权限配置档案](permissions.md#network-permissions)。配置档案中的 `network.enabled = true` 授予命令网络访问权限，而 `features.network_proxy = true` 则让代理强制执行该配置档案中的域名规则：

```toml
default_permissions = "project-edit"

[features]
network_proxy = true

[permissions.project-edit]
extends = ":workspace"

[permissions.project-edit.network]
enabled = true

[permissions.project-edit.network.domains]
"api.openai.com" = "allow"
```

如果在此示例中省略代理功能设置，命令将直接访问网络，针对 `api.openai.com` 的允许规则不会限制命令可访问的目标地址。

管理员管理的 `experimental_network` 要求独立于用户侧的功能开关。这些要求可以在未启用 `features.network_proxy` 的情况下配置并启动沙盒网络，但如果当前沙盒关闭了网络访问，它们不会开启网络访问。请参阅[托管配置](enterprise/managed-configuration.md#configure-network-access-requirements)，了解管理员侧 `requirements.toml` 的配置结构。

<a name="section-6"></a>

#### 网络策略

域名规则以允许列表为基础：

- 精确指定的主机名仅匹配该主机本身。
- `*.example.com` 匹配 `api.example.com` 等子域名，但不匹配 `example.com`。
- `**.example.com` 同时匹配域名本身及其子域名。
- 全局 `*` 允许规则匹配所有未被拒绝的公网主机。请将 `*` 视为广泛的网络访问授权，并尽可能使用范围更明确的规则。
- `deny` 始终优先于 `allow`，全局 `*` 仅适用于允许规则。

<a name="section-7"></a>

#### 本地和专用网络目标地址

默认设置 `allow_local_binding = false` 会阻止访问环回地址、链路本地地址和专用网络地址：

- 如果命令需要访问一个本地目标，请添加允许规则，明确指定该本地 IP 地址的字面值或 `localhost`。
- 只有在您确实希望扩大本地或专用网络访问范围时，才设置 `allow_local_binding = true`。
- 通配符规则不能作为明确指定的本地例外。
- 如果主机名解析为本地或专用 IP 地址，即使该主机名匹配允许列表，访问仍会被阻止。

<a name="section-8"></a>

#### DNS 重绑定防护

在允许访问某个主机名之前，Codex 会尽力检查 DNS 解析结果和 IP 地址类别：

- 如果查询失败或超时，访问会被阻止。
- 如果主机名解析为非公网地址，访问会被阻止。
- 这项检查可以降低 DNS 重绑定风险，但无法彻底消除风险。要完全防止重绑定，需要在传输层固定使用已解析的 IP 地址。

如果您需要防范恶意 DNS，还应在更底层实施出站流量控制。

<a name="section-9"></a>

#### 危险设置

以下两项设置用于主动扩大信任边界：

- `dangerously_allow_non_loopback_proxy = true` 可能使代理监听端点可从环回接口以外访问。
- `dangerously_allow_all_unix_sockets = true` 会绕过 Unix 套接字允许列表。

请仅在严格受控的环境中使用这些设置。启用 Unix 套接字代理后，即使请求绑定非环回地址，监听端点也仍仅限于环回接口，以免沙盒网络成为远程访问本地守护进程的通道。

`network_proxy` 默认关闭。启用后，各项设置如下：

| 设置 | 默认值 | 行为 |
| -------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `enabled` | `false` | 仅在命令已能访问网络时启动沙盒网络。 |
| `domains` | 未设置 | 使用允许列表，在添加 `allow` 规则前不允许访问任何外部目标。支持精确主机名、限定范围的通配符和全局 `*` 允许规则。`deny` 始终优先。 |
| `unix_sockets` | 未设置 | 在添加明确的 `allow` 规则前，不允许访问任何 Unix 套接字目标。 |
| `allow_local_binding` | `false` | 阻止访问本地和专用网络目标，除非您添加明确指定本地 IP 地址字面值或 `localhost` 的允许规则，或明确启用更广泛的本地和专用网络访问权限。 |
| `enable_socks5` | `true` | 在策略允许时提供 SOCKS5 支持。 |
| `enable_socks5_udp` | `true` | 在 SOCKS5 可用时允许通过 SOCKS5 传输 UDP。 |
| `allow_upstream_proxy` | `true` | 允许沙盒网络使用环境中设置的上游代理。 |
| `dangerously_allow_non_loopback_proxy` | `false` | 监听端点仅绑定到环回接口，除非您主动将其开放给 localhost 以外的地址。 |
| `dangerously_allow_all_unix_sockets` | `false` | Unix 套接字访问受允许列表限制，除非您主动绕过这项保护。 |

<a name="section-10"></a>

### 不经过命令网络代理的流量

网络代理会过滤本地命令沙盒中运行的脚本、程序和子进程产生的流量。它不会过滤网页搜索、应用或连接器工具调用、MCP 服务器连接、浏览器或计算机使用活动、Codex 云任务，也不会过滤客户端发出的模型请求和身份验证请求。这些功能各自使用独立的服务连接、功能设置、工作空间策略或环境控制措施。

浏览器工具在访问某个源之前，会单独检查托管的网络拒绝规则，以及仅允许访问所列目标的允许列表。浏览器的源策略可以进一步限制站点访问、上传、下载和开发者工具。请参阅[托管浏览器控制](enterprise/managed-configuration.md#control-browser-and-computer-use)。

对于受托管策略约束的用户，请将命令网络策略与其他控制措施配合使用，例如 `allowed_web_search_modes`、已批准的 `mcp_servers`，以及针对应用、插件、浏览器或计算机使用的功能要求。请参阅[托管配置](enterprise/managed-configuration.md)。

您也可以单独控制[网页搜索工具](https://platform.openai.com/docs/guides/tools-web-search)，无需向启动的命令授予完整的网络访问权限。Codex 默认使用网页搜索缓存获取结果。该缓存是 OpenAI 维护的网页搜索结果索引，因此缓存模式返回已编入索引的结果，无需实时抓取页面。这可以降低实时网页中的任意内容带来的提示词注入风险。请将网页搜索结果视为不可信内容。如果您使用 `--yolo` 或其他[授予完全访问权限的沙盒设置](agent-approvals-security.md#common-sandbox-and-approval-combinations)，网页搜索默认返回实时结果。使用 `--search` 或设置 `web_search = "live"` 可允许实时浏览，设为 `"disabled"` 可关闭该工具：

```toml
web_search = "cached"  # default
# web_search = "disabled"
# web_search = "live"  # same as --search
```

如果需要由搜索索引限制对外部网页的访问，请设置 `web_search = "indexed"`。在 Codex 中启用网络访问或网页搜索时请谨慎。提示词注入可能导致智能体获取并遵循不可信的指令。

<a name="section-11"></a>

## 默认设置与建议

- 启动时，Codex 会检测文件夹是否纳入版本控制，并据此推荐设置：
  - 已纳入版本控制的文件夹：`Auto`（工作空间可写，按需请求审批）
  - 未纳入版本控制的文件夹：`read-only`
- 根据您的设置，Codex 也可能以 `read-only` 模式启动，直到您明确将工作目录设为受信任，例如通过初始设置提示或 `/permissions` 命令。
- 工作空间包含当前目录以及 `/tmp` 等临时目录。使用 `/status` 命令可查看工作空间包含哪些目录。
- 如需采用默认设置，请运行 `codex`。
- 您也可以显式指定这些设置：
  - `codex --sandbox workspace-write --ask-for-approval on-request`
  - `codex --sandbox read-only --ask-for-approval on-request`

<a name="section-12"></a>

### 可写根目录中的受保护路径

在默认的 `workspace-write` 沙盒策略下，可写根目录仍包含受保护的路径：

- 无论 `<writable_root>/.git` 是目录还是文件，都受只读保护。
- 如果 `<writable_root>/.git` 是指针文件（`gitdir: ...`），它指向的实际 Git 目录路径也受只读保护。
- 如果 `<writable_root>/.agents` 作为目录存在，则受只读保护。
- 如果 `<writable_root>/.codex` 作为目录存在，则受只读保护。
- 如果 `<writable_root>/.aws` 作为目录存在，则受只读保护。
- 保护规则递归生效，因此这些路径下的所有内容均为只读。

<a name="section-13"></a>

### 运行时禁用审批提示

您可以使用 `--ask-for-approval never` 或其简写 `-a never` 禁用审批提示。

此选项适用于所有 `--sandbox` 模式，因此您仍可控制 Codex 的自主操作范围。Codex 会在您设置的限制内尽力完成任务。

如果您需要 Codex 在不显示审批提示的情况下读取文件、进行编辑并运行可访问网络的命令，请使用 `--sandbox danger-full-access`（或 `--dangerously-bypass-approvals-and-sandbox` 标志）。请谨慎使用此设置。

如果需要折中方案，`approval_policy = { granular = { ... } }` 可让您保留特定类别的交互式审批提示，同时自动拒绝其他类别的请求。细粒度策略涵盖沙盒审批、执行策略规则触发的提示、MCP 提示、`request_permissions` 提示和技能脚本审批。

<a name="section-14"></a>

### 自动审查审批请求

在 ChatGPT 桌面应用中，选择 **Approve for me** 后，符合条件的请求会交给独立的 AI 审查者处理。有关桌面应用的默认设置，请参阅[权限](permission-modes.md)。

如需自行审查请求，请选择编辑器下方的**请求审批**，或在 `config.toml` 中设置审查者。

```toml
approvals_reviewer = "user"
```

自动审查适用于交互式审批，例如使用 `approval_policy = "on-request"` 或细粒度审批策略时。设置 `approvals_reviewer = "auto_review"` 后，符合条件的审批请求会先交由审查智能体评估，再由 Codex 执行获准的操作。

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```

有关审查智能体的完整生命周期、触发条件、配置优先级和失败时的处理方式，请参阅[自动审查](sandboxing/auto-review.md)。

审查智能体可以审查在沙盒外运行命令、访问网络或使用应用和 MCP 工具的请求，也可以审查 `request_permissions` 提示。命令规则可以要求对沙盒内运行的命令进行审查。

审查策略会检查是否存在数据外泄、凭据探查、持续削弱安全防护或破坏性操作。策略允许时，低风险和中风险操作可以继续执行。策略会拒绝风险等级为“严重”的操作。高风险操作需要充分的用户授权，且不能匹配任何拒绝规则。如果 Codex 无法完成审查或解读审查结果，就不会执行该操作。Codex 会单独报告超时情况。

如需在本地或整个组织范围内替换审查策略，请参阅[自动审查配置](sandboxing/auto-review.md#configuration)。

在 ChatGPT 桌面应用中，您可以在聊天中找到相应操作，查看审查决定。例如，您可能会看到**自动审查已批准**、**自动审查已拒绝**或**自动审查已超时**。

管理员可以[设置默认审查者，或指定必须采用人工审查或自动审查](enterprise/managed-configuration.md#configure-auto-review-policy)。

<a name="section-15"></a>

### 常见的沙盒与审批组合

| 用途 | 标志或配置 | 效果 |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 自动（预设） | _无需标志_，或使用 `--sandbox workspace-write --ask-for-approval on-request` | Codex 可以在工作空间中读取文件、进行编辑和运行命令。编辑工作空间外的文件或访问网络时需要审批。 |
| 安全地只读浏览 | `--sandbox read-only --ask-for-approval on-request` | Codex 可以在只读沙盒内读取文件和运行命令。沙盒外的操作可能需要审批。 |
| 非交互式只读运行（CI） | `--sandbox read-only --ask-for-approval never` | Codex 可以在只读沙盒内读取文件和运行命令，且不会请求审批。 |
| 自动审核模式 | `--sandbox workspace-write --ask-for-approval on-request -c approvals_reviewer=auto_review` 或 `approvals_reviewer = "auto_review"` | 沙盒边界与标准的按需审批模式相同。符合条件的审批请求由自动审查处理，无需提交给用户。 |
| 危险的完全访问权限 | `--dangerously-bypass-approvals-and-sandbox`（别名：`--yolo`） | <ElevatedRiskBadge /> 无沙盒，无审批 _（不推荐）_ |

如需非交互式运行，请使用 `codex exec --sandbox workspace-write`。

<a name="section-16"></a>

#### 在 `config.toml` 中配置

有关完整的配置流程，请参阅[配置基础](config-file/config-basic.md)、[高级配置](config-file/config-advanced.md#approval-policies-and-sandbox-modes)和[配置参考](config-file/config-reference.md)。

```toml
# Interactive approvals with a read-only sandbox
approval_policy = "on-request"
sandbox_mode    = "read-only"
allow_login_shell = false # optional hardening: disallow login shells for shell-based tools

# Optional: Allow network in workspace-write mode
[sandbox_workspace_write]
network_access = true

# Optional: granular approval policy
# approval_policy = { granular = {
#   sandbox_approval = true,
#   rules = true,
#   mcp_elicitations = true,
#   request_permissions = false,
#   skill_approval = false
# } }
```

您也可以将预设保存为[配置档案文件](config-file/config-advanced.md#profiles)，再使用 `codex --profile profile-name` 选择要使用的预设：

```toml
# ~/.codex/full_auto.config.toml
approval_policy = "on-request"
sandbox_mode    = "workspace-write"
```

```toml
# ~/.codex/readonly_quiet.config.toml
approval_policy = "never"
sandbox_mode    = "read-only"
```

<a name="section-17"></a>

### 在本地测试沙盒

要查看命令在 Codex 沙盒中运行时的行为，请使用以下 Codex CLI 命令：

```bash
# macOS
codex sandbox macos [--permissions-profile <name>] [--log-denials] [COMMAND]...
# Linux
codex sandbox linux [--permissions-profile <name>] [COMMAND]...
# Windows
codex sandbox windows [--permissions-profile <name>] [COMMAND]...
```

`sandbox` 命令也可通过 `codex debug` 调用。各平台的辅助命令也有别名，例如 `codex sandbox seatbelt` 和 `codex sandbox landlock`。

<a name="section-18"></a>

## 操作系统级沙盒

Codex 实施沙盒限制的方式取决于您的操作系统：

- **macOS** 使用 Seatbelt 策略，通过 `sandbox-exec` 运行命令，并使用配置档案（`-p`）来实施您选择的 `--sandbox` 模式。在受限读取权限下启用平台默认设置时，Codex 会附加一组专门选定的 macOS 平台规则，以保持与常用工具的兼容性，同时避免全面开放 `/System`。
- **Linux** 默认结合使用 `bwrap` 和 `seccomp`。
- **Windows** 支持 [MXC](windows/windows-sandbox.md#windows-sandbox)，并保留 `elevated` 和 `unelevated` 作为旧版回退方案。在[适用于 Linux 的 Windows 子系统 2（WSL2）](windows/wsl.md)中，Codex 使用 Linux 沙盒实现。Codex 对 WSL1 的支持持续到 `0.114` 版本。从 `0.115` 开始，Linux 沙盒改用 `bwrap`，因此不再支持 WSL1。

如果您在 Windows 上使用 Codex IDE 扩展程序，可以直接使用 WSL2。请在 VS Code 设置中添加以下配置，使智能体在 WSL2 可用时始终在其中运行：

```json
{
  "chatgpt.runCodexInWindowsSubsystemForLinux": true
}
```

这样，即使主机操作系统是 Windows，IDE 扩展程序也会按照 Linux 沙盒的规则处理命令、审批和文件系统访问。详情请参阅 [WSL 指南](windows/wsl.md)。

在 Windows 上运行时，如果设备和策略支持 MXC，请在 `config.toml` 中添加以下设置，以优先使用 MXC：

```toml
[features]
prefer_mxc = true
```

请在 `windows.sandbox` 中保留一种策略允许的旧版实现作为回退方案。有关配置和兼容性限制，请参阅 [Windows 设置指南](windows/windows-sandbox.md#enable-mxc)。

在 Docker 等容器化环境中运行 Linux 时，如果主机或容器配置阻止 Codex 执行所需的命名空间操作、运行设置了 setuid 的 `bwrap` 或执行所需的 `seccomp` 操作，沙盒可能无法工作。

在这种情况下，请配置 Docker 容器，使其提供所需的隔离，然后在容器内运行 `codex`，并使用 `--sandbox danger-full-access`（或 `--dangerously-bypass-approvals-and-sandbox` 标志）。

<a name="section-19"></a>

### 在开发容器中运行 Codex

如果您的主机无法直接运行 Linux 沙盒，或您的组织已统一采用容器化开发环境，可以在开发容器中运行 Codex，由 Docker 提供外层隔离边界。此方式适用于 Visual Studio Code Dev Containers 及兼容工具。

开发容器能提供相当程度的保护，但无法防范所有攻击。如果您在容器内使用 `--sandbox danger-full-access` 或 `--dangerously-bypass-approvals-and-sandbox` 运行 Codex，恶意项目可能将开发容器内任何可访问的数据传到外部，包括 Codex 凭据。请仅对受信任的代码仓库使用这种方式，并像在其他高权限环境中一样监控 Codex 的活动。

请在容器内选择以下一种模式：

- 如果开发容器的配置档案授予了 `bwrap` 创建内层沙盒所需的权限，请保持启用 Codex 的 Linux 沙盒。
- 如果您打算以容器作为安全边界，请在容器内使用 `--sandbox danger-full-access` 运行 Codex，使其不再尝试创建第二层沙盒。

<a name="section-20"></a>

## 版本控制

将 Codex 配合版本控制工作流使用，效果最佳：

- 在功能分支上工作，并在委派任务前确认 `git status` 显示工作区干净。这样更容易单独识别和撤销 Codex 的补丁。
- 优先采用基于补丁的工作流（例如 `git diff` / `git apply`），避免直接编辑已跟踪的文件。经常提交，以便每次只回滚少量更改。
- 像审查其他 PR 一样处理 Codex 的建议。进行有针对性的验证，审查差异，并在提交消息中记录决策以供审计。

<a name="section-21"></a>

## 监控与遥测

Codex 支持通过 OpenTelemetry（OTel）主动启用监控，帮助团队审计使用情况、调查问题并满足合规要求，同时保留本地默认的安全防护。遥测默认关闭，需要在配置中显式启用。

<a name="section-22"></a>

### 概述

- Codex 默认关闭 OTel 导出，使本地运行的遥测数据保留在本地。
- 启用后，Codex 会生成结构化日志事件，记录聊天、API 请求、SSE/WebSocket 流活动、用户提示词（默认隐去内容）、工具审批决定和工具结果。
- Codex 会为导出的事件添加 `service.name`（发起方）、CLI 版本和环境标签，以区分开发、预发布和生产环境的流量。

<a name="section-23"></a>

### 启用 OTel（需主动启用）

请将 `[otel]` 配置块添加到 Codex 配置文件（通常为 `~/.codex/config.toml`），选择导出器，并指定是否记录提示词文本。

```toml
[otel]
environment = "staging"   # dev | staging | prod
exporter = "none"          # none | otlp-http | otlp-grpc
log_user_prompt = false     # redact prompt text unless policy allows
```

- `exporter = "none"` 会保持遥测采集功能开启，但不会向任何位置发送数据。
- 如需将事件发送到您自己的收集器，请选择以下一种配置：

```toml
[otel]
exporter = { otlp-http = {
  endpoint = "https://otel.example.com/v1/logs",
  protocol = "binary",
  headers = { "x-otlp-api-key" = "${OTLP_TOKEN}" }
}}
```

```toml
[otel]
exporter = { otlp-grpc = {
  endpoint = "https://otel.example.com:4317",
  headers = { "x-otlp-meta" = "abc123" }
}}
```

Codex 批量发送事件，并在关闭时发送剩余事件。Codex 仅导出其 OTel 模块生成的遥测数据。

<a name="section-24"></a>

### 事件类别

典型事件类型包括：

- `codex.conversation_starts`（模型、推理设置、沙盒和审批策略）
- `codex.api_request`（请求尝试、状态及是否成功、耗时和错误详情）
- `codex.sse_event`（流事件类型、成功或失败、耗时，以及 `response.completed` 事件中的 Token 数）
- `codex.websocket_request` 和 `codex.websocket_event`（请求耗时，以及每条消息的类型、是否成功和错误信息）
- `codex.user_prompt`（提示词长度，除非显式启用内容记录，否则会隐去内容）
- `codex.tool_decision`（批准或拒绝，以及决定来自配置还是用户）
- `codex.tool_result`（耗时、是否成功、输出片段）

相关 OTel 指标以计数器和耗时直方图成对提供，包括 `codex.api_request`、`codex.sse_event`、`codex.websocket.request`、`codex.websocket.event` 和 `codex.tool.call`，各自都有对应的 `.duration_ms` 度量工具。

如需查看完整的事件目录和配置参考，请参阅 [GitHub 上的 Codex 配置文档](https://github.com/openai/codex/blob/main/docs/config.md#otel)。

<a name="section-25"></a>

### 安全与隐私指南

- 除非策略明确允许存储提示词内容，否则请保持 `log_user_prompt = false`。提示词可能包含源代码和敏感数据。
- 仅将遥测数据发送到您控制的收集器，并根据合规要求设置保留限制和访问控制。
- 请将工具参数和输出视为敏感数据。尽可能在收集器或 SIEM 中进行脱敏处理。
- 如果您不希望 Codex 在本地保存会话记录，请检查本地数据保留设置（例如 `history.persistence` / `history.max_bytes`），确认是否会在 `CODEX_HOME` 下保留这些记录。请参阅[高级配置](config-file/config-advanced.md#history-persistence)和[配置参考](config-file/config-reference.md)。
- 如果您在关闭网络访问的情况下运行 CLI，OTel 导出的数据无法发送到收集器。要导出数据，请在 `workspace-write` 模式下允许访问 OTel 端点，或将收集器域名加入允许列表后从 Codex 云端导出。
- 定期检查事件，留意审批或沙盒设置的变更，以及意外的工具执行。

OTel 是可选功能，用于补充上述沙盒和审批防护，无法替代这些措施。

<a name="section-26"></a>

## 托管配置

企业管理员可以在[托管配置](enterprise/managed-configuration.md)中为工作空间配置 Codex 安全设置。有关设置步骤和策略详情，请参阅该页面。

---

[全书目录](../CATALOG.md) · [上一章 · 配置项参考](config-file/config-reference.md) · [下一章 · 权限配置](permissions.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/agent-approvals-security)
