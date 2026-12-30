"""Black-box checks for the actual GitHub downloads. No microphone access required."""
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import zipfile

from release import GUIDES, MAC, WIN, check, verify, version


def exercise(cli, tag, root, passed):
    def run(*args, code=0, profile="test"):
        proc = subprocess.run([cli, "--json", *args], capture_output=True, timeout=10,
                              env={**os.environ, "MICGLANCE_HOME": str(root / profile)})
        check(proc.returncode == code, f"Unexpected exit for {args}: {proc.returncode}")
        check(not (proc.stdout if code else proc.stderr), f"Wrong output stream for {args}")
        result = json.loads(proc.stderr if code else proc.stdout)
        if code:
            check(result.get("error"), "Expected a JSON error")
        return result

    out = subprocess.check_output([cli, "--version"], timeout=10, text=True)
    check(out.strip() == f"micglance {tag[1:]}", "CLI version mismatch")
    passed("Packaged CLI version")
    if version(tag) >= (0, 0, 7):
        run("interactive", code=1)
        result = subprocess.run([cli, "interactive"], stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=10, env={**os.environ, "MICGLANCE_HOME": str(root / "test")})
        check(result.returncode == 1 and not result.stdout and b"terminal" in result.stderr,
              "Interactive command should reject redirected I/O")
        passed("Interactive mode rejects redirected I/O and JSON without starting a session")
    defaults = run("config")
    check(defaults["key"] == "F9" and defaults["indicator"] == "banner"
          and defaults["duration_ms"] == 1500 and not defaults["border"], "Unexpected defaults")
    passed("Fresh profile and JSON defaults")
    for key, value, expected in [
        ("indicator", "badge", "badge"), ("border", "on", True),
        ("games", "on", True), ("persistent", "on", True),
        ("duration-ms", "100", 100), ("duration-ms", "60000", 60000),
        ("key", "Ctrl+T", "Ctrl+T"), ("enabled", "off", False),
        ("indicator", "off", "off"), ("audio", "off", False)
    ]:
        run("config", "set", key, value)
        check(run("config", "get", key) == expected, f"Lost {key} after process exit")
    passed("Shortcut, sound, independent border and indicator, timing limits and persistence")
    effects = run("effects")
    check(effects["saved"]["border"] and effects["saved"]["indicator"] == "off"
          and effects["visible"] is None and not effects["tray_running"], "Unexpected effects")
    passed("Saved effects distinguished from a running overlay")
    if "hold_key" in defaults:
        check(not defaults["hold_enabled"], "Hold shortcut should start disabled")
        run("config", "set", "key", "F9")
        run("config", "set", "enabled", "on")
        run("config", "set", "hold-key", "Ctrl+T")
        run("config", "set", "hold-enabled", "on")
        run("config", "set", "hold-key", "F9", code=1)
        run("config", "set", "key", "Control+T", code=1)
        both = run("config")
        check(both["key"] == "F9" and both["hold_key"] == "Ctrl+T"
              and both["enabled"] and both["hold_enabled"], "Shortcut conflict changed preferences")
        run("config", "set", "enabled", "off")
        check(run("config", "get", "hold-enabled") is True, "Toggle switch disabled hold")
        passed("Independent toggle and hold bindings, switches and conflict rejection")
    if "language" in defaults:
        check(defaults["language"] == "system", "New profiles should follow the system language")
        original = run("config")
        for language in ("en", "ja", "zh-CN", "zh-TW", "system"):
            run("config", "set", "language", language)
            run("config", "set", "language", "invalid", code=1)
            check(run("config") == {**original, "language": language},
                  "Language change did not persist or affected other preferences")
        passed("English, Japanese, Simplified and Traditional Chinese, system default and invalid locale rejection")
    saved = run("config")
    for key, value in [("duration-ms", "99"), ("duration-ms", "60001"),
                       ("key", "Ctrl"), ("indicator", "unknown"), ("border", "maybe")]:
        run("config", "set", key, value, code=1)
        check(saved == run("config"), f"Rejected edit changed {key}")
    run("invalid-command", code=2)
    passed("Invalid commands, exit codes, JSON error stream and atomic preference edits")
    check(run("config", profile="clean") == defaults, "Profiles leaked")
    passed("Separate profiles remain isolated")


def main(metadata, folder):
    tag = metadata["tagName"]
    version(tag)
    target = {("win32", "amd64"): WIN, ("darwin", "arm64"): MAC}[
        sys.platform, platform.machine().lower()]
    rows = [f"## MicGlance {tag} · {target}", "", "| Check | Result |", "| --- | --- |"]

    def passed(label):
        print(f"PASS {label}", flush=True)
        rows.append(f"| {label} | Pass |")

    try:
        hashes = verify(tag, folder)
        upstream = {a["name"]: a["digest"] for a in metadata["assets"]}
        for name, digest in hashes.items():
            check(upstream.get(name) == "sha256:" + digest, f"GitHub digest mismatch for {name}")
            for guide in GUIDES:
                check(f"/releases/download/{tag}/{name}" in Path(guide).read_text(encoding="utf8"),
                      f"Wrong link in {guide}")
        passed("Both archives, file lists, architectures, checksums, GitHub digests and guide links")
        name = f"MicGlance-{tag[1:]}-{target}.zip"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = folder / name
            if target == MAC:
                subprocess.run(["ditto", "-x", "-k", archive, root], check=True)
                app = root / "MicGlance.app"
                subprocess.run(["codesign", "--verify", "--strict", "--deep", app], check=True)
                passed("macOS bundle signature integrity")
                cli = app / "Contents/MacOS/micglance"
            else:
                with zipfile.ZipFile(archive) as z:
                    cli = Path(z.extract("micglance.exe", root))
            exercise(cli, tag, root, passed)
        rows.extend(["", f"**{name}** SHA-256 `{hashes[name]}`",
                     "", "No live microphone, shortcut delivery, game or anti-cheat tests."])
    except Exception:
        rows.append("| Verification stopped. See the failed step log. | Fail |")
        raise
    finally:
        if "GITHUB_STEP_SUMMARY" in os.environ:
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as report:
                print("\n".join(rows), file=report)


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
