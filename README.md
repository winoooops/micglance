# MicGlance

English · [简体中文](README.zh-CN.md)

Check your microphone at a glance while you play, stream, or join a call. Press a hotkey to toggle Windows microphone mute. Show the result on your main screen or a second monitor.

**[Download MicGlance v0.0.2 for Windows x64](https://github.com/winoooops/micglance/releases/download/v0.0.2/MicGlance-0.0.2-win-x64.zip)** · [SHA-256 checksum](https://github.com/winoooops/micglance/releases/download/v0.0.2/MicGlance-0.0.2-win-x64.zip.sha256) · [Release notes](https://github.com/winoooops/micglance/releases/tag/v0.0.2)

This is an unsigned prototype. The settings panel uses Microsoft Edge WebView2. The command line works on its own.

> [!NOTE]
> Use this public repository’s [Issues](https://github.com/winoooops/micglance/issues) only to [report bugs](https://github.com/winoooops/micglance/issues/new?title=%5BBug%5D%20) or [request features](https://github.com/winoooops/micglance/issues/new?title=%5BFeature%5D%20). Development takes place in a private repository. We don’t accept code contributions or pull requests here.

## MicGlance in action

<table>
  <tr>
    <td width="38%"><img src="screenshots/settings.jpg" alt="MicGlance settings with the microphone muted, F13 assigned and the badge set to 1.5 seconds" width="100%"></td>
    <td width="62%">
      <img src="screenshots/badge-live.png" alt="Green Live badge at the top right and a green border for an unmuted mic" width="100%"><br>
      <img src="screenshots/banner-muted.png" alt="Red Muted banner at the top center and a red border for a muted mic" width="100%">
    </td>
  </tr>
</table>

The **settings panel** is on the left. The demos on the right show the **Live badge** in the top-right corner and the **Mic muted banner** at the top center. The border follows the mic state and works independently of either indicator. The demos use simulated microphone states.

<details>
<summary>Compare the badge and banner for all three mic states</summary>

![Badges on the left and banners on the right for live, muted, and disconnected microphones](screenshots/indicators.png)

The banner shows a waveform when live and six dots when muted. These are fixed status symbols. They do not measure your voice level.

</details>

## Get started

1. Download the **Windows x64 ZIP** above and extract it. GitHub’s automatic source archives contain only the contents of this documentation repository.
2. Quit any older MicGlance tray instance, then open `micglance-desktop.exe`. Select your microphone or follow the Windows default.
3. Click **Preview** to check the indicator without changing mute. On a fresh profile, the banner appears at the top center for 1.5 seconds.
4. Press **F9** or click the tray icon to toggle mute. Click the key next to **Global shortcut** to record another key or chord. A keyboard, macro pad, or foot pedal that sends keystrokes can trigger it.

Close the panel with **Esc** to keep MicGlance running in the tray. Right-click the tray icon to reopen settings or quit.

| Indicator | Windows microphone state |
| --- | --- |
| 🟢 Live | The selected input is unmuted. |
| 🔴 Muted | The selected input is muted. |
| 🟠 Offline / Disconnected | MicGlance cannot read the selected input. Check the connection or choose another device. |

**Live** reports the Windows input state. A game or calling app may still use its own mute switch, push-to-talk key, input device, or voice threshold.

## Choose what appears on screen

In **Display effects**, pick a monitor first. The picker is disabled when only one display is active. If the selected display disconnects, MicGlance uses the primary display until it returns.

| What you want | Settings |
| --- | --- |
| Brief notification | Choose **Banner** for top center or **Badge** for top right. Leave **Keep visible** off and set a duration from 0.1 to 60 seconds. |
| Persistent status on another monitor | Select that monitor, choose **Badge** or **Banner**, and enable **Keep visible**. |
| Border only | Set **Status indicator** to **Off** and enable **Screen border**. |
| Border and timed badge | Enable **Screen border**, choose **Badge**, and leave **Keep visible** off. The border stays when the badge expires. |

**Only in games or fullscreen** limits the border to Apex Legends or a fullscreen foreground window. Turn it off for a border on the desktop. Exclusive fullscreen can cover desktop overlays. Try borderless windowed mode if the overlay disappears.

## Control it from PowerShell

Open PowerShell in the extracted folder. These commands work with the desktop app closed.

```powershell
.\micglance.exe status
.\micglance.exe mute
.\micglance.exe unmute
.\micglance.exe toggle
.\micglance.exe devices
.\micglance.exe displays
.\micglance.exe status --json
```

For a timed badge with an always-visible border, run the tray without opening the panel.

```powershell
.\micglance.exe start
.\micglance.exe config set indicator badge
.\micglance.exe config set duration-ms 1500
.\micglance.exe config set persistent off
.\micglance.exe config set border on
.\micglance.exe config set games off
.\micglance.exe preview
.\micglance.exe effects
```

- **Settings saved but nothing appears?** Run `.\micglance.exe effects` to check which tray is running, the saved settings, and the currently visible indicators. The tray provides overlays, hotkeys, and sound. Preview temporarily bypasses the game filter.
- Use `.\micglance.exe panel` to open settings, `.\micglance.exe quit` to stop the tray, and `.\micglance.exe --help` for the full command list.
- For automation, add `--json`. Exit codes are `0` for success, `1` for an operation failure, and `2` for invalid arguments. Errors go to standard error.

## Install, update, or remove

**Portable use** requires no installation. Keep the two executables together if you want to start the desktop app from the CLI.

**Optional installation** — Run `.\Install.ps1` from the extracted folder in PowerShell. It copies the programs to `%LOCALAPPDATA%\Programs\MicGlance\bin` and creates a single Start menu shortcut that Raycast can discover. It leaves PATH and login startup unchanged.

**Update** — Quit the tray, extract the new ZIP, and run the installer again or replace the portable files. Preferences stay in `%LOCALAPPDATA%\MicGlance5\preferences.json` for compatibility with earlier builds.

**Remove** — Quit the tray, delete the two MicGlance executables from the portable or installed folder, and remove the MicGlance Start menu shortcut if installed. Delete the preferences file only if you want to reset your settings.

## Verify the download

Download the ZIP and its checksum to the same folder. Run this in PowerShell there. A matching download returns `True`.

```powershell
$zip = 'MicGlance-0.0.2-win-x64.zip'
$expected = ((Get-Content "$zip.sha256" -Raw) -split '\s+')[0]
(Get-FileHash $zip -Algorithm SHA256).Hash -eq $expected
```

## Feedback

Search [existing issues](https://github.com/winoooops/micglance/issues) before opening a new one. For a bug, include your Windows version, MicGlance version, and steps to reproduce. For a feature request, describe what you want to do and how the change would help. Remove device IDs and personal paths from logs or screenshots before posting.
