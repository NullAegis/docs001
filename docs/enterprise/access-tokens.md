# 访问令牌

[全书目录](../../CATALOG.md) · [上一章 · 服务账号](service-accounts.md) · [下一章 · 工作区模型可用性](workspace-model-availability.md)

<details>
<summary>本章目录</summary>

- [访问令牌的工作原理](#section-1)
- [启用访问令牌创建功能](#section-2)
- [设置访问令牌的有效期上限](#section-3)
- [创建访问令牌](#section-4)
- [在 Codex CLI 中使用访问令牌](#section-5)
- [轮换或撤销令牌](#section-6)
- [权限模型](#section-7)
- [故障排查](#section-8)
- [相关文档](#section-11)

</details>

Codex 访问令牌是权限范围限于 Codex 的 ChatGPT 工作空间凭据。受信任的非交互式本地工作流可以使用这些令牌，以 ChatGPT 工作空间身份完成身份验证。这类工作流包括 Codex CLI 任务和基于 App Server 的自动化任务。当脚本、计划任务或 CI 运行器需要反复在本地访问 Codex 时，可以使用访问令牌。

目前，ChatGPT Business 和 ChatGPT Enterprise 工作空间支持 Codex 访问令牌。

在 ChatGPT 管理控制台的[访问令牌](https://chatgpt.com/admin/access-tokens)页面创建个人访问令牌。每个令牌都归属于创建者及其所在的 ChatGPT 工作空间。以编程方式运行的本地工作流使用令牌作为智能体身份凭据。有关如何在专用非人类工作空间身份的详情页创建令牌，请参阅[服务账号](service-accounts.md)。

如果平台 API 密钥能满足您的自动化需求，请继续使用 API 密钥进行身份验证。当受信任的本地工作流明确需要访问 ChatGPT 工作空间、使用工作空间管理的权益或应用企业管控措施时，请使用 Codex 访问令牌。

如果您需要从自己的系统触发已发布的 ChatGPT 工作空间智能体，该工作流需要**工作空间智能体**访问权限。仅限 Codex 的令牌无法对触发工作空间智能体的请求进行身份验证。如果令牌对话框提供**权限范围**选项，触发智能体时请选择**工作空间智能体**，运行 Codex 自动化任务时请选择 **Codex**。仅当工作流确实需要多个权限范围中的每一项时，才授予这些权限。请参阅[使用工作空间智能体访问令牌进行身份验证](https://developers.openai.com/workspace-agents/authentication)。

<a name="section-1"></a>

## 访问令牌的工作原理

如果 Codex CLI 或 App Server 客户端需要在无人通过浏览器登录的情况下运行，请使用访问令牌。令牌代表创建它的 ChatGPT 工作空间用户，因此任务可以使用该用户的访问权限运行，运行记录也可以出现在工作空间治理数据中。

客户端会在任务开始运行时检查令牌，并将此次运行与相应的工作空间身份关联。请像保护其他自动化凭据一样保护令牌，将其存放在机密管理器中，避免将其写入日志，并按照组织的策略轮换令牌。

以下场景适合使用访问令牌：

- 通过受信任的自动化流程运行 `codex exec` 作业。
- 本地脚本需要反复以非交互方式运行 Codex CLI。
- 受信任的自动化流程基于 App Server 运行。
- 企业工作流需要将用量归于 ChatGPT 工作空间用户，而非组织 API 密钥。

需要防范的主要风险包括：

- **凭据泄露**：任何持有令牌的人都能以令牌创建者的身份，通过 Codex CLI 或 App Server 客户端启动本地任务。请将令牌存放在机密管理器中，避免将其写入日志，并按照组织的策略轮换令牌。
- **运行器的可信度**：公共 CI、来自派生代码仓库的 Pull Request 或共享机器都可能导致工作空间以外的人员获取令牌。请仅在受信任的运行器上使用访问令牌。
- **共享身份**：互不相关的团队共用同一个人的令牌，会让责任归属和审计记录变得难以厘清。请为具体的工作流负责人创建令牌。
- **过时的凭据**：工作流发生变化后，长期有效的令牌可能仍然可用。请优先使用有明确有效期的令牌，并撤销不再使用的令牌。
- **权限范围或凭据类型错误**：Codex 自动化需要 Codex 访问权限，触发工作空间智能体需要工作空间智能体访问权限，调用通用 OpenAI API 则需要平台 API 密钥。如果界面显示**权限范围**，请仅授予工作流所需的权限。

<a name="section-2"></a>

## 启用访问令牌创建功能

在工作空间设置中启用访问令牌权限，允许指定成员创建访问令牌。

访问令牌权限控制谁可以创建令牌。它不会授予对 ChatGPT 桌面应用、Codex CLI 或 IDE 扩展程序的访问权限，也不会更改成员的席位类型、内置工作空间角色或本地运行时权限配置。使用令牌进行身份验证的 Codex CLI 和 App Server 工作流还要求用户具有在本地使用 Codex 的权限。

有关这些权限设置之间的关系，请参阅[角色与工作空间权限](roles-and-workspace-permissions.md)。

> Illustration: ChatGPT 工作空间基于角色的访问控制设置中的访问令牌权限

1. 请工作空间所有者打开[工作空间设置 > 权限与角色](https://chatgpt.com/admin/permissions)。
2. 如果界面显示**访问令牌**部分，请启用**允许用户创建个人访问令牌**。如果没有该部分，请启用**允许成员使用 Codex 访问令牌**。此设置位于**本地 Codex 和工作模式**或**本地 Codex** 部分。
3. 为工作流负责人启用相应的本地 Codex 权限。请启用**允许成员在本地使用 Codex 和工作模式**（位于**本地 Codex 和工作模式**部分），或启用**允许成员在本地使用 Codex**（位于**本地 Codex** 部分）。如果界面单独列出**本地工作模式**部分，其中的**在本地使用工作模式**设置控制工作模式的使用权限。使用 Codex 令牌无需启用此设置。

仅允许清楚令牌存放位置、自动化用途和轮换周期的人员或服务负责人创建访问令牌。

禁用本地 Codex 权限后，受影响成员持有的有效 Codex 令牌会暂停使用，但不会被撤销。恢复本地 Codex 访问权限后，这些令牌会重新生效。如果必须永久终止访问，请撤销令牌。

<a name="section-3"></a>

## 设置访问令牌的有效期上限

工作空间所有者可以设置成员为新访问令牌选择的最长有效期。打开[工作空间设置 > 权限与角色](https://chatgpt.com/admin/permissions)。如果界面显示**访问令牌**部分，请在其中设置**访问令牌有效期上限**。否则，请在**本地 Codex 和工作模式**或**本地 Codex** 部分查找该设置。

> Illustration: ChatGPT 工作空间权限设置中的访问令牌有效期上限

该上限适用于新建的访问令牌。现有令牌保留原有的有效期。

<a name="section-4"></a>

## 创建访问令牌

在“访问令牌”页面为令牌命名，查看可选的产品权限范围，并选择合适的有效期。

1. 前往[访问令牌](https://chatgpt.com/admin/access-tokens)。
2. 选择**创建**。

> Illustration: 访问令牌页面上的“创建”按钮

3. 输入能说明令牌用途的名称，例如 `release-ci` 或 `nightly-docs-check`。

> Illustration: 创建访问令牌的对话框，包含名称和有效期字段

4. 如果对话框显示**权限范围**，请选择 **Codex**。仅当同一工作流还需要触发工作空间智能体时，才同时选择**工作空间智能体**。如果对话框未提供权限范围选项，则创建的令牌仅限 Codex 使用。
5. 为令牌设置明确的有效期，例如 7、30、60 或 90 天。设有权限范围的个人访问令牌必须设置到期时间。旧版的 Codex 专用令牌对话框可能提供**永不过期**选项。除非您的组织批准使用该选项，并按既定周期轮换令牌，否则请避免选择此项。
6. 选择**创建**。
7. 立即复制生成的访问令牌。关闭对话框后，您将无法再次查看该令牌。
8. 将令牌存放在机密管理器或 CI 机密存储中。

自定义有效期最短为 1 天。已撤销或已过期的令牌无法用于启动需要身份验证的新任务。

<a name="section-5"></a>

## 在 Codex CLI 中使用访问令牌

如果创建令牌的对话框列出了所需的 Codex CLI 版本，请先将 CLI 更新至该版本或更高版本，再使用令牌。

对于临时自动化任务，请将令牌存入 `CODEX_ACCESS_TOKEN`，然后照常运行 Codex CLI：

```bash
export CODEX_ACCESS_TOKEN="<access-token>"
codex exec --json "review this repository and summarize the top risks"
```

如需在本地保持登录状态，请通过管道将令牌传给 `codex login --with-access-token`：

```bash
printf '%s' "$CODEX_ACCESS_TOKEN" | codex login --with-access-token
codex exec "summarize the last release diff"
```

`codex login --with-access-token` 会将智能体身份凭据保存到 Codex CLI 的身份验证凭据存储中。如果您不希望在机器上持久保存凭据，请改用 `CODEX_ACCESS_TOKEN` 环境变量。

`codex app-server` 可以通过 `CODEX_ACCESS_TOKEN` 获取同一凭据，也可以使用通过 `codex login --with-access-token` 建立的登录状态，以此对发往 OpenAI 的请求进行身份验证。该凭据与客户端连接 App Server 时使用的传输层身份验证凭据相互独立。对于远程 WebSocket 连接，请按照 [App Server](../app-server.md) 文档中的说明，单独配置持有者令牌或能力令牌。请勿将 Codex 访问令牌用作传输层令牌。请参阅[身份验证与网络环境变量](../config-file/environment-variables.md#authentication-and-network)。

<a name="section-6"></a>

## 轮换或撤销令牌

轮换访问令牌的步骤与轮换其他自动化凭据相同：

1. 创建替代令牌。
2. 更新运行器、调度器或机密管理器中保存的凭据。
3. 使用新令牌运行冒烟测试。
4. 在[访问令牌](https://chatgpt.com/admin/access-tokens)页面撤销旧令牌。

工作空间所有者和管理员可以在“访问令牌”页面撤销该工作空间中的任何令牌。拥有访问令牌权限的成员只能撤销自己创建的令牌。

<a name="section-7"></a>

## 权限模型

工作空间的访问令牌权限控制谁可以创建令牌。根据工作空间的界面布局，本地 Codex 访问权限由**允许成员在本地使用 Codex 和工作模式**（位于**本地 Codex 和工作模式**部分）或**允许成员在本地使用 Codex**（位于**本地 Codex** 部分）控制。如果界面单独列出**本地工作模式**部分，其中的**在本地使用工作模式**设置仅控制工作模式的使用权限，不会授予 Codex 访问权限。成员必须同时拥有本地 Codex 访问权限和访问令牌权限，才能运行使用令牌进行身份验证的 Codex 工作流。成员可以拥有本地 Codex 访问权限，而没有创建访问令牌的权限。

| 操作 | 工作空间所有者和管理员 | 拥有访问令牌权限的成员 | 没有访问令牌权限的成员 |
| --- | --- | --- | --- |
| 打开[访问令牌](https://chatgpt.com/admin/access-tokens) | 可以 | 可以 | 不可以 |
| 创建访问令牌 | 可以，为自己的 ChatGPT 工作空间身份创建 | 可以，为自己的 ChatGPT 工作空间身份创建 | 不可以 |
| 查看访问令牌列表 | 可查看整个工作空间的令牌列表及每个令牌的创建者 | 仅可查看自己创建的令牌 | 不可以 |
| 在“访问令牌”页面撤销访问令牌 | 可撤销工作空间中的任何令牌 | 仅可撤销自己创建的令牌 | 无权访问该页面 |
| 授予或移除访问令牌权限 | 仅工作空间所有者可以执行此操作 | 不可以 | 不可以 |
| 管理其他本地客户端设置或 Codex 云端设置 | 可以，具体取决于工作空间管理权限 | 不可以，除非所有者授予访问权限 | 不可以 |

工作空间所有者和管理员负责管理整个工作空间的访问权限。成员需要访问令牌权限才能创建和管理自己的令牌。该权限不会赋予成员管理员权限，也不会允许其访问其他成员的令牌。

<a name="section-8"></a>

## 故障排查

<a name="section-9"></a>

### 访问令牌页面返回 404 或提示禁止访问

请工作空间所有者根据当前界面确认，您的角色是否拥有**允许用户创建个人访问令牌**或**允许成员使用 Codex 访问令牌**权限。如果 Codex 工作流使用令牌进行身份验证，还请确认已启用**允许成员在本地使用 Codex 和工作模式**或**允许成员在本地使用 Codex**。

<a name="section-10"></a>

### `codex login --with-access-token` 失败

请确认您复制的是生成的访问令牌，而非浏览器会话令牌或平台 API 密钥。还请确认令牌处于启用状态、尚未过期，且令牌所属的用户拥有所需的本地 Codex 权限。

<a name="section-11"></a>

## 相关文档

- [身份验证](../auth.md)
- [服务账号](service-accounts.md)
- [非交互模式](../non-interactive-mode.md)
- [管理员部署指南](admin-setup.md)
- [群组与预配](groups-and-provisioning.md)
- [用户生命周期管理](user-lifecycle.md)
- [角色与工作空间权限](roles-and-workspace-permissions.md)
- [治理](governance.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 服务账号](service-accounts.md) · [下一章 · 工作区模型可用性](workspace-model-availability.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/access-tokens)
