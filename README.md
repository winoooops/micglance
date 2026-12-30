# MicGlance

[![Test published downloads](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml/badge.svg?branch=main)](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml)

English · [简体中文](README.zh-CN.md)

Press **F9** to toggle mute, or enable **Hold to talk** to speak while you hold a shortcut. See your mic state in a banner, a corner badge or a screen border. MicGlance stays in the macOS menu bar or Windows system tray when you close settings.

| Platform | Download | Verify | Release notes |
| --- | --- | --- | --- |
| macOS · Apple Silicon (arm64) | **[v0.0.6 ZIP](https://github.com/winoooops/micglance/releases/download/v0.0.6/MicGlance-0.0.6-macos-arm64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.6/MicGlance-0.0.6-macos-arm64.zip.sha256) | [v0.0.6](https://github.com/winoooops/micglance/releases/tag/v0.0.6) |
| Windows · x64 | **[v0.0.6 ZIP](https://github.com/winoooops/micglance/releases/download/v0.0.6/MicGlance-0.0.6-win-x64.zip)** | [SHA-256](https://github.com/winoooops/micglance/releases/download/v0.0.6/MicGlance-0.0.6-win-x64.zip.sha256) | [v0.0.6](https://github.com/winoooops/micglance/releases/tag/v0.0.6) |

[Set up on macOS](#macos) · [Set up on Windows](#windows) · [Verify a download](#verify-the-download)

Under **Assets**, choose the ZIP ending in `-macos-arm64.zip` or `-win-x64.zip`. GitHub’s **Source code** archives contain the public repository files, including documentation and release scripts.

> [!NOTE]
> Use this public repository’s [Issues](https://github.com/winoooops/micglance/issues) only to [report bugs](https://github.com/winoooops/micglance/issues/new?title=%5BBug%5D%20) or [request features](https://github.com/winoooops/micglance/issues/new?title=%5BFeature%5D%20). Development takes place in a private repository. We don’t accept code contributions or pull requests here.

## Choose your language

MicGlance follows your system language on startup. Open the **globe menu** at the top right to choose **English**, **日本語**, **简体中文** or **繁體中文**. The panel, tray or menu bar, badges and banners update immediately. Choose **System** to follow your computer again. Unsupported languages fall back to English.

| Timed banner | Language menu, badge and game border |
| --- | --- |
| <img src="screenshots/settings.jpg" alt="English settings with a 1.5-second banner and the border off" width="360"> | <img src="screenshots/languages.jpg" alt="Open language menu with System and four languages, a three-second badge and a border for games or fullscreen" width="360"> |

These Windows examples use a custom **F10** shortcut. The default is **F9**.

## Choose how to talk

**Toggle mute** and **Hold to talk** each have a shortcut and a switch. Upgrading keeps your toggle key. New profiles use **F9**. Hold to talk starts off so **Ctrl+T** stays available for browser tabs.

- **Use both** — Turn on **Hold to talk** and leave **Toggle mute** on. Hold **Ctrl+T** to speak. Releasing either key mutes the mic, even if it was already live.
- **Speak only while holding** — Turn on **Hold to talk**, then turn off **Toggle mute**. MicGlance disables manual and CLI unmute in this mode.

Click either key button and press a new combination to record it and enable that row. Use different shortcuts for the two actions. With hold enabled, MicGlance starts muted. Keep the tray or menu bar app running.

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

[View the Windows and macOS test runs](https://github.com/winoooops/micglance/actions/workflows/check-downloads.yml). Each job downloads the latest public ZIPs, checks both SHA-256 files against the archives and GitHub’s asset digests, and verifies the contents, CPU architectures and links in both guides. It runs the packaged CLI on its native OS with temporary profiles. The run summary includes the version and hash.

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
| **Q** | Leave the dashboard without stopping the desktop app |

Use a terminal at least 42 columns by 16 rows. For scripts, keep using `micglance status --json`. Interactive mode rejects pipes and `--json`.

## Run micglance from any folder

Starting with 0.0.6, set up the command once per account.

- **Windows** · Run `.\Install.ps1` in the extracted folder. The installer adds the installed bin folder to your user PATH. Use `-NoPath` to skip this step or `-RemoveFromPath` to remove the entry without deleting the app. Restart already-open terminals.
- **macOS** · Move the app to Applications, then run `/Applications/MicGlance.app/Contents/MacOS/micglance install-cli` once. This appends a line marked `# MicGlance PATH` to your zsh startup file. Open a new terminal. Remove the marked line to undo. For other shells, add the app’s `Contents/MacOS` directory to PATH in the shell’s startup file.

Check with `micglance --version`, then try `micglance status` or `micglance --help`. Neither platform requires administrator access.

**Portable use** · Without PATH setup, replace `micglance` with `.\micglance.exe` in the extracted Windows directory or `/Applications/MicGlance.app/Contents/MacOS/micglance` on macOS.

## Change the language from the CLI

Use `micglance config set language ja` to select Japanese and `micglance config get language` to check your choice. Accepted values are `system`, `en`, `ja`, `zh-CN` and `zh-TW`. The commands and JSON keys stay the same in every language. Switch to **System** before downgrading to 0.0.4 so the older app can read your preferences.

## CLI reference for Windows and macOS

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

To enable hold to talk alongside the existing toggle key, run these commands.

```sh
micglance config set hold-key Ctrl+T
micglance config set hold-enabled on
```

For hold-only mode, run `micglance config set enabled off`. Use `on` to restore the toggle key.

For a timed badge with an always-visible border, start the background app without opening the panel.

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

- **Settings saved but nothing appears?** Run `micglance effects` to check which desktop instance is running, the saved settings, and the currently visible indicators. The tray provides overlays, hotkeys, and sound. Preview temporarily bypasses the game filter.
- Use `micglance panel` to open settings, `micglance quit` to stop the tray, and `micglance --help` for the full command list.
- For automation, add `--json` to non-interactive commands. Exit codes are `0` for success, `1` for an operation failure, and `2` for invalid arguments. Errors go to standard error.

## Install, update, or remove

### On macOS

Quit MicGlance from the menu bar before replacing the app in Applications. To remove it, quit and move the app to the Trash. If you enabled the global command, delete the line marked `# MicGlance PATH` from your zsh startup file. Preferences stay in `~/Library/Application Support/MicGlance/preferences.json` unless you delete that file to reset them.

### On Windows

**Portable use** requires no installation. Keep the two executables together if you want to start the desktop app from the CLI.

**Optional installation** — Run `.\Install.ps1` from the extracted folder in PowerShell. It copies the programs to `%LOCALAPPDATA%\Programs\MicGlance\bin` and creates a single Start menu shortcut that Raycast can discover. It adds the bin folder to your user PATH by default and leaves login startup unchanged. Run the installer again after upgrading.

**Update** — Quit the tray, extract the new ZIP, and run the installer again or replace the portable files. Preferences stay in `%LOCALAPPDATA%\MicGlance5\preferences.json` for compatibility with earlier builds.

**Remove** — If installed, run `.\Install.ps1 -RemoveFromPath` in the extracted folder first. Quit the tray, delete the two MicGlance executables from the portable or installed folder, and remove the MicGlance Start menu shortcut if installed. Delete the preferences file only if you want to reset your settings.

## Verify the download

Download the ZIP and its checksum to the same folder. Run the matching command in that folder before extracting the ZIP.

**macOS** · In Terminal, look for `OK`.

```sh
shasum -a 256 -c MicGlance-0.0.6-macos-arm64.zip.sha256
```

**Windows** · In PowerShell, a match returns `True`.

```powershell
$zip = 'MicGlance-0.0.6-win-x64.zip'
$expected = ((Get-Content "$zip.sha256" -Raw) -split '\s+')[0]
(Get-FileHash $zip -Algorithm SHA256).Hash -eq $expected
```

## Feedback

Search [existing issues](https://github.com/winoooops/micglance/issues) before opening a new one. For a bug, include your operating system, processor type, MicGlance version, and steps to reproduce. For a feature request, describe what you want to do and how the change would help. Remove device IDs and personal paths from logs or screenshots before posting.
