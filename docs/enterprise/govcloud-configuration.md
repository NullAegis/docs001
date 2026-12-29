# GovCloud 部署

[全书目录](../../CATALOG.md) · [上一章 · 在 CI/CD 中维持 Codex 账号的登录状态（进阶）](../auth/ci-cd-auth.md) · [下一章 · HIPAA 配置](../hipaa-configuration.md)

<details>
<summary>本章目录</summary>

- [Shared responsibility](#section-32)
- [Before you begin](#section-33)
- [1. Deploy device requirements](#section-34)
- [2. Configure provider routing and network controls](#section-36)
- [3. Verify the deployment](#section-39)
- [Troubleshoot common problems](#section-40)
- [Feature settings](#section-41)
- [Before you begin](#section-42)
- [1. Deploy device requirements](#section-43)
- [3. Verify the deployment](#section-45)
- [Troubleshoot common problems](#section-46)
- [Feature settings](#section-47)

</details>

This guide explains how to configure Codex to perform inference against Amazon Bedrock in GovCloud. We cover AWS access, managed device settings, and network controls.

[Codex configuration reference](https://learn.chatgpt.com/codex/config-file/config-reference) 

This guide is not legal advice and does not grant an authorization to operate (ATO). Review the configuration, selected AWS services, endpoint controls, and data flows with your security and authorizing officials against your agency’s requirements and system security plan.

<a name="shared-responsibility"></a>

<a name="section-32"></a>

## Shared responsibility

Review the [AWS shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/)  and your selected services’ documentation to understand which controls AWS provides. Your agency is responsible for authorizing their use.

In a supported deployment, Codex sends inference requests to the configured Bedrock endpoint using AWS authentication. Your organization secures the devices running Codex, including credentials, repositories, local records, and enabled third-party services. Using GovCloud for inference does not establish that the entire workflow meets your agency’s requirements.

<a name="govcloud-setup-label"></a>

 Codex client         

[Verification checklist](govcloud-configuration.md#3-verify-the-deployment)  · [Feature settings](govcloud-configuration.md#feature-settings) 

<a name="1-prepare-aws-access"></a>

<a name="before-you-begin"></a>

<a name="section-33"></a>

## Before you begin

Use desktop app version 26.1002.51308 or later, as shown in About.

| Prepare | What you need |
| --- | --- |
| AWS access | An AWS GovCloud account with access to the Bedrock model you’ll use. |
| Configuration | A reviewed `requirements.toml`, approved network destinations, and rollback instructions. |
| Device management | System configuration or MDM access, with app, device, and agent-command network policies. |

<a name="deploy-device-managed-requirements"></a>

<a name="2-deploy-device-requirements"></a>

<a name="1-deploy-device-requirements"></a>

<a name="section-34"></a>

## 1. Deploy device requirements

Deploy `requirements.toml` through system configuration or MDM before app launch. Follow [Managed configuration](https://learn.chatgpt.com/codex/enterprise/managed-configuration)  for file locations and MDM delivery. Protect the managed policy and verify its settings on the machine running Codex in [step 3](govcloud-configuration.md#3-verify-the-deployment) .

<a name="recommended-requirementstoml"></a>

<a name="section-35"></a>

### Recommended `requirements.toml`

The default `requirements.toml` below is intentionally restrictive. Administrators can enable additional features if they accept the risk that they pose. Reference the [feature docs](govcloud-configuration.md#feature-settings)  and [network control docs](https://learn.chatgpt.com/codex/enterprise/managed-configuration#configure-network-access-requirements) .

requirements.toml

````
# Disable ChatGPT sign-in.
allowed_login_methods = ["api"]

# https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations
allowed_sandbox_modes = ["read-only", "workspace-write"]

# Approval prompts are reviewed by the user.
allowed_approvals_reviewers = ["user"]
allowed_approval_policies = [
{ granular = { sandbox_approval = false, rules = true, mcp_elicitations = false, request_permissions = false, skill_approval = true } },
]

# Allow cached search only if your AWS GovCloud Region supports web search.
allowed_web_search_modes = ["disabled", "cached"]

# Block agent browser use and native-app control.
allow_browser_and_computer_use = false

# Appshots: https://learn.chatgpt.com/docs/appshots
allow_appshots = false

# Remote control: https://learn.chatgpt.com/docs/remote-connections#pick-up-work-from-another-device
allow_remote_control = false

# Managed hooks: https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-managed-hooks-from-requirements
allow_managed_hooks_only = true

check_for_update_on_startup = false

# MCP servers, apps, and plugins are disabled by default.
# Admins can enable supported integrations after accepting the risks
# for their use case and configuring access and network controls.
# https://learn.chatgpt.com/docs/enterprise/managed-configuration
mcp_servers = {}

[features]
apps = false
enable_mcp_apps = false
plugins = false

# Enable the network proxy for sandboxed commands.
# https://learn.chatgpt.com/docs/agent-approvals-security#network-isolation
network_proxy = true

in_app_dictation = false
realtime_conversation = false

# Browser controls: https://learn.chatgpt.com/docs/enterprise/managed-configuration#disable-codex-feature-surfaces
# Note that both browser use and computer use are up to your organization's risk appetite.
# An agent using your browser or computer may navigate to any websites or applications that the
# computer has access to. OpenAI does not currently provide additional protections restricting
# the network paths that browser use and computer use may exercise.
in_app_browser = false
browser_use = false
browser_use_external = false
browser_use_full_cdp_access = false

# Computer Use: https://learn.chatgpt.com/docs/computer-use
# Enable after accepting the risks and configuring app and network access.
computer_use = false

# Set to true to let users update through the app.
# App-store, package-manager, and MDM updates are controlled separately.
# https://learn.chatgpt.com/docs/enterprise/manage-app-updates#turn-off-in-app-updates
in_app_updates = false

image_generation = false

# Memories: https://learn.chatgpt.com/docs/customization/memories
memories = false

# Computer History: https://learn.chatgpt.com/docs/customization/computer-history
chronicle = false

external_agent_memory_import = false

# We recommend that users review approval requests themselves.
# Admins can enable automatic review after accepting the risks for their use case.
# https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews
guardian_approval = false
guardianv2 = false

# Disable background skill-search experiments.
skill_search = false

# Hooks: https://learn.chatgpt.com/docs/hooks
hooks = false

# If you enable web search, use cached search through Bedrock Mantle
# where supported by your AWS GovCloud Region.
standalone_web_search = false

# Disable feedback submissions to OpenAI.
[feedback]
enabled = false

# Network controls for agent commands:
# https://learn.chatgpt.com/docs/enterprise/managed-configuration#configure-network-access-requirements
[experimental_network]
enabled = true
managed_allowed_domains_only = true

# No domains allowed by default. Add destinations approved for your use case.
domains = {}

# Add approved Unix socket paths here.
unix_sockets = {}

# Set to true when using an organization-approved upstream proxy.
allow_upstream_proxy = false

# Keep the command proxy bound to localhost.
dangerously_allow_non_loopback_proxy = false
dangerously_allow_all_unix_sockets = false

# Local/private networking: https://learn.chatgpt.com/docs/agent-approvals-security#local-and-private-destinations
allow_local_binding = false

# App network controls: https://learn.chatgpt.com/docs/enterprise/managed-configuration#control-desktop-app-network-destinations
[application.network]
enabled = true

# Example: Bedrock Mantle in us-gov-west-1.
# Replace this hostname with the Bedrock endpoint configured in config.toml.
[application.network.domains]
"bedrock-mantle.us-gov-west-1.api.aws" = "allow"

# OpenAI and ChatGPT endpoints.
# We recommend denying these endpoints to avoid any risk that user data is sent to commercial OpenAI infrastructure.
"api.openai.com" = "deny"
"chat.openai.com" = "deny"
"chatgpt.com" = "deny"
"ab.chatgpt.com" = "deny"
"platform.openai.com" = "deny"
"auth.openai.com" = "deny"
"gov.api.openai.com" = "deny"
"gov.chatgpt.com" = "deny"
"sdfedpreastus2.oaiusercontent.com" = "deny"
"o33249.ingest.us.sentry.io" = "deny"
"persistent.oaistatic.com" = "deny"
"oaisidekickupdates.blob.core.windows.net" = "deny"

# Windows only: https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml
[windows]
allowed_sandbox_implementations = ["elevated"]
````

<a name="configure-api-access-and-routing"></a>

<a name="3-configure-provider-routing-and-network-controls"></a>

<a name="2-configure-provider-routing-and-network-controls"></a>

<a name="section-36"></a>

## 2. Configure provider routing and network controls

Set the provider, model, Region, and endpoint in `config.toml` or managed defaults. Users can change these defaults within the limits set by `requirements.toml`.

<a name="recommended-configtoml"></a>

<a name="section-37"></a>

### Recommended `config.toml`

The example below uses Mantle in `us-gov-west-1`. Replace the model ID and AWS profile with your deployment’s values. For another supported Region or endpoint, update the URL, Region, and network policy together.

The example turns off optional diagnostics and data sharing. Keep AWS credentials outside the TOML file. Keep the AWS profile, credentials, and credential helper scripts outside folders Codex can modify.

config.toml

````
# Replace with your approved Bedrock model ID.
model = "openai.gpt-5.6-terra"
model_provider = "amazon-bedrock"
approval_policy = { granular = { sandbox_approval = false, rules = true, mcp_elicitations = false, request_permissions = false, skill_approval = true } }
sandbox_mode = "workspace-write"

# Set to "cached" only when supported by your model and GovCloud Region
# and approved for your deployment.
# https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html
web_search = "disabled"

# Example: Bedrock Mantle in us-gov-west-1.
[model_providers.amazon-bedrock]
base_url = "https://bedrock-mantle.us-gov-west-1.api.aws/openai/v1"
wire_api = "responses"
requires_openai_auth = false

[model_providers.amazon-bedrock.aws]
region = "us-gov-west-1"

# Replace with your AWS profile name.
profile = "codex-govcloud"

[sandbox_workspace_write]
# Command destinations are controlled by requirements.toml.
network_access = true

# Disable sending Codex usage analytics to OpenAI.
[analytics]
enabled = false

# OpenTelemetry exports are off by default.
# Admins can configure an approved collector for logs, traces, and metrics.
# https://learn.chatgpt.com/docs/config-file/config-advanced#observability-and-telemetry
[otel]
exporter = "none"
trace_exporter = "none"
metrics_exporter = "none"
log_user_prompt = false
````

This example uses AWS credentials with Bedrock Mantle. For Bedrock Runtime or a gateway, follow the [provider setup instructions](https://learn.chatgpt.com/codex/amazon-bedrock) .

<a name="apply-network-controls"></a>

<a name="section-38"></a>

### Apply network controls

Add approved app destinations, including Bedrock, to [`application.network.domains`](https://learn.chatgpt.com/codex/enterprise/managed-configuration#control-desktop-app-network-destinations) . Add approved command destinations to [`experimental_network.domains`](https://learn.chatgpt.com/codex/enterprise/managed-configuration#configure-network-access-requirements) .

Codex’s network settings do not replace your device firewall.

<a name="deploy-and-verify-the-policy"></a>

<a name="4-verify-the-deployment"></a>

<a name="3-verify-the-deployment"></a>

<a name="section-39"></a>

## 3. Verify the deployment

1. Confirm that your policy is active and Codex is using the intended AWS credentials and Bedrock settings. 
1. Run an approved workflow with sample data. 
1. Confirm that user settings cannot override the managed restrictions. 
1. Test invalid or expired credentials and routing failures. Confirm that content is not sent to an unapproved destination. 

<a name="troubleshoot-common-problems"></a>

<a name="section-40"></a>

## Troubleshoot common problems

| Problem | What to check |
| --- | --- |
| Unsupported endpoint | Confirm with OpenAI that your installed desktop and app-server versions support the endpoint and model. |
| Wrong AWS account or role | Check the active credentials and selected AWS profile. A Bedrock API key may take precedence over the profile. |
| Restrictions aren’t applied | Confirm the intended `requirements.toml` is loaded on the machine running Codex. |
| Feature still unavailable | Check the feature docs for required settings and Bedrock support, then check your network controls. |

<a name="bedrock-capability-restrictions"></a>

<a name="reference-bedrock-capability-restrictions"></a>

<a name="feature-settings"></a>

<a name="section-41"></a>

## Feature settings

Users cannot override feature settings enforced by `requirements.toml`.

The table summarizes the configuration above. On means permitted where supported; other permissions and network controls still apply.

For provider support, see [Bedrock feature availability](https://learn.chatgpt.com/codex/amazon-bedrock#feature-availability) .

| Feature | Default | Notes |
| --- | --- | --- |
| Local coding, files, Git, and subagents | On | — |
| [Local scheduled tasks](https://learn.chatgpt.com/codex/automations)  | On | — |
| [Browser](https://learn.chatgpt.com/codex/browser)  | Off | Includes the built-in browser, connected browsers, agent browser control, and Developer mode. |
| [Computer Use](https://learn.chatgpt.com/codex/computer-use)  and [Appshots](https://learn.chatgpt.com/codex/appshots)  | Off | — |
| [Memory](https://learn.chatgpt.com/codex/customization/memories)  and [Computer History](https://learn.chatgpt.com/codex/customization/computer-history)  | Off | — |
| [Image generation](https://learn.chatgpt.com/codex/image-generation)  | Off | Does not block image inputs or reading existing image files. |
| [Web search](https://learn.chatgpt.com/codex/web-search)  | Off | Cached search requires support in your model and GovCloud Region. Command-network rules do not restrict hosted search. |
| [Apps and plugins](https://learn.chatgpt.com/codex/plugins)  | Off | — |
| [Configured MCP servers](https://learn.chatgpt.com/codex/enterprise/managed-configuration)  | Off | Admins can enable approved servers after accepting the risks for their use case and configuring access and network controls. |
| Interactive MCP apps | Off | — |
| Dictation | Off | — |
| [Automatic approval review](https://learn.chatgpt.com/codex/agent-approvals-security#automatic-approval-reviews)  | Off | — |
| [Remote control](https://learn.chatgpt.com/codex/remote-connections#pick-up-work-from-another-device)  | Off | SSH connections are separate. |
| [App updates](https://learn.chatgpt.com/codex/enterprise/manage-app-updates)  | Off | — |

<a name="enable-optional-capabilities"></a>

Enabling agent browser use or Computer Use also requires `allow_browser_and_computer_use = true`.

[Verification checklist](govcloud-configuration.md#3-verify-the-cli-deployment)  · [Feature settings](govcloud-configuration.md#cli-feature-settings) 

<a name="codex-cli"></a>

Configure Codex CLI to perform inference against Amazon Bedrock in GovCloud. The [shared responsibility guidance](govcloud-configuration.md#shared-responsibility)  also applies to CLI deployments.

<a name="cli-prerequisites"></a>

<a name="section-42"></a>

## Before you begin

Install [Codex CLI](https://learn.chatgpt.com/codex/cli)  and check the installed version:

````
codex --version
````

Use Codex CLI 0.162.0 or newer.

You need an AWS GovCloud account with access to the Bedrock model you’ll use, and administrator access to deploy `requirements.toml` on the machine running Codex. For WSL or SSH, apply the configuration inside the environment where the CLI runs.

<a name="1-deploy-cli-requirements"></a>

<a name="section-43"></a>

## 1. Deploy device requirements

Deploy `requirements.toml` through system configuration or MDM before CLI launch. Follow [Managed configuration](https://learn.chatgpt.com/codex/enterprise/managed-configuration)  for file locations and MDM delivery. Protect the managed policy and verify its settings on the machine running Codex in [step 3](govcloud-configuration.md#3-verify-the-cli-deployment) .

<a name="cli-recommended-requirementstoml"></a>

### 

Recommended `requirements.toml`

The default `requirements.toml` below is intentionally restrictive. Administrators can enable additional features if they accept the risk that they pose. Reference the [feature docs](govcloud-configuration.md#cli-feature-settings)  and [network control docs](https://learn.chatgpt.com/codex/enterprise/managed-configuration#configure-network-access-requirements) .

requirements.toml

````
# Disable ChatGPT sign-in.
allowed_login_methods = ["api"]

# https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations
allowed_sandbox_modes = ["read-only", "workspace-write"]

# Approval prompts are reviewed by the user.
allowed_approvals_reviewers = ["user"]
allowed_approval_policies = [
{ granular = { sandbox_approval = false, rules = true, mcp_elicitations = false, request_permissions = false, skill_approval = true } },
]

# Allow cached search only if your AWS GovCloud Region supports web search.
allowed_web_search_modes = ["disabled", "cached"]

# Remote control: https://learn.chatgpt.com/docs/cli/reference#codex-remote-control
allow_remote_control = false

# Managed hooks: https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-managed-hooks-from-requirements
allow_managed_hooks_only = true

check_for_update_on_startup = false

# MCP servers, apps, and plugins are disabled by default.
# Admins can enable supported integrations after accepting the risks
# for their use case and configuring access and network controls.
# https://learn.chatgpt.com/docs/enterprise/managed-configuration
mcp_servers = {}

[features]
apps = false
plugins = false

# Enable the network proxy for sandboxed commands.
# https://learn.chatgpt.com/docs/agent-approvals-security#network-isolation
network_proxy = true

realtime_conversation = false
image_generation = false

# Memories: https://learn.chatgpt.com/docs/customization/memories
memories = false
external_agent_memory_import = false

# We recommend that users review approval requests themselves.
# Admins can enable automatic review after accepting the risks for their use case.
# https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews
guardian_approval = false
guardianv2 = false

# Disable background skill-search experiments.
skill_search = false

# Hooks: https://learn.chatgpt.com/docs/hooks
hooks = false

# If you enable web search, use cached search through Bedrock Mantle
# where supported by your AWS GovCloud Region.
standalone_web_search = false

# Disable feedback submissions to OpenAI.
[feedback]
enabled = false

# Network controls for agent commands:
# https://learn.chatgpt.com/docs/enterprise/managed-configuration#configure-network-access-requirements
[experimental_network]
enabled = true
managed_allowed_domains_only = true

# No domains allowed by default. Add destinations approved for your use case.
domains = {}

# Add approved Unix socket paths here.
unix_sockets = {}

# Set to true when using an organization-approved upstream proxy.
allow_upstream_proxy = false

# Keep the command proxy bound to localhost.
dangerously_allow_non_loopback_proxy = false
dangerously_allow_all_unix_sockets = false

# Local/private networking: https://learn.chatgpt.com/docs/agent-approvals-security#local-and-private-destinations
allow_local_binding = false

# Application network controls: https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml
[application.network]
enabled = true

# Example: Bedrock Mantle in us-gov-west-1.
# Replace this hostname with the Bedrock endpoint configured in config.toml.
[application.network.domains]
"bedrock-mantle.us-gov-west-1.api.aws" = "allow"

# OpenAI and ChatGPT endpoints.
# We recommend denying these endpoints to avoid any risk that user data is sent to commercial OpenAI infrastructure.
"api.openai.com" = "deny"
"chat.openai.com" = "deny"
"chatgpt.com" = "deny"
"ab.chatgpt.com" = "deny"
"platform.openai.com" = "deny"
"auth.openai.com" = "deny"
"gov.api.openai.com" = "deny"
"gov.chatgpt.com" = "deny"
"sdfedpreastus2.oaiusercontent.com" = "deny"
"o33249.ingest.us.sentry.io" = "deny"
"persistent.oaistatic.com" = "deny"
"oaisidekickupdates.blob.core.windows.net" = "deny"

# Windows only: https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml
[windows]
allowed_sandbox_implementations = ["elevated"]
````

<a name="2-configure-the-cli"></a>

## 

2. Configure provider routing and network controls

Put `config.toml` in `~/.codex/config.toml` on Linux or macOS, or `%USERPROFILE%\.codex\config.toml` on Windows. If you set `CODEX_HOME`, use its `config.toml` instead. Users can change these defaults within the limits set by `requirements.toml`.

<a name="cli-recommended-configtoml"></a>

### 

Recommended `config.toml`

The example uses Mantle in `us-gov-west-1`. Replace the model ID and AWS profile with your deployment’s values. For another supported Region or endpoint, update the URL, Region, and network policy together.

Keep AWS credentials outside the TOML file. Keep the AWS profile, credentials, and credential helper scripts outside folders Codex can modify. The CLI uses AWS credentials for this provider; ChatGPT sign-in and an OpenAI API key are not required. See [Bedrock authentication options](https://learn.chatgpt.com/codex/amazon-bedrock#authentication-options) .

config.toml

````
# Replace with your approved Bedrock model ID.
model = "openai.gpt-5.6-terra"
model_provider = "amazon-bedrock"
approval_policy = { granular = { sandbox_approval = false, rules = true, mcp_elicitations = false, request_permissions = false, skill_approval = true } }
sandbox_mode = "workspace-write"

# Set to "cached" only when supported by your model and GovCloud Region
# and approved for your deployment.
# https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html
web_search = "disabled"

# Example: Bedrock Mantle in us-gov-west-1.
[model_providers.amazon-bedrock]
base_url = "https://bedrock-mantle.us-gov-west-1.api.aws/openai/v1"
wire_api = "responses"
requires_openai_auth = false

[model_providers.amazon-bedrock.aws]
region = "us-gov-west-1"

# Replace with your AWS profile name.
profile = "codex-govcloud"

[sandbox_workspace_write]
# Command destinations are controlled by requirements.toml.
network_access = true

# Disable sending Codex usage analytics to OpenAI.
[analytics]
enabled = false

# OpenTelemetry exports are off by default.
# Admins can configure an approved collector for logs, traces, and metrics.
# https://learn.chatgpt.com/docs/config-file/config-advanced#observability-and-telemetry
[otel]
exporter = "none"
trace_exporter = "none"
metrics_exporter = "none"
log_user_prompt = false
````

<a name="cli-apply-network-controls"></a>

<a name="section-44"></a>

### Apply network controls

Add approved CLI destinations, including Bedrock, to `application.network.domains`. Add approved command destinations to `experimental_network.domains`. These are separate controls: allowing Bedrock for model requests does not allow agent commands to contact it.

In CLI 0.162.0, interactive sessions and `codex exec` apply `application.network` to Codex’s model and service requests. It does not cover standalone `codex login` or daemon update downloads. Codex’s network settings do not replace your device firewall. Use the firewall to restrict those destinations and credential-helper traffic.

<a name="3-verify-the-cli-deployment"></a>

<a name="section-45"></a>

## 3. Verify the deployment

Start a new CLI process after changing the configuration. From a repository, run:

````
codex
````

1. Open `/status` and confirm the model and provider. Check that the configured AWS profile uses the intended credentials. 
1. Run an approved workflow with sample data. 
1. Confirm that user settings and CLI flags cannot override the managed restrictions. 
1. Test invalid or expired credentials and routing failures. Confirm that content is not sent to an unapproved destination. 

Also check non-interactive use from a repository:

````
codex exec --sandbox read-only "Reply with exactly: bedrock-ok"
````

`codex exec` does not prompt for approval; actions that require approval fail.

Expect `bedrock-ok`. Confirm the provider and model in the CLI output; the reply alone does not identify the route. Follow with an approved workflow that reads a sample file, and repeat the policy checks for `codex exec`.

<a name="cli-troubleshooting"></a>

<a name="section-46"></a>

## Troubleshoot common problems

| Problem | What to check |
| --- | --- |
| Unsupported endpoint | Confirm with OpenAI that your installed CLI version supports the endpoint and model. |
| Wrong AWS account or role | Check the profile in `model_providers.amazon-bedrock.aws` and its active credentials. |
| Restrictions aren’t applied | Confirm `requirements.toml` is installed on the machine running the CLI, then start a new process. |
| A command cannot access the network | Check the active sandbox, `sandbox_workspace_write.network_access`, and the managed command-domain allowlist. The sample allows no command destinations by default. |
| Feature still unavailable | Check the feature docs for required settings and Bedrock support, then check your network controls. |

<a name="cli-feature-settings"></a>

<a name="section-47"></a>

## Feature settings

Users cannot override feature settings enforced by `requirements.toml`.

The table summarizes the configuration above. On means permitted where supported; other permissions and network controls still apply.

For provider support, see [Bedrock feature availability](https://learn.chatgpt.com/codex/amazon-bedrock#feature-availability) .

| Feature | Default | Notes |
| --- | --- | --- |
| Local coding, files, Git, and subagents | On | — |
| CLI voice | Off | — |
| [Memory](https://learn.chatgpt.com/codex/customization/memories)  | Off | — |
| [Image generation](https://learn.chatgpt.com/codex/image-generation)  | Off | Does not block image inputs or reading existing image files. |
| [Web search](https://learn.chatgpt.com/codex/web-search)  | Off | Cached search requires support in your model and GovCloud Region. Command-network rules do not restrict hosted search. |
| [Apps and plugins](https://learn.chatgpt.com/codex/plugins)  | Off | — |
| [Configured MCP servers](https://learn.chatgpt.com/codex/enterprise/managed-configuration)  | Off | Admins can enable approved servers after accepting the risks for their use case and configuring access and network controls. |
| [Automatic approval review](https://learn.chatgpt.com/codex/agent-approvals-security#automatic-approval-reviews)  | Off | — |
| [Remote control](https://learn.chatgpt.com/codex/cli/reference#codex-remote-control)  | Off | — |

---

[全书目录](../../CATALOG.md) · [上一章 · 在 CI/CD 中维持 Codex 账号的登录状态（进阶）](../auth/ci-cd-auth.md) · [下一章 · HIPAA 配置](../hipaa-configuration.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/enterprise/govcloud-configuration)
