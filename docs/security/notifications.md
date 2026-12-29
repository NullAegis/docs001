# 通知

[全书目录](../../CATALOG.md) · [上一章 · Daybreak 常见问题](faq.md) · [下一章 · 威胁模型](threat-model.md)

<details>
<summary>本章目录</summary>

- [选择事件](#section-1)
- [设置 webhook](#section-2)
- [处理收到的请求](#section-3)
- [载荷示例](#section-4)
- [载荷字段](#section-8)
- [编辑或暂停 webhook](#section-10)

</details>

当安全扫描结束或扫描结果发生变化时，Daybreak 会向您的 webhook 端点发送已签名的 HTTP `POST` 请求，请求体采用 JSON 格式。

<a name="section-1"></a>

## 选择事件

工作空间 webhook 会接收整个 ChatGPT 工作空间中您选定的事件。下载各类事件对应的 JSON 模式，即可查看完整的请求体格式，包括必填字段和允许的取值。

| 事件 | Daybreak 的发送时机 | JSON 模式 |
| --- | --- | --- |
| `scan.finished` | 代码仓库扫描或提交扫描结束时。 | [下载模式](https://learn.chatgpt.com/docs/security/schemas/scan.finished.v1.json) |
| `scan.updated` | 提交扫描结束后，扫描结果发生变化时，例如验证完成或严重程度发生变化时。 | [下载模式](https://learn.chatgpt.com/docs/security/schemas/scan.updated.v1.json) |

这两个模式都遵循 JSON 模式规范 Draft 2020-12，描述的是第 1 版请求体的完整格式。有关端点可能收到的请求，请参阅[载荷示例](notifications.md#section-4)。

<a name="section-2"></a>

## 设置 webhook

1. 在 Daybreak 中，前往**设置** > **通知**，然后选择**添加**。
2. 输入**名称**和**端点 URL**。端点必须可通过 HTTPS 从公网访问，并在 443 端口接受 `POST` 请求。
3. 选择要接收的事件。

> Illustration: 为安全仪表板 webhook 添加通知的表单，已选中“扫描结束”和“扫描已更新”。

4. 选择**添加**，然后复制签名密钥并妥善保管。Daybreak 只会显示一次完整密钥。接收端需要使用该密钥验证请求。
5. 打开目标的菜单，选择**发送测试通知** > **发送测试**。Daybreak 会发送一个 `scan.finished` 示例事件，其中 `is_test` 的值为 `true`。端点返回 `2xx` 响应即表示测试成功。

<a name="section-3"></a>

## 处理收到的请求

1. **验证签名。** 去掉 Daybreak 签名密钥的 `cscwhsec_` 前缀，将剩余的 base64 字符串传给您使用的 Standard Webhooks 库。使用请求体的原始字节以及 `webhook-id`、`webhook-timestamp` 和 `webhook-signature` 请求头验证 HMAC-SHA256 签名。解析 JSON 后重新格式化可能导致签名验证失败。可用的验证库请参阅 [Standard Webhooks 参考实现](https://github.com/standard-webhooks/standard-webhooks#reference-implementations)。有关签名的详细信息，请参阅[签名验证规范](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md#verifying-signatures)。
2. **读取事件。** 解析 JSON，根据 `type` 和 `schema_version` 选择匹配的模式。在对生产环境进行更改之前，请检查 `is_test`。
3. **处理重复投递。** 使用事件的 `id` 识别已处理过的事件。无论是重试投递，还是将同一事件投递到其他目标，事件 ID 都保持不变。`webhook-id` 请求头用于标识单次投递。
4. **解读事件。** 使用 `data.scan_id` 将同一次扫描的事件归为一组。对于 `scan.finished`，请查看 `data.status` 以了解扫描的最终状态。对于 `scan.updated`，`data.changed_sections` 指明了哪些内容发生了变化。您可以[在 Daybreak 中查看扫描结果](findings-and-fixes.md)。
5. **在 10 秒内响应。** 接受事件后，返回 `2xx` 响应。如果处理事件需要更长时间，请先将事件存入队列并返回响应，然后再处理事件。

<a name="section-4"></a>

## 载荷示例

<a name="section-5"></a>

### 代码仓库扫描结束

本例中，代码仓库扫描的状态为 `failed`。每次扫描结束时，Daybreak 都会发送 `scan.finished` 事件，即使扫描未成功也会发送。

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

<a name="section-6"></a>

### 提交扫描完成

`source` 表明这是一次提交扫描，`scan_configuration_id` 标识此次扫描使用的配置。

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

<a name="section-7"></a>

### 提交扫描的结果发生变化

此事件与上一示例对应的是同一次提交扫描。新的 `id` 标识本次更新，`changed_sections` 指明哪些内容发生了变化。`finished_at` 仍是原来的扫描完成时间。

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

<a name="section-8"></a>

## 载荷字段

每个事件都包含以下顶层字段。ID 是字符串，接收端可以存储和比较这些 ID。时间戳采用 RFC 3339 格式，包含时区信息。

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `id` | 字符串 | 事件的唯一 ID，可用于识别重复事件。 |
| `type` | 字符串 | `scan.finished` 或 `scan.updated`。 |
| `schema_version` | 整数 | 载荷格式的版本，当前为 `1`。 |
| `occurred_at` | 字符串 | 事件发生的时间。对于更新事件，此值为 Daybreak 记录变更的时间。 |
| `workspace_id` | 字符串 | 扫描所属的 ChatGPT 工作空间的 ID。 |
| `is_test` | 布尔值 | 测试通知的值为 `true`。 |
| `data` | 对象 | 事件发生时的扫描详情。 |

<a name="section-9"></a>

### 扫描详情

`data` 对象始终包含 `source`、`scan_id`、`repo_id` 和 `status`。如果某个可选字段的值不可用，Daybreak 会省略该字段。

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `source` | 字符串 | `repository_scan` 或 `commit_scan`。 |
| `scan_id` | 字符串 | 扫描的 ID。 |
| `repo_id` | 字符串 | 被扫描的代码仓库的 ID。 |
| `status` | 字符串 | `finished`、`failed` 或 `cancelled`。 |
| `scan_configuration_id` | 字符串 | 提交扫描必填。用于标识扫描配置。 |
| `commit_hash` | 字符串 | 可选。扫描所针对的 Git 提交。 |
| `started_at` | 字符串 | 可选。扫描开始的时间。如果代码仓库扫描从未启动，则为该次扫描任务的创建时间。 |
| `finished_at` | 字符串 | 可选。扫描结束的时间。 |
| `changed_sections` | 字符串数组 | `scan.updated` 事件必填。包含 `status`、`findings` 或两者，且无重复项。当前更新事件中的值为 `["findings"]`。 |
| `findings_summary` | 对象 | 可选。按严重程度统计发现的问题数量。目前投递的事件省略此字段。缺少某项计数表示该数量未知。 |

<a name="section-10"></a>

## 编辑或暂停 webhook

打开目标的菜单，选择**编辑**，即可更改 URL 或重新选择要接收的事件。关闭**启用**开关可暂停投递。

要更换签名密钥，请选择**轮换密钥**，复制新密钥，并更新接收端的配置。如果接收端需要时间切换密钥，请选择**让当前密钥继续生效 24 小时**。在这 24 小时内，Daybreak 会同时使用新旧两个密钥为请求签名，接收端使用任一密钥都可以验证收到的请求。如果选择立即轮换，请先更新接收端，再发送新的测试通知。

---

[全书目录](../../CATALOG.md) · [上一章 · Daybreak 常见问题](faq.md) · [下一章 · 威胁模型](threat-model.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/security/notifications)
