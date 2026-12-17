#!/usr/bin/env python3
"""Sync the KernelSU Samsung release tag shown in README.md.

Fetches the latest release of GsmXteaM77/KernelSU and rewrites the
samsung-vX.Y tag + release link in README.md when they are stale.
Exits 0 whether or not a change was made; prints what happened.
"""
import json
import pathlib
import re
import sys
import urllib.request

REPO = "GsmXteaM77/KernelSU"
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
TAG_RE = re.compile(r"samsung-v\d+\.\d+")


def latest_tag() -> str:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/releases/latest",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "root-devices-sync"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        tag = json.load(resp)["tag_name"]
    if not TAG_RE.fullmatch(tag):
        raise SystemExit(f"Unexpected latest tag format: {tag!r}")
    return tag


def main() -> int:
    tag = latest_tag()
    text = README.read_text(encoding="utf-8")
    current = TAG_RE.findall(text)
    if not current:
        raise SystemExit("No samsung-vX.Y tag found in README.md")
    if set(current) == {tag}:
        print(f"README already at {tag}")
        return 0
    README.write_text(TAG_RE.sub(tag, text), encoding="utf-8")
    print(f"README updated {sorted(set(current))} -> {tag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
