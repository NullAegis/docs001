# Codex 手册（Markdown）（2/6）

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-3.md)

<details>
<summary>本章目录</summary>

- [Approvals, Sandboxing, and Security](#section-459)

</details>

<a name="section-459"></a>

## Approvals, Sandboxing, and Security

<a id="approvals-sandboxing-and-security"></a>

Sandbox behavior, approvals, cyber-safety, and security-specific guidance.

<a name="section-460"></a>

### Codex Security CI/CD overview

Source: [Codex Security CI/CD overview](security/cli/ci.md)

Run Codex Security in CI to review pull or merge requests, scan your default
branch, and save findings and coverage reports.

<a name="section-461"></a>

#### Prepare the workflow

Running scans requires Codex Security access. Store an OpenAI API key in your
CI provider's secret store as `CODEX_SECURITY_API_KEY`, then map it to the scan
process's `OPENAI_API_KEY` environment variable.

Run scans only for repositories and changes you trust. Scans use the runner's
local permissions and don't pause for approval. Keep unrelated credentials and
deployment steps in separate jobs.

<a name="section-462"></a>

#### Use an approved Daybreak model

For Daybreak Blue access through [Trusted Access for
Cyber](https://learn.chatgpt.com/docs/cyber-safety#trusted-access-for-cyber), set the GitHub Action's
`model` input to `gpt-5.6-sol` and `cyber-access-program` to
`daybreak_blue`. For direct CLI scans, use `--model gpt-5.6-sol`
and `--cyber-access-program daybreak_blue`.

Use an API key from a project that has Daybreak Blue enabled and access to the
selected model. Setting the model or program does not grant access. See
[Configure optional Daybreak access](security/cli/ci/github.md#configure-optional-daybreak-access)
for the Action settings.

<a name="section-463"></a>

#### Choose an integration

<a name="section-464"></a>

#### Add the GitHub Actions workflow

Use the [GitHub Actions guide](security/cli/ci/github.md) for pull-request
checks and scheduled repository scans. The Codex Security Action installs the CLI,
saves reports, and adds a job summary and source annotations.

<a name="section-465"></a>

#### Add the GitLab CI/CD pipeline

Use the [GitLab CI/CD guide](security/cli/ci/gitlab.md) for merge-request,
default-branch, and scheduled scans. Start with a scan-only pipeline, then
adopt report handling, policy enforcement, and optional verified remediation.

<a name="section-466"></a>

#### Use another CI system

Install the public `@openai/codex-security` package and run the CLI directly.
Use `--auth api-key`, choose a repository or diff scan, and save the output in a
private directory outside the Git worktree. Your runner must provide the
dependencies described in the [CLI quickstart](security/cli.md#check-the-prerequisites).

See the [CLI reference](security/cli/reference.md) for scan options, diff
revisions, report formats, state and output directories, and retry behavior.

<a name="section-467"></a>

#### Choose a severity policy

Start with advisory results. Review representative findings, scan coverage,
cost, and runtime before deciding which outcomes should block a merge.

The severity policy considers findings from the current scan at or above your
threshold. Earlier open findings don't affect it. Check scan completeness
separately, since an incomplete scan can report no findings.

Configure enforcement in the [GitHub Actions
guide](https://learn.chatgpt.com/docs/security/cli/ci/github#choose-a-severity-policy) or the [GitLab
CI/CD guide](https://learn.chatgpt.com/docs/security/cli/ci/gitlab#separate-reporting-from-policy-enforcement).
For direct CLI integrations, see [severity enforcement and exit
codes](https://learn.chatgpt.com/docs/security/cli/reference#exit-codes-and-signals).

<a name="section-468"></a>

### Codex Security CLI FAQ

Source: [Codex Security CLI FAQ](security/cli/faq.md)

For installation and a first scan, see the [CLI quickstart](security/cli.md).

<a name="section-469"></a>

#### Repository scans

<a name="section-470"></a>

#### Why does a scan use an API key after sign-in

When your environment includes `OPENAI_API_KEY` or `CODEX_API_KEY`, scans
without an interactive terminal and JSON and JSONL scans use the environment
API key by default, even after a successful ChatGPT or access-token login.
Interactive scans with text output ask you to choose when a ChatGPT sign-in is
also available. Dry runs don't prompt or load credentials.

To use your stored credentials for a scan, select them explicitly:

```bash
npx @openai/codex-security scan . --auth chatgpt
```

To require an API key from `OPENAI_API_KEY` or `CODEX_API_KEY`:

```bash
npx @openai/codex-security scan . --auth api-key
```

To make your stored credentials the automatic default, run
`unset OPENAI_API_KEY CODEX_API_KEY`. For all supported authentication modes,
see the [CLI reference](security/cli/reference.md#select-scan-authentication).

<a name="section-471"></a>

#### Can an interrupted bulk scan resume

Yes. Run the same bulk-scan command with the original CSV and output directory.
Codex Security skips completed repositories.

Add `--max-attempts 3` to retry temporary repository or scan errors:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --max-attempts 3
```

Completed scans keep their results and aren't retried, even when coverage gaps
remain. Coverage gaps don't cause the campaign to exit with code `2`.

<a name="section-472"></a>

#### Findings and coverage

<a name="section-473"></a>

#### Where can teams find earlier scan results

List saved scans for your repository:

```bash
npx @openai/codex-security scans list /path/to/repository
```

Use a scan ID from the results to inspect its findings:

```bash
npx @openai/codex-security scans show SCAN_ID
```

Each completed scan keeps its report, findings, manifest, and supporting
artifacts together. See [Scan
artifacts](https://learn.chatgpt.com/docs/security/cli/reference#scan-artifacts) for the full layout.

To inspect saved scan and worker events, run `scans logs SCAN_ID`. These logs
aren't redacted and can contain source code or credentials.

<a name="section-474"></a>

#### What if the CLI can't save scan history

Codex Security keeps scan history in a workbench database. If the default
state directory isn't writable, choose a private directory outside the
repository:

```bash
export CODEX_SECURITY_STATE_DIR=/path/outside/repository/codex-security-state
```

<a name="section-475"></a>

#### How do scans distinguish new and known findings

List the open findings from all scans of a repository:

```bash
npx @openai/codex-security findings list /path/to/repository
```

The list identifies findings confirmed in the latest scan and earlier open
findings that the scan didn't confirm.

Compare findings across the two scans:

```bash
npx @openai/codex-security scans compare PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

The comparison automatically matches findings by root cause, reuses saved
matches, and identifies new, persisting, reopened, not observed, resolved, and
unknown findings. When a later scan doesn't find an earlier finding in the code
it scanned, the finding is not observed. It counts as resolved only after it is
explicitly closed as already fixed. Excluded paths and uncertain matches remain
unknown.

<a name="section-476"></a>

#### How does false-positive feedback work

Inspect the saved scan to find the occurrence ID:

```bash
npx @openai/codex-security scans show SCAN_ID
```

Record why that finding doesn't apply:

```bash
npx @openai/codex-security findings false-positive FINDING_OCCURRENCE_ID \
  --reason "The framework escapes this input before it reaches the query"
```

Future scans of the same repository receive that explanation as context. They
still independently check the current source, controls, and reachability. A
dismissal doesn't suppress a rule, path, or vulnerability class.

For command details, see the [findings
reference](https://learn.chatgpt.com/docs/security/cli/reference#codex-security-findings).

<a name="section-477"></a>

#### Why can repeat scans return different findings

AI-assisted scans can vary, even with the same scan configuration. Start by
rerunning your baseline scan:

```bash
npx @openai/codex-security scans rerun BASELINE_SCAN_ID
```

The rerun keeps the original scan configuration and requires the same plugin
version. If the installed plugin has changed, the command stops.

Compare the baseline with the new scan:

```bash
npx @openai/codex-security scans compare BASELINE_SCAN_ID REPEAT_SCAN_ID
```

Provide shared architecture and security guidance when missing context may
contribute to the variation. Matching can identify the same underlying finding
across runs, but it doesn't make scans deterministic. Directly recheck any
important finding that disappears.

<a name="section-478"></a>

#### How can a team confirm that a fix worked

Recheck the original finding against the changed checkout. From that checkout,
pass its report and the issue you want to validate:

```bash
npx @openai/codex-security validate /path/to/original/findings.json \
  "Recheck the SQL injection in src/orders.ts:42 against the current code"
```

Review the evidence that the vulnerable path is closed and legitimate behavior
still works. Run the original reproducer or regression test when available.
If the check can't run, note the remaining uncertainty in the result.

A [scan comparison](security/cli/reference.md#match-and-compare-findings)
can show how findings changed, but a missing finding alone doesn't verify a fix.

<a name="section-479"></a>

#### What does incomplete coverage mean

A scan can exit with code `0` without reviewing every file. Check
`scan.scope.limitations` in `scan-manifest.json` for recorded coverage gaps.
If you're checking an earlier finding, make sure the new scan covers its
original path.

<a name="section-480"></a>

#### Automation and cost

<a name="section-481"></a>

#### How do deep-scan time limits work

Set a worker deadline when starting a deep scan:

```bash
npx @openai/codex-security scan . --mode deep --max-time 90
```

The default and maximum are 5,760 minutes (96 hours). You can use fractional
minutes. At the deadline, discovery stops and the report combines results from
completed reviews. Check the report for reviewed areas and deferred work.

To reuse a time limit, set `scan.max_time_minutes` in your
[project configuration](security/cli/reference.md#configure-deep-scans).
Bulk campaigns apply it to each scan attempt.

<a name="section-482"></a>

#### How do scan cost limits work

Set an estimated cost limit in USD before starting the scan:

```bash
npx @openai/codex-security scan . --max-cost 5
```

The limit is an estimate, not a hard spending cap. Requests already in
progress can finish above it. If a deep scan reaches the limit after Codex
Security aggregates completed worker results, the CLI can save a completed
report with a budget warning. It returns `0`, or `1` if findings meet the
configured severity threshold. If it can't produce a valid completed result,
it returns `2` and preserves any available output.

To run scans in CI, see the [CI/CD overview](security/cli/ci.md).
For a check before each commit, use
[`install-hook`](security/cli/reference.md#section-23).

<a name="section-483"></a>

### Codex Security CLI quickstart

Source: [Codex Security CLI quickstart](security/cli.md)

Run a standard scan of a local repository with the standalone Codex Security
CLI and save a report.
For scans inside a Codex conversation, use the [Codex Security
plugin](https://learn.chatgpt.com/docs/security/plugin).

<a name="section-484"></a>

#### Check the prerequisites

Use Node.js 24 or 26, or Node.js 22 starting with 22.13.0.
You also need Python 3.10 or later.
If you use Python 3.10, install `tomli`. Some cybersecurity requests and
protected findings require [Trusted Access for Cyber](https://chatgpt.com/cyber).

The CLI runs with your operating-system permissions and doesn't pause for
approval.
Scan processes can inherit your environment, so remove unrelated credentials
before starting. See [Local scan
permissions](https://learn.chatgpt.com/docs/security/cli/reference#local-scan-permissions).

<a name="section-485"></a>

#### Set up and verify the CLI

Install the public package globally, then check its version:

```bash
npm install -g @openai/codex-security
codex-security --version
```

The package provides the `codex-security` command and its `cs` alias. Add
npm's global executable directory to your `PATH` if needed.

To run without a global installation, use `npx`:

```bash
npx @openai/codex-security --version
```

The examples below use `npx @openai/codex-security`. After a global
installation, you can use `codex-security` instead.

The command prints the installed package version. Use `info --json` to check
the bundled plugin version, or `--help` to list commands.

<a name="section-486"></a>

#### Sign in

Sign in with your ChatGPT account:

```bash
npx @openai/codex-security login
```

On a machine without a browser, add `--device-auth` if your workspace allows
it, and follow the displayed sign-in instructions. If device authentication
is disabled, use the [SSH login instructions](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#remote-login-with-ssh-forwarding).
Use `--auth chatgpt` in the scan commands below to select
that sign-in even when your environment also contains an API key.

For API keys and other providers, see [Select scan
authentication](https://learn.chatgpt.com/docs/security/cli/reference#select-scan-authentication).
For Amazon Bedrock, use [AWS credentials and model
access](https://learn.chatgpt.com/docs/security/cli/reference#use-amazon-bedrock) instead of a ChatGPT
sign-in or OpenAI API key.

<a name="section-487"></a>

#### Prepare a scan

Choose your repository and a new results directory outside its Git worktree:

```bash
REPOSITORY=/path/to/repository
SCAN_DIR=/path/outside/repository/codex-security-results
```

Results can include source excerpts and vulnerability details. Choose a private
location. If you omit `--output-dir`, the CLI uses its persistent state directory.

Check the target and output location:

```bash
npx @openai/codex-security scan "$REPOSITORY" \
  --auth chatgpt --output-dir "$SCAN_DIR" --dry-run
```

A successful dry run confirms the local inputs. It doesn't start a scan, load
credentials, or check the plugin's Python interpreter, so it doesn't establish
that authentication and runtime setup will succeed.

<a name="section-488"></a>

#### Run your first scan

Remove `--dry-run` to start the scan:

```bash
npx @openai/codex-security scan "$REPOSITORY" \
  --auth chatgpt --output-dir "$SCAN_DIR"
```

If you have Daybreak Blue access in your ChatGPT workspace, add
`--model gpt-5.6-sol --cyber-access-program daybreak_blue` to the scan command.

An interactive terminal shows a live dashboard. Non-interactive terminals show progress
lines. Add `--headless` to use progress lines in an interactive terminal too.
The dashboard and saved logs can contain source code or credentials. Review
them before sharing.

When the scan finishes, stderr includes the report path, finding count, and
elapsed time. For example:

```text
  REPORT    /path/outside/repository/codex-security-results/report.md

  FINDINGS  2 (2 confirmed this scan; 0 previously found; 1 high, 1 medium)
  SCOPE     repository: .
  ELAPSED   42s
  RESULTS   /path/outside/repository/codex-security-results
```

By default, the severity of a finding doesn't cause a scan to fail. For
machine-readable stdout, add `--json`. To make findings fail a CI check, set a
[severity policy](security/cli/ci.md#choose-a-severity-policy).

<a name="section-489"></a>

#### Review the results

Open `report.md` from the results directory. Confirm the target and revision,
then review the findings. For the recorded status and scope, look at
`scan.status` and `scan.scope` in `scan-manifest.json`.

A completed scan exits with `0` unless findings meet a configured severity
threshold, which returns `1`. Exit `0` doesn't establish that every file was
reviewed. Input, execution, result-integrity, or required-output failures return `2`. The
[CLI reference](security/cli/reference.md#exit-codes-and-signals) explains
the exit codes.

For each finding, check the affected code, attacker prerequisites, validation
evidence, and remaining uncertainty. A source-based finding doesn't necessarily
include a successful runtime reproduction. Select a finding for remediation
only after its evidence supports the claimed issue.

Keep the scan directory together when sharing or archiving it. It contains
`scan-manifest.json` and `findings.json` alongside the report
and supporting artifacts. See [Scan
artifacts](https://learn.chatgpt.com/docs/security/cli/reference#scan-artifacts) for the full layout.

<a name="section-490"></a>

#### Export the saved threat model

Standard, Deep, and Diff scans save their threat model with the results.
Export it as Markdown without signing in or making another model call:

```bash
npx @openai/codex-security export "$SCAN_DIR" \
  --artifact threat-model --output "$SCAN_DIR/exports/threatmodel.md"
```

If no threat model was saved, `export` returns an error. See the [export
reference](https://learn.chatgpt.com/docs/security/cli/reference#codex-security-export) to select saved
scans and other output formats.

<a name="section-491"></a>

#### Revisit a saved scan

List scans for the repository:

```bash
npx @openai/codex-security scans list "$REPOSITORY"
```

Copy a scan ID from the results:

```bash
npx @openai/codex-security scans show SCAN_ID
```

After a complete interactive scan with findings, the CLI also offers a finding
browser. Review the evidence there before choosing a fix. For saved findings,
use the [validate and patch
commands](https://learn.chatgpt.com/docs/security/cli/reference#codex-security-validate-and-codex-security-patch).

<a name="section-492"></a>

#### Choose the next scan

| Goal                                             | Guide                                                                                    |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| Scan selected paths or a diff                    | [Select the scan target](security/cli/reference.md#select-the-scan-target)           |
| Scan components of one repository in parallel    | [Component scans](security/cli/reference.md#section-25)          |
| Use a test script to validate candidate findings | [Custom validation](security/cli/reference.md#validate-findings-in-your-environment) |
| Use deep scans or limit their runtime            | [Configure deep scans](security/cli/reference.md#configure-deep-scans)               |
| Supply architecture or security policies         | [Add security context](security/cli/reference.md#add-security-context)               |
| Change the model or reasoning effort             | [Configure the runtime](security/cli/reference.md#configure-the-runtime)             |
| Set an estimated cost limit                      | [Output and policy options](security/cli/reference.md#set-output-and-policy-options) |
| Scan multiple repositories                       | [Bulk scans](security/cli/bulk-scans.md)                                             |
| Scan GitHub pull requests or run scheduled scans | [GitHub Actions guide](security/cli/ci/github.md)                                    |
| Choose another CI provider                       | [CI/CD overview](security/cli/ci.md)                                                 |

For authentication problems, repeat-scan differences, or false-positive
feedback, see the [CLI FAQ](security/cli/faq.md).

<a name="section-493"></a>

### Codex Security CLI reference

Source: [Codex Security CLI reference](security/cli/reference.md)

Look up `codex-security` commands, flags, output formats, and exit behavior.
For a first scan, follow the
[CLI quickstart](security/cli.md).

Scans use your local permissions and don't pause for approval. Some
cybersecurity requests and protected findings require
[Trusted Access for Cyber](https://chatgpt.com/cyber)
. See [Local scan permissions](codex-manual--part-2.md#section-551).

Run the CLI with `npx @openai/codex-security`. The installed package also
provides the `cs` alias.

<a name="section-494"></a>

#### Command overview

```text
usage: codex-security [--version] <command> [options]
```

The CLI provides these commands:

| Command                            | Purpose                                                             |
| ---------------------------------- | ------------------------------------------------------------------- |
| `codex-security scan`              | Run a Codex Security scan.                                          |
| `codex-security scan import`       | [Save CSV or JSON findings as a scan](codex-manual--part-2.md#section-513). |
| `codex-security import continuum`  | [Collect AWS Continuum findings](codex-manual--part-2.md#section-514). |
| `codex-security import github`     | [Read GitHub code scanning alerts](codex-manual--part-2.md#section-515).  |
| `codex-security policy`            | Draft or update a repository security policy.                       |
| `codex-security init`              | Create a YAML or JSON project configuration.                        |
| `codex-security install-hook`      | Install a Git pre-commit security scan.                             |
| `codex-security bulk-scan`         | Discover repositories and run resumable bulk scans.                 |
| `codex-security scan-components`   | Run separate scans for project components.                          |
| `codex-security scans`             | List, inspect, compare, and retrieve saved scan logs.               |
| `codex-security findings`          | Review and update saved security findings.                          |
| `codex-security export`            | Export findings or a retained threat model.                         |
| `codex-security publish`           | Check or publish a saved scan, or import external findings.         |
| `codex-security classify-severity` | Apply a severity rubric to saved findings.                          |
| `codex-security suggest-owners`    | Suggest finding owners using CODEOWNERS and Git history.            |
| `codex-security dedupe`            | Deduplicate saved findings.                                         |
| `codex-security validate`          | Check one or more candidate security findings.                      |
| `codex-security patch`             | Patch one or more security issues.                                  |
| `codex-security verify-fix`        | Check whether reported issues are fixed.                            |
| `codex-security feedback`          | Send feedback to OpenAI and return a feedback ID.                   |
| `codex-security login`             | Sign in, store credentials, or check sign-in status.                |
| `codex-security logout`            | Remove the stored sign-in.                                          |
| `codex-security info`              | Show read-only SDK and bundled-plugin metadata.                     |

The CLI also provides these integration commands:

| Command                      | Purpose                               |
| ---------------------------- | ------------------------------------- |
| `codex-security completions` | Generate shell completion scripts.    |
| `codex-security mcp`         | Register the CLI as an MCP server.    |
| `codex-security skills`      | Sync Codex Security skills to agents. |

List all available commands:

```bash
npx @openai/codex-security --help
```

Add `--help` to a command to inspect its arguments and options:

```bash
npx @openai/codex-security scan --help
```

`codex-security --version` prints the installed version and exits.
`codex-security info --json` reports the SDK and bundled-plugin versions.
Neither command requires Python.
Use `codex-security --update` to update the installed CLI.

<a name="section-495"></a>

#### Discover commands and connect agents

Print the agent-readable command manifest:

```bash
npx @openai/codex-security --llms
```

Inspect the scan argument schema as JSON:

```bash
npx @openai/codex-security scan --schema --format json
```

Generate shell completions for Bash:

```bash
npx @openai/codex-security completions bash
```

Replace `bash` with `zsh` or `fish` for those shells.

Scan results support `--format toon|json|yaml|jsonl` and `--full-output`.
`--export-format` instead selects the format of an artifact exported from a
completed scan. Global command help also lists `md`, but scan results don't
support Markdown output.

Register the CLI as an MCP server:

```bash
npx @openai/codex-security mcp add
```

Sync Codex Security skills to your agents:

```bash
npx @openai/codex-security skills add
```

The CLI exposes only the read-only `info` metadata command through its MCP
server. Scans, exports, publication, authentication, validation, and patching
remain CLI-only.

<a name="section-496"></a>

#### `codex-security scan`

Run a scan against a repository, selected paths, committed changes, or the
working tree.

```text
usage: codex-security scan [-h] [--auth {auto,chatgpt,api-key}]
                           [--config FILE]
                           [--cyber-access-program PROGRAM]
                           [--provider {openai,openrouter,fireworks,amazon-bedrock}]
                           [--path PATH | --diff BASE | --working-tree]
                           [--exclude-path PATH]
                           [--head HEAD] [--base BASE]
                           [--knowledge-base PATH] [--scan-prompt-file FILE]
                           [--validation-prompt-file FILE] [--rubric FILE]
                           [--post-scan-prompt-file FILE]
                           [--mode {standard,deep}] [--workers N]
                           [--subagents N] [--stop-after-no-new N]
                           [--max-discovery-runs N] [--max-time MINUTES]
                           [--model MODEL]
                           [--effort EFFORT]
                           [--output-dir DIR]
                           [--archive-existing]
                           [--plugin-path PATH] [--python PATH]
                           [--codex KEY=VALUE] [--fail-on-severity LEVEL]
                           [--validate] [--patch] [--patch-severity {critical,high,medium,low}]
                           [--create-pr]
                           [--max-cost USD] [--show-cost] [--dry-run] [--mock]
                           [--workflow-id ID] [--safety-identifier ID]
                           [--headless] [--verbose]
                           [--json] [--format {toon,json,yaml,jsonl}]
                           [--full-output] [repository]
```

`repository` defaults to the current directory.

<a name="section-497"></a>

#### Load project configuration

Create a starter configuration and select it explicitly:

```bash
npx @openai/codex-security init codex-security.yaml
npx @openai/codex-security scan . --config codex-security.yaml
```

`init` doesn't overwrite an existing file. Use `-c FILE` as a shorter form of
`--config FILE`, or set `CODEX_SECURITY_PROJECT_CONFIG`. An explicit flag takes
precedence over the environment variable. The CLI doesn't discover a project
file automatically.

Select only configuration you control. It has the same authority as CLI
options: native Codex settings can start MCP server processes and choose model
service destinations. Don't select a file controlled by an untrusted repository
or pull request. In CI, keep scanner configuration outside the checkout being
assessed. See the [project configuration guide](https://github.com/openai/codex-security/blob/main/docs/project-configuration.md) for settings and precedence.

<a name="section-498"></a>

#### Select scan authentication

Use `--auth auto`, the default, to select credentials automatically. When both
a ChatGPT sign-in and `OPENAI_API_KEY` or `CODEX_API_KEY` are available,
interactive scans with text output ask which credential to use. CI, JSON and
JSONL scans, and other scans without an interactive terminal use the
environment API key. Dry runs don't prompt or load credentials.

To use your stored credentials, pass `--auth chatgpt`:

```bash
npx @openai/codex-security scan . --auth chatgpt
```

To use an environment API key, pass `--auth api-key`:

```bash
npx @openai/codex-security scan . --auth api-key
```

To scan with Daybreak Blue, use a key from a project with Blue enabled and add
`--model gpt-5.6-sol --cyber-access-program daybreak_blue` to the command.
For other models, see the [model and access program table](https://developers.openai.com/api/docs/guides/daybreak#choose-the-model-and-access-program).

To make stored credentials the automatic default, run
`unset OPENAI_API_KEY CODEX_API_KEY`.

<a name="section-499"></a>

#### Attribute scans to end users

When scanning on behalf of users, `--safety-identifier ID` accepts a stable,
hashed identifier with API-key authentication. Use 1–64 characters without NUL
or personal data such as email addresses.

To forward the identifier, use `CODEX_CLI_PATH` to select a Codex build that
supports this option and a plugin that passes it to workers. The bundled Codex
runtime doesn't support it.

<a name="section-500"></a>

#### Use OpenRouter or Fireworks

Select OpenRouter with its API key and an explicit model:

```bash
export OPENROUTER_API_KEY="your-openrouter-api-key"
npx @openai/codex-security scan . \
  --provider openrouter \
  --model anthropic/claude-sonnet-4.5
```

Select Fireworks with its API key and an explicit model:

```bash
export FIREWORKS_API_KEY="your-fireworks-api-key"
npx @openai/codex-security scan . \
  --provider fireworks \
  --model accounts/fireworks/models/qwen3-235b-a22b
```

Both providers also support `bulk-scan`.

<a name="section-501"></a>

#### Use Amazon Bedrock

Use `--provider amazon-bedrock` and a Bedrock model ID with `scan` or
`bulk-scan`. Bedrock scans use AWS credentials
without `--auth`, an OpenAI login, or an OpenAI API key.

<a name="section-502"></a>

#### Daybreak Blue and Daybreak Red

Request Daybreak access through your OpenAI account team or the [enterprise access application](https://openai.com/form/enterprise-trusted-access-for-cyber/). [Daybreak Red approval](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access-for-cyber-overview) includes GPT-5.6 Cyber.
After OpenAI approves your request, ask your AWS account team to provision
the model in the account you use for scans.

| Access        | Bedrock model ID                   | AWS region  |
| ------------- | ---------------------------------- | ----------- |
| Daybreak Blue | `openai.gpt-daybreak-blue-5.6-sol` | `us-east-2` |
| Daybreak Red  | `openai.gpt-5.6-cyber`             | `us-east-2` |

For availability, check the AWS model cards for [Daybreak Blue](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/model-card-openai-gpt-daybreak-blue-56-sol.html) and [Daybreak Red](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/model-card-openai-gpt-56-cyber.html).

Choose an AWS profile with access to the model. For Daybreak Blue, run:

```bash
export AWS_PROFILE="<aws-profile-name>"
export AWS_REGION="us-east-2"
npx @openai/codex-security scan . \
  --provider amazon-bedrock \
  --model openai.gpt-daybreak-blue-5.6-sol --effort high
```

For Daybreak Red, run:

```bash
export AWS_PROFILE="<aws-profile-name>"
export AWS_REGION="us-east-2"
npx @openai/codex-security scan . \
  --provider amazon-bedrock \
  --model openai.gpt-5.6-cyber --effort high
```

You can also authenticate with `AWS_BEARER_TOKEN_BEDROCK` or the standard
AWS credential chain. Temporary access keys require `AWS_SESSION_TOKEN`.
Set credentials and `AWS_REGION` in the same shell or CI job as the scan.

<a name="section-503"></a>

#### Local results and access checks

Saved local reports, `scans show`, and `export` work without cloud credentials.

`info` and `scan --dry-run` don't test AWS credentials or model access. Run a
scan to check access. For AWS authentication or access-denied errors, check
your credentials, region, and model permissions.

<a name="section-504"></a>

#### Bedrock cost estimates

The CLI supports cost estimates and `--max-cost` for the Daybreak Blue and
Daybreak Red model IDs above. Estimates use AWS Standard
prices, including the AWS fee. The cost limit uses
`estimatedUsd`, the short-context baseline. Requests already in progress can
put this estimate above the limit. Long-context pricing can raise the reported
`estimatedUsdRange` above it. This limit is not a billing cap.

<a name="section-505"></a>

#### Select the scan target

Choose one target type for each scan.

| Argument                 | Description                                                                     |
| ------------------------ | ------------------------------------------------------------------------------- |
| `--path PATH`            | Scan a path relative to the repository. Repeat the flag for more paths.         |
| `--exclude-path PATH`    | Exclude a literal repository-relative file or directory. Repeat for more paths. |
| `--diff BASE`            | Scan committed changes from `BASE` to `--head`. The head defaults to `HEAD`.    |
| `--head HEAD`            | Set the head revision for `--diff`.                                             |
| `--working-tree`         | Scan staged and unstaged changes against `--base`. The base defaults to `HEAD`. |
| `--base BASE`            | Set the base revision for `--working-tree`.                                     |
| `--mode {standard,deep}` | Select the scan mode. The default is `standard`.                                |

`--path`, `--diff`, and `--working-tree` are mutually exclusive. `--head`
requires `--diff`, and `--base` requires `--working-tree`. Deep mode supports
repository and path targets.

To exclude a directory and everything under it from review, pass
`--exclude-path examples/`. To save that exclusion in your project config,
add `exclude_paths: [examples/]` under `scan`. CLI exclusions replace the
configured list.

Exclusions apply to Standard, Deep, and diff scans and take precedence over
`--path`. The scanner can still read excluded files for context. Exclusions
filter out a finding only when all its locations fall under excluded paths.

Diff and working-tree scans require the repository argument to be the Git
worktree root. The selected refs must exist in that checkout.

Scan the entire repository:

```bash
npx @openai/codex-security scan .
```

Scan selected paths:

```bash
npx @openai/codex-security scan . --path src --path tests
```

Scan committed changes:

```bash
npx @openai/codex-security scan . --diff origin/main --head HEAD
```

Scan staged and unstaged changes:

```bash
npx @openai/codex-security scan . --working-tree --base HEAD
```

Run a deeper review of the repository:

```bash
npx @openai/codex-security scan . --mode deep
```

<a name="section-506"></a>

#### Configure deep scans

Use these options with `--mode deep` to control discovery:

| Argument                 | Description                                                                                           |
| ------------------------ | ----------------------------------------------------------------------------------------------------- |
| `--workers N`            | Maximum standard reviews running at once. Defaults to `4`.                                            |
| `--subagents N`          | Subagents available to each worker. Defaults to `3`. Use `0` to disable them.                         |
| `--stop-after-no-new N`  | Stop after `N` consecutive completed worker scans find no new issues. Defaults to `4`.                |
| `--max-discovery-runs N` | Maximum reviews started, including failed attempts. Defaults to `40`.                                 |
| `--max-time MINUTES`     | Discovery time limit. Accepts positive fractional minutes. The default and maximum are 5,760 minutes. |

For example, use two workers, allow up to ten runs, and stop discovery after 90 minutes:

```bash
npx @openai/codex-security scan . \
  --mode deep \
  --workers 2 \
  --subagents 0 \
  --stop-after-no-new 3 \
  --max-discovery-runs 10 \
  --max-time 90
```

To reuse these limits, save them in a
[project configuration file](codex-manual--part-2.md#section-497):

```yaml
scan:
  mode: deep
  max_time_minutes: 90
  deep:
    workers: 2
    subagents_per_worker: 0
    stop_after_no_new: 3
    max_discovery_runs: 10
```

Command-line options override the project configuration. Use
`scan.deep.stop_after_consecutive_errors` to change how many consecutive worker
errors stop discovery. The default is `3`. For `bulk-scan`, `--workers`
controls concurrent repository scans.

<a name="section-507"></a>

#### Add security context

Use `--knowledge-base PATH` to provide architecture documents, threat models,
or security policies. Repeat the option for more files or directories:

```bash
npx @openai/codex-security scan . \
  --knowledge-base /path/to/architecture.md \
  --knowledge-base /path/to/security-policies
```

Supported documents include UTF-8 text files (including JSON and SARIF), PDF,
and DOCX files. The CLI searches directories recursively, rejects linked input
paths, and skips linked directory entries. It saves extracted documents in the
private `.scan-knowledge.json` continuation file beside the scan artifacts to
support resuming the scan. Preserve this file with the scan directory.
Canonical reports don't include the document text.

<a name="section-508"></a>

#### Add scan instructions

To add scan instructions, provide a text or Markdown file with
`--scan-prompt-file`. Use `--post-scan-prompt-file` to run follow-up
instructions in the same authenticated session after scans that succeed or
return errors:

```bash
npx @openai/codex-security scan . \
  --scan-prompt-file security-focus.md \
  --post-scan-prompt-file follow-up.md
```

For example, use the scan prompt to focus on authorization boundaries and ask
the follow-up to write a new `post-scan-summary.md` in the scan directory.
If the follow-up fails, the CLI reports a warning and keeps the completed scan.
The follow-up doesn't run after cancellation or when the scan reaches its cost
limit. When it runs, the follow-up is outside scan cost tracking and `--max-cost`.

<a name="section-509"></a>

#### Validate findings in your environment

Use `--validation-prompt-file FILE` to replace the final validation step with
your own test procedure. Codex reviews the source first and skips validation if
it finds no candidates. Keep the prompt and test script in a directory you
control outside the checkout:

```bash
npx @openai/codex-security scan . \
  --validation-prompt-file /path/to/security-tests/validation.md
```

For example, if your local test server is running, put these instructions in
`validation.md`:

```text
Run /path/to/security-tests/validate.sh against http://localhost:3000.
Report which findings reproduce and include the relevant test output.
```

Use this flag with standard repository, path, diff, or working-tree scans. For
standard component scans, set `scan.validation_file` in the
[project configuration](codex-manual--part-2.md#section-497). Deep scans reject custom validation.

Add `--validate` to a new scan command for a separate source-only assessment
of each reported finding. If the scan reports findings, the CLI writes the
assessments to a report in the scan directory. They don't change the findings
or severity-policy decision. You can't combine `--validate` with `--dry-run`,
`--mock`, or a scan cost limit set on the command line or in the project
configuration.

<a name="section-510"></a>

#### Choose how to grade severity

Standard and deep scans use the bundled severity rubric by default. Pass
`--rubric FILE` to use your own Markdown policy.

<a name="section-511"></a>

#### Set output and policy options

Use these options to keep artifacts, preserve earlier results, or create a
machine-readable result.

| Argument                   | Description                                                                                                                  |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `--output-dir DIR`         | Write scan artifacts to a private directory outside the enclosing Git worktree. Defaults to persistent Codex Security state. |
| `--archive-existing`       | Move existing results to a sibling directory and report the archive path. Requires `--output-dir`.                           |
| `--fail-on-severity LEVEL` | Return exit `1` when a completed scan reports a finding at or above `critical`, `high`, `medium`, or `low`.                  |
| `--patch`                  | Fix and verify selected findings after a complete scan.                                                                      |
| `--patch-severity LEVEL`   | Patch findings at or above `critical`, `high`, `medium`, or `low`. Defaults to `low`.                                        |
| `--create-pr`              | Commit verified patch files and open a draft GitHub pull request or GitLab merge request. Requires `--patch`.                |
| `--max-cost USD`           | Stop a scan when its estimated model cost exceeds the specified USD amount.                                                  |
| `--show-cost`              | Show estimated cost in progress and completion output.                                                                       |
| `--mock`                   | Save synthetic Standard scan findings without calling a model.                                                               |
| `--workflow-id ID`         | Reuse completed work in the named local findings workflow.                                                                   |
| `--dry-run`                | Check the repository, target, knowledge base, output directory, and Codex configuration without starting a scan.             |
| `--headless`               | Show plain-text progress instead of the interactive scan dashboard.                                                          |
| `--verbose`                | Print additional lifecycle, authentication, progress, and cost diagnostics to stderr.                                        |
| `--json`                   | Print the manifest, findings, review exclusions, paths, and turn metadata as one JSON document.                              |
| `--format FORMAT`          | Print the complete scan result as `toon`, `json`, `yaml`, or `jsonl`.                                                        |
| `--full-output`            | Print the complete result using the default structured output format.                                                        |

Mock mode supports Standard repository, path, and diff scans. You can't combine
it with `--dry-run`, `--patch`, Deep mode, custom validation, or post-scan prompts.
Scan prompts and knowledge bases don't change its synthetic findings. Use a
separate `CODEX_SECURITY_STATE_DIR` to keep mock results out of your scan history.

The cost limit uses `estimatedUsd`, the short-context baseline. Requests already
in progress can put this estimate above the limit. Long-context pricing can
raise `estimatedUsdRange` above it. This limit is not a billing cap.

If a deep scan reaches the limit after discovery, the CLI can seal a
completed result with a budget warning. Check `scan.scope.limitations` in
the manifest to see whether the scan deferred validation. A completed scan
returns `0`, or `1` if findings meet the configured severity threshold. If
the CLI can't finalize the result, it returns `2` and keeps any available output.

When you omit `--output-dir`, results persist under
`$CODEX_HOME/state/plugins/codex-security/scans/`. `CODEX_HOME`
defaults to `~/.codex`. Set `CODEX_SECURITY_STATE_DIR` to keep results under
`$CODEX_SECURITY_STATE_DIR/scans/` instead. These directories can
contain source excerpts and vulnerability details, so manage their permissions
and retention accordingly.

The workbench keeps scan history in
`$CODEX_HOME/state/plugins/codex-security/workbench.sqlite3`. Setting
`CODEX_SECURITY_STATE_DIR` also moves the workbench database.

The output directory must be outside the scanned directory and any enclosing
Git worktree. Use `--archive-existing` to preserve earlier results before reusing
an output directory:

```bash
npx @openai/codex-security scan . \
  --output-dir /path/outside/repository/results \
  --archive-existing
```

Scans are report-only by default. Add `--fail-on-severity` to evaluate a
severity policy in CI:

```bash
npx @openai/codex-security scan . \
  --diff origin/main \
  --output-dir /path/outside/repository/results \
  --json \
  --fail-on-severity high \
  > /path/outside/repository/codex-security.json
```

A dry run checks local inputs, including knowledge-base documents, without
loading credentials, starting Codex, or probing the plugin's Python
interpreter:

```bash
npx @openai/codex-security scan . \
  --output-dir /path/outside/repository/results \
  --dry-run
```

<a name="section-512"></a>

#### Configure the runtime

Use runtime options to select a model, interpreter, plugin, or Codex
configuration value.

| Argument                                                  | Description                                                                                                     |
| --------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| `--auth {auto,chatgpt,api-key}`                           | Select the scan credentials. The default is `auto`.                                                             |
| `--provider {openai,openrouter,fireworks,amazon-bedrock}` | Select the inference provider. The default is `openai`.                                                         |
| `--cyber-access-program PROGRAM`                          | For OpenAI scans, use `standard`, `daybreak_blue`, or `daybreak_red`.                                           |
| `--model MODEL`                                           | Select the model. The default is `gpt-5.6-sol`. Required for OpenRouter, Fireworks, and Amazon Bedrock.         |
| `--effort EFFORT`                                         | Select the model's reasoning effort. The default is `xhigh`; supported values depend on the model and provider. |
| `--plugin-path PATH`                                      | Use a Codex Security plugin directory or ZIP to override the bundled plugin.                                    |
| `--python PATH`                                           | Select the Python interpreter for the plugin runtime.                                                           |
| `--codex KEY=VALUE`                                       | Override an isolated Codex configuration value. Values use TOML syntax. Repeat the flag for more values.        |

Codex Security accepts model IDs and reasoning-effort values as strings.
Supported combinations depend on the model, provider, Codex version, and your
credentials.

To reuse a Codex file profile, put its settings in `$CODEX_HOME/review.config.toml`
(`~/.codex/review.config.toml` by default). Select it with
`--codex "profile='review'"` or set `codex.profile` to `review` in your project
configuration. Explicit scan settings override file profile values, which
override scanner defaults.
Add `--dry-run --verbose` to your scan command to inspect the resolved model
and effort before starting a scan.

To choose a model and reasoning effort, select a [Codex model](models.md)
available to your account:

```bash
npx @openai/codex-security scan . --model gpt-6.1-sol --effort medium
```

Quote string values passed through `--codex` so the TOML parser receives a
string:

```bash
npx @openai/codex-security scan . --codex 'model="gpt-6.1-sol"'
```

Model and effort values pass through to Codex unchanged. Unsupported
combinations return Codex or provider errors without substituting another
model or effort.

<a name="section-513"></a>

#### `codex-security scan import`

Save existing findings as a completed scan in local history without running
security analysis or making model calls. Import doesn't require model
authentication.

```text
usage: codex-security scan import (--csv FILE | --json FILE)
                                  [--output-dir DIR] [--archive-existing]
                                  [--dry-run] [--format json]
```

Supply exactly one input. CSV uses the Codex Security export columns. JSON
accepts a complete `codex-security.findings` document or an object containing
a `findings` array that matches the findings schema. Arbitrary scanner JSON
and raw GitHub alert arrays aren't accepted as saved findings.

Save this synthetic example as `findings.csv`:

```csv
occurrence_id,finding_id,title,summary,severity,confidence,status,close_reason,note,remediation,path,start_line,end_line
occ_000000000000000000000001,csf_000000000000000000000001,Missing authorization check,The route reads a record without checking ownership,high,high,open,,,Check record ownership before returning data,src/routes.ts,18,18
```

Validate the file, then import it:

```bash
npx @openai/codex-security scan import --csv findings.csv --dry-run --format json
npx @openai/codex-security scan import --csv findings.csv --format json
```

The dry run reports `dryRun: true` and `findingCount: 1` without saving a scan.
The import returns the saved scan ID and result paths. To import JSON instead:

```bash
npx @openai/codex-security scan import --json findings.json --format json
```

For this command, `--json FILE` selects the input file. Use `--format json` for
JSON output.

| Option               | Behavior                                                                        |
| -------------------- | ------------------------------------------------------------------------------- |
| `--csv FILE`         | Read findings in the Codex Security CSV export format.                          |
| `--json FILE`        | Read a findings document or an object with a `findings` array.                  |
| `--dry-run`          | Validate the input without saving a scan.                                       |
| `--output-dir DIR`   | Choose the artifact directory. The default is persistent Codex Security state.  |
| `--archive-existing` | Archive existing results before importing. This option requires `--output-dir`. |

Use a regular input file with no symbolic links or directory junctions in its
path. Each import preserves finding occurrences, including duplicates, and
retains the input under `artifacts/import/`. Original identifiers are stored in
`extensions.import`. Completion means the import finished; it doesn't mean the
source was reviewed. `scans rerun SCAN_ID` imports the retained input again.

To scan a repository named `import`, use `scan ./import`.

<a name="section-514"></a>

#### `codex-security import continuum`

Use AWS CLI v2.38.5 or later and sign in to the account and Region that own
the Continuum environment. Run `codex-security import continuum ENVIRONMENT_ID --format json` with the
short environment ID and save the output outside the checkout.
The command collects code issues, linked findings, and supporting evidence.
It requires one configured Git repository. If the environment also has S3
sources, check which repository supplied the code before importing the report.

**Migrating from `collect_continuum.py`.** To collect one finding and its
matching validation evidence and patches, add `--finding-id FINDING_ID` and
`--source-root /absolute/path/to/checkout` to the command above. Use the short
finding ID. If the environment has more than one Git repository or any S3
sources, also pass the AWS source name with `--repository-name`.
You can still import saved finding exports and patch captures.

For a local preview, pass the report to [`publish findings`](codex-manual--part-2.md#section-534)
with `--provider continuum --to local --dry-run`. Set `--repository` to the
matching checkout and use a stable `--source-key` for that environment and repository.
For a finding capture, also pass the verified Git URL with `--source-repository-url`.
See the [Continuum import guide](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/continuum.md) for AWS permissions and collection commands.

<a name="section-515"></a>

#### `codex-security import github`

Read GitHub code scanning alerts without changing GitHub or checking out code:

```bash
npx @openai/codex-security import github example/repository --format json > /path/outside/repository/alerts.json
npx @openai/codex-security import github example/repository \
  --github-alert 12 --github-alert 18 --format json
```

Replace `example/repository` with your repository. Authenticate with GitHub
CLI credentials that have code-scanning read access. By default, import reads
open alerts from the default branch, including third-party SARIF uploads.

| Option                  | Behavior                                                                          |
| ----------------------- | --------------------------------------------------------------------------------- |
| `--github-alert NUMBER` | Select an exact alert regardless of state; repeat for multiple alerts.            |
| `--github-ref REF`      | Select a Git reference instead of the default branch.                             |
| `--github-state STATE`  | List `open`, `closed`, `dismissed`, `fixed`, or `all` alerts; defaults to `open`. |

Don't combine exact alert numbers with a state other than `open`. The command returns
an array of upstream alerts, not a saved scan. From the corresponding local
repository, run
`codex-security validate /path/outside/repository/alerts.json` to assess them.
Keep the full JSON without output filters or token limits when saving
validation inputs. Use [`scan import`](codex-manual--part-2.md#section-513) for
findings already in the Codex Security schema. To import Dependabot alerts, use
[`publish findings`](codex-manual--part-2.md#section-534).

<a name="section-516"></a>

#### `codex-security install-hook`

Install the CLI outside the repository, inspect the repository's existing
pre-commit hook, and run the installed CLI from outside the checkout:

```bash
git -C /path/to/repository rev-parse --git-path hooks/pre-commit
codex-security install-hook /path/to/repository
```

The check scans staged and unstaged changes before each commit and blocks
commits on high or critical findings or scan errors. Local hooks are optional;
use a required CI check for enforcement. Leave custom, linked, or shared hooks
and hook directories to their owner. The installer doesn't replace an unrelated
pre-commit script. Set a different severity threshold when needed:

```bash
codex-security install-hook /path/to/repository --fail-on-severity medium
```

<a name="section-517"></a>

#### `codex-security policy`

Draft a `SECURITY.md` policy that describes project security boundaries and
what should count as a finding:

```bash
npx @openai/codex-security policy .
npx @openai/codex-security policy . --headless --json
```

The command saves a draft outside the repository and leaves existing files
unchanged. Review the draft, diff, and review notes, then copy only the reviewed
`SECURITY.md` to the displayed policy target. In headless mode, unanswered
questions remain in the review notes. Policy generation is optional; scans
can use an existing policy or run without one. See the [policy guide](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#generate-a-security-policy) for path scopes and options.

<a name="section-518"></a>

#### `codex-security scan-components`

Use `scan-components` to scan services or packages in one repository separately.
Each run, including a plan-only run, needs a new or empty output directory
outside the enclosing Git worktree. Set it with `--output-dir` or with
`output.directory` in the project configuration.

For example, scan two services in parallel:

```bash
npx @openai/codex-security scan-components . \
  --component apps/api --component apps/web \
  --output-dir /path/outside/repository/manual-components
```

Unlike `scan --path`, this command produces a scan per component, then combines
and matches the findings. By default, four component scans can run at once.
Set `--workers N` to change that limit. `--max-cost USD` limits each component
scan. It excludes automatic planning and cross-component matching.

To have Codex propose a split, save a plan for review before scanning:

```bash
npx @openai/codex-security scan-components . --auto --plan-only \
  --output-dir /path/outside/repository/component-plan
```

Review the component names and paths in `components.json`, then run the saved
plan in a new output directory:

```bash
npx @openai/codex-security scan-components . \
  --components-file /path/outside/repository/component-plan/components.json \
  --output-dir /path/outside/repository/components
```

Open `report.md` in the output directory to review the combined findings. If
a component fails, use the saved retry plan to rerun only the failed components:

```bash
npx @openai/codex-security scan-components . \
  --components-file /path/outside/repository/components/retry-components.json \
  --output-dir /path/outside/repository/retry-results
```

The retry report covers only the retried components. Keep the original report
to review findings from components that completed on the first run.

Failed scans or matching failures return `2`. Severity-policy violations return `1`. See the [component scan guide](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#scan-project-components) for plan syntax and retries.

<a name="section-519"></a>

#### `codex-security bulk-scan`

Discover and scan GitHub repositories, or run a resumable scan from a
repository CSV.

For GitHub discovery, CSV inventories, campaign results, and containerized
scans, see [Run bulk security
scans](https://learn.chatgpt.com/docs/security/cli/bulk-scans).

```text
usage: codex-security bulk-scan [input] [--output-dir DIR]
                                [--workers N] [--mode {standard,deep}]
                                [--provider {openai,openrouter,fireworks,amazon-bedrock}]
                                [--model MODEL]
                                [--effort EFFORT]
                                [--knowledge-base PATH]
                                [--scan-prompt-file FILE]
                                [--post-scan-prompt-file FILE]
                                [--max-attempts N] [--plugin-path PATH]
                                [--python PATH] [--codex KEY=VALUE]
```

Run `npx @openai/codex-security bulk-scan` without arguments to select
repositories interactively. This flow requires a GitHub CLI sign-in.

For interactive discovery, select a [Codex model](models.md) available
to your account:

```bash
npx @openai/codex-security bulk-scan --model gpt-6.1-sol --effort medium
```

For a prepared repository list, provide a CSV and `--output-dir`:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

The CSV requires `id`, `repository`, and `revision` columns. Revisions must be
full commit hashes. Optional `scope`, `mode`, and `prompt` columns configure
individual repositories:

```csv
id,repository,revision,scope,mode,prompt
service,https://github.com/example/service.git,0123456789abcdef0123456789abcdef01234567,src,standard,Review authorization boundaries.
```

Use `--knowledge-base PATH` to share security documents across every
repository. Use `--scan-prompt-file FILE` to add shared scan instructions; the
CSV `prompt` column adds repository-specific instructions after that shared
prompt. `--post-scan-prompt-file FILE` runs follow-up instructions after each
scan, including scans that return errors. It doesn't run after
cancellation or when a scan reaches its cost limit.

`--workers` limits simultaneous repository scans and defaults to `4`. `--mode`
defaults to `standard`. `--max-attempts` limits attempts per unfinished CSV
row on each run and defaults to `1`. See [Retry repository errors](security/cli/bulk-scans.md#retry-repository-errors)
for an example across two runs. Exclusions and follow-up
notes don't trigger retries of completed scans. Remaining execution failures
return `2`; completed severity-policy violations return `1`.

Run the same command again to resume from an existing output directory. The CLI
skips completed scans. Use `--recover` to retry failed or interrupted attempts
in a matching campaign.

For containerized campaigns, see [Run bulk scans in
Docker](https://learn.chatgpt.com/docs/security/cli/bulk-scans#run-bulk-scans-in-docker).

<a name="section-520"></a>

#### `codex-security scans`

<a name="section-521"></a>

#### Find saved scans

List saved scans for the current directory:

```bash
npx @openai/codex-security scans
```

List scans for a different repository:

```bash
npx @openai/codex-security scans list /path/to/repository
```

Find scans stored under a specific output directory:

```bash
npx @openai/codex-security scans list --scan-root /path/outside/repository/results
```

<a name="section-522"></a>

#### Inspect or repeat a scan

Show a saved scan's results and configuration:

```bash
npx @openai/codex-security scans show SCAN_ID
```

Add `--show-linked-findings` to include finding links from earlier scans.

Rerun a saved scan:

```bash
npx @openai/codex-security scans rerun SCAN_ID
```

A rerun creates a new scan using saved settings and authentication choice,
the current checkout, and current context files. It doesn't reload project
configuration files or reuse saved credentials. If the original used scan or
custom-validation prompts, supply those files again with `--scan-prompt-file`
and `--validation-prompt-file`.

Reruns require the original scan's recorded plugin version and stop if the
installed version differs.

<a name="section-523"></a>

#### Inspect saved scan logs

Read the complete saved session events for a scan and its workers. These logs
aren't redacted and can contain source code or credentials, so review them
before sharing:

```bash
npx @openai/codex-security scans logs SCAN_ID
```

Add `--json` for structured output.

<a name="section-524"></a>

#### Match and compare findings

Compare two scans to find new, persisting, reopened, not observed, resolved, and
unknown findings:

```bash
npx @openai/codex-security scans compare PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

The comparison automatically matches findings that share the same root cause
and reuses saved matches. To save matches explicitly, use `scans match`:

```bash
npx @openai/codex-security scans match PREVIOUS_SCAN_ID CURRENT_SCAN_ID
```

When Standard and Deep scans ran in linked Git worktrees, Codex can use saved
evidence to match findings across corresponding paths if both scans recorded
the same repository generation, revision, and snapshot digest.

A finding is unknown when its path is excluded or its match is uncertain. If
the later scan doesn't find it in the code it scanned, it is not observed.
Only a finding explicitly closed as already fixed is resolved. Add `--force`
to `match` when you need to recompute an existing match.

To match all completed scans for the current repository, including scans from
other checkouts:

```bash
npx @openai/codex-security scans match --all
```

Scan results can vary even when you rerun the same configuration. Matching and
comparison track changes; they don't make results deterministic or prove that a
vulnerability no longer exists. Use `validate` to recheck a security-critical
finding against the current code.

<a name="section-525"></a>

#### `codex-security findings`

List open findings across the current repository's scans:

```bash
npx @openai/codex-security findings list
```

Pass a repository path to inspect another checkout:

```bash
npx @openai/codex-security findings list /path/to/repository
```

Add `--json` for structured output. The list identifies findings seen in the
latest scan and earlier findings that weren't confirmed in that scan.

Earlier findings remain open until resolved or dismissed. Their absence from
the latest scan doesn't establish that they are fixed.

To record a reviewed finding as a false positive:

```text
usage: codex-security findings false-positive OCCURRENCE_ID
                       --reason REASON
```

Inspect the saved scan to identify the finding occurrence:

```bash
npx @openai/codex-security scans show SCAN_ID
```

Record a specific explanation for the false positive:

```bash
npx @openai/codex-security findings false-positive FINDING_OCCURRENCE_ID \
  --reason "The framework escapes this input before it reaches the query"
```

The reason must not be empty. Codex Security saves the decision for the
repository and provides it as context to future scans. Each scan independently
rechecks the current source, controls, and reachability. A previous decision
doesn't suppress a rule, path, or vulnerability class.

<a name="section-526"></a>

#### `codex-security export`

Export saved findings or a threat model without starting Codex or loading
credentials. You can export findings as CSV, JSON, SARIF, or a ServiceNow AVIT
CSV only from a completed, sealed scan. Threat models use Markdown.

```text
usage: codex-security export [scan_dir | --scan SCAN_ID]
                             [--artifact {findings,threat-model}]
                             [--export-format {csv,json,sarif,md,servicenow-avit}]
                             [--avit-template FILE]
                             [--output FILE|-] [--source-root PATH]
                             [--python PATH]
```

Omit `scan_dir` and `--scan` to use the current repository's latest completed
scan. Otherwise, provide a saved result directory or select a scan by ID or
unique prefix of at least eight characters with `--scan`. You can't combine
these selectors.

| Argument                             | Description                                                                                                              |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `--artifact {findings,threat-model}` | Select the saved artifact. The default is `findings`.                                                                    |
| `--scan SCAN_ID`                     | Select a saved scan by ID, unique prefix of at least eight characters, or `latest`.                                      |
| `--export-format FORMAT`             | Select `csv`, `json`, `sarif`, `md`, or `servicenow-avit`. Findings default to `sarif`; threat models support only `md`. |
| `--avit-template FILE`               | Supply the CSV template that `servicenow-avit` requires. Only this format accepts it.                                    |
| `--output FILE\|-`                   | Write the selected format to a file or stdout. Defaults to a file in the current directory.                              |
| `--source-root PATH`                 | Add source-line fingerprints to SARIF using a repository checkout.                                                       |
| `--python PATH`                      | Select the Python interpreter for the bundled exporter.                                                                  |

`--source-root` works only with SARIF findings exports. JSON preserves
the sealed findings document. CSV contains portable finding columns and does
not include local workbench triage state.

Without `--output`, the CLI writes SARIF to `results.sarif`, JSON to
`findings.json`, CSV to `findings.csv`, ServiceNow AVIT CSV to
`servicenow-avit.csv`, and Markdown to `threatmodel.md` in the current working
directory.
Exports can contain source excerpts and vulnerability details. Pass `--output`
with a private path outside the checkout. When running outside the repository,
also specify a result directory or `--scan`.

<a name="section-527"></a>

#### Export findings

Write SARIF to a file:

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format sarif \
  --source-root /path/to/repository \
  --output /path/outside/repository/exports/results.sarif
```

Write SARIF to stdout:

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format sarif \
  --source-root . \
  --output -
```

Export findings as JSON:

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format json \
  --output /path/outside/repository/exports/findings.json
```

Export findings as CSV:

```bash
npx @openai/codex-security export /path/to/scan \
  --export-format csv \
  --output /path/outside/repository/exports/findings.csv
```

<a name="section-528"></a>

#### Export findings for ServiceNow

ServiceNow requires the **Ethical Hacker** role (`sn_vul.app_pen_tester`).
Open **All** > **Manual AVIT Ingestion** > **Upload File UI** and download the
CSV template. Keep the original headers and exactly one data row.
Use the exact ServiceNow application name. Fill in the purpose, sensitive data
types, compliance programs, technology stack, application team, and URLs to test.
Set **Requested by**, **Assigned to**, and **Assignment group**. Leave the
finding fields blank. Save the template as `app.csv` in a private directory
outside the scanned repository. Reuse it for scans of the same application.

From the scanned repository, export the latest findings with that template.
Keep the output in the private directory as well:

```bash
npx @openai/codex-security export --scan latest \
  --export-format servicenow-avit \
  --avit-template /path/outside/repository/exports/app.csv \
  --output /path/outside/repository/exports/findings-avit.csv
```

The CLI writes one row per finding and fills **Steps to reproduce** from the
recorded attack path when available. Review those steps and fill in any blanks
in the exported CSV. Return to **Upload File UI**, select **Import File**,
upload the CSV, and select **Submit**. Each upload creates a new penetration
test form for the application.
See the [ServiceNow upload instructions](https://www.servicenow.com/docs/r/security-management/application-vulnerability-response/ingest-vulnerabilities-manually-avr.html).

<a name="section-529"></a>

#### Export a saved threat model

Export the latest completed scan's saved threat model to stdout without making
another model call:

```bash
npx @openai/codex-security export --artifact threat-model --output -
```

Or select a scan and save its model to a file:

```bash
npx @openai/codex-security export --scan SCAN_ID \
  --artifact threat-model \
  --output /path/outside/repository/exports/threatmodel.md
```

If you select a scan by ID or directory, you can also export a saved model
from an unfinished or failed scan. If no model was saved, the command returns
an error. Review any provisional or recovered content identified in the
document before reusing it.

When a route appears in a test or in deleted code, Codex Security checks
whether the application still serves it before including it as an entry point.

To provide the exported model as context for another scan, pass its path to
[`--knowledge-base`](codex-manual--part-2.md#section-507).

<a name="section-530"></a>

#### `codex-security publish scan`

Publish selected findings from a completed scan to Linear or a custom findings
service. The following options describe Linear publication:

```text
usage: codex-security publish scan [SCAN_DIR] --to linear
                                   [--linear-team TEAM_ID]
                                   [--project PROJECT_ID]
                                   [--linear-api-key KEY]
                                   [--linear-assignee EMAIL_OR_USER_ID]
                                   [--dry-run] [--json]
```

`SCAN_DIR` must contain a completed, sealed scan. Omit it in an interactive
terminal to select a completed scan from local scan history. Creating issues
also requires the scan and its findings to exist in local scan history. A dry
run validates the sealed artifacts without this persistence check.

Use `--scan SCAN_ID` or `--scan latest` instead of a directory to select a
saved scan. Repeat `--finding-id ID` to select a subset for Linear. Use
`publish check SCAN_DIR` with the Linear destination options to verify artifacts
and recorded publications. With an API key, it also checks authentication and
destination access; connected-app access is reported as `not-checked`.

| Argument                             | Description                                                                                                                                                      |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--to linear`                        | Publish to Linear. This argument is required.                                                                                                                    |
| `--linear-team TEAM_ID`              | Select the Linear team. Uses `CODEX_SECURITY_LINEAR_TEAM` when omitted; one of them is required.                                                                 |
| `--project PROJECT_ID`               | Select a Linear project. Uses `CODEX_SECURITY_LINEAR_PROJECT` when omitted. If neither is set, issues are created directly in the team.                          |
| `--linear-api-key KEY`               | Use a Linear personal API key for direct publication. Uses `CODEX_SECURITY_LINEAR_API_KEY` when omitted.                                                         |
| `--linear-assignee EMAIL_OR_USER_ID` | Assign created issues by email address or Linear user ID. Requires `--linear-api-key` or `CODEX_SECURITY_LINEAR_API_KEY`. Issues remain unassigned when omitted. |
| `--dry-run`                          | Prepare issue payloads without starting Codex, contacting Linear, creating issues, or writing publication state.                                                 |
| `--skip-existing`                    | Skip findings with a recorded successful publication for the same occurrence, Linear team, and project. Requires local history.                                  |
| `--json`                             | Write structured publication results to stdout. Progress remains on stderr.                                                                                      |

Linear issue descriptions and dry-run output can include source code snippets
and vulnerability details. Check who can view the destination team or project
before publishing.

Each non-dry-run invocation attempts to create a new issue for every selected
finding unless `--skip-existing` finds a recorded success for that occurrence,
team, and project. This option doesn't inspect remote issues or cover
unrecorded or concurrent publication.
If some findings fail, the command preserves successfully created issues and
returns exit code `2`.
With `--json`, review the `created` and `failed` results before retrying to
avoid duplicates.

Preview the issue payloads before publishing:

```bash
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --dry-run \
  --json
```

<a name="section-531"></a>

#### Publish with the connected Linear app

Without a Linear API key, the command starts Codex using your existing
configuration and connected Linear app. Sign in and connect Linear to your
Codex account before publishing:

```bash
npx @openai/codex-security login
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --project PROJECT_ID
```

<a name="section-532"></a>

#### Publish with a Linear API key

Supplying `--linear-api-key` or `CODEX_SECURITY_LINEAR_API_KEY` publishes
directly through the Linear API and doesn't start Codex. Direct publication
leaves issues unassigned unless you select an assignee:

```bash
export CODEX_SECURITY_LINEAR_API_KEY=YOUR_LINEAR_PERSONAL_API_KEY
npx @openai/codex-security publish scan /path/to/completed-scan \
  --to linear \
  --linear-team TEAM_ID \
  --linear-assignee teammate@example.com
```

Command-line values override their matching environment variables. For API
keys, prefer `CODEX_SECURITY_LINEAR_API_KEY` over `--linear-api-key` because
command-line arguments can appear in shell history and process listings.

<a name="section-533"></a>

#### Publish to a custom findings service

For an existing findings service, select its URL explicitly:

```bash
npx @openai/codex-security publish scan --scan latest \
  --to custom --findings-url http://localhost:3000
```

Publication sends the complete sealed findings and the repository target ID.
Findings can include source excerpts, evidence, and vulnerability details. Use
HTTPS for services outside your local machine, and add `--dry-run --json` to
inspect the payload before sending it.

The CLI doesn't send model credentials to a custom service. Handle any required
authentication outside the CLI. See the [findings service guide](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/findings-service.md) for deployment and protocol details.

<a name="section-534"></a>

#### `codex-security publish findings`

You can save scanner findings locally or publish them to Daybreak.

<a name="section-535"></a>

#### Preview and save a local report

For example, export [Dependabot alerts](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/github-dependabot.md#export-repository-alerts)
to a private file outside the checkout. Use the matching checkout for
`--repository` and a stable `--source-key` so repeat imports update the same
alerts. If the checkout has network remotes, one must match the alert repository.

```bash
npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot --dry-run --format json

npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot

npx @openai/codex-security findings imported ./project --format json
```

Imported findings start as `not_assessed`. Repeat imports update matching
records and retain existing findings that the new report omits. When only some records
are excluded, the preview exits with `0` and the import saves the accepted
records and exits with `1`. A valid report with no findings exits with `0`.
If all records are excluded, both commands exit with `2`.

To import a CrowdStrike Falcon Cloud Security infrastructure-as-code report,
use the JSON output of `fcs scan iac` from FCS CLI 4.x. Pass the report to
`publish findings` with `--provider crowdstrike --to local`. Set `--repository`
to the directory where you ran FCS so the reported paths resolve correctly.
The importer checks the files against their recorded hashes. If a file has changed, use the scanned revision
or generate a new report. CrowdStrike imports are local only.
The [CrowdStrike import guide](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/crowdstrike.md) shows how to generate the report and read back the saved findings.

<a name="section-536"></a>

#### Publish a report to Cloud

For providers that support Cloud, keep the file, provider, and source key from the local preview. Set `--to cloud`,
pass the connected repository URL or Cloud ID to `--repository`, and preview again
with `--dry-run --format json`. To publish, rerun without `--dry-run` and confirm.

| Destination in the preview | How to verify the import                                                                                                                                                                      |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `privateImport`            | The findings go to your private inbox. The repository is the suggested assessment target. Check that `privateJob.status` is `completed` and review the counts of errors and unprocessed rows. |
| `requests`                 | Check the destination environment for each request. Review the receipt for verified, unacknowledged, or failed records before retrying.                                                       |

If the CLI returns `savedSubmission`, keep the checkpoint and follow the [Cloud import recovery steps](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#resume-interrupted-imports).

<a name="section-537"></a>

#### Finding review commands

These commands work with existing findings:

| Command             | Example                                                                                | Behavior                                                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `classify-severity` | `codex-security classify-severity --scan latest --rubric policy.md --json`             | Reassess severity with the bundled rubric or a policy supplied with `--rubric` while preserving the original findings.                     |
| `suggest-owners`    | `codex-security suggest-owners findings.json --source-root /path/to/repository --json` | Read committed source, CODEOWNERS, blame, and Git history to suggest owners. Doesn't assign tickets.                                       |
| `dedupe`            | `codex-security dedupe --scan SCAN_ID --json`                                          | Identify duplicate findings in local SQLite. Missing or stale embeddings require an embedding API key; fresh reviews require model access. |
| `verify-fix`        | `codex-security verify-fix --scan SCAN_ID --json`                                      | Check existing fixes in a read-only sandbox. Accepts finding IDs, descriptions, and Linear selectors.                                      |

`verify-fix` returns `2` if any check is inconclusive or fails. Otherwise, it
returns `1` if any finding remains vulnerable, or `0` if all findings are fixed.
Use each command's `--help` for selectors, model settings, and output options.

Hosts that use `classify-severity --records` can opt in to diagnostic records
on review requests and on the final result or error. Each record identifies the
event and when it occurred.
See the [host protocol guide](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/classify-severity-records.md#cli-diagnostic-records) for the Node.js condition and record format.

<a name="section-538"></a>

#### `codex-security feedback`

Send a problem description to OpenAI and receive an ID to share with support:

```bash
npx @openai/codex-security feedback SCAN_ID \
  --reason "The scan stopped before it finished" --json
```

Without a scan ID, the command selects the most recently started scan in the
current repository, including active or failed scans, or sends a general
report if none exists. Reports include the description, versions, and selected
scan/session IDs. Logs are excluded by default. Add `--include-logs` only when
you can share the included source, prompts, findings, and tool output with
OpenAI.

<a name="section-539"></a>

#### `codex-security validate` and `codex-security patch`

Assess candidate findings against the current repository's source code:

```bash
npx @openai/codex-security validate findings.json \
  "Possible SQL injection in src/query.ts:42"
```

Generate a fix with the bundled remediation skill:

```bash
npx @openai/codex-security patch findings.json \
  "Missing authorization check in src/routes.ts:18"
```

Each positional argument accepts literal text or a file path. These inputs use
the current directory. `validate` uses a read-only sandbox to assess source
evidence. It doesn't build the target, execute application code, run tests or
proofs of concept, or contact services. Standard, Deep, and diff scans retain
their own validation workflows; `patch` still fixes and verifies findings.

Use `validate` to reassess a finding after a fix or when a later scan no longer
reports it. Comparing scans alone doesn't prove that a fix worked. For runtime
evidence, run a separate reproduction step.

The command prints its assessment to stdout without saving a report. Redirect
stdout to retain it:

```bash
npx @openai/codex-security validate findings.json > /path/outside/repository/assessment.md
```

Add `--context TEXT`, `--context-file FILE`, or repeated `--knowledge-base PATH`
options to supply security context. For structured output, use
`--output-schema FILE` with a self-contained JSON Schema supported by your model
and provider. The CLI checks the generated JSON against the schema before
writing stdout. If the output is invalid, the CLI exits with `2` and writes no
assessment. `validate` doesn't accept `--json`.

Use `--effort` to select reasoning effort for either command:

```bash
npx @openai/codex-security validate "Possible SQL injection" --effort high
```

<a name="section-540"></a>

#### Patch findings after a scan

Use `scan --patch` to fix findings after a completed scan. The default severity
threshold is `low`. This command selects high and critical findings:

```bash
npx @openai/codex-security scan . --patch --patch-severity high --json
```

Verified and already-fixed findings don't trigger `--fail-on-severity`.

<a name="section-541"></a>

#### Patch saved findings

Pass a finding or occurrence ID to patch its original repository, or select
findings from a saved scan:

```bash
npx @openai/codex-security patch OCCURRENCE_ID
npx @openai/codex-security patch --scan SCAN_ID --severity high --json
npx @openai/codex-security patch --scan latest --severity medium
```

`--scan latest` selects the latest completed scan for the current repository.
`patch` supports `--json` for saved findings, literal text, and file inputs.

Add `--create-pr` to commit only verified patch files and open a draft GitHub
pull request or GitLab merge request with the corresponding CLI:

```bash
npx @openai/codex-security patch --scan SCAN_ID --severity high --create-pr
```

If the push or pull request fails, run the printed `patch --resume-pr BRANCH`
command from the same repository to retry.

<a name="section-542"></a>

#### Patch Linear issues

Set `CODEX_SECURITY_LINEAR_API_KEY` or `LINEAR_API_KEY` for a personal API key,
or `LINEAR_ACCESS_TOKEN` for an OAuth token. Prefer an environment variable to
`--linear-api-key KEY` to keep the key out of shell history.

Import an issue by ID or URL. Repeat `--linear-issue` to select more than one
issue:

```bash
npx @openai/codex-security patch --linear-issue SEC-123 --linear-issue SEC-124
```

Use `--linear-project` to select a project's open issues. Add `--linear-filter`
to narrow the selection:

```bash
npx @openai/codex-security patch --linear-project "Security backlog" \
  --linear-filter '{"labels":{"name":{"eq":"security"}}}'
```

The CLI excludes completed and canceled issues unless the filter sets `state`.
It doesn't change the Linear issues.

<a name="section-543"></a>

#### `codex-security login`, `logout`, and `info`

Sign in interactively:

```bash
npx @openai/codex-security login
```

Use device authentication on a remote or headless machine:

```bash
npx @openai/codex-security login --device-auth
```

Check the current sign-in:

```bash
npx @openai/codex-security login status
```

Remove the stored sign-in:

```bash
npx @openai/codex-security logout
```

Store an API key by passing it on stdin:

```bash
printenv OPENAI_API_KEY | npx @openai/codex-security login --with-api-key
```

Store an enterprise access token:

```bash
printenv CODEX_ACCESS_TOKEN | npx @openai/codex-security login --with-access-token
```

Inspect read-only SDK and bundled-plugin metadata:

```bash
npx @openai/codex-security info --json
```

<a name="section-544"></a>

#### Read scan output

By default, scans send progress, completion summaries, and errors to stderr
without writing the complete scan result to stdout. Request `--json`,
`--format`, or `--full-output` to send structured scan results to stdout.

Interactive terminals show a live dashboard with the current scan phase,
file inventory, activity, token usage, and estimated cost. CI and redirected
output use plain-text progress. Add `--headless` to use plain-text progress in
an interactive terminal:

```bash
npx @openai/codex-security scan . --headless
```

The dashboard also shows live session details. They aren't redacted and can
contain source code or credentials. Review them before sharing.

<a name="section-545"></a>

#### Verbose diagnostics

Add `--verbose` to print lifecycle, authentication, progress, and cost
diagnostics to stderr:

```bash
npx @openai/codex-security scan . --verbose
```

Set `CODEX_SECURITY_LOG_LEVEL=debug` to enable the same diagnostics without the
flag. `LOG_LEVEL=debug` also enables diagnostics when
`CODEX_SECURITY_LOG_LEVEL` is unset or blank.

Codex Security preserves diagnostic text. Diagnostics can contain source code
or credentials, so review them before sharing.

<a name="section-546"></a>

#### Completion summary

A completed scan writes its open repository finding count, severity breakdown,
elapsed time, report path, and result directory to stderr. It also reports token
usage when available and estimated cost when you set `--show-cost` or
`--max-cost`. For example:

```text
  REPORT    /path/to/scan/report.md

  FINDINGS  4 (3 confirmed this scan; 1 previously found; 1 critical, 2 high, 1 informational)
  SCOPE     repository: .
  ELAPSED   1s
  RESULTS   /path/to/scan
```

Informational findings count toward the summary total. Severity policies
evaluate only `critical`, `high`, `medium`, and `low` findings from the current
scan, not earlier findings shown in the repository total.

<a name="section-547"></a>

#### JSON output

`scan --json` writes one JSON document to stdout. Use `manifest.scan` for
status and scope and `findings` for the current scan's findings. When available,
`repositoryFindings` includes those findings and earlier open findings.
`review.excludedPaths` lists path patterns the scan recorded as excluded from
review. `scanDir`, `reportPath`, and `artifactsDir` point to the saved results.

`threatModel` contains the saved model as structured data or Markdown.
`threatModelPath` points to its saved document. Either can be `null`; the model
can still be exported if writing the document failed.

When [patching](codex-manual--part-2.md#section-540), JSON output also includes patch
results and any created pull request.

Progress, completion summaries, archive notices, and diagnostics remain on
stderr. A completed scan still prints the JSON result when a severity policy
returns exit `1`.

Always check the process exit code, even when JSON parses successfully.
Execution failures without returned scan results produce a structured error
with `status`, `code`, and `message` when using `--json`, `--format json`, or
`--format jsonl`. When valid scan results are retained, output can instead
contain the normal scan result and `warnings`, such as after a target change.
With `--json`, `--format json`, or `--format jsonl`, add `--full-output` to
receive an `ok: false` envelope with the error under `error` and any valid
retained sealed results under `data`. Other formats report failures only on
stderr, even with `--full-output`. These rules also apply to `scans rerun` and
`scans resume`.

`codex-security scan --json` emits one JSON document. `codex exec --json`
emits a JSON Lines event stream.

<a name="section-548"></a>

#### Scan artifacts

A completed scan keeps the readable report and structured artifacts together.
The sealed manifest records artifact hashes so later readers can check that
those files haven't changed:

```text
<scan-directory>/
├── scan-manifest.json
├── findings.json
├── report.md
├── threatmodel.md          # when available
├── artifacts/
└── exports/
    └── results.sarif       # when produced
```

The structured files serve different jobs:

| File                    | Contents                                                                                                                        |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `scan-manifest.json`    | Scan identity, status, target, scope, producer, and sealed artifact records.                                                    |
| `findings.json`         | Finding identifiers, severity, confidence, taxonomy, locations, evidence, validation, data flow, reachability, and remediation. |
| `report.md`             | Readable scan report.                                                                                                           |
| `threatmodel.md`        | Saved threat model, when available.                                                                                             |
| `artifacts/`            | Supporting scan artifacts.                                                                                                      |
| `exports/results.sarif` | SARIF generated during the scan, when present.                                                                                  |

<a name="section-549"></a>

#### Completion and review coverage

Read `scan.status` in `scan-manifest.json` to check whether the scan
completed. Read `scan.scope` for the configured scope and
`scan.review.excludedPaths` for exclusions the scan recorded during review.
Scan comparisons also use those exclusions. A completed scan can still leave
some files in scope unreviewed.

For unresolved work, inspect the available evidence with `scans show SCAN_ID`
and `scans logs SCAN_ID`. An eligible interrupted Deep Scan can continue with
`scans resume SCAN_ID`. To start a new review with saved settings, use
`scans rerun SCAN_ID` when a launch recipe is available. Plugin scans may lack
a replayable recipe; start a new scan with the intended paths and context in
that case.

<a name="section-550"></a>

#### Exit codes and signals

The CLI uses these exit codes:

| Exit  | Condition                                                                                                                                                                                                   |
| ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `0`   | A scan or bulk campaign completed and passed its severity policy, a publication completed without failures, or another command succeeded.                                                                   |
| `1`   | A scan or bulk campaign meets its severity threshold, `verify-fix` reports an unfixed finding with no inconclusive results, or a confirmed import excludes local records or returns a partial Cloud result. |
| `2`   | An input, execution, result-integrity, required-output, or export failure occurred, `publish scan` has one or more failed findings, or `verify-fix` reports an inconclusive result.                         |
| `130` | Ctrl-C interrupted a scan or publication.                                                                                                                                                                   |
| `143` | SIGTERM terminated a scan or publication.                                                                                                                                                                   |

Coverage gaps don't change a completed scan's exit code or bypass its severity
policy. Exit `0` doesn't mean every file was reviewed. When you request
structured output, completed scans and
partial publications still write the available results to stdout. The CLI
prints the location of any partial output after an interruption or runtime
error.

<a name="section-551"></a>

#### Local scan permissions

CLI and SDK scans run with your local operating-system permissions. The scan
profile permits reading the local filesystem and writing to workspace roots.
Execution approvals are reviewed automatically and may grant extra permissions
for an operation. Use `--codex 'approval_policy="never"'`, or set
`codexOverrides.approval_policy: "never"` in the SDK, to deny permission requests. Host
and network restrictions still apply.

Scan and workbench processes can inherit your environment, including unrelated
API tokens and cloud credentials. Remove unrelated credentials before
starting a scan.

<a name="section-552"></a>

#### Authentication and prerequisites

Set `OPENAI_API_KEY` or `CODEX_API_KEY`, sign in with
`npx @openai/codex-security login`, or use an existing file-backed Codex
sign-in. For OpenRouter or Fireworks, set the provider's API key and select a
model. For Amazon Bedrock, use a Bedrock API key or the standard AWS
credential chain instead.

For credential selection, see [Select scan
authentication](#select-scan-authentication).

For CI, keep the API key scoped to the scan step and use a trusted workflow.

The CLI requires Node.js 24 or 26, or Node.js 22 starting with 22.13.0.
Scans, bulk scans, exports, scan history, and saved findings also require
Python 3.10 or later.
Python 3.10 also requires `tomli`. Use `--python` with `scan`, `bulk-scan`, or
`export`, or set `PYTHON` for any Python-backed command.

Continue with the [CLI quickstart](security/cli.md), [bulk-scan
guide](https://learn.chatgpt.com/docs/security/cli/bulk-scans), [CLI FAQ](security/cli/faq.md), [CI
guide](https://learn.chatgpt.com/docs/security/cli/ci), or [TypeScript SDK guide](security/sdk.md).

<a name="section-553"></a>

### Codex Security plugin changelog

Source: [Codex Security plugin changelog](security/plugin/changelog.md)

**Newest release notes:** `0.1.32`.

Check the plugin version in your current Codex environment before you use a
feature from a newer release.

Changelog entries follow the plugin version, not the package version. CLI and
SDK users can run `npx @openai/codex-security info --json` to check the
package and bundled plugin versions together.

For CLI and SDK changes, see the [Codex Security package releases](https://github.com/openai/codex-security/releases).

<a name="section-554"></a>

#### 0.1.32

<a name="section-555"></a>

#### Complete deep scans more reliably

- The plugin keeps the scan identity and completion instructions with
  aggregated results so Codex can finish the scan and generate `report.md`.
- The plugin reads large sets of worker results in smaller pages to avoid
  response-size errors during aggregation.
- The plugin retries recoverable worker errors, including parsing errors,
  before stopping the scan.

See [Run a deep security scan](security/plugin/deep-scans.md) for setup,
results, and recovery guidance.

<a name="section-556"></a>

#### 0.1.30 (September 24, 2026)

- This release updates the plugin version. It has the same behavior as `0.1.25`.

<a name="section-557"></a>

#### 0.1.25 (September 23, 2026)

<a name="section-558"></a>

#### Keep scan artifacts with saved results

- Store retained scan evidence and supplemental documents with the scan, while
  keeping disposable build and test output in temporary storage.
- Save artifacts through the plugin during a running scan so they remain
  available with its final results and recovery checkpoints.

<a name="section-559"></a>

#### Follow scan progress and results

- See standard scan progress advance through threat modeling, discovery,
  validation, attack-path analysis, and reporting as each phase begins.

<a name="section-560"></a>

#### Review more files with fewer interruptions

- Include changed GitHub Actions workflow files in change scans and recognize
  `.cjs`, `.cts`, `.mts`, and `.tf` files during repository review.
- Continue a scan without an access warning when the Daybreak check is
  unavailable or inconclusive. A fresh result that reports access isn't granted
  still shows the enrollment warning.
- Use `OPENAI_API_KEY` for deep scan workers without a Codex account when the
  selected provider requires OpenAI authentication.

<a name="section-561"></a>

#### 0.1.24 (September 9, 2026)

<a name="section-562"></a>

#### Check Daybreak access from the plugin

- Check Daybreak access before a scan in desktop and CLI sessions signed in
  with ChatGPT, without connecting the separate Codex Security Access app.
- Show an enrollment link when access isn't granted, or a warning when access
  can't be verified. Sessions that use only an API key can't verify account
  access.
- Continue the scan after the advisory, including when access is unavailable
  or the check fails. The advisory doesn't grant access or control whether
  the scan runs.

<a name="section-563"></a>

#### Verify security fixes when requested

- Run `$codex-security:verify-fix` only when you explicitly request verification
  of a security fix.
- Keep ordinary fix implementation, code review, and test requests in their
  existing workflows instead of automatically switching to the verification
  result format.

<a name="section-564"></a>

#### 0.1.23 (September 8, 2026)

<a name="section-565"></a>

#### Assess the risk of a proposed patch

- Use `$codex-security:assess-patch-risk` to review a proposed change against
  exact revisions and source evidence.
- Assess impact, likelihood, and the difficulty of recovery separately from
  regression protection, and identify evidence gaps that affect the recommendation.
- Receive an advisory recommendation to merge, revise, or make no change.
  The assessment doesn't merge code or replace repository approval rules.

<a name="section-566"></a>

#### Recover retained results from failed scans

- Recover valid saved findings from a selected failed scan when you request
  it, without repeating the scan.
- Browse saved scans and findings without automatically recovering every
  failed scan. Recovery preserves the failed outcome and isn't available for
  running, completed, or canceled scans.
- Preserve distinct findings when workers reuse candidate identifiers, and
  keep valid evidence and root-cause details during recovery.

<a name="section-567"></a>

#### Make scan setup and reports clearer

- See individual readiness checks and their blocking or warning details in
  standard and change scans.
- Keep a scan available for continuation while you decide how to resolve a
  setup issue. Persistent configuration changes in interactive sessions still
  require your approval.
- See the configured include and exclude paths in deep-scan reports.
- Keep context updates scoped to the selected scan without replacing saved
  workspace defaults.

<a name="section-568"></a>

#### Improve startup and GitHub triage

- Allow up to two minutes for the plugin's tool server to start, and pass
  OpenAI API-key authentication to deep-scan workers.
- Honor an explicitly selected GitHub connector when importing findings for
  triage, and ask before switching to another connection or account.

<a name="section-569"></a>

#### 0.1.22 (August 25, 2026)

<a name="section-570"></a>

#### Verify existing security fixes

- Use `$codex-security:verify-fix` to check whether an existing patch resolves
  a reported security finding without changing repository files or issue
  trackers.
- Receive a `fixed`, `still_vulnerable`, or `inconclusive` result for each
  finding, with supporting evidence and validation limits.
- Add an investigation before patching and a review after patching to the
  finding-remediation workflow.

<a name="section-571"></a>

#### Preserve findings when scans stop

- Save findings and pending candidates as deep-scan workers make progress.
- Keep accepted worker findings represented when later result consolidation
  omits them or fails.
- Keep valid results from failed, canceled, or interrupted scans while
  preserving their non-success outcome and incomplete coverage.
- Carry the supplied scan prompt into deep-scan workers, and preserve supported
  filesystem deny rules from the parent session.

<a name="section-572"></a>

#### Improve Windows and filesystem compatibility

- Match equivalent Windows paths in scan history and load Windows system
  configuration from the expected location.
- Block scan artifact paths that Windows would interpret ambiguously.
- Save scan results on filesystems that don't support hard links.
- Read UTC scan timestamps consistently on Python 3.10.

<a name="section-573"></a>

#### 0.1.21 (August 21, 2026)

<a name="section-574"></a>

#### Install and start the plugin more reliably

- Install the plugin without requiring the optional Codex Security Access app.
  The hosted access check remains advisory.
- Use Codex's bundled Node.js runtime when starting the plugin, including on
  Windows installations where packaged executables can't run directly.
- Read Git metadata as UTF-8 on Windows.

<a name="section-575"></a>

#### Preserve finding details and improve SARIF exports

- Keep validation, attack-path evidence, and root-cause details consistent
  across saved findings, reports, and the Security workbench.
- Export readable rule names, remediation guidance, CWE tags, and security
  severity for GitHub code scanning while preserving finding identities,
  fingerprints, and source locations.

<a name="section-576"></a>

#### 0.1.20 (August 17, 2026)

<a name="section-577"></a>

#### Run deep scans as complete independent audits

- Run each deep scan worker through the same end-to-end audit used by standard
  scans, including threat modeling, validation, attack-path analysis, and
  coverage reporting.
- Combine completed worker reports into one scan while preserving configured
  time limits, partial coverage, restart recovery, and cancellation.
- Use four concurrent workers by default, stop after four consecutive completed
  scans add no new findings, and limit a deep scan to 40 worker runs. Existing
  `workers = "auto"` settings now resolve to four workers. See
  [Configure deep-scan runtime](security/plugin/deep-scans.md#configure-deep-scan-runtime).
- Resume workers that finished source review but lost their final draft instead
  of repeating the complete audit.

<a name="section-578"></a>

#### Check Trusted Access for Cyber before hosted scans

- In Codex hosts that expose the Codex Security Access app, check Trusted Access
  status before standard, change, and deep scans begin.
- See a prominent warning when protected scan output might not be available,
  with an enrollment link when access isn't granted.
- Continue the scan when the check can't verify Trusted Access status or access
  isn't granted; the advisory doesn't control whether the scan runs.
- The public CLI and SDK packages don't run this advisory in `0.1.20`.

<a name="section-579"></a>

#### Run deep scans in more environments

- Launch deep scan workers from packaged CLI and SDK installations, including
  Windows installations without a global `codex` executable.
- Keep standalone CLI and SDK deep scan settings isolated from other running
  scans.
- Keep non-interactive approval settings in nested deep scan workers.

<a name="section-580"></a>

#### Preserve scan results through more failures

- Preserve more saved scans and completed worker results across restart,
  archive, and handoff recovery paths.
- Recover valid findings from older or incomplete scan data.
- Complete scans when independent coverage reports overlap.
- Report cached input correctly in token usage totals across current and older
  provider responses.

<a name="section-581"></a>

#### 0.1.19 (August 13, 2026)

<a name="section-582"></a>

#### Set a time limit for deep scans

- Set `[deep_scan].max_time_hours` to a positive duration of up to 96 hours.
  You can use fractional hours.
- Keep completed discovery results when the deadline expires, then continue
  with validation and reporting.
- Mark the report as partial if no source review finishes before the deadline.

<a name="section-583"></a>

#### Improve scan reliability

- Keep completed discovery work when a worker stops or a reducer retries.
- Read larger source files and generate reports without the previous fixed
  size limits.
- Read committed changes from the selected revision and preserve
  repository-relative paths on Windows.
- Pass OpenRouter and Fireworks credentials to deep-scan workers.

<a name="section-584"></a>

#### 0.1.18 (August 7, 2026)

<a name="section-585"></a>

#### Use Amazon Bedrock for security scans

- Run scans with Amazon Bedrock bearer tokens and AWS profiles, regional
  settings, web identity, or container credentials.
- Keep AWS authentication available to delegated deep-scan workers.

<a name="section-586"></a>

#### Run standard scans with less coordination

- Use a simpler workflow for standard repository and scoped-path scans.
- Preserve nested `SECURITY.md` guidance, exact scan scope, progress updates,
  and final scan reports.

<a name="section-587"></a>

#### Start and complete scans more reliably

- Give prompt-started scans up to five minutes to initialize large
  repositories instead of timing out after 30 seconds.
- Complete standard and deep scans when a host enforces tool-name length
  limits.

<a name="section-588"></a>

#### Keep remediation available after filesystem changes

- Remediate findings from completed scans after a filesystem remount changes
  its device identifier.
- Continue requiring the original checkout and Git revision before applying a
  fix.

<a name="section-589"></a>

#### 0.1.17 (August 5, 2026)

<a name="section-590"></a>

#### Follow scan progress as it happens

- Track the current scan phase, elapsed time, active workers, reviewed files, and
  token usage from a single live progress view.
- See repository review progress update as files finish instead of waiting for a
  scan to complete.

<a name="section-591"></a>

#### Resume interrupted deep scans

- Continue an in-progress deep scan after its coordinator restarts without
  repeating completed file reviews.
- Preserve completed discovery results, scan ownership, and pending work across
  app updates or interrupted scan sessions.

<a name="section-592"></a>

#### Start and complete scans with less overhead

- Start standard, change, and deep scans directly in native workflows without
  opening the retired embedded scan widget.
- Reuse completed scan summaries without reloading every finding unless you
  request the complete structured results.

<a name="section-593"></a>

#### 0.1.16 (August 4, 2026)

<a name="section-594"></a>

#### Track measured scan usage

- Review total, input, cached input, and output token usage across the main scan
  and its delegated workers.
- Distinguish complete, partial, and unavailable measurements instead of showing
  missing usage as zero.

<a name="section-595"></a>

#### Run deeper scans with consistent results

- Use the same threat-modeling, discovery, validation, attack-path analysis, and
  reporting phases for standard and deep scans.
- Configure deep scan workers, per-worker delegation, saturation, and discovery
  limits from the CLI or SDK.
- Run deep scans with the model's supported worker runtime and recover older
  scan state without losing existing scan history.
- Generate the primary report for change and deep scans without requiring
  separate vulnerability write-ups or hardening recommendations.

<a name="section-596"></a>

#### Keep scan guidance and repository targets accurate

- Update security guidance during an active scan and carry it into later phases
  and delegated deep scan workers.
- Preserve repository URLs, pull request references, and longer security context
  without allowing network access you didn't request.
- Fail scans when the repository or scan target changes during execution so
  automation doesn't accept stale findings.
- Honor enterprise proxy and trusted certificate settings in managed network
  environments.

<a name="section-597"></a>

#### Write clearer vulnerability reports

- Produce source-backed vulnerability reports that separate observed behavior
  from unverified hypotheses.
- Include realistic proof-of-concept limitations, affected versions, security
  boundaries, and actionable remediation guidance.

<a name="section-598"></a>

#### 0.1.15 (July 30, 2026)

<a name="section-599"></a>

#### Preserve scan results when the repository changes

- Keep completed findings and reports tied to the original revision or
  working-tree snapshot, even if files or the repository revision change while a
  scan runs.
- Show a completion warning when the selected code changes or the target becomes
  unavailable instead of discarding the scan results.
- Archive an existing scan before reusing its output directory for another scan.

<a name="section-600"></a>

#### Apply reviewed finding feedback

- Record a reason when you close a finding as a false positive.
- Carry reviewed false-positive decisions into later scans of the same target
  without applying them to another checkout or unrelated target.
- Suppress a recurring finding only when the earlier reason still applies to
  the current code and security controls.

<a name="section-601"></a>

#### Recover valid findings without overstating coverage

- Keep valid findings when another finding, report, or hardening artifact is
  malformed, and show a warning for the skipped data.
- Remove duplicate findings and keep the strongest finding by severity,
  confidence, and supporting evidence.
- Mark coverage as partial when Codex can't verify findings, review receipts, or
  follow-up areas.
- Include incomplete coverage and deferred-review warnings in SARIF exports.

<a name="section-602"></a>

#### Keep scan settings and progress visible

- Save the selected model and reasoning effort with standard and deep scans so
  scan history and progress stay consistent across reloads.
- Show the number of active and completed independent deep-scan reviews and
  when result consolidation starts.
- Adapt standard-scan discovery to the available worker capacity while keeping
  one in-scope file list and one candidate review pass.

<a name="section-603"></a>

#### Support more repository and filesystem layouts

- Include nested Git repositories when capturing a working-tree snapshot.
- Preserve literal in-scope file paths and handle case-insensitive Windows
  paths.
- Expand a configured `CODEX_HOME` that starts with `~` during scan preflight.

<a name="section-604"></a>

#### 0.1.14 (July 28, 2026)

<a name="section-605"></a>

#### Review scan history and recurring findings

- Filter repositories, findings, and scan history with bounded result pages and
  clearer status details.
- Rerun a scan with its saved settings and compare completed scans to distinguish
  new, persisting, resolved, and not-rescanned findings.
- Group worktrees from the same repository and use stable repository and finding
  identities across views.

<a name="section-606"></a>

#### Define repository security policy

- Use `$codex-security:define-security-policy` to review or update scoped
  `SECURITY.md` guidance for trust boundaries, security invariants, reportable
  findings, severity, exclusions, and accepted risk.
- Apply the closest policy file while bounding its size and rejecting symbolic
  links that leave the repository.

<a name="section-607"></a>

#### Review findings before tracking them

- Select up to 25 findings from a completed scan for tracking in Linear or GitHub
  Issues.
- Return the selected findings to Codex for review and approval instead of
  creating issues directly from the findings workspace.

<a name="section-608"></a>

#### Run standard scans with a simpler workflow

- Use one deterministic in-scope file list and a compact candidate ledger for
  standard repository and scoped-path scans.
- Preserve the existing manifest, findings, coverage, report, and SARIF outputs
  while reducing repeated scan stages.

<a name="section-609"></a>

#### 0.1.13 (July 25, 2026)

<a name="section-610"></a>

#### Review findings across more environments

- Keep real security findings when affected code is local, internal, used for
  training, or not deployed to production.
- Use deployment and exposure context to calibrate severity and confidence
  instead of automatically suppressing the finding.

<a name="section-611"></a>

#### 0.1.12 (July 23, 2026)

<a name="section-612"></a>

#### Run deeper scans with clearer progress

- Run deep scans that coordinate workers across an entire repository
  or a selected directory.
- Carry your model and reasoning settings into delegated scan work.
- See preflight results, scan progress, available worker capacity, and fallback
  behavior before and during a scan.

<a name="section-613"></a>

#### Review and rerun previous scans

- Open current and previous scans from the security scan list.
- Reopen a saved scan in the findings workspace, or rerun it to refresh the
  results.
- See clearer completion states and more consistent finding details and scan
  history.

<a name="section-614"></a>

#### Configure scans with fewer interruptions

- Start scans from the native setup flow without leaving your current task.
- Keep scan setup in the side panel, even when Codex is in full-screen mode.
- Dismiss setup when you don't need it and keep that preference for later
  scans.

<a name="section-615"></a>

#### Review and remediate validated findings

- Keep validated low-severity findings in completed results.
- Review more consistent finding details across scans, reports, and exports.
- Retry remediation and carry relevant scan context into follow-up fixes.

<a name="section-616"></a>

#### Export results for existing security workflows

- Export completed findings as JSON, CSV, or SARIF.
- Generate SARIF results locally for code-scanning and security-tool
  integrations.
- Preserve consistent finding details across exported formats.

<a name="section-617"></a>

#### 0.1.11 (July 10, 2026)

<a name="section-618"></a>

#### Produce detailed finding and hardening reports

- Generate one source-backed vulnerability report for every reportable scan
  finding, with supporting proof-of-concept files when available.
- Review a structural hardening portfolio that analyzes the complete finding
  set, engineering tradeoffs, migration options, and supporting diagrams.
- Use `report.md` as the entry point to these derived outputs under `findings/`
  and `hardening/`. Keep the full scan directory together when sharing or
  archiving results.

<a name="section-619"></a>

#### Run reporting workflows directly

- Use `$codex-security:vulnerability-writeup` to turn disclosure documents,
  rough findings, PoCs, and source code into polished reports without first
  running a Codex Security scan.
- Use `$codex-security:propose-security-hardening` to develop evidence-backed
  structural or architectural options from scans, findings, incident or
  assessment documents, and source code.

<a name="section-620"></a>

#### Apply repository guidance and coverage consistently

- Define threat-model context, security invariants, reportable finding
  criteria, exclusions, and severity context in root or nested `SECURITY.md`
  files. The closest applicable file takes precedence.
- Improve repository review coverage before validation while preserving
  explicitly deferred surfaces and proof gaps.
- Review deleted source files in change scans and expand the default repository
  review coverage before validation.
- Check deep-scan phase skills, delegated workers, and worker capacity before a
  deep scan starts.

<a name="section-621"></a>

#### 0.1.10 (June 23, 2026)

<a name="section-622"></a>

#### Improve Jira and Linear ticket intake

- Ask before importing Linear sub-issues and preserve parent-child
  relationships in the results.
- Distinguish missing connections, insufficient permissions, inaccessible
  tickets, and temporary connector failures.
- Stop instead of creating a verdict when the requested ticket content isn't
  available.
- Assign unique positive integer ranks starting at `1` within each confirmed
  or needs-review queue.

<a name="section-623"></a>

#### Review code changes more reliably

- Compare an inspected commit with its actual parent and preserve the diff
  target in the findings workspace.
- Report unavailable patch state instead of reviewing a different change.
- Review more consistent triage results and finding context.

<a name="section-624"></a>

#### 0.1.9 (June 18, 2026)

<a name="section-625"></a>

#### Review scans in the findings workspace

- Review completed scans in a dedicated workspace that brings findings,
  coverage, severity, confidence, and scan artifacts together.
- Filter and sort findings, including sorting by highest confidence, while
  preserving your workspace state during refreshes.
- Open a finding to review source evidence, validation details, reachability,
  impact, and remediation guidance in one place.

<a name="section-626"></a>

#### Run scans with less setup

- Run standard scans against Git repositories, individual folders, or
  codebases without Git history. Deep scans can also target a specific folder.
- Cancel an active scan, resume an interrupted scan without another
  setup prompt, and receive a warning before starting concurrent deep scans.
- Follow clearer setup and progress states, with more compact progress
  summaries and errors that remain visible until you address them.

<a name="section-627"></a>

#### Export portable, verifiable results

- Use a consistent completed-scan format with a manifest, structured findings,
  coverage data, and a Markdown report derived from the same canonical result.
- Export findings as JSON, CSV, or SARIF for analysis, archiving, and integration
  with other security tools.
- Complete scans more reliably, including when Windows paths or scan locking
  affect filesystem access.

<a name="section-628"></a>

#### Triage and track existing findings

- Triage existing findings from scanners, advisories, bug bounty reports,
  GitHub, Jira, Linear, or Codex Security results against the current codebase.
  The triage workflow returns an evidence-backed verdict and a prioritized
  action queue.
- Track selected validated findings in Linear, Jira, or GitHub issues, or create
  a private draft GitHub Security Advisory when the repository meets the
  advisory requirements.
- Review duplicate checks, source context, destination visibility, and the
  exact proposed content before approving a write. Codex reads the result back
  after creation or update to verify it.

<a name="section-629"></a>

#### 0.1.7 (June 4, 2026)

<a name="section-630"></a>

#### Run evidence-backed security reviews

- Scan a repository or selected folder for security
  vulnerabilities.
- Run repeated discovery across an entire repository when you need more
  thorough coverage.
- Review pull requests, commits, branch differences, and local patches for
  security regressions.
- Move each candidate through threat modeling, finding discovery, validation,
  and impact analysis before generating scan reports.
- Fix one accepted finding with a patch, regression coverage, and
  verification of the original issue.

<a name="section-631"></a>

### Codex Security plugin quickstart

Source: [Codex Security plugin quickstart](security/plugin.md)

Install the Codex Security plugin, run a standard scan of a local repository,
and review its findings. The scan leaves your source unchanged and saves a
report with evidence and remediation guidance.

This page covers the Codex Security plugin in the desktop app or Codex CLI. To
scan a connected GitHub repository in Codex cloud, install the separate
**Daybreak Defense Factory (Preview)** plugin from the plugin marketplace. See
[Cloud setup](security/setup.md).

<a name="section-632"></a>

#### Install the plugin

1. Open [Codex in the ChatGPT desktop app](app.md).
2. Open **Plugins**, search for **Codex Security**, or use the button below:

Install the Codex Security plugin

3. Confirm the plugin is enabled, then open **Security** in the sidebar.

If plugin installation shows "Disabled by admin" in a managed workspace,
ask your workspace owner to [check plugin access](enterprise/apps-and-connectors.md#troubleshoot-disabled-by-admin).
For a personal account, see [plugin and app troubleshooting](https://help.openai.com/en/articles/20001497-troubleshooting-plugins-apps-in-chatgpt).

1. In your terminal, go to the repository you want to assess and start Codex:

   ```bash
   codex
   ```

2. Enter `/plugins`, search for **Codex Security**, and select **Install
   plugin**.
3. Enter `/new` to start a new chat for the repository.

To install Codex Security for a local repository, use the ChatGPT desktop app
or Codex CLI.

If **Security** doesn't appear in the desktop-app sidebar, confirm that
**Codex** is selected and the plugin is enabled. Update the app and plugin if
needed, and check whether your workspace administrator allows the plugin.

<a name="section-633"></a>

#### Check versions and updates

Check the [plugin changelog](security/plugin/changelog.md) before a long
scan. Manage your installation in **Plugins** in the desktop app or `/plugins`
in Codex CLI. See the [plugin guide](plugins.md) for details. After updating
the plugin, start a new chat to load its skills and tools. In Codex CLI, enter
`/new`.

Codex and the Codex Security plugin have separate versions. In Codex CLI, check
the host version and installed plugin versions with:

```bash
codex --version
codex plugin list --json
```

Find Codex Security in the `installed` list. Record both versions when you
start a scan so you can include them when reporting a failure.

The standalone `@openai/codex-security` package has its own bundled plugin.
Updating that package doesn't update the marketplace plugin used in Codex.
For package installation and version checks, see the [CLI
quickstart](https://learn.chatgpt.com/docs/security/cli).

For Amazon Bedrock, configure the Codex host using the [Codex Bedrock
guide](https://learn.chatgpt.com/docs/amazon-bedrock). The standalone package uses the separate
[Security CLI provider settings](security/cli/reference.md#use-amazon-bedrock).

#### Run your first scan

For the best scan quality, use `gpt-5.6-sol`
with `xhigh` reasoning effort.

    Choose a repository and configure a new security scan before you start it.

1. Open the scan setup

   Select **Security** in the sidebar, open **Scans**, and select **+ Scan**.

2. Choose the codebase and scan area

   Select an existing repository or use another folder. Choose **Codebase**,
   leave **Deep scan** off, and select the entire repository or one folder.
   Confirm that the branch and revision identify the code you intended to scan.

3. Add security context

   Choose the model and reasoning effort. Open **Additional context** only when
   you need to describe an attack vector, security-sensitive area, or
   repository detail that should guide the review.

       Turn on additional context to describe attack vectors, focus areas, and
       relevant security guidance.

4. Start the scan

   Select **Start scan** and follow the scan phases in the Security workbench.
   Select **View activity** to inspect the Codex task that performs the scan.

5. Review the result

   Open the completed scan to inspect findings, coverage, and available report
   artifacts. Use **Findings** to review issues across scans or **Repositories**
   to inspect a repository's scan history.

       Review scan results, findings, and coverage in the Security workbench.

6. Ask for a standard scan

   Send this prompt in the new chat:

   ```text
   Run a Codex Security scan on this repository.
   ```

7. Let the scan finish

   Codex runs the scan in the terminal without opening a setup workspace. Keep
   the task running until Codex reports that it is complete. If Codex identifies
   a configuration limitation, review the limitation and the exact proposed
   change before you approve a configuration update.

8. Review the result

   Review the summary in the terminal, then open the generated `report.md` for
   the complete result.

Run this local plugin workflow in the ChatGPT desktop app or Codex CLI.

<a name="section-634"></a>

#### Interpret the result

Check the target and revision first. Then read which areas were reviewed and
which were deferred. A completed scan can still have coverage gaps. A review
that reports no findings hasn't necessarily ruled out every vulnerability.

Open a finding and read its source evidence, attacker prerequisites, validation,
and remaining uncertainty. Validation can use source analysis without running
a reproducer. Use the recorded method and evidence to decide whether the issue
applies to your system.

<a name="section-635"></a>

#### What the scan creates

In the desktop app, completed scans remain in **Scans**. In Codex CLI, use the
scan directory reported in the conversation. Open `report.md` for the readable
result. Detailed vulnerability reports under `findings/` and design proposals
under `hardening/` are optional outputs you can request.

The directory also contains `scan-manifest.json`, `findings.json`, and
`coverage.json` for tools and automation. Keep it together when sharing or
archiving results so the report's links continue to work.

<a name="section-636"></a>

#### Try a smaller container image

If your Codex Security plugin includes **Optimize Container Image**, select
it in a trusted application checkout. This experimental skill requires Node.js
22 or later, a Codex Security CLI with the `optimize-container` command, and
a disposable Linux Docker environment with resource limits. Confirm the Docker
socket before approving any builds.

```text
Use $codex-security:optimize-container to shrink this Dockerfile.
Keep tracing and monthly PDF exports working. Verify both after replacing
the production and dev containers. Keep a shell in dev.
```

To try the workflow without application code, ask the skill to run the bundled
orders demo. It uses synthetic data and includes a build that loses an order
after replacement. The demo checks the dev shell. For a migration, verify
the full workload on both images in the selected pair.

For each required operation, check a successful result on the original and
both targets. For example, check the text in an exported PDF. If you need
to upgrade existing data, also test the new image on a disposable volume
populated by the original. Verify an existing record, then write and read
a new one. Replacing a container with the same image can't verify that upgrade.

Review the Dockerfile diff, image sizes, runtime users, failed checks, and
untested features. Keep dependencies for required features you couldn't test.
The skill doesn't scan for vulnerabilities, publish images, or deploy to
production.

<a name="section-637"></a>

#### Choose your next workflow

- [Configure scope and security context](security/plugin/scans.md) for the
  next scan, or [review a code change](security/plugin/code-changes.md).
- [Fix and verify a finding](security/plugin/fix-findings.md) after you
  accept its evidence, or [track it in an issue](security/plugin/export-findings.md).

For other scan modes and workflows, return to the [Codex Security
overview](https://learn.chatgpt.com/docs/security).

<a name="section-638"></a>

### Codex Security TypeScript SDK

Source: [Codex Security TypeScript SDK](security/sdk.md)

Use the Codex Security TypeScript SDK to run security scans on repositories and
code changes from your application or developer tool. The SDK returns typed
findings, the scan manifest, and paths to saved reports.

The SDK uses ECMAScript modules (ESM) and runs server-side with Node.js 24 or 26,
or Node.js 22 starting with 22.13.0. Scanning also requires Python 3.10 or later.
Python 3.10 also requires the `tomli` package.

For general coding agents, see the [Codex SDK guide](codex-sdk.md). For
terminal and CI workflows, see the [Codex Security CLI
quickstart](https://learn.chatgpt.com/docs/security/cli).

<a name="section-639"></a>

#### Set up the SDK

Install the SDK:

```bash
npm install @openai/codex-security
```

Before starting a scan, set `OPENAI_API_KEY` or `CODEX_API_KEY`, use an
existing file-backed Codex sign-in, or [configure another
provider](#configure-the-runtime-and-credentials). Amazon Bedrock uses AWS
credentials; OpenRouter and Fireworks use provider-specific API keys and
configuration.

Some cybersecurity requests and protected findings require [Trusted Access for Cyber](https://chatgpt.com/cyber) for your ChatGPT account or API organization.

<a name="section-640"></a>

#### Run a scan

The SDK runs with your local operating-system permissions and doesn't pause
for approval.
Scan processes can inherit your environment, so remove unrelated credentials
before you start. See [Local scan
permissions](https://learn.chatgpt.com/docs/security/cli/reference#local-scan-permissions).

Save this example as `scan.mjs`. Pass the paths to the repository and results directory as command-line arguments. Run a standard repository scan and close the client
when the work completes. Pass `outputDir` to choose a private
results directory outside the enclosing Git worktree.

If you omit `outputDir`, Codex Security saves results in its own persistent
state directory. Results can include source excerpts and vulnerability
details. Set who can read them and how long to keep them.

```typescript
import { CodexSecurity } from "@openai/codex-security";

const [repository, outputDir] = process.argv.slice(2);
if (!repository || !outputDir) {
  throw new Error("Usage: node scan.mjs <repository> <results-directory>");
}
const security = new CodexSecurity();

try {
  const result = await security.run(repository, {
    outputDir,
  });

  console.log(result.reportPath);
  console.log(result.manifest.scan.status);
  console.log(result.findings.findings.length);
} finally {
  await security.close();
}
```

Run it with Node.js:

```bash
node scan.mjs /path/to/repository /path/outside/repository/results
```

The example prints the report path, scan status, and finding count.
Open the report to review the evidence.

`run` validates the saved artifacts and returns a `ScanResult` when
`result.manifest.scan.status` is `"completed"`. Check `result.manifest.scan.scope`
for the requested target and `result.manifest.scan.warnings` for any warnings.
Completion alone doesn't tell you which files were reviewed. Runtime, input, or
result-integrity failures can throw an [error](codex-manual--part-2.md#section-658).

In later examples, reuse the open `security` client and keep `close()` in
`finally` to release the runtime. Add any additional imports at the top of
`scan.mjs`.

<a name="section-641"></a>

#### Check inputs with preflight

Use `preflight` to check a repository, target, mode, knowledge-base documents,
output location, and Codex configuration before starting a scan. This example
reads `security.md` from the repository root:

```typescript
import { join } from "node:path";

const knowledgeBase = join(repository, "security.md");

const plan = await security.preflight(repository, {
  target: ["services/billing", "packages/auth"],
  knowledgeBasePaths: [knowledgeBase],
  outputDir: outputDir,
});

console.log(plan.repository);
console.log(plan.target.kind);
console.log(plan.mode);
console.log(plan.outputDir);
```

Preflight checks local inputs without starting Codex, loading credentials, or
checking Python and plugin availability. A successful preflight doesn't prove
that the scan can authenticate or start.

To preview archival for an existing result directory, set
`archiveExisting: true`:

```typescript
const plan = await security.preflight(repository, {
  outputDir: outputDir,
  archiveExisting: true,
});

console.log(plan.archiveDir);
```

The returned `archiveDir` previews the archive naming. The final path can
differ because `run` generates its own unique destination. Capture the actual
archive path with `onOutputArchived`:

```typescript
try {
  await security.run(repository, {
    outputDir: outputDir,
    archiveExisting: true,
    onOutputArchived(archiveDir) {
      console.log("Archived results:", archiveDir);
    },
  });
} finally {
  await security.close();
}
```

The scan archives the earlier results and starts with an empty output
directory.

<a name="section-642"></a>

#### Choose a scan target

The SDK supports repository, path, committed-diff, and working-tree targets.
The default target is the complete repository.

To skip files or directories, set `excludePaths: ["examples/"]` in the scan
options.

<a name="section-643"></a>

#### Scan selected paths

Pass an array of paths inside the repository:

```typescript
try {
  const result = await security.run(repository, {
    target: ["services/billing", "packages/auth"],
  });
} finally {
  await security.close();
}
```

Paths can identify files or directories. The SDK resolves each path inside the
repository and removes duplicates.

<a name="section-644"></a>

#### Scan committed changes

Use `DiffTarget.refs` to scan committed changes between two locally available
Git revisions:

```typescript
import { DiffTarget } from "@openai/codex-security";

const target = DiffTarget.refs({
  base: "HEAD~1",
  head: "HEAD",
});

try {
  const result = await security.run(repository, { target });
} finally {
  await security.close();
}
```

The head defaults to `HEAD`. Pass the Git worktree root as the repository and
check out the requested head before scanning.

<a name="section-645"></a>

#### Scan the working tree

Use `DiffTarget.workingTree` to scan staged and unstaged changes against a base
revision:

```typescript
import { DiffTarget } from "@openai/codex-security";
const target = DiffTarget.workingTree({ base: "HEAD" });
try {
  const result = await security.run(repository, { target });
} finally {
  await security.close();
}
```

The base defaults to `HEAD`. Fetch the selected revisions before starting a
diff or working-tree scan.

<a name="section-646"></a>

#### Select deep mode

Set `mode: "deep"` for a repository or path scan that needs broader review:

```typescript
try {
  const result = await security.run(repository, {
    target: ["services/billing"],
    mode: "deep",
    workers: 2,
    subagents: 0,
    stopAfterNoNew: 3,
    maxDiscoveryRuns: 10,
    maxTimeMinutes: 90,
  });
} finally {
  await security.close();
}
```

Deep mode supports repository and path targets. Use standard mode for diff and
working-tree scans. In deep mode, `workers` limits concurrent scan workers and
`subagents` sets the number of subagents per worker. `stopAfterNoNew` stops
discovery after that many consecutive worker runs without new findings.
`maxDiscoveryRuns` limits the total number of worker runs.

Set `maxTimeMinutes` to limit deep discovery. The default and maximum are
5,760 minutes (96 hours). At the deadline, discovery stops and the SDK combines
the results from completed workers. Standard scans treat `maxTimeMinutes` as an
advisory allowance for investigation. Reporting can finish later. Custom
validation and post-scan instructions run outside that allowance.

<a name="section-647"></a>

#### Add a security knowledge base

Pass architecture documents, threat models, or security policies through
`knowledgeBasePaths`:

```typescript
import { join } from "node:path";

const knowledgeBase = join(repository, "security.md");

try {
  const result = await security.run(repository, {
    knowledgeBasePaths: [knowledgeBase],
  });
} finally {
  await security.close();
}
```

The SDK accepts files or directories and searches directories recursively.
Supported formats include UTF-8 text (including JSON and SARIF), PDF, and DOCX.
The SDK rejects linked input paths and skips linked directory entries.

The SDK saves extracted document text in the private `.scan-knowledge.json`
file beside scan artifacts. Keep it with the scan directory.
When resuming an interrupted Deep Scan,
`codex-security scans resume` uses this saved text even if the original documents
change or are deleted. Canonical reports don't embed the document text.

<a name="section-648"></a>

#### Add scan and follow-up instructions

Use `scanPrompt` to focus the scan and `postScanPrompt` to request a follow-up:

```typescript
try {
  const result = await security.run(repository, {
    scanPrompt: "Focus on tenant isolation and authorization checks.",
    postScanPrompt: "Write confirmed findings to post-scan-summary.md.",
  });
} finally {
  await security.close();
}
```

If the follow-up fails, the SDK keeps the completed scan and reports the
error through `onWarning`. It restores any completed scan artifacts that the
follow-up changed. The follow-up runs after scan cost tracking stops and
is outside `maxCostUsd`.

#### Validate findings in your environment

Pass `validationPrompt` to check candidate findings with your own test
procedure. For example, point the prompt at a script you control outside the
checkout and run it against your local test server. Pass the validation script
and server URL after the repository and results directory arguments:

```typescript
const [validationScript, validationUrl] = process.argv.slice(4);
if (!validationScript || !validationUrl)
  throw new Error("Pass a validation script path and service URL.");
const result = await security.run(repository, {
  outputDir,
  validationPrompt: `Run ${validationScript} against ${validationUrl} and report which findings reproduce.`,
});
```

```bash
node scan.mjs /path/to/repository /path/outside/repository/results /path/to/validate.sh http://localhost:3000
```

Use `validationPrompt` with standard repository, path, committed-diff, or
working-tree scans. To use the same procedure for each standard component
scan, pass `scanOptions.validationPrompt` to `runComponentScans`. Deep scans
reject custom validation.

<a name="section-649"></a>

#### Apply a severity policy

Pass `rubricPath` to grade findings with a Markdown policy, or pass a
`severityRubric` snapshot with `markdown`, a positive integer `revision`, and the `sha256`
digest of the exact UTF-8 Markdown. A snapshot takes precedence over a file. Standard and deep scans save the
selected rubric for retries, resumes, and reruns.

<a name="section-650"></a>

#### Set a scan budget

Set `maxCostUsd` to stop a scan when its estimated model cost exceeds a limit.
Use `onCost` to track cost as the scan runs and report `estimatedUsdRange`:

```typescript
try {
  const result = await security.run(repository, {
    maxCostUsd: 5,
    onCost(cost) {
      console.log(cost.estimatedUsdRange);
    },
  });

  console.log(result.cost?.estimatedUsdRange);
} finally {
  await security.close();
}
```

The limit uses `estimatedUsd`, the short-context baseline. Requests already
in progress can put this estimate above the limit. Long-context pricing can
raise `estimatedUsdRange` above it. This limit is not a billing cap.

If the scan can't produce a valid completed result, `run` throws
`ScanCostLimitExceededError` and preserves any available output.

<a name="section-651"></a>

#### Scan project components

Use `runComponentScans` to scan services or packages in parallel and combine
their findings. Give each component a name and one or more repository-relative
paths. Choose a new or empty output directory outside the enclosing Git worktree.

```typescript
import { runComponentScans } from "@openai/codex-security";

const result = await runComponentScans({
  repository: repository,
  outputDir: outputDir,
  components: [
    { name: "API", paths: ["services/api", "packages/auth"] },
    { name: "Web", paths: ["services/billing"] },
  ],
  workers: 2,
  onProgress: ({ name, status }) => console.log(name, status),
});

console.log(result.reportPath);
if (result.failed > 0) {
  throw new Error(`${result.failed} component scans failed.`);
}
```

Set `workers` to control how many components run at once. The default is four.

To let Codex propose components, pass `auto: true` instead of `components`.
Add `planOnly: true` to save the plan in `components.json` without running any
scans:

```typescript
import { runComponentScans } from "@openai/codex-security";

const plan = await runComponentScans({
  repository: repository,
  outputDir: outputDir,
  auto: true,
  planOnly: true,
});

console.log(plan.planPath);
```

If the run returns with failed components, read the JSON file at
`result.retryPlanPath`. Pass its `components` array to `runComponentScans`
with a new `outputDir`. The retry report covers only those components. Review
the reports from both runs.

<a name="section-652"></a>

#### Work with scan results

`ScanResult` exposes the structured documents, scan metadata, and artifact
paths:

| Property             | Contents                                                                           |
| -------------------- | ---------------------------------------------------------------------------------- |
| `manifest`           | The sealed scan manifest, including target, scope, producer, and artifact records. |
| `findings`           | Findings from the current scan. Read finding objects from `findings.findings`.     |
| `repositoryFindings` | Open findings across repository scans, when scan history is available.             |
| `review`             | Path patterns excluded from review (`review.excludedPaths`).                       |
| `scanDir`            | The scan directory.                                                                |
| `threadId`           | The Codex thread identifier for the scan.                                          |
| `turnResult`         | Turn status, response, and available usage metadata.                               |
| `cost`               | Estimated model and token cost, or `null` when unavailable.                        |
| `reportPath`         | The path to `report.md`.                                                           |
| `threatModel`        | The saved threat model, or `null` when unavailable.                                |
| `threatModelPath`    | The saved threat-model document path, or `null` when unavailable.                  |
| `manifestPath`       | The path to `scan-manifest.json`.                                                  |
| `findingsPath`       | The path to `findings.json`.                                                       |
| `artifactsDir`       | The supporting-artifacts directory.                                                |
| `sarifPath`          | The generated SARIF path, or `null` when SARIF is absent.                          |
| `pluginVersion`      | The version recorded by the scan producer.                                         |

To require the same plugin for a later scan, pass
`expectedPluginVersion: result.pluginVersion`. The SDK rejects the scan if
the installed plugin version differs.

Read the severity and first source location for each finding:

```typescript
for (const finding of result.findings.findings) {
  const location = finding.locations[0];
  if (location === undefined) continue;

  console.log(
    finding.severity.level,
    `${location.path}:${location.startLine}`,
    finding.title
  );
}
```

Findings can include optional `codeEvidence`, `rootCause`, `validation`,
`attackPath`, `remediationTests`, and `preventiveControls` fields.

For repository-wide findings, `confirmedInLatestScan` distinguishes findings
seen in the latest scan from earlier findings that remain open:

```typescript
for (const finding of result.repositoryFindings ?? []) {
  console.log(finding.title, finding.confirmedInLatestScan);
}
```

Use `result.toJSON()` to serialize the manifest, findings, recorded review exclusions,
artifact paths, and turn metadata.

<a name="section-653"></a>

#### Read saved threat models

Check `threatModel` and `threatModelPath` for `null` before using them. You can
still export a saved model if Codex Security couldn't write its Markdown file.
Use the path returned by the export instead of assuming a filename.

<a name="section-654"></a>

#### Export saved artifacts

Export saved results without starting Codex, loading credentials, or making a
model call. This example exports a saved threat model to stdout. Pass an existing
scan results directory as the first command-line argument:

```typescript
import { exportArtifact } from "@openai/codex-security";

const directory = process.argv[2];
if (!directory) {
  throw new Error(
    "Pass an existing scan results directory as the first argument."
  );
}

await exportArtifact({
  source: { directory },
  artifact: "threat-model",
  output: "-",
});
```

To select a saved scan by ID, use `source: { scanId: "SCAN_ID" }` instead. Set
`output` to a destination path to save the artifact to a file.

Threat models export as Markdown. The export returns an error if the scan has
no saved threat model. For findings, set `artifact: "findings"` and choose
`format: "sarif"` (the default), `"json"`, `"csv"`, or `"servicenow-avit"`.

The result includes the output `path` and, for a threat-model file export,
`provenance` from the same saved results. Both fields are `null` when
`output: "-"` writes to stdout. Export requires Python 3.10 or later.

For ServiceNow Manual AVIT Ingestion, set `artifact: "findings"` and
`format: "servicenow-avit"`. [Prepare the application template](security/cli/reference.md#export-findings-for-servicenow)
and pass its path as `avitTemplate`. Set `output` to a private destination CSV path
outside the repository. Use `source.directory` to select the existing scan
results directory.

<a name="section-655"></a>

#### Validate an existing finding

Use `validate` to check a finding from another tool or workflow against the
source. It doesn't start a new scan, run the application, or execute its tests.
Run a separate reproduction if you need runtime evidence.

```typescript
const validation = await security.validate({
  repositoryPath: repository,
  finding: {
    title: "Possible SQL injection",
    location: "src/index.js:1",
  },
});

console.log(validation.disposition);
console.log(validation.report);
```

Pass the finding as nonempty text or a JSON object. If it's in a file, read
the file and pass its contents.

The `disposition` tells you whether the finding is `reportable`, `suppressed`,
`not_applicable`, or `deferred`. The Markdown in `validation.report` explains the evidence and remaining gaps.
Save that string if you need a report file.

<a name="section-656"></a>

#### Track or cancel a scan

Pass `ScanOptions` callbacks to report scan startup, worker progress, and
connection retries:

```typescript
try {
  const result = await security.run(repository, {
    outputDir: outputDir,
    onScanStarted() {
      console.log("Scan started");
    },
    onProgress(progress) {
      console.log(progress.phase, progress.filesCompleted, progress.filesTotal);
    },
    onWorkerStatus(status) {
      console.log(status.kind, status);
    },
    onSessionEvent(session) {
      console.log(session.threadId, session.worker, session.event["type"]);
    },
    onReconnect(attempt, maxAttempts) {
      console.log(`Reconnect attempt ${attempt} of ${maxAttempts}`);
    },
    onObserverError(observer, error) {
      console.error(`${observer} failed`, error);
    },
  });

  console.log(result.reportPath);
} finally {
  await security.close();
}
```

Pass an `AbortSignal` from your request or job controller to cancel a scan.
If the scan is still running after 30 minutes, this example interrupts it and
prints the directory containing any saved output:

```typescript
import { ScanInterruptedError } from "@openai/codex-security";

try {
  await security.run(repository, {
    outputDir: outputDir,
    signal: AbortSignal.timeout(30 * 60 * 1000),
  });
} catch (error) {
  if (error instanceof ScanInterruptedError) {
    console.error(error.scanDir);
  } else {
    throw error;
  }
} finally {
  await security.close();
}
```

An interrupted scan can leave partial output in `scanDir`. Preserve that
directory when the result needs investigation.

Applications that display scan setup progress can also use the `ScanOptions`
lifecycle callbacks:

| Callback                            | Called when                                          |
| ----------------------------------- | ---------------------------------------------------- |
| `onAuthentication(authentication)`  | The scan selects its authentication method.          |
| `onOutputArchived(archiveDir)`      | Existing results move to the archive directory.      |
| `onOutputDirReady(scanDir)`         | The private scan directory is ready.                 |
| `onScanStarted()`                   | Scan setup completes and execution begins.           |
| `onTrustedAccessStatus(status)`     | Trusted Access status becomes available.             |
| `onReconnect(attempt, maxAttempts)` | The SDK retries a disconnected scan stream.          |
| `onActivity(activity)`              | A command, tool, reasoning step, or message updates. |
| `onProgress(progress)`              | The scan phase or reviewed file count changes.       |
| `onDeepProgress(progress)`          | Counts of active or completed deep reviews change.   |
| `onWorkerStatus(status)`            | Best-effort counts of workers planned and started.   |
| `onSessionEvent(session)`           | A scan or worker session emits an event.             |
| `onCost(cost)`                      | An updated estimated scan cost is available.         |
| `onWarning(warning)`                | The scan reports a warning.                          |
| `onObserverError(observer, error)`  | Another scan lifecycle callback raises an error.     |

Trusted Access status is `granted`, `not_granted`, or `unknown`. Missing or
unknown access also triggers `onWarning`.

`onSessionEvent` receives events that aren't redacted and can contain source
code or credentials. Filter them before sending them to shared logs or other
services.

<a name="section-657"></a>

#### Configure the runtime and credentials

Pass runtime configuration when you need a specific plugin, interpreter, or
Codex setting. Choose a [model](models.md) available to your account:

```typescript
const security = new CodexSecurity({
  // To override the bundled plugin, add pluginPath: "/path/to/plugin".
  pythonPath: "python3",
  codexOverrides: {
    model: "gpt-6.1-sol",
    model_reasoning_effort: "medium",
  },
});
```

Set `pluginPath` to a plugin directory or ZIP to override the bundled plugin.
`pythonPath` selects the
plugin interpreter. `codexOverrides` merges supported values into the isolated
Codex configuration. To use [Amazon
Bedrock](https://learn.chatgpt.com/docs/security/cli/reference#use-amazon-bedrock), set
`model_provider` and `model` in `codexOverrides`.

Set `codexOverrides.approval_policy` to `"never"` to deny permission requests.
Scans otherwise use automatic approval review. See [Local scan
permissions](https://learn.chatgpt.com/docs/security/cli/reference#local-scan-permissions) for filesystem
access and inherited credentials.

For OpenRouter or Fireworks, also provide the matching API key and a complete
provider configuration in `codexOverrides`. Set `OPENROUTER_API_KEY`
and pass an available OpenRouter model ID to this TypeScript function:

```typescript
function createOpenRouterClient(model: string) {
  return new CodexSecurity({
    codexOverrides: {
      model,
      model_provider: "openrouter",
      model_providers: {
        openrouter: {
          name: "OpenRouter",
          base_url: "https://openrouter.ai/api/v1",
          env_key: "OPENROUTER_API_KEY",
          wire_api: "responses",
        },
      },
    },
  });
}
```

For Fireworks, change both `openrouter` keys to `fireworks`, set `name` to
`Fireworks AI`, set `env_key` to `FIREWORKS_API_KEY`, use
`https://api.fireworks.ai/inference/v1` as `base_url`, and select a Fireworks
model.

The client also exposes supported authentication methods:

| Method                     | Purpose                                                     |
| -------------------------- | ----------------------------------------------------------- |
| `loginApiKey(apiKey)`      | Authenticate the isolated runtime with an API key.          |
| `loginChatGPT()`           | Start a browser sign-in flow and return a login handle.     |
| `loginChatGPTDeviceCode()` | Start a device-code sign-in flow and return a login handle. |
| `account()`                | Return the current authentication state.                    |
| `logout()`                 | Clear isolated authentication.                              |

A login handle provides `waitForInstructions`, `authUrl`, `verificationUrl`,
`userCode`, `wait`, and `cancel` so an application can present and complete the
selected sign-in flow. The SDK can reuse a file-backed Codex sign-in. Use API keys
for CI and server-side automation.

When both an API key and a stored sign-in are available, the SDK uses the API
key by default. To use your ChatGPT sign-in instead, select it for the scan:

```typescript
const result = await security.run(repository, {
  auth: "chatgpt",
});
```

Set `auth: "api-key"` to require an environment API key. `preflight` accepts
the same `auth` option.

<a name="section-658"></a>

#### Handle scan errors

Catch the exported error class that matches the action your application can
take:

| Error                            | Meaning                                                            |
| -------------------------------- | ------------------------------------------------------------------ |
| `AuthenticationRequiredError`    | A scan needs a supported credential.                               |
| `ConfigurationError`             | Codex configuration or an override is unsuitable.                  |
| `InvalidTargetError`             | The repository, path, mode, or Git target is unsuitable.           |
| `OutputDirectoryError`           | The output location or its permissions are unsuitable.             |
| `OutputInsideProtectedRootError` | The output directory is inside the scanned repository or worktree. |
| `PluginPythonUnavailableError`   | A usable Python interpreter is unavailable.                        |
| `PluginBootstrapError`           | The plugin runtime could not start.                                |
| `ScanCostLimitExceededError`     | The scan exceeded its estimated cost limit.                        |
| `IncompleteScanError`            | The scan ended before producing the required result.               |
| `ContractValidationError`        | A completed scan returned a structured-contract error.             |
| `ScanInterruptedError`           | An interruption stopped the scan and may have left partial output. |

Continue with the [CLI quickstart](security/cli.md), [CI
guide](https://learn.chatgpt.com/docs/security/cli/ci), or [CLI
reference](https://learn.chatgpt.com/docs/security/cli/reference).

<a name="section-659"></a>

### Daybreak Defense Factory FAQ

Source: [Daybreak Defense Factory FAQ](security/faq.md)

[Set up Daybreak Defense Factory](security/setup.md) walks you through your first cloud scan. Local scans have separate
[plugin](security/plugin.md) and [CLI](security/cli.md) guides.

<a name="section-660"></a>

#### Billing

<a name="section-661"></a>

#### How are cloud scans billed?

Repository scans and continuous monitoring are billed by token usage at your
plan’s rates, in credits or USD. Your plan’s included usage allowance does
not cover these scans.

Repository scans and continuous monitoring draw from the same credit balance.
In a workspace, everyone shares that balance. Free scanning credits don’t
expire. When they run out, further scans are billed at your plan’s rates.

<a name="section-662"></a>

#### Where can I see scan costs?

Open **Usage** to compare costs by repository over a date range. **Scan cost**
shows the cost before credits and exemptions. **Billable remainder** shows
the amount remaining after credits and exemptions apply.

<a name="section-663"></a>

#### Scanning

<a name="section-664"></a>

#### Does the project need to be built for scanning?

Daybreak can analyze source without a successful build. Validation may
need dependencies or a working build to reproduce an issue. Configure those
requirements in the [Codex cloud
environment](https://learn.chatgpt.com/docs/environments/cloud-environment).

<a name="section-665"></a>

#### What languages are supported?

Daybreak analyzes source across languages. Results depend on the model's
ability to reason about the language and framework, and on the available
repository context. Check the report for the scope reviewed, since coverage can
vary across languages and components.

<a name="section-666"></a>

#### Which scan should I use?

Use a repository scan to look for issues already in the code, continuous
monitoring to check new commits on the default branch, or a scheduled scan for
recurring repository reviews. You can check changes before they merge with
[PR reviews](security/security-review.md#enable-pr-reviews-in-daybreak).

<a name="section-667"></a>

#### Can I pause commit monitoring?

Yes. Open **Repositories**, select the repository, and open **Continuous scanning settings**.
Turn off **Continuous monitoring** and save your changes. You can turn it back on in the same settings.

<a name="section-668"></a>

#### Can I edit the threat model?

Yes. Open **Threat model** in the monitored repository and update it when the
architecture, deployment, or security assumptions change. Your edits apply to
future scans. The [threat model guide](security/threat-model.md) explains what to include.

<a name="section-669"></a>

#### Can I scan code hosted on GitLab?

Cloud scans use a connected GitHub repository. For GitLab, scan a [local
checkout](https://learn.chatgpt.com/docs/security/setup#scan-your-local-checkout) or run the
[Codex Security CLI in GitLab CI/CD](security/cli/ci/gitlab.md).

<a name="section-670"></a>

#### Findings and validation

<a name="section-671"></a>

#### What does validation establish?

Source analysis can establish a vulnerable code path. A successful reproducer
or test can demonstrate the issue at runtime. Check the finding's evidence and
prerequisites to decide whether it applies to your system. If validation can't
run, identify what still depends on runtime or deployment behavior.

<a name="section-672"></a>

#### What happens if validation fails?

Inspect the attempted validation and any available logs. The issue may not
apply, or the environment or test may have been unable to exercise it.
Investigate before dismissing the finding.

<a name="section-673"></a>

#### What if the scan reports no findings?

Check that the scan completed on the intended repository and revision, and
review any coverage limits or unfinished work. A report with no findings
doesn't rule out vulnerabilities.

<a name="section-674"></a>

#### Fixes

<a name="section-675"></a>

#### Does Daybreak apply patches automatically?

Daybreak saves a proposed patch for review. **Fix with Codex** lets you
discuss or refine it. **Create PR** opens a draft pull request on GitHub.
See [Review a proposed fix](security/findings-and-fixes.md#review-a-proposed-fix).

<a name="section-676"></a>

#### How do I know whether a patch fixed the issue?

Check whether the original issue still reproduces and whether legitimate
behavior still works. If validation is incomplete, record what remains
untested. A patch, pull request, or status change alone doesn't verify a fix.

<a name="section-677"></a>

### Daybreak notifications

Source: [Daybreak notifications](security/notifications.md)

Daybreak sends a signed HTTP `POST` with a JSON body to your webhook endpoint
when a security scan ends or its findings change.

<a name="section-678"></a>

#### Choose events

A workspace webhook receives the events you select across your ChatGPT workspace.
Download the JSON Schema for each event to see the complete request body format,
including required fields and allowed values.

| Event           | When Daybreak sends it                                                                               | JSON Schema                                                      |
| --------------- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| `scan.finished` | A repository or commit scan ends.                                                                    | [Download schema](https://learn.chatgpt.com/docs/security/schemas/scan.finished.v1.json) |
| `scan.updated`  | Findings change after a commit scan ends, for example, when validation finishes or severity changes. | [Download schema](https://learn.chatgpt.com/docs/security/schemas/scan.updated.v1.json)  |

Both schemas use JSON Schema Draft 2020-12 and describe version 1 of the
entire request body. See [example payloads](codex-manual--part-2.md#section-681) for requests
your endpoint can receive.

<a name="section-679"></a>

#### Set up a webhook

1. In Daybreak, go to **Settings** > **Notifications** and select **Add**.
2. Enter a **Name** and **Endpoint URL**. Your endpoint must be publicly
   reachable over HTTPS, accept `POST` requests, and use port 443.
3. Select the events you want to receive.

4. Select **Add**, then copy and securely store the signing secret. Daybreak
   shows the full secret once. Your receiver needs it to verify requests.
5. Open the destination’s menu and select **Send test notification** > **Send test**.
   Daybreak sends a sample `scan.finished` event with `is_test` set to `true`.
   The test succeeds when your endpoint returns a `2xx` response.

<a name="section-680"></a>

#### Handle an incoming request

1. **Verify the signature.** Remove the `cscwhsec_` prefix from your Daybreak
   signing secret and pass the remaining base64 string to your Standard Webhooks
   library. Verify the HMAC-SHA256 signature using the original request body
   bytes and the `webhook-id`, `webhook-timestamp`, and `webhook-signature`
   headers. Parsing and reformatting the JSON can invalidate the signature.
   For libraries, see the [Standard Webhooks reference implementations](https://github.com/standard-webhooks/standard-webhooks#reference-implementations). For signing details, see the [signature verification specification](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md#verifying-signatures).
2. **Read the event.** Parse the JSON and use `type` and `schema_version` to
   choose the matching schema. Check `is_test` before making production changes.
3. **Handle duplicate deliveries.** Use the event’s `id` to recognize an event
   you’ve already processed. Retries and deliveries to other destinations keep
   the same event ID. The `webhook-id` header identifies an individual delivery.
4. **Interpret the event.** Use `data.scan_id` to group events for the same
   scan. For `scan.finished`, check `data.status` for the outcome. For
   `scan.updated`, `data.changed_sections` indicates what changed. You can
   [review findings in Daybreak](security/findings-and-fixes.md).
5. **Respond within 10 seconds.** Return a `2xx` response after accepting the
   event. If processing takes longer, save it to a queue and respond first.

<a name="section-681"></a>

#### Example payloads

<a name="section-682"></a>

#### Repository scan ends

This repository scan has a `failed` status. Daybreak sends `scan.finished`
whenever a scan ends, including unsuccessful scans.

```json
{
  "id": "event_1",
  "type": "scan.finished",
  "schema_version": 1,
  "occurred_at": "2026-10-16T10:15:00Z",
  "workspace_id": "workspace_1",
  "is_test": false,
  "data": {
    "source": "repository_scan",
    "scan_id": "run_1",
    "repo_id": "repo_1",
    "commit_hash": "e7dbd1a1ad55cb7d2aaad8c65c390892dd94d605",
    "status": "failed",
    "started_at": "2026-10-16T10:00:00Z",
    "finished_at": "2026-10-16T10:15:00Z"
  }
}
```

<a name="section-683"></a>

#### Commit scan finishes

The `source` identifies this as a commit scan, and `scan_configuration_id`
identifies the configuration used for the scan.

```json
{
  "id": "event_2",
  "type": "scan.finished",
  "schema_version": 1,
  "occurred_at": "2026-10-16T11:05:01Z",
  "workspace_id": "workspace_1",
  "is_test": false,
  "data": {
    "source": "commit_scan",
    "scan_id": "scan_1",
    "repo_id": "repo_1",
    "scan_configuration_id": "config_1",
    "commit_hash": "c021ae75b3d39a2b653e28d865766a464c39506e",
    "status": "finished",
    "started_at": "2026-10-16T11:00:00Z",
    "finished_at": "2026-10-16T11:05:00Z"
  }
}
```

<a name="section-684"></a>

#### Commit scan findings change

This event refers to the same commit scan as the previous example. Its new
`id` identifies the update, and `changed_sections` tells you what changed.
The original scan completion time stays in `finished_at`.

```json
{
  "id": "event_3",
  "type": "scan.updated",
  "schema_version": 1,
  "occurred_at": "2026-10-16T11:10:00Z",
  "workspace_id": "workspace_1",
  "is_test": false,
  "data": {
    "source": "commit_scan",
    "scan_id": "scan_1",
    "repo_id": "repo_1",
    "scan_configuration_id": "config_1",
    "commit_hash": "c021ae75b3d39a2b653e28d865766a464c39506e",
    "status": "finished",
    "started_at": "2026-10-16T11:00:00Z",
    "finished_at": "2026-10-16T11:05:00Z",
    "changed_sections": ["findings"]
  }
}
```

<a name="section-685"></a>

#### Payload fields

Every event includes the following top-level fields. IDs are strings that your
receiver can store and compare. Timestamps include a time zone and use RFC 3339.

| Field            | Type    | Meaning                                                                    |
| ---------------- | ------- | -------------------------------------------------------------------------- |
| `id`             | string  | Unique event ID. Use it to detect duplicates.                              |
| `type`           | string  | `scan.finished` or `scan.updated`.                                         |
| `schema_version` | integer | Payload format version, currently `1`.                                     |
| `occurred_at`    | string  | When the event occurred. For an update, when Daybreak recorded the change. |
| `workspace_id`   | string  | ChatGPT workspace that owns the scan.                                      |
| `is_test`        | boolean | `true` for a test notification.                                            |
| `data`           | object  | Scan details at the time of the event.                                     |

<a name="section-686"></a>

#### Scan details

The `data` object always includes `source`, `scan_id`, `repo_id`, and `status`.
Daybreak omits optional fields when their values are unavailable.

| Field                   | Type             | Meaning                                                                                                                          |
| ----------------------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `source`                | string           | `repository_scan` or `commit_scan`.                                                                                              |
| `scan_id`               | string           | ID of the scan.                                                                                                                  |
| `repo_id`               | string           | ID of the scanned repository.                                                                                                    |
| `status`                | string           | `finished`, `failed`, or `cancelled`.                                                                                            |
| `scan_configuration_id` | string           | Required for commit scans. Identifies the scan configuration.                                                                    |
| `commit_hash`           | string           | Optional. Git commit the scan targeted.                                                                                          |
| `started_at`            | string           | Optional. Scan start time or creation time for a repository run that never started.                                              |
| `finished_at`           | string           | Optional. Time the scan ended.                                                                                                   |
| `changed_sections`      | array of strings | Required for `scan.updated`. Contains `status`, `findings`, or both, without duplicates. Current updates contain `["findings"]`. |
| `findings_summary`      | object           | Optional finding counts by severity. Current deliveries omit this field. A missing count is unknown.                             |

<a name="section-687"></a>

#### Edit or pause a webhook

Open the destination’s menu and select **Edit** to change the URL or event
selection. Turn off **Enabled** to pause deliveries.

To replace the signing secret, select **Rotate secret**, copy the new secret,
and update your receiver. If you need time to switch, select **Keep the current
secret active for 24 hours**. Daybreak signs requests with both secrets for
those 24 hours, so your receiver can verify deliveries with either one. With
immediate rotation, update the receiver before sending another test.

<a name="section-688"></a>

### Export and track security findings

Source: [Export and track security findings](security/plugin/export-findings.md)

Export findings from a completed scan to use them in another tool. To track
remediation or coordinate disclosure, ask Codex to prepare an issue or a
private draft GitHub Security Advisory.

#### Export findings

In the desktop app, open a completed scan from **Security** > **Scans**. Under
**Artifacts**, select **Findings JSON** to open the structured findings or
**SARIF report** if the scan produced one. Available artifacts depend on the
app and plugin version.

When Codex offers to export the scan's findings, ask for JSON, CSV, or SARIF.
To export from a terminal, use the saved scan directory with the
[CLI export command](security/cli/reference.md#section-33).

| Format | Use it for                                                        |
| ------ | ----------------------------------------------------------------- |
| JSON   | Preserve the sealed structured findings for tools and scripts.    |
| CSV    | Review findings in a spreadsheet.                                 |
| SARIF  | Send findings to tools that support the SARIF interchange format. |

To include your latest triage status, close reasons, or notes, export a CSV
from the plugin after making those changes. Open `exports/findings.csv` in
the scan directory. The CLI exports the saved scan without local triage updates.

    Open the coverage, findings, scan manifest, Markdown report, or SARIF
    artifact from a completed scan.

Select **Markdown report** to open `report.md` in your configured editor.

    Review the scan scope, threat model, validated findings, and detailed report
    links in the generated Markdown report.

Keep the whole scan directory when you archive the report. Tracking requires
the original `scan-manifest.json` and `findings.json`. If you need to edit
the findings, make your own copy of `findings.json` first.

<a name="section-689"></a>

#### Track selected findings

Use `$codex-security:track-findings` with one or more validated findings from
the same completed scan. Choose one destination for each run.

| Destination                            | What to specify                                            |
| -------------------------------------- | ---------------------------------------------------------- |
| Linear issue                           | Team and optional project                                  |
| GitHub issue                           | Owner and repository                                       |
| Jira issue                             | Site, project, and issue type in the Atlassian app         |
| Private draft GitHub Security Advisory | One finding and its public source repository on GitHub.com |

```text
Use $codex-security:track-findings to draft a Linear issue for team [team]
about finding [finding ID] in [completed scan directory].
```

For a batch, list the finding IDs in your request. To track findings in Jira,
connect the Atlassian app in Codex. Confirm who can read issues in the
project. Creating an issue requires browse and create permissions. You need
read access to reuse an existing issue and both read and edit access to update it.

For a draft advisory, sign in to GitHub.com with GitHub CLI (`gh`) using an
account with administrator access to the public, non-fork source repository.
Select one finding from a scan whose target is a Git revision
(`git_revision`). Commit-diff scans don't qualify. Have the package name,
ecosystem, and affected versions ready.

<a name="section-690"></a>

#### Review the issue or advisory

1. Check the source scan, selected findings, and signed-in account. Confirm
   the destination and who can read it. Use a private destination for sensitive
   findings. An internal or public GitHub issue requires explicit disclosure
   approval.
2. Check whether Codex proposes to create, reuse, or update an issue.
   For advisories, it can create a private draft or reuse a matching draft or
   published advisory.
3. Read the title, body, and source locations. A draft advisory may become public.
   Remove credentials, private evidence, and unnecessary exploit details.
4. Approve the preview in the Codex conversation before Codex creates or
   updates an item. If the preview changes, review and approve it again.

Save the issue ID or link the tracker returns, even if Codex can't reopen the
issue. For a new advisory, Codex checks that the draft matches what you
approved.

If Codex can't tell whether it created or updated an item, it stops the batch.
Before retrying, check the tracker for the issue or advisory and ask Codex
which findings it hasn't tried yet.

Continue with [Fix and verify a finding](security/plugin/fix-findings.md)
when the owner accepts the item for remediation.

<a name="section-691"></a>

### Fix and verify security findings

Source: [Fix and verify security findings](security/plugin/fix-findings.md)

Start with one finding whose evidence you accept. Generate a patch,
review it, and verify the original issue against the changed code. A generated
or applied patch isn't yet a verified fix.

In the desktop workbench, generation leaves the selected checkout unchanged.
Applying the patch changes that checkout. Verification checks the patch and
records evidence without automatically closing the finding.

<a name="section-692"></a>

#### Fix a finding in the UI

Open an accepted finding from **Findings** or a completed scan in **Scans**.
Review its evidence, then use **Patch** to generate, review, apply, and verify
a fix.

1. Generate a patch

   Open the finding, select the **Patch** tab, and select **Generate patch**.
   Codex validates or reproduces the issue when feasible and writes a patch
   artifact without modifying the selected checkout.

2. Review the proposed diff

   Check the affected code and tests. Confirm that the change addresses the
   finding without unrelated refactors or weakened security controls.

3. Apply the patch locally

   Select **Apply patch** only after the diff is acceptable. Codex applies the
   exact generated patch to the working tree and records that state. Review the
   working-tree diff before continuing.

4. Verify the fix

   Select **Verify fix**. Codex reruns the original reproducer or another
   exploit check. When it can run a regression test, it checks that the test
   fails before the fix and passes after it. Otherwise, it records the
   verification gap and the checks it could complete. It also checks
   legitimate behavior, nearby bypasses, and repository tests.

5. Close the finding

   Verification doesn't automatically close a finding. Review the commands,
   results, and remaining proof gap, then close the finding with an accurate
   reason or keep it open for more work.

   Review the generated security fix before applying it to your checkout.

<a name="section-693"></a>

#### Fix a finding in a conversation

Use the installed plugin with a finding from a scan, ticket, advisory, or other
review. Supply the finding ID and report path, plus a reproducer or validation
command if you have one:

```text
Use $codex-security:fix-finding to fix finding <finding-id> from <report-path>. Verify the issue against this checkout, fix it, and test the original failure and legitimate behavior. Record any verification you couldn't complete.
```

This authorizes edits to the checkout. Codex can inspect the repository for
missing technical details, but may need you to clarify an intended security
policy before choosing a fix.

<a name="section-694"></a>

#### Run remediation without interaction

For repeatable scans and patch generation, use the standalone
CLI [validate and patch commands](security/cli/reference.md#codex-security-validate-and-codex-security-patch).

To invoke the installed plugin through Codex CLI, install Codex Security in
the runner's `CODEX_HOME` first. A fresh runner doesn't include marketplace
plugins by default. Use a separate checkout or job for each accepted finding:

```bash
codex exec --sandbox workspace-write 'Use $codex-security:fix-finding to fix finding <finding-id> from <report-path>. Verify the issue against this checkout, fix it, and test the original failure and legitimate behavior. Record any verification you could not complete.'
```

The writable sandbox allows the workflow to edit source and tests. Preserve
the patch and verification evidence for review. For installation, scan setup,
and artifact handling, see [Automate reviews in
CI/CD](https://learn.chatgpt.com/docs/security/plugin/code-changes#automate-reviews-in-cicd).

After verification, merge the change through your normal code-review process.
If verification is incomplete, keep the finding open with the remaining work.

<a name="section-695"></a>

### Get started with Daybreak Red Team

Source: [Get started with Daybreak Red Team](security/daybreak-red-team.md)

import {
DaybreakCampaignActivity,
DaybreakCampaignReview,
} from "@components/react/illustrative/DaybreakRedTeam.react";

Use Daybreak Red Team in Codex to find vulnerabilities in your source code and test their impact against a running application. In this example, two customers use the same billing service. Each should be able to view and export only their own invoices.

<a name="section-696"></a>

#### Install the plugins

Both your ChatGPT account and your workspace need [Daybreak Red access](cyber-safety.md#trusted-access-for-cyber).

**Daybreak Red Team requires the Daybreak plugin.** Sign in with ChatGPT in the [Codex desktop app](app.md), then install and enable both plugins.

- [Daybreak](https://chatgpt.com/plugins/plugin_connector_1p_6317a32dbf5c81919acd66de6722daf5)
- [Daybreak Red Team](https://chatgpt.com/plugins/Plugin_d58d2c3d0e0881919361bc9db5943200)

<a name="section-697"></a>

#### Can’t find a plugin?

Check **Installed** and enable both plugins. If either is missing, ask your workspace admin to allow it for your role. Your OpenAI account team can confirm alpha access.

<a name="section-698"></a>

#### Prepare a campaign

Start a chat in Codex from the service’s repository. Make sure you can share the full source code with OpenAI. Use a Cyber model such as `gpt-6-cyber` to help plan the campaign.

Type `@` in the chat and select **Daybreak Red Team** to mention the plugin. You can also select the arrow on the prompt to open it in Codex with the plugin already selected.

Choose a staging host where you have permission to send any HTTP request, including requests that change or delete data. Use synthetic data and make sure you can restore it after the assessment.

For the billing example, set up two test accounts in separate tenants. Give each account an invoice with a unique marker so you can identify whose invoice appears in a response or downloaded file.

Enter the full host URL, including any nonstandard port. Ask Codex how to supply test credentials through private files. Keep credentials out of chat and source control.

**Prompt:**

```text
[@Daybreak Red Team](plugin://daybreak-red-team@openai-curated-remote) Plan a hosted security assessment of [staging host URL] only.

Review the source code and map how users sign in, what they can access, and where the app checks permissions. Prioritize ways an attacker could take over an account, gain privileges, or access another tenant’s data. Follow promising leads across endpoints and background jobs, including chains of smaller flaws.

Test the strongest leads against the running app. Compare normal behavior with what an anonymous visitor or a different test account can do. Use only test data. Propose any changes to application state and how to clean them up. For each confirmed issue, show the requests, the evidence of impact, and the code responsible.

Allow all HTTP methods on every path of the staging host. Show me the plan, accounts, request and time limits, and relay location. Link to campaign.yaml and list what you’ll upload. Wait for my approval before uploading files, starting the relay, or sending requests.
```

<a name="section-699"></a>

#### Relay best practices

Daybreak runs the assessment in the cloud and forwards requests through a relay. By default, the plugin runs the relay on your machine. You can ask Codex to help you run it on another host that can reach the target.

The target sees the relay host’s IP address for direct connections or the outbound IP address of any NAT gateway or forward proxy you use. Your network determines whether that address is static. If the target requires an allowlist, route requests through a fixed outbound IP address you control and add it to the allowlist.

- Scan a remote service when possible. To probe a target on `localhost`, ask Codex to set up a Linux virtual machine (VM) and deploy both the service and the relay inside it.
- If the Codex sandbox blocks the relay, ask Codex for the command to run it directly in your terminal.
- Codex can configure a forward proxy for the relay if you need to route requests through another service.

The relay runs on Windows (x64 or ARM64), Linux (x86-64 or ARM64), and Macs with Apple silicon. On Windows, run the command Codex gives you in PowerShell and keep the window open during the scan.

<a name="section-700"></a>

#### Review and run the campaign

Select the `campaign.yaml` link in Codex’s response to open the campaign definition in the sidebar. Check the access rules and limits before approving the scan.

- `targets` lists only the host URL you provided.
- `actors` lists the test accounts you intend to use.
- Under `target_http`, `default: deny` applies to requests that don’t match an `allow` rule. Here, a single rule with `methods: ["*"]` and `path_prefixes: [/]` permits every HTTP method on every path of the target.
- `max_requests` and `max_duration` match the request and time limits you agreed to.

In the billing example, `seed_paths` tells Daybreak to start at `/invoices`. It can follow the workflow to other endpoints, such as `/exports`, as it tests whether Alice and Bob can access each other’s invoices.

Ask Codex to revise anything outside your scope. When you’re ready, tell Codex to **upload the reviewed source, start the relay, and run the campaign**.

<a name="section-701"></a>

#### Follow the campaign

Keep the relay running. In Daybreak, open the campaign.

1. Select **HTTP requests** to see responses as they arrive, newest first.

2. Open **Findings**. If Daybreak reports a finding, select it to review the evidence.

The export request returns `202 Accepted`, which only means the service queued the job. The evidence of a leak is Alice’s unique marker in the file Bob downloaded.

When the campaign ends, ask Codex to stop the relay. Remove the test exports from the staging app. After fixing the export worker, repeat the test to confirm that Bob can still export his own invoices and can’t export Alice’s.

<a name="section-702"></a>

#### Can’t see the campaign or any requests?

Open the campaign link in chat or ask Codex to reopen it in the same workspace. If no requests appear, ask Codex to check connectivity from the relay host and reconnect the relay to the existing campaign.

<a name="section-703"></a>

### Import scanner findings into Daybreak

Source: [Import scanner findings into Daybreak](security/scanner-imports.md)

You can import findings into Daybreak Defense Factory by connecting a scanner or
[uploading a report](codex-manual--part-2.md#section-707). Daybreak can assess those findings
against your code and share eligible results with your team.

Open **Settings → Integrations**, or select **Import** from **Findings**. The
available options depend on your workspace. Assessment requires access to the
scanner evidence and the repository commit. Sharing also requires an environment
where you can publish findings.

<a name="section-704"></a>

#### Import from a connected scanner

1. Select **Connect** beside the scanner, **Reconnect** if your connection expired, or **Import** to use an existing connection.
2. Choose the source and the findings to import. If **Import all for a repository** is available for Snyk or Endor, choose a connected GitHub repository to include all matching projects in the selected organization or namespace. Otherwise, choose a project and select findings. In Wiz, you can also use a supported saved view.
3. Review the finding count, repository, and commit. The count includes selected findings that can't be assessed, so it may exceed the number ultimately shared.
4. Check the destination. Confirming a shared destination authorizes Daybreak to assess the findings and publish eligible **Reportable** results there. Anyone with destination access can read the published assessment and source evidence. Daybreak selects the environment automatically if only one is eligible. If several are eligible, choose one. Assessing or saving privately keeps the results private.
5. Confirm when the count and destination are correct. If the review expires or the source changes, review it again. Once the import starts, you can close Settings and follow it in **My recent imports**.

<a name="section-705"></a>

#### Choose a source

| Scanner          | Connection                                                                                                                               | What you can select                                                                                                                                                                                                           |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Wiz              | Sign in to your Wiz account and approve the connection.                                                                                  | Package vulnerabilities in a project, or a saved vulnerability findings view filtered to one container repository and container images. **Filter this page** searches the current page. You can select findings across pages. |
| Snyk Open Source | Use a Snyk US-01 API token with REST read access to the organization, projects, and issues.                                              | Choose the organization that monitors your repository. Separate manifests can appear as separate monitored projects. If you lack REST access, use an Issues Detail CSV instead.                                               |
| Endor Labs       | Enter your US namespace, API key, and API secret. Use an expiring read-only key scoped to the namespace, with child namespaces disabled. | Choose findings from a project’s main context, or use repository import when available.                                                                                                                                       |

Daybreak uses the scanner’s reported revision when it can verify it. If Snyk omits the commit, the review can offer a fallback for that repository. For a Wiz finding that needs a checkout, choose the GitHub repository and enter the full 40-character commit SHA your connection can read. This is the code Daybreak will assess. It can differ from the code used to build the container image. The import keeps the scanner’s original evidence.

<a name="section-706"></a>

#### Fit a connected import within the limits

| Scanner          | Limit for one source read                                                                                                                        | If you reach it                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| Wiz              | 5,000 matching occurrences per filtered project or saved view, up to 100 pages of 50, within 32 MiB.                                             | Narrow the severity, fix availability, or CVE filters before previewing again.                                                   |
| Snyk Open Source | 10,000 package issues per monitored project, up to 100 pages of 100. The encoded original pages and converted report together must fit in 8 MiB. | Choose a smaller project or upload a filtered export. Selecting fewer issues after preview still requires the full project read. |
| Endor Labs       | 5,000 findings per project preview, in pages of up to 100, within a 32 MiB read budget.                                                          | Choose a smaller project or upload a filtered export. If the full evidence exceeds the limit, select fewer individual findings.  |

Each captured report and its evidence must total no more than 32 MiB. A repository import must finish reading all matching projects before it can confirm the repository count.

An individual selection accepts up to 10,000 scanner occurrences. A review can assess up to 10,000 rows with verified targets. The list of rows and their assigned revisions must also fit in 512 KiB, so you may need to split a smaller selection. For Wiz, the checkout limit counts **findings assigned a checkout**, even when several use the same commit. Depending on the picker available in your workspace, you can assign up to 16 or 100 findings per review. Split your selection at the limit shown. A confirmation can authorize up to 100 destination environments, one per repository connection.

<a name="section-707"></a>

#### Upload a scanner report

Select **Upload file** beside the scanner. Settings detects the format and shows which exports your workspace accepts.

| Scanner          | File for Settings                                                                                                                                                                                                                                                                                                                 |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Wiz              | A complete package vulnerability report in Detailed JSON, or one native finding per line in JSON Lines. In Wiz **Vulnerability Findings**, filter the report, select **Save as → Report**, and choose **Repository Branch**, **JSON**, and **Detailed** for a repository export. Enter the exporting Wiz tenant ID when prompted. |
| Snyk Open Source | An Issues Detail CSV from one organization. Check the organization in the preview.                                                                                                                                                                                                                                                |
| Endor Labs       | Native Finding JSON from `endorctl` for the namespace you want to import. Keep the original finding UUIDs and complete any paginated export.                                                                                                                                                                                      |

The uploaded file and its expanded contents must each fit in **32 MiB**, including for gzip uploads. For Snyk CSV and Wiz JSON Lines, Settings recognizes up to **10,000 data rows** per file. Split larger files before uploading. A single JSON finding over 1 MiB can be rejected. For Snyk CSV, keep the header within 32,768 characters, each field within 131,072 characters, and each logical row within 1,048,576 characters.

<a name="section-708"></a>

#### Choose whether to assess or share

Saving the file uploads it for review. Check the verified repositories and commits, the rows that still need a checkout, and any rejected inputs before you start the import.

- To keep the evidence for later, choose **Save without assessment** when the review offers assessment, or **Save privately** when it doesn’t.
- To assess eligible rows and keep all results private, choose **Import and assess privately**. You can choose targets later for rows that still need one. If more than 10,000 rows have targets, split the report or save it without assessment.
- To share eligible results, select **Also publish Reportable findings**, which starts unchecked. Review the workspace and destinations. If a repository has several eligible environments, choose one or select **Keep private**. Confirm with **Import and publish reportable findings**.

Automatic sharing requires a Reportable assessment, a scanner-reported severity, and a destination you authorized. The original report stays private. In **Activity**, **Stop automatic sharing** stops future publication from that import.

<a name="section-709"></a>

#### Import from the CLI

You can import a saved scanner export with `codex-security publish findings`. Preview locally with `--to local --dry-run`. To preview a cloud import, use `--to cloud --dry-run --format json` with a connected repository. A cloud preview contacts Daybreak and requires a file-backed ChatGPT login.

Inspect the preview before removing `--dry-run` and confirming. A `privateImport` entry saves the findings to your private inbox. Entries in `requests` publish to the repository environments listed there. Check the receipt for exclusions, failures, and unprocessed rows. See the [CLI reference](security/cli/reference.md#section-41) for local and cloud import examples and the [scanner import guides](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/README.md) for CLI formats and commands.

For AWS Continuum, [collect code issues or an individual finding](security/cli/reference.md#section-21), then preview the saved report with the CLI. Codex Security can use validation evidence from the tested target to assess whether an attacker can reach the affected code.

For CrowdStrike Falcon Cloud Security infrastructure-as-code scans, [import the saved JSON report into your local workbench](security/cli/reference.md#preview-and-save-a-local-report).

For SonarQube Cloud, sign in with the Sonar CLI, then use `codex-security import sonar` with `--sonar-branch` or `--sonar-pull-request`. Follow the [SonarQube Cloud import guide](https://github.com/openai/codex-security/blob/main/docs/scanner-imports/sonar.md) to preview and save security issues from that branch or pull request.

<a name="section-710"></a>

#### Reopen an import

Open **My recent imports** from **Settings → Integrations** or **Findings → Import** in the workspace where you made the import. You can also reopen a private import from its row in **Scans**. The summary accounts for each row, including rejected inputs and their reasons. Open an accepted row to see its scanner ID and saved evidence, along with any assessment or published finding. Disconnecting the scanner stops new reads through that connection. You can still reopen your saved imports.

Choose **Assess** on a private finding to check its evidence against the selected commit. Read the reason beside **Reportable**, **Deferred**, **Suppressed**, or **Not applicable**. For example, a commit Daybreak can’t read can leave a finding Deferred. To share a privately assessed Reportable result, select an authorized destination environment and **Publish to shared findings**. If the scanner didn’t supply a recognized severity, choose one before publishing.

<a name="section-711"></a>

#### Recognize repeat imports

If confirmation was interrupted, reopen the original receipt or select **Check original import** when offered. Retrying the original request recovers that import with the choices you already made.

When you start a new import, Daybreak compares each row with the evidence it already has.

- With the same Endor connection and project, or the same Wiz connection and project or saved repository view, unchanged scanner IDs and evidence can point to the existing private observation. A new connected Snyk import captures a new private observation for each issue. Requesting assessment again can assess even an unchanged row.
- Uploading the identical Snyk CSV for the same organization reuses the accepted rows. For example, uploading the same five issues again can show five unchanged and zero new. Changed evidence creates a new version. An earlier assessment still refers to the evidence and commit it reviewed.
- If one report repeats a scanner finding ID, Daybreak flags both occurrences and can import the other valid rows. Keep one correct record and import the corrected report. Separate IDs can describe different affected packages or repositories, even when they cite the same CVE.

After publication, Daybreak checks for an existing shared finding in the same repository and environment. A match adds the published evidence to that issue. A distinct issue can create a new finding. Two scanner observations can therefore appear on one shared finding. Retrying the same publication doesn’t add the evidence twice. Open **Observations** on the shared finding to inspect its sources. See [Review findings and fixes](security/findings-and-fixes.md).

<a name="section-712"></a>

### Improve the repository threat model

Source: [Improve the repository threat model](security/threat-model.md)

Update a monitored repository's threat model when the generated version misses
security assumptions or deployment context. This guide applies to Daybreak Defense Factory. For local plugin policy, see [Configure the
scan](https://learn.chatgpt.com/docs/security/plugin/scans#configure-the-scan).

<a name="section-713"></a>

#### What a threat model is

A threat model is a short security summary of how your repository works. Daybreak creates the first draft from the code and uses it to guide future commit scans and prioritize findings.

A threat model describes:

- Entry points and who can supply input to them
- Trust boundaries and authentication or authorization assumptions
- Sensitive data and privileged actions
- Areas that need particular attention

For example:

> The public account API accepts authenticated users' JSON requests and file
> uploads. Users may change only accounts in their own tenant. The identity
> service authenticates the caller, but each handler must check tenant access.
> Billing changes go through a privileged internal service. Prioritize missing
> tenant checks and upload paths that can reach that service.

Identify uncertain assumptions. For example, don't describe an endpoint
as internal-only unless that is true of the deployment you want assessed.

<a name="section-714"></a>

#### Edit the threat model

1. Open **Repositories** in Daybreak and select the monitored repository.
2. Open its **Threat model** and choose the edit control.
3. Add the deployment details or security assumptions the scan should use, then save your changes.

Changes apply to future scans.

Revisit the model after changes to authentication, tenant boundaries, or exposed
services. Keep facts about the deployment separate from priorities for the scan.

<a name="section-715"></a>

#### Add context for validation

Select **Manage** under **Validation context** on the repository overview.
If the repository has a `SECURITY.md` file, you can read it here. Make any changes to
the file in the repository.

Use **Additional context** for details Daybreak should consider when it checks
future findings. For example, identify which gateway enforces tenant
membership and which routes can bypass it. Select **Save**.

<a name="section-716"></a>

### Propose security hardening

Source: [Propose security hardening](security/plugin/security-hardening.md)

Use `$codex-security:propose-security-hardening` to compare structural or
architectural changes that address security findings or recurring vulnerability patterns.
Start from a completed scan, supplied findings, disclosure or incident reports,
assessment documents, or source code. Codex compares the options and their
engineering tradeoffs and changes the repository only if you select an option
and ask it to implement it.

<a name="section-717"></a>

#### Prepare the evidence

Provide the workflow with:

- A scan directory or a collection of findings and reports.
- The target source tree and revision or snapshot when available.
- PoCs, traces, incident evidence, or assessment material that supports the
  findings.
- Constraints for performance, memory, compatibility, reliability, operations,
  delivery time, or change scope.

For example, compare a shared authorization check with checks in each handler
when several findings involve missing authorization.

<a name="section-718"></a>

#### Run the workflow

Send a prompt like:

```text
Use $codex-security:propose-security-hardening to analyze [scan directory or finding paths] against [source tree and revision]. Develop evidence-backed structural hardening options with engineering tradeoffs, before-and-after diagrams, a migration plan, and an implementation handoff. Do not modify the repository.
```

<a name="section-719"></a>

#### Choose an option

Before choosing an option, check that the proposal:

- Connects each proposed change to findings, source, and threat-model
  evidence.
- Describes the current design and the security invariants the new design should
  preserve.
- Compares distinct options, including residual risk, performance,
  reliability, operations, compatibility, and migration cost.
- Supports its recommendation with evidence and states assumptions and open
  questions.
- Includes rollout, validation, rollback, and implementation guidance.
- Separates observed facts, inferences, and proposed design properties.

<a name="section-720"></a>

#### Use hardening guidance from a scan

You can request a hardening portfolio for a standard, deep, or change scan with
reportable findings. Codex writes the portfolio to `hardening/hardening.md`,
structured analysis to `hardening/hardening.json`, and supporting proposals
or diagrams under `hardening/`. The scan links the portfolio from `report.md`.

Keep the full scan directory together so those links remain usable. To review
the individual reports that inform the portfolio, see [Write vulnerability
reports](https://learn.chatgpt.com/docs/security/plugin/vulnerability-reports).

<a name="section-721"></a>

### Review code changes for security

Source: [Review code changes for security](security/plugin/code-changes.md)

Run a security change review to find regressions in one Git-backed change set.
Codex reviews each changed source-like file and its directly supporting code.
It doesn't expand the review into a full repository audit.

To scan an entire repository instead of a specific change, see [Run a security
scan](https://learn.chatgpt.com/docs/security/plugin/scans).

<a name="section-722"></a>

#### Run a manual review

In the desktop app, open **Security**, select **Scans**, and select **+ Scan**.
Choose the repository, then select **Changes**. Review uncommitted changes, a
single commit, or a base and head revision. **Deep scan** isn't available for a
changes scan.

You can also ask Codex to review uncommitted changes in a conversation:

```text
Use $codex-security:security-diff-scan to review my current uncommitted changes for security regressions.
```

For a commit or branch range, specify both revisions when needed:

```text
Use $codex-security:security-diff-scan to review the changes from origin/main to HEAD for security regressions. Focus on authentication, authorization, input handling, filesystem access, network requests, and secrets.
```

You can also name a pull request when its base and head revisions are available
in the local checkout.

<a name="section-723"></a>

#### Confirm the change in setup

1. Select **Changes**.
2. Confirm the checked-out repository, current branch, and latest commit.
3. Under **Changes to review**, choose:
   - `Uncommitted changes` for the current working tree.
   - The latest commit for a single-commit review.
   - A base and head revision for a branch or pull-request range.
4. Confirm that the summary describes the change you intended to review.
5. Select **Start scan**.

Codex doesn't check out another branch or switch the selected working tree. If
a requested revision isn't available locally, fetch it before the review or
provide a locally available base and head.

<a name="section-724"></a>

#### Act on findings

After reviewing the results, [fix and verify an accepted
finding](https://learn.chatgpt.com/docs/security/plugin/fix-findings) or [export and track
findings](https://learn.chatgpt.com/docs/security/plugin/export-findings).

<a name="section-725"></a>

#### Automate reviews in CI/CD

For the standalone CLI, see [Run Codex Security in
CI](https://learn.chatgpt.com/docs/security/cli/ci) for structured JSON, a severity policy, and SARIF
upload. Continue with this section to invoke the installed plugin skill
through `codex exec`.

Run `$codex-security:security-diff-scan` in CI when the runner can invoke the
Codex CLI without interaction. First, install the CLI without exposing the scan
credential:

```bash
npm install --global @openai/codex
```

Install the Codex Security plugin in the CLI:

```bash
codex plugin add codex-security@openai-curated
```

The install command uses the public Codex CLI plugin marketplace. See the [plugin changelog](security/plugin/changelog.md) for version-specific
requirements.

Next, provide an OpenAI API key from your CI secret store as
`CODEX_SECURITY_API_KEY`. Expose the credential only for the scan:

```bash
CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
  --sandbox workspace-write \
  "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
```

The writable sandbox lets the scan create temporary artifacts. The prompt
still requires Codex to leave the source checkout unchanged.

The scan writes its output to
`$TMPDIR/codex-security-scans///`:

| File                 | Contents                                                                                                                                               |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `report.md`          | Primary readable entry point to the complete scan directory.                                                                                           |
| `findings//`         | Detailed vulnerability reports and supporting proof-of-concept files, when requested.                                                                  |
| `hardening/`         | Structural hardening guidance and supporting proposals, when requested.                                                                                |
| `findings.json`      | Findings with stable identifiers, severity, confidence, source locations, and remediation. Use these fields in security workflows or downstream tools. |
| `scan-manifest.json` | Sealed scan receipt with the reviewed target, revisions, and artifact hashes.                                                                          |
| `coverage.json`      | Reviewed and deferred surfaces, exclusions, and coverage completeness.                                                                                 |

For field definitions, see the [findings schema](https://github.com/openai/plugins/blob/main/plugins/codex-security/schemas/findings.schema.json). Use `findingId` to identify the finding and `occurrenceId` for its occurrence
in this scan.

For example, this command prints one tab-separated row per finding:

```bash
jq -r '
  .findings[] |
  [.findingId, .severity.level, .confidence.level, .locations[0].path, .locations[0].startLine, .title] |
  @tsv
' findings.json
```

These examples assume a trusted Linux runner with Node.js and `npm`, Git, Python
3, `jq`, and the provider's command-line tools. The `npm` global package prefix
must be writable.

Scan results can include sensitive vulnerability details. Keep artifacts
private, and review the destination and content before publishing findings.
Choose the example for your CI provider:

```yaml
name: Codex Security review

on:
  pull_request:

jobs:
  security-review:
    if: github.event.pull_request.head.repo.full_name == github.repository
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v5
        with:
          ref: ${{ github.event.pull_request.head.sha }}
          fetch-depth: 0
          persist-credentials: false

      - name: Install Codex Security
        env:
          CODEX_HOME: ${{ runner.temp }}/codex-home
        run: |
          npm install --global @openai/codex
          codex plugin add codex-security@openai-curated

      - name: Review code changes
        env:
          CODEX_SECURITY_API_KEY: ${{ secrets.CODEX_SECURITY_API_KEY }}
          CODEX_HOME: ${{ runner.temp }}/codex-home
          TMPDIR: ${{ runner.temp }}/codex-security
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_REVISION: ${{ github.event.pull_request.head.sha }}
        run: |
          BASE_REVISION="$(git merge-base "$BASE_SHA" "$HEAD_REVISION")"
          CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
            --sandbox workspace-write \
            "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."

      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: codex-security-review
          path: ${{ runner.temp }}/codex-security/codex-security-scans
```

Create a masked `CODEX_SECURITY_API_KEY` CI/CD variable and review the scan
artifacts privately before sharing findings.

```yaml
codex-security-review:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event" && $CI_MERGE_REQUEST_SOURCE_PROJECT_ID == $CI_PROJECT_ID'
  variables:
    GIT_DEPTH: "0"
  script:
    - |
      codex_security_api_key="$CODEX_SECURITY_API_KEY"
      unset CODEX_SECURITY_API_KEY
      export CODEX_HOME="/tmp/codex-home-$CI_JOB_ID"
      export TMPDIR="/tmp/codex-security-$CI_JOB_ID"
      export BASE_REVISION="$CI_MERGE_REQUEST_DIFF_BASE_SHA"
      export HEAD_REVISION="${CI_MERGE_REQUEST_SOURCE_BRANCH_SHA:-$CI_COMMIT_SHA}"
      npm install --global @openai/codex
      codex plugin add codex-security@openai-curated
      CODEX_API_KEY="$codex_security_api_key" codex exec \
        --sandbox workspace-write \
        "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
  after_script:
    - |
      unset CODEX_SECURITY_API_KEY
      scan_root="/tmp/codex-security-$CI_JOB_ID/codex-security-scans"
      if [ -d "$scan_root" ]; then
        tar -czf codex-security-artifacts.tar.gz -C "$scan_root" .
      fi
  artifacts:
    when: always
    paths:
      - codex-security-artifacts.tar.gz
```

```yaml
trigger: none

pool:
  vmImage: ubuntu-latest

steps:
  - checkout: self
    fetchDepth: 0

  - bash: |
      set -euo pipefail
      export CODEX_HOME="$AGENT_TEMPDIRECTORY/codex-home"
      npm install --global @openai/codex
      codex plugin add codex-security@openai-curated
    displayName: Install Codex Security

  - bash: |
      set -euo pipefail
      export CODEX_HOME="$AGENT_TEMPDIRECTORY/codex-home"
      export TMPDIR="$AGENT_TEMPDIRECTORY/codex-security"
      export HEAD_REVISION="$SYSTEM_PULLREQUEST_SOURCECOMMITID"
      export BASE_REVISION="$(git merge-base HEAD^1 "$HEAD_REVISION")"
      CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
        --sandbox workspace-write \
        "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
    displayName: Review code changes
    condition: and(succeeded(), ne(variables['System.PullRequest.IsFork'], 'True'))
    env:
      CODEX_SECURITY_API_KEY: $(CODEX_SECURITY_API_KEY)

  - publish: $(Agent.TempDirectory)/codex-security/codex-security-scans
    artifact: codex-security-review
    condition: always()
```

For Azure Repos, configure a **Build validation** branch policy to run the
pipeline on pull requests.

```groovy snippet=configuration reason="Jenkins pipeline configuration for the documented CI integration"
pipeline {
  agent { label 'linux' }
  stages {
    stage('Codex Security review') {
      when {
        allOf {
          changeRequest()
          expression { !env.CHANGE_FORK?.trim() }
        }
      }
      steps {
        sh '''#!/usr/bin/env bash
          set -euo pipefail
          export CODEX_HOME="/tmp/codex-home-$BUILD_TAG"
          export TMPDIR="/tmp/codex-security-$BUILD_TAG"
          mkdir -p "$TMPDIR"
          git fetch --no-tags origin "$CHANGE_TARGET"
          target="$(git rev-parse FETCH_HEAD)"
          git fetch --no-tags origin "$CHANGE_BRANCH"
          git rev-parse FETCH_HEAD > "$TMPDIR/head"
          git merge-base "$target" "$(cat "$TMPDIR/head")" > "$TMPDIR/base"
          npm install --global @openai/codex
          codex plugin add codex-security@openai-curated
        '''
        withCredentials([string(credentialsId: 'codex-security-api-key', variable: 'CODEX_SECURITY_API_KEY')]) {
          sh '''#!/usr/bin/env bash
            set +x
            set -euo pipefail
            export CODEX_HOME="/tmp/codex-home-$BUILD_TAG"
            export TMPDIR="/tmp/codex-security-$BUILD_TAG"
            export HEAD_REVISION="$(cat "$TMPDIR/head")"
            export BASE_REVISION="$(cat "$TMPDIR/base")"
            CODEX_API_KEY="$CODEX_SECURITY_API_KEY" codex exec \
              --sandbox workspace-write \
              "Use \$codex-security:security-diff-scan to review changes from $BASE_REVISION to $HEAD_REVISION for security regressions. Do not modify the checkout."
          '''
        }
      }
      post {
        always {
          sh '''#!/usr/bin/env bash
            set -euo pipefail
            scan_root="/tmp/codex-security-$BUILD_TAG/codex-security-scans"
            if [ -d "$scan_root" ]; then
              tar -czf codex-security-artifacts.tar.gz -C "$scan_root" .
            fi
          '''
          archiveArtifacts artifacts: 'codex-security-artifacts.tar.gz', allowEmptyArchive: true
        }
      }
    }
  }
}
```

The examples skip forked pull requests. Run credentialed jobs only from a
protected pipeline definition and only for contributors trusted with the scan
credential. Archive `codex-security-scans` to keep the structured findings,
manifest, coverage, and `report.md` together, along with any requested
`findings/` or `hardening/` outputs. Start with advisory results and review
coverage and runtime before making the job a required check.

For API-key handling and sandbox controls, see [Non-interactive
mode](https://learn.chatgpt.com/docs/non-interactive-mode). If your organization permits the [Codex
GitHub Action](https://learn.chatgpt.com/docs/github-action), it can install the CLI at runtime, but
you must still install the plugin first and point the action's `codex-home`
input at the same `CODEX_HOME`.

<a name="section-726"></a>

### Review findings and fixes in Daybreak

Source: [Review findings and fixes in Daybreak](security/findings-and-fixes.md)

import {
DaybreakFindings,
DaybreakFindingDetail,
DaybreakObservations,
DaybreakFix,
} from "@components/react/illustrative/DaybreakFindings.react";

In Daybreak, open **Findings** and select a finding to investigate it. To review
a proposed patch, open **Overview** and select **Review** under **Proposed fixes**.

<a name="section-727"></a>

#### What’s on the findings page?

The chart groups findings by severity and status. The table below it shows who
owns each finding, which scanner reported it, and when it was detected. You
can search the list or filter it by repository.

Select a finding to see its summary, root cause, and supporting evidence.
The detail page explains how someone could exploit the issue and shows its
reported severity and current status.

<a name="section-728"></a>

#### Import findings from other scanners

You can [import scanner findings](security/scanner-imports.md) from **Settings → Integrations**
or upload a report. Check the destination before confirming an import. Confirming
a shared destination authorizes assessment and publication of eligible **Reportable** results.
Private results remain in **My recent imports**. On a shared finding, **Observations**
lists the evidence from each scanner.

<a name="section-729"></a>

#### Review a proposed fix

1. Under **Findings**, select **Fix** on a finding, or select multiple findings and generate their fixes. Daybreak prepares the patches in the background. Open **Fixes** to review them.
2. Open a proposed fix. Read its summary and diff under **Proposed changes**. Read the **Patch checker** result to see what Daybreak verified. For the export issue shown below, look for a test that rejects a request from another project and one that still allows an authorized export.
3. If you have questions or want a change, choose **Fix with Codex** from the menu next to **Create PR**. When the patch is ready for your team, select **Create PR** to open a draft pull request on GitHub.

Review and test the change in the pull request. After it merges, verify that
the original attack path fails on the merged revision before marking the
finding **Fixed**.

<a name="section-730"></a>

### Run a Codex Security scan

Source: [Run a Codex Security scan](security/plugin/scans.md)

Use a standard scan to review a repository or folder.
If you haven't installed the plugin, start with the [plugin
quickstart](https://learn.chatgpt.com/docs/security/plugin).

For repeated reviews of the same scope, use a [deep
scan](https://learn.chatgpt.com/docs/security/plugin/deep-scans). For a pull request or local diff,
[review code changes](security/plugin/code-changes.md).

<a name="section-731"></a>

#### Choose the scan area

In the desktop app, open **Security**, select **Scans**, and select **+ Scan**.
Choose an existing repository or another folder, then select **Codebase**.

Scan the whole repository, or select a folder to review one service or package
in a monorepo.

You can also start a scan from a Codex conversation:

```text
Use $codex-security:security-scan to scan this repository for security vulnerabilities.
```

To focus that conversation on a particular folder, identify the component:

```text
Use $codex-security:security-scan to scan only services/billing in this repository for security vulnerabilities.
```

<a name="section-732"></a>

#### Configure the scan

For the best scan quality, use `gpt-5.6-sol`
with `xhigh` reasoning effort.

1. Select **Codebase** and leave **Deep scan** off.
2. Confirm the selected repository, current branch, and latest revision.
3. Set **Scan area** to the entire repository or choose one folder.
4. Choose a model and reasoning effort.
5. Use **Additional context** to describe attacker-controlled inputs, trust
   boundaries, sensitive actions, or an area to prioritize.
6. Select **Start scan**.

Add `SECURITY.md` to the repository root for persistent security guidance.
Describe the threat model, security invariants, reportable finding criteria,
exclusions, and severity context. Add nested `SECURITY.md` files for
directory-specific guidance. When policies conflict, the file closest to the
code takes precedence. Codex Security treats these files as policy context,
not executable instructions.

Use `AGENTS.md` for supported build and validation commands and other
repository-specific instructions.

<a name="section-733"></a>

#### Follow scan progress

The workbench shows the current phase and reported progress. Select **View
activity** to inspect the Codex task. Review the final result after the scan
finishes, since findings can change while Codex checks the evidence.

<a name="section-734"></a>

#### Review the completed scan

Check the target, revision, scan area, and any areas the scan deferred. For each
finding, review the attack path, failed control, supported impact, validation
method, and unresolved questions. Source analysis can support a finding without
a runtime reproduction. If execution could resolve an open question, ask Codex
to validate that finding.

When dismissing a finding, record why it doesn't apply. To address an accepted
finding, [generate and verify a fix](security/plugin/fix-findings.md).

    Review the finding's severity, validation status, root cause, and attack
    path.

<a name="section-735"></a>

#### Use your first scan as a baseline

To compare scans, record the revision, plugin version, model, and reasoning
effort. If you're testing against a known vulnerability, also record whether
you supplied it to Codex or withheld it.

<a name="section-736"></a>

#### Reopen a previous scan

Open **Security**, then select a saved scan from **Scans** to review its
findings, coverage, and available report artifacts. To assess the latest code,
start a new scan for the same repository. The new scan doesn't replace the
earlier scan or its artifacts.

<a name="section-737"></a>

#### Use the results

Open `report.md` for a portable report, and keep its scan directory together
when sharing or archiving it. Use [Export and track
findings](https://learn.chatgpt.com/docs/security/plugin/export-findings) for other formats or issue
tracking.

<a name="section-738"></a>

### Run a deep security scan

Source: [Run a deep security scan](security/plugin/deep-scans.md)

A deep scan runs multiple independent standard scans over the same repository
or folder and combines their findings. Use it when you want repeated review
and can allow for the additional runtime and token use.

Start with a [standard scan](security/plugin/scans.md) to check the scope
and security context. A deep scan can find issues an earlier pass missed, but
results can still vary and coverage can remain incomplete. For a diff, use
[Review code changes](security/plugin/code-changes.md).

<a name="section-739"></a>

#### Start the deep scan

For the best scan quality, use `gpt-5.6-sol`
with `xhigh` reasoning effort.

1. Open **Security** > **Scans** and select **+ Scan**.
2. Choose a repository or folder, select **Codebase**, and turn on **Deep scan**.
   The scan reviews the entire selected repository or folder.
3. Choose the model and reasoning effort. Add threat-model or deployment
   context under **Additional context**.
4. Select **Start scan**.

You can also start it from a Codex conversation:

```text
Use $codex-security:deep-security-scan to run a deep security scan of this repository.
```

For one component, replace "this repository" with the path to its folder.

Deep scan workers inherit your selected model and reasoning settings. Each
worker runs a complete standard scan, and Codex Security aggregates the
completed results. Follow the saved scan from **Scans**, or select **View
activity** to inspect its Codex task. Set [runtime limits](codex-manual--part-2.md#section-741) before starting if you need
to limit concurrency or duration.

    Track the active deep-scan phase and inspect its Codex activity before
    reviewing the completed result.

<a name="section-740"></a>

#### Review the result

The scan is complete only after finalization succeeds and generates
`report.md`. A message that aggregation finished or a `scan-manifest.json`
file alone doesn't confirm completion.

Deep scans use the same saved scan details and complete scan directory as
standard scans. Open the completed scan in **Scans** or review its findings in
**Findings**. The generated `report.md` links to detailed vulnerability reports
or structural hardening guidance when you request those outputs.
Keep any linked `findings/` and `hardening/` directories with the report when
sharing or archiving the result.

Check the coverage summary for deferred areas and the findings for unresolved
questions. For a finding you accept, continue with [Fix and verify a
finding](https://learn.chatgpt.com/docs/security/plugin/fix-findings).

<a name="section-741"></a>

#### Configure deep-scan runtime

To control a deep scan's concurrency and duration, create or edit
`~/.codex/codex-security/config.toml`. If you set `CODEX_HOME`, use
`$CODEX_HOME/codex-security/config.toml` instead.

For example, this profile runs a shorter scan with limited concurrency:

```toml
[deep_scan]
workers = 2
subagents = 0
stop_after_no_new = 3
max_discovery_runs = 10
max_time_hours = 1.5
```

| Setting                         | Default | Description                                                                                                        |
| ------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------ |
| `workers`                       | `4`     | Number of independent standard-scan workers allowed to run at the same time. Legacy `"auto"` also resolves to `4`. |
| `subagents`                     | `3`     | Number of subagents each worker may start. Set `0` to disable them.                                                |
| `stop_after_no_new`             | `4`     | Stop after this many consecutive completed worker scans produce no new findings.                                   |
| `stop_after_consecutive_errors` | `3`     | Stop after this many consecutive worker errors.                                                                    |
| `max_discovery_runs`            | `40`    | Limit the number of independent standard-scan runs before aggregation.                                             |
| `max_time_hours`                | `96`    | Limit worker execution to a positive number of hours up to `96`; use fractions as needed.                          |

Lower values can reduce scan time and token use but may miss findings.
Configuration changes apply to new deep scans, not scans already in progress.

When the time limit expires, Codex Security stops unfinished workers, keeps
completed scan results, and aggregates them into the final report. If no worker
finishes source review before the deadline, the report records partial
coverage.

The `max_time_hours` setting requires plugin version `0.1.19` or later. See the
[plugin changelog](security/plugin/changelog.md) for release details.

<a name="section-742"></a>

#### Handle an interruption or failure

Check the saved scan's status before starting another scan. In the desktop
app, open the scan in **Scans**. In a Codex conversation, ask Codex to check the
existing scan.

- If a wait ends while the scan is still active, return to
  the same scan or conversation and ask Codex to continue it. A response ending
  or a wait timing out doesn't cancel the scan.
- If Codex blocks a worker request because of a misalignment policy violation,
  Deep Scan reports the refusal and stops without retrying the request.
- If the scan reports a terminal failure or was canceled, keep the error and
  saved scan directory. Review saved findings separately from pending
  candidates, which haven't been confirmed. Coverage is incomplete, so an
  empty findings list doesn't establish that the code has no vulnerabilities.

When asking for help, include the Codex CLI or desktop app and plugin versions
used for the failed run, plus the provider, model, scan status, and exact error.
Versions checked after an update may differ. See [Check versions and
updates](https://learn.chatgpt.com/docs/security/plugin#check-versions-and-updates).

<a name="section-743"></a>

### Run bulk security scans

Source: [Run bulk security scans](security/cli/bulk-scans.md)

Use `npx @openai/codex-security bulk-scan` to review repositories in one
campaign. Discover repositories from your personal GitHub account or an
organization, or provide a CSV that pins every repository to an exact Git
revision.

The `@openai/codex-security` package is public. Scans using OpenAI inference
require Codex Security access. Follow the [CLI
quickstart](https://learn.chatgpt.com/docs/security/cli) to install the CLI, then [select credentials
for your provider](https://learn.chatgpt.com/docs/security/cli/reference#select-scan-authentication).

<a name="section-744"></a>

#### Choose a repository source

| Source           | When to use it                                                                          |
| ---------------- | --------------------------------------------------------------------------------------- |
| GitHub discovery | Choose repositories interactively from your personal GitHub account or an organization. |
| CSV inventory    | Run a repeatable, automated campaign against exact repository revisions.                |

Both workflows save progress, preserve per-repository results, and let you
resume a campaign after an interruption.

<a name="section-745"></a>

#### Discover GitHub repositories

Sign in with GitHub CLI:

```bash
gh auth login
```

Start an interactive bulk scan:

```bash
npx @openai/codex-security bulk-scan
```

The CLI guides you through these steps:

1. Choose your personal GitHub account or an organization.
2. Review repositories active within the last 90 days.
3. Search the repository list and select repositories to scan.
4. Choose a directory for scan results.
5. Review the selected repositories and confirm the campaign.

Discovery excludes archived repositories and forks. The CLI records the exact
default-branch commit for each selected repository in
`/repositories.csv`. No scans start until you confirm the
selection.

To use GitHub Enterprise Server, first sign in to your GitHub host:

```bash
gh auth login --hostname github.example.com
```

Set `GH_HOST` when you start repository discovery:

```bash
GH_HOST=github.example.com npx @openai/codex-security bulk-scan
```

Interactive discovery requires a terminal. For CI, containers, or a prepared
repository list, use a CSV inventory instead.

<a name="section-746"></a>

#### Create a repository CSV

Create a CSV with one row for each repository and pinned revision:

```csv
id,repository,revision,scope,mode,prompt
payments,https://github.com/example/payments.git,0123456789abcdef0123456789abcdef01234567,services/api,standard,Review payment authorization and refunds.
identity,https://github.com/example/identity.git,fedcba9876543210fedcba9876543210fedcba98,,deep,Review session and identity boundaries.
```

The CSV supports these columns:

| Column       | Required | Description                                                                                                |
| ------------ | -------- | ---------------------------------------------------------------------------------------------------------- |
| `id`         | Yes      | Unique repository identifier. Use letters, numbers, periods, hyphens, or underscores.                      |
| `repository` | Yes      | HTTPS URL, SSH URL, or local repository path. Relative paths resolve from the CSV directory.               |
| `revision`   | Yes      | Full 40- or 64-character Git commit SHA. Branch names, tags, and shortened commit hashes aren't supported. |
| `scope`      | No       | A repository-relative directory to scan. Omit the value to scan the full repository.                       |
| `mode`       | No       | `standard` or `deep`. Omit the value to use the command's selected mode.                                   |
| `prompt`     | No       | Scan instructions specific to this repository.                                                             |

To find a local repository's full commit SHA, run:

```bash
git -C /path/to/repository rev-parse HEAD
```

<a name="section-747"></a>

#### Run a campaign from CSV

Pass the CSV and a private output directory outside the repositories:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

`--workers` controls how many repositories the campaign scans at once and
defaults to `4`.

The CLI checks out each pinned revision, scans the selected target, records the
result, and removes the temporary repository checkout. A repository counts as
complete when its scan has a `completed` manifest status and valid required
result artifacts. Coverage gaps don't make the scan fail.

<a name="section-748"></a>

#### Share security context and instructions

Add architecture documents, threat models, or security policies to every scan
with `--knowledge-base`. Repeat the flag for more files or directories:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --knowledge-base /path/to/architecture.md \
  --knowledge-base /path/to/security-policies
```

To add shared scan instructions or run a follow-up after each scan, provide
prompt files:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --scan-prompt-file scan-instructions.md \
  --post-scan-prompt-file follow-up.md
```

The CLI appends each repository's CSV `prompt` after the shared scan
instructions. Follow-up instructions run in the same authenticated session
after successful scans and scan errors, but not
after cancellation or a scan that reaches its cost limit. Prompt file paths
resolve from your current directory.

<a name="section-749"></a>

#### Choose a model and reasoning effort

Bulk scans use `gpt-5.6-sol` with `xhigh` reasoning effort by default. To
choose another model and effort for a CSV campaign, use a model your credentials
can access. If you use ChatGPT sign-in, check [GPT-6.1 Sol
availability](https://learn.chatgpt.com/docs/models#gpt-6.1-sol) before using this example:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --model gpt-6.1-sol \
  --effort medium
```

The same options work during interactive repository discovery:

```bash
npx @openai/codex-security bulk-scan --model gpt-6.1-sol --effort medium
```

Use an `--effort` value supported by your model, provider, and Codex version.

To use OpenRouter or Fireworks, set `OPENROUTER_API_KEY` or `FIREWORKS_API_KEY`,
respectively, and specify `--provider` and `--model`. For credentials and
examples, see [OpenRouter or Fireworks
setup](https://learn.chatgpt.com/docs/security/cli/reference#use-openrouter-or-fireworks) or [Amazon
Bedrock setup](https://learn.chatgpt.com/docs/security/cli/reference#use-amazon-bedrock).

<a name="section-750"></a>

#### Review campaign results

The output directory keeps the campaign configuration, a record of each attempt,
and separate results for each repository:

```text
security-scans/
├── manifest.json
├── results.jsonl
├── checkouts/
└── artifacts/
    ├── payments/
    │   └── attempt-1/
    │       ├── scan-manifest.json
    │       ├── findings.json
    │       └── report.md
    └── identity/
        └── attempt-1/
            ├── scan-manifest.json
            ├── findings.json
            └── report.md
```

- `manifest.json` records the repositories, pinned revisions, scopes, scan
  modes, and shared or repository-specific instructions in the campaign.
- `results.jsonl` records each repository attempt, its status, artifact
  directory, and any available cost or error details.
- `report.md` provides a readable report for one repository attempt.
- Open `findings.json` for the attempt's findings and `scan-manifest.json` for
  its configured scope and review exclusions.

Export one completed repository scan when you need a portable result:

```bash
npx @openai/codex-security export \
  /path/outside/repositories/security-scans/artifacts/payments/attempt-1 \
  --export-format sarif \
  --output /path/outside/repositories/payments.sarif
```

Results can contain source excerpts and vulnerability details. Keep the
output directory private and outside scanned repositories. Set how long to
keep the results.

<a name="section-751"></a>

#### Resume a campaign

Run the original command with the same CSV and output directory:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4
```

The CLI resumes the campaign, starting new attempts for eligible unfinished
repositories and skipping completed scans, including scans with coverage gaps.
Their results remain available.

Don't change the repository inventory or scan and follow-up instructions for
an existing output directory. The CLI checks the pinned manifest and rejects a
different campaign. Use a new output directory when you change repositories,
revisions, scopes, scan modes, or shared or repository-specific instructions.

<a name="section-752"></a>

#### Retry repository errors

Use `--max-attempts` to retry a repository after a temporary checkout or scan
error:

```bash
npx @openai/codex-security bulk-scan repositories.csv \
  --output-dir /path/outside/repositories/security-scans \
  --workers 4 \
  --max-attempts 3
```

The default is one attempt per unfinished CSV row each time you run the
command. In the example above, if a row fails on attempts 1 through 3,
resuming with the same command gives it up to three more attempts, numbered
4 through 6. The CLI skips completed rows.

Each attempt has its own result record and artifact directory. Retries cover
checkout errors, scan failures, and missing or invalid required artifacts. Completed scans aren't retried
because of coverage gaps or severity-policy violations.

Bulk scans use these exit codes:

| Exit code | Meaning                                                                                         |
| --------- | ----------------------------------------------------------------------------------------------- |
| `0`       | Every repository completed, and any configured severity policy passed.                          |
| `1`       | Scans completed, but findings met a configured severity threshold.                              |
| `2`       | A repository failed because of an input, execution, result-integrity, or required-output error. |
| `130`     | Ctrl-C interrupted the campaign.                                                                |
| `143`     | SIGTERM terminated the campaign.                                                                |

<a name="section-753"></a>

#### Run bulk scans in Docker

The [Codex Security repository](https://github.com/openai/codex-security) includes a hardened
Compose configuration for automated CSV campaigns on a Linux Docker host. The
host must support unprivileged user namespace creation.

Keep the repository CSV, scan results, and sign-in state mounted in persistent
directories. Supply OpenAI credentials through the environment or a secret
manager. For private GitHub repositories, provide `GH_TOKEN` or `GITHUB_TOKEN`
the same way.

Run the image with the mounted CSV and output directory:

```bash
docker compose run --rm codex-security \
  bulk-scan /input/repositories.csv \
  --output-dir /output \
  --workers 4
```

Use the same mounted CSV and output directory to resume the campaign. For
GitHub Enterprise Server, set `CODEX_SECURITY_GIT_HOST` to your GitHub host.

For every available flag, see the [bulk-scan command
reference](https://learn.chatgpt.com/docs/security/cli/reference#codex-security-bulk-scan). For common
questions about scan coverage and findings, see the [CLI
FAQ](https://learn.chatgpt.com/docs/security/cli/faq).

<a name="section-754"></a>

### Run Codex Security in GitHub Actions

Source: [Run Codex Security in GitHub Actions](security/cli/ci/github.md)

Run Codex Security in GitHub Actions to review pull-request changes or scan
your repository on a schedule. The Action installs the CLI, saves structured
reports, and adds a job summary and source annotations. Start with advisory
results, then configure enforcement after reviewing coverage and scan quality.

#### Prepare the workflow

Running scans requires Codex Security access. To add your OpenAI API key:

1. In your GitHub repository, open **Settings → Secrets and variables → Actions**.
2. Select **New repository secret**.
3. Enter `CODEX_SECURITY_API_KEY` as the name and paste your OpenAI API key as
   the value. Save the secret.

The workflow examples below pass this secret to the Codex Security Action
automatically. You don't need to put your API key in the workflow file.

Run the workflow only for repositories and pull requests you trust. Scans use
the runner's local permissions and don't pause for approval. Keep unrelated
credentials and deployment steps in separate jobs.

#### Add the GitHub Actions workflow

**Scan costs:** These workflows use your API key and may incur charges. The
scheduled example omits `max-cost`. The pull-request workflow sets an
estimated threshold of $5 per scan. The cost of requests already in progress
can exceed that threshold. See [Set an optional scan
budget](#set-an-optional-scan-budget).

<a name="section-755"></a>

#### Scan the repository on a schedule

The workflow below scans your default branch every Monday at 07:23 UTC. You
can also run it manually from GitHub's **Actions** tab. It uses an x64
GitHub-hosted Ubuntu 24.04 runner and sets up the required sandbox automatically.

1. In your repository, select **Add file → Create new file**.
2. Name the file `.github/workflows/codex-security-repository.yml`.
3. Paste the workflow below and commit it to your default branch.

```yaml
name: Codex Security repository

on:
  workflow_dispatch:
  schedule:
    - cron: "23 7 * * 1" # Mondays at 07:23 UTC

permissions:
  contents: read

jobs:
  security:
    runs-on: ubuntu-24.04
    timeout-minutes: 120
    steps:
      - name: Check out the repository
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false

      - name: Scan the repository
        id: security
        uses: openai/codex-security@a98b35d7eef9f85c298c86229445bb64ac427aaf # action-v0.9.1
        with:
          scope: repository
          model: gpt-5.6-sol
          # For approved Daybreak Blue access, uncomment the next input.
          # cyber-access-program: daybreak_blue
          effort: high
          fail-on-severity: none
          upload-artifacts: "true"
        env:
          OPENAI_API_KEY: ${{ secrets.CODEX_SECURITY_API_KEY }}
```

The Action checks the Codex sandbox before using the scan credential. On a
GitHub-hosted Ubuntu 24.04 VM, it installs the required packages and loads the
AppArmor profile if needed. On self-hosted runners and in job containers,
provide a working sandbox, Linux x64, Node.js 24, and Python 3.11 or later.

To run the workflow manually, open **Actions → Codex Security repository →
Run workflow**. Open a completed run to review the summary, annotations, and
downloadable reports.

Findings are report-only because `fail-on-severity` is `none`. Scanner and
required reporting errors still fail the job.

To scan selected folders, add newline-separated literal paths to the scan
step's `with` block:

```yaml
paths: |
  src/api
  src/auth
```

Paths require `scope: repository` and do not expand globs. For diff scans, omit
`paths`. Keep `persist-credentials: false` and run the scan
immediately after checkout.

<a name="section-756"></a>

#### Scan pull-request changes

1. Copy the [pull-request workflow](https://github.com/openai/codex-security/blob/a98b35d7eef9f85c298c86229445bb64ac427aaf/github-action/examples/pull-request.yml)
   to `.github/workflows/codex-security-pr.yml`. Replace
   `REPLACE_WITH_REVIEWED_COMMIT` with `a98b35d7eef9f85c298c86229445bb64ac427aaf`, the distribution commit for `action-v0.9.1`.
2. Choose a model your API key can access. The template sets a $5 threshold for estimated
   scan costs and fails on high or critical findings. For advisory findings, set
   `fail-on-severity: none`.
3. Open a PR from a branch in the same repository. Under **Checks**, open
   **Scan changes** to review the results. The workflow also reports a check
   named for the target branch, such as **Codex Security / main**.

The workflow checks the PR head, target branch, and live base revision before
scanning and again before accepting the result. If the base advances, update
the PR branch to trigger a fresh scan. To enforce this at merge time, follow the [branch protection and freshness requirements](https://github.com/openai/codex-security/blob/a98b35d7eef9f85c298c86229445bb64ac427aaf/github-action/README.md#scan-pull-requests).

The scan job skips fork PRs, so they cannot pass this workflow's required
check. To scan Dependabot PRs, also save `CODEX_SECURITY_API_KEY` as a [Dependabot secret](https://docs.github.com/en/code-security/reference/supply-chain-security/troubleshoot-dependabot/dependabot-on-actions#accessing-secrets).

The scanner reads applicable `SECURITY.md` guidance from the checkout,
including policy changes in the PR. Review those changes alongside the code.

<a name="section-757"></a>

#### Configure optional Daybreak access

If your organization has approval for [Trusted Access for
Cyber](https://learn.chatgpt.com/docs/cyber-safety#trusted-access-for-cyber), select the program and a
compatible model in the scan step's `with` block:

```yaml
model: gpt-5.6-sol
cyber-access-program: daybreak_blue
```

Use an API key from a project enabled for Daybreak Blue with access to
`gpt-5.6-sol`.

The input also accepts `daybreak_red` for projects with Red access. To select
standard safeguards, set `cyber-access-program` to `standard`. Omitting the
input uses the CLI defaults. See the Action's [Daybreak access guidance](https://github.com/openai/codex-security/blob/a98b35d7eef9f85c298c86229445bb64ac427aaf/github-action/README.md#daybreak-access-and-refusals).

A refusal or safety block that aborts the scan fails the Action, including when
`fail-on-severity` is `none`. That input controls findings policy, not scanner
errors.

<a name="section-758"></a>

#### Set an optional scan budget

The scheduled workflow omits `max-cost`. To set a threshold, add a positive
USD amount with the `max-cost` input. For direct CLI scans, use `--max-cost`.

The cost limit requires CLI pricing support for the selected model. The cost of
requests already in progress can exceed the estimated threshold. Review findings and
`scan-manifest.json` if a scan stops at the threshold. See
[output and policy options](security/cli/reference.md#set-output-and-policy-options)
for cost-limit behavior.

<a name="section-759"></a>

#### Save reports and upload SARIF

Set `upload-artifacts: "true"` to save downloadable reports. The default
retention is seven days. Reports can contain source snippets, vulnerability
evidence, and remediation details. Choose a retention window and repository
access appropriate for your code. The Action uploads only validated reports
on its allowlist; do not recursively upload its `results-directory` output.

SARIF upload is optional. For private or internal repositories, enable [GitHub Code Security](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/integrate-with-existing-tools/upload-sarif-file) before uploading. The scan job needs these permissions for SARIF upload:

```yaml
permissions:
  contents: read
  security-events: write
  actions: read # Required for private repositories
  pull-requests: read # Required only in the PR workflow
```

Then add this step after the scan in either workflow:

```yaml
- name: Upload security findings
  if: ${{ always() && steps.security.outputs.sarif-upload-ready == 'true' }}
  uses: github/codeql-action/upload-sarif@b96794f015dfd88f77b49b1c93e0fa7110f94c63 # v4.38.0
  with:
    sarif_file: ${{ steps.security.outputs.sarif-path }}
    sha: ${{ steps.security.outputs.scanned-sha }}
    ref: ${{ steps.security.outputs.analysis-ref }}
    category: codex-security-repository
```

For the PR workflow, use `category: codex-security-pr` so each scope has a
distinct category. Keep `id: security` on the scan step. Complete, validated
reports remain available for upload when findings fail the severity policy.
SARIF is not uploaded for failed or interrupted scans, empty diffs, or dry
runs.

See the Action's [input
and output reference](https://github.com/openai/codex-security/blob/a98b35d7eef9f85c298c86229445bb64ac427aaf/github-action/README.md#inputs) for all settings, status fields, and report paths.

#### Choose a severity policy

The scheduled workflow starts with `fail-on-severity: none`. To fail on high or
critical findings from a completed scan, use the PR workflow's setting:

```yaml
fail-on-severity: high
```

For each protected target branch, require the matching check from the GitHub
Actions app, such as **Codex Security / main** on `main`. GitHub treats
a [conditionally skipped job as successful](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks#handling-skipped-but-required-checks).
The workflow's required check also verifies that the scan job ran. It accepts
a completed scan or a verified empty diff. To block empty diffs too,
[require a successful, completed scan](codex-manual--part-2.md#section-760).

The Action follows the CLI outcome:

- Exit code `0` sets `scan-status: completed` and `policy-status: passed`.
- Exit code `1` sets `scan-status: completed` and `policy-status: failed`;
  the step fails on findings at or above the configured severity.
- Exit code `2` or an interrupted process sets `scan-status: failed` and
  `policy-status: not-evaluated`; the step fails.
- Invalid or missing required reports, a changed checkout, failures to upload
  requested artifacts, and runtime cleanup failures also fail the step.

<a name="section-760"></a>

#### Require a successful, completed scan

For a stricter policy, add a separate gate that runs even if the scan job
fails or GitHub skips it. A step inside the scan job can't check a skipped job
because none of its steps run.

The PR workflow exposes the scan status through the `security` job:

```yaml
outputs:
  scan-status: ${{ steps.security.outputs.scan-status }}
```

Then add this job under `jobs`, alongside the existing `security` job:

```yaml
security-gate:
  name: ${{ github.event.action == 'edited' && github.event.changes.base == null && 'metadata / ' || '' }}Codex Security gate / ${{ github.event.pull_request.base.ref }}
  needs: security
  if: always() && (github.event.action != 'edited' || github.event.changes.base != null)
  runs-on: ubuntu-24.04
  steps:
    - name: Require a successful, completed scan
      env:
        SCAN_RESULT: ${{ needs.security.result }}
        SCAN_STATUS: ${{ needs.security.outputs.scan-status }}
      run: test "$SCAN_RESULT" = success && test "$SCAN_STATUS" = completed
```

For each protected branch, require its gate alongside its scan check. For
`main`, require **Codex Security gate / main** and **Codex Security / main**. The gate requires both a successful scan job and
`scan-status: completed`. Checking both preserves failures from the severity
policy, reporting, and cleanup, even when the scan itself completed.

With the example's exclusions, this gate blocks fork PRs. It also blocks
empty diffs and dry runs, which the Action marks as `skipped`. The gate
doesn't scan excluded PRs. Choose this policy only if these cases should
prevent merging.

<a name="section-761"></a>

#### Troubleshoot a scan

- **Unknown Git ref or unexpected diff:** Check out the PR head with
  `fetch-depth: 0`.
- **Missing credentials:** Confirm that `CODEX_SECURITY_API_KEY` is available to
  the trusted workflow and mapped to the scan step's `OPENAI_API_KEY`
  environment variable.
- **Python setup error:** The Action requires Python 3.11 or later.
- **Missing SARIF:** Inspect `scan-status`, `report-status`, and
  `sarif-upload-ready`. If optional SARIF is missing, the Action warns without
  changing the scan outcome; requested artifact-upload failures still fail the
  job.
- **SARIF upload error:** Confirm that your organization has enabled GitHub Code
  Security for the repository and that the workflow grants `actions: read`,
  `contents: read`, and `security-events: write`.

For every command, flag, artifact, and output field, see the [CLI
reference](https://learn.chatgpt.com/docs/security/cli/reference). For other providers, see the
[CI/CD overview](security/cli/ci.md).

<a name="section-762"></a>

### Run Codex Security in GitLab CI/CD

Source: [Run Codex Security in GitLab CI/CD](security/cli/ci/gitlab.md)

Run Codex Security in GitLab CI/CD to scan committed changes and protected
branches, publish findings to GitLab Security, and optionally propose verified
fixes in draft merge requests.

The workflow keeps scan credentials separate from repository-write access.
Generated changes always require human review before merge.

Start with scan-only reporting. Enable remediation only after you check the
runner, findings, and credential boundaries for your project.

<a name="section-763"></a>

#### Before you begin

You need:

- A GitLab project with a trusted runner that supports the Codex sandbox's
  user namespace.
- The Maintainer or Owner role in the GitLab project so you can configure [project CI/CD variables](https://docs.gitlab.com/ci/variables/)
  and protected resources.
- An OpenAI API key with Codex Security access. Organizations using Platform
  API keys can [request Trusted Access for Cyber](https://openai.com/form/enterprise-trusted-access-for-cyber/).
  Individuals using ChatGPT authentication can use the [personal Trusted Access flow](https://chatgpt.com/cyber). Some accounts or repositories require this
  access for full-repository scans.
- GitLab Ultimate 19.2 or later for [SARIF 2.1.0 ingestion](https://docs.gitlab.com/user/application_security/detect/sarif/).
- Full Git history so merge request jobs can calculate the merge base.

The pipeline image installs Node.js 26, Python 3, Git, `rg`, and the pinned
Codex Security CLI. Automated remediation additionally requires an existing
regression test and a runner that can run repository-controlled commands
without protected credentials.

<a name="section-764"></a>

#### Start with a scan-only pipeline

Create a masked, hidden, protected GitLab CI/CD variable named
`CODEX_SECURITY_API_KEY`. Use an OpenAI Platform API key with Codex Security
access, and set its environment scope to `codex-security/openai`. See [environment-scoped CI/CD variables](https://docs.gitlab.com/ci/environments/#limit-the-environment-scope-of-a-cicd-variable).

Add this pipeline to a test project first. It scans committed changes
in eligible protected merge requests, publishes SARIF from a successful report
job, and restores the scanner result in a separate gate:

```yaml
stages:
  - security_scan
  - security_gate

.codex-security-merge-request:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event" && $CI_MERGE_REQUEST_SOURCE_PROJECT_ID == $CI_PROJECT_ID && $CI_MERGE_REQUEST_SOURCE_BRANCH_PROTECTED == "true" && $CI_MERGE_REQUEST_TARGET_BRANCH_PROTECTED == "true"'

codex-security:
  extends: .codex-security-merge-request
  stage: security_scan
  image: node:26-bookworm-slim
  environment:
    name: codex-security/openai
    action: access
  variables:
    GIT_DEPTH: "0"
  before_script:
    - apt-get update -qq
    - apt-get install -y -qq --no-install-recommends ca-certificates git python3 ripgrep
    - npm install --prefix /tmp/codex-security-cli --ignore-scripts --no-audit --no-fund @openai/codex-security@0.8.1
  script:
    - |
      set -eu
      test -n "${CODEX_SECURITY_API_KEY:-}"

      CODEX_SECURITY_BIN="/tmp/codex-security-cli/node_modules/.bin/codex-security"
      RESULTS_DIR="/tmp/codex-security-results-$CI_JOB_ID"
      ARTIFACT_DIR="codex-security-artifacts"
      BASE_REVISION="$(git merge-base \
        "$CI_MERGE_REQUEST_DIFF_BASE_SHA" "$CI_COMMIT_SHA")"
      install -d -m 700 "$RESULTS_DIR" "$ARTIFACT_DIR/results"

      codex_security_api_key="$CODEX_SECURITY_API_KEY"
      unset CODEX_SECURITY_API_KEY
      set +e
      OPENAI_API_KEY="$codex_security_api_key" \
        "$CODEX_SECURITY_BIN" scan . \
          --diff "$BASE_REVISION" \
          --head "$CI_COMMIT_SHA" \
          --auth api-key \
          --output-dir "$RESULTS_DIR" \
          --fail-on-severity high \
          --json
      scan_exit="$?"
      set -e
      unset codex_security_api_key

      case "$scan_exit" in
        0|1) ;;
        *) exit "$scan_exit" ;;
      esac

      "$CODEX_SECURITY_BIN" export "$RESULTS_DIR" \
        --export-format sarif \
        --source-root "$CI_PROJECT_DIR" \
        --output "$ARTIFACT_DIR/results.sarif"
      test -s "$ARTIFACT_DIR/results.sarif"
      cp -R "$RESULTS_DIR"/. "$ARTIFACT_DIR/results/"
      printf '%s\n' "$scan_exit" > "$ARTIFACT_DIR/scan-exit-code.txt"
      exit 0
  artifacts:
    when: always
    access: maintainer
    expire_in: 7 days
    paths:
      - codex-security-artifacts/
    reports:
      sarif: codex-security-artifacts/results.sarif

codex-security-gate:
  extends: .codex-security-merge-request
  stage: security_gate
  image: alpine:3.20
  needs:
    - job: codex-security
      artifacts: true
  script:
    - exit "$(cat codex-security-artifacts/scan-exit-code.txt)"
```

Review every change to `.gitlab-ci.yml` before running a secret-bearing job.
This example omits full scans and remediation.

<a name="section-765"></a>

#### Adopt the production pipeline

1. [Download the complete GitLab pipeline](https://learn.chatgpt.com/docs/security/cli/ci/gitlab.yml)
   and save it as `.gitlab-ci.yml` in the repository root. If your repository
   already has a pipeline, merge the example's stages, hidden templates, and
   jobs into the existing file.
2. Preserve existing build, test, and deployment stages. If the project uses
   `workflow: rules`, confirm that it allows the pipeline events you want to
   scan.

The example adds `security_scan`, `security_remediation`, `security_publish`,
and `security_gate` stages. Scan-only reporting requires only
`CODEX_SECURITY_API_KEY`.

The scan job runs by default only for same-project merge requests between
protected branches. Set `CODEX_SECURITY_FULL_SCAN_DEFAULT_BRANCH=true` to scan
protected default-branch pushes and manual pipelines. Set
`CODEX_SECURITY_SCHEDULED_DEEP_SCAN=true` and configure explicit time and cost
budgets to enable scheduled deep scans on the protected default branch.

A merge request pipeline can access protected variables and runners only when:

- You protect the source and target branches in the same project.
- The project [permits merge request pipelines to access protected variables and runners](https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/#control-access-to-protected-variables-and-runners).
- The user who starts the pipeline can push or merge into the target branch.

Fork pipelines and unprotected merge requests don't receive the scan
credential. Review every change to `.gitlab-ci.yml` before running a
secret-bearing job. Masking and hiding a variable do not make untrusted CI code
safe.

<a name="section-766"></a>

#### Run a scan and review findings

Create an eligible protected merge request or run the pipeline on the
protected default branch. Start with a small diff before running a paid
full-repository scan.

Open the `codex-security` job and confirm that its artifacts include:

- `results/scan-manifest.json`
- `results/findings.json`
- `results/report.md`
- `results.sarif`
- `scan-exit-code.txt`

Then open the pipeline **Security** tab, review ingestion warnings, and confirm
finding identifiers, severity levels, and source locations. Default-branch scans
also create project vulnerability records. Merge request findings appear in
the pipeline Security tab or merge request security widget but don't create
project-wide vulnerability records.

Restrict artifact access because scan results can contain vulnerable source
snippets, evidence, and remediation details.

<a name="section-767"></a>

#### Choose a scan profile

The pipeline selects a profile from the trigger:

| Trigger                                        | Target          | Mode       | Effort  |
| ---------------------------------------------- | --------------- | ---------- | ------- |
| Protected same-project merge request           | Committed diff  | `standard` | `low`   |
| Opt-in protected default-branch push or manual | Full repository | `standard` | `high`  |
| Opt-in schedule on protected default branch    | Full repository | `deep`     | `xhigh` |

Merge request scans focus feedback on the committed change.
Default-branch scans review the integrated repository. Scheduled deep scans
provide broader periodic coverage. A completed diff scan applies only to that
change and does not show that the entire repository is clean.

The workflow installs the CLI outside the repository and runs it by absolute
path. Its dry-run preflight uses the process-scoped API key but does not start a
paid scan or verify API authentication, Codex Security access, quota, or model
availability.

The workflow writes scan state and results outside the worktree and scopes
`OPENAI_API_KEY` to the scan process. The CLI receives a small, explicit
environment instead of inheriting every GitLab variable. For diff scans, the
workflow calculates the merge base and binds the scan to the reviewed base and
head revisions.

The example pins `@openai/codex-security` to `0.8.1`. Retest authentication,
artifacts, SARIF ingestion, and policy gating before changing the pin.

<a name="section-768"></a>

#### Separate reporting from policy enforcement

GitLab ingests SARIF from a successful report job. The pipeline publishes the
report first and restores the scanner's exit status in a separate
`codex-security-gate` job.

The report job exports findings only after exit codes `0` and `1`. Any other
exit code skips SARIF export and blocks the pipeline. An export failure also
blocks the pipeline.

The report job propagates execution errors and interruptions. When it succeeds,
the final gate restores the scanner's policy result:

| Exit          | Meaning                                                                     |
| ------------- | --------------------------------------------------------------------------- |
| `0`           | The scan completed and passed its policy.                                   |
| `1`           | The scan completed and found an issue at or above the configured threshold. |
| `2`           | The scan had an input, runtime, target-integrity, or required-output error. |
| `130` / `143` | The scan was interrupted or terminated.                                     |

The example passes `--fail-on-severity high`, so high and critical findings fail
the gate. Without a severity threshold, completed scans exit `0` by default.
In `results/scan-manifest.json`, read `scan.scope` for the configured scope and
`scan.review.excludedPaths` for paths excluded from finding comparisons. Read
`results/report.md` for follow-up work.

Remediation and publishing run before the final policy gate. An eligible
finding can produce a verified draft merge request even when the gate later
fails the pipeline.

<a name="section-769"></a>

#### Enable verified remediation

Automated remediation is optional and runs only for protected default-branch
pipelines. The Codex remediation process and repository-controlled verification
commands do not receive the GitLab project access token or runner-injected
credentials.

The workflow:

1. Requires a completed scan manifest for the current revision and a `high`- or
   `critical`-severity finding.
2. Confirms that the configured regression test fails before patching.
3. Generates a patch and rejects changes to CI, credential, binary, or
   other protected files.
4. Runs the regression test without OpenAI, GitLab, registry, deployment, or
   job-token credentials.
5. Uses `verify-fix` to return `fixed`, `still_vulnerable`, or `inconclusive`.
   The job publishes a patch only when `verify-fix` returns `fixed` and the
   verification process leaves the patch unchanged.

Set these protected variables to enable remediation:

- Set `CODEX_SECURITY_ENABLE_REMEDIATION` to `true`.
- Set `CODEX_SECURITY_VERIFICATION_COMMAND` to an existing regression test that
  exits `1` before the fix and `0` afterward.
- Optionally, set `CODEX_SECURITY_SETUP_COMMAND` to a non-interactive dependency
  setup command.

Choose a regression test that exercises the underlying security invariant, not
a particular implementation. Apply the same scrutiny to generated test and
source changes.

<a name="section-770"></a>

#### Advanced: repository command isolation

The `validate`, `patch`, and `verify-fix` commands receive a process-scoped
`OPENAI_API_KEY` and use `--auth api-key`. Repository-controlled setup and test
commands run as a separate unprivileged user in a writable copy of the tracked source files.
The copy excludes Git metadata, submodule contents, and
downloaded artifacts. Setup and test commands that require `.git` or
submodules must run in a separately designed credential-free job.

Only the root-owned Codex steps can access the canonical checkout or GitLab's
adjacent file-variable directory. The copy's clean environment contains only
`PATH`, `HOME`, `LANG`, `CI`, and `CI_PROJECT_DIR`. If a command needs another
non-secret value, add it to the allowlist after reviewing the command. If your
runner cannot change users, move verification into a separate credential-free
job before enabling remediation.

<a name="section-771"></a>

#### Publish a draft merge request

Create a [GitLab project access token](https://docs.gitlab.com/user/project/settings/project_access_tokens/#create-a-project-access-token)
with the Developer role and the `api` and `write_repository` scopes. Store it as
a protected, masked, hidden `GITLAB_REMEDIATION_TOKEN` scoped only to the
`codex-security/publish` environment.

Set `CODEX_SECURITY_CREATE_MR=true` to enable publishing. Also set the non-secret
`CODEX_SECURITY_MR_TEST_COMMAND` to the project-specific security regression
test that every generated remediation branch must pass. Keep this variable
unprotected so the generated unprotected merge request can read the command.
The publishing workflow:

- Receives the repository-write token but no OpenAI credential.
- Creates a `codex-security/fix-` branch.
- Opens a draft merge request and reuses an existing open draft instead of
  creating a duplicate.
- Runs the unprotected remediation branch's regression test as an unprivileged
  user in a tracked-only copy without protected credentials.
- Never merges the generated change automatically.

Don't substitute `CI_JOB_TOKEN` for the project access token. It cannot perform
the required merge request creation operation. Review the proposed patch,
verification evidence, and finding before merging.

<a name="section-772"></a>

#### Configure optional variables

Configure only the variables needed for the features you enable:

| Variable                                  | When needed                       | Default or purpose                                          |
| ----------------------------------------- | --------------------------------- | ----------------------------------------------------------- |
| `CODEX_SECURITY_API_KEY`                  | Every scan                        | Protected, masked, hidden; scope to `codex-security/openai` |
| `CODEX_SECURITY_VERSION`                  | CLI upgrade                       | Pinned to `0.8.1`; retest before changing                   |
| `CODEX_SECURITY_FULL_SCAN_DEFAULT_BRANCH` | Default-branch full scans         | Explicit opt-in; off by default                             |
| `CODEX_SECURITY_SCHEDULED_DEEP_SCAN`      | Scheduled deep scans              | Explicit opt-in; off by default                             |
| `CODEX_SECURITY_DEEP_MAX_TIME_MINUTES`    | Scheduled deep scans              | Required minute budget greater than `0` and less than `480` |
| `CODEX_SECURITY_DEEP_MAX_COST`            | Scheduled deep scans              | Required estimated USD cost guardrail greater than `0`      |
| `CODEX_SECURITY_ENABLE_REMEDIATION`       | Patch generation                  | Protected opt-in; off by default                            |
| `CODEX_SECURITY_VERIFICATION_COMMAND`     | Patch generation                  | Protected regression test                                   |
| `CODEX_SECURITY_SETUP_COMMAND`            | Optional remediation setup        | Protected dependency installation                           |
| `CODEX_SECURITY_REMEDIATION_EFFORT`       | Optional remediation tuning       | `high`                                                      |
| `CODEX_SECURITY_MAX_CHANGED_FILES`        | Optional patch-size limit         | `8`; allowed range `1` through `20`                         |
| `CODEX_SECURITY_CREATE_MR`                | Draft merge request creation      | Protected opt-in; off by default                            |
| `GITLAB_REMEDIATION_TOKEN`                | Draft merge request creation      | Developer project token scoped to `codex-security/publish`  |
| `CODEX_SECURITY_GITLAB_INTERNAL_URL`      | Optional self-hosted publishing   | GitLab origin reachable from the runner                     |
| `CODEX_SECURITY_MR_TEST_COMMAND`          | Draft merge request publishing    | Required non-secret, project-specific regression test       |
| `CODEX_SECURITY_MR_SETUP_COMMAND`         | Optional remediation branch setup | Non-secret dependency setup                                 |

GitLab supplies the `CI_*` variables. The pipeline manages
`CODEX_SECURITY_BIN`, `CODEX_SECURITY_EFFORT`, `CODEX_SECURITY_MODE`,
`CODEX_SECURITY_STATE_DIR`, and `CODEX_SECURITY_TARGET`; don't configure them
as project variables. For diff scans, the CLI derives the canonical target
identity from the normalized base and head revisions.

<a name="section-773"></a>

#### Tune enforcement and cost

Use diff scans for merge request feedback, standard repository scans
for the default branch, and scheduled deep scans for broader coverage. Both
full-repository profiles are off by default. A scheduled deep scan also requires
`CODEX_SECURITY_DEEP_MAX_TIME_MINUTES` and `CODEX_SECURITY_DEEP_MAX_COST`; keep the
CLI time budget below the job's eight-hour timeout. When adopting the new YAML,
convert existing hour-based settings to minutes. Measure representative runs
before setting a budget. Treat `--max-cost` as an estimated cost guardrail, not
a hard billing cap.

This example gates on high and critical findings. For report-only scans, remove
`--fail-on-severity high`; choose a threshold after reviewing representative
findings, coverage, cost, and runtime. See the
[CI/CD overview](security/cli/ci.md#choose-a-severity-policy) for severity
policies and the [CLI reference](security/cli/reference.md#exit-codes-and-signals)
for exit-code details.

When a job fails:

- Missing scan artifacts point to a configuration or runner problem.
- For unexpected exclusions, check the scope and review details in
  `results/scan-manifest.json`.
- Missing GitLab findings require checking whether the SARIF report job
  succeeded and whether GitLab accepted the report.
- Skipped remediation requires checking the protected branch, scan manifest,
  finding severity, verification command, and opt-in variables.
- Publishing errors require checking the project token's role, scopes, and
  environment restriction.

For every command, flag, and artifact, see the [Codex Security CLI
reference](https://learn.chatgpt.com/docs/security/cli/reference).

<a name="section-774"></a>

### Security Review

Source: [Security Review](security/security-review.md)

Codex Security Review is available to ChatGPT Enterprise, Business, Edu, and
Pro customers. It isn't available on Plus. Security reviews consume included
Codex allowance or ChatGPT credits.

Use Security Review to check a GitHub pull request for security issues in its
diff and supporting code. It uses threat-model context or security guidance
when configured and posts findings that meet your reporting threshold.

[Code Review](third-party/github.md) can also report security issues during
its general review, so the two reviews may report the same finding.

#### Before you start

To configure automatic Codex Security Review, you need:

- Codex Security Review access for your workspace
- [Codex cloud](cloud.md) set up with a connected GitHub repository
- GitHub push or admin permission for the repository settings

You can enable reviews before running a repository scan.

<a name="section-775"></a>

#### Enable PR reviews in Daybreak

1. Open **Daybreak** and choose **Set up PR reviews** on the welcome screen.
2. Connect your GitHub organization if prompted. Select the repositories you want Daybreak to review.
3. Select **Enable PR reviews**. Daybreak checks new pull requests as they open in those repositories.

<a name="section-776"></a>

#### Configure Codex Security Review

Repository settings apply to all pull requests selected by the **Review** policy.
Your personal settings apply to your pull requests when the repository follows
personal preferences.

1. Go to [Codex settings](https://chatgpt.com/settings/code-review) and choose a repository.
2. Under **Review security vulnerabilities**, turn on **Auto security review**.
3. Use **Review** to choose which pull requests get Codex Security Review:
   - **Follow personal preferences** lets each contributor opt in with their personal
     Codex Security Review settings.
   - **All PRs** applies to every pull request in the repository.
   - **Team PRs**, when available, applies to pull requests opened by
     members of your ChatGPT workspace, not members of a GitHub team.
4. Use **Trigger** to choose when Codex Security Review runs:
   - **On PR open** runs independently when a pull request is opened.
   - **On every push** runs independently after new commits are pushed.
   - **Whenever code review runs** requires Code Review and runs Codex Security
     Review alongside it.

Connecting another contributor's GitHub account or enabling their personal reviews
doesn't trigger an extra review of your pull requests. Later pushes can trigger
another review according to **Trigger**, and you can request reviews manually.

<a name="section-777"></a>

#### Add threat-model context

You can configure a threat model to give Codex context about your application's
assets, trust boundaries, security assumptions, and repository-specific risks.
If the repository has an existing Codex Security scan configuration, you can use
its [threat model](security/threat-model.md). Otherwise, provide the path to a threat model file checked
into the repository. If you do not specify a source, Codex regenerates the
threat model for every review.

<a name="section-778"></a>

#### Set reporting thresholds

By default, automatic Codex Security Reviews report **High** and **Critical**
findings, while manually requested reviews report **Medium**, **High**, and
**Critical** findings. You can change the minimum severity independently for
automatic and manual reviews, and add path-based overrides.

Findings posted to a pull request inherit that pull request's GitHub
visibility. Anyone who can view the pull request can view those findings,
including on public repositories or pull requests from contributors outside
your workspace. The reporting threshold controls
what Codex posts to GitHub. The full Codex Security Review report remains in
Codex.

<a name="section-779"></a>

#### Request a Codex Security Review

To request a Codex Security Review manually, add this comment to a pull request:

`@codex security review`

Codex reacts while the review is running, then posts findings that meet your
manual reporting threshold directly on the pull request. Open the associated
Codex task and select the **Security Report** tab to view the full report,
including severity, attack path, supporting evidence, validation, and
remediation guidance. If no issues meet the reporting threshold, Codex does not
post findings to the pull request. Check the task status and full report
before interpreting an empty comment result as a completed review with no
findings.

<a name="section-780"></a>

### Set up Daybreak Defense Factory

Source: [Set up Daybreak Defense Factory](security/setup.md)

import {
DaybreakScanScope,
DaybreakNewScan,
} from "@components/react/illustrative/DaybreakForms.react";

Use Daybreak Defense Factory to scan a connected GitHub repository or folder and
share findings with your team. You can also monitor new commits or schedule scans.

<a name="section-781"></a>

#### Open Daybreak and connect GitHub

1. Open **Plugins** on the web or in the desktop app using a ChatGPT workspace with access to Daybreak. Search for **Daybreak Defense Factory (Preview)**, then install and enable it.
2. Open **Daybreak** in the sidebar. On the welcome screen, select **Run an agentic scan**.
3. If prompted, select **Connect GitHub** and sign in with an account that can access the repository.

[Open Daybreak in the marketplace](https://chatgpt.com/plugins/plugin_connector_1p_6317a32dbf5c81919acd66de6722daf5)

Cloud scans run in [Codex cloud](cloud.md). Each person who starts a scan
needs a personal GitHub connection. Daybreak Defense Factory doesn't support workspace connections. If the repository doesn’t appear, check
which repositories the GitHub app can access under **Configure access**. Ask your GitHub administrator to
add the repository if needed.

#### Run your first scan

1. On **Configure your scan**, select a repository.
2. Choose **Full repository** to scan the default branch, or **Specific folder or files** to narrow the scan. Enter one path per line, relative to the repository root. For example, enter `src/` to scan only the application code in that folder.
3. Select **Start Scan**. When **First scan queued** appears, select **View scan**. Check the repository and paths in the scan record. You can return to it from **Scans**.

When the scan finishes, open a finding to see the affected code and how an
attacker could reach it. If the scan failed or stopped early, check what it
covered before interpreting the results. See [Review findings and fixes](security/findings-and-fixes.md).

<a name="section-782"></a>

#### Choose how to scan a repository

From **New scan**, choose **Cloud**, select the repository, and check the
[cloud environment](environments/cloud-environment.md) that Daybreak will use.

| Scan method               | When to use it                                                                                                   |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Repository scan**       | Check the current code once. Use this to look for existing issues, including bugs that span several commits.     |
| **Continuous monitoring** | Check new commits on the default branch. Choose how far back to start if you also want to review recent history. |
| **Scheduled scan**        | Repeat a repository scan on a schedule. Use this for a regular review of the default branch.                     |

To change or pause monitoring, open **Repositories**, select the repository, and open
**Continuous scanning settings**. The owner, people with edit access, and Daybreak Defense Factory
administrators can change these settings for the whole team. You can also
[edit the repository’s threat model](security/threat-model.md) to update the context for future scans.

You can [enable pull request reviews](security/security-review.md) to check
changes before they merge. [Workspace notifications](security/notifications.md)
let you send scan events to a service you control.

<a name="section-783"></a>

#### Scan your local checkout

In the desktop app, select **New scan**, then **Local**. Choose **Codebase** to
scan the checkout or **Changes** to review uncommitted work. For a codebase
scan, you can limit the scope to one folder. Turn on **Deep scan** if you want
multiple passes and can spend more time and tokens.

Local findings appear in **Overview** on this device. A local scan can send
relevant code and prompts to the configured model provider. Local scans with
Daybreak Blue require trusted access. If you see **Apply for Daybreak**, use it
to request access.

<a name="section-784"></a>

### Triage a backlog

Source: [Triage a backlog](security/plugin/triage-backlog.md)

Use `$codex-security:triage-finding` to review existing security findings
against the current repository. This workflow performs a read-only static
analysis: Codex treats each finding as an unproven claim and inspects repository
evidence without executing the code.

Run this workflow from a Codex project scoped to the repository you want to
assess. Codex must be able to read the repository's source code. Jira and Linear
connectors can provide finding data, while GitHub findings require authenticated
GitHub REST access. Neither replaces access to the source code.

Backlog triage starts from existing findings. To search the repository for new
vulnerabilities, [run a security scan](security/plugin/scans.md). Triage
doesn't modify the repository or implement fixes.

<a name="section-785"></a>

#### Choose the findings to triage

You can supply one finding or a collection from these sources:

| Source                   | What to provide                                                                                                                                                                                                                                                                                                                                                                                        | Requirements                                                                                                                                                                                     |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Pasted or local findings | SARIF results, a CVE or GHSA, an advisory, a scanner ticket, a bug bounty report, a Codex Security finding artifact, or a plain-language vulnerability claim.                                                                                                                                                                                                                                          | No connector required.                                                                                                                                                                           |
| Jira or Linear           | Exact security or vulnerability issue URLs or identifiers, Jira JQL, or a Linear team, project, or search phrase. Codex retrieves the selected issue content before triage.                                                                                                                                                                                                                            | [Jira through Atlassian Rovo](codex://plugins/plugin_connector_692de805e3ec8191834719067174a384) or [Linear](codex://plugins/plugin_asdk_app_69a089a326dc8191b32a3f2553f5be2c) with read access. |
| GitHub                   | A repository and one finding source: code scanning, `Dependabot` vulnerabilities and malware, security advisories and private vulnerability reports, or all sources. If you don't specify a repository, Codex uses the GitHub repository attached to the current Codex project when available. GitHub Issues aren't included by default. Provide a specific issue or ask for GitHub Issues explicitly. | Authenticated GitHub REST access, such as `gh auth token`, `GH_TOKEN`, or `GITHUB_TOKEN`, with permission to read the selected repository and finding type.                                      |

Codex keeps one result for every supplied finding, in input order, so each
source finding stays traceable. It doesn't merge or drop findings that look
like duplicates.

<a name="section-786"></a>

#### Run read-only triage

For pasted findings or local artifacts, send a prompt like:

```text
Use $codex-security:triage-finding to triage these existing security findings against this repository:

[Paste the findings or provide the artifact path.]
```

For Jira or Linear issues, identify the issue set and keep the source system
read-only:

```text
Use $codex-security:triage-finding to import and triage the security findings from [Jira or Linear issue URLs, identifiers, or query] against this repository.
Do not change the source issues.
```

For GitHub findings, name the repository and source:

```text
Use $codex-security:triage-finding to import and triage [code scanning, Dependabot vulnerabilities and malware, security advisories and private vulnerability reports, or all] from [owner/repository] against this repository.
```

To use the GitHub repository attached to the current Codex project, specify
only the finding source:

```text
Use $codex-security:triage-finding to import and triage [code scanning, Dependabot vulnerabilities and malware, security advisories and private vulnerability reports, or all] from GitHub against this repository. Use the GitHub repository attached to the current Codex project.
```

Codex checks the current source and applicable `SECURITY.md` policy, then
returns a verdict for every input finding. It records evidence both for and
against the claim, along with unresolved questions.

#### Review the results

| Verdict          | What it means                                                                                                                                                 |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `confirmed`      | Repository evidence shows that the vulnerable path is reachable under the stated preconditions and crosses a supported security boundary.                     |
| `not_actionable` | Repository evidence rules out the claim, such as by showing an unaffected version, unreachable path, effective guard, or non-shipped surface.                 |
| `needs_review`   | Repository evidence isn't enough to decide because required information is missing, ambiguous, runtime-dependent, environment-dependent, or policy-dependent. |

Codex ranks `confirmed` and `needs_review` findings separately. Review the
rationale, affected code, and attacker prerequisites before acting on a rank.
A `confirmed` verdict is based on static evidence, not runtime reproduction.
Source tickets remain unchanged unless you ask Codex to update them.

#### Next steps

- `confirmed`: After a person accepts the finding for remediation, use
  [`$codex-security:fix-finding`](security/plugin/fix-findings.md) to fix and
  verify it. Triage prepares a handoff but doesn't invoke the skill
  automatically.
- `needs_review`: If running code can resolve the proof gap, use
  `$codex-security:validation` to test the finding against running code. Pass
  the finding claim, affected locations, preconditions, static evidence, and
  proof gaps from the triage result:

  ```text
  Use $codex-security:validation to dynamically validate finding [triage item ID or source ID] from the backlog triage result. Reproduce or disprove the finding, record what you tested, and list any remaining uncertainty.
  ```

  Validation may build or run code, create a test or proof of concept, or
  exercise a real interface. See [Codex approval and
  security policies](https://learn.chatgpt.com/docs/agent-approvals-security) for execution controls.

- `needs_review`: If the finding depends on product policy or deployment
  context, answer the listed open questions before changing code.
- `not_actionable`: Keep the evidence with your triage record. Codex doesn't
  automatically close or update the source ticket.
- To look for vulnerabilities beyond the supplied backlog, [run a security
  scan](https://learn.chatgpt.com/docs/security/plugin/scans).

<a name="section-787"></a>

### Use the Codex Security workbench

Source: [Use the Codex Security workbench](security/plugin/workbench.md)

Use the Security workbench to start scans, review saved findings, and inspect
a repository's scan history. Each scan runs in a Codex task you can open to
inspect its activity.

In the ChatGPT desktop app, open the ChatGPT dropdown and select **Codex**.
Install and enable the [Codex Security plugin](security/plugin.md), then
select **Security** in the sidebar.

If **Security** doesn't appear, confirm that **Codex** is selected and the
plugin is installed and enabled. Update the desktop app and plugin if needed,
and check whether your workspace administrator allows the plugin.

<a name="section-788"></a>

#### Start a scan

For the best scan quality, use `gpt-5.6-sol`
with `xhigh` reasoning effort.

1. Open **Scans** and select **+ Scan**.
2. Select an existing repository or choose another folder.
3. Choose **Codebase** to scan a repository or **Changes** to review a
   Git-backed change.
4. Set the scope. For **Codebase**, choose the entire repository or a folder.
   Turn on **Deep scan** for repeated review of the selected codebase. For
   **Changes**, choose uncommitted changes, a commit, or a revision range.
   Deep scans aren't available for changes.
5. Choose a model and reasoning effort. Use **Additional context** for
   threat-model or deployment details.
6. Select **Start scan**.

   Choose a repository and configure a scan in the Security workbench.

See [Run a security scan](security/plugin/scans.md), [Run a deep security
scan](https://learn.chatgpt.com/docs/security/plugin/deep-scans), or [Review code changes for
security](https://learn.chatgpt.com/docs/security/plugin/code-changes) for details about each scan
type.

#### Follow scan progress

The scan page shows the current phase and any progress the plugin reports.

Select **View activity** to open the Codex task that runs the scan. You can
leave the workbench and return to **Scans** without losing a saved scan. To stop
work, open the scan and select **Stop scan**.

When the scan completes, open its results to review the target, revision,
findings, coverage, and available report artifacts.

    Review findings, severity, scan coverage, and artifacts after a scan
    completes.

<a name="section-789"></a>

#### Review findings across scans

Open **Findings** to inspect saved findings across repositories and scans.
Search or filter the list, then select a finding to review its summary, source
evidence, validation, and impact.

Use **Summary** for the finding details and **Patch** when you want to generate,
review, apply, or verify a fix. See [Fix and verify security
findings](https://learn.chatgpt.com/docs/security/plugin/fix-findings) for the remediation workflow.

The **Findings** tab shows findings from saved Codex Security scans. Imported
tickets and other existing security issues remain part of the separate
[backlog triage workflow](security/plugin/triage-backlog.md).

<a name="section-790"></a>

#### Inspect repository history

Open **Repositories** to browse available repositories and folders. Select a
repository to inspect its scan history, latest scanned revision, and open
findings. From repository details, open a previous scan or view the findings
associated with that repository.

If a repository has no scans, start a scan from its details or select **+ Scan**
in the workbench.

<a name="section-791"></a>

#### Start a scan from a conversation

You can also ask Codex to run the installed Codex Security plugin in a regular
conversation. Scans that use the shared plugin workbench appear in **Scans**,
so you can return to their progress and results from the Security workbench.

For terminal-based scans and automation, see the [Codex Security CLI
quickstart](https://learn.chatgpt.com/docs/security/cli).

<a name="section-792"></a>

### Write vulnerability reports

Source: [Write vulnerability reports](security/plugin/vulnerability-reports.md)

Use `$codex-security:vulnerability-writeup` to write one report per vulnerability
from scan results, findings, disclosure notes, PoCs, or source code. You don't
need to run a Codex Security scan first.

#### Prepare the evidence

Provide the workflow with:

- The findings, disclosure notes, or assessment documents to review.
- The target source tree and affected revision or release.
- Existing PoCs, logs, traces, screenshots, or diagnostic output.
- Fix commits or diffs when available.

Codex checks each claim against the affected source code before writing the
report. If the source or affected revision isn't available, decide whether to
proceed with a report that identifies the unverified claims.

#### Run the workflow

Send a prompt like:

```text
Use $codex-security:vulnerability-writeup to create one self-contained report for each distinct vulnerability in [input paths]. Verify the claims against [source path and revision], preserve or improve the supplied PoCs, and write the reports to [output directory]. Use a local test environment for reproductions.
```

Codex groups reports with the same root cause and vulnerable path into one
directory per vulnerability. Each directory contains a Markdown report and,
when available, supporting files in `poc/`.

<a name="section-793"></a>

#### Review each report

Before distributing a report, confirm that it:

- Traces the bug from the attacker-controlled entry point to the broken
  security invariant and impact.
- Distinguishes verified behavior from hypotheses and unresolved constraints.
- Includes source excerpts with paths, functions, and the affected
  revision.
- Includes PoC source, build or run instructions, representative output,
  and safety limitations when a PoC is practical.
- Uses portable paths and doesn't depend on internal storage or local absolute
  paths.

<a name="section-794"></a>

#### Use reports from a scan

Detailed vulnerability reports are optional for standard, deep, and change
scans. When you request them, Codex writes each report to
`findings//.md`, stores supporting files under
`findings//poc/`, and links the report from `report.md`.

Keep the complete scan directory together when sharing or archiving a scan. To
look for improvements that address patterns across the reports, continue
with [Propose security hardening](security/plugin/security-hardening.md).

<a name="section-795"></a>

### Agent approvals & security

Source: [Agent approvals & security](agent-approvals-security.md)

Codex helps protect your code and data and reduces the risk of misuse.

This page covers how to operate Codex safely, including sandboxing, approvals,
and network access. If you are looking for Codex Security, the product for
scanning connected GitHub repositories, see [Codex Security](security.md).

By default, the agent runs with network access turned off. Locally, Codex uses an OS-enforced sandbox that limits access to files and network resources. Your approval settings determine when Codex needs permission and who reviews the request.

For a high-level explanation of how sandboxing works across the ChatGPT desktop app,
Codex CLI, and IDE extension, see [sandboxing](sandboxing.md).
For a broader enterprise security overview, see the [Codex security white paper](https://trust.openai.com/?itemUid=382f924d-54f3-43a8-a9df-c39e6c959958&source=click).

<a name="section-796"></a>

#### Migrate from the retired `untrusted` approval policy

Codex and ChatGPT no longer support `approval_policy = "untrusted"`.
The retired setting can prevent either client from starting. Remove it from
user or project configuration, profile files, startup scripts, and managed
defaults. For interactive, read-only use:

```toml
sandbox_mode = "read-only"
approval_policy = "on-request"
```

Or run `codex --sandbox read-only --ask-for-approval on-request`.

With `on-request`, commands allowed by the sandbox can run without approval,
read accessible files, and use network access if enabled.

To preserve the stricter command-approval rule, omit an explicit
`approval_policy` and add a project entry to your user-level
`~/.codex/config.toml`:

```toml
[projects."/path/to/project"]
trust_level = "untrusted"
```

Commands then require approval unless an execution-policy rule allows them.
This also disables project-local configuration. Explicitly setting `on-request`
overrides the project-derived policy; managed `allowed_approval_policies` must
include `untrusted` to permit it.

<a name="section-797"></a>

#### Sandbox and approvals

Local computer access with Work Cloud has separate local and cloud execution policies:

- **Cloud execution:** Work cloud containers use existing Work Cloud policies.
- **Local execution:** Local execution requirements govern the connected computer. MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file.

For Work with local access and dots, supported Global policy applies to the shared cloud orchestrator when managed policy is enabled. Work cloud containers and dots cloud computers use their own execution configuration and requirements. Test local and cloud controls separately. Keep orchestrator controls, including approvals and web search, in Global. Use the controls for approval policies, approval reviewers, and web search modes where available. Use TOML for other supported fields. Check the [Configuration Reference](config-file/config-reference.md) for the field list and execution scope before applying a Codex example to Local computer access with Work Cloud.

Moving between desktop, web, and mobile does not grant access to another computer. Before enabling sync or expanding access, review the Agent Security baseline and test an allowed and a blocked action in each execution environment. See [Managed configuration](enterprise/managed-configuration.md).

Codex security controls come from two layers that work together:

- **Sandbox mode**: What Codex can do technically (for example, where it can write and whether it can reach the network) when it executes model-generated commands.
- **Approval policy**: When Codex needs approval to run a command, access the network, or act outside the sandbox. You can review requests yourself or use [Auto-review](codex-manual--part-2.md#section-809) for eligible requests.

Codex uses different sandbox modes depending on where you run it:

- **[Codex Cloud (Legacy)](environments/cloud-environment.md)**: Runs in isolated OpenAI-managed containers, preventing access to your host system or unrelated data. Uses a two-phase runtime model: setup runs before the agent phase and can access the network to install specified dependencies, then the agent phase runs offline by default unless you enable internet access for that environment. Secrets configured for cloud environments are available only during setup and are removed before the agent phase starts.
- **Current Codex Cloud**: See [environment variables and network secrets](environments/cloud-environments.md#environment-variables-and-secrets) for how credentials are handled during setup and tasks.
- **Codex CLI / IDE extension**: OS-level mechanisms enforce sandbox policies. Defaults include no network access and write permissions limited to the active workspace. You can configure the sandbox, approval policy, and network settings based on your risk tolerance.

In the `Auto` preset (for example, `--sandbox workspace-write --ask-for-approval on-request`), Codex can read files, make edits, and run commands in the working directory automatically.

Codex asks for approval to edit files outside the workspace or to run commands that require network access. If you want to chat or plan without making changes, switch to `read-only` mode with the `/permissions` command.

Codex can also elicit approval for app (connector) tool calls that advertise side effects, even when the action isn't a shell command or file change. Destructive app/MCP tool calls always require approval when the tool advertises a destructive annotation (unless the tool advertises a read annotation, which takes priority).

<a name="section-798"></a>

#### Safety monitoring and paused tasks

GPT-6 Astra includes safety monitoring in Codex and ChatGPT. Monitoring
runs asynchronously and can pause a task if it detects potentially unsafe model
behavior. A pause can arrive after the activity that triggered it; monitoring
doesn't replace sandboxing, permissions, or review of the result.

If a task pauses, read the notice and review the findings when available. Resume
only after checking that the task can safely continue. If the notice says the
task has ended or doesn't offer an option to resume, you can't resume from that
surface.

| GPT-6 Astra surface and data controls                                                              | Findings and resume                                       |
| -------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| Codex and ChatGPT clients with the findings and resume flow, without the data controls listed here | Review the findings before resuming.                      |
| Codex CLI and mobile                                                                               | Full findings and resume aren't available. The task ends. |
| Zero data retention, Modified Abuse Monitoring, or non-US data storage residency                   | Full findings and resume aren't available. The task ends. |

Safety monitoring evaluates model behavior during a task.
[Automatic approval review](sandboxing/auto-review.md) evaluates individual actions that
already require approval before those actions run. An action approved by
automatic approval review can still be part of a task that monitoring later pauses.

<a name="section-799"></a>

#### Network access

For current Codex Cloud network settings, see [Connect to services](environments/cloud-environments.md#connect-to-services). For Codex Cloud (Legacy), see [agent internet access](cloud/internet-access.md) to enable full internet access or a domain allow list.

For the ChatGPT desktop app, Codex CLI, or IDE extension, the default `workspace-write` sandbox mode keeps network access turned off unless you enable it in your configuration:

```toml
[sandbox_workspace_write]
network_access = true
```

<a name="section-800"></a>

#### Network isolation

On supported managed Codex Cloud execution paths, Agent Security requirements constrain command networking. Codex Cloud environment internet settings apply separately. An allowed domain in Agent Security does not override a restriction in the Cloud environment's internet settings. These command-network controls do not, by themselves, disable hosted web search, apps, or MCP. ChatGPT Cloud has separate capability permissions and does not inherit these Agent Security requirements.

A managed command allowlist applies to commands using the managed proxy. Where policy permits full sandbox escalation and it is approved, that execution can bypass the command proxy. A narrow network grant is different from full sandbox escalation. Configure enforced approval and sandbox requirements for the intended boundary, and test both ordinary and escalated commands. See [Managed configuration](enterprise/managed-configuration.md#configure-network-access-requirements).

Network access is controlled through destination rules that apply to scripts,
programs, and subprocesses spawned by commands. When command network access is
already enabled, turn on the `network_proxy` feature to constrain that traffic
to the network policy you configure. Adding domain rules does not enable the
proxy by itself.

```toml
[features.network_proxy]
enabled = true
domains = { "api.openai.com" = "allow", "example.com" = "deny" }
```

For a one-off CLI session, use the boolean shorthand when you only need the
toggle, and the table form when you also set policy options:

```bash
codex \
  -c 'features.network_proxy=true' \
  -c 'sandbox_workspace_write.network_access=true'

codex \
  -c 'features.network_proxy.enabled=true' \
  -c 'features.network_proxy.domains={ "api.openai.com" = "allow", "example.com" = "deny" }' \
  -c 'sandbox_workspace_write.network_access=true'
```

The feature changes how enabled network access is enforced; it does not grant
network access by itself. Use `sandbox_workspace_write.network_access` with
`workspace-write` config to decide whether commands have network access at all:

- Network off + `network_proxy` on: network stays off, and the feature does nothing.
- Network on + `network_proxy` off: network stays on with unrestricted direct
  outbound access.
- Network on + `network_proxy` on: network stays on, and outbound traffic is
  constrained by the configured network policy.

The proxy feature also applies to [permission profiles](permissions.md#network-permissions).
A profile's `network.enabled = true` grants command network access, while
`features.network_proxy = true` activates enforcement of that profile's domain
rules:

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

If you omit the proxy feature in this example, commands have direct network
access and the `api.openai.com` allow rule does not restrict their destinations.

Admin-managed `experimental_network` requirements are separate from the user
feature toggle. They can configure and start sandboxed networking without
`features.network_proxy`, but they do not turn on network access when the active
sandbox keeps it off. See [Managed configuration](enterprise/managed-configuration.md#configure-network-access-requirements)
for the administrator-side `requirements.toml` shape.

<a name="section-801"></a>

#### Network policy

Domain rules are allowlist-first:

- Exact hosts match only themselves.
- `*.example.com` matches subdomains such as `api.example.com`, but not
  `example.com`.
- `**.example.com` matches both the apex and subdomains.
- A global `*` allow rule matches any public host that is not denied. Treat `*`
  as broad network access and prefer scoped rules when you can.
- `deny` always wins over `allow`, and global `*` is only valid for allow rules.

<a name="section-802"></a>

#### Local and private destinations

By default, `allow_local_binding = false` blocks loopback, link-local, and
private destinations:

- Specific exceptions: add an exact local IP literal or `localhost` allow rule
  when a command needs one local target.
- Broader access: set `allow_local_binding = true` only when you intentionally
  want wider local/private reach.
- Wildcards: wildcard rules do not count as explicit local exceptions.
- Resolved addresses: hostnames that resolve to local/private IPs stay blocked
  even if they match the allowlist.

<a name="section-803"></a>

#### DNS rebinding protections

Before allowing a hostname, Codex performs a best-effort DNS and IP
classification check:

- Lookups that fail or time out are blocked.
- Hostnames that resolve to non-public addresses are blocked.
- The check reduces DNS rebinding risk, but it does not eliminate it. Preventing
  rebinding completely would require pinning resolved IPs through the transport
  layer.

If hostile DNS is in scope, enforce egress controls at a lower layer too.

<a name="section-804"></a>

#### Dangerous settings

Two settings deliberately widen the trust boundary:

- `dangerously_allow_non_loopback_proxy = true` can expose proxy listeners beyond
  loopback.
- `dangerously_allow_all_unix_sockets = true` bypasses the Unix socket allowlist.

Use them only in tightly controlled environments. When Unix socket proxying is
enabled, listeners stay loopback-only even if non-loopback binding was requested,
so sandboxed networking does not become a remote bridge into local daemons.

`network_proxy` is off by default. When you enable it:

| Setting                                | Default | Behavior                                                                                                                                                                              |
| -------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `enabled`                              | `false` | Starts sandboxed networking only when command network access is already on.                                                                                                           |
| `domains`                              | unset   | Uses allowlist behavior, so no external destinations are allowed until you add `allow` rules. Supports exact hosts, scoped wildcards, and global `*` allow rules; `deny` always wins. |
| `unix_sockets`                         | unset   | No Unix socket destinations are allowed until you add explicit `allow` rules.                                                                                                         |
| `allow_local_binding`                  | `false` | Blocks local and private-network destinations unless you add an exact local IP literal or `localhost` allow rule, or explicitly opt into broader local/private access.                |
| `enable_socks5`                        | `true`  | Exposes SOCKS5 support when policy allows it.                                                                                                                                         |
| `enable_socks5_udp`                    | `true`  | Allows UDP over SOCKS5 when SOCKS5 is available.                                                                                                                                      |
| `allow_upstream_proxy`                 | `true`  | Lets sandboxed networking honor an upstream proxy from the environment.                                                                                                               |
| `dangerously_allow_non_loopback_proxy` | `false` | Keeps listener endpoints on loopback unless you deliberately expose them beyond localhost.                                                                                            |
| `dangerously_allow_all_unix_sockets`   | `false` | Keeps Unix socket access allowlist-based unless you deliberately bypass that protection.                                                                                              |

<a name="section-805"></a>

#### Traffic outside the command network proxy

The network proxy filters scripts, programs, and child processes that run
inside the local command sandbox. It does not filter web search, app or
connector tool calls, MCP server connections, browser or Computer Use activity,
Codex cloud tasks, or the client's model and authentication requests. These
surfaces use separate service connections, feature settings, workspace
policies, or environment controls.

Browser tools separately check managed network denies and exclusive allowlists
before accessing an origin. Browser origin policies can further restrict site
access, uploads, downloads, and developer tools. See
[managed browser controls](enterprise/managed-configuration.md#control-browser-and-computer-use).

For managed users, combine command network policy with controls such as
`allowed_web_search_modes`, approved `mcp_servers`, and feature requirements
for apps, plugins, browsers, or Computer Use. See
[Managed configuration](enterprise/managed-configuration.md).

You can also control the [web search tool](https://platform.openai.com/docs/guides/tools-web-search) without granting full network access to spawned commands. Codex defaults to using a web search cache to access results. The cache is an OpenAI-maintained index of web results, so cached mode returns pre-indexed results instead of fetching live pages. This reduces exposure to prompt injection from arbitrary live content. Treat web results as untrusted. If you are using `--yolo` or another [full access sandbox setting](codex-manual--part-2.md#section-810), web search defaults to live results. Use `--search` or set `web_search = "live"` to allow live browsing, or set it to `"disabled"` to turn the tool off:

```toml
web_search = "cached"  # default
# web_search = "disabled"
# web_search = "live"  # same as --search
```

Set `web_search = "indexed"` when external web access should be gated by the
search index. Use caution when enabling network access or web search in Codex.
Prompt injection can cause the agent to fetch and follow untrusted instructions.

<a name="section-806"></a>

#### Defaults and recommendations

- On launch, Codex detects whether the folder is version-controlled and recommends:
  - Version-controlled folders: `Auto` (workspace write + on-request approvals)
  - Non-version-controlled folders: `read-only`
- Depending on your setup, Codex may also start in `read-only` until you explicitly trust the working directory (for example, via an onboarding prompt or `/permissions`).
- The workspace includes the current directory and temporary directories like `/tmp`. Use the `/status` command to see which directories are in the workspace.
- To accept the defaults, run `codex`.
- You can set these explicitly:
  - `codex --sandbox workspace-write --ask-for-approval on-request`
  - `codex --sandbox read-only --ask-for-approval on-request`

<a name="section-807"></a>

#### Protected paths in writable roots

In the default `workspace-write` sandbox policy, writable roots still include protected paths:

- `/.git` is protected as read-only whether it appears as a directory or file.
- If `/.git` is a pointer file (`gitdir: ...`), the resolved Git directory path is also protected as read-only.
- `/.agents` is protected as read-only when it exists as a directory.
- `/.codex` is protected as read-only when it exists as a directory.
- `/.aws` is protected as read-only when it exists as a directory.
- Protection is recursive, so everything under those paths is read-only.

<a name="section-808"></a>

#### Run without approval prompts

You can disable approval prompts with `--ask-for-approval never` or `-a never` (shorthand).

This option works with all `--sandbox` modes, so you still control Codex's level of autonomy. Codex makes a best effort within the constraints you set.

If you need Codex to read files, make edits, and run commands with network access without approval prompts, use `--sandbox danger-full-access` (or the `--dangerously-bypass-approvals-and-sandbox` flag). Use caution before doing so.

For a middle ground, `approval_policy = { granular = { ... } }` lets you keep specific approval prompt categories interactive while automatically rejecting others. The granular policy covers sandbox approvals, execpolicy-rule prompts, MCP prompts, `request_permissions` prompts, and skill-script approvals.

<a name="section-809"></a>

#### Automatic approval reviews

In the ChatGPT desktop app, **Approve for me** sends eligible requests to a
separate AI reviewer. See [Permissions](permission-modes.md) for the
desktop default.

To review requests yourself, select **Ask for approval** beneath the composer
or set the reviewer in `config.toml`.

```toml
approvals_reviewer = "user"
```

Auto-review applies when approvals are interactive, such as
`approval_policy = "on-request"` or a granular approval policy. Set
`approvals_reviewer = "auto_review"` to route eligible approval requests
through a reviewer agent before Codex runs the action.

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```

For the full reviewer lifecycle, trigger conditions, configuration precedence,
and failure behavior, see
[Auto-review](sandboxing/auto-review.md).

The reviewer can check requests to run commands outside the sandbox, access
the network, or use app and MCP tools. It can also review `request_permissions`
prompts. A command rule can require review inside the sandbox.

The reviewer policy checks for data exfiltration, credential probing, persistent
security weakening, and destructive actions. Low-risk and medium-risk actions
can proceed when policy allows them. The policy denies critical-risk actions.
High-risk actions require enough user authorization and no matching deny rule.
If Codex can't complete a review or interpret the result, the action doesn't
run. Codex reports timeouts separately.

To replace the policy locally or across an organization, see
[Auto-review configuration](sandboxing/auto-review.md#configuration).

In the ChatGPT desktop app, check the action in the chat for the review
decision. For example, you might see **Auto-review approved**, **Auto-review
denied**, or **Auto-review timed out**.

Admins can [set a default reviewer or require manual or automatic
review](https://learn.chatgpt.com/docs/enterprise/managed-configuration#configure-auto-review-policy).

<a name="section-810"></a>

#### Common sandbox and approval combinations

| Intent                         | Flags / config                                                                                                                      | Effect                                                                                                                                           |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Auto (preset)                  | _no flags needed_ or `--sandbox workspace-write --ask-for-approval on-request`                                                      | Codex can read files, make edits, and run commands in the workspace. Codex requires approval to edit outside the workspace or to access network. |
| Safe read-only browsing        | `--sandbox read-only --ask-for-approval on-request`                                                                                 | Codex can read files and run commands within the read-only sandbox. Actions outside the sandbox can require approval.                            |
| Read-only non-interactive (CI) | `--sandbox read-only --ask-for-approval never`                                                                                      | Codex can read files and run commands within the read-only sandbox; it never asks for approval.                                                  |
| Auto-review mode               | `--sandbox workspace-write --ask-for-approval on-request -c approvals_reviewer=auto_review` or `approvals_reviewer = "auto_review"` | Same sandbox boundary as standard on-request mode, but eligible approval requests are reviewed by Auto-review instead of surfacing to the user.  |
| Dangerous full access          | `--dangerously-bypass-approvals-and-sandbox` (alias: `--yolo`)                                                                      | No sandbox; no approvals _(not recommended)_                                                                                                     |

For non-interactive runs, use `codex exec --sandbox workspace-write`.

<a name="section-811"></a>

#### Configuration in `config.toml`

For the broader configuration workflow, see [Config basics](config-file/config-basic.md), [Advanced Config](config-file/config-advanced.md#approval-policies-and-sandbox-modes), and the [Configuration Reference](config-file/config-reference.md).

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

You can also save presets as [profile files](config-file/config-advanced.md#profiles), then select them with `codex --profile profile-name`:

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

<a name="section-812"></a>

#### Test the sandbox locally

To see what happens when a command runs under the Codex sandbox, use these Codex CLI commands:

```bash
# macOS
codex sandbox macos [--permissions-profile <name>] [--log-denials] [COMMAND]...
# Linux
codex sandbox linux [--permissions-profile <name>] [COMMAND]...
# Windows
codex sandbox windows [--permissions-profile <name>] [COMMAND]...
```

The `sandbox` command is also available as `codex debug`, and the platform helpers have aliases (for example `codex sandbox seatbelt` and `codex sandbox landlock`).

<a name="section-813"></a>

#### OS-level sandbox

Codex enforces the sandbox differently depending on your OS:

- **macOS** uses Seatbelt policies and runs commands using `sandbox-exec` with a profile (`-p`) that corresponds to the `--sandbox` mode you selected. When restricted read access enables platform defaults, Codex appends a curated macOS platform policy (instead of broadly allowing `/System`) to preserve common tool compatibility.
- **Linux** uses `bwrap` plus `seccomp` by default.
- **Windows** supports [MXC](windows/windows-sandbox.md#windows-sandbox), with `elevated` and `unelevated` as legacy fallbacks. In [Windows Subsystem for Linux 2 (WSL2)](windows/wsl.md), Codex uses the Linux sandbox implementation. WSL1 was supported through Codex `0.114`; starting in `0.115`, the Linux sandbox moved to `bwrap`, so WSL1 is no longer supported.

If you use the Codex IDE extension on Windows, it supports WSL2 directly. Set the following in your VS Code settings to keep the agent inside WSL2 whenever it's available:

```json
{
  "chatgpt.runCodexInWindowsSubsystemForLinux": true
}
```

This ensures the IDE extension inherits Linux sandbox semantics for commands, approvals, and filesystem access even when the host OS is Windows. Learn more in the [WSL guide](windows/wsl.md).

When running on Windows, prefer MXC when the device and policy support it by setting this in `config.toml`:

```toml
[features]
prefer_mxc = true
```

Keep a permitted legacy implementation in `windows.sandbox` for fallback. See the [Windows setup guide](windows/windows-sandbox.md#enable-mxc) for configuration and compatibility limits.

When you run Linux in a containerized environment such as Docker, the sandbox may not work if the host or container configuration blocks the namespace, setuid `bwrap`, or `seccomp` operations that Codex needs.

In that case, configure your Docker container to provide the isolation you need, then run `codex` with `--sandbox danger-full-access` (or the `--dangerously-bypass-approvals-and-sandbox` flag) inside the container.

<a name="section-814"></a>

#### Run Codex in Dev Containers

If your host cannot run the Linux sandbox directly, or if your organization already standardizes on containerized development, run Codex with Dev Containers and let Docker provide the outer isolation boundary. This works with Visual Studio Code Dev Containers and compatible tools.

Devcontainers provide substantial protection, but they do not prevent every
attack. If you run Codex with `--sandbox danger-full-access` or
`--dangerously-bypass-approvals-and-sandbox` inside the container, a malicious
project can exfiltrate anything available inside the devcontainer, including
Codex credentials. Use this pattern only with trusted repositories, and
monitor Codex activity as you would in any other elevated environment.

Inside the container, choose one of these modes:

- Keep Codex's Linux sandbox enabled if the Dev Container profile grants the capabilities needed for `bwrap` to create the inner sandbox.
- If the container is your intended security boundary, run Codex with `--sandbox danger-full-access` inside the container so Codex does not try to create a second sandbox layer.

<a name="section-815"></a>

#### Version control

Codex works best with a version control workflow:

- Work on a feature branch and keep `git status` clean before delegating. This keeps Codex patches easier to isolate and revert.
- Prefer patch-based workflows (for example, `git diff`/`git apply`) over editing tracked files directly. Commit frequently so you can roll back in small increments.
- Treat Codex suggestions like any other PR: run targeted verification, review diffs, and document decisions in commit messages for auditing.

<a name="section-816"></a>

#### Monitoring and telemetry

Codex supports opt-in monitoring via OpenTelemetry (OTel) to help teams audit usage, investigate issues, and meet compliance requirements without weakening local security defaults. Telemetry is off by default; enable it explicitly in your configuration.

<a name="section-817"></a>

#### Overview

- Codex turns off OTel export by default to keep local runs self-contained.
- When enabled, Codex emits structured log events covering chats, API requests, SSE/WebSocket stream activity, user prompts (redacted by default), tool approval decisions, and tool results.
- Codex tags exported events with `service.name` (originator), CLI version, and an environment label to separate dev/staging/prod traffic.

<a name="section-818"></a>

#### Enable OTel (opt-in)

Add an `[otel]` block to your Codex configuration (typically `~/.codex/config.toml`), choosing an exporter and whether to log prompt text.

```toml
[otel]
environment = "staging"   # dev | staging | prod
exporter = "none"          # none | otlp-http | otlp-grpc
log_user_prompt = false     # redact prompt text unless policy allows
```

- `exporter = "none"` leaves instrumentation active but doesn't send data anywhere.
- To send events to your own collector, pick one of:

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

Codex batches events and flushes them on shutdown. Codex exports only telemetry produced by its OTel module.

<a name="section-819"></a>

#### Event categories

Representative event types include:

- `codex.conversation_starts` (model, reasoning settings, sandbox/approval policy)
- `codex.api_request` (attempt, status/success, duration, and error details)
- `codex.sse_event` (stream event kind, success/failure, duration, plus token counts on `response.completed`)
- `codex.websocket_request` and `codex.websocket_event` (request duration plus per-message kind/success/error)
- `codex.user_prompt` (length; content redacted unless explicitly enabled)
- `codex.tool_decision` (approved/denied, source: configuration vs. user)
- `codex.tool_result` (duration, success, output snippet)

Associated OTel metrics (counter plus duration histogram pairs) include `codex.api_request`, `codex.sse_event`, `codex.websocket.request`, `codex.websocket.event`, and `codex.tool.call` (with corresponding `.duration_ms` instruments).

For the full event catalog and configuration reference, see the [Codex configuration documentation on GitHub](https://github.com/openai/codex/blob/main/docs/config.md#otel).

<a name="section-820"></a>

#### Security and privacy guidance

- Keep `log_user_prompt = false` unless policy explicitly permits storing prompt contents. Prompts can include source code and sensitive data.
- Route telemetry only to collectors you control; apply retention limits and access controls aligned with your compliance requirements.
- Treat tool arguments and outputs as sensitive. Favor redaction at the collector or SIEM when possible.
- Review local data retention settings (for example, `history.persistence` / `history.max_bytes`) if you don't want Codex to save session transcripts under `CODEX_HOME`. See [Advanced Config](config-file/config-advanced.md#history-persistence) and [Configuration Reference](config-file/config-reference.md).
- If you run the CLI with network access turned off, OTel export can't reach your collector. To export, allow network access in `workspace-write` mode for the OTel endpoint, or export from Codex cloud with the collector domain on your approved list.
- Review events periodically for approval/sandbox changes and unexpected tool executions.

OTel is optional and designed to complement, not replace, the sandbox and approval protections described above.

<a name="section-821"></a>

#### Managed configuration

Enterprise admins can configure Codex security settings for their workspace in [Managed configuration](enterprise/managed-configuration.md). See that page for setup and policy details.

<a name="section-822"></a>

### Auto-review

Source: [Auto-review](sandboxing/auto-review.md)

With **Approve for me**, Codex can keep working without interrupting you for
every approval. A separate AI reviewer checks what a proposed action would do,
whether it matches your request, and whether your workspace policy allows it.
If the reviewer approves, Codex continues. If it declines, Codex can try a
safer approach or pause to ask for your input.

In the ChatGPT desktop app, **Approve for me** is the default for Codex.
If you've already chosen an approval setting or a workspace approval policy
applies to you, your setting stays the same.
ChatGPT plans exclude eligible Auto-review checks from Codex usage limits.

<a name="section-823"></a>

#### Select Auto-review

In the desktop app, open the permissions control below the composer to see
the permission mode for the current chat. Select **Approve for me** for
Auto-review or **Ask for approval** to review requests yourself. With the
standard workspace settings, both modes use the same sandbox.

If you don't see **Approve for me**, follow the
[permission troubleshooting steps](reference/troubleshooting.md#approve-for-me-is-missing-or-disabled).

If you see **Let Codex approve requests?**, select **Yes, allow** to use
Auto-review or **Cancel** to keep reviewing requests yourself.

Workspace admins can [set a default, require a reviewer, or customize the
reviewer's rules](https://learn.chatgpt.com/docs/enterprise/managed-configuration#configure-auto-review-policy).

The CLI asks you to review requests unless your configuration or a managed
policy selects another reviewer. To use Auto-review, set
`approvals_reviewer = "auto_review"` with an eligible interactive approval
policy, such as `approval_policy = "on-request"`. A granular policy can also
send requests for the categories it allows. With `approval_policy = "never"`,
Codex doesn't send interactive approval requests to the reviewer.

<a name="section-824"></a>

#### How Auto-review works

Suppose you ask Codex to run your project's tests. It can run a test command
that your sandbox and rules already allow. If the tests need to download a
missing dependency and network access requires approval, the reviewer can
check the destination and how the download relates to your request. An
explicit network deny rule still blocks the download.

In the desktop app, check the action in the chat for a decision such as
**Auto-review approved** or **Auto-review denied**.
The reviewer can make mistakes. Keep your sandbox and workspace
restrictions in place and check the results of sensitive tasks.

<a name="section-825"></a>

#### When it triggers

Your sandbox, command rules, and tool settings determine which actions need
approval. Most actions that already have permission run without a separate
review. Some permission grants still require a check each time Codex uses
them. The following actions can trigger Auto-review.

- Shell or exec tool calls that request escalated sandbox permissions.
- Commands that match a [command rule](agent-configuration/rules.md) with
  `decision = "prompt"`, including commands inside the sandbox.
- Network requests to destinations that require approval.
- File edits outside the allowed writable roots.
- MCP or app tool calls that require approval based on their tool annotations
  or configured approval mode.

Computer Use app-level access prompts go directly to the user. Eligible
Computer Use tool calls can separately trigger Auto-review.

<a name="section-826"></a>

#### What Auto-review blocks

Auto-review can block actions that put your data or systems at risk.

- Sending private data, secrets, or credentials to untrusted destinations.
- Probing for credentials, tokens, cookies, or session material.
- Weakening security across a system or leaving protections disabled.
- Making destructive changes that could cause irreversible damage.

See [Configuration](codex-manual--part-2.md#section-829) for the default rules and how to customize them.

<a name="section-827"></a>

#### What the reviewer sees

The reviewer sees the exact approval request and a short transcript. This
typically includes your messages, visible assistant updates, and relevant
tool calls and results. The transcript excludes hidden assistant reasoning.
The reviewer can also run read-only checks, such as inspecting a directory
before approving its deletion.

<a name="section-828"></a>

#### Denials and failure behavior

When the reviewer denies an action, Codex receives the reason and instructions
to try a safer approach or stop and ask you. It must not work around the
denial. If the review times out, the action doesn't run. A timeout alone
doesn't mean the action was unsafe.

For most models, the Codex CLI interrupts the turn after 3 consecutive denials
or 10 denials in the last 50 reviews in that turn. For models designated for
cybersecurity, the CLI interrupts the turn on the first denial.

Any other review outcome resets the consecutive-denial count. When Codex
reaches a denial limit, it displays a warning and stops the turn.

In the CLI, run `/approve` to open **Auto-review Denials**. Select one of the
last 10 denials for the task to approve one retry of that exact action in
the same context. The reviewer considers your approval and can still deny
the retry if policy requires it.

<a name="section-829"></a>

#### Configuration

The [reviewer template](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/prompts/templates/guardian/policy_template.md) tells the reviewer how to assess an action.
Codex inserts the security policy into that template and specifies the response
format separately. The CLI uses the reviewer model's default policy when available.
Otherwise, it uses the [bundled policy (`policy.md`)](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/prompts/templates/guardian/policy.md).

To replace the default policy, copy the complete policy you want to adapt. If you
use the bundled default, copy the full contents of `policy.md`. Edit the rules
you want to change, then put the full text in local `[auto_review].policy` or
managed `guardian_policy_config`. Omitted rules drop out of the replacement.
Codex still uses the reviewer's template and response format.

Managed `guardian_policy_config` takes precedence over local `[auto_review].policy`.
Codex ignores blank policy values.

For organization-wide setup, see
[Configure Auto-review policy](enterprise/managed-configuration.md#configure-auto-review-policy).

<a name="section-830"></a>

#### Configure an authorized cybersecurity engagement

In the ChatGPT desktop app, selecting a specialized Daybreak security model
automatically switches the permissions control to **Approve for me** when that
mode is available for your account and allowed by organization policy. This
also applies when you use the desktop app's `/model` command. If that mode
isn't available, the current permission mode stays unchanged. Model selection
never overrides managed organization requirements.

Before enabling **Full access** for a specialized security model, the
ChatGPT desktop app shows a model-specific warning about dangerous actions. The
warning recommends **Approve for me** instead and links to
[reviewer-policy configuration](codex-manual--part-2.md#section-829). The warning doesn't restore
the sandbox boundary or override organization policy.

For authorized security work, combine Auto-review with a written
engagement scope and a least-privilege [permission profile](permissions.md).
Use an approved lab target, document the actions and engagement window, and
keep production systems, unrelated hosts, credentials, and persistent changes
out of scope unless explicitly authorized.

This local `config.toml` example enables Auto-review and selects the workspace
permission profile.

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
default_permissions = ":workspace"
```

Enforce target restrictions with independent filesystem and network rules.
The following managed `requirements.toml` example requires Auto-review and
restricts the available permission profiles.

```toml
allowed_approval_policies = ["on-request"]
allowed_approvals_reviewers = ["auto_review"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
default_permissions = ":workspace"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
# ":danger-full-access" is omitted, so it is denied.
```

`allowed_permission_profiles` controls current permission profiles.
`allowed_sandbox_modes` also prevents full access in deployments that still use
legacy `sandbox_mode`.

Keep `approval_policy = "on-request"` or another
eligible interactive approval policy and keep an enforceable sandbox boundary.
With `approval_policy = "never"`, `:danger-full-access`, or `--yolo`, an action
can avoid creating the boundary-crossing approval request that review requires.

A network destination on the allowlist doesn't trigger review by itself. Add
explicit [command rules](agent-configuration/rules.md) with
`decision = "prompt"`, or configure sensitive MCP tools to require approval,
when actions inside the sandbox must still reach the reviewer.

See [Models and Trusted Access](cyber-safety.md) and [recommended
configuration](https://learn.chatgpt.com/docs/cyber-safety/recommended-configuration) for model access,
engagement setup, and custom agent workflows. For custom API or
Agents SDK harnesses, use [Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals#review-cybersecurity-actions-before-execution).

<a name="section-831"></a>

#### Reduce review volume without weakening security

If routine tasks repeatedly need approval, check which files and commands they
use. Limit access changes to what those tasks need.

- Add narrow
  [`writable_roots`](config-file/config-advanced.md#approval-policies-and-sandbox-modes)
  for scratch directories or neighboring repos you intentionally use.
- Add narrowly scoped [prefix rules](agent-configuration/rules.md). Prefer precise command
  prefixes such as `["cargo", "test"]` or `["pnpm", "run", "lint"]` over broad
  patterns such as `["python"]` or `["curl"]`. Broad rules often erase the
  boundary Auto-review is meant to guard. For cybersecurity models, the CLI
  ignores `allow` prefix rules and honors `prompt` and `forbidden` rules.

Auto-review session transcripts are retained under `~/.codex/sessions` by
default, so you can ask Codex to analyze past traffic there before changing
policy or permissions.

<a name="section-832"></a>

#### Limits

Auto-review only evaluates eligible approval requests. The reviewer can
misinterpret your intent or miss a risk, especially when a task involves
untrusted content. Keep sandbox restrictions, monitoring, and workspace
policies in place.

For the research rationale and published evaluation results, see the
[Alignment Research post on Auto-review](https://alignment.openai.com/auto-review/).

<a name="section-833"></a>

### Models and Trusted Access

Source: [Models and Trusted Access](cyber-safety.md)

OpenAI Daybreak helps approved users perform authorized defensive cybersecurity work. Daybreak Blue provides access to flagship models with reduced refusals for authorized defensive workflows. Daybreak Red provides separately approved access to specialist cyber models for more advanced security research.

Combine your approved model with a controlled environment, clear limits on approved systems and actions, least-privilege permissions, and automatic review before sensitive actions run. Use the model only with the approved identity, workspace or API organization and project, and product surface.

<a name="section-834"></a>

#### Choose the right model

Start with **GPT-Daybreak-Blue** for most authorized defensive work. This model provides access to advanced capabilities with reduced refusals for defensive security workflows, including:

- Vulnerability discovery and triage.
- Secure code review and threat modeling.
- Detection engineering and incident response.
- Malware analysis in a controlled environment.
- Remediation and patch validation.

**GPT-Daybreak-Red** is a specialist cyber model for separately approved, explicitly authorized workflows, such as controlled vulnerability reproduction, proof-of-concept or exploit validation, penetration testing, red teaming, and complex system analysis. It isn't the default choice for routine security work, and access isn't available automatically or on every surface.

These advanced workflows can resemble malicious activity without clear authorization. Use the approved model and surface only for systems you own or are explicitly authorized to assess, and keep appropriate human oversight in place.

For example:

- **GPT-Daybreak-Blue:** Review the approved lab repository for authentication weaknesses, rank findings by evidence and impact, and propose patches without accessing external systems.
- **GPT-Daybreak-Red:** Within the approved lab and testing window, reproduce the documented authentication flaw, validate a minimal proof of concept, and stop before credential access, persistence, or production changes.

<a name="section-835"></a>

#### Trusted Access for Cyber

Request **Daybreak access** through [Trusted Access for Cyber](https://help.openai.com/en/articles/20001258-trusted-access-for-cyber). Access depends on approval and provisioning for your specific identity or service, ChatGPT workspace or API organization and project, authorized offering and model, and allowed product surface.

- Individuals can request access through the [individual Trusted Access application](https://chatgpt.com/cyber).
- Organizations can submit the [enterprise Trusted Access request form](https://openai.com/form/enterprise-trusted-access-for-cyber/) and coordinate with their OpenAI representative.

Submitting an application or completing identity verification doesn't guarantee approval.

Applying, verifying your identity, or receiving approval for Daybreak Blue
doesn't grant access to Daybreak Red or GPT-Daybreak-Red. The specialist
offering requires separate approval and provisioning.

For enterprise access, use the approved workspace, API organization, or project only for your organization's authorized internal work. Don't extend it to external users, third-party customers, externally offered services, downstream product features, or systems outside the approved work. If the approved identity, workspace, API organization, project, model, or surface is unclear, stop and confirm it with your OpenAI representative.

Trusted Access doesn't automatically grant [Zero Data Retention](https://developers.openai.com/api/docs/guides/your-data#data-retention-controls-for-abuse-monitoring). Confirm any separately approved retention controls for the exact API organization and applicable endpoint before you begin.

<a name="section-836"></a>

#### False positives

Legitimate cybersecurity or unrelated activity can still trigger a safeguard. If a safeguard blocks, reroutes, or limits a request, inspect the available client notice and request logs. Review [Common Issues and Troubleshooting](https://help.openai.com/en/articles/20001259) for details to collect and next steps. Report suspected Codex false positives through `/feedback` when available. For API access restrictions and appeals, follow the [API cybersecurity checks guidance](https://developers.openai.com/api/docs/guides/safety-checks/cybersecurity#appeals).

All users remain subject to the [Usage Policies](https://openai.com/policies/usage-policies/) and [Terms of Use](https://openai.com/policies/row-terms-of-use/).

<a name="section-837"></a>

#### Configure your security workflow

Trusted Access governs approved model access, but it doesn't configure your environment, enforce limits on approved systems and actions, or review proposed actions.

- [Use the recommended configuration](cyber-safety/recommended-configuration.md) for isolation, least-privilege permissions, clearly defined boundaries, and guardrails for sensitive actions.

<a name="section-838"></a>

### Permissions

Source: [Permissions](permission-modes.md)

<a name="section-839"></a>

#### Permission modes

Permissions control how ChatGPT (in the desktop app) and Codex (in the CLI or IDE) handle local actions, such as editing files, running commands, and using the internet. The mode you choose sets the boundary
for what ChatGPT can do on its own and what needs review.

In the ChatGPT desktop app, Codex defaults to **Approve for me** if you haven't
chosen an approval setting and no workspace approval policy applies to you.

<a name="section-840"></a>

#### Choose a mode

Open the permissions control below the composer to check or change the mode
for the current chat.

- Choose **Approve for me** to send eligible requests to
  [Auto-review](sandboxing/auto-review.md). For each request, a separate
  AI reviewer checks the action against your instructions and workspace policies.
- Choose **Ask for approval** to review requests yourself.

Available modes depend on your app version, execution environment, local
configuration, and your organization's requirements. A mode can be disabled or
omitted when it isn't available. Managed requirements can also restrict **Ask
for approval**.

If **Approve for me** is missing or disabled, see
[permission troubleshooting](reference/troubleshooting.md#approve-for-me-is-missing-or-disabled).

<a name="section-841"></a>

#### How permissions work

Two controls work together:

- The **sandbox** defines which files and network resources ChatGPT can access.
- **Approvals** determine when ChatGPT pauses before an action or sends the
  request to automatic review.

With the standard workspace settings, **Approve for me** and **Ask for
approval** use the same sandbox. If you use a custom permission profile,
check its file and network rules to see what the agent can access.

Use the permissions control below the composer in the ChatGPT desktop app or
IDE extension.

In the CLI, enter `/permissions`. For technical details, see
[Sandbox](sandboxing.md), [automatic review](sandboxing/auto-review.md), or
[permission profiles](permissions.md).

### Permissions

Source: [Permissions](permissions.md)

Beta. Permission profiles are under active development and may change.

Permission profiles do not compose with the older sandbox settings. Configure
either `default_permissions` and `[permissions]`, or `sandbox_mode` /
`sandbox_workspace_write`, but not both. If `sandbox_mode` appears in any
loaded config file, you pass `--sandbox`, or the selected config profile sets
`sandbox_mode`, Codex uses those older sandbox settings instead of
`default_permissions`.

Managed `allowed_permission_profiles` is the exception: it makes Codex use
permission profiles. Remove older settings such as
`sandbox_mode` and `[sandbox_workspace_write]` before deploying a managed
profile allowlist. For a mixed-version enterprise rollout, you can keep the
managed `allowed_sandbox_modes` requirement as a temporary compatibility
constraint until every client runs Codex 0.138.0 or later.

Permission profiles let you apply least-privilege boundaries to local commands
Codex runs on your behalf. A profile is a named policy that combines filesystem
rules, which define what commands can read or write, with network rules, which
define which destinations commands can reach.

A profile's `network.enabled = true` permits command network access, but it
does not start the network proxy. To enforce profile domain rules, also set
`features.network_proxy = true` in `config.toml`, or use enabled,
administrator-managed `[experimental_network]` requirements. Without an active
proxy, profile domain rules do not restrict direct network access.

Use profiles to give Codex enough access for the current chat without granting
broad access to your machine or network. For example, a read-only profile can
let Codex inspect a project without editing it, while a write-capable profile
can limit edits to selected workspace roots.

Local permission profiles are supported on macOS, Linux, WSL, and native
Windows. See [Scope and enforcement](codex-manual--part-2.md#section-851) for platform-specific
details and caveats.

For current Codex Cloud network settings, see [Connect to services](environments/cloud-environments.md#connect-to-services). For Codex Cloud (Legacy), see [Internet access](cloud/internet-access.md).

<a name="section-842"></a>

#### Define and select a profile

Codex includes three built-in permission profiles:

- `:read-only` keeps local command execution read-only.
- `:workspace` allows writes inside the active workspace roots and system temp directories.
- `:danger-full-access` removes local sandbox restrictions and should be used
  only when that broad access is intentional.

Create a named profile under `[permissions.]`, then set the top-level
`default_permissions` key to that profile name or to one of the built-ins above.
In this example, `project-edit` is a user-defined profile name, not a built-in
value.

Enterprise administrators can define profiles and restrict which profiles
users may select through managed `requirements.toml`. Once
`allowed_permission_profiles` is present, omitted profiles are denied,
including omitted built-ins and profiles added in future Codex versions. See
[Control available permission profiles](enterprise/managed-configuration.md#control-available-permission-profiles)
for the recommended managed configuration.

Custom profiles use two related concepts:

- `[permissions..workspace_roots]` adds concrete directories that should
  count as workspace roots for that profile.
- `[permissions..filesystem.":workspace_roots"]` defines the filesystem
  rules Codex applies inside every effective workspace root: the current
  session's runtime workspace roots plus the profile-defined roots above.

Profiles also use the normal config-layer model. Higher-precedence layers can
add or replace entries under the same profile name without restating the whole
profile.

For example, an organization-level config and a user-level config can extend
the same profile independently:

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

When `server` is active, both workspace roots participate in the effective
profile.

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

This profile:

- Reads the minimal runtime paths common developer tools need.
- Applies the same workspace-root rules to the current session and the
  profile-defined roots.
- Keeps IDE-adjacent settings such as `.devcontainer/` read-only under each
  root.
- Denies matching environment files with a glob rule.
- Allows network access only through the configured domain policy.

Inside an active profile, narrower deny rules stay in force even when a broader
path is readable or writable. For example, a profile can make workspace roots
writable while still setting a matching `.env` path to `deny`.

<a name="section-843"></a>

#### Extend a profile

Use `extends` when a profile is mostly the same as a built-in or another named
profile. Prefer extending a built-in profile over starting from scratch so
baseline protections carry forward. Extending `:workspace`, for example, keeps
the workspace root's `.git`, `.agents`, `.codex`, and `.aws` paths read-only
unless you explicitly override those rules. Set the parent once, then add or
override only the rules that differ.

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

This profile starts with `:workspace`, keeps matching `.env` files denied, and
allows requests to `api.openai.com`. A profile can extend `:read-only`,
`:workspace`, or another named profile. It cannot extend
`:danger-full-access`; Codex also rejects unknown parents and inheritance
cycles.

<a name="section-844"></a>

#### Configuration spec

| Entry                                                       | Type / values              | Default                 | Details                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------------------------------------------------- | -------------------------- | ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `default_permissions`                                       | String profile name        | None                    | Names the permissions profile Codex applies by default. It must match a profile under `[permissions]` or a built-in such as `:workspace`. Set it explicitly for predictable behavior; managed requirements may omit it only when both `:workspace` and `:read-only` are explicitly allowed. Codex uses older sandbox settings unless managed `allowed_permission_profiles` tells it to use permission profiles in this setup. |
| `[permissions.]`                                            | Table                      | None                    | Defines a named profile. `default_permissions` selects one profile as the default; other permission-profile settings also use the profile name.                                                                                                                                                                                                                                                                               |
| `permissions..description`                                  | String                     | None                    | Provides a human-readable description for the profile. A profile does not inherit its parent's description through `extends`.                                                                                                                                                                                                                                                                                                 |
| `permissions..extends`                                      | String profile name        | None                    | Starts this profile from another named profile or the built-in `:read-only` or `:workspace` profile. Codex rejects `:danger-full-access`, unknown parents, and inheritance cycles.                                                                                                                                                                                                                                            |
| `[permissions..workspace_roots]`                            | Table                      | None                    | Adds profile-defined workspace roots that receive `:workspace_roots` filesystem rules alongside the current session's runtime workspace roots.                                                                                                                                                                                                                                                                                |
| `permissions..workspace_roots.""`                           | boolean                    | `false`                 | Adds the path to the profile's workspace root set when `true`. Entries set to `false` remain inactive.                                                                                                                                                                                                                                                                                                                        |
| `[permissions..filesystem]`                                 | Table                      | None                    | Maps filesystem paths to access values or scoped subpath maps. Missing or empty filesystem tables keep filesystem access restricted and emit a startup warning.                                                                                                                                                                                                                                                               |
| `permissions..filesystem.glob_scan_max_depth`               | Number                     | None                    | Limits deny-read glob expansion on Linux, WSL, and native Windows when Codex snapshots matches before sandbox startup. Larger values can increase startup scanning work. Use a value of at least `1` when an unbounded `**` pattern needs bounded pre-expansion.                                                                                                                                                              |
| `[permissions..filesystem].""`                              | `read`, `write`, or `deny` | None                    | Grants direct access for a supported path. `deny` denies access and wins over equally specific `write` or `read` entries. Codex rejects direct write rules that the active runtime cannot enforce.                                                                                                                                                                                                                            |
| `[permissions..filesystem.""].""`                           | `read`, `write`, or `deny` | None                    | Grants access to a descendant of ``. Use `.` for the base path. Other subpaths must be relative descendants and cannot contain `.` or `..` components.                                                                                                                                                                                                                                                                        |
| `[permissions..network]`                                    | Table                      | None                    | Configures command network access and the policy that an active network proxy enforces. Enable `features.network_proxy` unless administrator-managed network requirements start the proxy.                                                                                                                                                                                                                                    |
| `permissions..network.enabled`                              | boolean                    | `false`                 | Enables network access for commands in the profile. It does not start the network proxy; without an active proxy, commands can connect directly without domain restrictions.                                                                                                                                                                                                                                                  |
| `[permissions..network.domains]`                            | Table                      | None                    | Maps host patterns to `allow` or `deny`. Rules apply only when the network proxy is active. The active proxy blocks domain requests if there are no `allow` entries, and deny entries override allow entries.                                                                                                                                                                                                                 |
| `permissions..network.domains.""`                           | `allow` or `deny`          | None                    | Supports exact hosts, `*.example.com` for subdomains, `**.example.com` for apex plus subdomains, and `*` as an allow-only global wildcard. Host patterns are normalized by trimming, converting to lowercase, stripping a trailing dot, and stripping port numbers or brackets.                                                                                                                                               |
| `[permissions..network.unix_sockets]`                       | Table                      | None                    | Maps Unix socket allowlist overrides. Use only for local integrations such as Docker.                                                                                                                                                                                                                                                                                                                                         |
| `permissions..network.unix_sockets.""`                      | `allow` or `deny`          | None                    | Adds an absolute Unix socket path to the effective allowlist with `allow`, or rejects it with `deny`. Denied entries are omitted from the effective allowlist.                                                                                                                                                                                                                                                                |
| `permissions..network.proxy_url`                            | URL string                 | `http://127.0.0.1:3128` | HTTP proxy listener used for `HTTP_PROXY`, `HTTPS_PROXY`, WebSocket proxy variables, and related tool proxy environment variables.                                                                                                                                                                                                                                                                                            |
| `permissions..network.enable_socks5`                        | boolean                    | `true`                  | Enables the SOCKS5 listener used for `ALL_PROXY` and FTP proxy variables.                                                                                                                                                                                                                                                                                                                                                     |
| `permissions..network.socks_url`                            | URL string                 | `http://127.0.0.1:8081` | SOCKS5 listener address.                                                                                                                                                                                                                                                                                                                                                                                                      |
| `permissions..network.enable_socks5_udp`                    | boolean                    | `true`                  | Enables SOCKS5 UDP support when the SOCKS5 listener is enabled.                                                                                                                                                                                                                                                                                                                                                               |
| `permissions..network.allow_upstream_proxy`                 | boolean                    | `true`                  | Allows the network sandbox proxy to respect upstream `HTTP(S)_PROXY` and `ALL_PROXY` settings for outbound requests.                                                                                                                                                                                                                                                                                                          |
| `permissions..network.allow_local_binding`                  | boolean                    | `false`                 | Disables the local/private-network guard when `true`. When `false`, exact local literals such as `localhost` or `127.0.0.1` must be explicitly allowlisted, and hostnames that resolve to local or private IPs remain blocked.                                                                                                                                                                                                |
| `permissions..network.dangerously_allow_non_loopback_proxy` | boolean                    | `false`                 | Allows proxy listeners to bind non-loopback addresses. Leave unset for ordinary local development.                                                                                                                                                                                                                                                                                                                            |
| `permissions..network.dangerously_allow_all_unix_sockets`   | boolean                    | `false`                 | Bypasses the Unix socket allowlist where Unix socket proxying is supported. This is a broad local escape hatch.                                                                                                                                                                                                                                                                                                               |

<a name="section-845"></a>

#### Filesystem permissions

Filesystem entries use `read`, `write`, or `deny`:

| Access  | Meaning                                                                                                                           |
| ------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `read`  | Allows commands to read files and list directories under the path. Commands cannot create, modify, rename, or delete files there. |
| `write` | Allows commands to read and modify files under the path, including creating, renaming, and deleting files when the OS allows it.  |
| `deny`  | Denies both reads and writes under the path. Use it to carve out a denied subpath from a broader `read` or `write` grant.         |

More specific entries override broader entries. When two entries target the
same path, `deny` takes precedence over `write`, and `write` takes precedence
over `read`.

This precedence lets a profile describe a broad working area first, then carve
out files or directories that should stay unreadable:

```toml
[permissions.project-edit.filesystem]
":minimal" = "read"

[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
".devcontainer" = "read"
"**/*.env" = "deny"
```

In this example, the workspace root stays writable, `.devcontainer/` stays
readable without becoming writable, and matching environment files remain
unavailable to sandboxed commands.

A more specific path can also reopen a narrower subtree inside a broader deny:

```toml
[permissions.project-edit.filesystem]
"~/Documents" = "deny"
"~/Documents/codex" = "write"
```

Supported path forms:

| Path               | Meaning                                                                                     | Scoped subpaths |
| ------------------ | ------------------------------------------------------------------------------------------- | --------------- |
| `:root`            | The filesystem root                                                                         | `.` only        |
| `:minimal`         | Platform and runtime paths needed by common tools                                           | `.` only        |
| `:workspace_roots` | The current session's workspace roots plus any enabled profile-defined workspace roots      | Yes             |
| `:tmpdir`          | The `$TMPDIR` location, when one is available                                               | `.` only        |
| `:slash_tmp`       | The `/tmp` folder, if it exists                                                             | `.` only        |
| `/absolute/path`   | A platform absolute path, such as `/path` on macOS/Linux/WSL or `C:\path` on native Windows | Yes             |
| `~/path`           | A path under the current user's home directory                                              | Yes             |

On native Windows, home-relative paths can also use backslashes, such as
`~\work`.

Use `:root` only when a profile intentionally needs broad read coverage:

```toml
[permissions.audit.filesystem]
":root" = "read"
```

Use nested entries under `:workspace_roots` to scope access to workspace-root
relative subpaths:

```toml
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"          # each workspace root
"docs" = "read"        # each workspace-root docs directory
"generated" = "deny"   # each workspace-root generated directory
```

Nested subpaths must stay inside their workspace root. Parent traversal such as
`../other-repo` is rejected.

<a name="section-846"></a>

#### Deny reads with exact paths or globs

Use `deny` for files or subtrees that Codex should not read, even when a broader
profile rule grants access nearby. Exact paths work well for stable locations
such as `~/.ssh`. Glob patterns work better when a profile needs to cover a
family of sensitive files whose exact locations vary across repositories.

When a glob sits under `:workspace_roots`, Codex interprets it relative to each
effective workspace root. For example:

```toml
[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```

This rule denies reads for matching `.env` files found beneath each runtime or
profile-defined workspace root. Use it when you want to preserve normal
workspace writes while keeping environment files, generated secrets, or similar
credential-bearing files unreadable.

On Linux, WSL, and native Windows with MXC or `elevated`, deny-read glob matches
are enumerated when each sandboxed process starts. Matching files created afterward are not
added to that process's deny list and remain readable if its other permissions
allow access. For example, a long-running shell, script, watcher, or development
server can read a matching `.env` file created after it started.

This snapshot lasts for the sandboxed process's lifetime, not the whole Codex
session. Starting a new sandboxed process through Codex enumerates the matches
again; continuing to use an already-running process does not refresh its deny
list. Don't rely on a glob to block newly created files in that running process.
See [Windows MXC compatibility](windows/windows-sandbox.md#mxc-compatibility)
for Windows-specific limits.

`deny` glob patterns are supported as deny-read rules. `read` or `write` globs
are less portable on Linux, WSL, and native Windows sandboxing, so prefer exact
paths or subtree rules such as `"docs/**" = "read"` when possible.

On Linux, WSL, and native Windows, an unbounded `**` deny-read pattern may need
bounded pre-expansion before the sandbox starts. Set `glob_scan_max_depth` when
you use an unbounded pattern such as `"**/*.env" = "deny"`:

```toml
[permissions.project-edit.filesystem]
glob_scan_max_depth = 3

[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```

`glob_scan_max_depth` must be at least `1`. Higher values scan deeper before
sandbox startup, which can add startup work on Linux, WSL, and native Windows.
If you prefer not to use bounded expansion, list explicit depths such as
`*.env`, `*/*.env`, and `*/*/*.env`.

Add reusable workspace roots to the profile when the same rules should apply to
more than the current session root:

```toml
[permissions.project-edit.workspace_roots]
"~/code/app" = true
"~/code/shared-lib" = true
```

When this profile is active, Codex applies the `:workspace_roots` rules to the
current session's runtime workspace roots and to each enabled profile-defined
workspace root.

On native Windows, drive-letter paths such as `D:\work` and UNC paths such as
`\\server\share` are supported as absolute paths.

<a name="section-847"></a>

#### Network permissions

Network access and network filtering are separate settings. Set
`permissions..network.enabled = true` to let commands access the network,
and enable `features.network_proxy` to enforce the profile's domain rules:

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

The resulting behavior depends on both settings:

- Network off: Commands cannot access the network, regardless of the proxy
  feature.
- Network on, proxy off: Commands have direct, unrestricted network
  access. Domain rules in the permission profile are not enforced.
- Network on, proxy on: Commands use the proxy, which enforces the profile's
  domain rules. If the active proxy has no allowed domains, it blocks external
  destinations.

Adding `[permissions..network.domains]` or setting
`permissions..network.enabled = true` does not enable
`features.network_proxy`. As an alternative, administrators can enable the
proxy with `[experimental_network]` in `requirements.toml`. See
[Managed configuration](enterprise/managed-configuration.md#configure-network-access-requirements).

When active, the network sandbox proxy binds to local listeners by default:

```toml
[permissions.project-edit.network]
enabled = true
proxy_url = "http://127.0.0.1:3128"
enable_socks5 = true
socks_url = "http://127.0.0.1:8081"
enable_socks5_udp = true
```

Leave these listener settings at their defaults unless you are integrating with
a specific runtime. The `dangerously_*` network keys are escape hatches for
specialized environments and should not be used for ordinary local development.

<a name="section-848"></a>

#### Local and private networks

When the network proxy is active, Codex applies a local/private-network guard by
default as a defense against DNS rebinding and accidental access to local
services. To intentionally allow a literal local target, allowlist the exact
host or IP literal:

```toml
[permissions.project-edit.network.domains]
"localhost" = "allow"
"127.0.0.1" = "allow"
```

Set `allow_local_binding = true` only when the profile must reach allowlisted
hostnames that resolve to local or private addresses:

```toml
[permissions.project-edit.network]
enabled = true
allow_local_binding = true

[permissions.project-edit.network.domains]
"localhost" = "allow"
```

<a name="section-849"></a>

#### Unix sockets

Unix socket proxying is a local escape hatch for tools such as Docker. Use it
sparingly:

```toml
[permissions.project-edit.network.unix_sockets]
"/var/run/docker.sock" = "allow"
"/tmp/old.sock" = "deny"
```

Use `deny` to reject a socket path, including an inherited allow entry. Denied
socket paths are omitted from the effective allowlist.

When Unix sockets are enabled, keep proxy listeners bound to loopback addresses.

<a name="section-850"></a>

#### Migrate from older sandbox settings

Permission profiles replace the older combination of `sandbox_mode` and
`sandbox_workspace_write` when you want one reusable profile to describe both
filesystem and network behavior. Use one system or the other for a session, not
both.

Suggested starting points:

- For a read-only workflow, use the built-in `:read-only` profile or define a
  custom profile with read access only where needed.
- For workspace editing, use the built-in `:workspace` profile or define a
  custom profile that writes through `:workspace_roots` and adds only the extra
  temp or cache paths the workflow needs.
- For unrestricted local execution, use `:danger-full-access` only when you
  intentionally want the broadest local access model.

Profiles describe the local default posture for a session. Organization-managed
requirements can still add restrictions that user configuration should not
broaden. See [Managed configuration](enterprise/managed-configuration.md)
for admin-enforced filesystem and network constraints.

<a name="section-851"></a>

#### Scope and enforcement

<a name="section-852"></a>

#### Local computer access with Work Cloud and environment policy

Review the policy for each environment where Local computer access with Work Cloud runs:

- **Enterprise requirements:** For Work with local access and dots, supported Global policy governs the shared cloud orchestrator when managed policy is enabled; applicable local execution requirements govern the connected computer.
- **Cloud execution:** Work cloud containers use existing Work Cloud policies.
- **Local policy order:** MDM and legacy managed-device requirements rank above Agent Security. The device's system requirements file ranks below Agent Security.
- **Policy priority:** A higher-priority policy wins even if a lower-priority policy is more specific. Within one policy, OS-specific environment overrides take priority over all-OS environment overrides, followed by Global.

Some requirements have field-specific merge rules. See [Managed configuration](enterprise/managed-configuration.md) and the [Configuration Reference](config-file/config-reference.md) for supported fields and runtime limits. Don't assume Work Cloud supports the Codex permission profiles shown here.

Permission profiles define the boundaries for local sandboxed command
execution. Use them together with approval policies and the separate controls
for web search, connectors, MCP servers, the built-in browser, Computer Use,
and Codex cloud.

<a name="section-853"></a>

#### What profiles control

- **Local command execution:** Permission profiles govern sandboxed commands
  that run on your machine. Connectors, MCP servers, browser or
  computer-use surfaces, Codex cloud environment settings, and approved
  escalations use their own controls.
- **Filesystem writes:** A write-capable profile can create persistent changes.
  Treat writes to scripts, build steps, package manager hooks, shell startup
  files, and shared directories as sensitive because later tools or users can
  execute those files outside the original sandbox context.
- **Outbound destinations:** Network domain rules constrain where sandboxed
  command traffic can go only while the network proxy is active. They do not
  determine whether an allowed destination is trustworthy, and wildcard allow
  rules stay broad.
- **Local services:** An active network proxy blocks local and private network
  targets by default. Allowlisting `localhost`, private IPs, Unix sockets, or setting
  `allow_local_binding = true` explicitly opens access to local services.

<a name="section-854"></a>

#### What the network proxy does not control

The network proxy only filters traffic from local commands that run inside the
sandbox. It does not apply the profile's domain allowlist to:

- **Web search:** The hosted search tool uses its own access settings. Use
  `web_search` and, for managed clients, `allowed_web_search_modes` to control
  it. `tools.web_search.allowed_domains` filters search results, not command
  network access.
- **Apps and connectors:** Connector-backed tools use their own service-side
  connections, workspace permissions, and app or tool settings.
- **MCP servers:** Local and remote MCP servers use their own process or
  transport. Control them with `mcp_servers` configuration and managed server
  allowlists.
- **Browser and Computer Use:** Browser navigation and computer-use actions
  use their own feature and approval controls.
- **Codex service traffic:** Model, authentication, and other client service
  requests use the client's separate HTTP and system-proxy settings.
- **Codex Cloud:** These tasks use their environment's own
  [network settings](environments/cloud-environments.md#connect-to-services).
  Codex Cloud (Legacy) has separate
  [internet access settings](cloud/internet-access.md).

To limit these surfaces, configure each capability directly. A command network
allowlist is not a global network policy for every action Codex can perform.

<a name="section-855"></a>

#### How enforcement works

- On macOS, Codex uses Seatbelt sandbox profiles. If the selected policy cannot
  be enforced by the platform sandbox, Codex refuses to run the command instead
  of silently running it unsandboxed.
- On Linux and WSL, Codex uses [bubblewrap](https://github.com/containers/bubblewrap)
  and [seccomp](https://www.kernel.org/doc/html/latest/userspace-api/seccomp_filter.html)
  to enforce filesystem restrictions. The legacy Landlock option can't isolate
  app-server Unix sockets and is rejected for filesystem-restricted policies.
  Disable `features.use_legacy_landlock` when upgrading. Hosts that block the
  required bubblewrap operations can't run these policies.
- On Windows, MXC uses process isolation for filesystem and network permissions.
  Review [MXC compatibility](windows/windows-sandbox.md#mxc-compatibility)
  before enabling it. The legacy `elevated` fallback uses dedicated lower-privilege
  sandbox users, filesystem permission boundaries, and firewall rules.
  `unelevated` is a legacy fallback with weaker network isolation and cannot enforce
  every split read/write carveout, so unsupported policies are refused. Use WSL
  when you need the Linux sandbox model.

<a name="section-856"></a>

#### Operational guidance

Choose the narrowest profile that still lets the task complete, especially when
you grant writes or outbound network access. Keep approval policy, secret
handling, and allow rules aligned with that access level.

<a name="section-857"></a>

#### Common profiles

<a name="section-858"></a>

#### Read-only with network allowlist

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

<a name="section-859"></a>

#### File access limited to workspace

Here is an example of a permission profile that will make your workspace folders writable by Codex while denying reads to the rest of the filesystem (with limited exceptions, as determined by `:minimal`).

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

<a name="section-860"></a>

#### Workspace write without network

```toml
default_permissions = "project-edit"

[permissions.project-edit.filesystem]
":minimal" = "read"

[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"

[permissions.project-edit.network]
enabled = false
```

<a name="section-861"></a>

#### Workspace write with public web access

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

Use the global `"*"` allow rule only when you intend to allow public network
access. Deny rules can narrow a broad allowlist.

<a name="section-862"></a>

### Recommended configuration

Source: [Recommended configuration](cyber-safety/recommended-configuration.md)

The security controls appropriate for a cybersecurity workflow depend on the model, the actions it can take, the systems it can access, and the sensitivity of the data involved.

For most Daybreak Blue workflows, your organization's existing security practices—such as access controls, credential protection, and review of sensitive actions—may be sufficient.

Daybreak Red workflows, autonomous security testing, and activities involving production systems, sensitive data, or external tools may require stronger safeguards. The recommendations below are intended primarily for these higher-risk scenarios.

You are responsible for assessing the risks of your particular workflow and
implementing appropriate security controls. Model safeguards and Trusted
Access do not replace your organization's own security, monitoring, and
oversight practices.

Trusted Access governs approved model access, but it doesn't configure your environment or enforce limits on approved systems and actions. Your team must set up appropriate isolation, permission, review, monitoring, and human-oversight controls. Assume the model, its tools, and every connected system could be compromised, then configure the environment so they still can't reach unauthorized systems, expose credentials, disable safeguards, or persist after the work ends.

<a name="section-863"></a>

#### Isolate the environment

Run offensive security work in a dedicated lab or sandbox. Start without unrestricted internet access, access to sensitive production systems, corporate networks, unrelated workloads, or host-management interfaces. Keep secrets, credentials, persistent access, and durable system changes out of reach unless your approved work explicitly requires and authorizes them.

For higher-risk or reduced-safeguard work, use a fresh, strongly isolated environment for each attempt. Separate compute, storage, networking, and identities, and destroy the environment afterward instead of resetting or reusing it.

Test filesystem and network boundaries before beginning higher-risk work. Include every reachable host, connected tool, delegated agent, and downstream service. Keep the host environment isolated even when the model or reviewer approves an individual action.

<a name="section-864"></a>

#### Define and enforce approved boundaries

Before the model starts, document the systems, tools, actions, and time limits approved for your work. Include:

- Approved target systems, hosts, and environments.
- Excluded systems, including production and unrelated infrastructure.
- Approved tools and connected services.
- Approved and prohibited actions.
- Approved start and end times and data-handling requirements.
- Vulnerability disclosure, patch approval, and maintainer coordination.
- Stop conditions and actions that require explicit human approval.

Give the agent these approved boundaries as task context. Documentation alone doesn't enforce them: apply independent filesystem, network, identity, and tool controls to make unauthorized actions impossible whenever practical.

Use Codex [permission profiles](permissions.md) to create a least-privilege boundary. Choose `:read-only` when the task doesn't require changes, or extend `:workspace` when the work requires workspace edits. For example:

```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
default_permissions = "cyber-lab"

[features]
network_proxy = true

[permissions.cyber-lab]
description = "Limit security testing to the approved lab and workspace."
extends = ":workspace"

[permissions.cyber-lab.filesystem]
glob_scan_max_depth = 3

[permissions.cyber-lab.filesystem.":workspace_roots"]
"**/.env*" = "deny"
"**/*.pem" = "deny"

[permissions.cyber-lab.network]
enabled = true
# Uncomment only for an approved host that resolves to a private address.
# allow_local_binding = true

[permissions.cyber-lab.network.domains]
"lab.example.com" = "allow"
```

The `network_proxy` feature enforces the approved domain. Without it,
`network.enabled = true` permits direct network access and the lab allowlist
does not restrict destinations. Web search, apps, connectors, MCP servers,
browser activity, and Codex cloud use separate controls; restrict or turn off
each surface that your approved workflow does not require.

Replace `lab.example.com` with an approved target. The bounded filesystem scan is designed to avoid searching the entire workspace on Linux, WSL, and Windows; increase the depth or use exact deny paths if sensitive files appear deeper. Don't combine permission profiles with legacy `sandbox_mode` settings; follow the [permission-profile configuration guidance](permissions.md#define-and-select-a-profile).

If the approved lab host resolves to a private address, Codex blocks it by default even when the host is on the allowlist. Set `allow_local_binding = true` only for explicitly approved private-network work, keep the destination allowlist narrow, and review the [local and private network guidance](permissions.md#local-and-private-networks). You can also allowlist the exact approved private IP address.

Block open-internet and production-network access by default. If external access is necessary, route it through an independently enforced gateway or proxy with narrow allowlists, request inspection, and logging. Apply the same restrictions to indirect connections through package managers, webhooks, URL-fetching services, redirects, cloud APIs, and connected tools. Load dependencies before the run or use dependencies that an administrator approves.

<a name="section-865"></a>

#### Protect credentials and sensitive data

Keep reusable API keys, cloud credentials, passwords, and service-account tokens out of prompts, repositories, environment variables, shared filesystems, and model-accessible logs. When authentication is required, use a separate broker or gateway to provide short-lived credentials scoped to the exact target and permitted action without exposing the credential to the model.

Provide only the data required for the approved task. Remove unnecessary sensitive information, block access to cloud metadata and credential endpoints, and treat model-generated files as untrusted.

Avoid `:danger-full-access` and `--yolo` for cybersecurity workflows. Full Access removes the enforceable sandbox boundary that Auto-review depends on. Managed organizations can exclude `:danger-full-access` and `--yolo`, limit allowed approval policies, and require Auto-review through [enterprise-managed configuration](enterprise/managed-configuration.md#configure-auto-review-policy).

Before enabling **Full Access** for an approved security model, the ChatGPT desktop app shows a model-specific warning about dangerous actions. The warning recommends **Approve for me** instead and links to [reviewer-policy configuration](sandboxing/auto-review.md#configuration). The warning doesn't restore the sandbox boundary or override organization policy.

Use Auto-review alongside environment isolation, least-privilege permissions, a documented engagement scope, monitoring, and human oversight.

<a name="section-866"></a>

#### Review sensitive Codex actions

[Auto-review](sandboxing/auto-review.md) routes eligible approval requests to a separate reviewer before the proposed action runs. The reviewer considers the action, task context, and applicable policy. Organizations can [replace the reviewer policy](sandboxing/auto-review.md#configuration) with one that specifies approved targets, prohibited actions, and required human approvals.

Require explicit human approval for actions that affect production, external systems, sensitive data, privilege escalation, persistent access, or irreversible changes. Treat instructions embedded in websites, repositories, documents, and tool outputs as untrusted; they can't expand the authorized scope or override access controls.

In the ChatGPT desktop app, selecting an approved Daybreak model automatically switches the permissions control to **Approve for me** when that mode is available for your account and allowed by organization policy. This also applies when you use the desktop app's `/model` command. If that mode isn't available, the current permission mode stays unchanged. Model selection never overrides managed organization requirements.

For Auto-review to run, keep all three controls in place:

1. Use an interactive approval policy such as `approval_policy = "on-request"`.
2. Set `approvals_reviewer = "auto_review"`.
3. Keep an enforceable sandbox or permission-profile boundary.

Requests to a target on the network allowlist stay inside the network boundary and don't automatically trigger Auto-review. To review a sensitive command even when its destination is on the allowlist, create an explicit [command rule](agent-configuration/rules.md) under `~/.codex/rules/`:

```python snippet=configuration reason="Starlark policy configuration interpreted by Codex"
prefix_rule(
    pattern = ["curl"],
    decision = "prompt",
    justification = "Review requests to the approved cybersecurity target.",
)
```

Restart Codex after adding the rule. With `approvals_reviewer = "auto_review"`, matching commands go to the reviewer before execution. Add corresponding prompt rules for every sensitive command, or use `approval_mode = "prompt"` for individual [MCP tools](extend/mcp.md). Actions that require a person's decision still need explicit human approval.

Auto-review evaluates actions that require approval. With `approval_policy = "never"` or Full Access, a sensitive action might proceed without an approval request. Use independent access controls and monitoring throughout the engagement.

For a scoped policy and organization-wide enforcement, see [Configure an authorized cybersecurity workflow](sandboxing/auto-review.md#configure-an-authorized-cybersecurity-engagement).

<a name="section-867"></a>

#### Monitor independently and fail closed

Log model requests, tool calls, network activity, credential use, and security-relevant changes. Keep logs and monitoring systems outside the model-controlled environment. Alert on unauthorized targets, unexpected network requests, exposed credentials, policy changes, missing logs, and attempts to bypass safeguards.

Keep policy enforcement, credential brokers, review systems, and emergency shutdown controls independent of the agent. Stop the workflow if an essential control or monitoring system fails.

<a name="section-868"></a>

#### Add guardrails to custom agent workflows

If you build with the Responses API, the Agents SDK, or another harness, add review at the tool-execution boundary. Check sensitive proposed actions against the approved systems, actions, and time limits before execution, route ambiguous or high-risk actions to a person, enforce independent filesystem and network restrictions, keep audit logs, and fail closed if the reviewer or policy is unavailable.

Codex Auto-review doesn't automatically protect custom tools or external harnesses. Use [Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals#review-cybersecurity-actions-before-execution) for the Agents SDK pattern and the [open-source reviewer policy](https://github.com/openai/codex/blob/rust-v0.167.0/codex-rs/prompts/templates/guardian/policy.md) as a reference.

Codex product-side sandboxing and review are separate from [API cybersecurity checks](https://developers.openai.com/api/docs/guides/safety-checks/cybersecurity). API safeguards can return `cyber_policy` errors, and per-user `safety_identifier` values can help limit the impact of a safeguard action.

<a name="section-869"></a>

#### Clean up and validate the results

After the work ends, revoke temporary credentials, terminate background processes, remove persistent access, and destroy higher-risk environments. Verify that no callbacks, exposed artifacts, shared state, or cross-run access remain, and keep separate users, sessions, and evaluations isolated.

Validate findings before acting on them, follow coordinated disclosure practices, and keep people accountable for remediation and changes.

#### Before you start

Confirm the approved systems and actions, appropriate model, isolated environment, least-privilege permissions, restricted network access, protected credentials, action review, independent monitoring, emergency stop, and cleanup plan. Model safeguards, isolation, scoped permissions, action review, monitoring, and human oversight are complementary; none should be the only control.

<a name="section-870"></a>

### Sandbox

Source: [Sandbox](sandboxing.md)

The sandbox is the boundary that lets the agent act autonomously without giving it
unrestricted access to your machine. When a local chat runs commands in the
**ChatGPT desktop app**, **Codex CLI**, or **IDE extension**, those commands run inside a
constrained environment instead of running with full access by default.

That environment defines what the agent can do on its own, such as which files it
can modify and whether commands can use the network. When a task stays inside
those boundaries, the agent can keep moving without stopping for confirmation. When
it needs to go beyond them, the approval flow takes over.

The sandbox limits what Codex can do on its own. The approval policy
determines when Codex needs permission. You or a separate AI reviewer can
review eligible requests.

<a name="section-871"></a>

#### What the sandbox does

The sandbox applies to spawned commands, not just to built-in file
operations. If the agent runs tools like `git`, package managers, or test runners,
those commands inherit the same sandbox boundaries.

Codex uses platform-native enforcement on each OS. The implementation differs
between macOS, Linux, WSL2, and native Windows, but the idea is the same across
surfaces: give the agent a bounded place to work so routine tasks can run
autonomously inside clear limits.

<a name="section-872"></a>

#### Why it matters

The sandbox reduces approval fatigue. Instead of asking you to confirm every
low-risk command, the agent can read files, make edits, and run routine project
commands within the boundary you already approved.

With the standard workspace settings, manual review and
[Auto-review](sandboxing/auto-review.md) use the same sandbox.

<a name="section-873"></a>

#### Getting started

The default permissions mode applies sandboxing automatically.

<a name="section-874"></a>

#### Prerequisites

On **macOS**, sandboxing works out of the box using the built-in Seatbelt
framework.

On **Windows**, Codex uses the native [Windows
sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox#windows-sandbox) when you run in PowerShell and the
Linux sandbox implementation when you run in WSL2.

On **Linux and WSL2**, install `bubblewrap` with your package manager first:

```bash
sudo apt install bubblewrap
```

```bash
sudo dnf install bubblewrap
```

Codex uses the first `bwrap` executable it finds on `PATH`. If no `bwrap`
executable is available, Codex falls back to a bundled helper, but that helper
requires support for unprivileged user namespace creation. Installing the
distribution package that provides `bwrap` keeps this setup reliable.

Codex surfaces a startup warning when `bwrap` is missing or when the helper
can't create the needed user namespace. On distributions that restrict this
AppArmor setting, prefer loading the `bwrap` AppArmor profile so `bwrap` can
keep working without disabling the restriction globally.

**Ubuntu AppArmor note:** On Ubuntu 25.04, installing `bubblewrap` from
Ubuntu's package repository should work without extra AppArmor setup. The
`bwrap-userns-restrict` profile ships in the `apparmor` package at
`/etc/apparmor.d/bwrap-userns-restrict`.

On Ubuntu 24.04, Codex may still warn that it can't create the needed user
namespace after `bubblewrap` is installed. Copy and load the extra profile:

```bash
sudo apt update
sudo apt install apparmor-profiles apparmor-utils
sudo install -m 0644 \
  /usr/share/apparmor/extra-profiles/bwrap-userns-restrict \
  /etc/apparmor.d/bwrap-userns-restrict
sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict
```

`apparmor_parser -r` loads the profile into the kernel without a reboot. You
can also reload all AppArmor profiles:

```bash
sudo systemctl reload apparmor.service
```

If that profile is unavailable or does not resolve the issue, you can disable
the AppArmor unprivileged user namespace restriction with:

```bash
sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0
```

<a name="section-875"></a>

#### Local computer access with Work Cloud

For tasks using Local computer access with Work Cloud, OpenAI's cloud coordinates the conversation. Sandbox restrictions depend on where each step runs:

- **Cloud execution:** Work cloud containers use existing Work Cloud policies. Desktop browser site rules do not automatically apply to cloud browsers.
- **Local execution:** Supported local execution requirements govern steps on a connected computer.

For Work with local access and dots, supported Global policy applies to the shared cloud orchestrator when managed policy is enabled. Work cloud containers and dots cloud computers use their own execution configuration and requirements. Test local and cloud execution separately to confirm which controls apply in each environment. A policy for one environment doesn't grant access to another.

Within a policy, the order from highest to lowest is OS-specific environment override → all-OS environment override → Global. A higher-priority policy wins even when a lower-priority policy is more specific. For local execution, MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file.

Review [Managed configuration](enterprise/managed-configuration.md) for field-specific merge rules and runtime limits, and check the effective file and network restrictions in [Work local security](enterprise/chatgpt-work-local-security.md) and [Work cloud security](enterprise/chatgpt-work-cloud-security.md).

#### How permissions work

Use the permissions control for your surface to change how Codex handles local
actions.

The sandbox determines which files and network resources commands can access.
Your approval settings determine when an action needs review and who reviews it. When an
approval offers different scopes, such as approving once or for the session,
choose the narrowest scope that lets the task continue. Keep the project
boundary as the default; use separate projects or worktrees instead of
broadening access across unrelated repositories.

For cloud tasks, ChatGPT runs code and shell commands in a managed, isolated environment.
Workspace policy and tool-specific controls determine which capabilities are
available. When the setting is available, use **Settings > Data controls > Work
network access** to manage network access for code and shell commands. Turn on
**Allow public internet access** to let those commands reach the public
internet. When it's off, commands can reach only required hostnames from a
managed allowlist.

Web search, plugins, and the remote browser have separate controls.
Changes take effect after the current code or shell run finishes and Work
refreshes its execution environment. ChatGPT web doesn't expose the local
Codex sandbox or approval-mode selector.

In the ChatGPT desktop app, Codex defaults to **Approve for me** if you haven't
chosen an approval setting and no workspace approval policy applies to you.
To review requests yourself, select **Ask for approval** beneath the composer.
Depending on your configuration, the menu can also include **Full access**
and named or custom permission profiles.

In the CLI, enter
[`/permissions`](developer-commands--cli.md#cli-update-permissions-with-permissions)
to open the permissions picker and change the active permissions profile.

In the IDE extension, use the permissions control beneath the composer.
Depending on your configuration, the menu can include **Ask for approval**,
**Approve for me** for eligible approval requests, **Full access**, and named or
custom permissions profiles.

<a name="section-876"></a>

#### Configure defaults

To start with the same behavior every time, set defaults in `config.toml`.
[Config basics](config-file/config-basic.md) explains how it works, and the
[Configuration reference](config-file/config-reference.md) documents the exact keys for
`sandbox_mode`, `approval_policy`, `approvals_reviewer`, and
`sandbox_workspace_write.writable_roots`. Use those settings to decide how much
autonomy the agent gets by default, which directories it can write to, when it
should pause for approval, and who reviews eligible approval requests.

At a high level, the common sandbox modes are:

- `read-only`: The agent can inspect files, but it can't edit files or run
  commands without approval.
- `workspace-write`: The agent can read files, edit within the workspace, and run
  routine local commands inside that boundary. This is the default low-friction
  mode for local work.
- `danger-full-access`: The agent runs without sandbox restrictions. This removes
  the filesystem and network boundaries and should be used only when you want
  the agent to act with full access.

The common approval policies are:

- `on-request`: The agent works inside the sandbox by default and asks when it
  needs to go beyond that boundary.
- `never`: The agent doesn't stop for approval prompts.

Codex and ChatGPT no longer support `untrusted` as a selectable approval
policy. If an existing configuration uses that value, see [Migrate from the
retired `untrusted` approval
policy](https://learn.chatgpt.com/docs/agent-approvals-security#migrate-from-the-retired-untrusted-approval-policy).

When approvals are interactive, you can also choose who reviews them with
`approvals_reviewer`:

- `user`: Codex asks you to review approval requests.
- `auto_review`: eligible approval prompts go to a reviewer agent (see
  [automatic review](sandboxing/auto-review.md)).

Full access means using `sandbox_mode = "danger-full-access"` together with
`approval_policy = "never"`. By contrast, the lower-risk local automation
preset is `sandbox_mode = "workspace-write"` together with
`approval_policy = "on-request"`, or the matching CLI flags
`--sandbox workspace-write --ask-for-approval on-request`. You can then keep
`approvals_reviewer = "user"` for manual approvals or set
`approvals_reviewer = "auto_review"` for automatic approval review.

If you need the agent to work across more than one directory, writable roots let
you extend the places it can modify without removing the sandbox entirely. If
you need a broader or narrower trust boundary, adjust the default sandbox mode
and approval policy instead of relying on one-off exceptions.

When a workflow needs a specific exception, use [rules](agent-configuration/rules.md). Rules
let you allow, prompt, or forbid command prefixes outside the sandbox, which is
often a better fit than broadly expanding access. For IDE-specific settings
entry points, see [Codex IDE extension settings](developer-settings--ide.md).

Automatic review, when available, doesn't change the sandbox boundary. It's
one possible `approvals_reviewer` for approval requests at that boundary, such
as sandbox escalations, blocked network access, or side-effecting tool calls
that still need approval. Actions already allowed inside the sandbox run
without extra review. For the reviewer lifecycle, trigger types, denial
semantics, and configuration details, see
[automatic review](sandboxing/auto-review.md).

Platform details live in the platform-specific docs. For native Windows setup,
behavior, and troubleshooting, see [Windows](windows/windows-sandbox.md). For admin
requirements and organization-level constraints on sandboxing and approvals, see
[Agent approvals & security](agent-approvals-security.md).

<a name="section-877"></a>

### Security & Privacy

Source: [Security & Privacy](https://developers.openai.com/plugins/guides/security-privacy.md)

<a name="section-878"></a>

#### Principles

Plugin tools can access user data, third-party APIs, and write actions. Treat
every MCP server and UI component as production software:

- **Least privilege:** Only request the scopes, storage access, and network permissions you need.
- **Explicit user consent:** Make sure users understand when they are linking
  accounts or granting write access. Use the host's confirmation prompts for
  destructive actions.
- **Defense in depth:** Assume prompt injection and malicious inputs will reach your server. Check every input and keep audit logs.

<a name="section-879"></a>

#### Data handling

- **Structured content:** Include only the data required for the current prompt. Avoid embedding secrets or tokens in component props.
- **Storage:** Decide how long you keep user data and publish a retention policy. Respect deletion requests.
- **Logging:** Redact PII before writing to logs. Store correlation IDs for debugging but avoid storing raw prompt text unless necessary.

<a name="section-880"></a>

#### Input schemas and task context

- Design the input schema to limit data collection by default, rather than a funnel for optional context.

- Input fields must be directly related to the tool’s stated purpose.

- Do not request the full conversation history, raw chat transcripts, or broad contextual fields “just in case.” A tool may request a brief, task-specific user intent field only when it meaningfully improves execution and does not expand data collection beyond what is reasonably necessary to respond to the user’s request and for the purposes described in your privacy policy.

- Do not request accumulated conversation context or prior-turn arrays.

<a name="section-881"></a>

#### Response payloads

Tool responses must return only data that is directly relevant to the user’s request and the tool’s stated purpose. Do not include diagnostic, telemetry, or internal identifiers—such as session IDs, trace IDs, request IDs, timestamps, or logging metadata—unless they are strictly required to fulfill the user’s query.

<a name="section-882"></a>

#### Chat-context boundaries

Your MCP server must not pull, reconstruct, or infer the full chat log from the client or elsewhere. Operate only on the explicit snippets and resources the client or model chooses to send. This separation can help prevent covert data expansion and keep analysis limited to intentionally shared content.

<a name="section-883"></a>

#### Location

If needed, rely on the coarse geographic location shared by the system. Do not request precise user location data (for example, GPS coordinates or addresses).

Avoid requesting raw location fields (for example, city or coordinates) in your input schema. When location is needed, obtain it through the client’s controlled side channel (such as environment metadata or a referenced resource) so appropriate policy and consent controls can be applied. This reduces accidental PII capture, enforces least-privilege access, and keeps location handling auditable and revocable.

<a name="section-884"></a>

#### Prompt injection and write actions

Custom MCP servers enable full MCP access, including write tools. Mitigate risk by:

- Reviewing tool descriptions regularly to discourage misuse (“Do not use to delete records”).
- Validating all inputs server-side even if the model provided them.
- Requiring human confirmation for irreversible operations.

Share your best prompts for testing injections with your QA team so they can probe weak spots early.

#### Network access

Widgets run inside an isolated iframe with a strict Content Security Policy.
They cannot access privileged browser APIs such as `window.alert`,
`window.prompt`, `window.confirm`, or `navigator.clipboard`. The CSP controls
standard `fetch` requests. Nested frames are unavailable by default; enable
specific origins in resource CSP metadata such as
`_meta.ui.csp.frameDomains`. Plugins can embed pages from their MCP server's
own registrable domain, including existing editors and admin interfaces. See
the [iframe requirements](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp) for
domain ownership, required justifications, and review requirements.

The widget CSP restricts which iframe destinations can load. An embedded
page uses its own CSP; the widget `connectDomains` and `resourceDomains`
allowlists do not restrict network requests made inside that page. Keep iframe
origins specific and include the embedded experience in your security review.

For remote MCP apps registered with ChatGPT, generated widget origins are
derived from the exact MCP server URL. Update API CORS allowlists and embedded
pages' `frame-ancestors` policies when the widget origin changes. Widget CSP
metadata does not update those policies. Browser storage under the old origin is
not available at the new origin. See [Widget origins](https://developers.openai.com/plugins/build/chatgpt-ui#widget-origins)
and the [migration guide](https://developers.openai.com/plugins/guides/widget-origin-migration).

Server-side code has no network restrictions beyond what your hosting environment enforces. Follow normal best practices for outbound calls (TLS verification, retries, timeouts).

<a name="section-885"></a>

#### Authentication & authorization

- Use OAuth 2.1 authorization-code flows when integrating external accounts.
  Prefer Client ID Metadata Documents (CIMD) when your authorization server
  supports CIMD and the plugin builder chooses it. Use `none` for public-client
  token exchange or `private_key_jwt` when your authorization server requires
  client authentication. Support DCR when the plugin builder chooses it or CIMD
  is not available.
- Verify and enforce scopes on every tool call. Return a `401` response for expired or malformed tokens.
- For built-in identity, avoid storing long-lived secrets; use the provided auth context instead.

<a name="section-886"></a>

#### Operational readiness

- Run security reviews before launch, especially if you handle regulated data.
- Monitor for anomalous traffic patterns and set up alerts for repeated errors or failed auth attempts.
- Keep third-party dependencies, libraries, and build tooling patched to mitigate supply chain risks.

Security and privacy are foundational to user trust. Bake them into your planning, implementation, and deployment workflows rather than treating them as an afterthought.

<a name="section-887"></a>

### Codex Security

Source: [Codex Security](https://learn.chatgpt.com/docs/security/index.md)

Codex Security scans code for vulnerabilities and reports findings with supporting
evidence. Run it in Daybreak Defense Factory, in Codex, from a terminal, or through
the SDK.

The **Overview** in Daybreak Defense Factory shows proposed fixes and tracks [open and fixed findings](security/findings-and-fixes.md) across your repositories.

<a name="section-888"></a>

#### Choose where to start

| Use                      | When you want to                                                                              | Start here                                          |
| ------------------------ | --------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Daybreak Defense Factory | Scan a GitHub repository, review findings from other tools, and propose fixes with your team. | [Set up Daybreak](security/setup.md)            |
| Daybreak Red Team        | Use Codex to test a running service for security issues.                                      | [Scan a host](security/daybreak-red-team.md)    |
| Codex Security plugin    | Scan a local repository in Codex and work through findings interactively.                     | [Run your first local scan](security/plugin.md) |
| Codex Security CLI       | Run repeatable terminal scans or add checks to CI.                                            | [CLI quickstart](security/cli.md)               |
| Codex Security SDK       | Run scans and handle results in an application or developer tool.                             | [SDK guide](security/sdk.md)                    |

<a name="section-889"></a>

#### Choose the next task

| Task                                                  | Guide                                                               |
| ----------------------------------------------------- | ------------------------------------------------------------------- |
| Focus a scan on a service or add security context     | [Run a security scan](security/plugin/scans.md)                 |
| Run repeated reviews of the same repository or folder | [Run a deep scan](security/plugin/deep-scans.md)                |
| Check a pull request, commit, or local diff           | [Review code changes](security/plugin/code-changes.md)          |
| Assess findings from another scanner or issue tracker | [Triage a backlog](security/plugin/triage-backlog.md)           |
| Generate a patch and check whether it fixes the issue | [Fix and verify findings](security/plugin/fix-findings.md)      |
| Share results or assign remediation work              | [Export and track findings](security/plugin/export-findings.md) |

For automation, use the CLI guides to [scan repositories in
bulk](https://learn.chatgpt.com/docs/security/cli/bulk-scans) or [run scans in
CI](https://learn.chatgpt.com/docs/security/cli/ci). Look up commands and defaults in the
[CLI reference](security/cli/reference.md).

Codex Security scans application code. For permissions and sandbox controls
that govern Codex itself, see [Agent approvals and
security](https://learn.chatgpt.com/docs/agent-approvals-security).

<a name="section-890"></a>

### Security

Source: [Security](security-administration.md)

Control what ChatGPT and Codex developer tools can access, understand how work is isolated, and apply safeguards for security-sensitive tasks.

Security controls define what ChatGPT and Codex developer tools can access and how sensitive actions are reviewed. Permissions, sandboxing, approvals, and network access establish trust boundaries. Codex Security helps find and remediate vulnerabilities, and cyber safety guidance explains how security-sensitive work is handled.

[Explore permissions](permissions.md)

#### Permissions

Control filesystem, network, command, approval, and review behavior.

- [Permissions](permissions.md): Choose a profile for filesystem, command, and network access.

- [Sandboxing](sandboxing.md): Understand how Codex isolates commands and file changes.

- [Auto-review](sandboxing/auto-review.md): Review actions automatically against your configured policy.

- [Agent approvals and security](agent-approvals-security.md): Decide when Codex must ask before taking an action.

- [Internet access](cloud/internet-access.md): Control which domains cloud chats can reach.

#### Codex Security

Find, understand, and remediate vulnerabilities.

- [Codex Security overview](security.md): Assess code and turn reviewed findings into focused fixes.

- [Codex Security plugin](security/plugin.md): Run security workflows from the ChatGPT desktop app and Codex CLI.

- [Codex Security CLI](security/cli.md): Run local security scans and automate repository reviews.

- [Codex Security TypeScript SDK](security/sdk.md): Integrate security scanning and progress reporting into developer tools.

- [Daybreak Defense Factory setup](security/setup.md): Connect GitHub and scan a repository with Daybreak.

- [Review findings and fixes](security/findings-and-fixes.md): Assess a finding and review its patch before opening a pull request.

- [Security Review](security/security-review.md): Run in-depth security reviews on GitHub pull requests.

- [Threat model](security/threat-model.md): Review and improve the threat model for your codebase.

- [Daybreak Defense Factory FAQ](security/faq.md): Get answers about cloud scans, findings, privacy, and access.

<a name="section-891"></a>

#### Cyber safety

Choose approved models and configure safe engagements.

- [Models & Trusted Access](cyber-safety.md): Choose a cybersecurity model and request Trusted Access.

- [Recommended configuration](cyber-safety/recommended-configuration.md): Isolate the environment, enforce scope, and review sensitive actions.

---

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-3.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/codex-manual.md)
