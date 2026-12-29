# 权限配置

[全书目录](../CATALOG.md) · [上一章 · 审批与安全](agent-approvals-security.md) · [下一章 · 沙箱](sandboxing.md)

<details>
<summary>本章目录</summary>

- [定义并选择权限配置](#section-1)
- [扩展权限配置](#section-2)
- [配置规范](#section-3)
- [文件系统权限](#section-4)
- [网络权限](#section-6)
- [从旧版沙盒设置迁移](#section-9)
- [适用范围与执行机制](#section-10)
- [常用权限配置](#section-16)

</details>

权限配置目前处于测试阶段，仍在开发中，后续可能会调整。

权限配置不能与旧版沙盒设置叠加使用。请选择其中一套：配置 `default_permissions` 和 `[permissions]`，或配置 `sandbox_mode` / `sandbox_workspace_write`。如果任何已加载的配置文件中出现 `sandbox_mode`，或者您传入了 `--sandbox`，又或者所选配置方案设置了 `sandbox_mode`，Codex 就会使用旧版沙盒设置，忽略 `default_permissions`。

受管设置 `allowed_permission_profiles` 是个例外：它会让 Codex 使用权限配置。部署受管权限配置允许列表之前，请移除 `sandbox_mode` 和 `[sandbox_workspace_write]` 等旧版设置。如果企业分阶段部署，客户端版本不一致，可以暂时保留受管要求 `allowed_sandbox_modes` 以兼容旧版本，直到所有客户端都运行 Codex 0.138.0 或更高版本。

权限配置让您可以按最小权限原则，限制 Codex 代您运行的本地命令。每个权限配置都是一项有名称的策略，包含文件系统规则和网络规则。前者规定命令可以读取或写入哪些路径，后者规定命令可以连接到哪些目标。

在权限配置中设置 `network.enabled = true` 可以允许命令访问网络，但不会启动网络代理。要让域名规则生效，还需将 `features.network_proxy = true` 写入 `config.toml`，或使用管理员已启用的受管 `[experimental_network]` 要求。如果代理未运行，权限配置中的域名规则就无法限制命令直接访问网络。

使用权限配置可以为 Codex 提供当前聊天所需的访问权限，无需授予它对您计算机或网络的广泛访问权限。例如，只读配置允许 Codex 检查项目，但无法修改项目。允许写入的配置则可以将修改范围限定在选定的工作空间根目录内。

macOS、Linux、WSL 和原生 Windows 均支持本地权限配置。有关各平台的具体说明和限制，请参阅[适用范围与执行机制](permissions.md#section-10)。

有关当前 Codex 云端的网络设置，请参阅[连接到服务](environments/cloud-environments.md#connect-to-services)。如果您使用的是 Codex 云端（旧版），请参阅[互联网访问](cloud/internet-access.md)。

<a name="section-1"></a>

## 定义并选择权限配置

Codex 内置了三种权限配置：

- `:read-only` 将本地命令的文件访问权限限制为只读。
- `:workspace` 允许命令在当前生效的工作空间根目录和系统临时目录内写入文件。
- `:danger-full-access` 移除本地沙盒限制。仅当您明确需要如此广泛的访问权限时才应使用。

在 `[permissions.<name>]` 下创建一个有名称的权限配置，然后将顶层键 `default_permissions` 设为该名称或上述内置配置之一。在此示例中，`project-edit` 是用户定义的配置名称，并非内置值。

企业管理员可以通过受管的 `requirements.toml` 定义权限配置，并限制用户可以选择哪些配置。一旦设置了 `allowed_permission_profiles`，所有未列出的配置都将被禁用，包括未列出的内置配置，以及未来 Codex 版本新增的配置。有关推荐的受管配置方式，请参阅[控制可用的权限配置](enterprise/managed-configuration.md#control-available-permission-profiles)。

自定义权限配置涉及两项相关设置：

- `[permissions.<name>.workspace_roots]` 指定要加入该配置、作为工作空间根目录的具体目录。
- `[permissions.<name>.filesystem.":workspace_roots"]` 定义 Codex 在所有生效的工作空间根目录内应用的文件系统规则。这些根目录包括当前会话运行时的工作空间根目录，以及上面在配置中定义的根目录。

权限配置也遵循常规的分层配置机制。优先级较高的配置层可以在同名权限配置下添加或替换条目，无需重新声明整个配置。

例如，组织级配置和用户级配置可以分别扩展同一个权限配置：

```toml
# /etc/codex/config.toml
[permissions.server.workspace_roots]
"~/code/server" = true
```

```toml
# ~/.codex/config.toml
[permissions.server.workspace_roots]
"~/code/mobile-app" = true
```

启用 `server` 时，两个工作空间根目录都会纳入实际生效的权限配置。

```toml
default_permissions = "project-edit"

[features]
network_proxy = true

[permissions.project-edit.workspace_roots]
"~/code/app" = true
"~/code/shared-lib" = true

[permissions.project-edit.filesystem]
":minimal" = "read"

[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
".devcontainer" = "read"
"**/*.env" = "deny"

[permissions.project-edit.network]
enabled = true

[permissions.project-edit.network.domains]
"api.openai.com" = "allow"
"objects.githubusercontent.com" = "allow"
"*.github.com" = "allow"
"tracking.example.com" = "deny"
```

此权限配置：

- 允许读取常用开发工具运行所需的最小路径集。
- 对当前会话的工作空间根目录和配置中定义的根目录应用相同的规则。
- 将每个根目录下与 IDE 相关的设置（例如 `.devcontainer/`）保持为只读。
- 使用 glob 模式禁止访问与之匹配的环境文件。
- 仅允许符合已配置域名策略的网络访问。

在生效的权限配置中，即使较大范围的路径可读或可写，针对更小范围的拒绝规则仍然有效。例如，配置可以允许写入工作空间根目录，同时将匹配的 `.env` 路径设为 `deny`。

<a name="section-2"></a>

## 扩展权限配置

如果某个权限配置与内置配置或其他命名配置基本相同，请使用 `extends`。优先考虑扩展内置配置，这样就能沿用其基本保护措施。例如，扩展 `:workspace` 后，工作空间根目录下的 `.git`、`.agents`、`.codex` 和 `.aws` 路径仍为只读，除非您明确覆盖相应规则。只需指定一次父配置，然后仅添加或覆盖有差异的规则。

```toml
default_permissions = "project-edit"

[features]
network_proxy = true

[permissions.project-edit]
description = "Project editing with OpenAI API access."
extends = ":workspace"

[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"

[permissions.project-edit.network]
enabled = true

[permissions.project-edit.network.domains]
"api.openai.com" = "allow"
```

此配置以 `:workspace` 为基础，禁止访问匹配的 `.env` 文件，并允许向 `api.openai.com` 发送请求。权限配置可以扩展 `:read-only`、`:workspace` 或其他命名配置。它不能扩展 `:danger-full-access`。Codex 也会拒绝父配置未知或存在循环继承的配置。

<a name="section-3"></a>

## 配置规范

| 配置项 | 类型或取值 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `default_permissions` | 字符串形式的配置名称 | 无 | 指定 Codex 默认应用的权限配置。其值必须与 `[permissions]` 下的某个配置名称或 `:workspace` 等内置配置名称匹配。请显式设置此项，以确保行为可预期。只有同时明确允许 `:workspace` 和 `:read-only` 时，受管要求才能省略此项。在这种设置下，Codex 会使用旧版沙盒设置，除非受管设置 `allowed_permission_profiles` 要求使用权限配置。 |
| `[permissions.<name>]` | 表 | 无 | 定义一个有名称的权限配置。`default_permissions` 按名称选定默认配置，其他与权限配置相关的设置也使用配置名称。 |
| `permissions.<name>.description` | 字符串 | 无 | 提供便于阅读的配置说明。配置不会通过 `extends` 继承父配置的说明。 |
| `permissions.<name>.extends` | 字符串形式的配置名称 | 无 | 以另一个命名配置或内置配置 `:read-only` 或 `:workspace` 为基础。Codex 会拒绝将 `:danger-full-access` 或未知配置作为父配置，也会拒绝循环继承。 |
| `[permissions.<name>.workspace_roots]` | 表 | 无 | 添加由权限配置定义的工作空间根目录。`:workspace_roots` 文件系统规则同时适用于这些根目录和当前会话运行时的工作空间根目录。 |
| `permissions.<name>.workspace_roots."<path>"` | 布尔值 | `false` | 设为 `true` 时，将该路径加入配置的工作空间根目录集合。设为 `false` 的条目不生效。 |
| `[permissions.<name>.filesystem]` | 表 | 无 | 将文件系统路径映射到访问权限值，或映射到该路径下的子路径规则。如果文件系统表缺失或为空，文件系统访问仍受限制，且启动时会发出警告。 |
| `permissions.<name>.filesystem.glob_scan_max_depth` | 数值 | 无 | 在 Linux、WSL 和原生 Windows 上，Codex 会在沙盒启动前记录禁止读取的 glob 模式所匹配的路径。此设置限制展开这些模式时的扫描深度。值越大，启动时的扫描工作量可能越大。如需限定预展开深度，请将此值设为至少 `1`，以限制无深度上限的 `**` 模式。 |
| `[permissions.<name>.filesystem]."<path>"` | `read`、`write` 或 `deny` | 无 | 直接指定支持的路径的访问权限。`deny` 禁止访问，且优先于同等具体的 `write` 或 `read` 条目。如果当前运行时无法执行某条直接授予写权限的规则，Codex 会拒绝该规则。 |
| `[permissions.<name>.filesystem."<path>"]."<subpath>"` | `read`、`write` 或 `deny` | 无 | 指定 `<path>` 下某个子路径的访问权限。使用 `.` 表示基准路径本身。其他子路径必须是基准路径下的相对路径，且不能包含 `.` 或 `..` 路径分量。 |
| `[permissions.<name>.network]` | 表 | 无 | 配置命令的网络访问权限，以及网络代理运行时执行的策略。除非管理员管理的网络要求会启动代理，否则请启用 `features.network_proxy`。 |
| `permissions.<name>.network.enabled` | 布尔值 | `false` | 允许使用此配置的命令访问网络。此设置不会启动网络代理。如果代理未运行，命令可以直接连接网络，不受域名限制。 |
| `[permissions.<name>.network.domains]` | 表 | 无 | 将主机模式映射到 `allow` 或 `deny`。规则仅在网络代理运行时生效。如果没有 `allow` 条目，代理会阻止所有域名请求。拒绝条目优先于允许条目。 |
| `permissions.<name>.network.domains."<pattern>"` | `allow` 或 `deny` | 无 | 支持精确主机名、匹配子域名的 `*.example.com`、同时匹配根域名及其子域名的 `**.example.com`，以及仅用于允许规则的全局通配符 `*`。主机模式会经过规范化处理：去除首尾空白、转换为小写、去除末尾的点号，并去除端口号或方括号。 |
| `[permissions.<name>.network.unix_sockets]` | 表 | 无 | 指定覆盖 Unix 套接字允许列表的规则。仅用于 Docker 等本地集成。 |
| `permissions.<name>.network.unix_sockets."<path>"` | `allow` 或 `deny` | 无 | 使用 `allow` 将 Unix 套接字的绝对路径加入生效的允许列表，或使用 `deny` 拒绝该路径。被拒绝的条目不会出现在生效的允许列表中。 |
| `permissions.<name>.network.proxy_url` | URL 字符串 | `http://127.0.0.1:3128` | HTTP 代理的监听地址，供 `HTTP_PROXY`、`HTTPS_PROXY`、WebSocket 代理变量及相关工具的代理环境变量使用。 |
| `permissions.<name>.network.enable_socks5` | 布尔值 | `true` | 启用供 `ALL_PROXY` 和 FTP 代理变量使用的 SOCKS5 监听器。 |
| `permissions.<name>.network.socks_url` | URL 字符串 | `http://127.0.0.1:8081` | SOCKS5 监听地址。 |
| `permissions.<name>.network.enable_socks5_udp` | 布尔值 | `true` | 启用 SOCKS5 监听器时，允许通过 SOCKS5 使用 UDP。 |
| `permissions.<name>.network.allow_upstream_proxy` | 布尔值 | `true` | 允许网络沙盒代理在发送出站请求时遵循上游 `HTTP(S)_PROXY` 和 `ALL_PROXY` 设置。 |
| `permissions.<name>.network.allow_local_binding` | 布尔值 | `false` | 设为 `true` 时，关闭对本地网络和专用网络的访问防护。设为 `false` 时，必须将 `localhost` 或 `127.0.0.1` 等本地目标的精确字面值显式加入允许列表。解析为本地或专用 IP 地址的主机名仍会被阻止。 |
| `permissions.<name>.network.dangerously_allow_non_loopback_proxy` | 布尔值 | `false` | 允许代理监听器绑定到非回环地址。常规本地开发中请勿设置此项。 |
| `permissions.<name>.network.dangerously_allow_all_unix_sockets` | 布尔值 | `false` | 在支持 Unix 套接字代理的环境中绕过 Unix 套接字允许列表。此设置会大幅放宽本地访问限制。 |

<a name="section-4"></a>

## 文件系统权限

文件系统条目的取值为 `read`、`write` 或 `deny`：

| 访问权限 | 含义 |
| --- | --- |
| `read` | 允许命令读取该路径下的文件并列出目录内容。命令不能在该路径下创建、修改、重命名或删除文件。 |
| `write` | 允许命令读取和修改该路径下的文件。在操作系统允许的情况下，也可以创建、重命名和删除文件。 |
| `deny` | 禁止读取和写入该路径下的内容。可用于在范围较大的 `read` 或 `write` 授权中排除某个子路径。 |

更具体的条目优先于范围更大的条目。如果两个条目指向同一路径，`deny` 优先于 `write`，而 `write` 优先于 `read`。

利用这一优先顺序，您可以先在权限配置中指定较大的工作区域，再排除应保持不可读的文件或目录：

```toml
[permissions.project-edit.filesystem]
":minimal" = "read"

[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
".devcontainer" = "read"
"**/*.env" = "deny"
```

在此示例中，工作空间根目录可写，`.devcontainer/` 只读，沙盒中的命令无法访问匹配的环境文件。

您也可以在较大范围的拒绝规则内指定更具体的路径，重新开放对某个子目录树的访问：

```toml
[permissions.project-edit.filesystem]
"~/Documents" = "deny"
"~/Documents/codex" = "write"
```

支持以下路径形式：

| 路径 | 含义 | 是否支持子路径规则 |
| --- | --- | --- |
| `:root` | 文件系统根目录 | 仅支持 `.` |
| `:minimal` | 常用工具所需的平台和运行时路径 | 仅支持 `.` |
| `:workspace_roots` | 当前会话的工作空间根目录，以及权限配置中定义并启用的所有工作空间根目录 | 是 |
| `:tmpdir` | `$TMPDIR` 指定的位置（如果可用） | 仅支持 `.` |
| `:slash_tmp` | `/tmp` 目录（如果存在） | 仅支持 `.` |
| `/absolute/path` | 平台的绝对路径，例如 macOS、Linux 或 WSL 上的 `/path`，或原生 Windows 上的 `C:\path` | 是 |
| `~/path` | 当前用户主目录下的路径 | 是 |

在原生 Windows 上，相对于主目录的路径也可以使用反斜杠，例如 `~\work`。

仅当权限配置明确需要大范围的读取权限时才使用 `:root`：

```toml
[permissions.audit.filesystem]
":root" = "read"
```

使用 `:workspace_roots` 下的嵌套条目，可以为相对于各工作空间根目录的子路径指定访问权限：

```toml
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"          # each workspace root
"docs" = "read"        # each workspace-root docs directory
"generated" = "deny"   # each workspace-root generated directory
```

嵌套子路径必须位于各自的工作空间根目录内。Codex 会拒绝 `../other-repo` 等经由上级目录跳出的路径。

<a name="section-5"></a>

### 使用精确路径或 glob 模式禁止读取

对于不应让 Codex 读取的文件或目录树，请使用 `deny`，即使范围更大的配置规则允许访问周边路径。对于位置固定的路径，例如 `~/.ssh`，适合使用精确路径。如果需要保护一类敏感文件，而这些文件在不同代码仓库中的位置各不相同，则更适合使用 glob 模式。

如果 glob 模式位于 `:workspace_roots` 下，Codex 会分别以每个生效的工作空间根目录为基准进行匹配。例如：

```toml
[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```

这条规则禁止读取各个运行时工作空间根目录或配置所定义的工作空间根目录下匹配的 `.env` 文件。如果您需要保留正常的工作空间写入权限，同时禁止读取环境文件、生成的密钥或其他含有凭据的类似文件，可以使用这条规则。

在 Linux、WSL 以及使用 MXC 或 `elevated` 的原生 Windows 上，每个沙盒进程启动时都会枚举与禁止读取的 glob 模式匹配的文件。之后创建的匹配文件不会加入该进程的拒绝列表。如果该进程的其他权限允许访问，新文件仍然可读。例如，长时间运行的 shell、脚本、监视程序或开发服务器可以读取在其启动后创建的匹配 `.env` 文件。

此快照仅在相应沙盒进程的生命周期内有效。通过 Codex 启动新的沙盒进程时，即使仍在同一会话中，系统也会重新枚举匹配项。继续使用已经运行的进程不会刷新其拒绝列表。对于运行中的进程，请勿依赖 glob 模式来阻止它访问新创建的文件。有关 Windows 特有的限制，请参阅 [Windows MXC 兼容性](windows/windows-sandbox.md#mxc-compatibility)。

`deny` glob 模式可用于禁止读取。在 Linux、WSL 和原生 Windows 沙盒中，`read` 或 `write` glob 模式的可移植性较差，因此应尽量使用精确路径或 `"docs/**" = "read"` 这样的子树规则。

在 Linux、WSL 和原生 Windows 上，沙盒启动前可能需要在有限深度内预先展开无深度限制的 `**` 禁止读取模式。请设置 `glob_scan_max_depth` 来限制扫描深度，例如使用 `"**/*.env" = "deny"` 时：

```toml
[permissions.project-edit.filesystem]
glob_scan_max_depth = 3

[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```

`glob_scan_max_depth` 必须至少为 `1`。值越大，沙盒启动前扫描的目录层级越深，这可能增加 Linux、WSL 和原生 Windows 上的启动开销。如果您不想使用限定深度的展开方式，可以按所需深度分别列出模式，例如 `*.env`、`*/*.env` 和 `*/*/*.env`。

如果同一组规则还需要应用于当前会话根目录以外的目录，请在权限配置中添加可复用的工作空间根目录：

```toml
[permissions.project-edit.workspace_roots]
"~/code/app" = true
"~/code/shared-lib" = true
```

启用此配置后，Codex 会将 `:workspace_roots` 规则应用于当前会话运行时的工作空间根目录，以及该配置中定义并启用的每个工作空间根目录。

原生 Windows 支持将 `D:\work` 等带盘符的路径和 `\\server\share` 等 UNC 路径用作绝对路径。

<a name="section-6"></a>

## 网络权限

网络访问和网络过滤需要分别设置。设置 `permissions.<name>.network.enabled = true` 以允许命令访问网络，并启用 `features.network_proxy` 以执行权限配置中的域名规则：

```toml
[features]
network_proxy = true

[permissions.project-edit.network]
enabled = true

[permissions.project-edit.network.domains]
"example.com" = "allow"      # exact host
"*.example.com" = "allow"    # subdomains only
"**.example.com" = "allow"   # apex and subdomains
"ads.example.com" = "deny"   # deny wins over allow
```

实际行为取决于这两项设置：

- 网络关闭：无论是否启用代理功能，命令都无法访问网络。
- 网络开启、代理关闭：命令可以直接访问网络，不受限制。权限配置中的域名规则不会生效。
- 网络和代理均开启：命令通过代理访问网络，由代理执行权限配置中的域名规则。如果正在运行的代理没有任何允许访问的域名，就会阻止对外部目标的访问。

添加 `[permissions.<name>.network.domains]` 或设置 `permissions.<name>.network.enabled = true` 都不会启用 `features.network_proxy`。管理员也可以通过 `[experimental_network]` 启用代理，该设置位于 `requirements.toml` 中。请参阅[受管配置](enterprise/managed-configuration.md#configure-network-access-requirements)。

网络沙盒代理运行时，默认绑定到本地监听地址：

```toml
[permissions.project-edit.network]
enabled = true
proxy_url = "http://127.0.0.1:3128"
enable_socks5 = true
socks_url = "http://127.0.0.1:8081"
enable_socks5_udp = true
```

除非需要与特定运行时集成，否则请保留这些监听设置的默认值。`dangerously_*` 网络配置键用于在特殊环境中放宽限制，不应在常规本地开发中使用。

<a name="section-7"></a>

### 本地网络和专用网络

网络代理运行时，Codex 默认会限制对本地网络和专用网络的访问，以防范 DNS 重绑定和意外访问本地服务。如果您确实需要允许访问以字面值指定的本地目标，请将确切的主机名或 IP 地址加入允许列表：

```toml
[permissions.project-edit.network.domains]
"localhost" = "allow"
"127.0.0.1" = "allow"
```

仅当权限配置必须允许连接到允许列表中解析为本地地址或专用地址的主机名时，才设置 `allow_local_binding = true`：

```toml
[permissions.project-edit.network]
enabled = true
allow_local_binding = true

[permissions.project-edit.network.domains]
"localhost" = "allow"
```

<a name="section-8"></a>

### Unix 套接字

Unix 套接字代理允许 Docker 等工具突破本地访问限制。请谨慎使用：

```toml
[permissions.project-edit.network.unix_sockets]
"/var/run/docker.sock" = "allow"
"/tmp/old.sock" = "deny"
```

使用 `deny` 可拒绝访问指定的套接字路径，也可以覆盖继承的允许条目。被拒绝的套接字路径不会出现在生效的允许列表中。

启用 Unix 套接字时，请确保代理监听器始终绑定到回环地址。

<a name="section-9"></a>

## 从旧版沙盒设置迁移

如果您希望通过一个可复用的配置同时定义文件系统和网络行为，可以使用权限配置取代旧版的 `sandbox_mode` 和 `sandbox_workspace_write` 组合。每个会话只能选择其中一套设置。

建议根据工作流程选择起点：

- 对于只读工作流程，请使用内置的 `:read-only` 配置，或定义仅允许读取必要路径的自定义配置。
- 如需编辑工作空间，请使用内置的 `:workspace` 配置，或定义自定义配置，通过 `:workspace_roots` 授予写入权限，并且只额外添加工作流程所需的临时路径或缓存路径。
- 如需在本地不受限制地运行命令，仅当您明确需要最广泛的本地访问权限时才使用 `:danger-full-access`。

权限配置定义会话在本地的默认访问权限。组织管理的要求仍可施加额外限制，用户配置不应放宽这些限制。有关管理员强制执行的文件系统和网络限制，请参阅[受管配置](enterprise/managed-configuration.md)。

<a name="section-10"></a>

## 适用范围与执行机制

<a id="synced-work-and-environment-policy"></a>

<a name="section-11"></a>

### 通过工作云端访问本地计算机时的环境策略

如果您通过工作云端访问本地计算机，请检查运行此功能的每个环境所适用的策略：

- **企业要求：** 对于具有本地访问权限的工作模式和 dot，启用受管策略后，受支持的全局策略管控共享的云端编排器。已连接的计算机则遵循适用的本地执行要求。
- **云端执行：** 工作模式的云端容器使用现有的工作云端策略。
- **本地策略顺序：** MDM 和旧版受管设备要求的优先级高于智能体安全策略。设备上的系统要求文件优先级低于智能体安全策略。
- **策略优先级：** 优先级较高的策略优先生效，即使优先级较低的策略更具体。在同一策略内，针对特定操作系统的环境覆盖设置优先，其次是适用于所有操作系统的环境覆盖设置，最后是全局设置。

部分要求会按字段采用不同的合并规则。有关支持的字段和运行时限制，请参阅[受管配置](enterprise/managed-configuration.md)和[配置参考](config-file/config-reference.md)。请勿假定工作云端支持本文所示的 Codex 权限配置。

权限配置规定了本地命令在沙盒内执行时的权限边界。请将权限配置与审批策略配合使用，并分别配置网页搜索、连接器、MCP 服务器、内置浏览器、计算机使用和 Codex 云端的访问控制。

<a name="section-12"></a>

### 权限配置控制哪些行为

- **本地命令执行：** 权限配置控制在您计算机的沙盒内运行的命令。连接器、MCP 服务器、浏览器或计算机使用功能、Codex 云端环境设置，以及已获审批的提权操作，都有各自的控制机制。
- **文件系统写入：** 允许写入的权限配置可让命令对文件系统作出持久性更改。向脚本、构建步骤、包管理器钩子、shell 启动文件和共享目录写入内容属于敏感操作，因为后续工具或用户可能会在原沙盒之外执行这些文件。
- **出站目标：** 只有在网络代理运行时，域名规则才能限制沙盒内命令的网络流量可发往哪些目标。这些规则无法判断允许访问的目标是否可信，而且使用通配符的允许规则覆盖范围仍然很广。
- **本地服务：** 运行中的网络代理默认阻止对本地网络和专用网络目标的访问。将 `localhost`、专用 IP 地址或 Unix 套接字加入允许列表，或设置 `allow_local_binding = true`，都会显式开放对本地服务的访问。

<a name="section-13"></a>

### 网络代理不控制哪些行为

网络代理仅过滤沙盒内本地命令产生的流量。权限配置中的域名允许列表不适用于以下功能：

- **网页搜索：** 托管搜索工具使用自己的访问设置。使用 `web_search` 控制此工具。对于受管客户端，还可使用 `allowed_web_search_modes`。`tools.web_search.allowed_domains` 用于过滤搜索结果，不控制命令的网络访问。
- **应用和连接器：** 基于连接器的工具使用各自的服务端连接、工作空间权限以及应用或工具设置。
- **MCP 服务器：** 本地和远程 MCP 服务器使用各自的进程或传输机制。请通过 `mcp_servers` 配置和受管服务器允许列表进行控制。
- **浏览器和计算机使用：** 浏览器导航和计算机使用操作有各自的功能控制和审批机制。
- **Codex 服务流量：** 模型、身份验证及其他客户端服务请求使用客户端单独配置的 HTTP 和系统代理设置。
- **Codex 云端：** 这些任务使用所属环境的[网络设置](environments/cloud-environments.md#connect-to-services)。Codex 云端（旧版）另有独立的[互联网访问设置](cloud/internet-access.md)。

要限制这些功能，请分别进行配置。命令的网络允许列表仅适用于命令，无法作为控制 Codex 所有操作的全局网络策略。

<a name="section-14"></a>

### 各平台如何执行权限规则

- 在 macOS 上，Codex 使用 Seatbelt 沙盒配置。如果平台沙盒无法执行所选策略，Codex 会拒绝运行命令，以免在未提示的情况下绕过沙盒。
- 在 Linux 和 WSL 上，Codex 使用 [bubblewrap](https://github.com/containers/bubblewrap) 和 [seccomp](https://www.kernel.org/doc/html/latest/userspace-api/seccomp_filter.html) 执行文件系统限制。旧版 Landlock 选项无法隔离 app-server 的 Unix 套接字，因此限制文件系统访问的策略不允许使用该选项。升级时请禁用 `features.use_legacy_landlock`。如果主机阻止所需的 bubblewrap 操作，就无法执行这些策略。
- 在 Windows 上，MXC 通过进程隔离来执行文件系统和网络权限规则。启用前，请参阅 [MXC 兼容性](windows/windows-sandbox.md#mxc-compatibility)。旧版回退方案 `elevated` 使用专用的低权限沙盒用户、文件系统权限边界和防火墙规则。`unelevated` 也是旧版回退方案，其网络隔离较弱，且无法执行所有分别限定读写权限的例外规则，因此会拒绝不支持的策略。如果您需要 Linux 沙盒机制，请使用 WSL。

<a name="section-15"></a>

### 使用建议

请在能够完成任务的前提下，选择权限范围最小的配置，尤其是在授予写入权限或出站网络访问权限时。请确保审批策略、密钥处理方式和允许规则与所授予的访问权限相匹配。

<a name="section-16"></a>

## 常用权限配置

<a name="section-17"></a>

### 只读访问并启用网络允许列表

```toml
default_permissions = "readonly-net"

[features]
network_proxy = true

[permissions.readonly-net.filesystem]
":minimal" = "read"

[permissions.readonly-net.filesystem.":workspace_roots"]
"." = "read"

[permissions.readonly-net.network]
enabled = true

[permissions.readonly-net.network.domains]
"api.openai.com" = "allow"
```

<a name="section-18"></a>

### 将文件访问限制在工作空间内

以下权限配置允许 Codex 写入您的工作空间目录，同时禁止读取文件系统的其他位置，仅保留由 `:minimal` 确定的少量例外。

```toml
default_permissions = "workspace-only"

[permissions.workspace-only]
# By extending the :workspace profile, you get Codex's safeguards to ensure
# paths such as .git/, .agents/, .codex/, and .aws/ within a workspace root
# are read-only while the rest of the folder is writable.
extends = ":workspace"

[permissions.workspace-only.filesystem]
# By default, deny read access to all files on disk.
":root" = "deny"

# Though in practice, a software agent needs to be able to read folders that
# contain common tools, such as `/usr/bin`, to get work done, so grant access
# to a "minimal" set of files and folders, as determined by Codex.
":minimal" = "read"

# By extending the :workspace profile, :tmpdir and :slash_tmp are "write" by
# default, though you can deny access to them altogether, if desired.
":tmpdir" = "deny"
":slash_tmp" = "deny"
```

<a name="section-19"></a>

### 允许写入工作空间，禁止访问网络

```toml
default_permissions = "project-edit"

[permissions.project-edit.filesystem]
":minimal" = "read"

[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"

[permissions.project-edit.network]
enabled = false
```

<a name="section-20"></a>

### 允许写入工作空间并访问公网

```toml
default_permissions = "workspace-net"

[features]
network_proxy = true

[permissions.workspace-net.filesystem]
":minimal" = "read"

[permissions.workspace-net.filesystem.":workspace_roots"]
"." = "write"

[permissions.workspace-net.network]
enabled = true

[permissions.workspace-net.network.domains]
"*" = "allow"
```

仅当您明确希望允许访问公网时，才使用全局 `"*"` 允许规则。您可以使用拒绝规则缩小允许列表的范围。

---

[全书目录](../CATALOG.md) · [上一章 · 审批与安全](agent-approvals-security.md) · [下一章 · 沙箱](sandboxing.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/permissions)
