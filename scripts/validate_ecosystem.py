#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project
"""Validate ecosystem.json — the EmbeddedOS stack manifest.

Not to be confused with `scripts/validate-extension-manifest.py`, which validates a
Chrome MV3 browser-extension manifest that happens to share the filename. That
script fails on this file by design; the two describe different things and
nothing was checking this one.

The manifest is the org's list of what exists. When it drifts, every consumer
drifts with it: `scripts/sync.sh` tries to clone repos that were deleted or
renamed, `build-all.sh` skips repos nobody added, and the release docs describe
a stack that is not the one shipping.

Two classes of check:

  offline  self-consistency — schema, unique names, totalRepos matching the
           number of entries, repo paths agreeing with the declared org.
  online   reachability — each entry resolves to a repo that exists, and every
           repo in the org appears in the manifest. Needs `gh` and network, so
           it is opt-in and reported as SKIPPED rather than passing silently.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

#: Fields every project entry must carry for the consumers in scripts/ to work.
REQUIRED_PROJECT_FIELDS = ("name", "repo", "path", "type", "tier")
REQUIRED_TOP_FIELDS = ("version", "org", "totalRepos", "projects")


def load(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def check_offline(m: dict) -> List[str]:
    """Everything checkable without touching the network."""
    problems: List[str] = []

    for field in REQUIRED_TOP_FIELDS:
        if field not in m:
            problems.append(f"manifest is missing the top-level field {field!r}")
    if problems:
        return problems

    projects = m["projects"]
    if not isinstance(projects, list) or not projects:
        return ["'projects' must be a non-empty list"]

    org = m["org"]

    seen: Set[str] = set()
    for i, p in enumerate(projects):
        where = p.get("name", f"projects[{i}]")
        if not isinstance(p, dict):
            problems.append(f"{where}: entry is not an object")
            continue
        for field in REQUIRED_PROJECT_FIELDS:
            if not p.get(field) and p.get(field) != 0:
                problems.append(f"{where}: missing required field {field!r}")
        name = p.get("name")
        if name in seen:
            problems.append(f"{name}: appears more than once")
        seen.add(name)

        repo = p.get("repo", "")
        if repo and "/" in repo:
            repo_org, repo_name = repo.split("/", 1)
            if repo_org != org:
                problems.append(
                    f"{where}: repo {repo!r} is not under the declared org {org!r}"
                )
            if name and repo_name != name:
                problems.append(
                    f"{where}: repo {repo!r} does not match name {name!r}"
                )
        elif repo:
            problems.append(f"{where}: repo {repo!r} is not 'org/name'")

    # totalRepos is quoted in the README and the release docs; a stale value is
    # a number people trust.
    if m["totalRepos"] != len(projects):
        problems.append(
            f"totalRepos is {m['totalRepos']} but there are {len(projects)} "
            f"project entries"
        )

    return problems


def org_repos(org: str) -> Optional[Set[str]]:
    """Every repo in the org, or None when it cannot be listed."""
    try:
        proc = subprocess.run(
            ["gh", "repo", "list", org, "--limit", "200", "--json", "name",
             "-q", ".[].name"],
            capture_output=True, text=True, timeout=120,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    return {line.strip() for line in proc.stdout.split() if line.strip()}


def check_online(m: dict) -> Tuple[List[str], bool]:
    """Reachability. Returns (problems, ran)."""
    actual = org_repos(m["org"])
    if actual is None:
        return [], False

    declared = {p.get("name") for p in m["projects"] if p.get("name")}
    problems = []
    for name in sorted(declared - actual):
        problems.append(
            f"{name}: in the manifest but not in the {m['org']} org — "
            f"sync.sh will fail to clone it"
        )
    for name in sorted(actual - declared):
        problems.append(
            f"{name}: in the org but not in the manifest — build-all.sh and "
            f"the release docs will not cover it"
        )
    return problems, True


def main(argv: List[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("-")]
    path = Path(args[0] if args else "ecosystem.json")
    check_network = "--offline" not in argv

    try:
        m = load(path)
    except FileNotFoundError:
        print(f"ERROR: {path} not found")
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: {path} is not valid JSON: {exc}")
        return 2

    problems = check_offline(m)
    for p in problems:
        print(f"  FAIL  {p}")

    if check_network:
        online, ran = check_online(m)
        if not ran:
            # Reporting a pass for a check that never ran is how a manifest
            # drifts for months while CI stays green.
            print("  SKIP  org reachability — `gh` unavailable or not "
                  "authenticated")
        else:
            for p in online:
                print(f"  FAIL  {p}")
            problems += online
    else:
        print("  SKIP  org reachability — --offline")

    if problems:
        print(f"\n{len(problems)} problem(s) in {path}")
        return 1
    print(f"{path}: {len(m['projects'])} projects, consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
