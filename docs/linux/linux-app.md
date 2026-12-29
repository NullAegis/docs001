# Linux 客户端

[全书目录](../../CATALOG.md) · [上一章 · Windows 客户端](../windows/windows-app.md) · [下一章 · 移动端 Codex](../mobile.md)

<details>
<summary>本章目录</summary>

- [支持的发行版和架构](#section-1)
- [下载适用的软件包](#section-2)
- [在 Ubuntu 或 Debian 上安装](#section-3)
- [在 Fedora 上安装](#section-4)
- [在 Arch Linux 上安装](#section-5)
- [更新应用](#section-6)
- [兼容性和限制](#section-7)
- [Wayland 支持](#section-8)
- [后续步骤](#section-9)

</details>

Linux 版 ChatGPT 桌面应用现已推出预览版。请安装与您的 Linux 发行版和处理器架构匹配的软件包，然后登录您的 ChatGPT 账户，即可处理项目和本地文件，并使用 Codex。

<a name="section-1"></a>

## 支持的发行版和架构

预览版支持以下 Linux 发行版的桌面版本：

- Ubuntu 24.04 LTS 和 26.04 LTS
- Debian 13
- Fedora 43 和 44
- Arch Linux（已完整更新到最新状态的滚动发行版）

每个受支持的发行版都提供适用于 x64 和 ARM64 处理器的软件包。要查看您的处理器架构，请运行：

```bash
uname -m
```

如果输出为 `x86_64`，则表示处理器架构为 x64。如果输出为 `aarch64` 或 `arm64`，则表示处理器架构为 ARM64。

<a name="section-2"></a>

## 下载适用的软件包

如果您使用 Ubuntu 或 Debian，请选择 `.deb` 软件包；如果使用 Fedora，请选择 `.rpm` 软件包；如果使用 Arch Linux，请使用安装脚本：

| 发行版 | 架构 | 下载 |
| --- | --- | --- |
| Ubuntu 或 Debian | x64 | [下载适用于 x64 的 `.deb` 软件包](https://persistent.oaistatic.com/codex-app-prod/linux/deb/latest/chatgpt_amd64.deb) |
| Ubuntu 或 Debian | ARM64 | [下载适用于 ARM64 的 `.deb` 软件包](https://persistent.oaistatic.com/codex-app-prod/linux/deb/latest/chatgpt_arm64.deb) |
| Fedora | x64 | [下载适用于 x64 的 `.rpm` 软件包](https://persistent.oaistatic.com/codex-app-prod/linux/rpm/latest/chatgpt.x86_64.rpm) |
| Fedora | ARM64 | [下载适用于 ARM64 的 `.rpm` 软件包](https://persistent.oaistatic.com/codex-app-prod/linux/rpm/latest/chatgpt.aarch64.rpm) |
| Arch Linux | x64 | [使用脚本安装](linux-app.md#install-on-arch-linux) |
| Arch Linux | ARM64 | [使用脚本安装](linux-app.md#install-on-arch-linux) |

<a name="section-3"></a>

## 在 Ubuntu 或 Debian 上安装

下载与您的处理器架构匹配的 `.deb` 软件包。然后打开终端，切换到软件包所在的目录，使用 `apt` 安装：

```bash
cd ~/Downloads
sudo apt install ./chatgpt_amd64.deb
```

如果您使用 ARM64 处理器，请将 `chatgpt_amd64.deb` 替换为 `chatgpt_arm64.deb`。

从应用程序菜单打开 **ChatGPT**，或在终端中运行 `chatgpt`。登录您的 ChatGPT 账户，然后按照[桌面应用快速入门指南](../quickstart.md)操作。

<a name="section-4"></a>

## 在 Fedora 上安装

下载与您的处理器架构匹配的 `.rpm` 软件包。然后打开终端，切换到软件包所在的目录，使用 `dnf` 安装：

```bash
cd ~/Downloads
sudo dnf install ./chatgpt.x86_64.rpm
```

如果您使用 ARM64 处理器，请将 `chatgpt.x86_64.rpm` 替换为 `chatgpt.aarch64.rpm`。

从应用程序菜单打开 **ChatGPT**，或在终端中运行 `chatgpt`。登录您的 ChatGPT 账户，然后按照[桌面应用快速入门指南](../quickstart.md)操作。

<a name="section-5"></a>

## 在 Arch Linux 上安装

在 Arch Linux 上打开终端，下载并运行安装脚本：

```bash
curl --proto '=https' --tlsv1.2 -fL -o install-arch.sh \
  https://persistent.oaistatic.com/codex-app-prod/linux/install-arch.sh
sudo bash install-arch.sh
```

脚本会检测您的处理器架构，配置经过签名的 OpenAI 软件包仓库，并安装 ChatGPT。安装过程中会升级整个系统，并提示您确认。

从应用程序菜单打开 **ChatGPT**。登录您的 ChatGPT 账户，然后按照[桌面应用快速入门指南](../quickstart.md)操作。

<a name="section-6"></a>

## 更新应用

安装时会配置经过签名的 OpenAI 软件包仓库。后续更新可通过您所用发行版的软件包管理器安装。

在 Ubuntu 或 Debian 上，运行：

```bash
sudo apt update
sudo apt install --only-upgrade chatgpt
```

在 Fedora 上，运行：

```bash
sudo dnf upgrade --refresh chatgpt
```

在 Arch Linux 上，运行以下命令升级整个系统，同时更新应用：

```bash
sudo pacman -Syu
```

<a name="section-7"></a>

## 兼容性和限制

预览版支持[支持的发行版和架构](linux-app.md#section-1)一节中列出的桌面发行版。应用也可能在其他 Linux 发行版上运行，但这些发行版尚未获得正式支持。

部分功能有单独的平台要求。例如，[计算机使用](../computer-use.md)功能可在 macOS 和 Windows 上使用，但 Linux 预览版暂不支持。后续版本将添加对 Linux 的支持。

<a name="section-8"></a>

## Wayland 支持

原生 Wayland 支持目前处于实验阶段，后续会继续改进。在 Wayland 会话中，如果 XWayland 可用，应用会使用 XWayland。要明确指定使用原生 Wayland，请完全退出应用，然后从终端启动：

```bash
chatgpt --ozone-platform=wayland
```

由于原生 Wayland 支持仍在完善中，浮动窗口、窗口定位、焦点和键盘快捷键等功能可能无法完全正常工作。

<a name="section-9"></a>

## 后续步骤

- 按照[桌面应用快速入门指南](../quickstart.md)操作。
- 配置 [Chrome 扩展程序](../chrome-extension.md)以启用浏览器集成。
- 查看本地项目和命令的[权限](../permissions.md)。

---

[全书目录](../../CATALOG.md) · [上一章 · Windows 客户端](../windows/windows-app.md) · [下一章 · 移动端 Codex](../mobile.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/linux/linux-app)
