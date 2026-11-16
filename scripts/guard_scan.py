#!/usr/bin/env python3
"""List include guards that are used by more than one header in a tree.
Usage: guard_scan.py <repo-root>   (read-only; prints collisions)
Signed: av_grogu"""
import re, sys, pathlib, collections
root = pathlib.Path(sys.argv[1])
SKIP = ("/build", "/.git/", "/third_party/", "/vendor/", "/node_modules/", "/extern/")
guards = collections.defaultdict(list)
n = 0
for p in sorted(root.rglob("*.h")):
    s = str(p)
    if any(k in s for k in SKIP): continue
    try: lines = p.read_text(errors="replace").splitlines()
    except Exception: continue
    n += 1
    g = None
    for i, ln in enumerate(lines[:80]):
        m = re.match(r"\s*#\s*ifndef\s+([A-Za-z_][A-Za-z0-9_]*)\s*$", ln)
        if m:
            # must be followed (next non-blank) by #define of the same name
            for nxt in lines[i+1:i+4]:
                if not nxt.strip(): continue
                m2 = re.match(r"\s*#\s*define\s+([A-Za-z_][A-Za-z0-9_]*)\s*$", nxt)
                if m2 and m2.group(1) == m.group(1): g = m.group(1)
                break
            if g: break
    if g: guards[g].append(str(p.relative_to(root)))
dups = {g: fs for g, fs in guards.items() if len(fs) > 1}
print(f"headers scanned: {n}; guarded: {sum(len(v) for v in guards.values())}; colliding guards: {len(dups)}")
for g, fs in sorted(dups.items()):
    print(f"  {g}:")
    for f in fs: print(f"      {f}")
