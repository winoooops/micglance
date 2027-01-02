"""Validate desktop packages, publish a release and refresh the download links."""
import hashlib
import json
from pathlib import Path
import plistlib
import re
import stat
import struct
import subprocess
import sys
import tempfile
import zipfile

REPO = "winoooops/micglance"
URL = f"https://github.com/{REPO}"
MAC = "macos-arm64"
WIN = "win-x64"
LINUX = "linux-x64"
GUIDES = ["README.md", "README.zh-CN.md"]
TAG = re.compile(r"v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")


def version(tag):
    match = TAG.fullmatch(tag)
    if not match:
        raise ValueError(f"Invalid release tag {tag}")
    return tuple(map(int, match.groups()))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def platforms(tag):
    return (MAC, WIN, LINUX) if version(tag) >= (0, 0, 8) else (MAC, WIN)


def verify(tag, folder):
    result = {}
    for platform in platforms(tag):
        name = f"MicGlance-{tag[1:]}-{platform}.zip"
        path = folder / name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        checksum = folder / (name + ".sha256")
        check(checksum.read_text("ascii").split() == [digest, name], f"Bad checksum for {name}")
        result[name] = digest
        result[checksum.name] = hashlib.sha256(checksum.read_bytes()).hexdigest()
        with zipfile.ZipFile(path) as z:
            base = "MicGlance.app/Contents/"
            if platform == MAC:
                binaries = [base + "MacOS/" + n for n in ("micglance", "micglance-desktop")]
                expected = binaries + [base + p for p in (
                    "Resources/MicGlance.icns", "Info.plist", "_CodeSignature/CodeResources")]
            elif platform == LINUX:
                binaries = ["micglance", "micglance-desktop"]
                expected = binaries + ["README.md", "README.zh-CN.md",
                                       "app.micglance.MicGlance.desktop", "niri-hold-ctrl.kdl"]
                for entry in z.infolist():
                    mode = entry.external_attr >> 16
                    check(stat.S_ISREG(mode) and not (mode & 0o7000),
                          f"Invalid Linux file mode for {entry.filename}")
                    if entry.filename in binaries:
                        check(mode & stat.S_IXUSR, f"Missing execute bit for {entry.filename}")
            else:
                binaries = ["micglance.exe", "micglance-desktop.exe"]
                expected = binaries + ["Readme.txt", "Readme.zh-CN.txt", "Install.ps1"]
            files = [i.filename for i in z.infolist() if not i.is_dir()]
            check(sorted(files) == sorted(expected), f"Unexpected contents in {name}")
            check(not z.testzip(), f"Corrupt package {name}")
            if platform == MAC:
                info = plistlib.loads(z.read(base + "Info.plist"))
                check(info["CFBundleShortVersionString"] == tag[1:], "Wrong app version")
            for binary in binaries:
                data = z.read(binary)
                if platform == MAC:
                    check(struct.unpack_from("<II", data) == (0xfeedfacf, 0x0100000c),
                          "Expected arm64 Mach-O")
                    check(z.getinfo(binary).external_attr >> 16 & 0o111, "Missing execute bits")
                elif platform == LINUX:
                    check(len(data) >= 64 and data[:7] == b"\x7fELF\x02\x01\x01"
                          and struct.unpack_from("<H", data, 16)[0] in (2, 3)
                          and struct.unpack_from("<H", data, 18)[0] == 62,
                          f"Expected Linux x86-64 ELF for {binary}")
                else:
                    pe = struct.unpack_from("<I", data, 60)[0]
                    check(data[:2] == b"MZ" and data[pe:pe+6] == b"PE\0\0\x64\x86",
                          "Expected x64 PE")
        print(f"Verified {name}  {digest}")
    return result


def update_links(text, tag):
    # Introduce the Linux links in the same commit that advances both guides.
    marker = "<!-- linux-x64-download -->"
    if marker in text and LINUX not in platforms(tag):
        return text  # Keep the v0.0.7 guide intact while transitioning to Linux.
    if marker in text:
        row = next(line for line in text.splitlines() if line.startswith("| Windows") and "-win-x64.zip" in line)
        text = text.replace(marker, row.replace("Windows", "Linux").replace("-win-x64.zip", "-linux-x64.zip"))
    # Only advance the package table and verification commands. A demo link
    # must stay on the release that actually carries its MP4.
    versions = re.compile(r"(?<=MicGlance-)\d+\.\d+\.\d+|(?<=v)\d+\.\d+\.\d+")
    return "".join(
        versions.sub(tag[1:], line) if ".zip" in line else line
        for line in text.splitlines(keepends=True)
    )


def release_notes(tag, digests):
    template = Path(".github/release-notes.md").read_text(encoding="utf-8")
    if LINUX not in platforms(tag):
        # Repairs of old drafts must not offer a Linux download.
        template = "\n".join(line for line in template.splitlines() if "linux" not in line.lower())
    notes = template.replace("{tag}", tag).replace("{version}", tag[1:])
    for platform in platforms(tag):
        notes = notes.replace("{" + platform + "}", digests[f"MicGlance-{tag[1:]}-{platform}.zip"])
    check(all(f"/releases/download/{tag}/{name}" in notes for name in digests),
          "Release notes missing an asset")
    check(all(sha in notes for name, sha in digests.items() if name.endswith(".zip")),
          "Release notes missing a checksum")
    return notes


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def gh(*args):
    return run("gh", "release", *args, "--repo", REPO)


def publish(tag, folder):
    digests = verify(tag, folder)
    targets = "Windows, macOS and Linux" if LINUX in platforms(tag) else "macOS and Windows"
    entries = json.loads(gh("list", "--limit", "500", "--json", "tagName,isDraft"))
    for entry in entries:
        other = entry["tagName"]
        if not entry["isDraft"] and TAG.fullmatch(other):
            check(version(other) <= version(tag), f"Refusing to roll back from {other}")

    def assets():
        view = json.loads(gh("view", tag, "--json", "assets"))
        return {a["name"]: a["digest"] for a in view["assets"] if a["state"] == "uploaded"}

    existing = next((e for e in entries if e["tagName"] == tag), None)
    current = assets() if existing else {}
    # Re-runs must preserve already published downloads, even for non-reproducible
    # builds. Verify the original files and use their hashes in the release notes.
    for name in digests:
        path = folder / name
        if name in current:
            gh("download", tag, "--pattern", name, "--dir", str(folder), "--clobber")
        elif name.endswith(".sha256"):
            # Use LF for shasum on macOS. On retry the original ZIP may have
            # been published before its checksum, so hash that exact file.
            binary = name[:-7]
            sha = hashlib.sha256((folder / binary).read_bytes()).hexdigest()
            path.write_text(f"{sha}  {binary}\n")
    digests = verify(tag, folder)
    check(all(current[k] == "sha256:" + digests[k] for k in current.keys() & digests.keys()),
          "An existing asset differs from its GitHub digest")

    notes = release_notes(tag, digests)
    for guide in GUIDES:
        path = Path(guide)
        updated = update_links(path.read_text(encoding="utf-8"), tag)
        for name in digests:
            check(f"/releases/download/{tag}/{name}" in updated, f"Missing {name} in {guide}")
        path.write_text(updated, encoding="utf-8")
    if run("git", "status", "--porcelain", "--", *GUIDES):
        run("git", "commit", "-m", f"Update both download guides for {tag}", "--", *GUIDES)
    if not existing:
        if not run("git", "ls-remote", "--tags", "origin", f"refs/tags/{tag}"):
            run("git", "tag", "-a", tag, "-m", f"MicGlance {tag} for {targets}")
            run("git", "push", "origin", f"refs/tags/{tag}")
        gh("create", tag, "--verify-tag", "--draft", "--title", f"MicGlance {tag}", "--notes", f"Preparing {tag}")
    for suffix in (".zip", ".sha256"):
        missing = [str(folder / name) for name in digests if name.endswith(suffix) and name not in current]
        if missing:
            gh("upload", tag, *missing)
    uploaded = assets()
    for name, digest in digests.items():
        check(uploaded.get(name) == "sha256:" + digest, f"Upload verification failed for {name}")
    # Never change notes on an already-complete release during a retry.
    body = json.loads(gh("view", tag, "--json", "body"))["body"] or ""
    if (not existing or existing["isDraft"] or any(name not in body for name in digests)
            or any(sha not in body for name, sha in digests.items() if name.endswith(".zip"))):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.md"
            path.write_text(notes, encoding="utf-8")
            gh("edit", tag, "--draft=false", "--latest", "--title",
               f"MicGlance {tag} · {targets}", "--notes-file", str(path))
    live = json.loads(gh("view", tag, "--json", "isDraft,isPrerelease"))
    check(not live["isDraft"] and not live["isPrerelease"], "Release is not public and stable")
    run("git", "push", "origin", "HEAD:refs/heads/main")
    print(f"{URL}/releases/tag/{tag}")


if __name__ == "__main__":
    command, ref, directory = sys.argv[1:]
    {"verify": verify, "publish": publish}[command](ref, Path(directory))
