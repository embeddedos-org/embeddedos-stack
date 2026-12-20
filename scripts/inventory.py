#!/usr/bin/env python3
"""Org inventory snapshot via REST (GraphQL is unavailable in this session).
Writes raw per-repo JSON + summary.json. Facts are measured here, not asserted.
Signed: av_grogu"""
import json, subprocess, sys, pathlib, datetime
ORG = "embeddedos-org"
REPOS = ["eos","eBoot","ebuild","eIPC","eSec","eNet","eAI","eNI","eosllm","EoSim","EoStudio","eDB","eApps",
         "eOffice","eBrowser","eFlow","eVera","eFirmware","eos-health","eos-aero","eCAD-Hardware-Products",
         "embeddedos-stack","www.embeddedos.org","embeddedos-org"]
# Raw dumps go under inventory/<UTC date>/ next to the state files. That
# directory is git-ignored: it is re-derivable and is not state.
OUT = (pathlib.Path(__file__).resolve().parent.parent / "inventory"
       / datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"))
OUT.mkdir(parents=True, exist_ok=True)  # a fresh clone has no inventory/ directory
calls = 0
def api(path, paginate=False):
    global calls
    calls += 1
    cmd = ["gh", "api", "-H", "Accept: application/vnd.github+json"]
    if paginate: cmd += ["--paginate", "--slurp"]
    cmd.append(path)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return {"_error": (p.stderr or p.stdout).strip()[:300]}
    try:
        d = json.loads(p.stdout)
    except Exception as e:
        return {"_error": "json: %s" % e}
    if paginate and isinstance(d, list):
        flat = []
        for page in d:
            if isinstance(page, list): flat.extend(page)
            else: flat.append(page)
        return flat
    return d
BAD = {"failure","timed_out","cancelled","action_required","startup_failure"}
def rollup(check_runs, status):
    concl = [(c.get("name"), c.get("status"), c.get("conclusion")) for c in check_runs]
    states = [(s.get("context"), s.get("state")) for s in (status.get("statuses") or [])]
    if not concl and not states: return "none", []
    red = [n for n,s,c in concl if c in BAD] + [n for n,s in states if s in ("failure","error")]
    pend = [n for n,s,c in concl if s != "completed"] + [n for n,s in states if s == "pending"]
    if red: return "red", red
    if pend: return "pending", pend
    return "green", []
summary = {"taken_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "repos": {}}
for r in (sys.argv[1:] or REPOS):
    base = f"repos/{ORG}/{r}"
    meta = api(base)
    if "_error" in meta:
        summary["repos"][r] = {"error": meta["_error"]}; print(r, "ERROR", meta["_error"][:120]); continue
    br = meta["default_branch"]
    head = api(f"{base}/commits/{br}")
    sha = head.get("sha", "")
    # Page through the check runs: a head with more than 100 of them (eBoot)
    # read green on 2026-12-20 while a failed run sat on page 2.
    cr = {"check_runs": []}
    for page in range(1, 11):
        part = api(f"{base}/commits/{sha}/check-runs?per_page=100&page={page}")
        if "_error" in part:
            cr = part if page == 1 else cr
            break
        runs = part.get("check_runs") or []
        cr["check_runs"].extend(runs)
        if len(runs) < 100:
            break
    st = api(f"{base}/commits/{sha}/status")
    runs = api(f"{base}/actions/runs?branch={br}&per_page=30")
    pulls = api(f"{base}/pulls?state=open&per_page=100", paginate=True)
    issues = api(f"{base}/issues?state=open&per_page=100", paginate=True)
    branches = api(f"{base}/branches?per_page=100", paginate=True)
    raw = {"meta": meta, "head": head, "check_runs": cr, "status": st, "runs": runs, "pulls": pulls, "issues": issues, "branches": branches}
    (OUT / f"{r}.json").write_text(json.dumps(raw))
    crs = cr.get("check_runs", []) if isinstance(cr, dict) else []
    state, culprits = rollup(crs, st if isinstance(st, dict) else {})
    # latest run per workflow on default branch
    latest = {}
    for w in (runs.get("workflow_runs", []) if isinstance(runs, dict) else []):
        k = w["name"]
        if k not in latest: latest[k] = {"conclusion": w.get("conclusion"), "status": w.get("status"), "event": w.get("event"), "created_at": w.get("created_at"), "sha": w.get("head_sha","")[:10], "url": w.get("html_url")}
    pl = pulls if isinstance(pulls, list) else []
    il = [i for i in (issues if isinstance(issues, list) else []) if "pull_request" not in i]
    bl = [b["name"] for b in (branches if isinstance(branches, list) else [])]
    summary["repos"][r] = {
        "default_branch": br, "head": sha, "head_date": (head.get("commit") or {}).get("committer", {}).get("date"),
        "head_msg": ((head.get("commit") or {}).get("message") or "").split("\n")[0][:100],
        "private": meta.get("private"), "archived": meta.get("archived"), "pushed_at": meta.get("pushed_at"),
        "ci_head": state, "ci_culprits": culprits[:8], "n_checks": len(crs),
        "workflows_latest": latest,
        "open_prs": [{"n": p["number"], "title": p["title"][:90], "author": p["user"]["login"], "head": p["head"]["ref"], "head_sha": p["head"]["sha"][:10], "created": p["created_at"][:10], "updated": p["updated_at"][:10], "draft": p.get("draft"),
                      "sig": ("av_mando" if "av_mando" in (p.get("body") or "") else "") + ("av_grogu" if "av_grogu" in (p.get("body") or "") else "")} for p in pl],
        "open_issues": [{"n": i["number"], "title": i["title"][:90], "author": i["user"]["login"], "created": i["created_at"][:10], "updated": i["updated_at"][:10], "comments": i.get("comments"),
                         "sig": ("av_mando" if "av_mando" in (i.get("body") or "") else "") + ("av_grogu" if "av_grogu" in (i.get("body") or "") else "")} for i in il],
        "branches": bl, "loop_branches": [b for b in bl if b.startswith("loop/")],
    }
    s = summary["repos"][r]
    print(f"{r:24s} {br:7s} {sha[:10]} ci={state:8s} checks={len(crs):3d} PRs={len(pl):2d} issues={len(il):3d} branches={len(bl):3d} loop={len(s['loop_branches'])}")
summary["api_calls"] = calls
(OUT / "summary.json").write_text(json.dumps(summary, indent=1))
print("api calls:", calls)
