# 图片输入

[全书目录](../CATALOG.md) · [上一章 · 处理文件](artifacts-viewer.md) · [下一章 · 生成图片](image-generation.md)

<details>
<summary>本章目录</summary>

- [围绕图像编写提示词](#section-1)
- [选择合适的图像功能](#section-2)

</details>

如果任务需要视觉上下文，请在提示词中附上相关图像，例如报错截图、界面设计稿、架构图或现有素材。请说明您希望 ChatGPT 检查哪些内容，以及您想得到什么结果。不要只靠图像来说明任务。

**app**

按住 <kbd>Shift</kbd> 键，将图像拖入提示词编辑器，即可将其作为上下文。您也可以让 ChatGPT 查看设备上的图像，或让它使用截图工具验证另一款应用中的工作成果。

**web**

在 ChatGPT 网页版的编辑器中，您可以添加图像附件，也可以粘贴或拖入图像。请在提示词中说明您希望 ChatGPT 检查图像中的哪些内容，以及您想得到什么结果。

**cli**

将图像粘贴到交互式编辑器中，或通过命令行传入一个或多个文件：

```bash
codex -i screenshot.png "Explain this error and suggest the smallest fix"
codex --image before.png,after.png "Compare these states and list the regressions"
```

要传入多张图像，请用逗号分隔文件路径，或多次使用 `--image`。Codex 支持 PNG、JPEG 等常见图像格式。

**ide**

按住 <kbd>Shift</kbd> 键，将图像拖入提示词编辑器。这样，扩展程序就会接收拖入的图像，而不会将其传给代码编辑器。

<a name="section-1"></a>

## 围绕图像编写提示词

说明图像展示了什么，指出需要关注的区域，并写明所需的输出和限制条件。如果您附上了多张图像，请逐一说明每张图像的内容，以及 ChatGPT 应如何比较它们。

例如：

```text
请将此结账页面与设计稿进行对比。仅调整间距和排版，不要更改页面行为。请用新的截图验证修改结果。
```

<a name="section-2"></a>

## 选择合适的图像功能

如果您希望 ChatGPT 查看视觉参考资料，请使用图像输入。如果您希望 ChatGPT 创建或编辑图像，请使用[图像生成](image-generation.md)功能。

---

[全书目录](../CATALOG.md) · [上一章 · 处理文件](artifacts-viewer.md) · [下一章 · 生成图片](image-generation.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/image-inputs)
