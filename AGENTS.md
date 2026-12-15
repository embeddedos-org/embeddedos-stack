# AGENTS.md — embeddedos-stack

`embeddedos-stack` is the EmbeddedOS Unified Build, Test & Release Manifest:
one manifest (`ecosystem.json`), one local build driver
(`scripts/build-all.sh`), and the `efab` Python fabrication toolkit
(BOM costing, IPC-2221B DRC, Gerber validation). It declares version pins
for the canonical product repos (e.g. `manifests/eai-edge.yml`) but ships no
product code of its own. (Provenance: `README.md` intro, "What is this?".)

## Layout

- `ecosystem.json` — the manifest: one entry per org repo with platform,
  stack, tier, branch, and build/test/install commands.
- `manifest-config.json` — fork support (`source_org`).
- `manifests/eai-edge.yml` — the `eai-edge` profile pinning `eNI`, `eIPC`, `eAI`.
- `superproject/eai-edge/CMakeLists.txt` — FetchContent superproject
  assembling the `eai-edge` pins (`EFAB_PIN_ENI/EIPC/EAI`, default `v3.0.0`).
- `scripts/` — `build-all.sh`, `sync.sh`, `release-all.sh`, `discover.mjs`,
  `validate-schema.mjs`, `stats.mjs`, `generate-release-docs.mjs`, plus
  KiCad/Gerber helpers (`kicad-erc-check.py`, `gerber-fab-readiness.py`,
  `run-ecad-simulations.py`, `check-product-canon.py`).
- `efab/` — `bom.py`, `drc.py`, `gerber.py` (standard library only, no
  runtime dependencies).
- `tests/` — `unit/`, `functional/`, `performance/`, `simulation/`,
  `eai-edge/` (structural smoke test of the assembled stack).
- `samples/eos_reference_board.kicad_pcb` — sample board for the toolkit.
- `docs/` — `architecture.md`, `roadmap.md`; versioned wiki sources live in
  `docs/wiki/`.

## Build (from `README.md` "Quick Start" and "Install")

Python 3.10+; Node.js ≥ 18 for the manifest scripts. In the reference
environment Node is not system-wide — put the local toolchain on `PATH`:

```bash
export PATH="$HOME/.local/node/bin:$PATH"
npm install
```

```bash
bash scripts/build-all.sh            # build everything
bash scripts/build-all.sh --tier 1   # one tier
bash scripts/build-all.sh --repo eVera
bash scripts/build-all.sh --dry-run  # validate only, no builds
bash scripts/sync.sh                 # sync all repos to latest master
node scripts/stats.mjs               # manifest statistics
node scripts/discover.mjs            # auto-discover org repos into ecosystem.json
node scripts/validate-schema.mjs     # validate ecosystem.json (also runs in CI)
pip install -e .                     # efab runtime (stdlib only)
pip install -e ".[dev]"              # adds pytest, pytest-cov, pytest-benchmark, mypy, ruff
```

## Test (from `README.md` "Tests" and `CONTRIBUTING.md` "Testing")

```bash
pytest tests/                 # full suite
pytest tests/unit/            # unit only
pytest tests/functional/      # functional end-to-end
pytest tests/performance/     # benchmarks
npm test                      # manifest schema validation + stats
python3 run_all_tests.py      # full pytest sweep (unit, functional, performance, simulation)
python3 -m pytest tests/simulation/ -v --sim-mode=host   # hardware simulation without hardware
```

## Lint / format (from `pyproject.toml` and `.github/workflows/ci.yml`)

Configured linters are advisory in CI (`continue-on-error: true`); a green CI
run does not mean lint is clean.

```bash
ruff check . --select=E,F,W --ignore=E501
mypy . --ignore-missing-imports --no-strict-optional
```

Ruff selects `E, F, W, I` with line-length 120 per `[tool.ruff]`. Python style
is PEP 8 with type hints; C contributions follow Linux kernel style (tabs,
80-char lines); Go is `gofmt`-formatted (`CONTRIBUTING.md` "Coding Style").
There is no auto-formatter command configured — do not invent one.

Coverage note: `.coveragerc` sets `fail_under = 100` for measured branches,
while `CONTRIBUTING.md` requires ≥ 80% coverage on new code. Where coverage
cannot be measured, report the check as `NOT RUN` rather than a percentage.

## Contributing

See `CONTRIBUTING.md`: fork, create a feature branch, implement with tests,
run `python3 run_all_tests.py`, ensure CI passes, then submit a PR with a
description of changes and test results. Keep changes scoped, follow the
`manifests/eai-edge.yml` versioning rule (bumping a `rev:` is minor, adding a
top-level entry is major), and link a same-repository issue with a closing
keyword.

- Do not add GitHub Actions workflow files. This repository may only have the workflow files listed in governance/workflows.json in embeddedos-org/.github (ci.yml, pr-policy.yml, codeql.yml, scorecard.yml, scheduled.yml, release.yml, docs.yml). Add a job to one of those files; CI's workflow-guard job fails on any other file.

## Security

See `SECURITY.md`. This repo ships no product code: vulnerabilities in fetched
repos (eAI, eIPC, eNI, …) belong to those repos. In-scope here (wrong/weak
manifest pins, smoke tests masking a product CVE, CI token leaks) must be
reported via a private security advisory — do NOT open a public issue.

## Existing collaboration model

<!-- generated: eos-ai-scaffold -->

# Agent Responsibilities

Each role owns a slice of the work and does only that slice. Full briefs are in
[.ai/](./.ai/). These are responsibilities, not a required agent count — one
agent may hold several roles on a small change. Split when the roles need
genuinely different context, not by default.

One rule is structural rather than stylistic: **whoever implements does not
approve.** Review is a separate role because self-review reliably misses the
thing the implementer already believes is correct.

## Planner — [.ai/planner.md](./.ai/planner.md)

- Understand the request.
- Break work into tasks.
- Assign work.

## Architect — [.ai/architect.md](./.ai/architect.md)

- Design structure.
- Choose patterns.
- Own dependencies, scalability and maintainability.

## Backend — [.ai/backend.md](./.ai/backend.md)

- APIs
- Database
- Business logic

## Frontend — [.ai/frontend.md](./.ai/frontend.md)

- UI
- Components
- Accessibility

## Testing — [.ai/testing.md](./.ai/testing.md)

- Unit tests
- Integration tests
- Regression tests

## Security — [.ai/security.md](./.ai/security.md)

- Authentication and authorization
- Validation
- Secrets
- Dependency review

## Performance — [.ai/performance.md](./.ai/performance.md)

- Profiling
- Optimization
- Scalability

## Reviewer — [.ai/reviewer.md](./.ai/reviewer.md)

- Final review
- Verify requirements
- Merge findings

## Documentation — [.ai/docs.md](./.ai/docs.md)

- README
- API docs
- Changelog
- Migration and architecture notes

## Release — [.ai/release.md](./.ai/release.md)

- Release notes
- Deployment preparation
- Rollback guidance

---

## Switching roles

Switch when the task changes domain, when specialist knowledge is required,
when independent review is required, or when the context has grown past what
one agent can hold accurately. Every switch runs the protocol in
[HANDOFF.md](./HANDOFF.md).

## Finding work that is not yours

You will. The rule is: **record it, do not absorb it, do not drop it.**

| What you found | Do |
|----------------|-----|
| A defect unrelated to your task | Note it in [TASKS.md](./TASKS.md) and keep going. |
| A defect your change would sit on top of | Stop; say it blocks you; propose fixing it as its own task. |
| A security issue | Report immediately, whatever role you hold. This one never waits for a handoff. |
| A design decision missing from the plan | Return to the architect rather than deciding it inside an implementation. |
| Work that belongs to a role nobody assigned | Say so. An unowned task is how requirements go missing. |

Silently fixing something outside your task makes the diff unreviewable.
Silently ignoring it means nobody ever looks again. Neither is acceptable; the
note is what makes the difference.
