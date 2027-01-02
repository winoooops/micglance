# MicGlance

[![已发布安装包测试](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml/badge.svg?branch=main)](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml)

[English](README.md) · 简体中文

用快捷键切换静音或按住说话，在主屏或副屏上通过横幅、角标或边框查看麦克风状态。Windows、macOS 和 Linux 均可使用桌面设置面板、终端交互界面和命令行。

| 平台 | 下载 | 校验与说明 |
| --- | --- | --- |
| macOS · Apple 芯片（arm64） | **[下载 v0.0.9](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-macos-arm64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-macos-arm64.zip.sha256) · [版本说明](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |
| Windows x64 | **[下载 v0.0.9](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-win-x64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-win-x64.zip.sha256) · [版本说明](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |
| Linux x64 | **[下载 v0.0.9](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-linux-x64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-linux-x64.zip.sha256) · [版本说明](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |

[macOS 快速上手](#macos) · [Windows 快速上手](#windows) · [Linux 快速上手](#linux) · [校验下载文件](#校验下载文件)

在发布页的 **Assets** 中，根据平台选择文件名以 `-macos-arm64.zip`、`-win-x64.zip` 或 `-linux-x64.zip` 结尾的压缩包。Linux 版从 0.0.8 起提供。GitHub 自动生成的 **Source code** 压缩包包含本公开仓库的文档、图片和发布脚本。

> [!NOTE]
> 本公开仓库的 [Issues](https://github.com/winoooops/micglance/issues) 仅用于[反馈和跟踪问题](https://github.com/winoooops/micglance/issues/new?title=%5BBug%5D%20)以及[提出功能需求](https://github.com/winoooops/micglance/issues/new?title=%5BFeature%5D%20)。开发工作在私有仓库中进行，这里不接受代码贡献或合并请求（PR）。

<p align="center">
  <a href="https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-demo-en-zh.mp4">
    <img src="screenshots/demo.png" width="520" alt="飞行游戏示意画面中，绿色角标和边框提示麦克风已打开"><br>
    <strong>下载 55 秒演示视频</strong>
  </a><br>
  1080p MP4 · 英语旁白 · 中英双语字幕
</p>

## 切换界面语言

MicGlance 启动时默认跟随系统语言。点击右上角地球图标旁的下拉菜单，可选择 **简体中文**、**繁體中文**、**日本語** 或 **English**。设置面板、托盘或菜单栏、角标和横幅会立即切换语言。选择 **跟随系统** 可恢复自动匹配。系统语言暂不支持时，界面会显示英文。

| 定时横幅 | 语言菜单、角标和游戏边框 |
| --- | --- |
| <img src="screenshots/settings-zh-CN.jpg" alt="简体中文设置面板，横幅显示 1.5 秒，屏幕边框关闭" width="360"> | <img src="screenshots/languages-zh-CN.jpg" alt="展开的语言菜单，可跟随系统或选择四种语言。角标显示 3 秒，仅在游戏或全屏时显示边框" width="360"> |

这两张 Windows 截图使用了自定义快捷键 **F10**。Windows 和 macOS 的默认切换键为 **F9**。

## 选择说话方式

**切换静音** 和 **按住说话** 各有一个快捷键和开关。升级会保留原来的切换键。Windows 和 macOS 上的新配置默认启用 **F9**，按住说话默认关闭，以免占用浏览器新建标签页的 **Ctrl+T**。Linux 上两个开关默认都关闭，请先[设置桌面快捷键](#linux)。

- **两种方式都用**　打开两个开关。按切换键可以开麦或静音，也可按住说话键临时开麦。即使按下前已经开麦，结束按住说话后也会静音。在 Windows 和 macOS 上，松开组合键中的任一键都会静音。在 Linux 上请松开主键（如 **Ctrl+T** 中的 **T**）并确认静音状态。
- **只在按住时开麦**　打开 **按住说话**，再关闭 **切换静音**。MicGlance 会禁用手动开麦和命令行取消静音。

点击对应行的按键按钮，按下新组合键即可录入并启用这一行。两个快捷键不能相同。开启按住说话后，MicGlance 启动时会将麦克风静音。请保持桌面端运行。

其他应用也可以更改系统麦克风状态。如果 MicGlance 意外退出或麦克风断开后重新连接，请再次确认静音状态。

## 屏幕提示效果

以下模拟画面展示了右上角的绿色 **“已开麦”角标**和顶部中央的红色 **“麦克风已静音”横幅**。屏幕边框随麦克风状态变色，也能单独开启。

![绿色 “已开麦”角标及屏幕边框，表示未静音](screenshots/badge-live-zh-CN.png)

![红色 “麦克风已静音”横幅及屏幕边框，表示已静音](screenshots/banner-muted-zh-CN.png)

<details>
<summary>对比三种状态下的角标和横幅</summary>

![macOS 版模拟效果，左列为角标，右列为横幅，从上到下依次为未静音、已静音和设备断开](screenshots/macos-indicators-zh-CN.png)

[查看 Windows 版角标和横幅对照图](screenshots/indicators-zh-CN.png)

未静音时，横幅右侧显示波形图标。静音后，图标变为六个圆点。它们是固定的状态符号，不反映实时音量。

</details>

## 自动化测试覆盖范围

[查看已发布安装包的测试记录](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml)。各项任务会核对 ZIP、SHA-256 校验文件和 GitHub 记录的摘要，检查文件清单、处理器架构及中英文下载链接，再在对应系统上用临时配置运行包内的命令行程序。从 0.0.8 起，Linux 测试还会在虚拟显示器上打开面板，检查程序报告的角标和边框状态，并验证程序能否正常退出。测试摘要包含版本号和文件哈希。

[测试脚本](.github/check_downloads.py)会检查语言偏好、两个快捷键能否独立设置、重复组合键能否被拒绝，以及角标和边框设置能否保存，并验证计时范围、配置隔离和错误处理。测试不会操作麦克风。通过测试并不能证明真实通话或游戏内显示正常，也不代表获得反作弊系统认证。

## 快速上手

### macOS

此预览版使用临时签名（ad hoc），尚未经过 Apple 公证。首次打开时，macOS 可能会阻止程序运行。请先确认下载来源并校验文件，再参阅 [Apple 关于在 Mac 上安全打开 App 的说明](https://support.apple.com/zh-cn/102445)。

1. 下载并解压 macOS 版 ZIP，将 `MicGlance.app` 拖到“应用程序”文件夹，双击打开设置面板。
2. 选择麦克风，或保留系统默认输入设备。点击 **预览** 查看效果。默认横幅会显示 1.5 秒，预览不会改变静音状态。
3. 按 **F9** 切换静音。如果 F9 默认控制媒体播放，请按 **Fn + F9**。若快捷键冲突，点击 **切换静音** 旁的按键按钮，录入其他组合键。开启 **操作提示音** 后，静音和取消静音时会播放不同的声音。
4. 按 **Esc** 或关闭面板，快捷键仍然有效。点击菜单栏图标可重新打开设置、切换静音、预览效果或退出程序。

要切换静音，麦克风必须通过 Core Audio 提供可写的设备静音控制。部分设备只允许读取状态，另一些设备没有此项控制。遇到这种情况，可换用其他输入设备或在通话软件中静音。MicGlance 不会把输入音量调到零。手动选定的设备断开后，程序会保留原选择，等待设备重新连接。

### Windows

Windows 预览版尚未进行代码签名。设置面板需要 Microsoft Edge WebView2，命令行工具可独立使用。

1. 点击上方的 **Windows x64 下载链接**，解压 ZIP 文件。
2. 如果有旧版 MicGlance 在托盘中运行，请先退出。双击 `micglance-desktop.exe`，选择要控制的麦克风，或使用 Windows 默认输入设备。
3. 点击 **预览** 查看效果，预览不会改变静音状态。首次使用默认配置时，屏幕顶部中央会显示 1.5 秒的横幅。
4. 按 **F9** 或单击托盘图标切换静音。点击 **切换静音** 旁的按键按钮即可录入新按键或组合键。普通键盘、可编程小键盘以及能发送键盘按键的脚踏板都可以使用。

按 **Esc** 收起面板后，MicGlance 会留在系统托盘中。右键单击托盘图标，可以重新打开设置或退出程序。

### Linux

**Linux x64 版**以 Ubuntu 24.04（x86-64）为目标环境。请使用 GNU coreutils 和当前音频服务对应的工具。原生 PipeWire 需要 `pw-dump` 和 `wpctl`（`pipewire-bin`、`wireplumber`）。PulseAudio 和 PipeWire 的 Pulse 兼容服务使用 `pactl`（`pulseaudio-utils`）。桌面面板还需要 GTK 3 和 WebKitGTK 4.1（`libgtk-3-0t64`、`libwebkit2gtk-4.1-0`）。

将 ZIP 解压到固定目录，两个可执行文件放在一起。用登录桌面的用户在该目录打开终端，运行以下命令，无需 `sudo`。

```sh
chmod +x micglance micglance-desktop
./micglance devices
./micglance status
./micglance panel
```

点击 **预览** 查看效果，预览不会改变静音状态。只用终端时可运行 `./micglance interactive`。开麦前请确认所选设备，其他使用该输入设备的应用也可能收到声音。

- **托盘和屏幕提示**　托盘需要 `libayatana-appindicator3-1` 和桌面提供的 StatusNotifier 监听服务。没有托盘时，关闭面板会退出桌面端。屏幕提示需要 X11，或支持 layer shell 的 Wayland 合成器和 `libgtk-layer-shell0`。
- **全局快捷键（可选）**　按压缩包内 `README.zh-CN.md` 的说明安装 `app.micglance.MicGlance.desktop`，填入 `micglance-desktop` 的绝对路径。在面板里开启需要的快捷键，并在桌面弹出的 GlobalShortcuts 授权窗口中确认。运行 `./micglance effects --json`，查看 `desktop.shortcuts` 和 `desktop.triggers`，确认授权状态和实际分配的按键。如果仅开启按住说话却未能授权，请先关闭此功能，恢复手动开麦。
- **niri 26.12 上的按住说话**　只使用桌面门户时，按住 **Ctrl+T** 后若先松开 **Ctrl**，麦克风会一直开着，直到松开 **T**。可以改用单键，或按包内指南配置 `niri-hold-ctrl.kdl`，让先松开 Ctrl 也能静音。通话前请分别测试两种松键顺序。

## 读懂状态提示

| 状态提示 | 系统麦克风状态 |
| --- | --- |
| 🟢 已开麦 | 所选麦克风未静音。 |
| 🔴 已静音 | 所选麦克风已静音。 |
| 🟠 已断开 / 麦克风已断开 | 无法读取所选麦克风的状态。请检查设备连接或选择其他麦克风。 |

**已开麦** 表示系统中的麦克风未静音。游戏或通话软件还可以单独设置静音、按键说话、输入设备或语音激活阈值，因此对方不一定能听到你说话。

## 设置屏幕提示

先在 **屏幕提示** 中选择显示器。只有一台显示器时，选择框会变灰。所选显示器断开后，提示会暂时移到主屏，重新连接后自动恢复。

| 想要的效果 | 设置方法 |
| --- | --- |
| 短暂提示 | 选择顶部中央的 **横幅** 或右上角的 **角标**。关闭 **常驻显示**，将显示时长设为 0.1 至 60 秒。 |
| 在副屏常驻显示 | 选择副屏，选中 **角标** 或 **横幅**，再开启 **常驻显示**。 |
| 只显示边框 | 将 **状态提示** 设为 **关闭**，开启 **屏幕边框**。 |
| 常驻边框和短暂标记 | 开启 **屏幕边框**，选择 **角标**，关闭 **常驻显示**。标记消失后，边框仍会保留。 |

**仅在游戏或全屏时显示** 只限制屏幕边框。macOS 版根据前台应用的游戏分类或窗口是否覆盖整块屏幕来判断，可能漏掉部分游戏。Windows 版识别 Apex Legends 或前台全屏窗口。希望在桌面上也看到边框时，请关闭此选项。全屏应用可能会遮住提示，可以尝试无边框窗口模式。

Linux 暂不支持自动识别游戏。如果只有预览时才显示边框，请运行 `micglance config set games off`。列出显示器和使用屏幕提示时，请保持桌面端运行。

## 终端交互模式

使用 0.0.7 或更高版本，完成下方的一次性设置后，在终端运行以下命令。

```sh
micglance interactive
```

无需打开设置面板，即可查看实时麦克风状态、当前输入设备和快捷键。可在终端内切换设备、显示器、角标或横幅，设置时长、边框、提示音和界面语言。仅按住说话模式仍会阻止手动开麦。

| 按键 | 操作 |
| --- | --- |
| **空格** | 切换所选系统麦克风的实际静音状态 |
| **↑ ↓** / **← →** | 上下选择设置，左右预选新值 |
| **Enter** / **Esc** | 保存或取消编辑 |
| **P** / **S** | 预览屏幕提示或启动桌面端 |
| **G** | 打开设置面板（从 0.0.8 起） |
| **Q** | 退出交互界面，保留正在运行的桌面端 |

建议终端至少为 42 列、16 行。脚本请使用 `micglance status --json`。交互模式需要终端，不接受管道或 `--json`。

## 在任意目录运行 micglance

从 0.0.6 起，只需设置一次，即可在任意目录直接运行命令。

- **Windows** · 在解压目录运行 `.\Install.ps1`，安装脚本会将程序目录加入当前用户的 PATH。使用 `-NoPath` 跳过，或用 `-RemoveFromPath` 仅移除路径并保留应用。已打开的终端需完全退出后再打开。
- **macOS** · 将应用移到“应用程序”，运行一次 `/Applications/MicGlance.app/Contents/MacOS/micglance install-cli`。这会在 zsh 启动文件中追加带有 `# MicGlance PATH` 标记的一行。重新打开终端即可使用，删除该行即可撤销。其他 shell 用户可以自行将应用内的 `Contents/MacOS` 目录加入 PATH。
- **Linux** · 将两个可执行文件所在的目录加入 shell 的 PATH。例如，若已解压到 `~/.local/opt/micglance`，可将 `export PATH="$HOME/.local/opt/micglance:$PATH"` 加到 `~/.bashrc`，再打开新的 Bash 终端。

无需管理员权限。用 `micglance --version` 确认版本，再试试 `micglance status` 或 `micglance --help`。

## 使用命令行

用 `micglance config set language zh-CN` 切换到简体中文，用 `micglance config get language` 查看当前选择。可选值为 `system`（跟随系统）、`en`（英文）、`ja`（日语）、`zh-CN`（简体中文）和 `zh-TW`（繁体中文）。切换界面语言不会改变命令或 JSON 字段名。回退到 0.0.4 前，请先选回 **跟随系统**，以便旧版读取配置。

**便携使用**　如果没有配置 PATH，请将下方示例中的 `micglance` 替换为 Windows 解压目录中的 `.\micglance.exe`、Linux 解压目录中的 `./micglance` 或 macOS 上的 `/Applications/MicGlance.app/Contents/MacOS/micglance`。

### Windows、macOS 和 Linux 常用命令

| 命令 | 用途 |
| --- | --- |
| `micglance` 或 `micglance status` | 查看当前麦克风的静音状态。 |
| `micglance interactive` | 打开终端交互界面。 |
| `micglance devices`、`micglance displays` | 列出麦克风或显示器及其 ID。 |
| `micglance probe --json` | 查看 macOS 输入设备支持的控制功能。 |
| `micglance mute`、`micglance unmute`、`micglance toggle` | 静音、取消静音或切换静音。即使桌面端已退出，也会改变系统输入设备的状态。 |
| `micglance start`、`micglance panel` | 在后台启动桌面端，或打开设置面板。 |
| `micglance preview`、`micglance effects --json` | 预览效果，或查看保存的设置和当前可见的提示。 |
| `micglance quit`、`micglance --help` | 退出桌面端，或查看全部命令。 |

要同时启用两种快捷键，可运行以下命令。Linux 还需[获得桌面授权](#linux)。

```powershell
micglance config set enabled on
micglance config set hold-key Ctrl+T
micglance config set hold-enabled on
```

只想按住说话时，运行 `micglance config set enabled off`。将 `off` 改为 `on` 可重新启用切换键。

要让边框常驻，并在切换静音时短暂显示右上角标，可用以下命令启动桌面端并完成设置。

```powershell
micglance start
micglance config set indicator badge
micglance config set duration-ms 1500
micglance config set persistent off
micglance config set border on
micglance config set games off
micglance preview
micglance effects
```

- **保存了设置，屏幕却没有变化？** 运行 `micglance effects`，检查正在运行的桌面端版本、已保存的设置和当前可见的提示。屏幕效果、全局快捷键和提示音都需要桌面端运行。预览会临时忽略游戏限制。
- 运行 `micglance panel` 打开设置，`micglance quit` 退出桌面端，`micglance --help` 查看全部命令。
- 编写脚本时，非交互命令可添加 `--json`。退出码 `0` 表示成功，`1` 表示操作失败，`2` 表示参数有误。错误信息写入标准错误流。

## 安装、更新与卸载

### macOS

更新前，从菜单栏退出 MicGlance，再用新版 `MicGlance.app` 替换旧版。卸载时，先退出程序，再将 App 移到废纸篓。如已启用命令行，请从 zsh 启动文件中删去带有 `# MicGlance PATH` 标记的一行。偏好设置保存在 `~/Library/Application Support/MicGlance/preferences.json`，只有需要重置设置时才删除该文件。

### Windows

**便携使用**　解压后即可运行。如果希望通过命令行启动桌面程序，请将两个可执行文件放在同一目录中。

**可选安装**　在解压目录中打开 PowerShell，运行 `.\Install.ps1`。脚本会将程序复制到 `%LOCALAPPDATA%\Programs\MicGlance\bin`，并创建一个 Raycast 也能识别的开始菜单快捷方式。默认将安装目录加入用户 PATH，不设置开机启动。升级后请重新运行安装脚本。

**更新**　退出托盘程序，解压新版本后重新运行安装脚本，或替换便携版文件。为兼容早期版本，偏好设置仍保存在 `%LOCALAPPDATA%\MicGlance5\preferences.json` 中。

**卸载**　如已安装，先在解压目录运行 `.\Install.ps1 -RemoveFromPath`。退出托盘程序，删除便携目录或安装目录中的两个 MicGlance 可执行文件。如果安装过快捷方式，也请从开始菜单中删除。只有需要重置设置时才删除偏好设置文件。

### Linux

先运行 `./micglance quit` 退出桌面端，再替换两个可执行文件。如果更改安装目录，请同步更新启动器、PATH 和 niri 快捷键路径。卸载时退出程序，删除解压文件，撤销已配置的启动器、PATH 和 niri 设置。偏好设置会保留在 `${XDG_CONFIG_HOME:-$HOME/.config}/micglance/preferences.json`。

## 校验下载文件

### macOS

将 ZIP 和对应的 `.sha256` 文件下载到同一目录，在该目录中打开“终端”并运行以下命令。显示 `OK` 表示校验值一致。

```sh
shasum -a 256 -c MicGlance-0.0.9-macos-arm64.zip.sha256
```

### Windows

将 ZIP 和校验文件下载到同一目录，在该目录中打开 PowerShell 并运行以下命令。返回 `True` 表示校验值一致。

```powershell
$zip = 'MicGlance-0.0.9-win-x64.zip'
$expected = ((Get-Content "$zip.sha256" -Raw) -split '\s+')[0]
(Get-FileHash $zip -Algorithm SHA256).Hash -eq $expected
```

### Linux

将 ZIP 和对应的 `.sha256` 文件放在同一目录，在该目录中打开终端并运行以下命令。显示 `OK` 表示校验值一致。

```sh
sha256sum -c MicGlance-0.0.9-linux-x64.zip.sha256
```

## 反馈与建议

提交前请先搜索[已有问题](https://github.com/winoooops/micglance/issues)。反馈故障时，请附上 操作系统版本、处理器架构、MicGlance 版本和复现步骤。Linux 用户请补充发行版、桌面环境、会话类型（X11 或 Wayland）和音频服务。提出功能需求时，请说明使用场景以及希望解决的问题。公开日志或截图前，请移除设备 ID 和个人目录路径。
