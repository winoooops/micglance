# MicGlance

[![Test published downloads](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml/badge.svg?branch=main)](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml)

English · [简体中文](README.zh-CN.md)

Toggle mute or hold a shortcut to talk. See your mic state in a banner, a corner badge or a screen border on the monitor you choose. Use the desktop panel, terminal dashboard or command line on Windows, macOS and Linux.

| Platform | Download | Verify | Release notes |
| --- | --- | --- | --- |
| macOS · Apple Silicon (arm64) | **[v0.0.9 ZIP](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-macos-arm64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-macos-arm64.zip.sha256) | [v0.0.9](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |
| Windows · x64 | **[v0.0.9 ZIP](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-win-x64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-win-x64.zip.sha256) | [v0.0.9](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |
| Linux · x64 | **[v0.0.9 ZIP](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-linux-x64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-linux-x64.zip.sha256) | [v0.0.9](https://github.com/winoooops/micglance/releases/tag/v0.0.9) |

[Set up on macOS](#macos) · [Set up on Windows](#windows) · [Set up on Linux](#linux) · [Verify a download](#verify-the-download)

Under **Assets**, choose the ZIP ending in `-macos-arm64.zip`, `-win-x64.zip` or `-linux-x64.zip` (from 0.0.8). GitHub’s **Source code** archives contain the public repository files, including documentation and release scripts.

> [!NOTE]
> Use this public repository’s [Issues](https://github.com/winoooops/micglance/issues) only to [report bugs](https://github.com/winoooops/micglance/issues/new?title=%5BBug%5D%20) or [request features](https://github.com/winoooops/micglance/issues/new?title=%5BFeature%5D%20). Development takes place in a private repository. We don’t accept code contributions or pull requests here.

<p align="center">
  <a href="https://github.com/winoooops/micglance/releases/download/v0.0.9/MicGlance-0.0.9-demo-en-zh.mp4">
    <img src="screenshots/demo.png" width="520" alt="A green LIVE badge and border over an illustrated flight game"><br>
    <strong>Download the 55-second demo</strong>
  </a><br>
  1080p MP4 · English audio · English and Simplified Chinese subtitles
</p>

## Choose your language

MicGlance follows your system language on startup. Open the **globe menu** at the top right to choose **English**, **日本語**, **简体中文** or **繁體中文**. The panel, tray or menu bar, badges and banners update immediately. Choose **System** to follow your computer again. Unsupported languages fall back to English.

| Timed banner | Language menu, badge and game border |
| --- | --- |
| <img src="screenshots/settings.jpg" alt="English settings with a 1.5-second banner and the border off" width="360"> | <img src="screenshots/languages.jpg" alt="Open language menu with System and four languages, a three-second badge and a border for games or fullscreen" width="360"> |

These Windows examples use a custom **F10** shortcut. The Windows and macOS default is **F9**.

## Choose how to talk

**Toggle mute** and **Hold to talk** have separate shortcuts and switches. Upgrading keeps your toggle key. On Windows and macOS, new profiles enable **F9** for toggle and leave **Ctrl+T** off so it stays available for browser tabs. On Linux, [set up desktop shortcuts](#linux) first. Both start off.

- **Use both** — Enable both switches. Press the toggle key to switch mute or hold the talk shortcut to speak. Ending a hold always mutes the mic, even if it was already live. On Windows and macOS, releasing either key ends the hold. On Linux, release the main key (**T** in **Ctrl+T**) and verify mute.
- **Speak only while holding** — Turn on **Hold to talk**, then turn off **Toggle mute**. MicGlance disables manual and CLI unmute in this mode.

Click either key button and press a new combination to record it and enable that row. Use different shortcuts for the two actions. With hold enabled, MicGlance starts muted. Keep the desktop app running.

Other apps can also change the system mic state. Check mute again after a crash or a device reconnect.

## MicGlance in action

These simulations show the green **Live badge** in the top-right corner and the red **Mic muted banner** at the top center. The border follows the mic state and can be used on its own.

![Green Live badge and border for an unmuted input](screenshots/badge-live.png)

![Red Mic muted banner and border for a muted input](screenshots/banner-muted.png)

<details>
<summary>Compare badges and banners for all three mic states</summary>

![Simulated mic states rendered on macOS, with badges on the left and banners on the right](screenshots/macos-indicators.png)

[Compare the Windows badges and banners](screenshots/indicators.png)

The banner shows a waveform when live and six dots when muted. These are fixed status symbols. They do not measure your voice level.

</details>

## What the tests cover

[View the published download tests](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml). The jobs check each ZIP against its SHA-256 file and GitHub’s asset digest, verify archive contents, CPU architectures and links in both guides, and run the packaged CLI on its native OS with temporary profiles. From 0.0.8, the Linux job also opens the panel on a virtual display, checks the reported badge and border state, and verifies shutdown. The summary includes the version and hash.

The [test script](.github/check_downloads.py) checks language preferences, independent shortcuts, duplicate binding rejection, badge and border settings, timer limits, profile isolation and error handling. It leaves the microphone alone. A passing run cannot establish live audio behavior, in-game overlay support or anti-cheat approval.

## Get started

### macOS

This preview is for **Apple Silicon** Macs. The app has an ad hoc signature and has not been notarized by Apple. If macOS blocks the first launch, review [Apple’s guidance on opening apps safely](https://support.apple.com/en-us/102445).

1. Extract the **macOS ZIP**, move `MicGlance.app` to **Applications**, and open it.
2. Follow the system default or select a microphone. Click **Preview** to try the banner without changing mute.
3. Close settings with **Esc** and switch to another app. Press **F9** to toggle mute. If your keyboard uses F9 for media controls, try **Fn+F9**. To change the binding, click the key beside **Toggle mute** and press a new combination.
4. Click the menu bar icon to reopen settings, toggle mute, preview effects, or quit. Turn **Sound feedback** on for distinct mute and unmute sounds.

**Microphone compatibility** depends on the device. MicGlance needs a readable Core Audio mute control to display status and a writable one to toggle it. Some microphones lack this control. Choose another input or mute inside your calling app. MicGlance never turns the input volume down to simulate mute.

### Windows

The Windows x64 preview is unsigned. The panel requires Microsoft Edge WebView2. The CLI works independently.

1. Download the **Windows x64 ZIP** above and extract it.
2. Quit any older MicGlance tray instance, then open `micglance-desktop.exe`. Select your microphone or follow the Windows default.
3. Click **Preview** to check the indicator without changing mute. On a fresh profile, the banner appears at the top center for 1.5 seconds.
4. Press **F9** or click the tray icon to toggle mute. Click the key next to **Toggle mute** to record another key or chord. A keyboard, macro pad, or foot pedal that sends keystrokes can trigger it.

Close the panel with **Esc** to keep MicGlance running in the tray. Right-click the tray icon to reopen settings or quit.

### Linux

The **Linux x64 ZIP** targets Ubuntu 24.04 on x86-64. Use GNU coreutils and the tools for your existing sound server. Native PipeWire needs `pw-dump` and `wpctl` (`pipewire-bin` and `wireplumber`). PulseAudio and PipeWire’s Pulse service use `pactl` (`pulseaudio-utils`). The panel also needs GTK 3 and WebKitGTK 4.1 (`libgtk-3-0t64` and `libwebkit2gtk-4.1-0`).

Extract the ZIP to a permanent folder and keep both executables together. Open a terminal there in your desktop session. Run as your own user, without `sudo`.

```sh
chmod +x micglance micglance-desktop
./micglance devices
./micglance status
./micglance panel
```

Use **Preview** to check the indicator without changing mute. For terminal controls without the panel, run `./micglance interactive`. Check which input you selected before unmuting it. Other apps using that input can hear you.

- **Tray and effects** — The tray needs `libayatana-appindicator3-1` and a StatusNotifier watcher. Without a tray, closing the panel quits the app. Effects need X11 or a Wayland compositor supporting layer shell with `libgtk-layer-shell0`.
- **Optional shortcuts** — Follow the bundled `README.md` to install `app.micglance.MicGlance.desktop` with the absolute path to `micglance-desktop`. Enable the chosen shortcut in the panel and approve your desktop’s GlobalShortcuts portal request. Check `desktop.shortcuts` and `desktop.triggers` in `./micglance effects --json` for availability and the keys actually assigned. If hold is your only shortcut and permission fails, switch hold off to restore manual unmute.
- **Hold to talk on niri 26.12** — With the portal alone, releasing **Ctrl** first in **Ctrl+T** keeps the mic live until you release **T**. Use a single key or follow the bundled guide to install `niri-hold-ctrl.kdl` for Ctrl release. Test both release orders before a call.

### Read the indicators

| Indicator | Microphone state |
| --- | --- |
| 🟢 Live | The selected input is unmuted. |
| 🔴 Muted | The selected input is muted. |
| 🟠 Offline / Disconnected | MicGlance cannot read the selected input. Check the connection or choose another device. |

**Live** reports the selected system input state. A game or calling app may still use its own mute switch, push-to-talk key, input device, or voice threshold.

## Choose what appears on screen

In **Display effects**, pick a monitor first. The picker is disabled when only one display is active. If the selected display disconnects, MicGlance uses the primary display until it returns.

| What you want | Settings |
| --- | --- |
| Brief notification | Choose **Banner** for top center or **Badge** for top right. Leave **Keep visible** off and set a duration from 0.1 to 60 seconds. |
| Persistent status on another monitor | Select that monitor, choose **Badge** or **Banner**, and enable **Keep visible**. |
| Border only | Set **Status indicator** to **Off** and enable **Screen border**. |
| Border and timed badge | Enable **Screen border**, choose **Badge**, and leave **Keep visible** off. The border stays when the badge expires. |

**Only in games or fullscreen** controls the border. On macOS it checks the foreground app’s game category or whether a window fills the display. On Windows it checks for Apex Legends or a fullscreen foreground window. Turn it off for a border on the desktop. Exclusive fullscreen can cover desktop overlays. Try borderless windowed mode if the overlay disappears.

Linux has no automatic game detection. If the border appears only during previews, run `micglance config set games off`. Keep the desktop app running to list displays and see effects.

## Interactive terminal

With MicGlance 0.0.7 or later, complete the one-time setup below and run this command in a terminal.

```sh
micglance interactive
```

Check live microphone status, the selected input and both shortcuts without opening the settings panel. Choose a device, monitor, badge or banner, duration, border, sound and language. Hold-only mode still blocks manual unmute.

| Key | Action |
| --- | --- |
| **Space** | Toggle mute on the selected system microphone |
| **↑ ↓** / **← →** | Move between settings and choose a value |
| **Enter** / **Esc** | Save or cancel the pending edit |
| **P** / **S** | Preview effects or start the desktop app |
| **G** | Open the settings panel (from 0.0.8) |
| **Q** | Leave the dashboard without stopping the desktop app |

Use a terminal at least 42 columns by 16 rows. For scripts, keep using `micglance status --json`. Interactive mode rejects pipes and `--json`.

## Run micglance from any folder

Starting with 0.0.6, set up the command once per account.

- **Windows** · Run `.\Install.ps1` in the extracted folder. The installer adds the installed bin folder to your user PATH. Use `-NoPath` to skip this step or `-RemoveFromPath` to remove the entry without deleting the app. Restart already-open terminals.
- **macOS** · Move the app to Applications, then run `/Applications/MicGlance.app/Contents/MacOS/micglance install-cli` once. This appends a line marked `# MicGlance PATH` to your zsh startup file. Open a new terminal. Remove the marked line to undo. For other shells, add the app’s `Contents/MacOS` directory to PATH in the shell’s startup file.
- **Linux** · Add the folder containing both executables to your shell’s PATH. For example, if you extracted to `~/.local/opt/micglance`, add `export PATH="$HOME/.local/opt/micglance:$PATH"` to `~/.bashrc` and open a new Bash terminal.

Check with `micglance --version`, then try `micglance status` or `micglance --help`. Setting up PATH does not require administrator access.

**Portable use** · Without PATH setup, replace `micglance` with `.\micglance.exe` in the extracted Windows directory, `./micglance` in the Linux directory or `/Applications/MicGlance.app/Contents/MacOS/micglance` on macOS.

## Change the language from the CLI

Use `micglance config set language ja` to select Japanese and `micglance config get language` to check your choice. Accepted values are `system`, `en`, `ja`, `zh-CN` and `zh-TW`. The commands and JSON keys stay the same in every language. Switch to **System** before downgrading to 0.0.4 so the older app can read your preferences.

## CLI reference for Windows, macOS and Linux

| Command | What it does |
| --- | --- |
| `micglance` or `micglance status` | Read the selected microphone’s mute state. |
| `micglance interactive` | Open the terminal dashboard. |
| `micglance devices` · `micglance displays` | List microphone or display IDs. |
| `micglance probe --json` | Inspect input controls on macOS. |
| `micglance mute` · `micglance unmute` · `micglance toggle` | Change the system input, even when the desktop app is closed. |
| `micglance start` · `micglance panel` | Start the background app or open settings. |
| `micglance preview` · `micglance effects --json` | Preview the indicator or inspect saved and visible effects. |
| `micglance quit` · `micglance --help` | Stop the desktop app or list commands. |

To enable both shortcuts, run these commands. Linux also requires [desktop approval](#linux).

```sh
micglance config set enabled on
micglance config set hold-key Ctrl+T
micglance config set hold-enabled on
```

For hold-only mode, run `micglance config set enabled off`. Use `on` to restore the toggle key.

For a timed badge with an always-visible border, start the desktop app and apply these settings.

```sh
micglance start
micglance config set indicator badge
micglance config set duration-ms 1500
micglance config set persistent off
micglance config set border on
micglance config set games off
micglance preview
micglance effects
```

- **Settings saved but nothing appears?** Run `micglance effects` to check which desktop instance is running, the saved settings, and the currently visible indicators. The desktop app provides overlays, hotkeys and sound. Preview temporarily bypasses the game filter.
- Use `micglance panel` to open settings, `micglance quit` to stop the desktop app, and `micglance --help` for the full command list.
- For automation, add `--json` to non-interactive commands. Exit codes are `0` for success, `1` for an operation failure, and `2` for invalid arguments. Errors go to standard error.

## Install, update, or remove

### On macOS

Quit MicGlance from the menu bar before replacing the app in Applications. To remove it, quit and move the app to the Trash. If you enabled the global command, delete the line marked `# MicGlance PATH` from your zsh startup file. Preferences stay in `~/Library/Application Support/MicGlance/preferences.json` unless you delete that file to reset them.

### On Windows

**Portable use** requires no installation. Keep the two executables together if you want to start the desktop app from the CLI.

**Optional installation** — Run `.\Install.ps1` from the extracted folder in PowerShell. It copies the programs to `%LOCALAPPDATA%\Programs\MicGlance\bin` and creates a single Start menu shortcut that Raycast can discover. It adds the bin folder to your user PATH by default and leaves login startup unchanged. Run the installer again after upgrading.

**Update** — Quit the tray, extract the new ZIP, and run the installer again or replace the portable files. Preferences stay in `%LOCALAPPDATA%\MicGlance5\preferences.json` for compatibility with earlier builds.

**Remove** — If installed, run `.\Install.ps1 -RemoveFromPath` in the extracted folder first. Quit the tray, delete the two MicGlance executables from the portable or installed folder, and remove the MicGlance Start menu shortcut if installed. Delete the preferences file only if you want to reset your settings.

### On Linux

Run `./micglance quit` before replacing both executables. Update your launcher, PATH and any niri bindings if the path changes. To uninstall, quit the app, remove the extracted files and undo any launcher, PATH and niri setup. Preferences remain at `${XDG_CONFIG_HOME:-$HOME/.config}/micglance/preferences.json`.

## Verify the download

Download the ZIP and its checksum to the same folder. Run the matching command in that folder before extracting the ZIP.

**macOS** · In Terminal, look for `OK`.

```sh
shasum -a 256 -c MicGlance-0.0.9-macos-arm64.zip.sha256
```

**Windows** · In PowerShell, a match returns `True`.

```powershell
$zip = 'MicGlance-0.0.9-win-x64.zip'
$expected = ((Get-Content "$zip.sha256" -Raw) -split '\s+')[0]
(Get-FileHash $zip -Algorithm SHA256).Hash -eq $expected
```

**Linux** · In a terminal, look for `OK`.

```sh
sha256sum -c MicGlance-0.0.9-linux-x64.zip.sha256
```

## Feedback

Search [existing issues](https://github.com/winoooops/micglance/issues) before opening a new one. For a bug, include your operating system, processor type, MicGlance version, and steps to reproduce. On Linux, include the distribution, desktop, X11 or Wayland session and sound server. For a feature request, describe what you want to do and how the change would help. Remove device IDs and personal paths from logs or screenshots before posting.
