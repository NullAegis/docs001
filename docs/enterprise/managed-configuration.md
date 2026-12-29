# 托管配置

[全书目录](../../CATALOG.md) · [上一章 · 浏览器策略](desktop-browser-policies.md) · [下一章 · 自托管团队配置](configuration-server.md)

<details>
<summary>本章目录</summary>

- [在智能体安全设置中配置策略](#section-70)
- [控制浏览器和计算机使用](#section-73)
- [设置审批和执行权限](#section-85)
- [配置网络访问](#section-102)
- [配置插件和托管钩子](#section-112)
- [了解策略范围和优先级](#section-117)
- [部署由设备管理的配置](#section-124)

</details>

通过托管配置，企业管理员可以为 ChatGPT 和 Codex 设置受支持的要求和默认值。要求限定用户和任务可以执行的操作，默认值提供初始设置。具体支持情况取决于产品、客户端版本和执行环境。

要配置受支持的云端托管设置，请先打开管理控制台中的智能体安全。常见任务可以通过设置控件完成，也可以选择以 TOML 编辑来查看、复制或编辑配置文本。两种视图编辑的是同一项策略。TOML 视图还提供一些没有专用控件的受支持字段。使用云端托管设置无需分发本地文件。身份验证限制和设备托管部署有单独的[本地设置步骤](managed-configuration.md) 。

企业管理员可以通过以下方式控制受支持的本地客户端行为：

- 要求：由管理员强制执行的约束，用户无法覆盖。

- 配置默认值：由系统或云端管理的 `config.toml` 设置，用户可以覆盖。

- 旧版托管默认值：受支持的客户端启动时应用的 `managed_config.toml` 初始值。用户仍可在运行期间更改设置。客户端下次启动时会重新应用这些默认值。

有关全局基线、环境覆盖设置以及编排器和执行器的字段列表，请参阅[智能体安全](agent-security.md) 。

如果用户不通过 ChatGPT 登录 Codex，您可以通过自行运营的 HTTPS 端点向 Codex CLI 和桌面应用分发默认值和要求。请参阅[为团队自行托管 Codex 配置](configuration-server.md) 。

<a name="在智能体安全设置中配置策略"></a>

<a name="section-70"></a>

## 在智能体安全设置中配置策略

启用智能体安全功能后，工作空间所有者、工作空间管理员以及拥有 Codex 管理员权限的成员可以管理策略。成员获得策略编辑器的访问权限，并不会同时获得使用策略所控制功能的权限。

使用工作空间默认策略设置工作空间基线。如果特定用户、群组或角色需要不同的设置，请使用覆盖设置。针对特定人群的覆盖设置决定谁会收到策略，环境设置则决定受支持的执行控件在哪些环境中生效。

1. 打开管理控制台 > 智能体安全，选择工作空间默认策略，或在覆盖设置下选择要编辑的策略。 
1. 打开要求设置强制限制，或打开默认值设置初始值，成员可以在限制范围内更改这些值。 
1. 将审批、网页搜索及其他适用于整个智能体的设置保留在全局范围内。如果相关卡片提供添加环境设置选项，可用它添加本地环境或 Codex 云端环境，并配置该环境支持的执行设置。空的环境文档会继承全局设置，不会复制或固定当前基线。 
1. 使用本指南介绍的控件。对于高级字段，请选择以 TOML 编辑，然后编辑相应范围的 `requirements.toml` 或 `config.toml`。选择使用设置控件可返回可视化编辑器。 
1. 查看验证消息，然后选择保存更改。在规则编辑器中应用规则只会更新草稿，仍需单独保存策略。 
1. 按照[验证管理员和员工的使用体验](managed-configuration.md) 中的说明检查策略匹配结果和受支持客户端的实际行为。 

可用的环境编辑器和字段取决于工作空间和策略。将全局设置移入环境前，请参阅[设置的适用范围](agent-security.md) 。全局范围内的设置不一定适用于所有产品或执行路径。

<a name="复制或复用配置"></a>

<a name="section-71"></a>

### 复制或复用配置

可视化编辑器仍支持切换到 TOML。选择以 TOML 编辑可复制配置、保留一份参考副本，或在其他策略中复用设置。选择使用设置控件可切回可视化编辑器。

1. 打开源策略，选择以 TOML 编辑。 
1. 选择要复制的范围：全局或可用的环境选项卡。根据要复用的内容，从要求（`requirements.toml`）、默认值（`config.toml`）或两者中复制文本。 
1. 打开目标策略，选择以 TOML 编辑，并选择对应的范围。将要求粘贴到 `requirements.toml`，将默认值粘贴到 `config.toml`。替换文本前请检查目标策略的现有设置，保留仍应生效的其他设置。 
1. 检查验证消息、目标策略的适用对象及其优先级，然后选择保存更改。正式使用复制的策略前，请确认客户端的实际行为。 

复制的文本仅包含为该策略和范围编写的设置，不包含策略分配、策略顺序、其他环境文档，也不包含结合其他策略和设备设置后得到的实际配置。如有需要，请单独复制环境设置。切换视图或复制文本不会保存策略更改。

试用下方示例：更改一项设置，然后选择以 TOML 编辑查看对应的配置。选择使用设置控件切回原视图，继续尝试其他设置。

示例策略

更改一项示例设置，然后切换视图，查看同一配置对应的 TOML。

要求 · 全局

审批策略按需询问从不询问沙盒模式只读只读、工作空间可写网页搜索模式已禁用缓存实时

仅供演示。更改仅在本页生效，不会更新工作空间设置。TOML 视图会突出显示最近更改的字段。

<a name="选择合适的控件"></a>

<a name="section-72"></a>

### 选择合适的控件

| 任务 | 配置位置 | 作用 |
| --- | --- | --- |
| [限制对浏览器和原生应用的访问](managed-configuration.md)  | 要求 > 桌面功能可用性、站点规则和应用规则 | 控制哪些受支持的桌面功能可用，以及这些功能可以访问哪些站点或应用。 |
| [限制审批、沙盒或网页搜索选项](managed-configuration.md)  | 要求 > 策略限制 | 限定受支持客户端可选择的选项。 |
| [选择由谁审查审批请求](managed-configuration.md)  | 默认值或要求 | 设置默认审批审查方，或限制成员可选择的审查方。 |
| [设置审批、权限、搜索或工具行为的初始值](managed-configuration.md)  | 默认值 | 设置成员可以在强制要求范围内更改的值。 |
| [限制命令可访问的网络目标](managed-configuration.md)  | 要求 > 网络使用控件 | 对受支持的命令流量应用托管网络规则，无法通过此设置统一开关整个工作空间的互联网访问。 |
| [配置插件和托管钩子](managed-configuration.md)  | 以 TOML 编辑 | 配置没有专用可视化控件的受支持策略字段。 |
| [在登录前限制登录方式或工作空间](managed-configuration.md)  | 本地系统要求或 macOS MDM | 在加载云端策略前应用身份验证限制。 |

<a name="控制浏览器和计算机使用"></a>

<a name="section-73"></a>

## 控制浏览器和计算机使用

在管理控制台的智能体安全中，您可以管理受支持的桌面客户端对浏览器和原生应用的访问。请先使用界面控件。如果您通过文件分发策略，或需要使用 TOML 编辑器配置设置，可参考下方的 TOML 示例。

浏览器功能控制智能体在浏览器中的操作。计算机使用功能控制智能体在原生桌面应用中的操作。内置浏览器面板有独立于浏览器功能的设置。有关不同浏览器访问路径的区别，请参阅[浏览器会话和现有登录状态](chatgpt-work-local-security.md) 。

<a name="开始之前"></a>

<a name="section-74"></a>

### 开始之前

请使用有权管理智能体安全策略的账号。确认哪些人会收到策略，以及您需要支持哪些客户端版本和操作系统。有关策略分配、全局设置和受支持的环境覆盖设置，请参阅[智能体安全](agent-security.md) 。

使用要求设置用户无法覆盖的限制。默认值用于设置这些限制范围内的初始值。允许访问某个站点或应用不会安装插件、授予操作系统权限、让用户自动登录，也不会批准仍需审查的操作。

在桌面功能可用性下，检查浏览器、外部浏览器和计算机使用。强制关闭会禁用对应功能，站点或应用的允许规则无法覆盖此设置。请单独检查完整 CDP 访问权限。选择禁止用户自行启用可防止用户启用此权限。

这些桌面控件无法配置工作模式的云端托管浏览器。请分别管理云端浏览器使用和云端网络访问，这两项设置位于管理控制台 > 权限与角色 > 工作空间功能 > 云端计算机功能。请参阅[智能体安全策略如何应用于云端工作模式](agent-security.md) 。

<a name="配置浏览器访问权限"></a>

<a name="section-75"></a>

### 配置浏览器访问权限

1. 打开管理控制台 > 智能体安全。使用工作空间默认策略设置工作空间基线，或在覆盖设置下打开相关策略。在要求中，转到桌面浏览器控件。 
1. 在站点规则中，打开默认行的操作菜单，选择编辑默认规则。要将访问范围限制在已批准的站点，请将站点访问设为阻止，然后选择应用规则。默认行提供后备值：匹配的站点规则将某项设置保留为使用默认规则时，就会采用该行中的值。 
1. 选择添加站点规则。在站点或模式中输入一个源，包括协议方案、主机名和可选端口。例如，`https://example.com` 有效，`https://example.com/files` 无效。请勿包含路径、查询字符串或片段。HTTP 和 HTTPS 属于不同的源。如果端口与协议方案的默认端口不同，请明确指定端口。 
1. 设置站点访问，并检查下载、上传和调试/CDP。根据需要选择允许或阻止，也可以保留使用默认规则。调试/CDP控制浏览器调试所需的完整 Chrome DevTools Protocol 访问权限。选择允许后，仍会执行常规策略和审批检查。 
1. 检查该站点的自动审查、始终允许和审批有效期。审批有效期提供本轮和当前线程两个选项。另请检查浏览器历史记录、保存站点审批和自动批准请求，这些设置位于桌面浏览器控件中。 
1. 选择添加规则，查看验证消息，然后选择保存更改。在收到该策略的受支持客户端上，分别测试一个允许访问的站点和一个禁止访问的站点。单独测试上传、下载及其他受限制的操作。 

添加站点规则

站点规则将某项权限保留为默认值时，该权限采用默认行中的设置。如果规则重叠，每项权限均以阻止规则为准。

站点或模式 站点访问使用默认规则下载使用默认规则上传使用默认规则调试/CDP使用默认规则自动审查使用默认规则始终允许使用默认规则审批有效期使用默认规则

禁用浏览器操作的自动审查后，这些操作将交由用户审批。模型安全监控仍然有效。

如果多个源模式匹配，每项设置都采用最严格的值。本地配置无法放宽托管策略中的拒绝限制。托管网络拒绝规则和排他性允许列表也适用于浏览器工具。有关源模式和审批行为，请参阅[浏览器策略字段](../config-file/config-reference.md#requirementstoml) 。

计算机使用功能也可以将浏览器作为原生应用来操作。浏览器功能的站点规则和功能规则不适用于这条路径。请单独检查原生应用访问权限，参阅[浏览器安全边界](chatgpt-work-local-security.md) 。

<a name="配置原生应用访问权限"></a>

<a name="section-76"></a>

### 配置原生应用访问权限

1. 在要求中，转到桌面应用控件 > 应用规则。 
1. 使用默认行的操作菜单配置未匹配任何规则的应用的访问权限。要让计算机使用功能只能访问已批准的应用，请默认阻止访问，并为这些应用添加允许规则。 
1. 选择添加应用规则。在编辑规则对话框中，选择 macOS 捆绑包 ID、Windows AUMID 或 Windows 可执行文件，这些选项位于 App 菜单中。如果使用捆绑包 ID 或应用程序用户模型 ID（AUMID），请在应用标识符中输入准确的值。如果选择 Windows 可执行文件，请输入发布者名称和产品名称，二进制文件名称为可选项。请使用已验证的应用身份信息，不能用显示名称或文件路径代替。 
1. 设置规则的应用访问权限，然后选择添加规则。检查保存应用审批选项（位于桌面应用控件下），查看验证消息，然后选择保存更改。即使禁用审批保存，仍可批准当前会话中的请求。允许保存审批也不会自动批准应用。 
1. 在部署中每种受支持的操作系统上，分别测试一个允许访问的应用和一个禁止访问的应用。确认操作系统权限仍然有效，且需要用户审批的操作仍须由用户批准。 

编辑规则

设置默认应用访问权限，并为匹配规则的应用覆盖默认设置。

AppmacOS 捆绑包 ID应用标识符 应用访问权限选择访问权限

有关 Windows 应用身份要求，请参阅[计算机使用策略字段](../config-file/config-reference.md#requirementstoml) 。有关托管 Mac 的限制，请参阅[限制锁屏时使用计算机](managed-configuration.md) 。

<a name="检查实际生效的策略"></a>

<a name="section-77"></a>

### 检查实际生效的策略

如果已允许的站点或应用仍被阻止，请检查其他匹配规则、策略分配和优先级、设备要求以及用户配置。某个来源中的允许规则无法绕过其他适用的拒绝规则。请参阅[要求的位置和优先级](managed-configuration.md) 。

如果设置未生效，请确认客户端、操作系统和策略分发路径均支持该设置。尤其要注意具有本地计算机访问权限的云端工作模式：某些字段仅受部分支持，或需要验证。请参阅[配置参考中的工作模式兼容性说明](../config-file/config-reference.md) 。

如果用户无法使用某项功能或所需插件，请分别检查[工作空间权限](roles-and-workspace-permissions.md) 和[插件控件](apps-and-connectors.md) 。

<a name="toml-配置参考"></a>

<a name="section-78"></a>

### TOML 配置参考

以下示例展示如何在 `requirements.toml` 中实现上述策略。通过文件或 TOML 编辑器管理策略时，可以参考这些示例。使用智能体安全设置中的控件无需编辑本地文件。

以下浏览器示例默认拒绝访问，但允许访问 `https://example.com`。该站点禁止上传和完整 CDP 访问，站点访问审批仅在本轮有效：

````
[browser_use]
allow_history_access = false
allow_global_persistent_approval = false

[browser_use.default_origin_policy]
access = "deny"

[browser_use.origins."https://example.com"]
access = "allow"
uploads = "deny"
downloads = "allow"
full_cdp_access = "deny"
persistent_approval = false
access_approval_lifetime = "turn"
````

要禁用浏览器操作的自动审查，请设置 `browser_use.disable_auto_review = true`。要仅对某个源限制自动审查，请在该源的策略中设置 `auto_review = "deny"`。

对于符合条件的托管套餐，将 `browser_use.allow_webmcp` 保持为未设置或设为 `true`，即可通过工作空间策略允许用户在桌面应用的内置浏览器中使用[站点工具](../webmcp.md) 。将其设为 `false` 可关闭通过此策略授予的访问权限。在功能分批开放时已通过账号获得访问权限的用户仍可使用站点工具。实际可用性还取决于模型支持情况、浏览器设置和站点权限。

以下原生应用示例允许访问 macOS 上的计算器，默认拒绝其他应用，并禁止跨会话保留应用审批：

````
[computer_use]
default_app_access = "deny"
allow_persistent_approval = false

[computer_use.macos.bundle_ids]
"com.apple.calculator" = "allow"
````

Windows 策略可以通过 `computer_use.windows.aumids` 标识打包应用，或通过 `computer_use.windows.exes` 标识可执行文件。可执行文件规则必须包含 `publisher_name`、`product_name` 和 `access`，`binary_name` 为可选项。

有关所有受支持的字段和值，请参阅 [`requirements.toml` 参考](../config-file/config-reference.md#requirementstoml) 。如果要禁用整项功能，而不只是限制个别站点或应用，请参阅[固定功能标志](managed-configuration.md) 。

<a name="其他桌面控件"></a>

<a name="section-79"></a>

### 其他桌面控件

以下桌面控件涵盖功能可用性、锁屏使用、应用快照和设备远程控制。功能可用性和锁屏使用各有专用设置。要配置应用快照和设备远程控制，请使用以 TOML 编辑。有关桌面应用流量的目标限制，请参阅[控制桌面应用的网络目标](managed-configuration.md) 。

<a name="固定功能标志"></a>

<a name="section-80"></a>

#### 固定功能标志

对于智能体安全设置中列出的桌面功能，请打开全局 > 要求 > 桌面功能可用性。将应用内浏览器、浏览器、外部浏览器或计算机使用设为强制关闭以禁用对应功能，然后选择保存更改。对于完整 CDP 访问权限，选择禁止用户自行启用可防止用户启用此权限。即使策略允许某项功能，该功能仍须在对应产品、平台和发布阶段可用。

对于其他受支持的[功能标志](../config-file/config-basic.md) ，请选择以 TOML 编辑并编辑全局 `requirements.toml` 文档，也可以使用受支持的本地要求来源。以下示例同时固定了运行时功能和桌面专用功能的值：

````
[features]
hooks = true
unified_exec = false

# Disable surface-specific features when needed.
browser_use = false
browser_use_full_cdp_access = false
browser_use_external = false
in_app_browser = false
in_app_updates = false
computer_use = false
````

对于运行时功能，请使用 `config.toml` 的 `[features]` 表中的规范功能键。本地运行时会调整已识别的功能设置，使其符合这些固定值，并拒绝向 `config.toml` 或配置档案文件写入冲突的功能设置。

托管设置 `unified_exec = false` 保留命令执行能力，但会禁用可恢复的进程和 `write_stdin` 工具。用户无法通过自己的配置关闭此功能。

- `in_app_browser = false` 禁用内置浏览器面板。 
- `pets = false` 禁用[桌面宠物](../pets.md) 。 
- `pets_creation = false` 禁用自定义宠物创建功能。如果您允许使用宠物，用户仍可选择现有宠物或安装他人分享的宠物。 
- `in_app_updates = false` 会在支持此设置的 ChatGPT 桌面应用重启时禁用应用自带的更新程序。它不影响外部软件包部署，也不会延长对旧版应用的支持。有关设置和推出更新的指导，请参阅[管理应用更新](manage-app-updates.md) 。 
- `browser_use = false` 禁用受支持的浏览器功能。外部浏览器功能和面向原生应用的计算机使用功能各有独立控件。 
- `browser_use_full_cdp_access = false` 禁用本地运行时的完整 CDP 访问权限，包括浏览器开发者模式，并阻止 ChatGPT 桌面应用启用对应设置。 
- `browser_use_external = false` 禁止智能体通过受支持的浏览器扩展程序操作浏览器。 
- `computer_use = false` 禁用面向原生应用的计算机使用功能，包括将浏览器作为原生应用进行操作，同时禁用录制与回放以及相关安装或设置流程。 

仅禁用浏览器功能无法阻止所有浏览器访问路径。 如果允许使用计算机使用功能并允许访问对应应用，智能体仍可以将浏览器作为原生应用进行操作。浏览器功能的站点规则和功能规则不适用于这条路径。要阻止这条路径，请将计算机使用设为强制关闭（`computer_use = false`）。如果其他原生应用应继续可用，也可以[在应用规则中拒绝访问浏览器应用](managed-configuration.md) 。请分别检查外部浏览器和应用内浏览器。有关各条路径适用的控件，请参阅[浏览器会话和现有登录状态](chatgpt-work-local-security.md) 。

如果省略这些键，策略会允许使用这些功能，实际可用性仍取决于客户端、平台和发布进度。

<a name="禁用本地-codex-会话"></a>

<a name="section-81"></a>

#### 禁用本地 Codex 会话

将 `allow_local = false` 设置在 `requirements.toml` 的顶层，可阻止 Codex 在加载该策略的设备上启动会话。即使该设备上的会话要在另一台计算机上运行命令，此限制也同样适用。在桌面应用中，用户将无法再选择这台计算机作为新任务的执行位置。如果省略此键，本地会话仍受其他策略约束。

<a name="限制锁屏时使用计算机"></a>

<a name="section-82"></a>

#### 限制锁屏时使用计算机

要阻止用户在托管 Mac 上启用[锁屏使用](../computer-use.md) ，请打开全局 > 要求 > 桌面应用控件，将允许锁屏时使用设为已禁用，然后选择保存更改。对于已启用锁屏使用的 Mac，此设置不会关闭该功能。

在 TOML 编辑器中配置或通过设备管理分发时，等效要求如下：

````
[computer_use]
allow_locked_computer_use = false
````

此要求会移除用于启用锁屏使用的控件。如果该功能已启用，此要求不会将其关闭。如果省略此要求，仍以产品的常规可用性和用户的本地设置为准。

<a name="禁用应用快照"></a>

<a name="section-83"></a>

#### 禁用应用快照

受支持的客户端可以通过应用快照功能附带应用程序的快照。要为云端托管用户禁用该功能，请在智能体安全设置中选择以 TOML 编辑，设置顶层字段 `allow_appshots`，该字段位于全局 `requirements.toml` 中。对于设备托管部署，请使用适用的本地要求来源：

````
allow_appshots = false
````

在支持应用快照的客户端上，`allow_appshots = false` 会禁用该功能。如果省略此键，要求不会限制应用快照，仍会执行常规产品可用性检查。通过 `configRequirements/read` 读取生效要求的 App Server 客户端会在 `allowAppshots` 字段中收到相同限制。省略该字段或将 `null` 用作 `allowAppshots` 的值都不会禁用应用快照。

<a name="禁用设备远程控制"></a>

<a name="section-84"></a>

#### 禁用设备远程控制

要为云端托管用户禁用[设备远程控制](../remote-connections.md) ，请在智能体安全设置中选择以 TOML 编辑，设置顶层字段 `allow_remote_control`，该字段位于全局 `requirements.toml` 中。也可以在受支持的本地要求来源中设置 `allow_remote_control`：

````
allow_remote_control = false
````

在支持设备远程控制的客户端上，`allow_remote_control = false` 会禁用该功能。如果省略此键，要求不会限制设备远程控制，仍会执行常规产品可用性检查。此要求不会禁用 SSH 远程连接。

<a name="设置审批和执行权限"></a>

<a name="section-85"></a>

## 设置审批和执行权限

使用[策略限制](managed-configuration.md) 限定 Codex 可以在何种情况下请求审批。请单独[选择由谁审查这些请求](managed-configuration.md) 。您可以在[默认值](managed-configuration.md) 下设置默认审查方，也可以要求该策略涵盖的所有人使用指定的审查方。

<a name="管理员强制执行的要求requirementstoml"></a>

<a name="section-86"></a>

### 管理员强制执行的要求（requirements.toml）

要求用于约束涉及安全的设置，包括审批策略、审批审查方、自动审查策略、沙盒模式、权限配置档案、网页搜索模式、托管钩子、用户可以启用的 MCP 服务器以及可以使用的插件市场来源。解析配置（例如 `config.toml`、[配置档案文件](../config-file/config-advanced.md) 或 CLI 配置覆盖项）时，如果某个值与强制规则冲突，本地客户端会回退到兼容值并通知用户。如果配置了 `mcp_servers` 允许列表，只有当 MCP 服务器的名称和身份都与获准条目匹配时，客户端才会启用该服务器，否则会将其禁用。

要求也可以约束[功能标志](../config-file/config-basic.md) 。请使用 `[features]` 表，该表位于 `requirements.toml` 中。有些功能不涉及安全，但企业仍可以按需固定其值。省略的键不受约束。

建议使用[权限配置档案](../permissions.md) ，并配置 `allowed_permission_profiles` 和托管的 `default_permissions`。`allowed_sandbox_modes` 仅适用于仍配置 `sandbox_mode` 的旧版部署。

有关准确的键列表，请参阅[配置参考中的 `requirements.toml` 部分](../config-file/config-reference.md#requirementstoml) 。

<a name="设置审批沙盒和网页搜索限制"></a>

<a name="section-87"></a>

### 设置审批、沙盒和网页搜索限制

使用要求 > 策略限制限定受支持客户端的可选项。这些控件限定配置范围，不指定初始值。请在默认值下单独设置初始值。

1. 在全局中打开审批策略，选择允许的审批方式。例如，按需询问允许智能体为提升沙盒权限等操作请求审批。从不询问会阻止审批请求，但不会授予不受限制的执行权限。 
1. 打开沙盒模式以限制旧版沙盒的可选模式。只读限制写入，工作空间可写允许在工作空间和已配置的可写根目录内写入，完全访问权限则取消文件系统沙盒限制。请使用[权限配置档案要求](managed-configuration.md) 来管理使用权限配置档案而非 `sandbox_mode` 的部署。 
1. 在全局中打开网页搜索模式以限制网页搜索。选择缓存可允许搜索缓存结果但禁止实时搜索，选择已禁用则会关闭网页搜索。网页搜索限制独立于命令网络规则。 
1. 检查允许的选项和对应默认值，然后选择保存更改。 

如果未设置某项要求，该策略就不会对其施加限制。其他适用策略仍然有效。对不受信任的命令请求审批选项对应要求允许列表中的 `untrusted`，不会恢复已停用的显式设置 `approval_policy = "untrusted"`。对于这种情况，请遵循下方的迁移指南。

要限制网页搜索，请使用全局 > 要求 > 策略限制 > 网页搜索模式。等效的 TOML 如下：

````
allowed_web_search_modes = ["cached"] # "disabled" remains implicitly allowed
````

`allowed_web_search_modes = []` 仅允许 `"disabled"`。例如，`allowed_web_search_modes = ["cached"]` 会阻止实时网页搜索，即使在 `danger-full-access` 会话中也是如此。

<a name="设置配置默认值"></a>

<a name="section-88"></a>

### 设置配置默认值

默认值为成员提供初始配置，不会强制施加限制，也不会授予使用工作空间功能的权限。

1. 打开策略的默认值卡片。将适用于整个智能体的默认值保留在全局范围内，对于受支持的执行默认值，请使用可用的环境选项卡。 
1. 在命令执行下，选择初始审批策略和审批审查方，以及适用的沙盒模式或默认权限。审批审查方决定默认由谁审查审批请求，审批策略决定何时可以发起请求。 
1. 在网页搜索下，选择初始网页搜索模式和网页搜索上下文。在应用和工具下，检查适用于受支持应用工具的应用/连接器、开放世界工具和破坏性工具设置。 
1. 确认默认值符合要求，然后选择保存更改。 

对于没有可视化控件的受支持默认值（例如插件市场配置），请使用以 TOML 编辑。这些云端默认值遵循[常规配置优先级](../config-file/config-basic.md) 。[旧版 `managed_config.toml` 的优先级](managed-configuration.md) 有所不同，其托管默认值在启动时优先于本地配置。

<a name="requirementstoml-示例"></a>

<a name="section-89"></a>

### requirements.toml 示例

此示例会阻止 `--ask-for-approval never` 和 `--sandbox danger-full-access`（包括 `--yolo`）：

````
allowed_approval_policies = ["untrusted", "on-request"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
````

这里的 `untrusted` 保留由 `trust_level = "untrusted"` 派生的更严格的审批行为，但仍不支持显式设置 `approval_policy = "untrusted"`。

<a name="从已停用的-untrusted-审批策略迁移"></a>

<a name="section-90"></a>

### 从已停用的 `untrusted` 审批策略迁移

Codex 和 ChatGPT 不再支持 `approval_policy = "untrusted"`。请从托管默认值、旧版 `managed_config.toml` 以及任何设置了该值的用户、项目、配置档案或启动配置中移除它。

对于交互式只读使用场景，请选择 `approval_policy = "on-request"`，并搭配托管要求允许的只读沙盒或权限配置档案。沙盒允许的命令无需审批即可运行。

要保留更严格的命令审批，请省略显式 `approval_policy`，将 `trust_level = "untrusted"` 写入用户级 `~/.codex/config.toml` 的项目条目，并将 `untrusted` 保留在 `allowed_approval_policies` 中。这也会禁用项目本地配置。显式设置 `on-request` 会覆盖该策略。有关示例和安全方面的权衡，请参阅[从已停用的 `untrusted` 审批策略迁移](../agent-approvals-security.md) 。

<a name="configure-automatic-review-policy"></a>

<a name="配置自动审查策略"></a>

<a name="section-91"></a>

### 配置自动审查策略

在 ChatGPT 桌面应用中，如果成员尚未选择审批设置，且不在工作空间审批策略的适用范围内，Codex 会默认使用 Approve for me。如果现有策略已经实现了您期望的审批行为，则无需更改。

在管理控制台 > 智能体安全中，打开工作空间默认策略，或在覆盖设置下选择针对特定成员的策略。请将审批设置保留在全局范围内。

| 目标 | 应选择的设置 |
| --- | --- |
| 默认使用请求审批，允许成员切换 | 在默认值 > 命令执行 > 审批审查方下选择用户。 |
| 默认使用 Approve for me，允许成员切换 | 在同一项审批审查方设置中选择自动审查。 |
| 强制要求人工审查 | 在要求 > 策略限制 > 允许的审批审查方下仅选择用户。 |
| 强制要求自动审查 | 在允许的审批审查方下仅选择自动审查。 |

要允许成员切换，请同时允许两种审查方。如果您的工作空间使用 dot，请在审批策略下允许按需询问，并在允许的审批审查方下允许自动审查。这两项都不必设为默认值。

要强制要求审查，还需在审批策略下仅选择按需询问。已经获得权限的操作仍可无需审查直接运行。[浏览器操作](managed-configuration.md) 有独立的自动审查控件。

选择保存更改，然后[在成员的设备上验证策略](managed-configuration.md) 。

<a name="在-toml-中设置审查方要求"></a>

<a name="section-92"></a>

#### 在 TOML 中设置审查方要求

要直接设置审查方要求，请选择以 TOML 编辑。以下全局 `requirements.toml` 示例要求对符合条件的请求使用自动审查。

````
allowed_approval_policies = ["on-request"]
allowed_approvals_reviewers = ["auto_review"]
````

要强制要求人工审查，请将 `"auto_review"` 替换为 `"user"`，该值位于 `allowed_approvals_reviewers` 中。要允许任选一种审查方，请同时包含这两个值。

<a name="自定义审查方的规则"></a>

<a name="section-93"></a>

#### 自定义审查方的规则

例如，您可以允许 Codex 在排查问题时读取生产环境日志，同时拒绝重启生产环境服务的请求。请以[完整的自动审查策略](../sandboxing/auto-review.md) 为基础，编辑相关规则，然后将 `guardian_policy_config` 设为完整的策略文本，该字段位于全局 `requirements.toml` 中。此操作会替换默认策略，因此请包含所有要保留的规则。托管策略的优先级高于本地审查规则。

<a name="控制可用的权限配置档案"></a>

<a name="section-94"></a>

### 控制可用的权限配置档案

使用默认值 > 命令执行 > 默认权限选择用户初始使用的内置配置档案。要限定用户可选的配置档案或定义自定义配置档案，请使用以 TOML 编辑，配置全局范围或受支持的执行环境范围内适用的 `requirements.toml`。仅选择默认值不会限制可用配置档案。

使用 `allowed_permission_profiles` 控制用户可以选择哪些内置和自定义[权限配置档案](../permissions.md) 。它在权限配置档案中起到与 `allowed_sandbox_modes` 在沙盒模式中相同的作用。请根据用户选择权限的方式使用相应的允许列表。

如果存在此表，它就是获准配置档案的完整列表。设为 `true` 的配置档案可用，省略或设为 `false` 的配置档案均不可用，包括未来 Codex 版本新增的内置配置档案。

<a name="允许标准配置档案"></a>

<a name="section-95"></a>

#### 允许标准配置档案

此策略允许只读访问和工作空间访问，但不允许完全访问：

````
default_permissions = ":workspace"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
# ":danger-full-access" is omitted, so it is denied.
````

<a name="添加遵循最小权限原则的托管默认配置档案"></a>

<a name="section-96"></a>

#### 添加遵循最小权限原则的托管默认配置档案

管理员可以在同一要求来源中定义自定义配置档案。请使用组织专属的配置档案名称，避免与用户已加载配置中的名称冲突。自定义名称不能以 `:` 开头，也不能使用保留名称 `filesystem`。

例如：

````
default_permissions = "acme_review_only"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
acme_review_only = true
# ":danger-full-access" is intentionally omitted, so it is denied.

[permissions.acme_review_only]
description = "Review code without modifying the workspace."
extends = ":read-only"
````

<a name="仅允许企业定义的配置档案"></a>

<a name="section-97"></a>

#### 仅允许企业定义的配置档案

如果用户只能选择管理员定义的配置档案，请省略所有内置配置档案：

````
default_permissions = "acme_workspace"

[allowed_permission_profiles]
acme_workspace = true

[permissions.acme_workspace]
description = "Workspace access with sensitive files denied."
extends = ":workspace"

[permissions.acme_workspace.filesystem]
glob_scan_max_depth = 3

[permissions.acme_workspace.filesystem.":workspace_roots"]
"**/*.env" = "deny"
````

自定义配置档案可以继承 `:workspace`，即使用户不能直接选择内置的 `:workspace` 配置档案。

<a name="禁用其他来源允许的配置档案"></a>

<a name="section-98"></a>

#### 禁用其他来源允许的配置档案

权限允许列表按配置档案名称合并。由于云端要求的优先级高于系统要求，您可以在云端要求中使用 `false` 禁用系统文件允许的配置档案。

云端要求：

````
default_permissions = ":read-only"

[allowed_permission_profiles]
":read-only" = true
":workspace" = false
````

系统要求：

````
[allowed_permission_profiles]
":read-only" = true
":workspace" = true  # Not honored because cloud requirements set this to false.
````

请将 `default_permissions` 显式设为允许的配置档案。如果省略此项，本地运行时要默认使用 `:workspace`，必须同时明确允许 `:workspace` 和 `:read-only`。如果没有 `allowed_permission_profiles`，托管要求不会限制用户可选择的配置档案名称。每个条目都必须指向内置配置档案，或已加载的配置或要求来源中定义的自定义配置档案。在托管要求中定义自定义配置档案，即可集中控制其行为。

<a name="强制执行禁止读取要求"></a>

<a name="section-99"></a>

### 强制执行禁止读取要求

使用以 TOML 编辑，在适用的全局或受支持执行环境的 `requirements.toml` 中添加文件系统限制。这些限制会阻止读取敏感路径。仅设置只读默认值不会隐藏文件。

管理员可以通过 `[permissions.filesystem]` 禁止读取指定路径或与 glob 模式匹配的路径。用户无法通过本地配置放宽这些要求。

````
[permissions.filesystem]
deny_read = [
  # values can be absolute paths...
  "/**/*.env",
  # ...or relative to $HOME/%USERPROFILE% using `~`.
  "~/.ssh",
  # But relative paths starting with `./` are not allowed.
]
````

存在禁止读取要求时，本地运行时会拒绝完全访问权限，将本地执行限制在只读或工作空间沙盒中，以便执行这些要求。在原生 Windows 环境中，托管的 `deny_read` 适用于直接操作文件的工具。shell 子进程读取文件时不使用此沙盒规则。

<a name="按主机覆盖沙盒要求"></a>

<a name="section-100"></a>

### 按主机覆盖沙盒要求

在智能体安全设置中使用以 TOML 编辑编写主机专属要求。环境控件用于选择执行环境，主机模式用于在受支持的运行时中选择匹配的机器。

如果需要在同一托管策略中对不同主机应用不同的沙盒要求，请使用 `[[remote_sandbox_config]]`。例如，您可以为笔记本电脑保留较严格的默认值，同时允许匹配的开发机或 CI 运行器写入工作空间。目前，主机专属条目仅覆盖 `allowed_sandbox_modes`：

````
allowed_sandbox_modes = ["read-only"]

[[remote_sandbox_config]]
hostname_patterns = ["*.devbox.example.com", "runner-??.ci.example.com"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
````

本地运行时会尽可能解析主机名，并将每个 `hostname_patterns` 条目与解析结果进行比较。如果能获取完全限定域名，会优先使用该域名，否则使用本地主机名。匹配不区分大小写。`*` 匹配任意字符序列，`?` 匹配单个字符。

在同一要求来源中，以第一个匹配的 `[[remote_sandbox_config]]` 条目为准。如果没有匹配条目，本地运行时会保留顶层 `allowed_sandbox_modes`。主机名匹配仅用于选择策略，请勿将其作为设备身份已通过验证的凭据。

<a name="通过要求强制执行命令规则"></a>

<a name="section-101"></a>

### 通过要求强制执行命令规则

在智能体安全设置中使用以 TOML 编辑，向全局 `requirements.toml` 添加命令规则和 MCP 服务器限制。命令规则指定匹配的命令需要审批还是禁止执行，MCP 限制则限定客户端可以启用哪些身份的服务器。审批策略控件无法编写这两类规则。

管理员也可以在 `requirements.toml` 中使用 `[rules]` 表强制执行限制性命令规则。这些规则会与常规 `.rules` 文件合并，并且仍以最严格的决定为准。

与 `.rules` 不同，要求中的规则必须指定 `decision`，其值必须是 `"prompt"` 或 `"forbidden"`，不能是 `"allow"`。

````
[rules]
prefix_rules = [
  { pattern = [{ token = "rm" }], decision = "forbidden", justification = "Use git clean -fd instead." },
  { pattern = [{ token = "git" }, { any_of = ["push", "commit"] }], decision = "prompt", justification = "Require review before mutating history." },
]
````

要限制本地客户端可以启用的 MCP 服务器，请添加 `mcp_servers` 允许列表。对于 stdio 服务器，按 `command` 匹配。对于可流式传输的 HTTP 服务器，按 `url` 匹配：

````
[mcp_servers.docs]
identity = { command = "codex-mcp" }

[mcp_servers.remote]
identity = { url = "https://example.com/mcp" }
````

字符串形式的 `identity.command` 仅匹配配置的 `command`，不会检查 `args`、`cwd`、`env` 或 `env_vars`。

要约束完整的 stdio 调用，请匹配可执行文件及每个位置参数：

````
[mcp_servers.internal.identity]
command = { executable = "/usr/local/bin/codex-mcp", args = [
  { match = "exact", value = "serve" },
  { match = "prefix", value = "--workspace=" },
] }
````

可执行文件、参数数量和参数顺序都必须匹配。参数规则和 URL 规则支持 `exact`、`prefix` 以及针对完整值的 `regex` 匹配。结构化命令规则仍不会检查 `cwd`、`env` 或 `env_vars`。插件附带的 MCP 服务器在 `plugins.<plugin>.mcp_servers.<server>` 下使用相同的身份结构。

如果存在 `mcp_servers` 但其内容为空，本地客户端会禁用所有 MCP 服务器。

<a name="配置网络访问"></a>

<a name="section-102"></a>

## 配置网络访问

命令网络访问和桌面应用网络访问使用不同的控件。请先使用网络使用控件配置受支持的命令流量，检查环境和运行时限制，然后根据需要单独配置桌面应用要求。有关浏览器站点规则，请参阅[控制浏览器和计算机使用](managed-configuration.md) 。

<a name="对原生客户端请求使用系统代理"></a>

<a name="section-103"></a>

### 对原生客户端请求使用系统代理

实验性设置 `features.respect_system_proxy` 允许 ChatGPT 桌面应用和 Codex 使用的原生 Codex 运行时通过操作系统的代理设置发送自身的网络请求。如果设备需要系统代理或代理自动配置（PAC），请启用此设置。其默认值为 `false`。

将以下内容添加到受支持的 `config.toml` 默认值来源或 [`managed_config.toml`](managed-configuration.md)  中：

````
[features]
respect_system_proxy = true
````

无法通过项目本地配置启用此设置。对于 macOS MDM，请在 [`config_toml_base64`](managed-configuration.md)  中包含相同的 TOML。更改本地配置后，请重启客户端。要关闭此功能，请在最初启用它的配置来源中将其设为 `false`。

<a name="登录和云端默认值"></a>

<a name="section-104"></a>

#### 登录和云端默认值

独立的 `system_proxy_fallback` 功能默认启用。连接失败后，即使 `respect_system_proxy` 为 `false`，该功能也可以通过系统代理重试受支持的登录请求和云端配置请求。借助此回退机制，受支持的客户端即使未在本地启用系统代理设置，也可能成功登录并获取云端默认值。仅禁用 `respect_system_proxy` 不会禁用回退机制。

如果无法直接访问，且回退机制不可用、已禁用或未成功，请在登录前在本地部署 `respect_system_proxy`。

<a name="适用范围和限制"></a>

<a name="section-105"></a>

#### 适用范围和限制

请使用计划部署的客户端版本，在实际要使用的网络上验证登录和需要身份验证的请求。请注意以下限制：

- 请求范围： 此设置适用于 Codex 运行时自身的网络客户端，无法配置所有 ChatGPT 桌面应用请求、浏览器请求、插件进程或 shell 命令。它不会强制执行目标允许列表，也不保证阻止直连。有关受支持的流量，请参阅[命令网络要求](managed-configuration.md) 和[桌面应用网络要求](managed-configuration.md) 。 
- 平台支持： macOS 和 Windows 支持原生系统代理发现。如果无法从系统解析代理，运行时会使用显式配置的代理环境设置（如有），否则直接连接。其他平台采用相同的回退方式，使用代理环境设置或直连，不执行原生系统代理发现。 
- PAC 路由： 运行时从 PAC 结果中选择一条路由。如果连接失败，不会尝试结果中后续的代理或 `DIRECT` 条目。 
- Windows 身份验证： 受支持的版本可在建立隧道时，通过 Negotiate 或 NTLM 使用已登录 Windows 用户的凭据响应 HTTP `407` 代理身份验证质询。不支持要求身份验证令牌与代理 TLS 连接绑定的 HTTPS 代理。 

<a name="配置网络访问要求"></a>

<a name="section-106"></a>

### 配置网络访问要求

如果策略验证工具会移除 `[network_proxy]`，请使用其别名 `[experimental_network]`。Windows 对托管命令网络访问的支持有限。

在智能体安全设置中，使用要求 > 网络使用控件管理受支持的命令网络访问。在全局中配置共享基线，或在可用的本地环境或 Codex 云端环境选项卡中配置特定环境的执行设置。

1. 将托管网络设为开启，对托管命令流量应用域名规则。仅添加域名规则不会激活托管代理。 
1. 在网络规则下选择添加网络规则。输入域名，例如 `api.openai.com` 或 `**.example.com`，不要包含 URL 协议方案或路径。选择允许或拒绝作为访问权限，然后选择保存规则更新草稿。对其他目标重复此步骤。 
1. 如果不允许用户设置和针对单个域名的审批扩大托管允许列表，请将仅允许管理员添加的域名设为开启。请添加必要的允许条目。只有拒绝条目的列表不会允许访问其他目标。 
1. 对于需要本地监听器或私有网络目标的工作流，请检查允许本地网络访问。本地直连可能绕过代理的域名规则。更改此设置前，请查看下方的 Codex 云端连接限制。 
1. 检查继承的规则和验证消息，然后选择保存更改。在每个受影响的执行环境中，分别测试一个应成功的请求和一个应被阻止的请求。 

将托管网络设为关闭会清除在该范围内编写的网络规则，并显式保存关闭状态，但不会禁用互联网访问。选择未设置会移除在该范围内编写的网络设置，使适用的策略或运行时默认值能够生效。移除环境设置后，继承的全局规则可能会重新生效。对于高级网络字段或可视化编辑器无法表示的现有旧版域名列表，请使用以 TOML 编辑。

使用 `[network_proxy]` 或其别名 `[experimental_network]` 在 `requirements.toml` 中配置托管网络。每个配置层只使用一个表名。如果不同层使用不同的表名，仍按常规的要求优先级处理。

在托管表中设置 `enabled = true` 即可启动代理，无需启用用户设置 `features.network_proxy`。当前沙盒也必须允许命令访问网络。

````
[experimental_network]
enabled = true
managed_allowed_domains_only = true

[experimental_network.domains]
"api.openai.com" = "allow"
"**.example.com" = "allow"
"blocked.example.com" = "deny"
"**.exfil.example.com" = "deny"
````

仅在满足以下条件时使用 `experimental_network.managed_allowed_domains_only = true`：管理员同时定义了 `"allow"` 条目，将其列在 `[experimental_network.domains]` 中，并且希望只允许这些规则指定的目标。如果设为 `true` 却没有托管允许规则，用户添加的域名允许规则将不再生效。请勿将规范的 `domains` 映射与旧版 `allowed_domains` 或 `denied_domains` 列表混用。

`*.example.com` 仅匹配子域名。`**.example.com` 匹配根域名及其子域名。如果拒绝规则和允许规则都匹配，以拒绝规则为准。

域名语法、本地和私有目标规则、拒绝优先于允许的行为以及 DNS 重绑定限制，均与[智能体审批与安全](../agent-approvals-security.md) 中介绍的沙盒网络行为相同。

代理负责转发在沙盒内运行的本地命令的网络流量。浏览器工具在访问某个源之前，也会检查托管网络拒绝规则和排他性允许列表。这项策略检查独立进行，浏览器流量不会因此经过命令代理。该代理不会筛选网页搜索、应用和连接器、MCP 服务器、原生应用流量、Codex 服务请求或其他功能专属流量。请使用各项功能对应的控件：

- 使用 `allowed_web_search_modes` 限制网页搜索。 
- 使用 `features.apps = false` 禁用应用和连接器集成，并在受支持的客户端上使用 `features.plugins = false` 禁用插件。 
- 使用托管的 `mcp_servers` 允许列表限制 MCP 服务器。 
- 使用 `browser_use`、`in_app_browser` 和 `computer_use` 等功能要求限制浏览器和计算机使用功能。 
- 对于受支持的托管 Codex 云端命令，除了检查智能体安全设置，还要检查环境的互联网设置。即使智能体安全策略允许访问某个域名，环境仍可能阻止访问。 

请分别测试普通命令和策略允许的全面沙盒权限提升。全面提升沙盒权限的请求一旦获批，命令就可能绕过托管命令代理。请参阅[网络隔离](../agent-approvals-security.md) 。

没有实际获准的目标： 如果同时启用托管网络和仅允许管理员添加的域名，普通托管命令必须有显式配置或继承的允许条目才能访问目标。保存前，请检查[实际获准的目标](agent-security.md) 。

Codex 云端的本地和私有网络连接： 如果云端命令无法访问已获准的域名，请检查 `allow_local_binding` 的实际生效值。继承的关闭设置可能会阻止访问上游代理。有关云端专用的默认值和覆盖设置，请参阅 [Codex 云端的本地和私有网络连接](agent-security.md) 。

环境要求为空时，全局要求会生效。将托管网络设为关闭与云端环境的互联网访问设置是两项独立的设置。有关执行范围的详细信息，请参阅[智能体安全执行控件](agent-security.md) 。

<a name="网络策略优先级和运行时限制"></a>

<a name="section-107"></a>

### 网络策略优先级和运行时限制

在同一策略中，优先级从高到低依次为：特定操作系统的环境覆盖设置 → 所有操作系统的环境覆盖设置 → 全局设置。不同策略之间，即使低优先级策略更具体，也仍以高优先级策略为准。某些要求使用字段专属的合并规则。运行时会强制执行最终解析出的要求。请将以下字段特有的网络行为与策略优先级区分开来。

以下示例比较同一策略内的环境设置和全局设置，前提是已配置托管网络，且没有更高优先级的策略更改相关值。示例说明不同字段的合并方式和运行时行为。

<a name="按环境设置不同的域名访问权限"></a>

<a name="section-108"></a>

#### 按环境设置不同的域名访问权限

对于同一策略中的同一条域名规则，管理员可以通过环境覆盖设置允许全局规则拒绝的域名，也可以拒绝全局规则允许的域名。如果没有环境覆盖设置，则继承全局规则。其他生效的拒绝规则或访问控件仍可能阻止请求。

域名规则的合并方式

| 全局规则 | 环境规则 | 域名策略结果 |
| --- | --- | --- |
| 拒绝 | 允许 | 环境覆盖设置允许访问，但须满足下述条件。 |
| 允许 | 拒绝 | 在该环境中阻止访问。 |
| 允许 | 允许 | 这些域名规则允许访问。 |
| 拒绝 | 拒绝 | 这些域名规则阻止访问。 |
| 允许或拒绝 | 无覆盖设置 | 继承全局规则。 |

以上结果针对同一策略中的同一个域名键，且没有更高优先级的策略更改结果。优先级较高的值会替换同一个键的值，其他继承的键仍然保留。允许规则无法绕过其他匹配的拒绝规则，例如继承的通配符规则。空的环境映射不会清除继承的规则。

示例： 在全局设置中拒绝 `packages.example.com`，并在开发环境中允许该域名。满足上述条件时，开发环境可以允许访问该域名。如果没有覆盖设置，生产环境会继承全局拒绝规则。

请确认已部署的执行器支持这些合并规则。常规托管执行器的支持范围仍需验证。

云端编排器有以下限制。云端运行时不支持托管的 HTTP/SOCKS 监听端口或监听非回环地址的代理。套接字规则的支持情况取决于执行路径。下表列出的本地执行设置不能用作受支持的编排器配置。

<a name="其他网络运行时限制"></a>

<a name="section-109"></a>

#### 其他网络运行时限制

下列字段均属于托管的 `network_proxy` 表（也可使用表名 `experimental_network`），位于 `requirements.toml` 中。箭头左侧为全局值，右侧为同一策略中的环境值。这些本地执行示例并不表示编排器支持相同设置。

| 设置和尝试覆盖的值 | 运行时行为 | 管理员操作 |
| --- | --- | --- |
| domains：deny → allow | 在受支持的路径上，环境中的允许值会替换同一全局域名键的值。其他匹配的拒绝规则仍然适用。 | 在已部署的执行器上分别测试应允许和应阻止的请求。 |
| `managed_allowed_domains_only`：true → false | 请勿根据域名键的合并方式推断允许列表是否具有排他性。如果实际生效的设置为 `enabled = true` 和 `managed_allowed_domains_only = true`，普通命令必须有生效的允许条目才能访问网络目标。 | 检查生效的设置和继承的允许条目。仅含拒绝条目的策略不会允许访问互联网上的其他目标。 |
| `allow_local_binding`：false → true | 在受支持的 Codex 云端代理路径上，显式设置 false 可能阻止访问上游代理。受支持的更高优先级云端覆盖项可以更改该值。 | 检查生效值的来源和执行器的支持情况。请勿将云端默认值应用于本地环境。 |

代理激活、允许列表的排他性、上游代理行为和 Unix 套接字规则都取决于具体执行器。请勿将域名键的合并方式套用到这些设置上。请核实实际生效的值，并测试已部署的运行时。有关 Codex 云端的本地和私有网络连接，请参阅[配置网络访问要求](managed-configuration.md) 。

<a name="推出前验证实际行为"></a>

<a name="section-110"></a>

#### 推出前验证实际行为

测试工作流实际使用的目标、本地监听器、代理行为和套接字路径。在每个受影响的环境中，分别检查一个应成功的操作和一个应被阻止的操作。确认已部署的运行时版本支持您使用的每项设置。

<a name="控制桌面应用的网络目标"></a>

<a name="section-111"></a>

### 控制桌面应用的网络目标

在智能体安全设置中使用以 TOML 编辑，在全局范围内配置这些桌面专属要求。网络使用控件界面管理的是命令网络访问，使用单独的策略。

使用 `[application.network]` 表限制桌面应用的网络目标，该表位于 `requirements.toml` 中。设置 `enabled = true` 后，外部请求必须使用 HTTPS 或 WSS，且必须与值为 `"allow"` 的域名完全匹配。这些域名在 `[application.network.domains]` 中定义。子域名不会自动获准。域名映射为空时，不允许访问任何外部目标。有关受支持的键，请参阅[配置参考](../config-file/config-reference.md) 。

此策略独立于命令网络访问策略和浏览器源规则。它不会限制原生模块或派生进程的网络目标，也不管理云端工作模式中的执行。

<a name="配置插件和托管钩子"></a>

<a name="section-112"></a>

## 配置插件和托管钩子

对于以下任务，请使用智能体安全设置中的以 TOML 编辑或受支持的本地配置来源。市场默认值、强制插件限制和托管钩子各有不同用途，请选择与所需策略对应的任务。

<a name="配置插件市场和默认值"></a>

<a name="section-113"></a>

### 配置插件市场和默认值

使用智能体安全 > 以 TOML 编辑，在全局 `config.toml` 文档中定义本地或 Git 市场以及插件默认值。也可以通过系统 `config.toml` 分发这些设置。这些设置提供市场和插件的初始配置，不会强制执行策略。要限制成员可以使用的来源，请配置[市场来源要求](managed-configuration.md) 。

有关配置键，请参阅[配置参考](../config-file/config-reference.md) 。有关覆盖设置，请参阅[配置优先级](../config-file/config-basic.md) 。有关项目级配置，请参阅[代码仓库的插件设置](https://developers.openai.com/zh-Hans/plugins/build/plugins#enable-or-disable-a-plugin-for-a-repo) 。[工作空间的 GitHub 导入与同步](plugin-management.md) 单独管理。

<a name="控制插件可用性"></a>

<a name="section-114"></a>

### 控制插件可用性

在智能体安全设置中使用以 TOML 编辑，在全局 `requirements.toml` 中配置强制执行的插件功能设置，或通过本地要求向设备托管的客户端分发这些设置。默认值 > 应用和工具 > 应用/连接器设置应用工具的默认值，无法代替强制执行的 `features.plugins` 开关。有关工作空间插件权限，请参阅[应用和连接器](apps-and-connectors.md) 。

要在受支持的本地客户端中关闭插件，请将 `features.plugins` 设为 `false`，并将该设置写入 `requirements.toml`：

````
features.plugins = false
````

用户使用 API 密钥登录 Codex 时，此设置同样适用。有关受支持的配置，请参阅 [`features.plugins` 参考](../config-file/config-reference.md#requirementstoml) 。

<a name="限制插件市场来源"></a>

<a name="section-115"></a>

### 限制插件市场来源

使用以 TOML 编辑，在全局 `requirements.toml` 中配置市场来源要求，或通过本地要求进行分发。这些规则限制用户可以添加和使用哪些本地或 Git 来源，独立于[市场默认值](managed-configuration.md) 。

要限制插件市场来源，请设置 `restrict_to_allowed_sources = true` 并定义一条或多条来源规则：

````
[marketplaces]
restrict_to_allowed_sources = true

[marketplaces.allowed_sources.company_plugins]
source = "git"
url = "https://github.com/example/company-plugins.git"
ref = "main"

[marketplaces.allowed_sources.internal_git]
source = "host_pattern"
host_pattern = '^git\.example\.com$'

[marketplaces.allowed_sources.local_plugins]
source = "local"
path = "/opt/company/codex-plugins"
````

Git 规则匹配规范化后的代码仓库 URL。如果指定了 `ref`，还必须与其完全匹配。主机模式是用于匹配小写 Git 主机名的正则表达式。使用 `^` 和 `$` 可匹配整个主机名。本地规则要求使用规范化的绝对路径。有关完整模式和合并行为，请参阅 [`requirements.toml` 参考](../config-file/config-reference.md#requirementstoml) 。

如果来源不匹配，这些要求会拒绝添加市场、安装插件以及刷新已配置的 Git 市场等操作。运行时也会据此筛选已配置的市场及其插件。

OpenAI 精选的 Git 市场（包括 API 密钥目录）也必须与来源允许列表匹配。要允许这些市场，请添加以下 Git 来源，且不要指定 `ref` 限制：

````
[marketplaces.allowed_sources.openai_curated]
source = "git"
url = "https://github.com/openai/plugins.git"
````

要排除精选目录，请省略该来源，并确保没有更宽泛的主机规则允许该来源。随客户端附带的插件和远程安装的工作空间插件独立于这项精选 Git 来源策略。

这些来源限制仅适用于支持插件市场操作的本地客户端，即桌面应用中的 ChatGPT 和 Codex，以及 Codex CLI。它们不会控制 ChatGPT 网页版或移动版中的插件使用，也不会向 IDE 扩展程序添加插件。

<a name="通过要求强制执行托管钩子"></a>

<a name="section-116"></a>

### 通过要求强制执行托管钩子

在智能体安全设置中，打开全局 > 要求 > 以 TOML 编辑。对于具有本地计算机访问权限的工作模式和 dot，请在全局 `requirements.toml` 中配置受支持的 `mcp_tool` 处理程序。部署前，请测试回调连接，并验证回调超时时的实际行为。有关受支持的事件和回调失败时的行为，请参阅[云端编排中的钩子](../hooks.md) 。

对于本地 Codex，请通过设备管理工具分发钩子脚本。要确保用户禁用钩子后仍会执行这些脚本，请将 `[features].hooks = true` 固定在 `requirements.toml` 中。有关脚本路径以及如何仅允许托管钩子，请参阅[托管钩子配置示例](../hooks.md) 。

<a name="了解策略范围和优先级"></a>

<a name="section-117"></a>

## 了解策略范围和优先级

本节介绍如何检查策略的适用范围、要求的合并方式、客户端接收云端托管设置的方式，以及如何验证结果。

对于具有本地访问权限的工作模式和 dot，启用托管策略后，受支持的全局策略管理共享的云端编排器，适用的本地执行要求管理已连接的计算机。工作模式的云端容器保留现有的云端工作模式策略，受支持的设备控件仍适用于本地执行。Codex 沿用现有配置行为。托管配置不会授予工作空间席位或功能访问权限。有关这些权限的控制方式，请参阅[角色和工作空间权限](roles-and-workspace-permissions.md) 。

<a name="agent-security-and-local-computer-access"></a>

<a name="智能体安全与云端工作模式的本地计算机访问"></a>

<a name="section-118"></a>

### 智能体安全与云端工作模式的本地计算机访问

在管理控制台中使用智能体安全功能管理策略和配置。该功能已取代原来的“策略与配置”。无论是否允许云端工作模式访问本地计算机，都可以在管理控制台中使用智能体安全功能。现有策略、分配和顺序均会保留。请在智能体安全设置中检查现有策略。云端工作模式的本地计算机访问需要单独启用。有关迁移指南，请参阅[智能体安全](agent-security.md) 。

将策略自动化迁移到智能体安全之前：

1. 找出受影响的集成。清点用于更新策略的 Terraform 配置和脚本，并记录它们管理的策略。

1. 使用策略 API 管理全局设置。要管理本地或 Codex 云端设置，请使用智能体安全界面。迁移后，现有全局 API 工作流仍可使用。请测试脚本和 Terraform 集成，并确认策略分配和顺序保持不变。

1. 完成必要的更改并测试自动化流程。验证预期更新是否应用到了正确的智能体安全策略，并确认相应限制得到强制执行。

迁移策略不会授予工作模式或 dot 访问本地计算机的权限。建议在推出前检查或创建策略，但启用访问的确认流程不要求先创建策略。在启用允许访问本地计算机之前，请检查已迁移的基线。如果当前仅通过 MDM 分发策略，请先创建云端基线。只要任一云端策略启用了 `enforce_residency`，工作模式和 dot 的允许访问本地计算机选项就都会被禁用。此保护措施不会配置工作空间的数据驻留设置，本身也不会禁用云端工作模式或 dot。

通过环境覆盖设置，可以在同一策略中按环境调整受支持的设置。在同一策略中，优先级从高到低依次为：特定操作系统的环境覆盖设置 → 所有操作系统的环境覆盖设置 → 全局设置。不同策略之间，即使低优先级策略更具体，也仍以高优先级策略为准。某些要求使用字段专属的合并规则。请确认您的工作空间提供哪些覆盖设置编辑器和字段。

如果工作流使用钩子，请在启用本地访问前[确认哪些钩子可在云端编排时运行](../hooks.md) 。

<a name="位置和优先级"></a>

<a name="section-119"></a>

### 位置和优先级

本地执行会按以下顺序应用要求，优先级由低到高。此顺序也适用于云端工作模式访问本地计算机时在本地执行的步骤：

1. 系统 `requirements.toml`（在 Linux 和 macOS 等 Unix 系统上位于 `/etc/codex/requirements.toml`，在 Windows 上位于 `%ProgramData%\OpenAI\Codex\requirements.toml`）。 
1. 通过云端配置包分发的智能体安全要求。 
1. 本地客户端会重新解释为要求的旧版 `managed_config.toml` 字段。 
1. 通过 `com.openai.codex:requirements_toml_base64` 分发的 macOS 托管偏好设置（MDM）。 

高优先级配置层会覆盖低优先级配置层中的普通标量值和列表值。表按键合并，而规则、钩子和文件系统限制等要求则按照各字段的规则组合。请查阅 [`requirements.toml` 参考](../config-file/config-reference.md#requirementstoml) 了解当前模式，不要假设所有字段的合并方式都相同。

为保持向后兼容，受支持的本地客户端会将旧版 `approval_policy`、`approvals_reviewer` 和 `sandbox_mode` 字段重新解释为要求。此转换会在必要时添加兼容选项。要显式指定允许列表，请使用 `requirements.toml`。

<a name="precedence-for-synced-work"></a>

<a name="云端工作模式访问本地计算机时的优先级"></a>

<a name="section-120"></a>

### 云端工作模式访问本地计算机时的优先级

对于具有本地访问权限的工作模式和 dot，请区分全局编排器策略和执行策略。适用的本地要求管理已连接的计算机。工作模式的云端容器和 dot 云端计算机使用自己的执行配置和要求，不使用其他执行器采用的托管环境配置包。

对于本地执行，MDM 和旧版托管设备要求的优先级高于智能体安全要求。设备上的系统要求文件优先级低于智能体安全要求。在每项策略内，先解析特定操作系统的环境覆盖设置，再解析所有操作系统的环境覆盖设置，最后解析全局设置。不同策略之间，以策略优先级为准，与设置的具体程度无关。

| 控制项 | 未启用同步的本地工作模式和本地 Codex | 云端工作模式访问本地计算机 |
| --- | --- | --- |
| 企业要求 | 遵循上述本地要求顺序。 | 适用于本地执行器。工作模式的云端容器保留现有的云端工作模式策略。 |
| 设备执行限制 | 由受支持的本地控件强制执行。 | 遵循上述本地要求顺序，其中 MDM 和旧版要求的优先级高于智能体安全要求。 |
| 环境覆盖设置 | 使用对应产品的配置模型。 | 在同一策略内，依次采用特定操作系统的环境覆盖设置、所有操作系统的环境覆盖设置和全局设置。低优先级策略不会因为设置更具体而优先。 |

要求施加约束，配置默认值提供初始值。对于具有本地访问权限的工作模式和 dot，启用托管策略后，受支持的全局策略通过共享的云端编排器生效。适用的本地 `requirements.toml` 要求管理已连接计算机上的执行。工作模式的云端容器和 dot 云端计算机使用自己的执行配置和要求，不使用其他类型执行器采用的托管环境配置包。本地执行限制不会自动应用于这些云端计算机。请检查云端功能权限，并分别测试本地和云端执行。

请将审批、网页搜索等编排器控件保留在全局范围内。如果提供审批策略、审批审查方和网页搜索模式的控件，请使用相应控件。其他受支持字段请通过 TOML 配置。有关字段列表和执行范围，请参阅[配置参考](../config-file/config-reference.md) 。

<a name="云端托管要求"></a>

<a name="section-121"></a>

### 云端托管要求

当用户使用受支持套餐的 ChatGPT 账号登录时，受支持的本地客户端可以收到由管理员强制执行、与工作空间关联的要求。这是与 `requirements.toml` 兼容的策略分发渠道，不会授予工作空间访问权限，也不会取代工作空间基于角色的访问控制（RBAC）。身份验证要求必须[在本地管理](managed-configuration.md) 。

通过[智能体安全控件](managed-configuration.md) 配置常见要求。如果策略仅允许按需审批，以及只读或 workspace-write 沙盒，请配置审批策略和沙盒模式，这两项设置位于策略限制下。如果还需要在受支持的 shell 入口点运行前请求审批，请选择以 TOML 编辑，将 `[rules]` 表添加到全局 `requirements.toml` 中。

完整的等效 TOML 如下：

````
allowed_approval_policies = ["on-request"]
allowed_sandbox_modes = ["read-only", "workspace-write"]

[rules]
prefix_rules = [
  { pattern = [{ any_of = ["bash", "sh", "zsh"] }], decision = "prompt", justification = "Require explicit approval for shell entry points" },
]
````

将策略分配给预期用户或群组。

服务会选择适用于当前登录身份的企业托管要求层。本地客户端会结合[位置和优先级](managed-configuration.md) 中介绍的其他要求来源评估这些层。请使用当前管理界面在工作空间中创建和分配策略。请勿依赖复制的群组匹配算法。匹配行为由管理服务控制，可以独立于本地要求格式发生变化。

有关受支持的键和示例，请参阅 [requirements.toml 示例](managed-configuration.md) 和 [`requirements.toml` 参考](../config-file/config-reference.md#requirementstoml) 。

<a name="本地客户端如何应用云端托管要求"></a>

<a name="section-122"></a>

#### 本地客户端如何应用云端托管要求

以下加载和缓存行为适用于受支持的本地客户端。如果任务已经在运行，并通过云端工作模式访问本地计算机，不能据此确定更改后的云端策略何时对该任务生效。依赖更改后的限制前，请验证实际生效的策略。

当用户启动受支持的本地客户端，并使用受支持套餐的 ChatGPT 账号登录时，客户端会先检查是否存在与身份匹配的有效缓存条目。如果没有有效条目，客户端会获取适用的配置包，必要时重试，并在成功后写入已签名的缓存条目。如果请求失败或超时，且没有可用的有效缓存，云端配置包加载操作会返回错误，客户端不会悄然跳过云端托管要求层启动。

处理完缓存后，客户端会将云端要求与上述其他要求层组合。后台刷新会更新缓存的配置包，供后续加载配置时使用。这不能保证已运行的任务会立即使用更改后的策略。部分桌面设置需要重启应用。如果看到重启提示，请按提示操作，并在依赖更改前验证实际生效的设置。

<a name="验证管理员和员工的使用体验"></a>

<a name="section-123"></a>

### 验证管理员和员工的使用体验

为每项托管策略指定负责人，记录应接收该策略的用户或群组，并记录每项文件系统、网络、审批或权限配置档案限制的业务原因。

请使用具有预期权限的用户账号，分别测试一个获准的工作流和一个应被阻止的工作流。在受支持的客户端中检查实际生效的设置。仅分配工作空间角色或群组并不能强制执行本地运行时限制。

在智能体安全设置中，使用测试策略检查哪些策略与所选成员、群组或角色匹配。在可编辑的会话中，此操作会检查当前草稿，但不会保存。结果仅显示策略匹配情况，不能反映最终合并的配置，也不能说明客户端是否强制执行某项限制。保存后，请在每个相关客户端和执行路径上测试应允许和应阻止的工作流。

<a name="部署由设备管理的配置"></a>

<a name="section-124"></a>

## 部署由设备管理的配置

请使用本地系统要求或 MDM 管理身份验证限制和设备托管策略。旧版 `managed_config.toml` 机制的启动优先级与智能体安全设置中的默认值不同。MDM 工作流同时涵盖要求和旧版默认值。

有关适用于桌面应用内浏览活动的 Chrome 策略，请参阅[使用 MDM 管理桌面浏览器策略](desktop-browser-policies.md) 。

<a name="在本地管理身份验证"></a>

<a name="section-125"></a>

### 在本地管理身份验证

请将 `allowed_login_methods`、`allowed_chatgpt_workspaces`、`cli_auth_credentials_store` 和 `chatgpt_base_url` 设置在本地系统 `requirements.toml` 或 macOS MDM 要求中。Codex 会忽略云端托管要求中的这四个字段。本地身份验证要求会在加载凭据和 Codex 获取云端策略前生效。

要强制用户通过 ChatGPT 登录获准的工作空间，并将凭据保存在操作系统凭据存储中，请使用以下配置：

````
allowed_login_methods = ["chatgpt"]
allowed_chatgpt_workspaces = ["00000000-0000-0000-0000-000000000000"]
cli_auth_credentials_store = "keyring"
````

`allowed_login_methods` 接受 `chatgpt`、`api` 或两者。如果省略，该设置不会限制登录方式。如果设置了列表，则必须至少包含一种方式。`api` 允许 API 身份验证，包括通过 Amazon Bedrock 进行身份验证。工作空间限制也适用于 [Codex 访问令牌](access-tokens.md) 。

用户配置的 `forced_login_method` 和 `forced_chatgpt_workspace_id` 必须符合要求。用户选择的工作空间也必须在托管工作空间允许列表中。如果没有匹配的工作空间，则无法通过 ChatGPT 登录。如果策略允许，API 身份验证仍可使用。如果没有可用的登录方式，Codex 将拒绝启动。

有关凭据存储模式和服务 URL 配置，请参阅[要求参考](../config-file/config-reference.md#requirementstoml) 。

<a name="强制执行-opentelemetry-设置"></a>

<a name="section-126"></a>

### 强制执行 OpenTelemetry 设置

使用 `[otel]` 表（位于 `requirements.toml` 中），可以为 Codex CLI 和 macOS 桌面应用分别配置日志、追踪和指标的导出器。您还可以标记环境，并控制 Codex 导出的内容。

将 `otel.log_sse_deltas` 设为 `false` 后，Codex 会跳过名称以 `.delta` 结尾的成功流式事件，仍会记录错误、完成事件和指标。

以下示例将日志发送到 OTLP/HTTP 收集器，每个工具结果最多记录 256 字节的 UTF-8 文本。日志不包含提示词文本、最终回复文本或自动审批评估结果。

````
[otel]
environment = "prod"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
log_user_prompt = false
log_agent_responses = false
log_guardian_assessments = false
tool_result = { max_bytes = 256 }
span_attributes = { team = "platform" }
tracestate = { acme = { region = "eu" } }
````

托管值会覆盖本地配置。对于 `exporter`、`trace_exporter` 和 `metrics_exporter`，每个导出器的完整定义（包括请求头和 TLS 设置）均取自设置了该导出器的最高优先级要求。每个标量设置以及整个 `tool_result` 表也分别采用为其提供值的最高优先级要求中的值。如果所有要求层均省略某项设置，用户仍可自行配置该项。

Span 属性按属性名合并。`tracestate` 字段按成员名和字段名合并。对于匹配的条目，以优先级较高的值为准。其他条目仍然有效，空的元数据表不会清除这些条目。有关导出器选项和日志内容，请参阅[可观测性与遥测](../config-file/config-advanced.md) 。

<a name="托管收集器凭据"></a>

<a name="section-127"></a>

### 托管收集器凭据

使用托管的请求头辅助程序刷新 OTLP/HTTP 收集器凭据。

将辅助程序安装到由管理员控制的目录，并授予 Codex 用户执行该程序的权限。Codex 会直接从该目录运行辅助程序。请在同一要求层中设置辅助程序的绝对路径，并配置使用它的导出器。可以使用系统 `requirements.toml` 或 macOS MDM。

````
[otel]
headers_helper = "/opt/company/bin/otel-auth"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
````

辅助程序可以为 `exporter`、`trace_exporter` 和 `metrics_exporter` 提供请求头。如果另一要求层替换了某个导出器，替换后的导出器会使用自己的请求头。OTLP/gRPC 导出器不使用此辅助程序。

有关辅助程序的输出格式、刷新间隔以及刷新失败时的行为，请参阅[刷新收集器凭据](../config-file/config-advanced.md) 。

<a name="迁移-nfs-上的-sqlite-数据库"></a>

<a name="section-128"></a>

### 迁移 NFS 上的 SQLite 数据库

在 Linux 上，Codex 在 NFS 上创建 SQLite 数据库时使用 `DELETE` 日志模式。要迁移使用预写日志（WAL）的现有数据库，请将 `unsafe_enforce_sqlite_journal_mode = true` 写入 `requirements.toml` 的顶层。此设置默认关闭。启用后，Codex 会先迁移数据库，然后才以可写方式打开数据库。

NFS 挂载必须支持跨主机的 POSIX 锁。`nolock` 和 `local_lock=all` 等挂载选项会导致这些锁无法正常工作。在每台主机上停止所有使用这些数据库的 SQLite 客户端，包括 Codex。然后只启动一个 Codex 实例，迁移成功之前，其他所有客户端都必须保持停止状态。运行该实例的用户需要对数据库目录和迁移锁具有写权限。替换后的文件保留原文件的 Unix 权限位，归运行该实例的用户所有。迁移不会复制原文件的所有者、所属组或扩展访问控制列表。Codex 会将原文件保存在私有备份目录中。

<a name="托管默认值managed_configtoml"></a>

<a name="section-129"></a>

### 托管默认值（`managed_config.toml`）

对于受支持的云端托管初始值，请使用[智能体安全设置中的默认值](managed-configuration.md) 。本节介绍由设备管理的旧版 `managed_config.toml` 机制及其不同的启动优先级。在智能体安全设置中编辑默认值不会将 `managed_config.toml` 文件部署到成员设备。

托管默认值决定受支持的本地客户端启动时采用的配置。启动时，它们会覆盖用户的本地 `config.toml` 和任何 CLI `--config` 覆盖项。用户仍可以在当前运行期间更改这些设置，下次启动客户端时会重新应用默认值。

对于使用 ChatGPT 登录 Codex 的用户，GPT-5.5 已于 2026 年 10 月 14 日太平洋夏令时间中午（UTC 19:00）停用。如果托管默认值、macOS MDM 配置描述文件或已保存的配置为这些用户固定了 `gpt-5.5`，请将其替换为可用模型。管理员为受影响的用户启用 `gpt-6.2-sol` 后，请选择该模型。OpenAI API 和使用 API 密钥进行身份验证的 Codex 会话不受影响。请参阅[工作空间模型可用性](workspace-model-availability.md) 。

对于仍固定使用 `gpt-5.4` 或 `gpt-5.4-mini` 的配置，请遵循 [GPT-5.4 迁移指南](workspace-model-availability.md) 。

请确保托管默认值符合要求，本地运行时会拒绝不允许的值。

<a name="优先级和配置分层"></a>

<a name="section-130"></a>

#### 优先级和配置分层

本地运行时按以下顺序组合出实际生效的配置（上层覆盖下层）：

- 托管偏好设置（macOS MDM，优先级最高） 
- `managed_config.toml`（系统/托管文件） 
- `config.toml`（用户的基础配置） 

CLI `--config key=value` 覆盖项作用于基础配置，但会被托管层覆盖。因此，即使提供本地标志，每次运行时仍会从托管默认值开始。

云端 `config.toml` 使用[常规配置优先级](../config-file/config-basic.md) ，不采用上述旧版顺序。云端 `requirements.toml` 使用[要求优先级](managed-configuration.md) 。

<a name="文件位置"></a>

<a name="section-131"></a>

#### 文件位置

- Linux/macOS（Unix）：`/etc/codex/managed_config.toml` 
- Windows/非 Unix：`~/.codex/managed_config.toml` 

如果文件不存在，本地运行时会跳过托管层。

<a name="managed_configtoml-示例"></a>

<a name="section-132"></a>

#### managed_config.toml 示例

````
# Set conservative defaults
approval_policy = "on-request"
sandbox_mode    = "workspace-write"

[sandbox_workspace_write]
network_access = false             # keep network disabled unless explicitly allowed

[otel]
environment = "prod"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
log_user_prompt = false            # keep prompts redacted
````

<a name="建议的限制措施"></a>

<a name="section-133"></a>

#### 建议的限制措施

- 对于大多数用户，建议将 `workspace-write` 与审批结合使用，仅对受控容器授予完全访问权限。 
- 除非安全审查允许访问收集器或工作流所需的域名，否则请保留 `network_access = false`。 
- 要强制执行遥测设置，请使用 [OpenTelemetry 要求](managed-configuration.md) 。除非策略允许存储提示词内容，否则请保留 `log_user_prompt = false`。 
- 定期审查本地 `config.toml` 与托管策略的差异，及时发现配置偏离。托管层的优先级应高于本地标志和文件。 

<a name="macos-托管偏好设置mdm"></a>

<a name="section-134"></a>

### macOS 托管偏好设置（MDM）

在 macOS 上，管理员可以推送设备配置描述文件，通过以下位置提供经 base64 编码的 TOML 载荷：

- 偏好设置域：`com.openai.codex` 
- 键： 

  - `config_toml_base64`（托管默认值） 
  - `requirements_toml_base64`（要求） 

本地运行时会将这些“托管偏好设置”载荷解析为 TOML。对于托管默认值（`config_toml_base64`），托管偏好设置具有最高优先级。对于要求（`requirements_toml_base64`），优先级遵循[要求顺序](managed-configuration.md) 。要求侧的 `[features]` 表同样适用于 `requirements_toml_base64`，其中也应使用规范的功能键。

<a name="mdm-设置流程"></a>

<a name="section-135"></a>

#### MDM 设置流程

本地运行时支持标准 macOS MDM 载荷，因此您可以使用 `Jamf Pro`、`Fleet` 或 `Kandji` 等工具分发设置。简单的部署流程如下：

1. 编写托管载荷的 TOML，并使用 `base64` 编码（不换行）。 
1. 在 MDM 配置描述文件的 `com.openai.codex` 域下，将编码后的字符串填入 `config_toml_base64`（托管默认值）或 `requirements_toml_base64`（要求）。 
1. 推送配置描述文件，然后请用户重启受支持的本地客户端，并确认启动配置摘要中显示的是托管值。 
1. 撤销或更改策略时，请更新托管载荷。客户端下次启动时会读取更新后的偏好设置。 

请避免在载荷中嵌入密钥等机密信息或频繁变化的动态值。与其他 MDM 设置一样，托管 TOML 也应纳入变更管理。

---

[全书目录](../../CATALOG.md) · [上一章 · 浏览器策略](desktop-browser-policies.md) · [下一章 · 自托管团队配置](configuration-server.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/managed-configuration)
