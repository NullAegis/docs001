# Windows 沙箱

[全书目录](../../CATALOG.md) · [上一章 · 自动审核](../sandboxing/auto-review.md) · [下一章 · WSL](wsl.md)

<details>
<summary>本章目录</summary>

- [配置 Windows 沙盒](#section-14)
- [故障排查与常见问题](#section-23)

</details>

在 Windows 上，您可以通过原生 [ChatGPT 桌面应用](windows-app.md) 、[CLI](../codex/cli.md)  或 [IDE 扩展程序](../codex/ide.md) 使用 Codex。

Windows 版 ChatGPT 桌面应用支持并行聊天、工作树、计划任务、Git 功能、内置浏览器、文件预览、插件和技能等核心功能。

该应用可使用 Windows 沙盒直接在 PowerShell 中运行，无需 WSL 或虚拟机。这样，您可以在 Windows 原生工作流中使用 Codex，同时由沙盒限制其文件系统和网络访问权限。

有关企业安装的说明，请参阅 [Windows 部署指南](../enterprise/windows-deployment.md) 。

![](../images/d8905c459b8b3ebbfd7ea7b9.svg)设置 Agent 沙盒以继续设置提出进一步修改的要求6 Sol中![](../images/29f92174c1e7dc9ed61f87db.svg)![](../images/bbf3a955167cbe58a8e89c4b.svg)本地默认权限master         ![None](../images/e0ec0b759b893e0c45981dab.webp) [在 Windows 上使用 ChatGPT 桌面应用 使用 Windows 原生应用处理多个项目、同时进行多个聊天，并集中查看结果。](windows-app.md)   

Codex 支持三种 Windows 沙盒实现：

- `mxc`：推荐在兼容的 Windows 设备上使用。它采用原生进程隔离，设置时无需管理员批准，也无需额外的 Windows 账户或本地防火墙规则。 
- `elevated`：当 MXC 不可用或已禁用时，这是首选的旧版后备方案。设置时需要管理员批准。沙盒中的命令以非管理员权限运行。 
- `unelevated`：当无法以提升的权限完成设置且组织策略允许时，可使用这一旧版后备方案。其网络隔离弱于 `elevated`，且不支持禁止读取指定路径。 

<a name="windows-sandbox"></a>

<a name="配置-windows-沙盒"></a>

<a name="section-14"></a>

## 配置 Windows 沙盒

Windows 沙盒对命令及其子进程强制执行当前生效的文件系统和网络权限。权限配置决定哪些路径可读或可写，以及是否允许访问网络。审批策略单独控制 Codex 何时请求以更高权限运行命令。请参阅[沙盒与审批](../agent-approvals-security.md) 。

<a name="prefer-mxc-with-legacy-fallback"></a>

<a name="启用-mxc"></a>

<a name="section-15"></a>

### 启用 MXC

对于个人用户账户，如果设备支持 MXC，桌面应用会自动优先使用 MXC。如果您在企业中部署 Codex 或单独使用 CLI，可以通过以下配置启用相同的行为。

在 `config.toml` 中添加：

````
[features]
prefer_mxc = true
````

设置 `prefer_mxc = true` 后，如果设备支持且策略允许，Codex 就会使用 MXC 运行 Windows 命令。否则，Codex 会沿用现有流程选择并设置旧版沙盒。

如果企业内各设备对 MXC 的支持情况或适用策略不同，请确保 `windows.sandbox` 仍设为组织允许的旧版实现，即 `elevated` 或 `unelevated`，[作为后备方案](windows-sandbox.md) 。

管理员可以将此配置作为默认设置分发，也可以强制要求 `features.prefer_mxc = true`，并在 `requirements.toml` 中指定这一要求。两种方式都允许回退到旧版沙盒。有关默认设置与强制要求的区别，请参阅[托管配置](../enterprise/managed-configuration.md) 。

<a name="保持-mxc-禁用状态"></a>

<a name="section-16"></a>

### 保持 MXC 禁用状态

要禁止组织内使用 MXC，请在托管的 `requirements.toml` 中添加以下内容：

````
[windows]
allow_mxc = false
````

此设置既会阻止自动选择 MXC，也会阻止通过 `windows.sandbox = "mxc"` 显式选择 MXC。现有的旧版沙盒设置和要求仍然适用。

<a name="mxc-兼容性"></a>

<a name="section-17"></a>

### MXC 兼容性

主机必须已具备所需的 Microsoft Execution Containers（MXC）功能。Microsoft 正在向 Windows 11 设备逐步推出这些功能。Microsoft 在 Windows 11 24H2（内部版本 26100.9278） 和 25H2（内部版本 26200.9278） 中引入了 MXC 进程隔离。请使用以下命令验证您的设备是否支持 MXC。

在 Codex CLI 0.162.0 及更高版本中，您可以仅为一条命令启用 MXC 进行测试，无需更改已保存的沙盒选择。请在项目目录中运行：

````
codex -c windows.sandbox=mxc sandbox --include-managed-config --permission-profile :workspace -- cmd.exe /d /c echo MXC_OK
$LASTEXITCODE
````

预期输出为 `MXC_OK`，退出代码为 `0`。此测试会检查命令能否在工作空间权限配置和托管要求下启动。

如果设备缺少所需的原生功能，或策略禁止使用 MXC，则通过 `windows.sandbox = "mxc"` 显式选择 MXC 会失败。

请注意以下兼容性限制：

- 使用托管网络时，`allow_local_binding = true` 必须实际生效。MXC 允许连接主机回环接口上的服务，也允许这些服务发起连接。代理域名规则仍适用于经代理转发的流量，但代理不再对专用网络目标执行额外检查。 
- 前台命令退出时，仍在运行的子进程会停止。如果工作流依赖与前台命令分离运行的开发服务器，请测试该工作流。 
- 与 Linux 和 WSL 一样，每个沙盒进程启动时，禁止读取规则会根据 glob 模式确定当时匹配的文件。如果该进程的其他权限允许访问，它仍可读取之后创建的匹配文件。长期运行的 shell、脚本、文件监视程序和开发服务器会在各自的生命周期内保留这份快照。快照的有效期以进程的生命周期为准，而非整个 Codex 会话。请参阅[禁止读取规则的 glob 匹配时机](../permissions.md) 。 

<a name="配置旧版后备方案"></a>

<a name="section-18"></a>

### 配置旧版后备方案

在 `config.toml` 中选择后备实现：

````
[windows]
sandbox = "elevated" # or "unelevated"
````

`elevated` 是首选的旧版后备方案。它使用权限较低的专用沙盒用户，限制文件系统访问，并应用在沙盒内运行命令所需的防火墙规则和本地策略更改。

与 MXC 一样，`elevated` 会在每个沙盒进程启动时列出与禁止读取规则的 glob 模式匹配的文件。如果该进程的其他权限允许访问，它仍可读取之后创建的匹配文件。有关这对长期运行的进程有何影响，请参阅[禁止读取规则的 glob 匹配时机](../permissions.md) 。

`unelevated` 是一种旧版后备方案。它使用基于当前用户生成的受限 Windows 访问令牌运行命令，通过访问控制列表（ACL）限制文件系统访问，并在环境层面实施离线控制，不使用针对专用离线用户的防火墙规则。其网络隔离弱于 `elevated`，且不支持禁止读取指定路径。如果本地或企业策略不允许执行需要管理员批准的设置，仍可使用这一方案。

如果设备支持且策略允许，请使用 MXC。否则，请优先使用 `elevated`，将 `unelevated` 作为次选后备方案。

企业管理员可以通过 [`requirements.toml`](../enterprise/managed-configuration.md)  限制 Codex 可使用的旧版沙盒实现：

````
[windows]
allowed_sandbox_implementations = ["elevated"]
````

此示例允许使用 `elevated`，并阻止回退到 `unelevated`。当 MXC 可用时，此设置不会限制 `mxc`。其他托管权限和网络要求仍然适用。要允许使用任一旧版实现，请同时列出两个值。如果未选择模式，Codex 会优先使用 `elevated`。

有关支持的值，请参阅 [`requirements.toml` 参考文档](../config-file/config-reference.md#requirementstoml) 。要同时禁止使用 MXC，请使用单独的 [`windows.allow_mxc` 要求](windows-sandbox.md) 。

默认情况下，两种旧版沙盒模式还会使用专用桌面来加强用户界面隔离。

<a name="由-it-团队预配旧版-elevated-沙盒"></a>

<a name="section-19"></a>

### 由 IT 团队预配旧版 elevated 沙盒

对于没有本地管理员权限的员工，IT 团队可以在员工启动 Codex 之前安装 CLI 并预配 elevated 沙盒。请在具有提升权限的部署进程中运行：

````
codex sandbox setup --elevated --user 'DOMAIN\alice' --codex-home 'C:\Users\alice\.codex'
````

请将示例中的用户标识和路径分别替换为员工的 Windows 用户标识和 `CODEX_HOME`。该命令会读取此用户的配置、预配沙盒，并保存 `windows.sandbox = "elevated"` 设置。随后，员工即可在普通终端中运行 Codex。

<a name="沙盒权限"></a>

<a name="section-20"></a>

### 沙盒权限

在完全访问权限模式下运行时，Codex 的访问范围不限于您的项目目录，可能会意外执行破坏性操作，导致数据丢失。为了更安全地执行自动化任务，请保留沙盒的访问限制，并使用[规则](../agent-configuration/rules.md) 指定个别例外。您也可以将[审批策略设为从不请求审批](../agent-approvals-security.md) ，让 Codex 根据您的[审批和安全设置](../agent-approvals-security.md) 尝试解决问题，而不请求提升权限。

<a name="windows-版本支持情况"></a>

<a name="section-21"></a>

### Windows 版本支持情况

| Windows 版本 | 支持程度 | 说明 |
| --- | --- | --- |
| Windows 11 | 推荐 | 在 Windows 上运行 Codex 的首选版本。如果您正在统一企业部署环境，请使用此版本。 |
| 已安装全部更新的较新 Windows 10 版本 | 尽力支持 | 可以运行，但可靠性低于 Windows 11。在 Windows 10 上，Codex 依赖包括 ConPTY 在内的现代控制台功能。实际使用时需要 Windows 10 版本 1809 或更高版本。 |
| 较早的 Windows 10 内部版本 | 不推荐 | 更容易缺少 ConPTY 等必需的控制台组件，在企业环境中也更容易出现故障。 |

还需考虑以下环境条件：

- 系统应提供 `winget`。如果缺少该工具，请先更新 Windows 或安装 Windows 程序包管理器，再设置 Codex。 
- 设置旧版 `elevated` 沙盒需要管理员批准。 
- 即使操作系统版本符合要求，某些由企业管理的设备也会阻止执行必要的设置步骤。 
- MXC 还需要具备 [MXC 兼容性](windows-sandbox.md) 一节所述的原生功能。仅凭此表无法确定某台设备能否使用 MXC。 

<a name="检查沙盒的读取权限"></a>

<a name="section-22"></a>

### 检查沙盒的读取权限

如果某条命令无法读取目录，请检查当前生效的权限配置、托管要求和 Windows 文件权限。在 CLI 中，使用 `/status` 和 `/debug-config` 查看当前会话和配置。如果遇到托管限制，请让管理员检查该限制，避免禁用沙盒。

<a name="windows-subsystem-for-linux"></a>

默认使用 Windows 原生沙盒。如果您需要 Linux 原生工具、现有工作流已在 WSL2 中运行，或可用的 Windows 原生沙盒实现无法满足您的需求，请选择 [WSL](wsl.md) 。

<a name="故障排查与常见问题"></a>

<a name="section-23"></a>

## 故障排查与常见问题

如果您正在排查受管理的 Windows 设备上的问题，请先确认原生沙盒模式、Windows 版本以及 Codex 显示的策略错误。对于 MXC，请检查[兼容性](windows-sandbox.md) 和实际生效的网络策略。旧版沙盒的问题可能与设置过程、登录权限或文件系统权限有关。

如果 Codex 无法完成 `elevated` 沙盒设置，最常见的原因如下：

- 用户拒绝了 Windows 用户账户控制（UAC）或管理员权限提示中的请求。 
- 设备不允许创建本地用户或组。 
- 设备不允许更改防火墙规则。 
- 设备拒绝授予沙盒用户所需的登录权限。 
- 其他企业策略阻止了部分设置步骤。 

您可以尝试以下步骤：

1. 重新设置 `elevated` 沙盒。如果您的环境允许，请在出现管理员权限提示时批准请求。 
1. 如果公司笔记本电脑阻止了设置，请向 IT 团队确认设备是否允许在管理员批准后创建本地用户或组、配置防火墙，以及授予沙盒用户所需的登录权限。 
1. 如果设置仍然失败，且托管策略允许，您可以在排查期间使用 `unelevated`。 

配置中可能已选择 `unelevated` 实现。如果无法设置 `elevated`，Codex 也可能回退到前者。

- Codex 仍可在沙盒模式下运行。 
- 此模式仍会通过 ACL 限制文件系统访问，但不会像 `elevated` 那样通过单独的沙盒用户实施隔离，网络隔离也较弱。 
- 此模式适合作为后备方案，但并非企业长期使用的首选配置。 

如果您使用的是由企业管理的笔记本电脑，请先检查 [MXC 兼容性](windows-sandbox.md) 。如果 MXC 不可用或已禁用，请让 IT 团队预配 `elevated`。

如果沙盒中的命令因错误 `1385` 而失败，说明 Windows 拒绝了沙盒用户启动该命令所需的登录类型。

通常，这意味着 Codex 已成功创建沙盒用户，但 Windows 策略仍阻止这些用户启动沙盒中的命令。

请按以下步骤处理：

1. 向 IT 团队确认设备策略是否向 Codex 创建的沙盒用户授予了所需的登录权限。 
1. 如果问题仅影响部分设备或团队，请比较它们的组策略或所属组织单位（OU）有何差异。 
1. 如果您需要立即继续工作，可以在排查策略问题期间使用 `unelevated` 沙盒。 
1. 发送 `CODEX_HOME/.sandbox/sandbox.log`，并附上您的 Windows 版本和简短的故障说明。 

Codex 可能会发出警告，指出 `Everyone` 对某些文件夹具有写入权限。

如果您看到此警告，说明这些文件夹的 Windows 权限过于宽松，沙盒无法充分保护它们。

请按以下步骤处理：

1. 检查 Codex 在警告中列出的文件夹。 
1. 如果您的环境允许，请移除 `Everyone` 对这些文件夹的写入权限。 
1. 修正权限后，重启 Codex 或重新运行沙盒设置。 

如果您不确定如何更改这些权限，请向 IT 团队寻求帮助。

根据所用的权限模式，某些 Codex 聊天会按设计禁用出站网络访问。

如果任务因无法访问网络而失败：

1. 检查该任务是否本就应在禁用网络的情况下运行。 
1. 如果您预期任务可以访问网络，请重启 Codex 并重试。 
1. 如果问题持续出现，请收集沙盒日志，以便团队检查设备上的沙盒是否设置不完整或已损坏。 

以下更改可能导致这种情况：

- 移动代码仓库或工作空间。 
- 更改设备权限。 
- 更改 Windows 策略。 
- 更改其他系统配置。 

您可以尝试以下步骤：

1. 重启 Codex。 
1. 如果使用 MXC，请重新运行[兼容性测试](windows-sandbox.md) ，并检查实际生效的网络策略。如果使用旧版 `elevated` 实现，请重新设置沙盒。 
1. 如果需要旧版沙盒，且托管策略允许，请使用 `unelevated` 作为临时后备方案。 
1. 收集沙盒日志以供检查。 

如果问题仍然存在，请发送以下文件：

- `CODEX_HOME/.sandbox/sandbox.log` 

同时提供以下信息有助于排查问题：

- 简要说明您当时要执行的操作。 
- 所选的沙盒实现：`mxc`、`elevated` 或 `unelevated`。 
- 应用中显示的错误消息。 
- 是否出现过 `1385` 或其他 Windows 或 PowerShell 错误。 
- 您的 Windows 内部版本号。 
- 您使用的是 Windows 11 还是 Windows 10。 

请勿发送：

- `CODEX_HOME/.sandbox-secrets/` 中的内容。 

某些原生依赖项需要 C++ 开发工具，您的系统可能缺少这些工具：

- Visual Studio 生成工具（C++ 工作负载） 
- Microsoft Visual C++ 可再发行程序包（x64） 
- 如果使用 `winget`，请运行 `winget install --id Microsoft.VisualStudio.2022.BuildTools -e` 

安装完成后，请完全退出并重新启动 VS Code。

---

[全书目录](../../CATALOG.md) · [上一章 · 自动审核](../sandboxing/auto-review.md) · [下一章 · WSL](wsl.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/windows/windows-sandbox)
