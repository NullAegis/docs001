# WSL

[全书目录](../../CATALOG.md) · [上一章 · Windows 沙箱](windows-sandbox.md) · [下一章 · 选择运行环境](../environments/modes.md)

<details>
<summary>本章目录</summary>

- [从 WSL 中启动 VS Code](#section-1)
- [在 WSL 中使用 Codex CLI](#section-5)
- [在 WSL 中开发代码](#section-6)
- [故障排查与常见问题](#section-7)

</details>

使用 WSL2 时，Codex 在 Linux 环境中运行，不使用原生 [Windows 沙盒](windows-sandbox.md)。如果您需要 Linux 原生开发工具，或者您的代码仓库和开发流程都已在 WSL2 中，又或者现有的 Windows 沙盒实现无法满足您的需求，请选择 WSL2。

Codex `0.114` 是最后一个支持 WSL1 的版本。从 Codex `0.115` 开始，Linux 沙盒改用 `bubblewrap`，因此 Codex 不再支持 WSL1。

<a name="section-1"></a>

## 从 WSL 中启动 VS Code

有关详细步骤，请参阅 [VS Code 官方 WSL 教程](https://code.visualstudio.com/docs/remote/wsl-tutorial)。

<a name="section-2"></a>

### 前提条件

- Windows 上已安装 WSL。要安装 WSL，请以管理员身份打开 PowerShell，然后运行 `wsl --install`（Ubuntu 是常用的 Linux 发行版）。
- VS Code 中已安装 [WSL 扩展程序](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl)。

<a name="section-3"></a>

### 从 WSL 终端打开 VS Code

```bash
# From your WSL shell
cd ~/code/your-project
code .
```

这会打开一个连接到 WSL 的远程窗口，在需要时安装 VS Code Server，并确保集成终端在 Linux 中运行。

<a name="section-4"></a>

### 确认已连接到 WSL

- 查看绿色状态栏，确认其中显示 `WSL: <distro>`。
- 集成终端应显示 Linux 路径（例如 `/home/...`），而不是 `C:\`。
- 您可以运行以下命令来验证连接：

```bash
  echo $WSL_DISTRO_NAME
```

  该命令会输出您所用发行版的名称。

如果状态栏中没有显示“WSL: …”，请按 `Ctrl+Shift+P`，选择 `WSL:
  Reopen Folder in WSL`。为获得最佳性能，请将代码仓库存放在 `/home/...` 下，而不是 `C:\` 下。

如果 Windows 应用或项目选择器中没有显示您的 WSL 代码仓库，请在文件选择器或文件资源管理器中输入 `\\wsl$`，然后进入您所用发行版的主目录。

<a name="section-5"></a>

## 在 WSL 中使用 Codex CLI

以管理员身份打开 PowerShell 或 Windows 终端，然后运行以下命令：

```powershell
# Install default Linux distribution (like Ubuntu)
wsl --install

# Start a shell inside Windows Subsystem for Linux
wsl
```

然后在 WSL shell 中运行以下命令：

```bash
# Install and run Codex in WSL
curl -fsSL https://chatgpt.com/codex/install.sh | sh
codex
```

<a name="section-6"></a>

## 在 WSL 中开发代码

- 在 `/mnt/c/...` 等挂载 Windows 驱动器的路径下开发，可能比在 Windows 原生路径下更慢。请将代码仓库存放在 Linux 主目录下（例如 `~/code/my-app`），以提高 I/O 速度并减少符号链接和权限问题：
```bash
  mkdir -p ~/code && cd ~/code
  git clone https://github.com/your/repo.git
  cd repo
```
- 如果您需要从 Windows 访问这些文件，可以在文件资源管理器中打开 `\\wsl$\Ubuntu\home\&lt;user&gt;`。

<a name="section-7"></a>

## 故障排查与常见问题

<a name="section-8"></a>

### 在 WSL 中处理大型代码仓库时速度较慢

- 确认您的工作目录不在 `/mnt/c` 下。请将代码仓库移至 WSL 中（例如 `~/code/...`）。
- 如有需要，请为 WSL 分配更多内存和 CPU 资源。运行以下命令将 WSL 更新到最新版本：
```powershell
  wsl --update
  wsl --shutdown
```

<a name="section-9"></a>

### WSL 中的 VS Code 找不到 codex

确认 WSL 中存在该可执行文件，并且其所在目录已列入 `PATH`：

```bash
which codex || echo "codex not found"
```

如果找不到该可执行文件，请按照 [Codex CLI 设置说明](wsl.md#use-codex-cli-with-wsl)进行操作。

---

[全书目录](../../CATALOG.md) · [上一章 · Windows 沙箱](windows-sandbox.md) · [下一章 · 选择运行环境](../environments/modes.md)

[OpenAI · 中文来源](https://learn.chatgpt.com/zh-Hans/docs/windows/wsl)
