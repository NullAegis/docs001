# Fast 与 Ultrafast 模式

[全书目录](../../CATALOG.md) · [上一章 · 集成终端](../integrated-terminal.md) · [下一章 · CLI 命令与选项](../developer-commands--cli.md)

<details>
<summary>本章目录</summary>

- [在编辑器中选择速度](#section-1)
- [快速模式](#section-2)
- [超快模式](#section-3)
- [Codex CLI 命令](#section-5)
- [API 计费](#section-6)
- [下线与迁移](#section-7)

</details>

> Illustration: 星空动画演示超快模式。

在 ChatGPT 和 Codex 中，同一模型在**快速**和**超快**模式下生成 Token 的速度比**标准**模式更快。两种模式都可能消耗更多方案内用量或额度。

<a name="section-1"></a>

## 在编辑器中选择速度

要在 ChatGPT 中使用 Sol 的快速模式或超快模式，请选择滑块上方的模型名称，打开 **Older Models**，然后选择 **GPT-6.2 Sol Work**。ChatGPT 中默认的 **GPT-6.2 Sol** 使用标准速度。如果您的工作空间仅向您授予了 **Work Local** 访问权限，滑块上的 Sol 选项就已使用 GPT-6.2 Sol Work。

在网页版 ChatGPT 或 Codex 桌面应用中，打开编辑器中的模型或推理强度选择器。您看到的速度选项取决于您的方案和权限。

- 如果您可以使用**超快**模式，选择闪电图标打开速度菜单，然后选择所需的速度。
- 如果您只有**标准**和**快速**两个选项，选择闪电图标即可立即在两者之间切换。

在高级选择器中，选择**速度**。在移动版 ChatGPT 中，打开模型选择器，然后使用其中的速度设置。

> Illustration: GPT-6.2 Astra 的速度选择器，提供标准、快速和超快三个选项。

<a name="section-2"></a>

## 快速模式

GPT-6.3 Astra、Codex 中的 GPT-6.2 Sol 和 ChatGPT 中的 GPT-6.2 Sol Work 均支持快速模式。有关支持快速模式的完整模型列表及各模型的用量费率，请参阅[快速模式定价](../pricing.md#speed-multipliers)。

使用 ChatGPT 账号登录后，您也可以在 Codex CLI 和 IDE 扩展程序中使用快速模式。

<a
  id="astra-ultrafast"
  className="block scroll-mt-[var(--docs-scroll-offset)]"
></a>

<a name="section-3"></a>

## 超快模式

<a
  id="gpt-62-speed-options"
  className="block scroll-mt-[var(--docs-scroll-offset)]"
></a>

GPT-6.2 Astra 和支持超快模式的 GPT-6.2 Sol 版本在超快模式下生成 Token 的速度最高可达各自在标准模式下的 4.5 倍。如果选择 Sol，请在 ChatGPT 中使用 **GPT-6.2 Sol Work**，或在 Codex 中使用 **GPT-6.2 Sol**。您可以在 ChatGPT 或 Codex 应用的[编辑器](speed.md#choose-a-speed-in-the-composer)中选择超快模式，也可以通过 [Codex CLI](speed.md#codex-cli-controls) 启用该模式。

- **Pro。** 使用 Pro $200 方案时，仅可在 Codex 中使用 GPT-6.2 Sol 的超快模式。Pro $500 方案支持在这两个模型上使用超快模式。该模式会优先消耗方案内用量，用尽后再扣减可用额度。[比较 ChatGPT Pro 各档方案](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)。
- **Enterprise 和 Edu。** 在符合条件的工作空间中，这两个模型均支持超快模式。如果您看不到该选项，请让工作空间所有者检查[模型访问权限和超快模式权限](speed.md#ultrafast-plan-and-workspace-requirements)。

用量取决于您的方案和所选速度。有关方案内用量、已购额度和适用的按量付费费率，请参阅[超快模式定价](../pricing.md#speed-multipliers)。

Pro $500 方案以及符合条件的 Enterprise 和 Edu 方案也支持在 GPT-6 Astra 和 GPT-6.1 Sol 上使用超快模式。在 Codex 中，GPT-6 Astra 在超快模式下生成 Token 的速度最高可达标准模式的 8 倍。

<a id="availability-and-billing-details"></a>

<a name="section-4"></a>

### 超快模式对方案和工作空间的要求

Enterprise 工作空间须采用按额度计费或以美元按用量计费的协议。Edu 工作空间须使用按额度计费的方案。

工作空间所有者必须启用[希望成员使用的 GPT-6.2 模型](../enterprise/workspace-model-availability.md#gpt-62-astra-and-gpt-62-sol-in-enterprise-and-edu)。超快模式有独立的权限，默认关闭。所有者可以在[工作空间权限](../enterprise/roles-and-workspace-permissions.md)中为指定用户或整个工作空间启用此权限。[按用户设置的支出控制措施](../enterprise/usage-limits.md)同样适用。

GPT-6.2 Astra、GPT-6.2 Sol 和 GPT-6 Astra 的超快模式仅支持在美国实现推理驻留。GPT-6.1 Sol 的超快模式还支持在欧洲（欧洲经济区及瑞士）实现推理驻留。

<a name="section-5"></a>

## Codex CLI 命令

在 CLI 中，输入 `/` 查看当前模型支持的命令。使用 `/fast` 或 `/ultrafast` 选择速度。再执行一次当前模式对应的命令，即可切回标准模式。CLI 会保存您的选择。要在底部状态栏显示快速模式，请使用 `/statusline`。

<a name="section-6"></a>

## API 计费

使用 API 密钥登录 Codex 时，按 API 的 Token 费率计费。只有使用 ChatGPT 账号登录时，才适用 ChatGPT 的额度扣减倍数。有关受支持的模型、请求配置和定价，请参阅 [API 中的超快模式](https://developers.openai.com/zh-Hans/api/docs/guides/ultrafast-mode)。

<a name="section-7"></a>

## 下线与迁移

对于使用 ChatGPT 账号登录的用户，[GPT-5.5 已从 Codex 下线](../models.md#gpt-55-retirement)，下线时间为 2026 年 10 月 14 日太平洋夏令时间中午 12:00（UTC 19:00）。

---

[全书目录](../../CATALOG.md) · [上一章 · 集成终端](../integrated-terminal.md) · [下一章 · CLI 命令与选项](../developer-commands--cli.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/agent-configuration/speed)
