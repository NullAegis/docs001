# Codex 手册（Markdown）（3/6）

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual--part-2.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-4.md)

<details>
<summary>本章目录</summary>

- [Configuration, Authentication, and Models](#section-892)

</details>

<a name="section-892"></a>

## Configuration, Authentication, and Models

<a id="configuration-auth-and-models"></a>

Config files, auth flows, model selection, and configuration reference material.

<a name="section-893"></a>

### Configuration Reference

Source: [Configuration Reference](config-file/config-reference.md)

Use this page as a searchable reference for Codex configuration files. For conceptual guidance and examples, start with [Config basics](config-file/config-basic.md) and [Advanced Config](config-file/config-advanced.md).

<a name="section-894"></a>

#### Settings for Local computer access with Work Cloud

With Local computer access with Work Cloud enabled, OpenAI's cloud coordinates the task while supported tools run in the cloud or on a connected computer. Requirements set limits; configuration values provide defaults.

Use the policy API to manage Global settings. To manage Local or Codex Cloud settings, use the Agent Security UI. Existing Global API workflows remain available after migration. Test your scripts and Terraform integrations, and confirm that policy assignments and ordering are unchanged. Support for a `requirements.toml` field does not by itself establish API compatibility.

| Setting or setting family                                           | Scope in Local computer access with Work Cloud                                                                                   | Guidance                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Approval policies and review requirements                           | Global orchestrator policy when managed policy is enabled                                                                        | Keep approval and review controls in Global. Environment overrides cannot change orchestrator controls. Local execution and cloud-container execution have separate policy scopes.                                                                                                                                                                                                                                                                  |
| Managed apps, MCP servers, plugins, marketplaces, and command rules | Global policy                                                                                                                    | Keep these controls global. Do not treat the field's presence in a schema as proof that the field can be edited per environment.                                                                                                                                                                                                                                                                                                                    |
| File, sandbox, and portable network requirements                    | Local execution                                                                                                                  | For local execution, MDM and legacy managed-device requirements rank above Agent Security. The device's system requirements file ranks below Agent Security. The new enterprise `requirements.toml` configuration does not apply to Work cloud containers, which retain existing Work Cloud policies.                                                                                                                                               |
| Platform-specific executor controls                                 | Computer running the step                                                                                                        | Support depends on the executor and platform.                                                                                                                                                                                                                                                                                                                                                                                                       |
| Managed hooks                                                       | Where enabled, admin-defined MCP hooks that run on the cloud coordinator (orchestrator) for supported lifecycle and tool events. | Before relying on these hooks, test the callback connection, confirm the events it receives, and check how failures affect the task. MCP hooks do not provide a complete Compliance API audit trail. Command, local-config, and plugin hooks are unsupported with cloud orchestration, even when tools execute locally. Existing supported hooks still apply to local-only Work and Codex threads where orchestration and execution are both local. |
| Proxy listener addresses, ports, and process settings               | Not portable environment policy                                                                                                  | Managed HTTP/SOCKS listener ports and non-loopback proxy listeners are unsupported by the cloud runtime; socket-rule support depends on the execution path. Custom proxy configuration is separate from supported destination restrictions.                                                                                                                                                                                                         |
| App-only settings and ordinary local defaults                       | Not necessarily consumed by cloud coordination                                                                                   | App-enforced controls can remain effective even when Local computer access with Work Cloud does not consume them. Cloud delivery and cloud-browser behavior need separate validation.                                                                                                                                                                                                                                                               |

<a name="section-895"></a>

#### Agent Security requirements for Local computer access with Work Cloud

For Work with local access and dots, supported Global policy applies to the shared cloud orchestrator when managed policy is enabled. Local execution requirements govern the connected computer. Work cloud containers and dots cloud computers use their own execution configuration and requirements. Test local and cloud controls separately.

<a name="section-896"></a>

#### Exposed in the Agent Security UI

- Allowed approval policies
- Allowed approval reviewers (`allowed_approvals_reviewers`)
- Allowed web search modes

<a name="section-897"></a>

#### Configured through TOML

- `auto_review`
- `guardian_policy_config`
- `apps`
- `mcp_servers`
- `plugins`
- `rules`

These orchestrator requirements stay in Global. They do not configure shared cloud capability permissions or make local execution settings portable to Work cloud containers or dots cloud computers.

<a name="section-898"></a>

#### Local computer access with Work Cloud compatibility limits

Support depends on the field, how the policy is delivered, and where the task runs. Check the member's effective policy before enabling sync. Some controls need to be tested in your deployment, as noted in the table.

Within a policy, the order from highest to lowest is OS-specific environment override → all-OS environment override → Global. A higher-priority policy wins even when a lower-priority policy is more specific.

For local execution, MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file. Some requirements, including network requirements, have field-specific merge rules and runtime limits. See [Managed configuration](enterprise/managed-configuration.md) for examples.

| **Setting or family**                                                                              | **Local computer access with Work Cloud compatibility**                                                               | **Admin guidance**                                                                                                                                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sqlite_home`, `log_dir`, `model_catalog_json`                                                     | Not supported as managed cloud overrides.                                                                             | Local paths cannot move cloud storage or logs. A local model catalog does not carry over.                                                                                                                                                                                             |
| `model_provider`, `model_providers`                                                                | Not supported in managed Local computer access with Work Cloud requirements or configuration.                         | Custom inference gateways and provider connections do not carry over through these fields. This is separate from model selection.                                                                                                                                                     |
| `enforce_residency`                                                                                | Blocks Local computer access with Work Cloud when enabled in any cloud policy.                                        | If `enforce_residency` is enabled in any cloud policy, **Allow local computer access** is disabled for both Work and dots. This safeguard does not configure workspace residency or, by itself, disable Work Cloud or dots.                                                           |
| `application.network.enabled` and `application.network.domains`                                    | Not supported by Local computer access with Work Cloud.                                                               | Do not use these application-destination restrictions as Local computer access with Work Cloud command-networking controls.                                                                                                                                                           |
| `allow_browser_and_computer_use`, `in_app_browser`, `additional_developer_instructions`            | Cloud policy delivery needs validation. Local computer access with Work Cloud rejects these managed requirement keys. | Browser restrictions have app-side checks. That does not prove cloud delivery or cloud-browser enforcement. `additional_developer_instructions` requires orchestrator support.                                                                                                        |
| `experimental_network` and `permissions..network`                                                  | Partial. Supported destination and executor restrictions differ from custom proxy configuration.                      | Managed HTTP/SOCKS listener ports and non-loopback proxy listeners are unsupported by the cloud runtime; socket-rule support depends on the execution path. Local-execution merge behavior is separate. Command-network restrictions do not disable hosted search, MCP, or app tools. |
| features / `feature_requirements`, models, `computer_use`                                          | Partial.                                                                                                              | Retired switches such as `tool_search` = false, `tool_search_always_defer_mcp_tools` = false, `js_repl` = true, and `remote_control` = true are rejected. Some computer-use settings still need end-to-end validation.                                                                |
| `browser_use`, `allow_appshots`, feedback, `allow_remote_control`, marketplace source restrictions | The app or app-server enforces these controls on some policy delivery paths.                                          | App controls can still apply when Local computer access with Work Cloud ignores a field. Desktop browser site rules do not apply to Work cloud containers. Validate the actual surface and policy delivery path.                                                                      |

The configuration schema includes keys that may not work with Local computer access with Work Cloud or support environment overrides. See [Managed configuration](enterprise/managed-configuration.md) for the global baseline and precedence.

<a name="section-899"></a>

#### `config.toml`

User-level configuration lives in `~/.codex/config.toml`. You can also add project-scoped overrides in `.codex/config.toml` files. Codex loads project-scoped config files only when you trust the project.

Project-scoped config can't override machine-local provider, auth,
host-owned app request metadata, notification, configuration profile selection,
or telemetry routing keys. Codex ignores `openai_base_url`,
`chatgpt_base_url`, `apps_mcp_product_sku`, `model_provider`,
`model_providers`, `notify`, `profile`, `profiles`,
`experimental_realtime_ws_base_url`, and `otel` when they appear in a
project-local `.codex/config.toml`; put provider, notification, and telemetry
keys in user-level config instead. Config [profile files](config-file/config-advanced.md#profiles) live next to
`config.toml` as `$CODEX_HOME/profile-name.config.toml`; select one with
`--profile profile-name`.

For sandbox and approval keys (`approval_policy`, `sandbox_mode`, and `sandbox_workspace_write.*`), pair this reference with [Sandbox and approvals](agent-approvals-security.md#sandbox-and-approvals), [Protected paths in writable roots](agent-approvals-security.md#protected-paths-in-writable-roots), and [Network access](agent-approvals-security.md#network-access). For beta permission profiles, see [Permissions](permissions.md).

Codex and ChatGPT no longer support `approval_policy = "untrusted"`.
Remove the setting or choose a supported policy. Project entries with
`trust_level = "untrusted"` in user-level `~/.codex/config.toml` remain supported. See
[Migrate from the retired `untrusted` approval policy](agent-approvals-security.md#migrate-from-the-retired-untrusted-approval-policy)
for examples and approval tradeoffs.

Set `model` to one available to your signed-in account or workspace. See
[model availability by plan](pricing.md#feature-availability) before using the example value.

You can find the latest JSON schema for `config.toml` [here](https://learn.chatgpt.com/docs/config-schema.json).

To get autocompletion and diagnostics when editing `config.toml` in VS Code or Cursor, you can install the [Even Better TOML](https://marketplace.visualstudio.com/items?itemName=tamasfe.even-better-toml) extension and add this line to the top of your `config.toml`:

```toml
#:schema https://developers.openai.com/codex/config-schema.json
```

Note: Rename `experimental_instructions_file` to `model_instructions_file`. Codex deprecates the old key; update existing configs to the new name.

<a name="section-900"></a>

#### `requirements.toml`

`requirements.toml` is an admin-enforced configuration file that constrains security-sensitive settings users can't override. For details, locations, and examples, see [Admin-enforced requirements](enterprise/managed-configuration.md#admin-enforced-requirements-requirementstoml).

For ChatGPT Business and Enterprise users, Codex can also apply cloud-fetched
requirements. See the security page for precedence details. To serve CLI policy from your own HTTPS endpoint, see [Self-host Codex configuration for your team](enterprise/configuration-server.md).

Use `[features]` in `requirements.toml` to pin runtime feature flags by the same
canonical keys that `config.toml` uses. Requirements can also include documented
app-only keys that don't belong in `config.toml`. Omitted keys remain
unconstrained.

Some managed requirements enforce an exact configuration value instead of an
allowlist. Users can't override an enforced path, update preference, login-shell
policy, or feedback setting.

Use `allowed_sandbox_modes` with `sandbox_mode`. For permission-profile
deployments, use `allowed_permission_profiles` with managed
`default_permissions`.

An `untrusted` entry in `allowed_approval_policies` is still valid for the
stricter approval behavior Codex derives when a project uses
`trust_level = "untrusted"`. It does not permit explicitly setting
`approval_policy = "untrusted"`.

The `[models.new_thread]` table supplies managed defaults, not enforcement.
If you explicitly override the model or reasoning effort with `--model`,
`--config`, or `--profile`, Codex ignores both `model` and
`model_reasoning_effort` in `[models.new_thread]`. `service_tier` is independent.

The browser requirements cover three separate surfaces. `in_app_browser`
controls the browser pane that a person opens and uses directly. `browser_use`
controls agent-driven work in a browser. `computer_use` controls agent-driven
work in native desktop apps.

The nested Browser Use and Computer Use policy values do not grant access by
themselves. An origin- or app-specific `allow` can override the fallback for
the same policy source, but normal feature, approval, and other policy checks
still apply. Where managed requirements and `config.toml` both apply, a `deny`
from either one wins.

| Key                                                          | Type / Values                               | Default | Details                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------------------------ | ------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `additional_developer_instructions`                          | `string`                                    |         | Managed developer instructions added as a separate developer message. Codex rejects instructions that exceed a limit of 10,000 estimated tokens, including context markers.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `allow_appshots`                                             | `boolean`                                   |         | Set to `false` to disable Appshots for managed users. If omitted, Appshots remain unconstrained by requirements and follow normal product availability.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `allow_browser_and_computer_use`                             | `boolean`                                   |         | Set to `false` to block both agent-driven Browser Use and native-app Computer Use. Setting it to `true` or omitting it does not enable either feature; the remaining feature, policy, and approval checks still apply.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `allow_local`                                                | `boolean`                                   |         | Set to `false` to prevent Codex from starting sessions on the device that loads these requirements. This also applies when the session would run commands remotely. If omitted, this requirement doesn't restrict local sessions.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `allow_login_shell`                                          | `boolean`                                   |         | Enforce whether shell tools can start a login shell.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `allow_managed_hooks_only`                                   | `boolean`                                   |         | When `true`, Codex skips user, project, session, and plugin hooks while still allowing managed hooks from `requirements.toml` and other managed config layers.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `allow_remote_control`                                       | `boolean`                                   |         | Set to `false` to disable device remote control for managed users. If omitted, device remote control remains unconstrained by requirements and follows normal product availability.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `allowed_approval_policies`                                  | `array`                                     |         | Allowed approval policies, such as `on-request`, `never`, and `granular`. Include `untrusted` to permit the stricter policy derived from an untrusted project; it cannot be selected directly with `approval_policy`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `allowed_approvals_reviewers`                                | `array`                                     |         | Allowed values for `approvals_reviewer`, such as `user` and `auto_review`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `allowed_chatgpt_workspaces`                                 | `array`                                     |         | Restrict ChatGPT login, including Codex access tokens, to the listed workspace IDs. An empty list disables ChatGPT login; API authentication remains available when permitted. Set through the local system requirements file or macOS MDM; cloud-managed values are ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `allowed_login_methods`                                      | `array`                                     |         | Allow `chatgpt`, `api`, or both. If omitted, this setting doesn't restrict login methods. If set, the list must contain at least one method. `api` permits API authentication, including Amazon Bedrock. Set through the local system requirements file or macOS MDM. Cloud-managed values are ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `allowed_permission_profiles`                                | `table`                                     |         | Complete list of allowed permission profiles. Profiles set to `true` are allowed. Profiles that are omitted or set to `false` are denied, including profiles added in future versions. When requirements sources are combined, entries are matched by profile name.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `allowed_permission_profiles.`                               | `boolean`                                   |         | Allow or deny a built-in or custom permission profile defined in a loaded config or requirements source. A later, higher-precedence requirements source can use `false` to turn off a profile allowed by an earlier, lower-precedence source.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `allowed_sandbox_modes`                                      | `array`                                     |         | Allowed values for `sandbox_mode`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `allowed_web_search_modes`                                   | `array`                                     |         | Allowed values for `web_search` (`disabled`, `cached`, `indexed`, `live`). `disabled` is always allowed; an empty list effectively allows only `disabled`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `application`                                                | `table`                                     |         | Managed desktop application requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `application.network`                                        | `table`                                     |         | Destination restrictions for desktop app network requests, separate from command networking and browser origin rules. This doesn't impose destination restrictions on native modules or spawned processes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `application.network.domains`                                | `table`                                     |         | Exact domain rules for desktop app requests. Enabled policies allow HTTPS and WSS requests only to explicitly allowed domains; subdomains aren't implicitly allowed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `application.network.domains.`                               | `allow \| deny`                             |         | Allow or deny an exact domain. Use domain names without URL schemes, ports, or wildcards.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `application.network.enabled`                                | `boolean`                                   |         | Defaults to true when the table is present. When true, external desktop app requests require an explicitly allowed domain. An empty domain map allows no external destinations. An absent application network policy or false value doesn't restrict destinations through this policy.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `application.storage`                                        | `table`                                     |         | Pin storage locations for newly created work on desktop builds that support managed storage. Each path independently overrides the local preference. Storage settings do not restrict filesystem access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `application.storage.default_project_parent`                 | `string (absolute path)`                    |         | Parent directory for new local projects created with Start from scratch.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `application.storage.projectless_workspace_root`             | `string (absolute path)`                    |         | Root directory for new chats created without a project.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `apps`                                                       | `table`                                     |         | Managed app requirements keyed by app identifier. Requirements can disable an app or constrain approval behavior for individual tools.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `apps..enabled`                                              | `boolean`                                   |         | Set to `false` to disable an app. A disabled requirement remains restrictive when multiple requirements sources are merged.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `apps..tools..approval_mode`                                 | `auto \| prompt \| writes \| approve`       |         | Set the managed approval mode for one app tool.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `auto_review`                                                | `table`                                     |         | Managed automatic-review requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `auto_review.ignore_rules`                                   | `array`                                     |         | Full model slugs for which Codex ignores `allow` prefix rules in command execution policy. Match the slug exactly, including its provider namespace when present; unlike `required_on_models`, this does not accept a namespace-free alias. Deny and network rules still apply.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `auto_review.required_on_models`                             | `array`                                     |         | Model slugs that must use automatic review. Slugs must be non-empty, omit provider namespaces, and have no surrounding whitespace. Lists from multiple requirements sources are combined.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `browser_use`                                                | `table`                                     |         | Managed requirements for agent-driven Browser Use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `browser_use.allow_global_persistent_approval`               | `boolean`                                   |         | Set to `false` to prevent Browser Use from creating or honoring `Always allow` approvals that cover every site, such as allowing downloads from any site. Existing saved approvals are ignored, not deleted. Setting it to `true` or omitting it does not create an approval.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `browser_use.allow_history_access`                           | `boolean`                                   |         | Set to `false` to prevent Browser Use from reading browser history. Setting it to `true` or omitting it leaves normal history settings and availability checks in place.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `browser_use.allow_webmcp`                                   | `boolean`                                   |         | Allow site tools (WebMCP) through workspace policy on eligible managed plans. Both `true` and an unset value allow access through this policy. Setting `false` turns off this path. Users can still have access through their account rollout. Browser settings and site permissions apply.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `browser_use.default_origin_policy`                          | `table`                                     |         | Fallback for each Browser Use setting when no matching entry under `browser_use.origins` defines it. A matching origin rule replaces the fallback for that source. Codex then applies the stricter result from managed requirements and user configuration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `browser_use.default_origin_policy.access`                   | `allow \| deny`                             |         | Use `deny` to block Browser Use on origins that use the fallback. A denied origin also blocks uploads, downloads, full browser debugging access, and automatic review there. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `browser_use.default_origin_policy.access_approval_lifetime` | `turn \| thread`                            |         | Set how long a non-persistent site-access approval lasts: `turn` limits it to the current turn, and `thread` keeps it for the rest of the current thread. `persistent_approval` separately controls whether `Always allow` is available. The product default is `thread`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `browser_use.default_origin_policy.auto_review`              | `allow \| deny`                             |         | Use `deny` to skip automatic review on origins that use the fallback and ask the user for approval instead. `allow` leaves automatic review available when other settings allow it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `browser_use.default_origin_policy.downloads`                | `allow \| deny`                             |         | Use `deny` to block Browser Use downloads on origins that use the fallback. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `browser_use.default_origin_policy.full_cdp_access`          | `allow \| deny`                             |         | Use `deny` to block full Chrome DevTools Protocol (CDP) access on origins that use the fallback. `allow` only lets normal opt-in and approval checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `browser_use.default_origin_policy.persistent_approval`      | `boolean`                                   |         | Set to `false` to prevent Browser Use from saving or honoring an `Always allow` approval on origins that use the fallback. Approvals for the current turn or thread can still apply. `true` makes `Always allow` available when otherwise permitted but does not create an approval.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `browser_use.default_origin_policy.uploads`                  | `allow \| deny`                             |         | Use `deny` to block Browser Use uploads on origins that use the fallback. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `browser_use.disable_auto_review`                            | `boolean`                                   |         | Set to `true` to skip automatic review for Browser Use and ask the user for approval instead. Setting it to `false` or omitting it leaves automatic review available when other settings allow it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `browser_use.extension`                                      | `table`                                     |         | Managed settings for Browser Use in supported Chromium browser extensions.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `browser_use.extension.request_headers`                      | `array`                                     |         | Add up to 16 HTTP headers to requests from agent-controlled tabs in supported Chromium extensions. Use an empty list to send no managed headers.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `browser_use.extension.request_headers[].name`               | `string`                                    |         | Header name. Reserved names, including `Authorization` and `Cookie`, are prohibited. Names and values support `{{session_id}}` as their only substitution.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `browser_use.extension.request_headers[].value`              | `string`                                    |         | Header value to send with matching browser requests.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `browser_use.origins`                                        | `map`                                       |         | Origin-specific Browser Use policies. Keys use `://[:]` with `http` or `https`. Use an exact host, `*.example.com` for subdomains only, or `**.example.com` for the base domain and its subdomains. Other `*` wildcards can span dots, so `region*.example.com` also matches `region.api.example.com`; a host of `*` matches every host for that scheme. Schemes and nondefault ports are significant; explicit default ports are normalized away. Paths, queries, embedded usernames or passwords, and wildcard schemes or ports are invalid. Quote the pattern in TOML, for example `[browser_use.origins."https://**.example.com"]`.                                                                                                                                                                                                   |
| `browser_use.origins.`                                       | `table`                                     |         | Policy for origins matching this pattern. If several patterns match, Codex uses the most restrictive value for each capability: `deny` over `allow`, `false` over `true`, and `turn` over `thread`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `browser_use.origins..access`                                | `allow \| deny`                             |         | Use `deny` to block Browser Use on matching origins. Denial also blocks uploads, downloads, full browser debugging access, and automatic review there. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `browser_use.origins..access_approval_lifetime`              | `turn \| thread`                            |         | Set how long a non-persistent site-access approval for matching origins lasts: `turn` limits it to the current turn, and `thread` keeps it for the rest of the current thread. `persistent_approval` separately controls whether `Always allow` is available.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `browser_use.origins..auto_review`                           | `allow \| deny`                             |         | Use `deny` to skip automatic review on matching origins and ask the user for approval instead. `allow` leaves automatic review available when other settings allow it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `browser_use.origins..downloads`                             | `allow \| deny`                             |         | Use `deny` to block Browser Use downloads on matching origins. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `browser_use.origins..full_cdp_access`                       | `allow \| deny`                             |         | Use `deny` to block full Chrome DevTools Protocol (CDP) access on matching origins. `allow` only lets normal opt-in and approval checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `browser_use.origins..persistent_approval`                   | `boolean`                                   |         | Set to `false` to prevent Browser Use from saving or honoring an `Always allow` approval on matching origins. Approvals for the current turn or thread can still apply. `true` makes `Always allow` available when otherwise permitted but does not create an approval.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `browser_use.origins..uploads`                               | `allow \| deny`                             |         | Use `deny` to block Browser Use uploads on matching origins. `allow` only lets normal approval and policy checks continue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `chatgpt_base_url`                                           | `string`                                    |         | Enforce the ChatGPT service base URL before authentication and cloud-policy retrieval. This doesn't configure every Codex network destination. Set through the local system requirements file or macOS MDM; cloud-managed values are ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `check_for_update_on_startup`                                | `boolean`                                   |         | Enforce whether Codex checks for updates when it starts.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `cli_auth_credentials_store`                                 | `file \| keyring \| auto \| ephemeral`      |         | Enforce the CLI credential store before authentication loads. `file` uses `CODEX_HOME/auth.json`; `keyring` requires the OS credential store; `auto` falls back to a file if the credential store is unavailable; `ephemeral` keeps credentials in memory for the current process. Set through the local system requirements file or macOS MDM; cloud-managed values are ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `computer_use`                                               | `table`                                     |         | Managed requirements for agent-driven work in native desktop apps. Managed app rules and `config.toml` app rules are both enforced; an app must be allowed by each policy source.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `computer_use.allow_locked_computer_use`                     | `boolean`                                   |         | Set to `false` to prevent users from enabling Locked Use on a managed macOS device. This requirement removes the enablement controls; it does not turn off Locked Use if it is already enabled. If omitted, normal product availability applies.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `computer_use.allow_persistent_approval`                     | `boolean`                                   |         | Set to `false` to remove the option to save app approvals across sessions. Approvals for the current session remain available. Setting it to `true` or omitting it does not approve an app.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `computer_use.default_app_access`                            | `allow \| deny`                             |         | Fallback access for native apps that do not match a platform-specific rule. `deny` blocks access. `allow` only lets normal approval and policy checks continue. The product default is `allow`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `computer_use.macos`                                         | `table`                                     |         | Computer Use app rules for macOS.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `computer_use.macos.bundle_ids`                              | `map`                                       |         | Map exact macOS bundle identifiers to `allow` or `deny`. A matching rule replaces `computer_use.default_app_access` within the same policy source. A deny from either managed requirements or user configuration still blocks access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `computer_use.macos.bundle_ids.`                             | `allow \| deny`                             |         | Use `deny` to block the exact bundle identifier. `allow` overrides only this policy source's default and still requires any other policy source and the normal approval flow to allow the app.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `computer_use.windows`                                       | `table`                                     |         | Computer Use app rules for packaged and unpackaged Windows apps.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `computer_use.windows.aumids`                                | `map`                                       |         | Map exact, registered Application User Model IDs (AUMIDs) for signed packaged apps to `allow` or `deny`. A matching rule replaces `computer_use.default_app_access` within the same policy source.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `computer_use.windows.aumids.`                               | `allow \| deny`                             |         | Use `deny` to block the exact packaged-app identity. `allow` overrides only this policy source's default and still requires any other policy source and the normal approval flow to allow the app.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `computer_use.windows.exes`                                  | `array`                                     |         | Rules for signed, unpackaged Windows executables. Rules match the executable's verified publisher and signed version information, not its path or current file name. A matching deny takes precedence over matching allows. Unsigned executables use `computer_use.default_app_access`; executables whose signed identity cannot be verified unambiguously are blocked.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `computer_use.windows.exes[].access`                         | `allow \| deny`                             |         | Required access decision for matching executables. `deny` blocks access. `allow` overrides only this policy source's default and still requires any other policy source and the normal approval flow to allow the app.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `computer_use.windows.exes[].binary_name`                    | `string`                                    |         | Optional `OriginalFilename` from the executable's signed version information. Matching is case-insensitive. If a matching publisher and product rule requires this value but the executable does not provide it, Computer Use blocks the executable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `computer_use.windows.exes[].product_name`                   | `string`                                    |         | Required exact `ProductName` from the executable's signed version information.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `computer_use.windows.exes[].publisher_name`                 | `string`                                    |         | Required exact publisher name from the executable's trusted signing certificate, formatted as a Windows X.500 distinguished name.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `config_server`                                              | `table`                                     |         | Enroll Codex with a configuration server. Set this in local administrator-controlled requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `config_server`                                              | `table`                                     |         | Enroll Codex with a configuration server through local managed requirements. Codex retrieves its policy bundle from this server. A cloud policy cannot configure its own server.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `config_server.base_url`                                     | `string (HTTPS URL)`                        |         | Base URL of the configuration server enrolled by the administrator. Codex appends /codex/config/bundle to this URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `config_server.base_url`                                     | `string`                                    |         | Required HTTPS base URL. Codex appends `/codex/config/bundle`. Omit credentials, query parameters, and fragments from the base URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `config_server.oauth`                                        | `table`                                     |         | Optional company sign-in settings. Omit this table to fetch the bundle without credentials.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `config_server.oauth`                                        | `table`                                     |         | OAuth settings for configuration server sign-in. Requires `authorization_url`, `token_url`, and a nonempty `client_id`. Optional fields are `device_authorization_url`, `resource`, `scopes` (defaults to an empty list), and `redirect_port` (nonzero). All endpoint URLs must use HTTPS.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `config_server.oauth.authorization_url`                      | `string (HTTPS URL)`                        |         | Authorization endpoint for company browser sign-in. Required when OAuth is configured.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `config_server.oauth.client_id`                              | `string`                                    |         | Public OAuth client ID registered for Codex. Required when OAuth is configured.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `config_server.oauth.redirect_port`                          | `number`                                    |         | Optional port for the browser callback on 127.0.0.1. By default, Codex chooses an available port.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `config_server.oauth.resource`                               | `string`                                    |         | Optional OAuth resource identifier required by the identity provider.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `config_server.oauth.scopes`                                 | `array`                                     |         | Optional OAuth permissions to request from the identity provider.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `config_server.oauth.token_url`                              | `string (HTTPS URL)`                        |         | Token endpoint for company sign-in and refresh. Required when OAuth is configured.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `default_permissions`                                        | `string`                                    |         | Managed default permission profile. The profile must be allowed by `allowed_permission_profiles`. Set this explicitly for predictable behavior; if omitted, Codex defaults to `:workspace` only when both `:workspace` and `:read-only` are explicitly allowed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `enforce_residency`                                          | `string`                                    |         | Require Codex service traffic to use a supported data residency. Currently accepts `us`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `features`                                                   | `table`                                     |         | Pinned feature values. Use canonical names from `config.toml` for runtime features; documented app-only requirement keys are also supported here.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `features.`                                                  | `boolean`                                   |         | Require a documented runtime or app feature to stay enabled or disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `features.api_key_cyber_access_programs`                     | `boolean`                                   |         | Allow Codex to send an explicitly selected cyber access program with requests to the built-in OpenAI provider when using API key authentication. The account and model must already have access to the program.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `features.apps`                                              | `boolean`                                   |         | Pin Apps integration availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `features.browser_annotation_api`                            | `boolean`                                   |         | Set to `false` to block website-provided annotation customizations in the built-in browser. Users can still annotate pages themselves. Set to `true` to allow customizations when the app and account support them.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `features.browser_use`                                       | `boolean`                                   |         | Set to `false` in `requirements.toml` to disable agent-driven Browser Use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `features.browser_use_external`                              | `boolean`                                   |         | Set to `false` in `requirements.toml` to prevent Codex from operating supported browsers through the ChatGPT browser extension, including existing tabs and signed-in sessions.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `features.browser_use_full_cdp_access`                       | `boolean`                                   |         | Set to `false` in `requirements.toml` to disable full Chrome DevTools Protocol access in the local runtime, including Browser Developer mode, and prevent the ChatGPT desktop app from enabling the corresponding setting. If omitted, normal product availability applies.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `features.computer_use`                                      | `boolean`                                   |         | Set to `false` in `requirements.toml` to disable Computer Use, Record & Replay, and related install or enablement flows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `features.fast_mode`                                         | `boolean`                                   |         | Allow or block Fast mode for managed users. Older app servers also use this setting to control Ultrafast mode.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `features.guardian_approval`                                 | `boolean`                                   |         | Pin Guardian approval availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `features.in_app_browser`                                    | `boolean`                                   |         | Set to `false` in `requirements.toml` to disable the built-in browser pane that users open and control directly.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `features.in_app_chat`                                       | `boolean`                                   |         | Set to `false` to hide ChatGPT conversation screens (including the separate Work screen where available) and related cloud automation UI in the ChatGPT desktop app. This setting does not block ChatGPT Voice or stop existing cloud tasks. Setting it to `true` does not bypass account, workspace-permission, or rollout checks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `features.in_app_dictation`                                  | `boolean`                                   |         | Set to `false` to disable in-app dictation in the desktop app. Setting it to `true` does not bypass other availability checks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `features.in_app_local_automation`                           | `boolean`                                   |         | Set to `false` to disable local scheduled tasks in the desktop app. Setting it to `true` does not bypass other availability checks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `features.in_app_updates`                                    | `boolean`                                   |         | Set to `false` in `requirements.toml` to disable in-app updates. Updates remain enabled by default when this requirement is omitted.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `features.in_app_voice`                                      | `boolean`                                   |         | Set to `false` to disable real-time Codex voice in the desktop app. Use `features.in_app_dictation` to manage dictation separately.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `features.memories`                                          | `boolean`                                   |         | Pin Memories availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `features.multi_agent`                                       | `boolean`                                   |         | Pin multi-agent availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `features.pets`                                              | `boolean`                                   |         | Set to `false` to disable pets in the desktop app, including pet creation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `features.pets_creation`                                     | `boolean`                                   |         | Set to `false` to disable custom pet creation in the desktop app. If you allow pets, users can still choose existing pets or install shared pets.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `features.plugin_sharing`                                    | `boolean`                                   |         | Set to `false` in cloud-managed `requirements.toml` to disable workspace sharing for locally built plugins.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `features.plugins`                                           | `boolean`                                   |         | Pin plugin availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `features.realtime_conversation`                             | `boolean`                                   |         | Set to `false` to disable the experimental `/voice` command in the Codex CLI. Do not rely on this setting to block [ChatGPT Voice](features/voice.md) in the desktop app or app-server voice sessions. Setting it to `true` does not bypass client or rollout checks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `features.remote_plugin`                                     | `boolean`                                   |         | Pin remote plugin catalog availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `features.standalone_web_search`                             | `boolean`                                   |         | Experimental. Set to `true` to keep the desktop app's native web search configuration when hosted search through MCP would otherwise be available.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `features.ultrafast_mode`                                    | `boolean`                                   |         | Allow or block Ultrafast mode for managed users. On app servers that support independent speed settings, this applies even when Fast mode is disabled. Availability depends on the model and account.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `features.workspace_dependencies`                            | `boolean`                                   |         | Pin bundled workspace-dependency runtime availability on or off for managed users.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `feedback`                                                   | `table`                                     |         | Managed feedback settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `feedback.enabled`                                           | `boolean`                                   |         | Enforce whether users can submit feedback across Codex clients.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `guardian_policy_config`                                     | `string`                                    |         | Managed Markdown text that replaces the default Auto-review policy. This takes precedence over local `[auto_review].policy`. Blank values are ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `hooks`                                                      | `table`                                     |         | Admin-enforced managed lifecycle hooks. Requires a managed hook directory and uses the same event schema as inline `[hooks]` in `config.toml`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `hooks.`                                                     | `array`                                     |         | Matcher groups for a hook event such as `PreModelRequest`, `PostModelRequest`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`, `PostCompact`, `SessionStart`, `SessionEnd`, `SubagentStart`, `SubagentStop`, `UserPromptSubmit`, or `Stop`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `hooks.[].hooks`                                             | `array`                                     |         | Hook handlers for a matcher group. Command and MCP tool hooks are supported while prompt and agent hook handlers are parsed but skipped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `hooks.[].hooks[].additionalContextLimit`                    | `integer`                                   |         | Approximate per-handler token threshold for saving oversized `additionalContext` to disk and showing the model a shorter preview. Defaults to `2500`; `0` passes the full context directly to the model. See [Large hook output](hooks.md#large-hook-output).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `hooks.[].hooks[].async`                                     | `boolean`                                   |         | Run a command hook in the background without delaying the triggering operation. Defaults to `false`; `SessionEnd` always runs synchronously. See [Run hooks in the background](hooks.md#run-hooks-in-the-background).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `hooks.[].hooks[].commandWindows`                            | `string`                                    |         | Windows-only command override for command hooks. The TOML alias `command_windows` is also accepted.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `hooks.managed_dir`                                          | `string (absolute path)`                    |         | Directory containing managed hook scripts on macOS and Linux. Codex validates that it is absolute and exists before loading managed hooks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `hooks.windows_managed_dir`                                  | `string (absolute path)`                    |         | Directory containing managed hook scripts on Windows. Codex validates that it is absolute and exists before loading managed hooks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `in_app_browser`                                             | `table`                                     |         | Requirements for the built-in browser pane. These settings do not control agent-driven Browser Use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `in_app_browser.allow_external_browser_settings_import`      | `boolean`                                   |         | Set to `false` to prevent users from importing settings or browsing data from an external browser into the built-in browser. Setting it to `true` or omitting it leaves the import available when other product checks allow it. This is a managed-only setting with no `config.toml` override.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `log_dir`                                                    | `string (path)`                             |         | Enforce the directory where Codex writes local log files.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `marketplaces`                                               | `table`                                     |         | Admin requirements for plugin marketplace sources. Rules take effect when `restrict_to_allowed_sources` is `true`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `marketplaces.allowed_sources`                               | `table`                                     |         | Allowed marketplace sources keyed by administrator-chosen rule name. Distinct names accumulate across requirements layers; fields under the same name use normal layer precedence.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `marketplaces.allowed_sources.`                              | `table`                                     |         | One allowed source rule. The final `source` value after requirements merge determines which sibling fields Codex interprets.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `marketplaces.allowed_sources..host_pattern`                 | `string`                                    |         | Regular expression required when `source = "host_pattern"`. Codex matches it against the lowercase hostname parsed from an HTTPS, SSH, or SCP-style Git source. Use `^` and `$` to require a whole-host match.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `marketplaces.allowed_sources..path`                         | `string (absolute path)`                    |         | Local marketplace directory required when `source = "local"`. Codex requires an absolute path and compares paths after normalization.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `marketplaces.allowed_sources..ref`                          | `string`                                    |         | Optional exact Git ref for a `git` rule. When omitted, the rule allows any ref for the matching repository.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `marketplaces.allowed_sources..source`                       | `git \| host_pattern \| local`              |         | Marketplace source matcher type. Use `git` for one repository, `host_pattern` for Git hosts matched by regular expression, or `local` for one directory.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `marketplaces.allowed_sources..url`                          | `string`                                    |         | Git repository URL required when `source = "git"`. Codex normalizes the configured and allowed URLs before requiring an exact repository match.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `marketplaces.restrict_to_allowed_sources`                   | `boolean`                                   |         | When `true`, require configured marketplace sources to match `allowed_sources` for marketplace add, plugin install, refresh, and runtime loading. OpenAI-curated Git catalogs, including the API-key catalog, must also match the allowlist. Bundled and remotely installed workspace plugins are separate from this curated Git source policy.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `mcp_servers`                                                | `table`                                     |         | Allowlist of MCP servers that may be enabled. Both the server name (``) and its identity must match for the MCP server to be enabled. Any configured MCP server not in the allowlist (or with a mismatched identity) is disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `mcp_servers..identity`                                      | `table`                                     |         | Identity rule for a single MCP server. Set either `command` (stdio) or `url` (streamable HTTP).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `mcp_servers..identity.command`                              | `string \| table`                           |         | Allow an MCP stdio server by exact command string, or use a matcher table to require an exact executable and ordered argument matchers. The string form doesn't inspect arguments, `cwd`, `env`, or `env_vars`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `mcp_servers..identity.command.args`                         | `array`                                     |         | Ordered argument matchers for a stdio server. The configured argument list must have the same length, and every position must match. Command matchers don't inspect `cwd`, `env`, or `env_vars`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `mcp_servers..identity.command.args[].expression`            | `string`                                    |         | Regular expression used by a `regex` argument matcher. The expression must be valid and match the complete argument value.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `mcp_servers..identity.command.args[].match`                 | `exact \| prefix \| regex`                  |         | Match operation for this argument position.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `mcp_servers..identity.command.args[].value`                 | `string`                                    |         | Value used by an `exact` or `prefix` argument matcher.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `mcp_servers..identity.command.executable`                   | `string`                                    |         | Executable that the stdio server's configured `command` must match exactly.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `mcp_servers..identity.url`                                  | `string \| table`                           |         | Allow an MCP streamable HTTP server by exact URL string, or use an `exact`, `prefix`, or `regex` value matcher table.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `mcp_servers..identity.url.expression`                       | `string`                                    |         | Regular expression used by a `regex` URL matcher. The expression must be valid and match the complete URL value.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `mcp_servers..identity.url.match`                            | `exact \| prefix \| regex`                  |         | Match operation for the configured MCP server URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `mcp_servers..identity.url.value`                            | `string`                                    |         | Value used by an `exact` or `prefix` URL matcher.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `model_catalog_json`                                         | `string (path)`                             |         | Enforce the JSON model catalog Codex uses at startup.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `model_provider`                                             | `string`                                    |         | Enforce the model provider ID, overriding local and session configuration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `model_providers`                                            | `map`                                       |         | Managed model provider definitions. Each entry replaces the complete configured provider with the same ID; fields aren't merged with the user's definition. Providers with other IDs remain available.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `model_providers.`                                           | `table`                                     |         | Complete managed provider definition. Uses the same provider fields as `config.toml`, including `name`, `base_url`, authentication, and transport settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `models`                                                     | `table`                                     |         | Contains the `[models.new_thread]` table.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `models.new_thread`                                          | `table`                                     |         | Optional defaults to apply when a new local thread starts. They take priority over user and project defaults, but can be superseded by explicit overrides.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `models.new_thread.model`                                    | `string`                                    |         | Default model for new threads. An explicit override of either the model or reasoning effort causes both fields to be ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `models.new_thread.model_reasoning_effort`                   | `string`                                    |         | Default reasoning effort for new threads. An explicit override of either the model or reasoning effort causes both fields to be ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `models.new_thread.service_tier`                             | `string`                                    |         | Default service tier for new threads. An explicit service-tier override causes this field to be ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `network_proxy`                                              | `table`                                     |         | Administrator-managed network requirements for sandboxed local commands. Codex accepts `[network_proxy]` and its alias `[experimental_network]`. Use one name per requirements layer. When enabled, these requirements can start the command network proxy without `features.network_proxy`. Browser tools separately check managed network denies and exclusive allowlists. These requirements do not route browser traffic through the proxy or control web search, apps, MCP servers, native-app traffic, or other capability-specific traffic. On supported managed Codex Cloud paths, these requirements constrain command networking alongside separate Cloud environment internet settings. Approved full sandbox escalation can bypass the command proxy where policy permits it. Work Cloud does not inherit these requirements. |
| `network_proxy.allow_local_binding`                          | `boolean`                                   |         | Permit broader local/private-network access for sandboxed networking. On the supported Codex Cloud proxy path, an explicit false can prevent upstream-proxy access even if a domain is allowed. It defaults to true only if no applicable requirement, selected network profile, or proxy feature setting provides a value. Inherited false remains explicit. A supported higher-priority Cloud override can change it without broadening Global for Local or adding domain Allow entries. Verify executor support. Do not apply this Cloud default to Local.                                                                                                                                                                                                                                                                             |
| `network_proxy.allow_upstream_proxy`                         | `boolean`                                   |         | Allow sandboxed networking to chain through an upstream proxy from the environment.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `network_proxy.allowed_domains`                              | `array`                                     |         | Administrator allow rules for sandboxed-command networking while the managed network proxy is enabled. These rules do not apply to web search, apps, or MCP servers. Do not combine this with `network_proxy.domains`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `network_proxy.dangerously_allow_all_unix_sockets`           | `boolean`                                   |         | Permit arbitrary Unix socket destinations instead of allowlist-only access. Use only in tightly controlled environments.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `network_proxy.dangerously_allow_non_loopback_proxy`         | `boolean`                                   |         | Permit non-loopback listener addresses for `[network_proxy]` requirements. Enabling it can expose listeners beyond localhost.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `network_proxy.denied_domains`                               | `array`                                     |         | List-shaped administrator deny rules for sandboxed networking. Do not combine this with `network_proxy.domains`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `network_proxy.domains`                                      | `map`                                       |         | Map-shaped administrator domain policy for sandboxed networking. Supports exact hosts, `*.example.com` for subdomains only, `**.example.com` for apex plus subdomains, and global `*` allow rules. Prefer scoped rules because `*` broadly opens public outbound access. Environment rules can replace the same Global domain key within a policy. Higher-priority values replace the same key, while other inherited keys remain. After composition, a different matching `deny`, including an inherited wildcard, still blocks a request. Empty environment maps do not clear Global rules. Verify executor support. Do not combine this with `network_proxy.allowed_domains` or `network_proxy.denied_domains`.                                                                                                                        |
| `network_proxy.domains.`                                     | `allow \| deny`                             |         | Allow or deny sandboxed network access for the matching domain pattern. A deny rule wins when several patterns match.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `network_proxy.enabled`                                      | `boolean`                                   |         | Enable sandboxed networking requirements. This does not grant network access when the active sandbox keeps command networking off.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `network_proxy.http_port`                                    | `integer`                                   |         | Loopback HTTP listener port to use for `[network_proxy]` requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `network_proxy.managed_allowed_domains_only`                 | `boolean`                                   |         | When networking requirements are enabled and this is true, ordinary user configuration and per-domain approvals cannot expand the managed proxy allowlist. With no effective configured or inherited Allow entries, ordinary managed commands have no allowed destinations. A deny-only policy does not allow the rest of the internet. This does not cover every tool or approved full sandbox escalation.                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `network_proxy.review_domains`                               | `array`                                     |         | Route matching hosts through network approval even if an allow rule matches. An explicit deny takes precedence. Approved requests still undergo DNS and private-address checks. Defaults to an empty list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `network_proxy.socks_port`                                   | `integer`                                   |         | Loopback SOCKS5 listener port to use for `[network_proxy]` requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `network_proxy.unix_sockets`                                 | `map`                                       |         | Administrator-managed Unix socket allowlist for sandboxed networking on macOS. Paths must be absolute.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `network_proxy.unix_sockets.`                                | `allow \| deny`                             |         | On macOS, `allow` adds an absolute Unix socket path to the allowlist; `deny` leaves it out. A `deny` entry cannot block a socket when allow-all Unix sockets is enabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `otel`                                                       | `table`                                     |         | Enforce the specified OpenTelemetry settings. Each exporter replaces the entire corresponding exporter definition. Span attributes and tracestate fields override only matching entries.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `otel.environment`                                           | `string`                                    |         | Enforce the environment label on telemetry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `otel.exporter`                                              | `none \| otlp-http \| otlp-grpc`            |         | Enforce the log exporter, including its endpoint, headers, and TLS settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `otel.headers_helper`                                        | `string`                                    |         | Absolute path to an OTLP/HTTP header helper in system requirements or MDM. Configure its exporters in the same requirements layer.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `otel.headers_helper_refresh_interval_ms`                    | `integer (positive)`                        |         | Managed header helper refresh interval in milliseconds. Defaults to 1740000 (29 minutes).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `otel.log_agent_responses`                                   | `boolean`                                   |         | Control whether OTLP logs include final response text from the main agent and spawned subagents.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `otel.log_guardian_assessments`                              | `boolean`                                   |         | Control whether OTLP logs include completed automatic approval assessments and their rationales.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `otel.log_sse_deltas`                                        | `boolean`                                   |         | Control whether logs include successful server-sent events whose names end in `.delta`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `otel.log_user_prompt`                                       | `boolean`                                   |         | Control whether exported logs include user prompt text.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `otel.metrics_exporter`                                      | `none \| statsig \| otlp-http \| otlp-grpc` |         | Enforce the metrics exporter. The Statsig exporter follows `analytics.enabled`. Explicit OTLP metrics exporters run independently of that setting.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `otel.span_attributes`                                       | `map`                                       |         | Enforce individual string attributes on exported spans. Higher-priority requirements win for the same attribute.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `otel.tool_result`                                           | `table`                                     |         | Enforce the tool-result log settings as a unit. An empty table enforces the default byte limit.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `otel.tool_result.max_bytes`                                 | `integer (nonnegative)`                     |         | Maximum UTF-8 bytes of tool-result text before the truncation notice in logs. Defaults to `2048` when the managed table is present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `otel.trace_exporter`                                        | `none \| otlp-http \| otlp-grpc`            |         | Enforce the trace exporter, including its endpoint, headers, and TLS settings.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `otel.tracestate`                                            | `map>`                                      |         | Enforce individual fields within W3C tracestate members. Higher-priority requirements win for the same member and field.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `permissions`                                                | `table`                                     |         | Admin-defined permission profiles keyed by profile name. Uses the same profile fields as `config.toml`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `permissions.`                                               | `table`                                     |         | Admin-defined permission profile. The name can't start with `:`, use the reserved name `filesystem`, or duplicate a profile from a loaded config. Uses the same profile fields as `config.toml`; see the Permissions guide for the complete profile schema.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `permissions.filesystem.deny_read`                           | `array`                                     |         | Admin-enforced filesystem read denials. Entries can be paths or glob patterns, and users cannot weaken them with local config.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `plugins`                                                    | `table`                                     |         | Plugin-specific MCP server allowlists keyed by plugin identifier. When this table is present, plugin-bundled servers without a matching plugin and server entry are disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `plugins..mcp_servers`                                       | `table`                                     |         | Allowlist for MCP servers bundled with one plugin. Plugin server requirements use the same exact identity and matcher forms as top-level `mcp_servers` requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `plugins..mcp_servers..identity`                             | `table`                                     |         | Identity rule for one plugin-bundled MCP server. Set either `command` (stdio) or `url` (streamable HTTP).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `plugins..mcp_servers..identity.command`                     | `string \| table`                           |         | Allow a plugin's stdio MCP server by exact command string, or use a matcher table to require an exact executable and ordered argument matchers.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `plugins..mcp_servers..identity.command.args`                | `array`                                     |         | Ordered argument matchers for a plugin-bundled stdio server. The configured argument list must have the same length, and every position must match.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `plugins..mcp_servers..identity.command.args[].expression`   | `string`                                    |         | Regular expression used by a `regex` argument matcher. The expression must match the complete argument value.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `plugins..mcp_servers..identity.command.args[].match`        | `exact \| prefix \| regex`                  |         | Match operation for this argument position.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `plugins..mcp_servers..identity.command.args[].value`        | `string`                                    |         | Value used by an `exact` or `prefix` argument matcher.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `plugins..mcp_servers..identity.command.executable`          | `string`                                    |         | Executable that the plugin-bundled stdio server's configured command must match exactly.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `plugins..mcp_servers..identity.url`                         | `string \| table`                           |         | Allow a plugin's streamable HTTP MCP server by exact URL string, or use an `exact`, `prefix`, or `regex` value matcher table.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `plugins..mcp_servers..identity.url.expression`              | `string`                                    |         | Regular expression used by a `regex` URL matcher. The expression must match the complete URL value.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `plugins..mcp_servers..identity.url.match`                   | `exact \| prefix \| regex`                  |         | Match operation for the plugin-bundled MCP server URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `plugins..mcp_servers..identity.url.value`                   | `string`                                    |         | Value used by an `exact` or `prefix` URL matcher.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `remote_sandbox_config`                                      | `array`                                     |         | Host-specific sandbox requirements. The first entry whose `hostname_patterns` match the resolved host name overrides top-level `allowed_sandbox_modes` for that requirements source. Host-specific entries currently override sandbox modes only.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `remote_sandbox_config[].allowed_sandbox_modes`              | `array`                                     |         | Allowed sandbox modes to apply when this host-specific entry matches.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `remote_sandbox_config[].hostname_patterns`                  | `array`                                     |         | Case-insensitive host name patterns. Supports `*` for any sequence of characters and `?` for one character.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `rules`                                                      | `table`                                     |         | Admin-enforced command rules merged with `.rules` files. Requirements rules must be restrictive.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `rules.prefix_rules`                                         | `array`                                     |         | List of enforced prefix rules. Each rule must include `pattern` and `decision`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `rules.prefix_rules[].decision`                              | `prompt \| forbidden`                       |         | Required. Requirements rules can only prompt or forbid (not allow).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `rules.prefix_rules[].justification`                         | `string`                                    |         | Optional non-empty rationale surfaced in approval prompts or rejection messages.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `rules.prefix_rules[].pattern`                               | `array`                                     |         | Command prefix expressed as pattern tokens. Each token sets either `token` or `any_of`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `rules.prefix_rules[].pattern[].any_of`                      | `array`                                     |         | A list of allowed alternative tokens at this position.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `rules.prefix_rules[].pattern[].token`                       | `string`                                    |         | A single literal token at this position.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `sqlite_home`                                                | `string (path)`                             |         | Enforce the directory where Codex stores SQLite-backed runtime state.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `unsafe_enforce_sqlite_journal_mode`                         | `boolean`                                   |         | On Linux, set to `true` to migrate existing SQLite databases on NFS from WAL to DELETE journaling before opening them for writes. Defaults to `false`. The mount must support POSIX locks across hosts. Keep every other SQLite client that uses the databases stopped on every host until migration succeeds. Replacements preserve file mode bits but belong to the user running the migration and do not copy the original owner, group, or extended ACLs.                                                                                                                                                                                                                                                                                                                                                                             |
| `windows`                                                    | `table`                                     |         | Native Windows sandbox requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `windows.allow_mxc`                                          | `boolean`                                   |         | Set to `false` to prohibit both explicit MXC selection and automatic selection through `features.prefer_mxc`. Omitting this requirement or setting it to `true` permits MXC but doesn't enable it or require it. Legacy implementation restrictions still apply to fallback.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `windows.allowed_sandbox_implementations`                    | `array`                                     |         | Allowed legacy native Windows sandbox implementations (`elevated` and `unelevated`). The list must not be empty. When both are allowed and no mode is selected, Codex prefers `elevated`. This list does not restrict the `mxc` sandbox when it is available.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `windows.require_mxc`                                        | `boolean`                                   |         | On Windows, set to `true` to reject any effective sandbox implementation other than MXC. Select MXC separately. If Codex cannot use it, configuration fails instead of falling back to a legacy sandbox.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

<a name="section-901"></a>

### Environment variables

Source: [Environment variables](config-file/environment-variables.md)

Codex uses `config.toml` for durable settings. Use environment variables for
shell-scoped overrides, automation secrets, installer behavior, or diagnostics.

This page lists stable public environment variables that Codex reads directly.
It does not list internal development variables, test variables, or
provider-specific secret names you choose yourself with
[`env_key`](config-file/config-advanced.md#custom-model-providers).

<a name="section-902"></a>

#### Core locations

| Variable            | Used by                                    | Default      | Description                                                                                                                                                      |
| ------------------- | ------------------------------------------ | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CODEX_HOME`        | CLI, IDE extension, app-server, installers | `~/.codex`   | Sets the root for Codex state, including config, auth, logs, sessions, skills, and standalone package metadata. If you set it, the directory must already exist. |
| `CODEX_SQLITE_HOME` | CLI and app-server state                   | `CODEX_HOME` | Sets where SQLite-backed state is stored. The `sqlite_home` config option takes precedence. Relative paths resolve from the current working directory.           |

For more about the files stored under `CODEX_HOME`, see
[Config and state locations](config-file/config-advanced.md#config-and-state-locations).
If multiple Linux hosts open the same databases, see [Run Codex with an NFS home directory](environments/network-file-systems.md).

<a name="section-903"></a>

#### Installer variables

These variables apply to the standalone install scripts served from
`https://chatgpt.com/codex/install.sh` and
`https://chatgpt.com/codex/install.ps1`.

| Variable                | Default                                                                              | Description                                                                                                                                                     |
| ----------------------- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CODEX_NON_INTERACTIVE` | `false`                                                                              | Set to `1`, `true`, or `yes` to skip installer prompts. Prompts use their default response, so use this for scripted installs and updates, not first-run setup. |
| `CODEX_INSTALL_DIR`     | `~/.local/bin` on macOS/Linux; `%LOCALAPPDATA%\Programs\OpenAI\Codex\bin` on Windows | Changes where the visible `codex` command is installed. The standalone package cache still lives under `CODEX_HOME/packages/standalone`.                        |

For unattended installs, set `CODEX_NON_INTERACTIVE=1` on the shell that runs
the downloaded installer:

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | CODEX_NON_INTERACTIVE=1 sh
```

```powershell
$env:CODEX_NON_INTERACTIVE=1; irm https://chatgpt.com/codex/install.ps1 | iex
```

<a name="section-904"></a>

#### Authentication and network

| Variable                           | Used by                                          | Description                                                                                                                                     |
| ---------------------------------- | ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `CODEX_API_KEY`                    | Exec, review, TypeScript SDK, remote exec-server | Provides an API key to a non-interactive Codex process. Set it inline rather than job-wide when running repository-controlled code.             |
| `CODEX_ACCESS_TOKEN`               | CLI, app-server, trusted automation              | Provides a ChatGPT or Codex access token for trusted automation. For persisted login, pipe it to `codex login --with-access-token`.             |
| `OPENAI_FEDERATION_RULE_ID`        | Workload identity                                | Selects the federation rule configured for the workload.                                                                                        |
| `OPENAI_IDENTITY_TOKEN_FILE`       | Workload identity                                | Points to the absolute path of the file that contains the current OIDC token or SPIFFE JWT-SVID.                                                |
| `OPENAI_WORKLOAD_IDENTITY_CONTEXT` | Workload identity                                | Optionally supplies bounded JSON identifiers for client-reported audit attribution. It does not affect authentication or authorization.         |
| `CODEX_CA_CERTIFICATE`             | HTTPS, login, and WebSocket clients              | Points to a PEM CA bundle for environments with corporate TLS interception or private root certificates. Takes precedence over `SSL_CERT_FILE`. |
| `SSL_CERT_FILE`                    | HTTPS, login, and WebSocket clients              | Fallback PEM CA bundle path when `CODEX_CA_CERTIFICATE` is unset.                                                                               |

For provider API keys, set
[`env_key`](config-file/config-advanced.md#custom-model-providers) in the model provider
configuration. Codex reads the variable named by that config, so the variable
name itself is not a fixed Codex environment variable.

For automation secret handling, see
[Use API key auth](non-interactive-mode.md#use-api-key-auth).
For access token setup, see [Access tokens](enterprise/access-tokens.md).

<a name="section-905"></a>

#### Diagnostics

| Variable   | Used by            | Description                                                                                                             |
| ---------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| `RUST_LOG` | CLI and app-server | Controls Rust log filtering and verbosity. `codex exec` defaults to `error` output unless you set a more verbose value. |

`RUST_LOG` accepts values such as `error`, `warn`, `info`, `debug`, and
`trace`. It also accepts more targeted Rust logging filters, such as
`codex_core=debug,codex_tui=debug`.

The interactive CLI records diagnostics in bounded local stores by default, but
the plaintext `codex-tui.log` file is opt-in. Set `log_dir` explicitly when you
need a plaintext log for troubleshooting:

```bash
RUST_LOG=debug codex -c log_dir=./.codex-log
tail -F ./.codex-log/codex-tui.log
```

In non-interactive mode, `codex exec` prints messages inline instead of writing
to a separate TUI log file.

<a name="section-906"></a>

### Advanced Configuration

Source: [Advanced Configuration](config-file/config-advanced.md)

Use these options when you need more control over providers, policies, and integrations. For a quick start, see [Config basics](config-file/config-basic.md).

For background on project guidance, reusable capabilities, custom slash commands, subagent workflows, and integrations, see [Customization](customization/overview.md). For configuration keys, see [Configuration Reference](config-file/config-reference.md).

<a name="section-907"></a>

#### Applying these examples to Local computer access with Work Cloud

These examples describe Codex configuration. Check the [Configuration Reference](config-file/config-reference.md) before adapting them for Local computer access with Work Cloud.

- **Policy scope:** For Work with local access and dots, supported Global policy governs the shared cloud orchestrator when managed policy is enabled; applicable local execution requirements govern the connected computer. Work cloud containers retain existing Work Cloud policies.
- **Local execution:** MDM and legacy managed-device requirements rank above Agent Security. The device's system requirements file ranks below Agent Security.
- **Enterprise hooks:** Where enabled for your workspace, this feature supports admin-defined MCP hooks that run on the cloud coordinator (orchestrator) for supported lifecycle and tool events. Command hooks and hooks from local configuration or plugins are not supported with cloud orchestration, even when tools execute locally.
- **Auditing:** Before relying on these hooks, test the callback connection, confirm the events it receives, and check how failures affect the task. MCP hooks do not provide a complete Compliance API audit trail.
- **Other settings:** Custom model providers and host-local paths do not carry over to this feature through managed configuration. Review network restrictions and field-specific merge rules in [Managed configuration](enterprise/managed-configuration.md).

See [Hooks](hooks.md) for support scope and setup guidance.

<a name="section-908"></a>

#### Profiles

Profiles let you save named configuration layers and switch between them from
the CLI. When you pass `--profile profile-name`, Codex loads
`~/.codex/config.toml`, then overlays `~/.codex/profile-name.config.toml`.
Profile names can contain letters, numbers, hyphens, and underscores.

Create a separate TOML file for each profile. Use top-level config keys in the
profile file; don't nest them under `[profiles.profile-name]`.

The example uses [GPT-6.1 Sol](models.md#gpt-6.1-sol), which requires access
for your signed-in account or workspace. If it isn't available, choose a model
you can use.

```toml
# ~/.codex/deep-review.config.toml
model = "gpt-6.1-sol"
model_reasoning_effort = "medium"
approval_policy = "on-request"
model_catalog_json = "/Users/me/.codex/model-catalogs/deep-review.json"
```

```shell
codex --profile deep-review
codex exec --profile deep-review "review this change"
```

Because the profile file is a layer above your base user config and below
project and CLI config, it only needs the values that differ from your base
config. Profile files can also override `model_catalog_json`; Codex uses the
profile value when both files set it.

In Codex 0.134.0 and later, `--profile` no longer reads `[profiles.profile-name]`
from `config.toml`, and the top-level `profile = "profile-name"` selector is no
longer supported. Move legacy profile settings into
`~/.codex/profile-name.config.toml`, then remove the matching
`[profiles.profile-name]` table and `profile = "profile-name"` selector from
`config.toml`.

<a name="section-909"></a>

#### One-off overrides from the CLI

You can edit `~/.codex/config.toml` or override configuration for a single run from the CLI:

- Prefer dedicated flags when they exist (for example, `--model`).
- Use `-c` / `--config` when you need to override an arbitrary key.

The model overrides below also require [GPT-6.1 Sol access](models.md#gpt-6.1-sol).
If you don't have access, substitute a model available to you:

```shell
# Dedicated flag
codex --model gpt-6.1-sol
# Generic key/value override (value is TOML, not JSON)
codex --config model='"gpt-6.1-sol"'
codex --config sandbox_workspace_write.network_access=true
codex --config 'shell_environment_policy.include_only=["PATH","HOME"]'
```

Notes:

- Keys can use dot notation to set nested values (for example, `mcp_servers.context7.enabled=false`).
- `--config` values are parsed as TOML. When in doubt, quote the value so your shell doesn't split it on spaces.
- If the value can't be parsed as TOML, Codex treats it as a string.

<a name="section-910"></a>

#### Config and state locations

Codex stores its local state under `CODEX_HOME` (defaults to `~/.codex`).

Common files you may see there:

- `config.toml` (your local configuration)
- `auth.json` (if you use file-based credential storage) or your OS keychain/keyring
- `history.jsonl` (if history persistence is enabled)
- Other per-user state such as logs and caches

For authentication details (including credential storage modes), see [Authentication](auth.md). For the full list of configuration keys, see [Configuration Reference](config-file/config-reference.md).

For shared defaults, rules, and skills checked into repos or system paths, see [Team Config](enterprise/admin-setup.md#step-4-standardize-local-configuration-with-team-config).

If you just need to point the built-in OpenAI provider at an LLM proxy, router, or data-residency enabled project, set `openai_base_url` in `config.toml` instead of defining a new provider. This changes the base URL for the built-in `openai` provider without requiring a separate `model_providers.` entry.

```toml
openai_base_url = "https://us.api.openai.com/v1"
```

<a name="section-911"></a>

#### Project config files (`.codex/config.toml`)

In addition to your user config, Codex reads project-scoped overrides from `.codex/config.toml` files inside your repo. Codex walks from the project root to your current working directory and loads every `.codex/config.toml` it finds. If multiple files define the same key, the closest file to your working directory wins.

For security, Codex loads project-scoped config files only when the project is trusted. If the project is untrusted, Codex ignores project `.codex/` layers, including `.codex/config.toml`, project-local hooks, and project-local rules. User and system layers remain separate and still load.

Relative paths inside a project config (for example, `model_instructions_file`) are resolved relative to the `.codex/` folder that contains the `config.toml`.

Project config files can't override settings that redirect credentials, alter
host-owned app request metadata, change provider auth, select config profiles,
or run machine-local notification/telemetry commands. Codex ignores the
following keys in project-local `.codex/config.toml` and prints a startup
warning when it sees them: `openai_base_url`, `chatgpt_base_url`,
`apps_mcp_product_sku`, `model_provider`, `model_providers`, `notify`,
`profile`, `profiles`, `experimental_realtime_ws_base_url`, and `otel`. Set
provider, notification, and telemetry keys in your user-level
`~/.codex/config.toml`; select config profiles with `--profile profile-name`
and `~/.codex/profile-name.config.toml`.

<a name="section-912"></a>

#### Hooks

Codex can also load lifecycle hooks from either `hooks.json` files or inline
`[hooks]` tables in `config.toml` files that sit next to active config layers.

In practice, the four most useful locations are:

- `~/.codex/hooks.json`
- `~/.codex/config.toml`
- `/.codex/hooks.json`
- `/.codex/config.toml`

Project-local hooks load only when the project `.codex/` layer is trusted.
User-level hooks remain independent of project trust.

Inline TOML hooks use the same event structure as `hooks.json`:

```toml
[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py"'
timeout = 30
statusMessage = "Checking Bash command"
```

If a single layer contains both `hooks.json` and inline `[hooks]`, Codex loads
both and warns. Prefer one representation per layer.

For the current event list, input fields, output behavior, and limitations, see
[Hooks](hooks.md).

<a name="section-913"></a>

#### Agent roles (`[agents]` in `config.toml`)

For subagent role configuration (`[agents]` in `config.toml`), see [Subagents](agent-configuration/subagents.md).

<a name="section-914"></a>

#### Project root detection

Codex discovers project configuration (for example, `.codex/` layers and `AGENTS.md`) by walking up from the working directory until it reaches a project root.

By default, Codex treats a directory containing `.git` as the project root. To customize this behavior, set `project_root_markers` in `config.toml`:

```toml
# Treat a directory as the project root when it contains any of these markers.
project_root_markers = [".git", ".hg", ".sl"]
```

Set `project_root_markers = []` to skip searching parent directories and treat the current working directory as the project root.

<a name="section-915"></a>

#### Custom model providers

If your organization provides a model gateway, follow
[Connect to a gateway](enterprise/connect-to-a-gateway.md)
for client setup and verification. For organization-wide deployment, see
[Roll out a gateway](enterprise/roll-out-a-gateway.md).

A model provider defines how Codex connects to a model (base URL, wire API, authentication, and optional HTTP headers). Choose a unique ID for custom providers. Codex reserves `openai`, `ollama`, `lmstudio`, `amazon-bedrock`, `amazon-bedrock-runtime`, and `gcp` for its built-in providers.

Define more providers and point `model_provider` at them:

```toml
model = "gpt-6.1-sol"
model_provider = "proxy"
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "http://proxy.example.com"
env_key = "OPENAI_API_KEY"
[model_providers.local_ollama]
name = "Ollama"
base_url = "http://localhost:11434/v1"
[model_providers.mistral]
name = "Mistral"
base_url = "https://api.mistral.ai/v1"
env_key = "MISTRAL_API_KEY"
```

If a custom provider supports the standalone web search endpoint, advertise
that capability in its provider configuration:

```toml
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "https://proxy.example.com/v1"
env_key = "OPENAI_API_KEY"
supports_standalone_web_search = true
```

The setting defaults to `false` for custom providers. Standalone web search is
under development and off by default. Setting the provider capability to `true`
doesn't enable it: the provider must support a compatible endpoint,
and the selected model and runtime must support standalone search. The
configured [`web_search` mode](web-search.md) and
managed search restrictions still apply.

Add request headers when needed:

```toml
[model_providers.example]
http_headers = { "X-Example-Header" = "example-value" }
env_http_headers = { "X-Example-Features" = "EXAMPLE_FEATURES" }
```

To sign in through your organization's identity provider, use
[native gateway OAuth](enterprise/connect-to-a-gateway.md#use-native-gateway-oauth).
Configure `[model_providers..gateway_oauth]` with the authorization and token
URLs and the public client ID. If the gateway supports device-code sign-in,
set `device_authorization_url` so CLI users can sign in over SSH.

Use command-backed authentication when a provider needs Codex to fetch bearer tokens from an external credential helper:

```toml
[model_providers.proxy]
name = "OpenAI using LLM proxy"
base_url = "https://proxy.example.com/v1"
wire_api = "responses"

[model_providers.proxy.auth]
command = "/usr/local/bin/fetch-codex-token"
args = ["--audience", "codex"]
timeout_ms = 5000
refresh_interval_ms = 300000
```

The auth command receives no `stdin` and must print the token to stdout. Codex trims surrounding whitespace, treats an empty token as an error, and refreshes proactively at `refresh_interval_ms`; set `refresh_interval_ms = 0` to refresh only after an authentication retry. Don't combine `[model_providers..auth]` with `env_key`, `experimental_bearer_token`, or `requires_openai_auth`.

<a name="section-916"></a>

#### Amazon Bedrock provider

Set `model_provider` to `amazon-bedrock` for the Bedrock Mantle endpoint or
`amazon-bedrock-runtime` for the Runtime endpoint. To select the AWS credentials
and region for Mantle, configure its `aws` table.

```toml
model_provider = "amazon-bedrock"
model = "<bedrock-model-id>"

[model_providers.amazon-bedrock.aws]
profile = "default"
region = "eu-central-1"
```

If you omit `profile`, Codex uses the standard AWS credential chain. Set
`region` to the supported Bedrock region that should handle requests.

For the full setup flow, authentication options, supported models, and feature
availability, see [Use ChatGPT and Codex with Amazon
Bedrock](https://learn.chatgpt.com/docs/amazon-bedrock).

<a name="section-917"></a>

#### Google Cloud Vertex AI provider

To use a model your project can access on Vertex AI, set the built-in provider in `config.toml`.

```toml
model_provider = "gcp"

[model_providers.gcp]
project_id = "my-project"
location = "global"
```

If you omit `project_id` or `location`, Codex reads `GOOGLE_CLOUD_PROJECT` or
`GOOGLE_CLOUD_LOCATION`, respectively. The location defaults to `global`.

To use default authentication, install the Google Cloud CLI on the machine
running Codex. To sign in locally, run `gcloud auth application-default login`.
Codex runs `gcloud auth application-default print-access-token` to obtain
access tokens.

To use a specific ADC file, set `credential_file` to its absolute path under
`[model_providers.gcp]`. Codex sets `GOOGLE_APPLICATION_CREDENTIALS` to that
path for the authentication command.

If your deployment uses a different endpoint, token command, or static
headers, configure `base_url`, `auth`, or `http_headers` under
`[model_providers.gcp]`.

<a name="section-918"></a>

#### OSS mode (local providers)

Codex can run against a local "open source" provider such as Ollama or LM
Studio when you pass `--oss`. Choose one for a single run with
`--local-provider`, or set `oss_provider` as the default. If neither is set, the
interactive CLI prompts you to choose; `codex exec` exits with an error.

```toml
# Default local provider used with `--oss`
oss_provider = "ollama" # or "lmstudio"
```

<a name="section-919"></a>

#### Azure provider and per-provider tuning

```toml
[model_providers.azure]
name = "Azure"
base_url = "https://YOUR_PROJECT_NAME.openai.azure.com/openai"
env_key = "AZURE_OPENAI_API_KEY"
query_params = { api-version = "2025-04-01-preview" }
wire_api = "responses"
request_max_retries = 4
stream_max_retries = 10
stream_idle_timeout_ms = 300000
```

To change the base URL for the built-in OpenAI provider, use `openai_base_url`; don't create `[model_providers.openai]`, because you can't override built-in provider IDs.

<a name="section-920"></a>

#### API organizations using data residency

Projects created with [data residency](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt) enabled can create a model provider to update the `base_url` with the [correct prefix](https://developers.openai.com/api/docs/guides/data-residency#which-models-and-features-are-eligible-for-data-residency). For ChatGPT workspaces with data residency, a custom provider isn't required; Codex respects workspace residency settings when you sign in with ChatGPT.

```toml
model_provider = "openaidr"
[model_providers.openaidr]
name = "OpenAI Data Residency"
base_url = "https://us.api.openai.com/v1" # Replace 'us' with domain prefix
```

<a name="section-921"></a>

#### Model reasoning, verbosity, and limits

```toml
model_reasoning_summary = "none" # Disable summaries
model_verbosity = "low"          # Shorten responses
model_context_window = 128000    # Context window size
```

`model_verbosity` applies only to providers using the Responses API. Chat Completions providers will ignore the setting.

<a name="section-922"></a>

#### Approval policies and sandbox modes

Pick approval strictness (affects when Codex pauses) and sandbox level (affects file/network access).

For guidance on editing `config.toml`, see [Common sandbox and approval combinations](agent-approvals-security.md#common-sandbox-and-approval-combinations), [Protected paths in writable roots](agent-approvals-security.md#protected-paths-in-writable-roots), and [Network access](agent-approvals-security.md#network-access).

Codex and ChatGPT no longer support `approval_policy = "untrusted"`. See
[Migrate from the retired `untrusted` approval policy](agent-approvals-security.md#migrate-from-the-retired-untrusted-approval-policy)
for supported settings and stricter project-derived approvals.

For beta permission profiles that configure filesystem and network access together, see [Permissions](permissions.md).

You can also use a granular approval policy (`approval_policy = { granular = { ... } }`) to allow or auto-reject individual prompt categories. This is useful when you want normal interactive approvals for some cases but want others, such as `request_permissions` or skill-script prompts, to fail closed automatically.

Set `approvals_reviewer = "auto_review"` to route eligible interactive approval
requests through Auto-review. To replace the reviewer policy, see
[Auto-review configuration](sandboxing/auto-review.md#configuration).

```toml
approval_policy = "on-request"  # Other options: never or { granular = { ... } }
approvals_reviewer = "user"     # Or "auto_review" for Auto-review
sandbox_mode = "workspace-write"
allow_login_shell = false       # Optional hardening: disallow login shells for shell tools

# Example granular approval policy:
# approval_policy = { granular = {
#   sandbox_approval = true,
#   rules = true,
#   mcp_elicitations = true,
#   request_permissions = false,
#   skill_approval = false
# } }

[sandbox_workspace_write]
exclude_tmpdir_env_var = false  # Allow $TMPDIR
exclude_slash_tmp = false       # Allow /tmp
writable_roots = ["/Users/YOU/.pyenv/shims"]
network_access = false          # Opt in to outbound network
```

<a name="section-923"></a>

#### Named permission profiles

For built-in profiles, custom profile syntax, and the full filesystem and
network configuration model, see [Permissions](permissions.md).

For the complete key list and requirements constraints, see
[Configuration Reference](config-file/config-reference.md) and
[Managed configuration](enterprise/managed-configuration.md).

In workspace-write mode, some environments keep `.git/`, `.agents/`,
`.codex/`, and `.aws/` read-only even when the rest of the workspace is
writable. This is why commands like `git commit` may still require approval to
run outside the sandbox. If you want Codex to skip specific commands (for
example, block `git commit` outside the sandbox), use
[rules](agent-configuration/rules.md).

Disable sandboxing entirely (use only if your environment already isolates processes):

```toml
sandbox_mode = "danger-full-access"
```

<a name="section-924"></a>

#### Shell environment policy

`shell_environment_policy` controls which environment variables Codex passes to
spawned commands. Start with an empty environment using `inherit = "none"`, or
inherit a trimmed set using `inherit = "core"`. Add explicit values and keyed
filters to avoid passing unnecessary secrets to spawned commands.

```toml
[shell_environment_policy]
inherit = "core"
set = { MY_FLAG = "1" }
ignore_default_excludes = false

[shell_environment_policy.filters]
"AWS_*" = "exclude"
"AZURE_*" = "exclude"
```

Filter patterns are case-insensitive and support `*` and `?`. Use `"exclude"`
to remove matching variables. When any pattern uses `"include"`, Codex keeps
only variables matching an include pattern. Includes don't restore variables
that were already excluded. Filter keys merge case-insensitively across
configuration layers.

`ignore_default_excludes` defaults to `true`, so Codex doesn't automatically
remove variable names containing `KEY`, `SECRET`, or `TOKEN`. Set it to `false`
to apply those automatic exclusions before your explicit filters run.

Codex applies automatic exclusions first, then custom exclusions, values from
`set`, and finally the include-pattern allowlist. Because `set` runs after
exclusions, it can restore an excluded variable. An include-pattern allowlist
can still remove that restored value.

The older `exclude` and `include_only` arrays remain supported for existing
configurations. Don't combine either array with
`[shell_environment_policy.filters]` in the same configuration layer; Codex
rejects that combination.

<a name="section-925"></a>

#### MCP servers

See the dedicated [MCP documentation](extend/mcp.md) for configuration details.

<a name="section-926"></a>

#### Observability and telemetry

Enable OpenTelemetry (OTel) log export to track Codex runs (API requests, SSE/events, prompts, tool approvals/results). Disabled by default; opt in via `[otel]`:

```toml
[otel]
environment = "staging"   # defaults to "dev"
exporter = "none"         # set to otlp-http or otlp-grpc to send events
log_user_prompt = false   # redact user prompts unless explicitly enabled
```

Administrators can enforce the exporters and individual logging settings in
[`requirements.toml`](enterprise/managed-configuration.md#enforce-opentelemetry-settings).

Choose an exporter:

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

If `exporter = "none"` Codex records events but sends nothing. Exporters batch asynchronously and flush on shutdown. Event metadata includes service name, CLI version, env tag, conversation id, model, sandbox/approval settings, and per-event fields (see [Config Reference](config-file/config-reference.md)).

<a name="section-927"></a>

#### Refresh collector credentials

To refresh OTLP/HTTP collector credentials, configure a helper command in
`~/.codex/config.toml`.

```toml
[otel]
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
headers_helper = "/opt/company/bin/otel-auth"
```

The helper must print a JSON object of string header names and values to standard
output, such as `{"Authorization":"Bearer example-token"}`.

Codex runs the helper at startup and every 29 minutes. To change the refresh
interval, set `headers_helper_refresh_interval_ms` to a positive number of
milliseconds. Helper headers override matching static headers. If a refresh fails or the helper returns invalid headers, affected exports
pause until the helper succeeds.

The helper supports OTLP/HTTP logs, traces, and metrics. It can't be set in
project configuration or modify managed exporters. See
[Managed collector credentials](enterprise/managed-configuration.md#managed-collector-credentials)
for system and MDM deployment.

<a name="section-928"></a>

#### What gets emitted

Codex emits structured log events for runs and tool usage. Representative event types include:

- `codex.conversation_starts` (model, reasoning settings, sandbox/approval policy)
- `codex.api_request` (attempt, status/success, duration, and error details)
- `codex.sse_event` (stream event kind, success/failure, duration, plus token counts on `response.completed`)
- `codex.websocket_request` and `codex.websocket_event` (request duration plus per-message kind/success/error)
- `codex.user_prompt` (length; content redacted unless explicitly enabled)
- `codex.agent_response` (final answers from the main agent and spawned subagents when `otel.log_agent_responses = true`)
- `codex.guardian_assessment` (completed automatic approval reviews when `otel.log_guardian_assessments = true`)
- `codex.tool_decision` (approved/denied and whether the decision came from config vs user)
- `codex.tool_result` (duration, success, output snippet)

<a name="section-929"></a>

#### OTel metrics emitted

When the OTel metrics pipeline is enabled, Codex emits counters and duration histograms for API, stream, and tool activity.

Each metric below also includes default metadata tags: `auth_mode`, `originator`, `session_source`, `model`, and `app.version`.

| Metric                                | Type      | Fields              | Description                                                       |
| ------------------------------------- | --------- | ------------------- | ----------------------------------------------------------------- |
| `codex.api_request`                   | counter   | `status`, `success` | API request count by HTTP status and success/failure.             |
| `codex.api_request.duration_ms`       | histogram | `status`, `success` | API request duration in milliseconds.                             |
| `codex.sse_event`                     | counter   | `kind`, `success`   | SSE event count by event kind and success/failure.                |
| `codex.sse_event.duration_ms`         | histogram | `kind`, `success`   | SSE event processing duration in milliseconds.                    |
| `codex.websocket.request`             | counter   | `success`           | WebSocket request count by success/failure.                       |
| `codex.websocket.request.duration_ms` | histogram | `success`           | WebSocket request duration in milliseconds.                       |
| `codex.websocket.event`               | counter   | `kind`, `success`   | WebSocket message/event count by type and success/failure.        |
| `codex.websocket.event.duration_ms`   | histogram | `kind`, `success`   | WebSocket message/event processing duration in milliseconds.      |
| `codex.tool.call`                     | counter   | `tool`, `success`   | Tool invocation count by tool name and success/failure.           |
| `codex.tool.call.duration_ms`         | histogram | `tool`, `success`   | Tool execution duration in milliseconds by tool name and outcome. |

For more security and privacy guidance around telemetry, see [Security](agent-approvals-security.md#monitoring-and-telemetry).

<a name="section-930"></a>

#### Metrics

By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI. This helps detect when Codex isn't working correctly and shows what features and configuration options are being used, so the Codex team can focus on what matters most. These metrics don't contain any personally identifiable information (PII). Metrics collection is independent of OTel log/trace export.

To disable analytics and the built-in `statsig` metrics exporter, set the analytics flag in your config:

```toml
[analytics]
enabled = false
```

To disable a custom OTLP metrics exporter as well, set `otel.metrics_exporter = "none"`.

Each metric includes its own fields plus the default context fields below.

<a name="section-931"></a>

#### Default context fields (applies to every event/metric)

- `auth_mode`: `swic` | `api` | `unknown`.
- `model`: name of the model used.
- `app.version`: Codex version.

<a name="section-932"></a>

#### Metrics catalog

Each metric includes the required fields plus the default context fields above. Metric names below omit the `codex.` prefix.
Most metric names are centralized in `codex-rs/otel/src/metrics/names.rs`; feature-specific metrics emitted outside that file are included here too.
If a metric includes the `tool` field, it reflects the internal tool used (for example, `apply_patch` or `shell`) and doesn't contain the actual shell command or patch `codex` is trying to apply.

<a name="section-933"></a>

#### Runtime and model transport

| Metric                                          | Type      | Fields               | Description                                                  |
| ----------------------------------------------- | --------- | -------------------- | ------------------------------------------------------------ |
| `api_request`                                   | counter   | `status`, `success`  | API request count by HTTP status and success/failure.        |
| `api_request.duration_ms`                       | histogram | `status`, `success`  | API request duration in milliseconds.                        |
| `sse_event`                                     | counter   | `kind`, `success`    | SSE event count by event kind and success/failure.           |
| `sse_event.duration_ms`                         | histogram | `kind`, `success`    | SSE event processing duration in milliseconds.               |
| `websocket.request`                             | counter   | `success`            | WebSocket request count by success/failure.                  |
| `websocket.request.duration_ms`                 | histogram | `success`            | WebSocket request duration in milliseconds.                  |
| `websocket.event`                               | counter   | `kind`, `success`    | WebSocket message/event count by type and success/failure.   |
| `websocket.event.duration_ms`                   | histogram | `kind`, `success`    | WebSocket message/event processing duration in milliseconds. |
| `responses_api_overhead.duration_ms`            | histogram |                      | Responses API overhead timing from WebSocket responses.      |
| `responses_api_inference_time.duration_ms`      | histogram |                      | Responses API inference timing from WebSocket responses.     |
| `responses_api_engine_iapi_ttft.duration_ms`    | histogram |                      | Responses API engine IAPI time-to-first-token timing.        |
| `responses_api_engine_service_ttft.duration_ms` | histogram |                      | Responses API engine service time-to-first-token timing.     |
| `responses_api_engine_iapi_tbt.duration_ms`     | histogram |                      | Responses API engine IAPI time-between-token timing.         |
| `responses_api_engine_service_tbt.duration_ms`  | histogram |                      | Responses API engine service time-between-token timing.      |
| `transport.fallback_to_http`                    | counter   | `from_wire_api`      | WebSocket-to-HTTP fallback count.                            |
| `remote_models.fetch_update.duration_ms`        | histogram |                      | Time to fetch remote model definitions.                      |
| `remote_models.load_cache.duration_ms`          | histogram |                      | Time to load the remote model cache.                         |
| `startup_prewarm.duration_ms`                   | histogram | `status`             | Startup prewarm duration by outcome.                         |
| `startup_prewarm.age_at_first_turn_ms`          | histogram | `status`             | Startup prewarm age when the first real turn resolves it.    |
| `cloud_requirements.fetch.duration_ms`          | histogram |                      | Workspace-managed cloud requirements fetch duration.         |
| `cloud_requirements.fetch_attempt`              | counter   | See note             | Workspace-managed cloud requirements fetch attempts.         |
| `cloud_requirements.fetch_final`                | counter   | See note             | Final workspace-managed cloud requirements fetch outcome.    |
| `cloud_requirements.load`                       | counter   | `trigger`, `outcome` | Workspace-managed cloud requirements load outcome.           |

The `cloud_requirements.fetch_attempt` metric includes `trigger`, `attempt`, `outcome`, and `status_code` fields. The `cloud_requirements.fetch_final` metric includes `trigger`, `outcome`, `reason`, `attempt_count`, and `status_code` fields.

<a name="section-934"></a>

#### Turn and tool activity

| Metric                                 | Type      | Fields                                                                    | Description                                                                                                      |
| -------------------------------------- | --------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `turn.e2e_duration_ms`                 | histogram |                                                                           | End-to-end time for a full turn.                                                                                 |
| `turn.ttft.duration_ms`                | histogram |                                                                           | Time to first token for a turn.                                                                                  |
| `turn.ttfm.duration_ms`                | histogram |                                                                           | Time to first model output item for a turn.                                                                      |
| `turn.network_proxy`                   | counter   | `active`, `tmp_mem_enabled`                                               | Whether the managed network proxy was active for the turn.                                                       |
| `turn.memory`                          | counter   | `read_allowed`, `feature_enabled`, `config_use_memories`, `has_citations` | Per-turn memory read availability and memory citation usage.                                                     |
| `turn.tool.call`                       | histogram | `tmp_mem_enabled`                                                         | Number of tool calls in the turn.                                                                                |
| `turn.token_usage`                     | histogram | `token_type`, `tmp_mem_enabled`                                           | Per-turn token usage by token type (`total`, `input`, `cached_input`, `output`, or `reasoning_output`).          |
| `tool.call`                            | counter   | `tool`, `success`                                                         | Tool invocation count by tool name and success/failure.                                                          |
| `tool.call.duration_ms`                | histogram | `tool`, `success`                                                         | Tool execution duration in milliseconds by tool name and outcome.                                                |
| `tool.unified_exec`                    | counter   | `tty`                                                                     | Unified exec tool calls by TTY mode.                                                                             |
| `approval.requested`                   | counter   | `tool`, `approved`                                                        | Tool approval request result (`approved`, `approved_with_amendment`, `approved_for_session`, `denied`, `abort`). |
| `mcp.call`                             | counter   | See note                                                                  | MCP tool invocation result.                                                                                      |
| `mcp.call.duration_ms`                 | histogram | See note                                                                  | MCP tool invocation duration.                                                                                    |
| `mcp.tools.list.duration_ms`           | histogram | `cache`                                                                   | MCP tool-list duration, including cache hit/miss state.                                                          |
| `mcp.tools.fetch_uncached.duration_ms` | histogram |                                                                           | Duration of MCP tool fetches that miss the cache.                                                                |
| `mcp.tools.cache_write.duration_ms`    | histogram |                                                                           | Duration of Codex Apps MCP tool-cache writes.                                                                    |
| `hooks.run`                            | counter   | `hook_name`, `source`, `status`                                           | Hook run count by hook name, source, and status.                                                                 |
| `hooks.run.duration_ms`                | histogram | `hook_name`, `source`, `status`                                           | Hook run duration in milliseconds.                                                                               |

The `mcp.call` and `mcp.call.duration_ms` metrics include `status`; normal tool-call emissions also include `tool`, plus `connector_id` and `connector_name` when available. Blocked Codex Apps MCP calls may emit `mcp.call` with only `status`.

<a name="section-935"></a>

#### Threads, tasks, and features

| Metric                            | Type      | Fields                | Description                                                                      |
| --------------------------------- | --------- | --------------------- | -------------------------------------------------------------------------------- |
| `feature.state`                   | counter   | `feature`, `value`    | Feature values that differ from defaults (emit one row per non-default).         |
| `status_line`                     | counter   |                       | Session started with a configured status line.                                   |
| `model_warning`                   | counter   |                       | Warning sent to the model.                                                       |
| `thread.started`                  | counter   | `is_git`              | New thread created, tagged by whether the working directory is in a Git repo.    |
| `conversation.turn.count`         | counter   |                       | User/assistant turns per thread, recorded at the end of the thread.              |
| `thread.fork`                     | counter   | `source`              | New thread created by forking an existing thread.                                |
| `thread.rename`                   | counter   |                       | Thread renamed.                                                                  |
| `thread.side`                     | counter   | `source`              | Side conversation created.                                                       |
| `thread.skills.enabled_total`     | histogram |                       | Number of skills enabled for a new thread.                                       |
| `thread.skills.kept_total`        | histogram |                       | Number of enabled skills kept after prompt rendering.                            |
| `thread.skills.truncated`         | histogram |                       | Whether skill rendering truncated the enabled skills list (`1` or `0`).          |
| `task.compact`                    | counter   | `type`                | Number of compactions per type (`remote` or `local`), including manual and auto. |
| `task.review`                     | counter   |                       | Number of reviews triggered.                                                     |
| `task.undo`                       | counter   |                       | Number of undo actions triggered.                                                |
| `task.user_shell`                 | counter   |                       | Number of user shell actions (`!` in the TUI for example).                       |
| `shell_snapshot`                  | counter   | See note              | Whether taking a shell snapshot succeeded.                                       |
| `shell_snapshot.duration_ms`      | histogram | `success`             | Time to take a shell snapshot.                                                   |
| `skill.injected`                  | counter   | `status`, `skill`     | Skill injection outcomes by skill.                                               |
| `plugins.startup_sync`            | counter   | `transport`, `status` | Curated plugin startup sync attempts.                                            |
| `plugins.startup_sync.final`      | counter   | `transport`, `status` | Final curated plugin startup sync outcome.                                       |
| `multi_agent.spawn`               | counter   | `role`                | Agent spawns by role.                                                            |
| `multi_agent.resume`              | counter   |                       | Agent resumes.                                                                   |
| `multi_agent.nickname_pool_reset` | counter   |                       | Agent nickname pool resets.                                                      |

The `shell_snapshot` metric includes `success` and, on failures, `failure_reason`.

<a name="section-936"></a>

#### Memory and local state

| Metric                         | Type      | Fields                    | Description                                               |
| ------------------------------ | --------- | ------------------------- | --------------------------------------------------------- |
| `memory.phase1`                | counter   | `status`                  | Memory phase 1 job counts by status.                      |
| `memory.phase1.e2e_ms`         | histogram |                           | End-to-end duration for memory phase 1.                   |
| `memory.phase1.output`         | counter   |                           | Memory phase 1 outputs written.                           |
| `memory.phase1.token_usage`    | histogram | `token_type`              | Memory phase 1 token usage by token type.                 |
| `memory.phase2`                | counter   | `status`                  | Memory phase 2 job counts by status.                      |
| `memory.phase2.e2e_ms`         | histogram |                           | End-to-end duration for memory phase 2.                   |
| `memory.phase2.input`          | counter   |                           | Memory phase 2 input count.                               |
| `memory.phase2.token_usage`    | histogram | `token_type`              | Memory phase 2 token usage by token type.                 |
| `memories.usage`               | counter   | `kind`, `tool`, `success` | Memory usage by kind, tool, and success/failure.          |
| `external_agent_config.detect` | counter   | See note                  | External agent config detections by migration item type.  |
| `external_agent_config.import` | counter   | See note                  | External agent config imports by migration item type.     |
| `db.backfill`                  | counter   | `status`                  | Initial state DB backfill results (`upserted`, `failed`). |
| `db.backfill.duration_ms`      | histogram | `status`                  | Duration of the initial state DB backfill.                |
| `db.error`                     | counter   | `stage`                   | Errors during state DB operations.                        |

The `external_agent_config.detect` and `external_agent_config.import` metrics include `migration_type`; skills migrations also include `skills_count`.

<a name="section-937"></a>

#### Windows sandbox

| Metric                                           | Type      | Fields                                    | Description                                           |
| ------------------------------------------------ | --------- | ----------------------------------------- | ----------------------------------------------------- |
| `windows_sandbox.setup_success`                  | counter   | `originator`, `mode`                      | Windows sandbox setup successes.                      |
| `windows_sandbox.setup_failure`                  | counter   | `originator`, `mode`                      | Windows sandbox setup failures.                       |
| `windows_sandbox.setup_duration_ms`              | histogram | `result`, `originator`, `mode`            | Windows sandbox setup duration.                       |
| `windows_sandbox.elevated_setup_success`         | counter   |                                           | Elevated Windows sandbox setup successes.             |
| `windows_sandbox.elevated_setup_failure`         | counter   | See note                                  | Elevated Windows sandbox setup failures.              |
| `windows_sandbox.elevated_setup_canceled`        | counter   | See note                                  | Canceled elevated Windows sandbox setup attempts.     |
| `windows_sandbox.elevated_setup_duration_ms`     | histogram | `result`                                  | Elevated Windows sandbox setup duration.              |
| `windows_sandbox.elevated_prompt_shown`          | counter   |                                           | Elevated sandbox setup prompt shown.                  |
| `windows_sandbox.elevated_prompt_accept`         | counter   |                                           | Elevated sandbox setup prompt accepted.               |
| `windows_sandbox.elevated_prompt_use_legacy`     | counter   |                                           | User chose legacy sandbox from the elevated prompt.   |
| `windows_sandbox.elevated_prompt_quit`           | counter   |                                           | User quit from the elevated prompt.                   |
| `windows_sandbox.fallback_prompt_shown`          | counter   |                                           | Fallback sandbox prompt shown.                        |
| `windows_sandbox.fallback_retry_elevated`        | counter   |                                           | User retried elevated setup from the fallback prompt. |
| `windows_sandbox.fallback_use_legacy`            | counter   |                                           | User chose legacy sandbox from the fallback prompt.   |
| `windows_sandbox.fallback_prompt_quit`           | counter   |                                           | User quit from the fallback prompt.                   |
| `windows_sandbox.legacy_setup_preflight_failed`  | counter   | See note                                  | Legacy Windows sandbox setup preflight failure.       |
| `windows_sandbox.setup_elevated_sandbox_command` | counter   |                                           | Elevated sandbox setup command invoked.               |
| `windows_sandbox.createprocessasuserw_failed`    | counter   | `error_code`, `path_kind`, `exe`, `level` | Windows `CreateProcessAsUserW` failures.              |

The elevated setup failure metrics include `code` and `message` when Windows setup failure details are available, and may include `originator` when emitted from the shared setup path. The `windows_sandbox.legacy_setup_preflight_failed` metric includes `originator` when emitted from the shared setup path, but fallback-prompt preflight failures may not include any fields.

<a name="section-938"></a>

#### Feedback controls

By default, local clients let users send feedback from `/feedback`. To disable feedback uploads across the ChatGPT desktop app, Codex CLI, and IDE extension on a machine, update your config:

```toml
[feedback]
enabled = false
```

If your local app server supports diagnostic archives, press Ctrl+&nbsp;S&nbsp; in the CLI `/feedback` editor to save a ZIP locally, even when uploads are off.

<a name="section-939"></a>

#### Hide or surface reasoning events

If you want to reduce noisy "reasoning" output (for example in CI logs), you can suppress it:

```toml
hide_agent_reasoning = true
```

If you want to surface raw reasoning content when a model emits it:

```toml
show_raw_agent_reasoning = true
```

Enable raw reasoning only if it's acceptable for your workflow. Some models/providers (like `gpt-oss`) don't emit raw reasoning; in that case, this setting has no visible effect.

#### Notifications

Use `notify` to trigger an external program whenever Codex emits supported events (currently only `agent-turn-complete`). This is handy for desktop toasts, chat webhooks, CI updates, or any side-channel alerting that the built-in TUI notifications don't cover.

```toml
notify = ["python3", "/path/to/notify.py"]
```

These programs react to `agent-turn-complete` on macOS. Install `terminal-notifier` first.

For TypeScript, save the source as `notify.ts` and configure `notify = ["node", "--experimental-strip-types", "/path/to/notify.ts"]`.

```typescript
import { execFileSync } from "node:child_process";

const argument = process.argv[2];
if (!argument)
  throw new Error("Pass the Codex notification JSON as one argument");
const notification = JSON.parse(argument);
if (notification.type === "agent-turn-complete") {
  execFileSync(
    "terminal-notifier",
    [
      "-title",
      `Codex: ${notification["last-assistant-message"] ?? "Turn Complete!"}`,
      "-message",
      (notification["input-messages"] ?? []).join(" "),
      "-group",
      `codex-${notification["thread-id"] ?? ""}`,
      "-activate",
      "com.googlecode.iterm2",
    ],
    { stdio: "inherit" }
  );
}
```

```python
#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Show a Codex turn-completion notification on macOS."
    )
    parser.add_argument("notification", type=json.loads, help="Codex notification JSON")
    notification = parser.parse_args().notification
    if notification.get("type") != "agent-turn-complete":
        return 0
    title = f"Codex: {notification.get('last-assistant-message', 'Turn Complete!')}"
    message = " ".join(notification.get("input-messages", []))
    subprocess.check_output(
        [
            "terminal-notifier",
            "-title",
            title,
            "-message",
            message,
            "-group",
            "codex-" + notification.get("thread-id", ""),
            "-activate",
            "com.googlecode.iterm2",
        ]
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```go
package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"os/exec"
	"strings"
)

type notificationEvent struct {
	Type                 string   `json:"type"`
	LastAssistantMessage *string  `json:"last-assistant-message"`
	InputMessages        []string `json:"input-messages"`
	ThreadID             string   `json:"thread-id"`
}

func run(arguments []string) error {
	if len(arguments) != 1 {
		return errors.New("Pass the Codex notification JSON as one argument")
	}
	var notification *notificationEvent
	if err := json.Unmarshal([]byte(arguments[0]), &notification); err != nil {
		return fmt.Errorf("parse Codex notification: %w", err)
	}
	if notification == nil {
		return errors.New("Codex notification must be a JSON object")
	}
	if notification.Type != "agent-turn-complete" {
		return nil
	}
	command := notificationCommand(notification)
	command.Stdin = os.Stdin
	command.Stdout = os.Stdout
	command.Stderr = os.Stderr
	return command.Run()
}

// notificationCommand builds an argument vector without invoking a shell.
func notificationCommand(notification *notificationEvent) *exec.Cmd {
	lastMessage := "Turn Complete!"
	if notification.LastAssistantMessage != nil {
		lastMessage = *notification.LastAssistantMessage
	}
	return exec.Command(
		"terminal-notifier",
		"-title", "Codex: "+lastMessage,
		"-message", strings.Join(notification.InputMessages, " "),
		"-group", "codex-"+notification.ThreadID,
		"-activate", "com.googlecode.iterm2",
	)
}

func main() {
	if err := run(os.Args[1:]); err != nil {
		var exitError *exec.ExitError
		if errors.As(err, &exitError) && exitError.ExitCode() >= 0 {
			os.Exit(exitError.ExitCode())
		}
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
```

```java
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.StringJoiner;

if (args.length != 1) {
  throw new IllegalArgumentException("Pass the Codex notification JSON as one argument");
}
JsonNode notification =
    new ObjectMapper().enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS).readTree(args[0]);
if (notification == null || !notification.isObject()) {
  throw new IllegalArgumentException("Codex notification must be a JSON object");
}
if (notification.path("type").asText("").equals("agent-turn-complete")) {
  StringJoiner message = new StringJoiner(" ");
  JsonNode inputs = notification.path("input-messages");
  if (!inputs.isMissingNode() && !inputs.isNull()) {
    if (!inputs.isArray()) {
      throw new IllegalArgumentException("input-messages must be an array");
    }
    for (JsonNode input : inputs) {
      if (!input.isTextual() && !input.isNull()) {
        throw new IllegalArgumentException("input-messages must contain strings or null");
      }
      message.add(input.asText(""));
    }
  }
  Process process =
      new ProcessBuilder(
              "terminal-notifier",
              "-title",
              "Codex: " + notification.path("last-assistant-message").asText("Turn Complete!"),
              "-message",
              message.toString(),
              "-group",
              "codex-" + notification.path("thread-id").asText(""),
              "-activate",
              "com.googlecode.iterm2")
          .inheritIO()
          .start();
  System.exit(process.waitFor());
}
```

```csharp
using System;
using System.Diagnostics;
using System.Linq;
using System.Text.Json;
using System.Threading.Tasks;

string[] arguments = Environment.GetCommandLineArgs();
if (arguments.Length < 2)
{
    throw new ArgumentException("Pass the Codex notification JSON as one argument");
}

using JsonDocument document = JsonDocument.Parse(arguments[^1]);
JsonElement notification = document.RootElement;
if (notification.TryGetProperty("type", out JsonElement type)
    && type.GetString() == "agent-turn-complete")
{
    string lastMessage = notification.TryGetProperty("last-assistant-message", out JsonElement last)
        ? last.GetString() ?? "Turn Complete!"
        : "Turn Complete!";
    string message = notification.TryGetProperty("input-messages", out JsonElement inputs)
        && inputs.ValueKind != JsonValueKind.Null
        ? string.Join(" ", inputs.EnumerateArray().Select(item => item.GetString() ?? ""))
        : "";
    string threadId = notification.TryGetProperty("thread-id", out JsonElement thread)
        ? thread.GetString() ?? ""
        : "";

    ProcessStartInfo startInfo = new("terminal-notifier")
    {
        UseShellExecute = false,
    };
    foreach (string argument in new[]
    {
        "-title", $"Codex: {lastMessage}",
        "-message", message,
        "-group", $"codex-{threadId}",
        "-activate", "com.googlecode.iterm2",
    })
    {
        startInfo.ArgumentList.Add(argument);
    }

    using Process process = Process.Start(startInfo)
        ?? throw new InvalidOperationException("Could not start terminal-notifier");
    await process.WaitForExitAsync();
    if (process.ExitCode != 0)
    {
        Environment.Exit(process.ExitCode);
    }
}
```

```ruby
require "json"

raise ArgumentError, "Pass the Codex notification JSON as one argument" unless ARGV.length == 1

notification = JSON.parse(ARGV.fetch(0))
raise ArgumentError, "Codex notification must be a JSON object" unless notification.is_a?(Hash)

if notification["type"] == "agent-turn-complete"
  inputs = notification["input-messages"]
  inputs = [] if inputs.nil?
  raise ArgumentError, "input-messages must be an array of strings or null" unless inputs.is_a?(Array)

  unless inputs.all? { |input| input.nil? || input.is_a?(String) }
    raise ArgumentError, "input-messages must be an array of strings or null"
  end

  pid = Process.spawn(
    "terminal-notifier",
    "-title", "Codex: #{notification["last-assistant-message"] || "Turn Complete!"}",
    "-message", inputs.join(" "),
    "-group", "codex-#{notification["thread-id"] || ""}",
    "-activate", "com.googlecode.iterm2"
  )
  _, status = Process.wait2(pid)
  raise "Notification child status unavailable" unless status

  exit(status.exitstatus || 128 + status.termsig)
end
```

The script receives a single JSON argument. Common fields include:

- `type` (currently `agent-turn-complete`)
- `thread-id` (session identifier)
- `turn-id` (turn identifier)
- `cwd` (working directory)
- `input-messages` (user messages that led to the turn)
- `last-assistant-message` (last assistant message text)

Place the script somewhere on disk and point `notify` to it.

<a name="section-940"></a>

#### `notify` vs `tui.notifications`

- `notify` runs an external program (good for webhooks, desktop notifiers, CI hooks).
- `tui.notifications` is built in to the TUI and can optionally filter by event type (for example, `agent-turn-complete` and `approval-requested`).
- `tui.notification_method` controls how the TUI emits terminal notifications (`auto`, `osc9`, or `bel`).
- `tui.notification_condition` controls whether TUI notifications fire only when
  the terminal is `unfocused` or `always`.

In `auto` mode, Codex prefers OSC 9 notifications (a terminal escape sequence some terminals interpret as a desktop notification) and falls back to BEL (`\x07`) otherwise.

See [Configuration Reference](config-file/config-reference.md) for the exact keys.

<a name="section-941"></a>

#### History persistence

By default, Codex saves local session transcripts under `CODEX_HOME` (for example, `~/.codex/history.jsonl`). To disable local history persistence:

```toml
[history]
persistence = "none"
```

To cap the history file size, set `history.max_bytes`. When the file exceeds the cap, Codex drops the oldest entries and compacts the file while keeping the newest records.

```toml
[history]
max_bytes = 104857600 # 100 MiB
```

<a name="section-942"></a>

#### Clickable citations

If you use a terminal/editor integration that supports it, Codex can render file citations as clickable links. Configure `file_opener` to pick the URI scheme Codex uses:

```toml
file_opener = "vscode" # or cursor, windsurf, vscode-insiders, none
```

Example: a citation like `/home/user/project/main.py:42` can be rewritten into a clickable `vscode://file/...:42` link.

<a name="section-943"></a>

#### Project instructions discovery

Codex reads `AGENTS.md` (and related files) and includes a limited amount of project guidance in the first turn of a session. Two knobs control how this works:

- `project_doc_max_bytes`: how much to read from each `AGENTS.md` file
- `project_doc_fallback_filenames`: additional filenames to try when `AGENTS.md` is missing at a directory level

For a detailed walkthrough, see [Custom instructions with AGENTS.md](agent-configuration/agents-md.md).

<a name="section-944"></a>

#### Desktop

Options in this section apply only to the ChatGPT desktop app.

<a name="section-945"></a>

#### Add custom file handlers

In your user-level `~/.codex/config.toml`, add entries under
`desktop.custom_file_handlers` to open files in editors or internal launchers
that the ChatGPT desktop app doesn't support by default. Each entry adds an
editor target to the app's **Open in** menus. The app lists the target when
`command` is an existing absolute path or resolves from the app's `PATH`.

The following example shows three ways to pass a file to a handler:

```toml
# Append the opened path directly after the command.
[desktop.custom_file_handlers.vscodium]
label = "VSCodium"
icon = "/Users/you/.codex/icons/vscodium.png"
command = "codium"

# Place fixed arguments before the opened path.
[desktop.custom_file_handlers.textedit]
label = "TextEdit"
icon = "/Users/you/.codex/icons/textedit.png"
command = "/usr/bin/open"
args = ["-a", "TextEdit"]

# Append one JSON argument with the path and editor context.
[desktop.custom_file_handlers.company_editor]
label = "Company Editor"
icon = "/opt/company/editor/icon.png"
command = "/opt/company/bin/editor"
input = "json_argument"
```

Save `config.toml`, then restart the ChatGPT desktop app.

The handler ID is the final segment of the TOML table header. It must contain
1–64 characters, start with an ASCII letter or number, and otherwise contain
only ASCII letters, numbers, periods, underscores, or hyphens. The app exposes
the ID with a `custom:` prefix; for example, `company_editor` becomes
`custom:company_editor`. Quote an ID that contains a period so TOML doesn't
interpret it as a nested table. For example:

```toml
[desktop.custom_file_handlers."company.editor"]
label = "Company Editor"
icon = "/opt/company/editor/icon.png"
command = "/opt/company/bin/editor"
```

Each handler supports these fields:

| Field          | Required | Description                                                                                                                                                              |
| -------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `label`        | Yes      | Display name in the app.                                                                                                                                                 |
| `icon`         | Yes      | Bundled app icon such as `apps/vscode.png`, base64 `data:image/...` URL, `file:` URI, or absolute local image path. An unsupported source uses the default VS Code icon. |
| `command`      | Yes      | Executable path or command name to detect and launch.                                                                                                                    |
| `args`         | No       | String array inserted between `command` and the file input. Defaults to `[]`.                                                                                            |
| `input`        | No       | How the app sends file input: `path`, `json_argument`, or `json_stdin`. Defaults to `path`.                                                                              |
| `supports_ssh` | No       | Whether to offer the handler for files in SSH workspaces. Defaults to `false`. Use `json_stdin` when the handler needs remote host and path details.                     |

The `input` value controls what follows `args`:

- `path` appends the path as the final command argument.
- `json_argument` appends a JSON object with `target`, `path`, `appPath`, and
  `location`. The `location` value is an object with 1-based `line` and
  `column` values, or `null`.
- `json_stdin` writes the JSON object to standard input instead of adding an
  argument. It also includes `hostConfig`, `remoteWorkspaceRoot`, and
  `remotePath`; these fields are `null` when they don't apply.

For example, `company_editor` can receive this argument when the user opens a
specific source location:

```json
{
  "target": "custom:company_editor",
  "path": "/repo/src/index.ts",
  "appPath": null,
  "location": { "line": 12, "column": 3 }
}
```

Selecting a custom handler as the preferred editor persists the choice the same
way as selecting a built-in editor, including per-project preferences.

<a name="section-946"></a>

#### TUI options

Running `codex` with no subcommand launches the interactive terminal UI (TUI). Codex exposes some TUI-specific configuration under `[tui]`, including:

- `tui.notifications`: enable/disable notifications (or restrict to specific types)
- `tui.notification_method`: choose `auto`, `osc9`, or `bel` for terminal notifications
- `tui.notification_condition`: choose `unfocused` or `always` for when
  notifications fire
- `tui.animations`: enable/disable ASCII animations and shimmer effects
- `tui.alternate_screen`: control alternate screen usage (set to `never` to keep terminal scrollback)
- `tui.max_conversation_width`: limit the [conversation width](cli-customization.md#conversation-width) in wide terminals
- `tui.show_tooltips`: show or hide onboarding tooltips on the welcome screen

`tui.notification_method` defaults to `auto`. In `auto` mode, Codex prefers OSC 9 notifications (a terminal escape sequence some terminals interpret as a desktop notification) when the terminal appears to support them, and falls back to BEL (`\x07`) otherwise.

See [Configuration Reference](config-file/config-reference.md) for the full key list.

<a name="section-947"></a>

### Authentication and sessions

Source: [Authentication](auth.md)

To connect a local client to your organization's gateway with or without ChatGPT sign-in, see [Connect to a gateway](enterprise/connect-to-a-gateway.md).
Direct Bedrock access uses the
[Amazon Bedrock authentication options](amazon-bedrock.md#authentication-options).

<a name="section-948"></a>

#### OpenAI authentication

Codex supports two ways for a person to sign in when using OpenAI models:

- Sign in with ChatGPT for subscription access
- Sign in with an API key for usage-based access

The ChatGPT desktop app, Codex CLI, and IDE extension support both sign-in
methods for local work. Codex cloud requires signing in with ChatGPT.

Your sign-in method also determines which admin controls and data-handling policies apply.

- When you sign in with ChatGPT, Codex usage follows your ChatGPT workspace
  permissions, role-based access control (RBAC), and ChatGPT Enterprise
  retention and residency settings.
- With an API key, usage follows your API organization's retention and
  data-sharing settings instead.

For managed workspaces, authentication is only one layer of access. Workspace
membership and provisioning determine who can sign in, while seats and
workspace roles determine which product surfaces and features they can use.
For local work in the ChatGPT desktop app, Codex CLI, or IDE extension,
permission profiles constrain what the agent can do on the device. See
[Groups and provisioning](enterprise/groups-and-provisioning.md)
and [Roles and workspace permissions](enterprise/roles-and-workspace-permissions.md)
to plan those controls.

#### Sign in with ChatGPT

To use Local computer access with Work Cloud across desktop, mobile, and web:

1. Sign in with ChatGPT to an eligible workspace.

1. Ask a workspace owner to enable Work Cloud, then turn on **Allow local computer access** under Work Cloud. **Use Codex locally on the ChatGPT desktop app** is not a prerequisite.

API keys and Codex access tokens do not enable Local computer access with Work Cloud. See [Roles and workspace permissions](enterprise/roles-and-workspace-permissions.md) and the [Work admin FAQ](enterprise/work-admin-faq.md) for prerequisites, or [Local computer access for Work Cloud and dots](enterprise/cloud-local-access.md) for setup.

When you sign in with ChatGPT from the ChatGPT desktop app, Codex CLI, or IDE extension, the sign-in flow opens a browser window. After you sign in, the browser returns your credentials to Codex.

<a name="section-949"></a>

#### ChatGPT web

Open [ChatGPT](https://chatgpt.com), sign in, and choose the workspace where you
want to work. ChatGPT web keeps the authenticated session in your browser.

<a name="section-950"></a>

#### ChatGPT desktop app

On the signed-out screen, select **Continue to sign in**, then complete the
browser flow.

<a name="section-951"></a>

#### Codex CLI

Run `codex login`, then complete the browser flow. This is the default
authentication path when no valid session is available.

<a name="section-952"></a>

#### IDE extension

On the signed-out screen, select **Sign in with ChatGPT**, then complete the
browser flow.

<a name="section-953"></a>

#### Sign in with an API key

You can also sign in to the ChatGPT desktop app, Codex CLI, or IDE extension with an API key. Get your API key from the [OpenAI dashboard](https://platform.openai.com/api-keys).

#### ChatGPT desktop app

On the signed-out screen, select **Sign in another way**, enter your key, then
select **Continue**.

#### Codex CLI

Pipe the key to `codex login` through stdin:

```shell
printenv OPENAI_API_KEY | codex login --with-api-key
```

#### IDE extension

On the signed-out screen, select **Use API Key**, enter your key, then select
**OK**.

OpenAI bills API key usage through your OpenAI Platform account at standard API rates. See the [API pricing page](https://openai.com/api/pricing/).

API key authentication supports local Codex workflows, but some features that
rely on ChatGPT workspace access or cloud services are limited or unavailable.
Compare support by plan in
[Feature availability](pricing.md#feature-availability).

In Codex CLI and Codex in the ChatGPT desktop app, API key authentication
includes access to supported OpenAI-curated plugins. Some plugins aren't
available because their connection flows require unsupported OAuth
capabilities. See [Use plugins](plugins.md#api-key-availability).

When you sign in with an API key, Codex uses standard API pricing instead of
included ChatGPT plan credits.

Use API key authentication for programmatic Codex CLI workflows, such as CI/CD
jobs. Don't expose Codex execution in untrusted or public environments.

<a name="section-954"></a>

#### Check authentication or sign out

Open the profile menu to confirm the active account and workspace. To end the
ChatGPT web session in that browser, select **Log out**.

Open the profile menu to see the active account or API key status. Select
**Log out** to clear the current credentials.

Run `codex login status` to see the active authentication method. For stored
authentication, run `codex logout` to clear the current credentials. When
the process selects workload identity, Codex rejects `codex login` and
`codex logout` because the process environment controls authentication.

Open the profile menu to see the active account or API key status. Select
**Log out** to clear the current credentials.

<a name="section-955"></a>

#### Use Codex access tokens for enterprise automation

In ChatGPT Enterprise workspaces, admins can grant the access token
permission so permitted members can create Codex access tokens for trusted,
non-interactive Codex local workflows. Use an access token when automation
needs ChatGPT workspace access, ChatGPT-managed Codex entitlements, or
enterprise workspace controls without a browser sign-in.

Access tokens are intended for trusted scripts, schedulers, and private CI
runners. For general OpenAI API calls, continue to use Platform API keys.

For setup steps, permissions, rotation, and revocation guidance, see
[Access tokens](enterprise/access-tokens.md).

If your environment already provides a Codex access token, pipe it to the CLI:

```shell
printenv CODEX_ACCESS_TOKEN | codex login --with-access-token
```

<a name="section-956"></a>

#### Secure your Codex cloud account

Codex cloud interacts directly with your codebase, so it needs stronger security than many other ChatGPT features. Enable multi-factor authentication (MFA).

If you use a social login provider (Google, Microsoft, Apple), you aren't required to enable MFA on your ChatGPT account, but you can set it up with your social login provider.

For setup instructions, see:

- [Google](https://support.google.com/accounts/answer/185839)
- [Microsoft](https://support.microsoft.com/en-us/topic/what-is-multifactor-authentication-e5e39437-121c-be60-d123-eda06bddf661)
- [Apple](https://support.apple.com/en-us/102660)

If you access ChatGPT through single sign-on (SSO), your organization's SSO administrator should enforce MFA for all users.

If you log in using an email and password, you must set up MFA on your account before accessing Codex cloud.

If your account supports more than one login method and one of them is email and password, you must set up MFA before accessing Codex, even if you sign in another way.

<a name="section-957"></a>

#### Login caching

When you sign in to the ChatGPT desktop app, Codex CLI, or IDE extension using either ChatGPT or an API key, your login details are cached and reused. The CLI and extension share the same cached login details. If you log out from either one, you'll need to sign in again the next time you start the CLI or extension.

Codex caches login details locally in a plaintext file at `~/.codex/auth.json` or in your OS-specific credential store.

For sign in with ChatGPT sessions, Codex refreshes tokens automatically during use before they expire, so active sessions usually continue without requiring another browser login.

<a name="section-958"></a>

#### Credential storage

Use `cli_auth_credentials_store` to control where the Codex CLI stores cached credentials:

```toml
# file | keyring | auto | ephemeral
cli_auth_credentials_store = "keyring"
```

- `file` stores credentials in `auth.json` under `CODEX_HOME` (defaults to `~/.codex`).
- `keyring` stores credentials in your operating system credential store and fails if it is unavailable.
- `auto` uses the OS credential store when available, otherwise falls back to `auth.json`.
- `ephemeral` keeps credentials in memory only for the current process.

See the [configuration reference](config-file/config-reference.md) for the complete
`config.toml` schema.

Admins can enforce `cli_auth_credentials_store` and `chatgpt_base_url` through
[local authentication requirements](enterprise/managed-configuration.md#manage-authentication-locally).
Users can't override those requirements through `config.toml` or CLI overrides.

If you use file-based storage, treat `~/.codex/auth.json` like a password: it
contains access tokens. Don't commit it, paste it into tickets, or share it in
chat.

<a name="section-959"></a>

#### Enforce a login method or workspace

In managed environments, admins may restrict how users are allowed to authenticate:

```toml
# Only allow ChatGPT login or only allow API key login.
forced_login_method = "chatgpt" # or "api"

# When using ChatGPT login, restrict users to a specific workspace.
forced_chatgpt_workspace_id = "00000000-0000-0000-0000-000000000000"
```

If the active credentials don't match the configured restrictions, Codex logs the user out and exits.

These settings can also be supplied through legacy managed configuration.
For admin-enforced login restrictions, see
[Manage authentication locally](enterprise/managed-configuration.md#manage-authentication-locally).

<a name="section-960"></a>

#### Login diagnostics

Direct `codex login` runs write a dedicated `codex-login.log` file under
your configured log directory. Use it when you need to debug browser-login or
device-code failures, or when support asks for login-specific logs.

<a name="section-961"></a>

#### Custom CA bundles

If your network uses a corporate TLS proxy or private root CA, set
`CODEX_CA_CERTIFICATE` to a PEM bundle before logging in. When
`CODEX_CA_CERTIFICATE` is unset, Codex falls back to `SSL_CERT_FILE`. The same
custom CA settings apply to login, normal HTTPS requests, and secure WebSocket
connections.

```shell
export CODEX_CA_CERTIFICATE=/path/to/corporate-root-ca.pem
codex login
```

<a name="section-962"></a>

#### Login on headless devices

If you are signing in to ChatGPT with the Codex CLI, there are some situations where the browser-based login UI may not work:

- You're running the CLI in a remote or headless environment.
- Your local networking configuration blocks the localhost callback Codex uses to return the OAuth token to the CLI after you sign in.

In these situations, prefer device code authentication (beta). In the interactive login UI, choose **Sign in with Device Code**, or run `codex login --device-auth` directly. If device code authentication doesn't work in your environment, use one of the fallback methods.

<a name="section-963"></a>

#### Preferred: Device code authentication (beta)

1. Enable device code login in your ChatGPT security settings (personal account) or ChatGPT workspace permissions (workspace admin).
2. In the terminal where you're running Codex, choose one of these options:
   - In the interactive login UI, select **Sign in with Device Code**.
   - Run `codex login --device-auth`.
3. Open the link in your browser, sign in, then enter the one-time code.

If device code login isn't available in your environment, use one of the
fallback methods below.

<a name="section-964"></a>

#### Fallback: Authenticate locally and copy your auth cache

If you can complete the login flow on a machine with a browser, you can copy your cached credentials to the headless machine.

1. On a machine where you can use the browser-based login flow, run `codex login`.
2. Confirm the login cache exists at `~/.codex/auth.json`.
3. Copy `~/.codex/auth.json` to `~/.codex/auth.json` on the headless machine.

Treat `~/.codex/auth.json` like a password: it contains access tokens. Don't commit it, paste it into tickets, or share it in chat.

If your OS stores credentials in a credential store instead of `~/.codex/auth.json`, this method may not apply. See
[Credential storage](auth.md#credential-storage) for how to configure file-based storage.

Copy to a remote machine over SSH:

```shell
ssh user@remote 'mkdir -p ~/.codex'
scp ~/.codex/auth.json user@remote:~/.codex/auth.json
```

Or use a one-liner that avoids `scp`:

```shell
ssh user@remote 'mkdir -p ~/.codex && cat > ~/.codex/auth.json' < ~/.codex/auth.json
```

Copy into a Docker container:

```shell
# Replace MY_CONTAINER with the name or ID of your container.
CONTAINER_HOME=$(docker exec MY_CONTAINER printenv HOME)
docker exec MY_CONTAINER mkdir -p "$CONTAINER_HOME/.codex"
docker cp ~/.codex/auth.json MY_CONTAINER:"$CONTAINER_HOME/.codex/auth.json"
```

For a more advanced version of this same pattern on trusted CI/CD runners, see
[Maintain Codex account auth in CI/CD (advanced)](https://learn.chatgpt.com/docs/auth/ci-cd-auth).
That guide explains how to let Codex refresh `auth.json` during normal runs and
then keep the updated file for the next job. API keys are still the recommended
default for automation.

<a name="section-965"></a>

#### Fallback: Forward the localhost callback over SSH

If you can forward ports between your local machine and the remote host, you can use the standard browser-based flow by tunneling Codex's local callback server (default `localhost:1455`).

1. From your local machine, start port forwarding:

```shell
ssh -L 1455:localhost:1455 user@remote
```

2. In that SSH session, run `codex login` and follow the printed address on your local machine.

<a name="section-966"></a>

#### Alternative model providers

When you define a [custom model provider](config-file/config-advanced.md#custom-model-providers) in your configuration file, you can choose one of these authentication methods:

- **OpenAI authentication**: Set `requires_openai_auth = true` to use OpenAI authentication. You can then sign in with ChatGPT or an API key. This is useful when you access OpenAI models through an LLM proxy server. Credentials from `env_key` or `experimental_bearer_token` take precedence over ChatGPT sign-in.
- **Environment variable authentication**: Set `env_key = "<ENV_VARIABLE_NAME>"` to use a provider-specific API key from the local environment variable named `<ENV_VARIABLE_NAME>`.
- **Native gateway OAuth**: Configure `[model_providers..gateway_oauth]` for browser sign-in through your organization's identity provider. It works with or without ChatGPT sign-in. See [Native gateway OAuth](enterprise/connect-to-a-gateway.md#use-native-gateway-oauth) for the gateway requirements and configuration.
- **Command-backed authentication**: Configure `[model_providers..auth]` to obtain a token from an installed [credential helper](config-file/config-advanced.md#custom-model-providers).
- **No authentication**: For a local model that doesn't require credentials, leave `requires_openai_auth` unset or `false` and omit credential settings, including `env_key`, `experimental_bearer_token`, `auth`, and `gateway_oauth`.

<a name="section-967"></a>

### Config basics

Source: [Config basics](config-file/config-basic.md)

Codex reads configuration details from more than one location. Your personal defaults live in `~/.codex/config.toml`, and you can add project overrides with `.codex/config.toml` files. For security, Codex loads project `.codex/` layers only when you trust the project.

<a name="section-968"></a>

#### Codex configuration file

Codex stores user-level configuration at `~/.codex/config.toml`. To scope settings to a specific project or subfolder, add a `.codex/config.toml` file in your repo.

To open the configuration file from the Codex IDE extension, select the gear icon in the top-right corner, then select **Codex Settings > Open config.toml**.

The CLI and IDE extension share the same configuration layers. You can use them to:

- Set the default model and provider.
- Configure [approval policies and sandbox settings](agent-approvals-security.md#sandbox-and-approvals).
- Configure [MCP servers](extend/mcp.md).

<a name="section-969"></a>

#### Configuration precedence

Requirements constrain behavior; configuration values provide defaults. Local computer access with Work Cloud follows these requirements:

- **Across policies:** A higher-priority policy wins over a lower-priority policy, even when the lower-priority policy is more specific.
- **Within one policy:** OS-specific environment overrides take priority over all-OS environment overrides, followed by Global.
- **For local execution:** MDM and legacy managed-device requirements rank above Agent Security. The device's system requirements file ranks below Agent Security.
- **For Work Cloud:** Work cloud containers retain existing Work Cloud policies. For Work with local access and dots, supported Global policy governs the shared cloud orchestrator when managed policy is enabled; applicable local execution requirements govern the connected computer.

Some requirements have field-specific merge rules. See [Managed configuration](enterprise/managed-configuration.md) for policy scope and runtime limits, and the [Configuration Reference](config-file/config-reference.md) for Work compatibility.

Codex resolves values in this order (highest precedence first):

1. CLI flags and `--config` overrides
2. Project config files: `.codex/config.toml`, ordered from the project root down to your current working directory (closest wins; trusted projects only)
3. [Profile](config-file/config-advanced.md#profiles) files selected with `--profile profile-name` (`~/.codex/profile-name.config.toml`)
4. User config: `~/.codex/config.toml`
5. Cloud-managed `config.toml` defaults, when delivered for the signed-in workspace
6. System config (if present): `/etc/codex/config.toml` on Unix
7. Built-in defaults

Use that precedence to set shared defaults in `config.toml` and keep [profile files](config-file/config-advanced.md#profiles) focused on the values that differ.

Cloud-managed and system configuration can define plugin marketplaces and set
whether plugins are enabled by default. These are separate from enforced `requirements.toml`
policies. See [Configure plugin marketplaces and defaults](enterprise/managed-configuration.md#configure-plugin-marketplaces-and-defaults).

If you mark a project as untrusted, Codex skips project-scoped `.codex/` layers, including project-local config, hooks, and rules. User and system config still load, including user/global hooks and rules.

For one-off overrides via `-c`/`--config` (including TOML quoting rules), see [Advanced Config](config-file/config-advanced.md#one-off-overrides-from-the-cli).

On managed machines, your organization may also enforce constraints via
`requirements.toml` (for example, disallowing `approval_policy = "never"` or
`sandbox_mode = "danger-full-access"`). See [Managed
configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration) and [Admin-enforced
requirements](https://learn.chatgpt.com/docs/enterprise/managed-configuration#admin-enforced-requirements-requirementstoml).

<a name="section-970"></a>

#### Common configuration options

Here are a few options people change most often:

<a name="section-971"></a>

#### Default model

Choose the model Codex uses by default in the CLI and IDE.

```toml
model = "gpt-6.1-sol"
```

<a name="section-972"></a>

#### Approval prompts

Control when Codex pauses to ask before running generated commands.

```toml
approval_policy = "on-request"
```

For behavior differences between `on-request` and `never`, see [Run without approval prompts](agent-approvals-security.md#run-without-approval-prompts) and [Common sandbox and approval combinations](agent-approvals-security.md#common-sandbox-and-approval-combinations). If an existing configuration uses `approval_policy = "untrusted"`, see [Migrate from the retired `untrusted` approval policy](agent-approvals-security.md#migrate-from-the-retired-untrusted-approval-policy).

<a name="section-973"></a>

#### Sandbox level

Adjust how much filesystem and network access Codex has while executing commands.

```toml
sandbox_mode = "workspace-write"
```

For mode-by-mode behavior (including protected `.git`, `.agents`, `.codex`, and `.aws` paths and network defaults), see [Sandbox and approvals](agent-approvals-security.md#sandbox-and-approvals), [Protected paths in writable roots](agent-approvals-security.md#protected-paths-in-writable-roots), and [Network access](agent-approvals-security.md#network-access).

<a name="section-974"></a>

#### Permission profiles

Codex also supports named permission profiles for reusable filesystem and
network policies. Built-in profiles are `:read-only`, `:workspace`, and
`:danger-full-access`. Custom profiles use `[permissions.]` tables and a
matching `default_permissions` value. See [Permissions](permissions.md).

<a name="section-975"></a>

#### Windows sandbox mode

On Windows, prefer MXC when the device and policy support it. Set a legacy implementation for fallback:

```toml
[windows]
sandbox = "elevated" # Legacy fallback

[features]
prefer_mxc = true
```

Use `unelevated` only when elevated setup is unavailable and your organization's policy permits it. See the [Windows sandbox guide](windows/windows-sandbox.md#enable-mxc) for compatibility limits and rollout controls.

<a name="section-976"></a>

#### Web search mode

Codex enables web search by default for local chats and serves results from a web search cache. The cache is an OpenAI-maintained index of web results, so cached mode returns pre-indexed results instead of fetching live pages. This reduces exposure to prompt injection from arbitrary live content. Treat web results as untrusted. If you are using `--yolo` or another [full access sandbox setting](agent-approvals-security.md#common-sandbox-and-approval-combinations), web search defaults to live results. Choose a mode with `web_search`:

- `"cached"` (default) serves results from the web search cache.
- `"indexed"` permits external web access only when the search index gates the request.
- `"live"` fetches the most recent data from the web (same as `--search`).
- `"disabled"` turns off the web search tool.

```toml
web_search = "cached"  # default; serves results from the web search cache
# web_search = "indexed" # gate external web access through the search index
# web_search = "live"  # fetch the most recent data from the web (same as --search)
# web_search = "disabled"
```

<a name="section-977"></a>

#### Reasoning effort

Tune how much reasoning effort the model applies when supported.

```toml
model_reasoning_effort = "medium"
```

<a name="section-978"></a>

#### Communication style

To omit the built-in personality instructions, set:

```toml
personality = "none"
```

This removes the `Personality` section from the model's built-in instructions.
It doesn't change explicit custom base instructions. The older `friendly` and
`pragmatic` values no longer select a style. Codex no longer provides the
`/personality` command.

<a name="section-979"></a>

#### TUI keymap

Customize terminal shortcuts under `tui.keymap`. Selected composer actions fall back to matching `tui.keymap.global` bindings; context-specific bindings take precedence when supported. An empty list unbinds the action.

```toml
[tui.keymap.global]
open_transcript = "ctrl-t"

[tui.keymap.composer]
submit = ["enter", "ctrl-m"]

[tui.keymap.chat]
interrupt_turn = "f12"
```

<a name="section-980"></a>

#### Command environment

Control which environment variables Codex forwards to spawned commands. Use
keyed filters to keep only the variables you need:

```toml
[shell_environment_policy]
ignore_default_excludes = false

[shell_environment_policy.filters]
"PATH" = "include"
"HOME" = "include"
```

`ignore_default_excludes` defaults to `true`, which skips automatic filtering
for variable names containing `KEY`, `SECRET`, or `TOKEN`. Set it to `false`
when you want that automatic filtering. For exclusion rules, precedence, and
legacy configuration, see [Shell environment
policy](https://learn.chatgpt.com/docs/config-file/config-advanced#shell-environment-policy).

<a name="section-981"></a>

#### Log directory

Override where Codex writes local log files. Setting `log_dir` explicitly also
enables the opt-in plaintext TUI log, `codex-tui.log`, in that directory.

```toml
log_dir = "/absolute/path/to/codex-logs"
```

For one-off runs, you can also set it from the CLI:

```bash
codex -c log_dir=./.codex-log
```

<a name="section-982"></a>

#### Feature flags

Use the `[features]` table in `config.toml` to toggle optional and experimental capabilities.

<a name="section-983"></a>

#### Common feature flags

| Key                  | Default | Maturity   | Description                                                                              |
| -------------------- | :-----: | ---------- | ---------------------------------------------------------------------------------------- |
| `apps`               |  true   | Stable     | Enable app (connector) integrations                                                      |
| `goals`              |  true   | Stable     | Enable persisted goals and automatic continuation                                        |
| `hooks`              |  true   | Stable     | Enable lifecycle hooks from `hooks.json` or inline `[hooks]`. See [Hooks](hooks.md). |
| `fast_mode`          |  true   | Stable     | Enable Fast mode selection and the `service_tier = "fast"` path                          |
| `memories`           |  false  | Stable     | Enable [Memories](customization/memories.md)                                         |
| `multi_agent`        |  true   | Stable     | Enable subagent collaboration tools                                                      |
| `remote_plugin`      |  true   | Stable     | Enable the remote plugin catalog                                                         |
| `shell_snapshot`     |  true   | Stable     | Snapshot your shell environment to speed up repeated commands                            |
| `shell_tool`         |  true   | Stable     | Enable command execution tools                                                           |
| `unified_exec`       |  true   | Stable     | Enable resumable command execution; only managed requirements can disable it             |
| `web_search`         |  true   | Deprecated | Legacy toggle; prefer the top-level `web_search` setting                                 |
| `web_search_cached`  |  false  | Deprecated | Legacy toggle that maps to `web_search = "cached"` when unset                            |
| `web_search_request` |  false  | Deprecated | Legacy toggle that maps to `web_search = "live"` when unset                              |

This table lists common user-facing flags, not every internal or
under-development feature. The Maturity column uses labels such as
Experimental, Beta, and Stable. See [Feature
Maturity](https://learn.chatgpt.com/docs/feature-maturity) for how to interpret these labels.

Omit feature keys to keep their defaults.

For lifecycle hook configuration, see [Hooks](hooks.md).

<a name="section-984"></a>

#### Enabling features

- In `config.toml`, add `feature_name = true` under `[features]`.
- From the CLI, run `codex --enable feature_name`.
- To enable more than one feature, run `codex --enable feature_a --enable feature_b`.
- To disable a feature, set the key to `false` in `config.toml`.

### Model selection

Source: [Models](models.md)

Choosing a model is about finding the right balance of speed, cost, and capability
for your task. Sometimes you need a quick first draft. Other times, a complex
problem calls for more careful reasoning. This guide introduces our latest
models, shows where each one shines, and helps you find a starting point for
your work.

See the replacement models for [GPT-5.6 Sol and
Terra](#gpt-56-sol-and-terra-retirement) and [GPT-5.5](codex-manual--part-3.md#section-994).

<a name="section-985"></a>

#### Choose a model

In the desktop app, select **ChatGPT** and open the model control in the
message box. Move the slider to adjust how much time ChatGPT spends reasoning.

If you use **Codex** in the desktop app, open the model and reasoning control
beneath the composer. If you see the Power slider, open **Advanced** to choose
a specific model or reasoning effort.

In Codex, **Ultra** mode uses [subagents](agent-configuration/subagents.md)
to work on different parts of a task in parallel. With GPT-6.3 Astra, use
[Persistent mode](long-running-work.md#app-use-persistent-mode)
when you want Codex to work through several stages of a task on its own.

#### Choose a model

On the web, open the model or reasoning control in the message box.

#### Choose a model

GPT-6.1 Terra requires Codex CLI 0.159.0 or later. To use it, run
`codex -m gpt-6.1-terra`.

In an interactive CLI session, use `/model` to switch models or adjust
reasoning effort. If GPT-6.3 Astra appears in the list, you can start a session
with `codex -m gpt-6.3-astra`. To start Codex with Sol, use `--model` or its `-m` alias:

```bash
codex --model gpt-6.2-sol
```

The same option works with non-interactive runs. For example:

```bash
codex exec -m gpt-6.2-sol "Review the current changes"
```

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

Ultra mode goes
beyond a single-agent run. It uses
[subagents](agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

#### Choose a model

Use the model switcher below the composer to choose an available model and
reasoning effort.

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

Ultra mode goes
beyond a single-agent run. It uses
[subagents](agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

Use **Instant** for quick replies. ChatGPT may use higher reasoning for a
more involved request. You can also choose a setting before you send.

With a range of models selected, moving the slider can change the model as well
as the effort. If you'd like to stay with one model, open the model name in the
picker and choose an available model. The slider then shows the efforts that
model supports. Go back to the range to choose across models again.

The example shows a Pro account with **Light**, **Medium**, and **Pro** for
GPT-6.3 Astra. On Plus, the Astra options are **Light** and **Medium**.
The models and settings you see depend on your plan, workspace, and rollout.
You can adjust the effort again before sending a follow-up.

<a name="section-986"></a>

#### Recommended models

If [GPT-6.3 Astra](whats-new/gpt-63-astra.md) appears in your model picker,
choose it for demanding work across code, apps, or research. In Codex, try
Astra to trace a bug across services, fix it, and test the change.

Choose GPT-6.2 Sol for everyday coding, writing, and work across several sources.
GPT-6.1 Terra is a fast, efficient choice for writing, visual understanding, and
computer use. Luna suits focused, repeatable tasks.

For more about model availability, see [models in ChatGPT](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) in the Help Center.

<a name="section-987"></a>

#### Additional models

To increase the context window for GPT-6.3 Astra or GPT-6.2 Sol in Codex,
set `model_context_window` in
[`config.toml`](config-file/config-advanced.md#model-reasoning-verbosity-and-limits).
The setting supports up to 872,000 tokens for either model.

See [supported plans and clients](pricing.md#feature-availability),
[credit rates](pricing.md#token-rates), and [ChatGPT and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) in the Help Center.

<a name="section-988"></a>

#### Choosing a model

Start with a task you know well and compare the result with what you need.
Consider how long you're willing to wait, how much usage the task requires,
and the level of detail or judgment involved. You can change models as your
work changes.

<a name="section-989"></a>

#### Where each model shines

- **GPT-6.3 Astra, for the hardest end-to-end work.** Choose Astra
  for tasks that need sustained reasoning across code,
  apps, or research. Give it the sources, constraints, and checks that define a
  useful result.
- **GPT-6.2 Sol, for everyday work.** Choose Sol to edit code, draft documents,
  or turn several sources into a plan.
- **GPT-6.1 Terra, for everyday writing and visual work.** Choose Terra for clear
  communication, interpreting images and screens, and completing tasks across
  supported apps. Try it for drafting proposals, reviewing visual materials,
  or filling out forms from source documents.
- **Luna, for clear, repeatable tasks.** Choose Luna for specific, high-volume
  tasks when you know what a good result looks like, such as extraction,
  classification, transformation, and structured summaries.

<a name="section-990"></a>

#### Try an example

Use your own materials with these prompts, and tell ChatGPT what a useful
result should include.

| Model         | Task                                           | Example prompt                                                                                                                                                                        |
| ------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GPT-6.3 Astra | Work through a complex decision.               | "Compare these three vendor proposals against our requirements. Recommend an option, cite the evidence, and explain which assumptions could change your recommendation."              |
| GPT-6.2 Sol   | Bring several sources into a working document. | "Use this project brief, meeting notes, and timeline to draft an implementation plan. Identify dependencies, flag conflicting details, and list the decisions we still need to make." |
| GPT-6.1 Terra | Make sense of visual information.              | "Review these dashboard screenshots and summarize the main changes. Refer to the chart labels and values, and flag anything you can't read confidently."                              |
| Luna          | Organize information into a consistent format. | "Turn these meeting notes into a table of action items, owners, and due dates. Mark any missing owner or date as unspecified."                                                        |

Review the result against your source materials, especially names, numbers,
and details taken from images. For tasks on websites or in desktop apps, check
the [browser use](browser.md) and [computer use](computer-use.md) setup
requirements first.

<a name="section-991"></a>

#### Pick a reasoning effort

For example, you might use a lower effort to rewrite a short email and a higher
effort to compare several proposals with competing requirements.

For GPT-6.3 Astra, try **Light** (`low` in configuration) for a quick first pass.
To generate tokens faster at the same effort, switch from Standard to
[Fast mode](agent-configuration/speed.md#fast-mode).

For GPT-6.2 Sol, start with the effort your client selects and adjust it based
on the task. For Luna, start with **High**. For GPT-6
Astra, start with **Light** (`low` in configuration). Increase the effort for
tasks that need more planning, analysis, or checking.

- **Light** in the ChatGPT desktop app, ChatGPT on the web, and IDE extension, or **Low** in the
  CLI, suits quick, well-scoped tasks.
- **Medium** balances speed and depth for tasks that need more planning.
- **High** and **Extra High** suit difficult work with multiple steps, sources,
  or tradeoffs.

Learn more in our Model selection guide

<a name="section-992"></a>

#### Know when to use Max or Ultra

**Max** gives the selected model more time to reason about a single task. Use it
for the hardest problems, when depth matters more than speed or usage. If you're using Codex and don't see Max in the desktop app, check your app settings.

**Ultra** uses [subagents](agent-configuration/subagents.md) to handle
separate parts of a complex task in parallel. Choose it when you can divide the
work into meaningful parts. Most tasks do not need Max or Ultra.

GPT-6 Luna supports reasoning efforts up to **Max**, but not **Ultra**.

In the CLI, use `/model`, choose a model, then select **More reasoning…**
to see its supported Max or Ultra options.

In Codex, if your model supports Ultra but it doesn't appear in the desktop app's model
slider, go to **Settings** > **Configuration**, then turn on
**Ultra in model picker slider**.

<a name="section-993"></a>

#### GPT-5.6 Sol and Terra retirement

On December 2, 2026, Codex removed GPT-5.6 Sol and GPT-5.6 Terra from the
model picker for most users. Starting December 23, Codex will automatically
switch models the next time you send a message in an affected thread.

- GPT-5.6 Sol → **GPT-6.2 Sol**
- GPT-5.6 Terra → **GPT-6.1 Terra**

The [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) list exceptions for Daybreak Blue and workspaces with UAE inference residency.

<a name="section-994"></a>

#### GPT-5.5 retirement

On October 14, 2026, at noon PDT (19:00 UTC), GPT-5.5 retired from
Codex for users signed in with ChatGPT. The OpenAI API and Codex sessions
authenticated with an API key aren't affected.

For Codex with ChatGPT sign-in, choose an available replacement:

- On Plus, Pro, Business, Enterprise, and Edu plans, choose **GPT-6.2 Sol**
  (`gpt-6.2-sol`) when available.
- On Free and Go plans, choose **GPT-6 Luna** (`gpt-6-luna`) in the desktop app
  when available.

Replace `gpt-5.5` in workspace defaults, saved model settings, managed
configurations, custom agents, scheduled tasks, and scripts that select a model.

See [workspace model availability](enterprise/workspace-model-availability.md#prepare-for-the-gpt-55-retirement)
for administrator guidance.

<a name="section-995"></a>

#### Other models

With API-key authentication, model availability follows your API organization
and project. GPT-5.5 remains available through the OpenAI API and in Codex
sessions authenticated with an API key. See the [API model catalog](https://developers.openai.com/api/docs/models).

For a custom model provider or gateway, use a compatible Responses API endpoint.
See [Custom model providers](config-file/config-advanced.md#custom-model-providers)
for configuration and [Gateway compatibility](enterprise/gateway-compatibility.md)
for streaming, tool, and conversation requirements. Current Codex releases don't
support `wire_api = "chat"` or a Chat Completions-only endpoint.

<a name="section-996"></a>

#### Deprecated Codex models

GPT-5.3-Codex-Spark retired on September 14, 2026, and is no longer available
in the ChatGPT desktop app, Codex CLI, or IDE extension. Update saved
configurations, custom agents, and scripts that select `gpt-5.3-codex-spark`
to use an [available model](models.md#recommended-models). See the
[Spark retirement notice](changelog.md#codex-2026-09-14-codex-spark-deprecation).

GPT-5.5 retired from Codex with ChatGPT sign-in on October 14, 2026, at noon
PDT (19:00 UTC). Replace `gpt-5.5` with a model available to your account and
client. API-key sessions aren't affected. See
[GPT-5.5 retirement](models.md#gpt-55-retirement) for plan-specific
replacements and the migration checklist.

The `gpt-5.4` and `gpt-5.4-mini` models retired from Codex with ChatGPT sign-in
on August 31, 2026. Replace `gpt-5.4` with `gpt-6-sol` and
`gpt-5.4-mini` with `gpt-6-luna` when available to your plan and client.
In Enterprise and Edu, an administrator must enable Luna first. Update workspace
defaults, saved model settings, managed configurations, custom agents, and
scheduled tasks with an available replacement.

The `gpt-5.2` and `gpt-5.3-codex` models are already deprecated in Codex when
you sign in with ChatGPT. Update scripts, configuration files, and
`codex exec --model` commands that still reference those models.

The OpenAI API and Codex authenticated with your own API key aren't affected
by the GPT-5.4 retirement. For current API model availability, see the
[API models page](https://developers.openai.com/api/docs/models).

<a name="section-997"></a>

#### Configure your default local model

The ChatGPT desktop app, Codex CLI, and IDE extension use the same `config.toml`
[configuration file](config-file/config-basic.md). To specify a model, add a
`model` entry to your configuration file. If you don't specify a model, the
ChatGPT desktop app, Codex CLI, or IDE extension uses a recommended model.
This example selects GPT-6.2 Sol in the app or CLI. If you share the file with
the IDE extension, choose a model available in every client you use.

```toml
model = "gpt-6.2-sol"
```

<a name="section-998"></a>

### Sample Configuration

Source: [Sample Configuration](config-file/config-sample.md)

This sample describes Codex configuration. For Local computer access with Work Cloud, use the [Configuration Reference](config-file/config-reference.md) to check which settings apply.

For Work with local access and dots, supported Global policy governs the shared cloud orchestrator when managed policy is enabled; applicable local execution requirements govern the connected computer. Work cloud containers use existing Work Cloud policies. For local execution, MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file. See [Managed configuration](enterprise/managed-configuration.md) for policy order, field-specific merge rules, and network limits.

Where enabled for your workspace, Local computer access with Work Cloud supports admin-defined MCP hooks that run on the cloud coordinator (orchestrator) for supported lifecycle and tool events. Command hooks and hooks from local configuration or plugins are not supported with cloud orchestration, even when tools execute locally. Before relying on these hooks, test the callback connection, confirm the events it receives, and check how failures affect the task. MCP hooks do not provide a complete Compliance API audit trail. See [Hooks](hooks.md) for supported events and setup. The Codex examples below remain unchanged.

Use this example configuration as a starting point. It includes most keys Codex reads from `config.toml`, along with default behaviors, recommended values where helpful, and short notes.

The sample shows the built-in `approvals_reviewer` default for the CLI. Your
system configuration or workspace policy can change it. For the desktop app, see
[Permissions](permission-modes.md).

For explanations and guidance, see:

- [Config basics](config-file/config-basic.md)
- [Advanced Config](config-file/config-advanced.md)
- [Config Reference](config-file/config-reference.md)
- [Sandbox and approvals](agent-approvals-security.md#sandbox-and-approvals)
- [Managed configuration](enterprise/managed-configuration.md)

Use the snippet below as a reference. Copy only the keys and sections you need into `~/.codex/config.toml` (or into a project-scoped `.codex/config.toml`), then adjust values for your setup.

The sample selects [GPT-6.1 Sol](models.md#gpt-6.1-sol), which requires
access for your signed-in account or workspace. If it isn't available, replace
it with a model you can use.

```toml
# Codex example configuration (config.toml)
#
# This file lists the main keys Codex reads from config.toml, along with default
# behaviors, recommended examples, and concise explanations. Adjust as needed.
#
# Notes
# - Root keys must appear before tables in TOML.
# - Optional keys that default to "unset" are shown commented out with notes.
# - MCP servers, profile files, and model providers are examples; remove or edit.

################################################################################

# Core Model Selection

################################################################################

# Primary model used by Codex. Example when available: "gpt-6.1-sol".

model = "gpt-6.1-sol"

# Omit the built-in Personality section from model instructions. Default: unset.

# Legacy friendly and pragmatic values are accepted but no longer select a style.

# personality = "none"

# Optional model override for /review. Default: unset (uses current session model).

# review_model = "gpt-6.1-sol"

# Provider id selected from [model_providers]. Default: "openai".

model_provider = "openai"

# Default OSS provider for --oss sessions. When unset, Codex prompts. Default: unset.

# oss_provider = "ollama"

# Preferred service tier. Use fast or another tier supported by the active model.

# service_tier = "fast"

# For Google Cloud Vertex AI, set model_provider = "gcp" above and configure

# the project under [model_providers.gcp] below or set GOOGLE_CLOUD_PROJECT.

# Optional manual model metadata. When unset, Codex uses model or preset defaults.

# model_context_window = 128000 # tokens; default: auto for model

# model_auto_compact_token_limit = 64000 # tokens; unset uses model defaults

# model_auto_compact_token_limit_scope = "total" # total | body_after_prefix; default: total

# Compact after a final response at 80% of the usable context window.

# Leave unset or set to 0 to disable turn-end compaction.

# model_post_turn_compact_threshold_percent = 80

# tool_output_token_limit = 12000 # tokens stored per tool output

# model_catalog_json = "/absolute/path/to/models.json" # optional startup-only model catalog override

# background_terminal_max_timeout = 300000 # ms; max empty write_stdin poll window (default 5m)

# Unload a thread after five minutes with no activity or subscribers (default: 60 seconds).

# thread_unload_delay_secs = 300

# log_dir = "/absolute/path/to/codex-logs" # log directory; setting explicitly enables codex-tui.log; default: "$CODEX_HOME/log"

# sqlite_home = "/absolute/path/to/codex-state" # optional SQLite-backed runtime state directory

################################################################################

# Reasoning & Verbosity (Responses API capable models)

################################################################################

# Reasoning effort advertised by the selected model; supported levels vary by model and client.

# model_reasoning_effort = "medium"

# Optional reasoning effort override for Plan mode; use a level supported by the selected model.

# plan_mode_reasoning_effort = "high"

# Reasoning summary: auto | concise | detailed | none

# model_reasoning_summary = "auto"

# Text verbosity for GPT-5 family (Responses API): low | medium | high

# model_verbosity = "medium"

################################################################################

# Instruction Overrides

################################################################################

# Additional user instructions are injected before AGENTS.md. Default: unset.

# developer_instructions = ""

# Inline override for the history compaction prompt. Default: unset.

# compact_prompt = ""

# Override built-in base instructions with a file path. Default: unset.

# model_instructions_file = "/absolute/or/relative/path/to/instructions.txt"

# Load the compact prompt override from a file. Default: unset.

# experimental_compact_prompt_file = "/absolute/or/relative/path/to/compact_prompt.txt"

################################################################################

# Notifications

################################################################################

# External notifier program (argv array). When unset: disabled.

# notify = ["notify-send", "Codex"]

################################################################################

# Approval & Sandbox

################################################################################

# When to ask for command approval:

# - on-request: model decides when to ask (default)

# - never: never prompt (risky)

# - { granular = { ... } }: allow or auto-reject selected prompt categories

approval_policy = "on-request"

# Who reviews eligible approval prompts: user (default) | auto_review

# approvals_reviewer = "user"

# Example granular policy:

# approval_policy = { granular = {

# sandbox_approval = true,

# rules = true,

# mcp_elicitations = true,

# request_permissions = false,

# skill_approval = false

# } }

# Allow login-shell semantics for shell-based tools when they request `login = true`.

# Default: true. Set false to force non-login shells and reject explicit login-shell requests.

allow_login_shell = true

# macOS only. Set in the execution host's $CODEX_HOME/config.toml, then restart Codex.

# If true, already writable roots under CODEX_HOME can follow symlinks, including

# targets outside CODEX_HOME or targets that change between commands.

# allow_symlinked_codex_home = false

# Filesystem/network sandbox policy for tool calls:

# - read-only (default)

# - workspace-write

# - danger-full-access (no sandbox; extremely risky)

sandbox_mode = "read-only"

# Named permissions profile to apply by default. Built-ins:

# :read-only | :workspace | :danger-full-access

# Use a custom name such as "workspace" only when you also define [permissions.workspace].

# default_permissions = ":workspace"

################################################################################

# Authentication & Login

################################################################################

# Where to persist CLI login credentials: file (default) | keyring | auto

cli_auth_credentials_store = "file"

# Base URL for ChatGPT auth flow (not OpenAI API).

chatgpt_base_url = "https://chatgpt.com/backend-api/"

# Optional base URL override for the built-in OpenAI provider.

# openai_base_url = "https://us.api.openai.com/v1"

# Restrict ChatGPT login to a specific workspace id. Default: unset.

# forced_chatgpt_workspace_id = "00000000-0000-0000-0000-000000000000"

# Force login mechanism when Codex would normally auto-select. Default: unset.

# Allowed values: chatgpt | api

# forced_login_method = "chatgpt"

# Preferred store for MCP OAuth credentials: auto (default) | file | keyring

mcp_oauth_credentials_store = "auto"

# Shared wait for optional MCP servers before building the initial tool catalog.

# Default: 1000 ms. Set to 0 to wait for each server's startup_timeout_sec instead.

# mcp_optional_startup_grace_ms = 1000

# Optional global fixed port for MCP OAuth callback: 1-65535. Default: unset.

# A server-specific oauth.callback_port overrides this global listener port.

# mcp_oauth_callback_port = 4321

# Optional callback URL override for MCP OAuth login (for example, remote devbox ingress).

# Newly added pre-registered clients use this URL unchanged when the authorization server

# advertises issuer support and provides a metadata issuer. Without issuer support,

# Codex appends a server-specific callback ID. Existing clients without a saved

# callback keep that suffix.

# Without issuer support, any pre-registered MCP server callback must already

# end in the correct callback ID. Otherwise, Codex ignores that callback and uses

# this global URL (or its default) with the server-specific callback ID appended.

# Malformed callback URLs and mismatched authorization response issuers fail.

# If issuer support is advertised, missing metadata or response issuers also fail.

# Custom callback paths are supported. Callback URL ports don't select the

# listener port; configure oauth.callback_port or mcp_oauth_callback_port.

# mcp_oauth_callback_url = "https://devbox.example.internal/callback"

################################################################################

# Project Documentation Controls

################################################################################

# Max bytes from AGENTS.md to embed into first-turn instructions. Default: 32768

project_doc_max_bytes = 32768

# Ordered fallbacks when AGENTS.md is missing at a directory level. Default: []

project_doc_fallback_filenames = []

# Project root marker filenames used when searching parent directories. Default: [".git"]

# project_root_markers = [".git"]

################################################################################

# History & File Opener

################################################################################

# URI scheme for clickable citations: vscode (default) | vscode-insiders | windsurf | cursor | none

file_opener = "vscode"

################################################################################

# UI, Notifications, and Misc

################################################################################

# Suppress internal reasoning events from output. Default: false

hide_agent_reasoning = false

# Show raw reasoning content when available. Default: false

show_raw_agent_reasoning = false

# Check for updates on startup. Default: true

check_for_update_on_startup = true

################################################################################

# Web Search

################################################################################

# Web search mode: disabled | cached | indexed | live. Default: "cached"

# cached serves results from a web search cache (an OpenAI-maintained index).

# cached returns pre-indexed results; indexed gates external web access through

# the search index; live fetches the most recent data.

# If you use --yolo or another full access sandbox setting, web search defaults to live.

web_search = "cached"

# Config profiles are separate files under CODEX_HOME.

# Example: ~/.codex/ci.config.toml, selected with codex --profile ci.

# Suppress the warning shown when under-development feature flags are enabled.

# suppress_unstable_features_warning = true

################################################################################

# Agents (multi-agent roles and limits)

################################################################################

[agents]

# Enable or disable multi-agent tools. Default: true

# enabled = true

# Maximum concurrently open spawned-agent threads, excluding the primary thread. When unset, Codex chooses the default.

# max_concurrent_threads_per_session = 6

# Default model for spawned agents. An explicit spawn model takes precedence.

# default_subagent_model = "gpt-6.1-sol"

# Default reasoning effort for spawned agents. An explicit spawn effort takes precedence.

# default_subagent_reasoning_effort = "medium"

# Record a model-visible message when an agent turn is interrupted. Default: true

# interrupt_message = true

# Default budget for new goals and maximum allowed goal budget.

# [goals]

# max_goal_token_budget = 100000

# [agents.reviewer]

# description = "Find correctness, security, and test risks in code."

# config_file = "./agents/reviewer.toml" # relative to the config.toml that defines it

################################################################################

# Skills (per-skill overrides)

################################################################################

# Token budget for the available-skills catalog. Default: 2% of the model context

# window. Explicit values must be positive and are capped at 10000 tokens.

# [skills]

# max_context_tokens = 2000

# include_instructions = true

# [skills.bundled]

# enabled = false

# Disable every skill with this name. To match one file, use path instead.

# [[skills.config]]

# name = "review-changes"

# Alternative selector: path = "/path/to/skill/SKILL.md"

# enabled = false

################################################################################

# Sandbox settings (tables)

################################################################################

# Extra settings used only when sandbox_mode = "workspace-write".

[sandbox_workspace_write]

# Additional writable roots beyond the workspace (cwd). Default: []

writable_roots = []

# Allow outbound network access inside the sandbox. Default: false

network_access = false

# Exclude $TMPDIR from writable roots. Default: false

exclude_tmpdir_env_var = false

# Exclude /tmp from writable roots. Default: false

exclude_slash_tmp = false

################################################################################

# Shell Environment Policy for spawned processes (table)

################################################################################

[shell_environment_policy]

# inherit: all (default) | core | none

inherit = "all"

# Skip automatic filtering for names containing KEY/SECRET/TOKEN. Default: true.

# Set false to remove those variables before applying explicit filters.

ignore_default_excludes = false

# Explicit key/value overrides. Include filters can still remove them. Default: {}

set = {}

# Experimental: run via user shell profile. Default: false

experimental_use_profile = false

# Canonical case-insensitive filters. "include" entries create an allowlist.

# Excludes apply before explicit set values and the include allowlist.

# Don't combine filters with legacy exclude or

# include_only arrays in the same configuration layer.

[shell_environment_policy.filters]

"AWS\_\*" = "exclude"

"AZURE\_\*" = "exclude"

################################################################################

# Sandboxed networking settings

################################################################################

# Enable the feature before configuring sandboxed networking rules.

# A profile's network.enabled allows direct network access; its domain rules

# apply only when the network proxy feature is enabled.

# Web search, apps, connectors, and MCP servers use separate controls.

# [features.network_proxy]

# enabled = true

# domains = { "api.openai.com" = "allow", "example.com" = "deny" }

#

# Exact hosts match only themselves.

# "\*.example.com" matches subdomains only; "\*\*.example.com" matches the apex plus subdomains.

# "\*" allows any public host that is not denied, so prefer scoped rules when possible.

# `allow_local_binding = false` blocks loopback and private destinations by default.

# Add an exact local IP literal or `localhost` allow rule for one target, or set it to true only when broader local access is required.

#

# Set `default_permissions = "workspace"` before enabling this profile.

# Example additional workspace roots that inherit this profile's

# `:workspace_roots` filesystem rules.

# [permissions.workspace.workspace_roots]

# "~/code/app" = true

# "~/code/shared-lib" = true

#

# Example filesystem profile. Use `"deny"` to deny reads for exact paths or

# glob patterns. On platforms that need pre-expanded glob matches, set

# glob_scan_max_depth when using unbounded patterns such as `\*\*`.

# [permissions.workspace.filesystem]

# glob_scan_max_depth = 3

# ":workspace_roots" = { "." = "write", "\*\*/\*.env" = "deny" }

# "/absolute/path/to/secrets" = "deny"

#

# [permissions.workspace.network]

# enabled = true

# proxy_url = "http://127.0.0.1:43128"

# admin_url = "http://127.0.0.1:43129"

# enable_socks5 = false

# socks_url = "http://127.0.0.1:43130"

# enable_socks5_udp = false

# allow_upstream_proxy = false

# dangerously_allow_non_loopback_proxy = false

# dangerously_allow_non_loopback_admin = false

# dangerously_allow_all_unix_sockets = false

# mode = "limited" # limited | full

# allow_local_binding = false

#

# [permissions.workspace.network.domains]

# "api.openai.com" = "allow"

# "example.com" = "deny"

#

# [permissions.workspace.network.unix_sockets]

# "/var/run/docker.sock" = "allow"

################################################################################

# History (table)

################################################################################

[history]

# save-all (default) | none

persistence = "save-all"

# Maximum bytes for history file; oldest entries are trimmed when exceeded. Example: 5242880

# max_bytes = 5242880

################################################################################

# UI, Notifications, and Misc (tables)

################################################################################

[tui]

# Disable burst-paste detection. Default: false.

# Overrides the legacy top-level disable_paste_burst setting.

disable_paste_burst = false

# Desktop notifications from the TUI: boolean or filtered list. Default: true

# Examples: false | ["agent-turn-complete", "approval-requested"]

notifications = false

# Notification mechanism for terminal alerts: auto | osc9 | bel. Default: "auto"

# notification_method = "auto"

# When notifications fire: unfocused (default) | always

# notification_condition = "unfocused"

# Enables welcome/status/spinner animations. Default: true

animations = true

# Show onboarding tooltips in the welcome screen. Default: true

show_tooltips = true

# Generate automatic recaps while the terminal is unfocused. Default: true.

# /recap remains available when this is false.

# auto_recap = true

# Show informational server-version notices. Default: true.

# Does not hide compatibility errors or version status.

# show_server_version_notice = true

# Control alternate screen usage (auto skips it in Zellij to preserve scrollback).

# alternate_screen = "auto"

# Fold completed activity in the full-screen transcript. Default: false.

# collapse_turn_details = true

# Working directory for resumed or forked sessions: current | session.

# Leave unset to choose when the current and saved session directories differ.

# resume_cwd = "session"

# Ordered list of footer status-line item IDs. When unset, Codex uses:

# ["model-with-reasoning", "context-remaining", "current-dir"].

# Set to [] to hide the footer.

# status_line = ["model", "context-remaining", "git-branch"]

# Ordered list of terminal window/tab title item IDs. When unset, Codex uses:

# ["spinner", "project"]. Set to [] to clear the title.

# Available IDs include app-name, project, spinner, status, thread, git-branch, model,

# and task-progress.

# terminal_title = ["spinner", "project"]

# Syntax-highlighting theme (kebab-case). Use /theme in the TUI to preview and save.

# You can also add custom .tmTheme files under $CODEX_HOME/themes.

# theme = "catppuccin-mocha"

# Save a reusable prompt or slash command in slot 1 of /presets.

# [tui.presets.1]

# label = "Review changes"

# input = "/review"

# Custom key bindings. Selected composer actions fall back to matching [tui.keymap.global] bindings.

# Use [] to unbind an action.

# [tui.keymap.global]

# open_transcript = "ctrl-t"

# open_external_editor = []

#

# [tui.keymap.composer]

# submit = ["enter", "ctrl-m"]

# [tui.keymap.chat]

# interrupt_turn = "f12"

# Internal tooltip state keyed by model slug. Usually managed by Codex.

# [tui.model_availability_nux]

# "gpt-6.1-sol" = 1

# Enable or disable analytics. When unset, the client default applies.

# Setting this to false disables built-in Statsig metrics. Custom OTLP exporters remain active.

[analytics]
enabled = true

# Control whether users can submit feedback from `/feedback`. Default: true

[feedback]
enabled = true

# In-product notices (mostly set automatically by Codex).

[notice]

# hide_full_access_warning = true

# hide_world_writable_warning = true

# hide_rate_limit_model_nudge = true

# hide_gpt5_1_migration_prompt = true

# "hide_gpt-5.1-codex-max_migration_prompt" = true

# model_migrations = { "gpt-5.4" = "gpt-6.1-sol" }

################################################################################

# Centralized Feature Flags (preferred)

################################################################################

[features]

# Leave this table empty to accept defaults. Set explicit booleans to opt in/out.

# view_image = false # disable the built-in local image viewer (enabled by default)

# Prefer MXC on Windows when the device and policy support it; otherwise use the legacy sandbox below.

# Disabled by default in the standalone CLI.

prefer_mxc = true

# shell_tool = true

# apps = true

# hooks = false

# Resumable execution is enabled on all platforms. Only managed requirements can disable it.

# shell_snapshot = true

# multi_agent = true

# remote_plugin = true

# network_proxy = true # required to enforce permission-profile domain rules

# fast_mode = true

# ultrafast_mode = true # independent of fast_mode; model and account access still apply

# enable_request_compression = true

# skill_mcp_dependency_install = true

# mcp_lazy_stdio_startup = true # start eligible stdio servers on first use when their tool list is cached

# prevent_idle_sleep = false

# Code mode namespaces. This feature is under development and off by default.

# [features.code_mode]

# enabled = true

# excluded_tool_namespaces = ["mcp__codex_apps"]

# direct_only_tool_namespaces = ["mcp__history"]

# Rollout budget tracking. This feature is under development and off by default.

# Set limit_tokens and reminder_at_remaining_tokens when enabled.

# Token weights default to 1.0.

# [features.rollout_budget]

# enabled = true

# limit_tokens = 100000

# reminder_at_remaining_tokens = [50000, 25000, 10000]

# sampling_token_weight = 1.0

# prefill_token_weight = 1.0

################################################################################

# Memories (table)

################################################################################

# Enable memories with [features].memories, then tune memory behavior here.

# [memories]

# version = "v1" # keep reading the original store during migration

# dual_write = true # generate both stores while reading v1

# consolidation_service_tier = "default" # Standard tier for memory consolidation

# generate_memories = true

# use_memories = true

# disable_on_external_context = false # legacy alias: no_memories_if_mcp_or_web_search

################################################################################

# Lifecycle hooks can be configured here inline or in a sibling hooks.json.

################################################################################

# [hooks]

# [[hooks.PreToolUse]]

# matcher = "^Bash$"

#

# [[hooks.PreToolUse.hooks]]

# type = "command"

# command = 'python3 "/absolute/path/to/pre_tool_use_policy.py"'

# timeout = 30

# statusMessage = "Checking Bash command"

################################################################################

# Define MCP servers under this table. Leave empty to disable.

################################################################################

[mcp_servers]

# --- Example: STDIO transport ---

# [mcp_servers.docs]

# enabled = true # optional; default true

# required = true # require this server to be ready at startup

# command = "docs-server" # required

# args = ["--port", "4000"] # optional

# env = { "API_KEY" = "value" } # optional key/value pairs copied as-is

# env_vars = ["ANOTHER_SECRET"] # optional: forward local parent env vars

# env_vars = ["LOCAL_TOKEN", { name = "REMOTE_TOKEN", source = "remote" }]

# cwd = "/path/to/server" # optional working directory override

# environment_id = "devbox" # ID of a configured executor. Defaults to "local".

# startup_timeout_sec = 10.0 # optional; default 10.0 seconds

# # startup_timeout_ms = 10000 # optional alias for startup timeout (milliseconds)

# tool_timeout_sec = 60.0 # optional; default 60.0 seconds

# supports_parallel_tool_calls = true # only if all tools are safe to call concurrently

# enabled_tools = ["search", "summarize"] # optional allow-list

# disabled_tools = ["slow-tool"] # optional deny-list (applied after allow-list)

# startup_readiness = "catalog" # a cached tool list can satisfy the startup check for a required server

# tool_input_schema_max_bytes = 8000 # default 5000 UTF-8 bytes

# omit_tools_from = ["direct"] # omit from the initial tool list

# [mcp_servers.docs.tools.search]

# output_token_limit = 30000 # positive token budget, before the 20% serialization allowance

# --- Example: Streamable HTTP transport ---

# [mcp_servers.github]

# enabled = true # optional; default true

# required = true # require this server to be ready at startup

# url = "https://github-mcp.example.com/mcp" # required

# bearer_token_env_var = "GITHUB_TOKEN" # optional; Authorization: Bearer <token>

# http_headers = { "X-Example" = "value" } # optional static headers

# env_http_headers = { "X-Auth" = "AUTH_ENV" } # optional headers populated from env vars

# http_headers_helper = "company-auth mcp-headers" # local command that prints a JSON header map

# startup_timeout_sec = 10.0 # optional

# tool_timeout_sec = 60.0 # optional

# enabled_tools = ["list_issues"] # optional allow-list

# disabled_tools = ["delete_issue"] # optional deny-list

# scopes = ["repo"] # override scopes discovered from the server

# oauth_resource = "https://github-mcp.example.com/"

# [mcp_servers.github.oauth]

# client_id = "my-pre-registered-client" # OAuth client registered with the provider

# client_secret = "<client-secret>" # optional confidential client secret; stored in config

# callback_url = "http://127.0.0.1/callback" # saved registered callback for this client

# callback_port = 4321 # server-specific listener port; overrides the global setting

# For http://127.0.0.1:4321/callback, set callback_port = 4321 as well.

################################################################################

# Model Providers

################################################################################

# Built-ins include:

# - openai

# - ollama

# - lmstudio

# - amazon-bedrock and amazon-bedrock-runtime

# - gcp (Google Cloud Vertex AI)

# These IDs are reserved. Use a different ID for custom providers.

[model_providers]

# Built-in Vertex AI provider options. The file path applies only to its auth command.

# [model_providers.gcp]

# project_id = "my-project"

# location = "global"

# credential_file = "/absolute/path/to/adc.json"

# --- Example: built-in Amazon Bedrock provider options ---

# model_provider = "amazon-bedrock"

# model = "<bedrock-model-id>"

# [model_providers.amazon-bedrock.aws]

# profile = "default"

# region = "eu-central-1"

# --- Example: OpenAI data residency with explicit base URL or headers ---

# [model_providers.openaidr]

# name = "OpenAI Data Residency"

# base_url = "https://us.api.openai.com/v1" # example with 'us' domain prefix

# wire_api = "responses" # only supported value

# # requires_openai_auth = true # use only for providers backed by OpenAI auth

# # request_max_retries = 4 # default 4; max 100

# # stream_max_retries = 5 # default 5; max 100

# # stream_idle_timeout_ms = 300000 # default 300_000 (5m)

# # supports_websockets = true # optional

# # supports_standalone_web_search = true # optional; search is under development and off by default

# # experimental_bearer_token = "sk-example" # optional dev-only direct bearer token

# # http_headers = { "X-Example" = "value" }

# # env_http_headers = { "OpenAI-Organization" = "OPENAI_ORGANIZATION", "OpenAI-Project" = "OPENAI_PROJECT" }

# --- Example: Azure/OpenAI-compatible provider ---

# [model_providers.azure]

# name = "Azure"

# base_url = "https://YOUR_PROJECT_NAME.openai.azure.com/openai"

# wire_api = "responses"

# query_params = { api-version = "2025-04-01-preview" }

# env_key = "AZURE_OPENAI_API_KEY"

# env_key_instructions = "Set AZURE_OPENAI_API_KEY in your environment"

# # supports_websockets = false

# --- Example: command-backed bearer token auth ---

# [model_providers.proxy]

# name = "OpenAI using LLM proxy"

# base_url = "https://proxy.example.com/v1"

# wire_api = "responses"

# model_catalog_url = "https://proxy.example.com/codex-models.json" # full Codex-native catalog URL

# Optional provider capability overrides. Omit to keep provider defaults.

# Model and turn settings may restrict these capabilities further.

# [model_providers.proxy.capabilities]

# external_web_access = false # whether hosted web search can access the live web

# remote_compaction = "unsupported" # unsupported (local compaction) | v2

#

# [model_providers.proxy.auth]

# command = "/usr/local/bin/fetch-codex-token"

# args = ["--audience", "codex"]

# timeout_ms = 5000

# refresh_interval_ms = 300000

# To use gateway OAuth, replace the [model_providers.proxy.auth] table above with:

# [model_providers.proxy.gateway_oauth]

# authorization_url = "https://login.example.com/oauth/authorize"

# token_url = "https://login.example.com/oauth/token"

# client_id = "codex"

# device_authorization_url = "https://login.example.com/oauth/device" # optional device-code sign-in

# To use a token-export command, replace the four OAuth settings above with:

# credential_export = { command = "/usr/local/bin/export-gateway-token" }

# --- Example: Local OSS (e.g., Ollama-compatible) ---

# [model_providers.local_ollama]

# name = "Ollama"

# base_url = "http://localhost:11434/v1"

# wire_api = "responses"

################################################################################

# Apps / Connectors

################################################################################

# Keep installed plugins inactive by default, with an exception for one

# plugin that its marketplace or account already enables.

# [plugins._default]

# enabled = false

# [plugins."review@team"]

# enabled = true

# Optional per-app controls.

[apps]

# [_default] applies to all apps unless overridden per app.

# [apps._default]

# enabled = true

# destructive_enabled = true

# open_world_enabled = true

# approvals_reviewer = "user" # user | auto_review

# default_tools_approval_mode = "auto" # auto | prompt | writes | approve

#

# [apps.google_drive]

# enabled = false

# destructive_enabled = false # block destructive-hint tools for this app

# default_tools_enabled = true

# approvals_reviewer = "auto_review"

# default_tools_approval_mode = "prompt" # auto | prompt | writes | approve

#

# [apps.google_drive.tools."files/delete"]

# enabled = false

# approval_mode = "approve"

# [apps.calendar.tools."events/create"]

# approval_mode = "prompt"

# approvals_reviewer = "user" # ask the user to review this tool's approval prompts

# Optional tool suggestion allowlist for connectors or plugins Codex can offer to install.

# [tool_suggest]

# discoverables = [

# { type = "connector", id = "gmail" },

# { type = "plugin", id = "figma@openai-curated" },

# ]

# disabled_tools = [

# { type = "plugin", id = "slack@openai-curated" },

# { type = "connector", id = "connector_googlecalendar" },

# ]

################################################################################

# Config Profiles (separate files)

################################################################################

# To create a config profile, put overrides in a separate profile file under $CODEX_HOME.

# Select it with codex --profile ci.

# For example, a CI profile could live at $CODEX_HOME/ci.config.toml:

# model = "gpt-6.1-sol"

# approval_policy = "on-request"

# sandbox_mode = "read-only"

# service_tier = "fast" # or another supported service tier id

# oss_provider = "ollama"

# model_reasoning_effort = "medium"

# plan_mode_reasoning_effort = "high"

# model_reasoning_summary = "auto"

# model_verbosity = "medium"

# personality = "none" # omit the built-in Personality section

# chatgpt_base_url = "https://chatgpt.com/backend-api/"

# model_catalog_json = "./models.json"

# model_instructions_file = "/absolute/or/relative/path/to/instructions.txt"

# experimental_compact_prompt_file = "./compact_prompt.txt"

# features = { shell_snapshot = false }

################################################################################

# Projects (trust levels)

################################################################################

[projects]

# Mark specific worktrees as trusted or untrusted.

# [projects."/absolute/path/to/project"]

# trust_level = "trusted" # or "untrusted"

################################################################################

# OpenTelemetry (OTEL)

################################################################################

[otel]

# Each option sends potentially sensitive text to the configured OTLP log exporter.

# log_agent_responses = false

# log_guardian_assessments = false

# Byte limit for logged tool results. Model-visible output has a separate limit.

# tool_result.max_bytes = 2048

# span_attributes = { team = "platform" }

# tracestate = { acme = { region = "eu" } }

# Include user prompt text in logs. Default: false

log_user_prompt = false

# Environment label applied to telemetry. Default: "dev"

environment = "dev"

# Exporter: none (default) | otlp-http | otlp-grpc

exporter = "none"

# Trace exporter: none (default) | otlp-http | otlp-grpc

trace_exporter = "none"

# Metrics exporter: none | statsig | otlp-http | otlp-grpc

# The default Statsig exporter follows analytics.enabled. Custom OTLP exporters run independently.

# Set to none to disable metrics export.

metrics_exporter = "statsig"

# Example OTLP/HTTP exporter configuration

# [otel.exporter."otlp-http"]

# endpoint = "https://otel.example.com/v1/logs"

# protocol = "binary" # "binary" | "json"

# [otel.exporter."otlp-http".headers]

# "x-otlp-api-key" = "${OTLP_TOKEN}"

# [otel.exporter."otlp-http".tls]

# ca-certificate = "certs/otel-ca.pem"

# client-certificate = "/etc/codex/certs/client.pem"

# client-private-key = "/etc/codex/certs/client-key.pem"

# Example OTLP/gRPC trace exporter configuration

# [otel.trace_exporter."otlp-grpc"]

# endpoint = "https://otel.example.com:4317"

# headers = { "x-otlp-meta" = "abc123" }

################################################################################

# Windows

################################################################################

[windows]

# Windows sandbox implementation: mxc | elevated | unelevated

# Legacy fallback when features.prefer_mxc is enabled. Explicit mxc selection does not fall back.

sandbox = "elevated"
```

### Configuration

Source: [Configuration](configuration.md)

Set defaults, add durable context, and customize how ChatGPT and Codex developer tools work.

Configuration shapes how ChatGPT and Codex developer tools behave across chats, repositories, and machines. Durable context, config files, repository guidance, subagents, external connections, and Linux and Windows setup work together to keep those workflows consistent for individuals and teams.

[Explore customization](customization/overview.md)

<a name="section-999"></a>

#### Customization

Adapt the experience and carry useful context between chats.

- [Customization overview](customization/overview.md): Customize ChatGPT and Codex with guidance, skills, MCP, and subagents.

- [Memories](customization/memories.md): Let ChatGPT retain useful context across chats.

- [Computer History](customization/computer-history.md): Use recent computer activity as context and manage what is included.

<a name="section-1000"></a>

#### Config file

Control models, tools, environments, and defaults with configuration files and variables.

- [Config basics](config-file/config-basic.md): Understand configuration layers and create a config file.

- [Advanced config](config-file/config-advanced.md): Use profiles, providers, policies, and advanced options.

- [Config reference](config-file/config-reference.md): Look up every supported configuration key.

- [Environment variables](config-file/environment-variables.md): Set values that change across systems and sessions.

- [Sample config](config-file/config-sample.md): Start from a complete, annotated configuration example.

<a name="section-1001"></a>

#### Agent configuration

Shape how agents collaborate and follow project guidance.

- [AGENTS.md](agent-configuration/agents-md.md): Give Codex durable instructions for a repository.

- [Subagents](agent-configuration/subagents.md): Delegate focused tasks to specialized agents.

- [Speed](agent-configuration/speed.md): Control how quickly and deeply Codex works.

- [Rules](agent-configuration/rules.md): Define commands Codex can run automatically.

<a name="section-1002"></a>

#### Extend ChatGPT and Codex

Package knowledge, connect services, and add capabilities.

- [Record & Replay](extend/record-and-replay.md): Show ChatGPT or Codex a workflow and turn it into a reusable skill.

- [MCP](extend/mcp.md): Connect Codex developer tools to external tools and context.

<a name="section-1003"></a>

#### Linux

Install and update ChatGPT on a supported Linux desktop.

- [ChatGPT desktop app](linux/linux-app.md): Install the Linux preview on Ubuntu, Debian, Fedora, or Arch Linux.

<a name="section-1004"></a>

#### Windows

Run Codex natively on Windows or inside WSL.

- [ChatGPT desktop app](windows/windows-app.md): Use the ChatGPT desktop app with PowerShell or WSL workflows.

- [Windows sandbox](windows/windows-sandbox.md): Run Codex with native filesystem and command isolation.

- [WSL](windows/wsl.md): Use Codex in a Linux environment managed by Windows.

### Personalize ChatGPT

Source: [Personalize ChatGPT](personalize.md)

Personalize ChatGPT so its responses and working style better match your
preferences. You control which personalization features are enabled and can
change them in settings. Available controls vary between web and desktop.

<a name="section-1005"></a>

#### Choose a personality on the web

On ChatGPT web, open **Settings > Personalization > Base style and tone** to
choose how ChatGPT responds. A personality changes its style and tone; it
doesn't change its capabilities.

<a name="section-1006"></a>

#### Add custom instructions

Use custom instructions for preferences you want ChatGPT to follow across
chats, such as your preferred response style. In Codex, these personal
instructions are stored in your global `AGENTS.md` file. Projects and
repositories can also provide their own instructions.

[Learn how `AGENTS.md` instructions work](agent-configuration/agents-md.md).

<a name="section-1007"></a>

#### Match your writing style

In ChatGPT on the web, writing style uses your own writing from connected
apps to help drafts sound like you.

1. Open [Set up writing style](https://chatgpt.com/?surface=work&writing_style=setup).
2. Connect the available email, messaging, or document apps you want ChatGPT
   to use. Available apps depend on your account and workspace.
3. Select **Use writing style** to enable it. Connecting an app alone doesn't
   complete setup.
4. Ask ChatGPT to draft an email, message, or document.

To turn it off, open **Settings > Personalization > Writing** on the web and
disable **Reference my writing style**. You can return to setup from the same
section.

<a name="section-1008"></a>

#### Carry context forward with memories

[Memories](customization/memories.md) let ChatGPT carry useful context from earlier chats
into future work. They can include stable preferences, recurring workflows,
project conventions, and other context you would otherwise need to repeat.

Memories are separate from required project guidance. Keep instructions that
must always apply in `AGENTS.md` or checked-in project documentation.

<a name="section-1009"></a>

#### Add recent activity with Computer History

[Computer History](customization/computer-history.md) is an opt-in macOS
desktop feature that can turn activity across allowed apps and websites into
memories and a timeline. It uses interaction events, along with text and other
context available through macOS accessibility features. It does not include
screenshots in your history or record audio.

Review what Computer History includes before enabling it. You can pause it,
exclude apps and websites, inspect or delete individual timeline items, and
clear recent or all history at any time.

<a name="section-1010"></a>

#### Manage personalization

Open [**Settings**](codex://settings) to update your personal instructions,
memories, and other available personalization controls. See
[ChatGPT desktop app settings](reference/settings.md) for an overview of
everyday preferences.

### Sign in with ChatGPT

Source: [Sign in with ChatGPT](sign-in-with-chatgpt.md)

Sign in with ChatGPT lets you sign in to participating apps and sites with your
ChatGPT account. In supported apps, eligible ChatGPT Go, Plus, Pro, and Business
subscribers can also choose to use their ChatGPT plan for AI requests.

Signing in and using your plan are separate permissions. You review what an app
can access before you connect it.

<a name="section-1011"></a>

#### Partners

Apps with ChatGPT plan usage:

    li>a]:block [&>li>a]:rounded-xl [&>li>a]:border [&>li>a]:border-default [&>li>a]:bg-surface-secondary [&>li>a]:px-4 [&>li>a]:py-4 [&>li>a]:text-center [&>li>a]:font-medium [&>li>a:hover]:underline">

        [Amp Code](https://ampcode.com/auth/sign-in)

        [Conductor](https://app.conductor.build/users/log_in)

        [Dactyl](https://dactyl.dev/)

        [Devin](https://app.devin.ai/login)

        [Hermes Agent](https://portal.nousresearch.com/login)

        [Hyperagent](https://hyperagent.com/login)

        [Kilo Code](https://app.kilo.ai/users/sign_in)

        [Lovable (coming soon)](https://lovable.dev/login)

        [Notion](https://app.notion.com/login)

        [Vercel](https://vercel.com/login)

        [Vorflux](https://us1.vorflux.com/login)

        [Warp](https://app.warp.dev/login)

Apps with sign-in only:

{
"These apps let you sign in with ChatGPT without using your ChatGPT plan."
}

    li>a]:block [&>li>a]:rounded-xl [&>li>a]:border [&>li>a]:border-default [&>li>a]:bg-surface-secondary [&>li>a]:px-4 [&>li>a]:py-4 [&>li>a]:text-center [&>li>a]:font-medium [&>li>a:hover]:underline">

        [Airtable](https://airtable.com/login)

        [Canva](https://www.canva.com/login/)

        [GitLab](https://gitlab.com/users/sign_in)

        [HubSpot](https://app.hubspot.com/login)

        [Supabase](https://supabase.com/dashboard/sign-in)

Open-source integrations:

    li>a]:block [&>li>a]:rounded-xl [&>li>a]:border [&>li>a]:border-default [&>li>a]:bg-surface-secondary [&>li>a]:px-4 [&>li>a]:py-4 [&>li>a]:text-center [&>li>a]:font-medium [&>li>a:hover]:underline">

        [OpenClaw](https://github.com/openclaw/openclaw)

        [OpenCode](https://github.com/anomalyco/opencode)

        [Pi](https://github.com/earendil-works/pi)

        [T3](https://github.com/pingdotgg/t3code)

1. In a participating app or site, select **Continue with ChatGPT**.
2. Sign in to the ChatGPT account you want to use.
3. Review the account information the app is requesting, such as your name, email
   address, and profile picture.
4. Continue to finish signing in. If you already have an account with the app using
   the same email address, follow the app's prompts to confirm and link the accounts.

You can also link ChatGPT to an existing account in a participating app. Sign in
to the app, then look for the ChatGPT option in its account or billing settings.

<a name="section-1012"></a>

#### Use your ChatGPT plan

Some apps let you use your ChatGPT plan for eligible AI requests. These requests
count toward the [usage allowance](pricing.md) your plan includes for Codex
and eligible tasks in ChatGPT.

When an app asks to use your plan, review the **Use your ChatGPT plan** permission
and choose whether to allow it. Select **Continue** to proceed.

App usage counts toward your existing plan limits. Connecting an app does not add
a new allowance, and the app may have its own fees.

Using your plan does not give the app access to your ChatGPT conversations or
memories. Review any other permissions the app requests separately.

<a name="section-1013"></a>

#### See and manage usage

In ChatGPT, open **Settings > Usage** to see how connected apps use your plan.

To set a limit for an app:

1. Under **App limits**, open the percentage menu next to the app.
2. Set its weekly limit as a percentage of your overall weekly plan usage.
3. Select **Save**.

An app's limit is a cap, not a separate allowance or a reserved portion of your
plan.

To completely disconnect access for an external partner tool, go to **ChatGPT
Settings > Security and login > Sign in with ChatGPT**, select the app, and select
**Disconnect**.

For help with Sign in with ChatGPT, visit the [OpenAI Help Center](https://help.openai.com/en/articles/20001542).

<a name="section-1014"></a>

#### Admin Controls for Business Admins

Business admins have granular control over which apps their teams can use and how
much of each member's subscription allowance those apps can consume. Set up access
and usage controls in two steps.

<a name="section-1015"></a>

#### Step 1: Enable ChatGPT plan usage

Go to [admin.openai.com](https://admin.openai.com), then open **Tenant settings > External access**.
Select an app and set **Use ChatGPT plan** to **Allowed**. Repeat for each app you
want your team to use.

<a name="section-1016"></a>

#### Step 2: Set workspace usage limits, if needed

Go to [admin.openai.com](https://admin.openai.com), select your workspace, and open **Usage limits**.
Under **ChatGPT plan**, find **Usage in other services** and select **Edit**.
Set the percentage of each member's included
allowance that approved services can use, select **Apply**, then **Save changes**.

Business users can also set their own app limits in **Settings > Usage** or turn
off ChatGPT plan usage for apps they've connected and used.

<a name="section-1017"></a>

#### For developers

To add Sign in with ChatGPT to your app, start with the [Sign in with ChatGPT developer documentation](https://developers.openai.com/siwc).

---

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual--part-2.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-4.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/codex-manual.md)
