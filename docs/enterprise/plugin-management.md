# 从 GitHub 同步插件

[全书目录](../../CATALOG.md) · [上一章 · 插件管控](apps-and-connectors.md) · [下一章 · 技能管控](skills.md)

<details>
<summary>本章目录</summary>

- [开始之前](#section-1)
- [配置市场同步](#section-2)
- [支持的格式](#section-3)
- [配置工作空间访问权限](#section-4)
- [将现有插件转由 GitHub 管理](#section-5)
- [仅限桌面端的插件](#section-6)
- [使用 `.app.json` 引用现有应用](#section-7)
- [保持插件更新](#section-8)
- [重新连接 GitHub 或更换授权账号](#section-9)

</details>

您可以将 GitHub 上的插件导入工作空间，并在代码仓库发生变更时同步更新。插件市场是一个 JSON 文件，其中列出了要导入的插件。

<a name="section-1"></a>

## 开始之前

您必须是工作空间管理员。请使用有权读取市场代码仓库及其引用的所有代码仓库的 GitHub 账号。公开和私有 GitHub 代码仓库均受支持。如果您的 GitHub 组织要求审批访问权限，请在导入前完成审批。

请在导入前检查代码仓库。以下默认设置会影响成员可以使用哪些插件：

- 新插件的安装策略默认为**可用**，成员可以自行安装。如果插件要求身份验证，成员需在安装时完成验证。
- 导入时会处理所有有效条目。新市场每天自动同步，并添加代码仓库中的所有新插件。

本指南介绍如何将插件导入工作空间。如果您使用本地客户端，请参阅[配置插件市场和默认设置](managed-configuration.md#configure-plugin-marketplaces-and-defaults)，了解云端托管的设置或系统 `config.toml` 设置。如需为特定项目配置插件，请参阅[为代码仓库启用或禁用插件](https://developers.openai.com/zh-Hans/plugins/build/plugins#enable-or-disable-a-plugin-for-a-repo)。

<a name="section-2"></a>

## 配置市场同步

1. 打开**管理** > **插件**，然后选择**添加** > **导入市场**。
2. 在**来源**中输入代码仓库 URL，例如 `https://github.com/example/team-plugins`。请仅使用代码仓库本身的 URL，不要使用分支或文件夹的 URL。
3. 如果市场位于子目录中，请在**路径**中输入该目录。例如，填写 `team-tools` 即可导入清单路径为 `team-tools/.agents/plugins/marketplace.json` 的市场。如果市场位于代码仓库根目录，请将**路径**留空。不要输入清单文件名。
4. 您可以填写**分支、标签或提交**。留空则使用代码仓库的默认分支。指定分支可以接收后续更新，指定某个提交则会保留您选择的版本。
5. 选择**导入市场**，并按提示授予 GitHub 访问权限。对于规模特别大的市场，首次导入最长可能需要一小时。此后的每日同步通常只需几分钟。
6. 查看**导入结果**，然后逐一打开已导入的插件，配置安装策略和插件所需的应用。

<a name="section-3"></a>

## 支持的格式

所选目录必须包含以下文件之一：

| 文件 | 格式 |
| ---------------------------------- | -------------------------------------------------------------------- |
| `.agents/plugins/marketplace.json` | 包含 `plugins` 数组的 Codex 市场。 |
| `.claude-plugin/marketplace.json` | 包含 `plugins` 数组且与 Claude 兼容的市场。 |
| `.claude-plugin/plugin.json` | 独立的 Claude 插件，适用于没有市场清单的情况。 |

市场条目可以引用包含 `.codex-plugin/plugin.json` 的原生插件、与 Claude 兼容的插件、Agent Plugins 1.0 软件包或受支持的技能包。

在 Codex 市场中，请使用本地路径引用同一代码仓库中的插件：

```json
{
  "name": "team-plugins",
  "interface": {
    "displayName": "Team plugins"
  },
  "plugins": [
    {
      "name": "team-tools",
      "source": {
        "source": "local",
        "path": "./plugins/team-tools"
      }
    }
  ]
}
```

该路径相对于所选的市场根目录，而非 `.agents/plugins/`。

与 Claude 兼容的市场可以用路径字符串指定每个本地插件：

```json
{
  "name": "team-plugins",
  "plugins": [
    {
      "name": "team-tools",
      "source": "./plugins/team-tools"
    }
  ]
}
```

Codex 市场条目还支持使用 `source: "url"` 引用位于 GitHub 代码仓库根目录的插件，使用 `source: "git-subdir"` 引用位于 GitHub 代码仓库子目录的插件。例如：

```json
{
  "name": "team-tools",
  "source": {
    "source": "git-subdir",
    "url": "https://github.com/example/team-tools.git",
    "path": "./plugins/team-tools",
    "ref": "main"
  }
}
```

对于 Git 来源，您可以指定 `ref` 或完整的 40 字符提交 `sha`。用于授权的 GitHub 账号必须有权读取所有被引用的代码仓库。目前，工作空间仅支持从 GitHub 代码仓库导入插件。

<a name="section-4"></a>

## 配置工作空间访问权限

请在工作空间中为每个插件配置安装和身份验证设置。导入和同步时不会应用代码仓库中的这些设置。相关设置值包括 `AVAILABLE`、`INSTALLED_BY_DEFAULT`、`NOT_AVAILABLE`、`ON_INSTALL` 和 `ON_USE`。同步更新或将插件转由 GitHub 管理时，现有工作空间设置会保留。

在**安装策略**中，为每个符合条件的角色选择**可用**或**已安装**。同时，请启用插件所需的应用，并确认成员有权访问所连接的服务。导入插件不会授予成员应用访问权限，也不会连接成员的账号。有关如何选择访问权限和操作设置，请参阅[插件控制](apps-and-connectors.md)。

<a name="section-5"></a>

## 将现有插件转由 GitHub 管理

在现有插件的市场条目中添加 `pluginId`：

```json
{
  "name": "team-tools",
  "pluginId": "plugin_0123456789abcdef0123456789abcdef",
  "source": {
    "source": "local",
    "path": "./plugins/team-tools"
  }
}
```

从**管理** > **插件**打开插件，复制其 URL 中 `/plugins/` 后面的 ID。在市场条目中，将 `pluginId` 与 `name` 和 `source` 放在同一层级。现有插件必须位于同一工作空间中，且条目的 `name` 必须与现有插件的名称一致。

如果工作空间插件尚未由 GitHub 管理，您可以使用此方法将其转由 GitHub 管理。插件会保留其 ID、共享设置和工作空间设置。今后的更新来自 GitHub，因此您将无法再通过上传归档文件来替换插件。如果插件已由其他 GitHub 来源管理，则无法使用此方法。

<a name="section-6"></a>

## 仅限桌面端的插件

标有**仅限桌面端**的插件无法在 ChatGPT 网页版中运行。如果导入的插件声明了 MCP 服务器，就可能带有此标签，即使服务器使用的是远程 HTTPS URL。仅添加 `.app.json` 引用不会移除此标签。

<a name="section-7"></a>

## 使用 `.app.json` 引用现有应用

在插件根目录中添加 `.app.json`。文件名必须以点号开头，不支持不带点号的 `app.json`。

```json
{
  "apps": {
    "team-tools": {
      "id": "asdk_app_example",
      "required": true
    }
  }
}
```

将 `asdk_app_example` 替换为现有应用的 ID。支持的应用 ID 以 `asdk_app_`、`connector_` 或 `templated_apps_` 开头。请使用应用 ID，不要使用 `plugin_...` ID。例如，插件 URL 中的 `plugin_asdk_app_example` 对应的应用是 `asdk_app_example`。

键 `team-tools` 指定此引用在文件中的名称。如果插件依赖该应用，请将 `required` 设为 `true`。您可以添加更多条目来引用其他现有应用。

对于原生插件，请将 `apps` 设为 `./.app.json`，并将此设置写入 `.codex-plugin/plugin.json`。本例的完整清单如下：

```json
{
  "name": "team-tools",
  "version": "1.0.0",
  "description": "Use the team's approved tools.",
  "author": {
    "name": "Example team"
  },
  "apps": "./.app.json",
  "interface": {
    "displayName": "Team tools",
    "shortDescription": "Use approved team tools",
    "longDescription": "Connect to the team's existing app.",
    "developerName": "Example team",
    "category": "Productivity",
    "capabilities": ["Read"]
  }
}
```

请按以下目录结构存放文件：

```text
team-plugins/
├── .agents/plugins/marketplace.json
└── plugins/team-tools/
    ├── .codex-plugin/plugin.json
    └── .app.json
```

该文件指向一个现有应用。它不会创建应用，也不会向任何人授予访问权限。请向需要该应用的角色开放访问权限，并让成员完成必要的身份验证。应用的权限、允许执行的操作以及所连接服务的访问权限仍然适用。

<a name="section-8"></a>

## 保持插件更新

新市场每天检查更新。您可以打开**管理** > **插件** > **市场**，选中相应市场，然后选择**立即同步**来请求更新，无需等待自动同步。

同步时可以从市场添加新插件，也可以更新现有插件。由于自动同步也会导入新插件，请在合并代码仓库中的更改之前先进行审查。

每次同步后，请查看同步状态和已保存的报告。即使同步已完成，个别插件仍可能出现错误。如果某项更新无效，现有插件会保留上一个可用版本。请在 GitHub 中修复问题，然后选择**立即同步**重试。

从市场中移除某个插件的条目后，工作空间会保留该插件的副本，并将其标记为**来源中已不存在**。如果在 ChatGPT 中删除整个市场，从该市场导入的所有插件都会被删除。

<a name="section-9"></a>

## 重新连接 GitHub 或更换授权账号

市场同步使用导入该市场的管理员所建立的 GitHub 连接。

要重新连接，请先确认导入市场的管理员仍可使用其 GitHub 账号读取市场代码仓库及其引用的所有代码仓库。然后，该管理员应在 ChatGPT 中打开 GitHub 插件，重新连接自己的账号。

要更换所有者，请由新的工作空间管理员通过**管理** > **插件** > **添加** > **导入市场**重新导入该市场。**来源**、**路径**和**分支、标签或提交**均须填写与之前相同的值。后续同步将使用新管理员的 GitHub 连接。

重新连接或更换所有者时，请保留现有市场。删除市场也会删除从中导入的插件。

---

[全书目录](../../CATALOG.md) · [上一章 · 插件管控](apps-and-connectors.md) · [下一章 · 技能管控](skills.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/plugin-management)
