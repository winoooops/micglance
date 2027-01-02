| Platform · 平台 | Download · 下载 | SHA-256 · 校验 |
| --- | --- | --- |
| macOS · Apple Silicon | **[MicGlance-{version}-macos-arm64.zip](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-macos-arm64.zip)** | [Checksum](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-macos-arm64.zip.sha256) |
| Windows · x64 | **[MicGlance-{version}-win-x64.zip](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-win-x64.zip)** | [Checksum](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-win-x64.zip.sha256) |
| Linux · x64 | **[MicGlance-{version}-linux-x64.zip](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-linux-x64.zip)** | [Checksum](https://github.com/winoooops/micglance/releases/download/{tag}/MicGlance-{version}-linux-x64.zip.sha256) |

[English guide](https://github.com/winoooops/micglance/blob/main/README.md) · [简体中文指南](https://github.com/winoooops/micglance/blob/main/README.zh-CN.md)

## Interactive terminal

Run `micglance interactive` to see live microphone status. **Space** toggles mute. Use the arrow keys to select a setting and value, **Enter** to save or **Esc** to cancel. Press **P** to preview effects, **G** to open settings or **Q** to leave. Use `micglance status --json` for scripts.

## Run `micglance` from any folder

On Windows, run `.\Install.ps1` in the extracted folder to update your user PATH. On macOS, move the app to Applications and run `/Applications/MicGlance.app/Contents/MacOS/micglance install-cli` to add it to your zsh startup file. On Linux, keep both programs together and add their folder to your shell’s PATH. Open a new terminal and try `micglance status` or `micglance --help`.

## Getting started

Use the globe menu in the upper-right corner to switch between **English**, **日本語**, **简体中文** and **繁體中文**, or leave **System** selected to follow your computer. The change applies immediately to settings, the tray or menu bar, badges and banners.

- **macOS** · Extract the ZIP and move `MicGlance.app` to Applications. This Apple Silicon build has an ad hoc signature and has not been notarized. If macOS blocks it, see [Apple’s safety guidance](https://support.apple.com/en-us/102445).
- **Windows** · Quit any older copy, extract the ZIP, and open `micglance-desktop.exe`. For an installed copy, run `./Install.ps1` in PowerShell. This build is unsigned. The panel requires WebView2.
- **Linux** · The x64 ZIP targets Ubuntu 24.04. Extract both programs together, run `chmod +x micglance micglance-desktop` and launch `./micglance panel` as your desktop user. Use `./micglance interactive` for terminal controls. Use `wpctl` and `pw-dump` for native PipeWire or `pactl` for PulseAudio and PipeWire’s Pulse service. The panel requires GTK 3 and WebKitGTK 4.1. Effects need X11 or Wayland with layer shell. Without a tray, closing the panel quits.
- **Microphone** · Select your input and click **Preview** to try the banner or badge. On Windows and macOS, press **F9** to toggle mute. On a Mac, try **Fn+F9** if your keyboard uses media keys. Some inputs lack a writable mute control.

**Linux shortcuts start off.** Follow the bundled `README.md` to install the desktop launcher, then enable shortcuts and approve the desktop portal request. On niri 26.12 with the portal alone, releasing **Ctrl** first in **Ctrl+T** leaves the mic live until **T** is released. Use one key or configure the optional `niri-hold-ctrl.kdl` helper and test both release orders.

![MicGlance badges and banners for live, muted and offline microphones](https://raw.githubusercontent.com/winoooops/micglance/{tag}/screenshots/macos-indicators.png)

## 终端交互模式

运行 `micglance interactive` 查看麦克风实时状态。**空格** 切换静音，方向键选择设置和新值，**Enter** 保存，**Esc** 取消。按 **P** 预览效果，按 **G** 打开设置，按 **Q** 退出。脚本可继续使用 `micglance status --json`。

## 在任意目录运行 `micglance`

Windows 用户在解压目录运行 `.\Install.ps1` 即可更新用户 PATH。macOS 用户将应用移到“应用程序”后，运行 `/Applications/MicGlance.app/Contents/MacOS/micglance install-cli` 写入 zsh 启动文件。Linux 用户请将两个程序放在一起，并将所在目录加入 shell 的 PATH。打开新终端，运行 `micglance status` 查看状态，或用 `micglance --help` 查看帮助。

## 快速上手

点击右上角地球图标旁的菜单，即可在 **简体中文**、**繁體中文**、**日本語** 和 **English** 之间切换，也可保留默认的 **跟随系统**。设置面板、托盘或菜单栏、角标和横幅会立即切换语言。

- **macOS** · 解压后将 `MicGlance.app` 拖到“应用程序”文件夹。此 Apple 芯片版本使用临时签名，尚未经过 Apple 公证。如果系统阻止打开，请参阅 [Apple 的安全说明](https://support.apple.com/zh-cn/102445)。
- **Windows** · 先退出旧版，解压后打开 `micglance-desktop.exe`。如需安装，请在 PowerShell 中运行 `./Install.ps1`。此版本尚未签名，设置面板需要 WebView2。
- **Linux** · x64 版以 Ubuntu 24.04 为目标环境。将两个程序解压到同一目录，运行 `chmod +x micglance micglance-desktop`，再以当前桌面用户运行 `./micglance panel` 打开面板，或运行 `./micglance interactive` 使用终端交互模式。原生 PipeWire 需要 `wpctl` 和 `pw-dump`，PulseAudio 和 PipeWire 的 Pulse 兼容服务使用 `pactl`。面板需要 GTK 3 和 WebKitGTK 4.1。屏幕提示需要 X11 或支持 layer shell 的 Wayland 环境。没有托盘时，关闭面板会退出桌面端。
- **麦克风** · 选择输入设备，点击 **预览** 查看横幅或角标。Windows 和 macOS 用户按 **F9** 切换静音。Mac 用户还可以尝试 **Fn+F9**。部分设备不支持系统静音控制。

**Linux 版的两个快捷键默认关闭。** 请按包内 `README.zh-CN.md` 的说明安装桌面启动器，再启用快捷键并确认桌面门户的授权请求。在 niri 26.12 上只使用门户时，按住 **Ctrl+T** 后若先松开 **Ctrl**，麦克风会保持开麦，直到松开 **T**。可改用单键，或按指南配置 `niri-hold-ctrl.kdl` 并测试两种松键顺序。

## SHA-256

```text
{macos-arm64}  MicGlance-{version}-macos-arm64.zip
{win-x64}  MicGlance-{version}-win-x64.zip
{linux-x64}  MicGlance-{version}-linux-x64.zip
```
