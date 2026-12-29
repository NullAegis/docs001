# 生成图片

[全书目录](../CATALOG.md) · [上一章 · 图片输入](image-inputs.md) · [下一章 · 数据可视化](visualizations.md)

<details>
<summary>本章目录</summary>

- [生成或编辑图像](#section-2)
- [编写有效的图像提示词](#section-3)
- [调整生成结果](#section-4)
- [使用多张参考图像](#section-5)
- [在图像中添加文字](#section-6)
- [制作信息图和内容密集的版面](#section-7)
- [其他注意事项](#section-8)
- [相关文档](#section-9)

</details>

您可以让 ChatGPT 生成或编辑图像。在编写代码时或在 ChatGPT 聊天中，您都可以使用图像生成功能创建界面素材、横幅、背景、插图、精灵图集和占位图。

**app**

在 App 的编辑器中描述您想生成的图像。如果您希望 ChatGPT 改造现有素材，或以该素材作为视觉参考，请添加参考图像。

<a name="section-1"></a>

### 查看和编辑生成的图像

选择一张生成的图像，即可打开大图查看器。您可以切换到**聚焦视图**仔细查看单张图像，也可以切换到**画布视图**查看同一聊天中生成的所有图像。

在**画布视图**中，使用**评论**为一张或多张图像添加具体的修改意见。选择**多选**，选中要一起提交的图像，然后在同一聊天中发送评论和补充的编辑要求。请说明哪些地方需要修改，哪些地方应保持原样。

**web**

在 ChatGPT 网页版的聊天中描述您想生成的图像。如果您希望 ChatGPT 编辑某张图像，或以它作为视觉参考，请将该图像附加到编辑器中。

**cli**

在交互式会话中描述您想生成的图像，或在提示词中加入 `$imagegen` 来显式调用图像生成技能。如果您希望以现有图像作为生成时的参考，请使用 `-i` 或 `--image` 附上该图像。

**ide**

在扩展程序的聊天中描述您想生成的图像。如果您希望 Codex 编辑现有素材或在其基础上继续创作，请按住 <kbd>Shift</kbd> 键，将参考图像拖入编辑器。

<a name="section-2"></a>

## 生成或编辑图像

用自然语言描述您想要的图像。如果您希望 ChatGPT 改造或扩展现有素材，请添加参考图像。

**app,cli,ide**

在提示词中加入 `$imagegen` 即可显式调用图像生成技能。

内置图像生成功能使用 `gpt-image-2`，其用量计入您的 Codex 通用额度。在类似的对话轮次中，生成图像时消耗套餐内额度的速度平均是不生成图像时的 3 至 5 倍，具体取决于图像质量和尺寸。如果需要批量生成较多图像，请在环境中设置 `OPENAI_API_KEY`，然后让 ChatGPT 通过 API 生成图像，这样就会按 API 价格计费。

**web**

在 ChatGPT 网页版中，图像生成功能是否可用及其使用限额取决于您的套餐和工作空间设置。要以编程方式生成图像，请使用[图像生成 API](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation)。

**app,web**

<a name="section-3"></a>

## 编写有效的图像提示词

有效的图像提示词通常只需一到三句清晰的话。请描述决定图像能否满足需求的细节：

- 说明图像的用途或目标受众。
- 指明画面的主体，并说明画面中正在发生什么。
- 描述场景、构图和视觉风格。
- 如果取景、尺寸、光照、颜色或材质会影响效果，请加以说明。
- 明确限制条件，包括图像中不得出现的内容。

尽量描述具体可见的细节，少用笼统的评价。例如，与其要求“光照漂亮”，不如说明光线从哪里照来。对于必须保持不变的要求，请再次强调。

**示例提示词:**

```text
为员工入职指南创作一幅简洁的刊物插图。画一个人坐在书桌前梳理项目，桌上放着笔记本电脑、笔记本和一张简单的进度清单。让柔和的日光从左侧窗户照进来，配色克制，风格现代而亲切。背景保持简洁。不要出现标志、文字或带有未来感的画面元素。
```

<a name="section-4"></a>

## 调整生成结果

从核心想法入手，然后有针对性地小幅修改。每次只调整一个元素，以免构图和其他重要细节随之改变。您也可以选中图像中的特定区域，描述要对该区域做的修改。

编辑现有图像时，请明确说明哪些地方需要修改，哪些地方必须保持原样。

**示例提示词:**

```text
编辑所附图像。只把马克杯换成一盆小植物。人物、桌面布局、光照、颜色、裁剪范围以及其他所有细节都必须完全保持原样。不要添加文字或标志。
```

如果需要做较大范围的调整，请直接说明具体改法，例如提亮画面、降低色彩饱和度、简化背景，或在保留构图的同时改变风格。

<a name="section-5"></a>

## 使用多张参考图像

如果您希望用一张图像确定内容，用另一张确定风格、布局或其他视觉效果，可以选用少量参考图像。按顺序指明每张图像，并解释它们之间的关系。组合不同元素时，请用前景、背景、左侧、右侧等词说明位置。

**示例提示词:**

```text
图 1 是要编辑的产品照片，图 2 是风格参考图。保留图 1 中的产品、拍摄角度、布局和物件，采用图 2 中简洁的线条、低饱和度的配色和柔和的阴影。让产品保持居中，右上角留白，以便稍后添加文案。
```

<a name="section-6"></a>

## 在图像中添加文字

图像中的文字应简短，并在提示词中准确写明。用引号括起要显示的原文，保留所需的大小写，并描述字体样式、字号、颜色和位置。如果名称不常见且拼写必须准确，请逐个列出字母。说明是否允许出现其他文字。

**示例提示词:**

```text
只添加标题“SPRING WORKSHOP”，使用大号白色粗体无衬线字体，在图像上方三分之一区域内居中排列。标题保持在一行内。不要添加任何其他文字，也不要改动底图。
```

<a name="section-7"></a>

## 制作信息图和内容密集的版面

您可以使用图像生成功能为图解、海报、带标注的示意图、时间线等信息丰富的视觉素材制作初稿。请描述信息层级和布局，使用简短的标签，并要求文字清晰锐利。如果文案较多，或成品对文字排版有严格要求，请逐字核对，必要时在设计工具中完成定稿。

<a name="section-8"></a>

## 其他注意事项

- **谨慎使用人物肖像。** 描绘真实人物时，请在适当情况下提供参考照片，并确认您已获准使用其肖像。
- **要求采用原创设计。** 请要求使用通用或原创设计，避免模仿特定品牌、产品、艺术家或艺术作品。
- **可自行决定是否注明来源。** 使用生成的图像时，无需注明来源为 OpenAI。如果制作过程有助于读者理解素材，您可以加以说明。
- **遵守适用政策。** 使用图像时，请遵守您所在组织的指南和 [OpenAI 使用政策](https://openai.com/policies/usage-policies/)。

<a name="section-9"></a>

## 相关文档

**app**

- [Codex 定价](pricing.md#image-generation-usage-limits)
- [图像输入](image-inputs.md)
- [图像生成 API 指南](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation)
- [处理文件](artifacts-viewer.md)
- [使用 ChatGPT 创建图像](https://openai.com/academy/image-generation/?utm_source=learn_website)

[图像生成示例集](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation?gallery=open)

查看更多图像生成提示词和对应的生成结果。

**web**

- [图像输入](image-inputs.md)
- [图像生成 API 指南](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation)
- [处理文件](artifacts-viewer.md)
- [使用 ChatGPT 创建图像](https://openai.com/academy/image-generation/?utm_source=learn_website)

[图像生成示例集](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation?gallery=open)

查看更多图像生成提示词和对应的生成结果。

**cli,ide**

- [Codex 定价](pricing.md#image-generation-usage-limits)
- [图像输入](image-inputs.md)
- [图像生成 API 指南](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation)
- [处理文件](artifacts-viewer.md)

[图像生成示例集](https://developers.openai.com/zh-Hans/api/docs/guides/image-generation?gallery=open)

查看更多图像生成提示词和对应的生成结果。

---

[全书目录](../CATALOG.md) · [上一章 · 图片输入](image-inputs.md) · [下一章 · 数据可视化](visualizations.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/image-generation)
