# 合规与审计 API

[全书目录](../../CATALOG.md) · [上一章 · 安全实践](security-cookbook.md) · [下一章 · Prisma AIRS](prisma-airs.md)

<details>
<summary>本章目录</summary>

- [何时使用合规 API](#section-1)
- [开始使用](#section-2)
- [通过“工作”云端访问本地计算机时的审计记录](#section-6)
- [确认管理范围](#section-7)
- [相关文档](#section-8)

</details>

如果安全、法务、治理或调查工作流程需要可审计的记录，请使用合规 API。衡量采用情况和使用趋势时，请使用分析数据，不要使用合规记录。

当前的访问要求、事件覆盖范围、路由、数据模式、筛选条件、数据保留规则和请求行为，均以[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference)为准。

有关可用的合规功能和常见集成方式，请参阅[合规平台指南](https://help.openai.com/en/articles/9261474-compliance-api-for-chatgpt-enterprise-edu-and-chatgpt-for-teachers)。

<a name="section-1"></a>

## 何时使用合规 API

如果您需要执行以下操作，可以使用合规 API：

- 将支持的记录导出到审计或调查系统。
- 执行组织的数据保留和法律保全流程。
- 将 Codex 活动与其他安全数据或身份数据关联起来。
- 为经批准的安全、法务或治理调查提供支持。

合规 API 不是衡量生产力的仪表板。请勿用它推断代码质量或个人绩效。如需报告采用情况，请使用[工作空间分析](workspace-analytics.md)或[分析 API](analytics-api.md)。

<a name="section-2"></a>

## 开始使用

1. 打开[管理 API 参考文档](https://chatgpt.com/public/admin/api-reference)，确认您的管理员角色有权访问所需的合规资源。
2. 使用仅支持追加的合规日志流持续采集数据。查阅 API 参考文档，了解当前支持哪些资源以及如何检索这些资源。
3. [下载日志文件](compliance-api.md#download-logs)，测试能否将其导入非生产环境中的安全信息和事件管理（SIEM）系统或数据湖。
4. 设置持续采集任务，并对导出的记录实施组织的访问控制、数据保留和法律保全措施。请勿将数据源的保留期限视为组织保留政策的替代方案。

例如，安全团队可以将不可更改的合规事件通过数据流传入 SIEM 系统，用于调查，也可以将这些事件转入经批准的电子证据开示流程。请从 API 参考文档获取当前的路由和数据模式，不要从本指南复制端点规范。

<a name="section-3"></a>

### 下载日志

下载 [Bash 脚本](https://developers.openai.com/downloads/compliance-api/download_compliance_files.sh)或 [PowerShell 脚本](https://developers.openai.com/downloads/compliance-api/download_compliance_files.ps1)。两个脚本都会逐页列出并下载指定时间戳之后的所有可用日志文件，并以 JSONL 格式写入标准输出。错误信息会写入标准错误输出。

将 `COMPLIANCE_API_KEY` 设置为您的企业合规 API 密钥。将 `<workspace_or_org_id>` 替换为您的 ChatGPT 工作空间 ID 或 API 平台组织 ID，并将 `<after>` 替换为包含时区的 ISO 8601 时间戳。以下示例每次检索 100 个 `AUTH_LOG` 文件。

在 macOS 或 Linux 上，先安装 Bash、`curl` 和 `jq`，然后运行以下命令：

```bash
bash ./download_compliance_files.sh "<workspace_or_org_id>" AUTH_LOG 100 "<after>" > output.jsonl
```

Windows 脚本支持 PowerShell 5.1 及更高版本。请先检查下载的文件。如果 Windows 阻止运行该文件，且您所在组织的执行策略允许解除阻止，请运行 `Unblock-File -Path .\download_compliance_files.ps1`。以下示例使用 PowerShell 7 将输出保存为不带字节顺序标记的 UTF-8 文件：

```powershell
.\download_compliance_files.ps1 "<workspace_or_org_id>" AUTH_LOG 100 "<after>" |
  Set-Content -Encoding utf8NoBOM output.jsonl
```

<a name="section-4"></a>

### 验证第一条智能体追踪记录

在 Enterprise 工作空间中，使用智能体追踪功能将任务与合规导出数据中记录的活动进行比对。智能体追踪仅涵盖在 dot、ChatGPT 工作和 Codex 云端中，智能体的云端计算机上观测到的活动。每条追踪记录（trace）将相关操作归为一组，其中每个跨度（span）描述一项操作。有关支持的执行方式和检索示例，请参阅[智能体追踪参考文档](https://admin.openai.com/public/admin/api-reference#tag/Agent%20Traces)。

1. 准备好您的 ChatGPT 工作空间 ID 和该工作空间的管理 API 密钥。如果密钥没有访问权限，请让工作空间所有者授予 **Agent traces** > **Read** 权限。具有 **Compliance logging platform** > **Read** 权限或旧版合规导出读取权限的密钥已具备访问权限。
2. 在支持的执行环境中，使用非敏感数据完成一项任务。记下用户、对话、时间范围和实际使用的工具，以便与导出数据进行比对。
3. 在该轮对话结束 10–15 分钟后，检查是否已生成第一条追踪记录。记录可能需要更长时间才会显示。
   使用 `event_type=AGENT_TRACES` 列出文件。将 `after` 设置为任务开始之前的 ISO 8601 格式的 UTC 时间戳。此筛选条件适用于文件的 `end_time`。单个事件的时间戳可能更早。如果 `has_more` 为 true，请将 `last_end_time` 用作下一次请求的 `after` 值。
   按照重定向指示访问每个文件的签名 URL，下载相应文件。切勿将管理 API 的 Bearer 令牌转发到其他主机。请将签名 URL 和文件视为敏感数据。文件中可能包含工作空间内的其他活动。
4. 逐条读取 JSONL 记录，找出与您的任务相关的 `type: "AGENT_TRACES"` 事件。确认 `principal.id` 与您的工作空间 ID 一致，并根据记录的任务信息核对操作执行者和事件时间戳。如果操作执行者是 `AGENT`，且执行者记录中包含 `agent_runtime.delegator`，请检查该字段。
5. 检查 `payload` 中 `resourceSpans` 的每个条目。对于每个条目，逐一展开 `scopeSpans` 中的各个组，检查各组的 `spans` 数组。使用 `traceId`、`spanId` 和 `parentSpanId` 追踪相关操作。如果存在 `gen_ai.conversation.id`，请用它匹配对话。将记录的工具名称、参数和观测到的结果与实际执行的操作进行比对。

系统会等到该轮对话结束后才构建追踪记录。导出可能会延迟，导出的数据也可能不完整、经过脱敏处理或为空。系统不会补录历史追踪记录。如果找不到预期的活动，请核查工作空间、密钥权限、任务完成情况、文件分页情况以及文档中列出的执行方式覆盖范围。缺少事件或字段并不能证明某项操作未发生。数据时效性端点会返回已保留事件中最新的时间戳。发生时间较早的事件仍可能稍后才到达。

持续采集数据时，请验证文件完整性，根据 `event_id` 对记录去重，并且仅在处理成功后保存采集检查点。有关文件校验和、分页、数据保留和导出限制，请参阅参考文档。

<a name="section-5"></a>

#### 解读记录的活动

| 活动 | 检查内容和解读方法 |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 提示词和响应 | 记录的输入和输出包含经过筛选和重建的历史记录，不一定包含完整的模型提示词。其中不包含私有思维链。 |
| Shell 和 MCP 工具调用 | 工具跨度描述在智能体的云端计算机上观测到的 Shell 命令和 MCP 调用。参数和结果可能缺失或经过脱敏处理。智能体追踪不会捕获在成员计算机上运行的命令。 |
| 网络活动 | `network.request` 事件描述可归因于工具的部分代理通信，不涵盖后台流量和不受支持的环境。事件中不包含请求的 URL 路径、请求头和请求体。 |
| 浏览器活动 | 核查浏览器访问记录和所报告 URL 的来源。运行时观测结果与未经验证的工具报告提供的证据有所不同。仅凭 URL 无法证明浏览器已成功访问目标页面，报告中声称拥有的权限也不能证明实际具备相应权限。 |

<a name="section-6"></a>

## 通过“工作”云端访问本地计算机时的审计记录

通过“工作”云端访问本地计算机时，合规 API 的支持范围与使用“工作”云端时相同。记录归入 `conversation_message` 和 `codex_log` 两种事件类型。本地执行还会生成 OpenTelemetry（OTel）事件，您可以配置 OTel 收集器端点来采集这些事件。请将本地事件与合规 API 记录分开采集。即使结合这些来源，也无法获得涵盖每条本地命令、每次文件操作、每张屏幕截图、每项审批和每次外部操作的完整记录。

对于受支持的托管执行方式，请[验证第一条智能体追踪记录](compliance-api.md#section-4)。请区分智能体追踪、本地遥测和基于钩子的日志记录各自的覆盖范围。

配置采集时，请按以下步骤操作：

1. 使用 `conversation_message` 和 `codex_log` 采集合规 API 支持的“工作”模式记录。有关这两类事件的数据模式、操作标识符和时间戳，请查阅 API 参考文档。

2. 确认该工作流程如何保留和删除记录。

3. 运行一项有代表性的任务，将导出的记录与实际执行的操作进行比对。

策略自动化。使用策略 API 管理全局设置，在智能体安全界面中管理本地设置和 Codex 云端设置。迁移后，现有的全局 API 工作流程仍然可用。请测试脚本和 Terraform 集成，确认策略分配和策略顺序保持不变。请分别检查策略自动化和审计记录检索。策略 API 的支持范围不会改变合规 API 涵盖的事件范围。

使用钩子进行审计。如果您的工作空间已启用此功能，请使用管理员定义的 MCP 钩子。这些钩子在云端协调器（编排器）上运行，可处理受支持的生命周期事件和工具事件。在替换现有审计工作流程之前，请测试回调连接、事件覆盖范围以及发生故障时的行为。请单独核查这些记录，并另行确认合规 API 的覆盖范围。

<a name="section-7"></a>

## 确认管理范围

合规记录的覆盖范围取决于 ChatGPT 工作空间和当前 API 参考文档所列的产品。API 平台的组织数据遵循该平台自身的 API 数据控制和管理规则。

当前的路由、事件覆盖范围、数据模式、筛选条件、数据保留行为、权限要求和请求机制均以 API 参考文档为准。本页不再重复这些规范。

<a name="section-8"></a>

## 相关文档

- [工作空间分析](workspace-analytics.md)
- [管理员部署指南](admin-setup.md)
- [治理](governance.md)
- [分析 API](analytics-api.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 安全实践](security-cookbook.md) · [下一章 · Prisma AIRS](prisma-airs.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/compliance-api)
