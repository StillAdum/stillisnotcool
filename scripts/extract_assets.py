#!/usr/bin/env python3
"""One-time migration: pull the base64-embedded background image and avatar
out of an older index.html and store them as real files under assets/.

Searches recent commits that touched index.html (newest first) and uses the
first version that still contains the embedded base64 images, so it works no
matter how many commits were made since the refactor.

Safe to run any time: it skips work when the files already exist."""
import base64
import os
import re
import subprocess

TARGETS = [
    ("background", r'const imgm\s*=\s*"(data:image/([a-z0-9.+-]+);base64,)([^"]+)"'),
    ("avatar",     r'avatar:\s*"(data:image/([a-z0-9.+-]+);base64,)([^"]+)"'),
]
EXT = {"jpeg": "jpg"}


def git(*args):
    return subprocess.check_output(["git"] + list(args))


def main():
    os.makedirs("assets", exist_ok=True)

    pending = []
    for name, rx in TARGETS:
        existing = [f for f in os.listdir("assets") if f.startswith(name + ".")]
        if not existing:
            pending.append((name, rx))
    if not pending:
        print("assets already present; nothing to extract")
        return

    try:
        hashes = git("log", "--format=%H", "-n", "15", "--", "index.html").decode().split()
    except subprocess.CalledProcessError:
        hashes = []

    old = None
    for h in hashes:
        try:
            content = git("show", h + ":index.html").decode("utf-8", "replace")
        except subprocess.CalledProcessError:
            continue
        if all(re.search(rx, content) for name, rx in pending):
            old = content
            print("found embedded assets in commit", h[:12])
            break
    if old is None:
        print("no historical index.html contains the embedded assets; giving up")
        return

    for name, rx in pending:
        m = re.search(rx, old)
        if not m:
            print("note: %s not found in historical index.html" % name)
            continue
        subtype = m.group(2).lower()
        ext = EXT.get(subtype, subtype)
        out = os.path.join("assets", name + "." + ext)
        with open(out, "wb") as f:
            f.write(base64.b64decode(m.group(3)))
        print("wrote", out)


main()
