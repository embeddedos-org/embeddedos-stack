#!/usr/bin/env python3
"""Refuse to commit state that is unsigned or looks like it holds a secret.

Checks every file git would commit from the state directory (tracked, plus
untracked and not ignored):
  - it carries the signature: a line with "Signed: av_grogu", or in JSON a
    "signed" / "_signed" value naming av_grogu; in a .jsonl file EVERY line
    must carry it, because each line is its own record;
  - it holds nothing shaped like a token, a private key or a signed URL.

Exit 0 when clean, 1 with the list of problems otherwise. Reads only.

Signed: av_grogu"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIGNED = re.compile(r'Signed: av_grogu|"_?signed"\s*:\s*"[^"]*av_grogu')
SECRETS = [
    ("GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("API key", re.compile(r"\b(sk-ant-[A-Za-z0-9_-]{8,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("signed URL", re.compile(r"[?&](sig|X-Amz-Signature|token)=[A-Za-z0-9%/+_-]{16,}")),
]


def files():
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return sorted(name for name in out.split("\0") if name)


def problems(name, text):
    found = []
    if name.endswith(".jsonl"):
        for number, line in enumerate(text.splitlines(), 1):
            if line.strip() and not SIGNED.search(line):
                found.append("%s:%d: line is not signed av_grogu" % (name, number))
    elif not SIGNED.search(text):
        found.append("%s: not signed av_grogu" % name)
    for label, pattern in SECRETS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            found.append("%s:%d: looks like a %s" % (name, line, label))
    return found


def main():
    found = []
    names = files()
    for name in names:
        path = ROOT / name
        if not path.is_file():
            continue          # deleted in the work tree; git add -A records that
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            found.append("%s: not text - state files are text" % name)
            continue
        found.extend(problems(name, text))
    for line in found:
        print("state_guard:", line, file=sys.stderr)
    if found:
        print("state_guard: %d problem(s); nothing was committed" % len(found),
              file=sys.stderr)
        return 1
    print("state_guard: %d files, all signed, nothing secret-shaped" % len(names))
    return 0


if __name__ == "__main__":
    sys.exit(main())
