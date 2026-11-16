#!/usr/bin/env python3
"""Append one checkpoint line, then commit and push the state branch.

Usage: ckpt.py <unit> <status> <detail> [headroom]

Update STATE.json and continuation.md BEFORE calling this: the push that
follows carries whatever is in the state directory at that moment.

The run label comes from GROGU_RUN ("2026-11-16 main", "2026-11-16 domain").
Without it the label is "<today in Pacific time> main". The checkpoint file is
named after the date in that label, so a run that crosses midnight keeps one
file. GROGU_NO_PUSH=1 writes the line and skips the push.

Signed: av_grogu"""
import datetime
import json
import os
import pathlib
import subprocess
import sys
import zoneinfo

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main(argv):
    if len(argv) < 4:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    unit, status, detail = argv[1], argv[2], argv[3]
    headroom = argv[4] if len(argv) > 4 else "plenty"
    now = datetime.datetime.now(datetime.timezone.utc)
    pacific = now.astimezone(zoneinfo.ZoneInfo("America/Los_Angeles"))
    run = os.environ.get("GROGU_RUN") or "%s main" % pacific.strftime("%Y-%m-%d")
    rec = {"ts": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "run": run, "unit": unit,
           "status": status, "detail": detail, "headroom": headroom,
           "signed": "av_grogu"}
    path = ROOT / "checkpoints" / ("%s.jsonl" % run.split()[0])
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as out:
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("ckpt:", rec["ts"], unit, status)
    if os.environ.get("GROGU_NO_PUSH") == "1":
        return 0
    message = "state: %s - %s (%s)" % (unit, status, run)
    return subprocess.call([str(ROOT / "scripts" / "push_state.sh"), message])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
