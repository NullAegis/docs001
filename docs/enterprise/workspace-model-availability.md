# 工作区模型可用性

[全书目录](../../CATALOG.md) · [上一章 · 访问令牌](access-tokens.md) · [下一章 · Windows 部署](windows-deployment.md)

<details>
<summary>本章目录</summary>

- [确认模型访问权限的适用范围](#section-1)
- [为员工设置初始默认值](#section-2)
- [设置推理级别和速度上限](#section-3)
- [ChatGPT Enterprise 模型的管理员预览](#section-4)
- [保存预览阶段和正式发布阶段的访问设置](#section-5)
- [Enterprise 和 Edu 中的 GPT-6.2 Astra 和 GPT-6.2 Sol](#section-6)
- [Enterprise 中的 GPT-6 Sol 和 Luna](#section-7)
- [Enterprise 中的 GPT-6.1 Sol](#section-8)
- [Enterprise 中的 GPT-6 Astra](#section-9)
- [为 GPT-5.5 下线做准备](#section-10)
- [为 GPT-5.4 下线做准备](#section-11)
- [区分模型访问权限与运行时权限](#section-12)
- [排查模型访问问题](#section-13)
- [最新参考资料](#section-14)
- [相关文档](#section-15)

</details>

用户可以使用哪些模型，取决于其使用的产品入口和登录方式。ChatGPT 工作空间的模型设置不会自动应用于 ChatGPT 桌面应用中的 Codex、Codex CLI、IDE 扩展程序、Codex 云端或 OpenAI API。

有关管理机制的完整说明，请参阅[角色与工作空间权限](roles-and-workspace-permissions.md)。

<a name="section-1"></a>

## 确认模型访问权限的适用范围

| 产品或身份验证范围 | 决定模型访问权限的因素 | 最新参考资料 |
| --- | --- | --- |
| ChatGPT 工作空间 | 工作空间套餐、成员访问权限、工作空间设置以及支持的角色权限 | [ChatGPT Enterprise 和 Edu 的模型与限制](https://help.openai.com/en/articles/11165333-chatgpt-enterprise-models-limits) |
| ChatGPT 桌面应用中的 Codex、Codex CLI 和 IDE 扩展程序（使用 ChatGPT 登录） | 相应客户端支持的模型，以及当前登录的 ChatGPT 账号所拥有的访问权限 | [Codex 模型](../models.md)和最新工作空间指南 |
| Codex 云端 | 托管的 Codex 工作流支持的模型，以及当前登录的 ChatGPT 账号所拥有的访问权限 | [Codex 模型](../models.md)和 [Codex 云端](../cloud.md) |
| ChatGPT 桌面应用中的 Codex、Codex CLI 和 IDE 扩展程序（使用 API 密钥进行身份验证） | 与密钥关联的 OpenAI API 组织和项目 | [身份验证](../auth.md)和 [OpenAI API 平台](https://platform.openai.com/docs/overview) |

请查阅用户实际使用的产品入口所对应的最新资料。不要照搬模型列表，也不要假定 ChatGPT 模型选择器中的设置对 ChatGPT 桌面应用中的 Codex、Codex CLI、IDE 扩展程序、Codex 云端和 API 平台都有相同的效果。

<a name="section-2"></a>

## 为员工设置初始默认值

授予访问权限前，请先为您的工作空间配置[模型设置](https://help.openai.com/en/articles/8411955)。工作空间所有者和管理员可以为聊天模式设置一组初始默认值，并为 Work 模式和 Codex 设置另一组。您可以根据各入口支持的选项，选择初始模型、推理级别、速度以及新建聊天时的行为。使用 ChatGPT 统一选择器的成员可以在消息输入框中看到自己可选的模型和推理强度。成员能否使用 Work 模式下的工具，仍由工作空间针对 Work 模式的访问控制决定。

这些选项只用于设置默认值，不决定访问权限。成员实际可用的模型仍取决于其席位、角色、在工作空间或 API 中使用的身份、工作空间强制执行的要求，以及成员使用的具体产品入口。设置初始默认值无法授予原本不可用的模型的访问权限，也无法覆盖这些要求。Codex 云端不支持更改默认模型。

快速模式是否可用，取决于工作空间、产品入口以及是否对 `features.fast_mode` 强制指定了值。该设置位于 [`requirements.toml`](../config-file/config-reference.md#section-7) 中，可以强制受管理的本地 Codex 客户端开启或关闭快速模式。它不属于初始默认设置，也无法覆盖工作空间或产品对快速模式可用性的限制。

<a name="section-3"></a>

## 设置推理级别和速度上限

对于 Work 模式和 Codex，Enterprise 管理员可以为每个支持此设置的模型设定推理级别和速度上限。初始默认值决定成员开始使用模型时采用的设置。通过设置上限，您可以限制成员可选的推理级别和速度，同时保留他们对该模型的访问权限。

请根据成员的工作需要，为整个工作空间或某个自定义角色设置上限。例如，您可以让成员在日常工作中继续使用某个模型，同时设置较低的上限，并允许承担研究工作的角色使用更高的推理级别和速度。推理级别和速度都会影响用量。有关当前的可用范围和用量说明，请参阅[ChatGPT 和 Codex 的用量与可用性](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)。

请按以下步骤配置上限。

1. 打开 **管理控制台** > **工作空间设置** > **模型**。
2. 选择要配置的工作空间默认设置或自定义角色。
3. 选择支持此设置的模型旁边的齿轮图标，设置该模型的最高推理级别和最高速度。

配置完成后，请重新打开设置，核对已保存的值。与一位受这些设置影响的成员一起，在支持这些设置的客户端上确认该成员实际可以选择哪些模型、推理级别和速度。如果结果与预期配置不符，请先核实分配给该成员的角色，并确认客户端是否支持这些设置，再做进一步调整。

<a name="section-4"></a>

## ChatGPT Enterprise 模型的管理员预览

在管理员预览期间，您可以让选定角色的成员在模型正式发布前试用该模型。**预览**控制谁可以在预览期间使用该模型。**正式发布**控制谁可以在预览结束时获得访问权限。

从 GPT-6.3 Astra 开始，预览期的长短和正式发布时的默认访问权限取决于模型系列。

| 发布类型 | 标准预览期 | 如果您不做任何更改，正式发布时哪些角色会获得访问权限 |
| --- | --- | --- |
| 现有系列的新版本 | 一周 | 仅限有权访问该系列任一早期版本的角色 |
| 新系列的首个模型 | 两周 | 所有角色 |

例如，预览结束时，有权访问 GPT-6.2 Astra 的角色会自动获得 GPT-6.3 Astra 的访问权限。仅有权访问 Sol 的角色则不会。

<a name="section-5"></a>

## 保存预览阶段和正式发布阶段的访问设置

在 ChatGPT Enterprise 中，如果您希望某个角色在模型正式发布后仍无法使用该模型，即使您跳过了预览，也请在预览结束前为该角色关闭**正式发布**选项。

1. 打开 **管理控制台** > **工作空间设置** > **模型**。
2. 选择要配置的工作空间默认设置或角色。
3. 如果两项设置均可编辑，请为该模型设置**预览**和**正式发布**阶段的访问权限。如果您希望两个阶段的设置不同，请先关闭**同步预览和正式发布的访问设置**，再编辑**正式发布**设置。
4. 选择**保存更改**。

如果**同步预览和正式发布的访问设置**选项可用且已开启，每次保存时，系统都会将预览阶段的访问设置复制到正式发布阶段。关闭同步并保存后，系统会保留上次保存的正式发布阶段的访问设置，除非您对其进行了修改。

保存成功后，请重新打开访问设置，核对已保存的选项。如果页面提示未能保存所有更改，部分更改可能已经保存。请按照页面提示检查并保存其余更改。

<a name="section-6"></a>

## Enterprise 和 Edu 中的 GPT-6.2 Astra 和 GPT-6.2 Sol

这两个模型在推出时均默认关闭。要让成员使用这些模型，请在您的[工作空间模型设置](https://help.openai.com/en/articles/8411955)中启用相应模型。成员还需具备相应的 Work 模式或 Codex 权限。符合条件的工作空间可以单独启用[超快](../agent-configuration/speed.md#gpt-62-speed-options)速度选项。

<a name="section-7"></a>

## Enterprise 中的 GPT-6 Sol 和 Luna

GPT-6 Sol 和 GPT-6 Luna 推出时，在 Enterprise 工作空间中默认关闭。管理员必须分别启用这两个模型，成员才能选择相应的模型。请检查您的[工作空间模型设置](https://help.openai.com/en/articles/8411955)，并在每个客户端上确认访问权限。在本地配置中选择模型无法覆盖工作空间的访问控制。

<a name="section-8"></a>

## Enterprise 中的 GPT-6.1 Sol

GPT-6.1 Sol 在 Enterprise 和 Edu 中默认关闭，直至管理员启用。更改工作空间默认值前，请查看您的[工作空间模型设置](https://help.openai.com/en/articles/8411955)和[模型可用性](../pricing.md#feature-availability)。在本地配置中选择模型不会授予访问权限。

<a name="section-9"></a>

## Enterprise 中的 GPT-6 Astra

Astra 推出时，在符合条件的 ChatGPT Enterprise 和 Edu 工作空间中默认关闭。工作空间所有者必须通过工作空间模型设置启用访问权限。访问权限不会在两周后自动开启。现有的模型抢先体验设置不会授予 Astra 访问权限。工作空间所有者可以为整个工作空间或特定角色启用 Astra。现有的产品使用资格要求仍然适用。请检查您的[工作空间模型设置](https://help.openai.com/en/articles/8411955)，并在用户使用的每个客户端上确认 Astra 是否可用。

启用访问权限和选择初始模型需要分别决定。将 Astra 设为默认模型前，请核对适用的席位、角色和计费安排。有关用量额度和计费的说明，请参阅[定价](../pricing.md)。有关任务暂停以供审查的说明，请参阅[安全监控](../agent-approvals-security.md#safety-monitoring-and-paused-tasks)。

使用 API 密钥登录时，Astra 的访问权限取决于与密钥关联的 API 组织和项目。在 ChatGPT 工作空间中启用 Astra 不会授予 API 访问权限。使用 API 密钥抢先体验 Astra 还需要配置客户端。请向负责您账户的 OpenAI 团队索取设置说明。仅选择模型或更改本地配置无法获得访问权限。

<a name="section-10"></a>

## 为 GPT-5.5 下线做准备

对于使用 ChatGPT 登录的用户，GPT-5.5 已于 2026 年 10 月 14 日太平洋夏令时间中午 12 点（UTC 19:00）从 Codex 下线。OpenAI API 和使用 API 密钥进行身份验证的 Codex 会话不受影响。

如果管理员已为受影响的用户启用 GPT-6.2 Sol，请将 GPT-6.2 Sol（`gpt-6.2-sol`）设为 Codex 工作空间的默认模型。请替换工作空间默认设置、已保存的模型设置、受管理的配置、自定义智能体和计划任务中的 `gpt-5.5`。同时检查显式指定 `gpt-5.5` 的脚本和命令。

更改默认值不会授予模型访问权限。请确认受影响的用户在每个客户端上都能使用替代模型。有关迁移指南，请参阅 [Codex 模型](../models.md#gpt-55-retirement)和[受管理的配置](managed-configuration.md)。

<a name="section-11"></a>

## 为 GPT-5.4 下线做准备

对于使用 ChatGPT 登录的用户，GPT-5.4 和 GPT-5.4 mini 已于 2026 年 8 月 31 日从 Codex 下线。如果工作空间默认设置、已保存的模型设置、受管理的配置、自定义智能体或计划任务仍指定这两个模型，请改用受影响用户的套餐和客户端支持的模型。

- 如果替代模型可用，请将 `gpt-5.4` 替换为 `gpt-6-sol`（GPT-6 Sol）。
- 如果替代模型可用，请将 `gpt-5.4-mini` 替换为 `gpt-6-luna`（GPT-6 Luna）。在 Enterprise 和 Edu 中，管理员必须先启用 Luna。

OpenAI API 和使用您自己的 API 密钥进行身份验证的 Codex 不受影响。有关迁移详情，请参阅 [Codex 模型](../models.md#deprecated-codex-models)和[受管理的配置](managed-configuration.md)。

<a name="section-12"></a>

## 区分模型访问权限与运行时权限

模型访问权限决定已通过身份验证的用户能否在支持某个模型的产品入口使用该模型。本地权限配置和受管理的要求决定智能体开始在本地运行后可以执行哪些操作，例如可以更改哪些文件或访问哪些网络目标。

权限配置无法授予模型访问权限。模型访问权限也无法放宽本次运行所受的沙盒限制、审批策略、网络控制或源系统权限限制。

<a name="section-13"></a>

## 排查模型访问问题

如果用户无法选择预期的模型，请逐项检查。

- 确认用户使用的产品入口和登录方式。
- 确认用户所在的 ChatGPT 工作空间，或其在 API 平台上使用的组织和项目。
- 检查该身份验证范围内当前生效的访问控制。
- 检查用户所选的本地客户端或 Codex 云端是否支持该模型。

<a name="section-14"></a>

## 最新参考资料

- [ChatGPT Enterprise 和 Edu 的模型与限制](https://help.openai.com/en/articles/11165333-chatgpt-enterprise-models-limits)
- [管理工作空间设置](https://help.openai.com/en/articles/8411955)
- [基于角色的访问控制](https://help.openai.com/en/articles/11750701-rbac)
- [Codex 模型](../models.md)
- [各套餐支持的 Codex 功能](../pricing.md#feature-availability)
- [身份验证](../auth.md)

<a name="section-15"></a>

## 相关文档

- [管理员部署指南](admin-setup.md)
- [群组与预配](groups-and-provisioning.md)
- [角色与工作空间权限](roles-and-workspace-permissions.md)
- [受管理的配置](managed-configuration.md)

---

[全书目录](../../CATALOG.md) · [上一章 · 访问令牌](access-tokens.md) · [下一章 · Windows 部署](windows-deployment.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/enterprise/workspace-model-availability)
