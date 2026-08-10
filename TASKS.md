<!-- generated: eos-ai-scaffold -->
# Tasks

Working ledger for `eos-stack-manifest`. The planner writes entries; each owning role
updates its own row. Roles are in [AGENTS.md](./AGENTS.md), the workflow in
[ORCHESTRATION.md](./ORCHESTRATION.md), the gate in [VERIFY.md](./VERIFY.md).

Status is one of: `todo`, `in-progress`, `blocked`, `review`, `done`.

## Active

| ID | Task | Owner | Mode | Status | Depends on |
|----|------|-------|------|--------|------------|
| T-006 | Emit a D02 move statistic, or drop the D02 claim from `GerberParser` docstring | backend | build | todo | none |
| T-007 | Wire `tests/eai-edge/smoke_test.py` into a collected suite | testing | build | todo | none |

## Completed

| ID | Task | Owner | Verified by | Evidence |
|----|------|-------|-------------|----------|
| T-001 | Document the `efab/` package, which the README omitted entirely | docs | reviewer | `git@github.com:embeddedos-org/eFab.git` is a **redirect** to `eos-stack-manifest.git` — one GitHub repo, renamed. Confirmed: `git ls-remote` on both URLs returns the same HEAD. The README described only the manifest tooling and never mentioned the BOM/DRC/Gerber toolkit or the eai-edge profile that ship in the same tree. |
| T-002 | Add `pyproject.toml` — `ci.yml` build job ran `python -m build` with no backend present | architect | reviewer | `uv build` → exit 0, produced `efab-1.0.0-py3-none-any.whl` + sdist. Previously no pyproject.toml/setup.py/setup.cfg existed. |
| T-003 | Fix `ci.yml` install step referencing a non-existent `requirements.txt` | backend | reviewer | `ls requirements.txt` → missing; `ci.yml:33` ran `pip install -r requirements.txt` unguarded, failing all 9 matrix legs. Replaced with `pip install -e ".[dev]"`. |
| T-004 | Clear 11 ruff violations | backend | reviewer | `ruff check . --select=E,F,W --ignore=E501` → 11 errors before, `All checks passed!` exit 0 after. |
| T-005 | Clear 1 mypy error | backend | reviewer | `mypy . --ignore-missing-imports --no-strict-optional` → 1 error before, `Success: no issues found in 26 source files` exit 0 after. |
| T-008 | Point `ci.yml` at the branch this repo actually uses | backend | reviewer | `git rev-parse --abbrev-ref HEAD` → `master`, but `ci.yml` triggered on `[main, develop]`, so it had never run on a push. `ecad-simulation.yml` and `unified-build.yml` already used `[master, develop]`. This is why T-002 and T-003 went undetected. |
| T-009 | Fix connector/capacitor misclassification in `_categorize_component` | backend | reviewer | `Component("J1","USB-C","Connector_USB:USB_C_Receptacle")` priced at 0.02 (capacitor) instead of 0.30 (connector): the lowercased footprint contains `_c_` and the capacitor rule ran first. Explicit library names now match before terse codes. Regression test added. |
| T-010 | Meet the `fail_under = 100` coverage gate | testing | reviewer | Coverage was 97.35% (bom.py 83/85, gerber.py 136/138, branches 205→201 and 217→216 uncovered). Six tests added; now `TOTAL 309 stmts, 0 miss, 72 branch, 0 partial, 100.00%`, 96 passed, exit 0. |

---

## Task template

```markdown
### T-000 — <short title>

Owner: <role>
Mode: <see MODES.md>
Status: todo
Depends on: <task ids, or none>

Goal
: <one sentence: what is true afterwards that is not true now>

Acceptance criteria
: - <observable, checkable statement>
  - <observable, checkable statement>

Files in scope
: <paths the owner is expected to touch>

Out of scope
: <what this task deliberately does not change>

Risks
: <what could break, and what would reveal it>

Verification
: | Check | Command | Result |
  |-------|---------|--------|
  | <name> | `<command>` | `NOT RUN` |
```

## Verification commands for this repository

These commands were derived from the manifests at the repository root. Confirm one works before relying on it; a listed script may still be a stub.

| Check | Command | Default state |
|-------|---------|---------------|
| Unit tests | `npm run test` | `NOT RUN` |

## Rules

- One task per unit of work that can be verified on its own.
- Acceptance criteria are written before work starts and are not edited to match
  what was built. If they were wrong, say so and rewrite them explicitly.
- A task reaches `done` only when the definition of done in
  [ORCHESTRATION.md](./ORCHESTRATION.md) is met and the verification commands
  were actually run.
- `blocked` requires a note naming what it is blocked on and who can unblock it.
