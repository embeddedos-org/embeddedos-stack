# embeddedos-stack: Execution flow

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Entry points

| Entry point | Kind | Defined in |
| --- | --- | --- |
| `npm test` | Runs `scripts/validate-schema.mjs` then `scripts/stats.mjs` | `package.json` |
| `npm run discover` / `discover:dry` | Refreshes or previews `ecosystem.json` and `build-matrix.json` from the GitHub API | `package.json`, `scripts/discover.mjs` |
| `python3 scripts/validate_ecosystem.py [--offline]` | Offline consistency check; online drift check with `gh` | `scripts/validate_ecosystem.py` |
| `bash scripts/build-all.sh [--tier N] [--repo NAME] [--dry-run]` | Local clone, install, build and test of listed repositories | `scripts/build-all.sh` |
| `bash scripts/sync.sh [--dry-run]` | Runs discovery, then syncs local clones | `scripts/sync.sh` |
| `bash scripts/release-all.sh <tag> [--dry-run]` | Creates one tag on each listed repository that declares a `releaseTarget` (needs `GH_TOKEN`) | `scripts/release-all.sh` |
| `cmake -S superproject/eai-edge -B build` then `ctest` | Fetches eNI, eIPC and eAI and runs `eai_edge.smoke` | `superproject/eai-edge/CMakeLists.txt` |
| `python3 tests/eai-edge/smoke_test.py [--build-dir DIR] [--timeout S]` | Structural smoke test | `tests/eai-edge/smoke_test.py` |
| `python3 scripts/validate_component_manifest.py [--publication] FILE` | Component manifest validation | `scripts/validate_component_manifest.py` |
| `python3 scripts/kev_scan.py SBOM` | KEV comparison | `scripts/kev_scan.py` |
| `python3 scripts/mvp_pipeline.py --out DIR [--strict] ...` | Cross-repository MVP run | `scripts/mvp_pipeline.py`, [`docs/mvp.md`](../mvp.md) |
| `pytest tests/` and `python3 run_all_tests.py` | Test suite | `tests/`, `run_all_tests.py` |
| `from efab.bom import BOMGenerator` and similar | Library calls | `efab/` |

## Main sequence diagrams

### Inventory refresh (scheduled)

```mermaid
sequenceDiagram
  participant Cron as Nightly schedule
  participant UB as unified-build.yml
  participant Disc as scripts/discover.mjs
  participant API as GitHub REST API
  participant PR as create-pull-request action
  participant M as master
  Cron->>UB: trigger
  UB->>UB: discover job (resolve org, validate-schema.mjs)
  UB->>Disc: update-manifest job runs discover.mjs
  Disc->>API: list embeddedos-org repositories
  API-->>Disc: metadata
  Disc->>Disc: rewrite ecosystem.json and build-matrix.json
  UB->>PR: open "chore: auto-update manifest"
  PR->>M: merged by a maintainer (for example commit bf799e0, pull request 55)
```

### Unified build and release

```mermaid
sequenceDiagram
  participant T as Trigger (push, PR, schedule, v* tag, dispatch)
  participant K as kev-gate
  participant D as discover
  participant B as build-* jobs (12)
  participant C as coverage-summary
  participant R as release
  T->>K: SBOM of this repository, kev_scan.py
  T->>D: resolve source org, validate manifest
  D->>B: source_org output
  B->>B: checkout each listed repo at master, build, test, upload artifacts
  B->>C: coverage artifacts
  C->>C: COVERAGE_REPORT.md, SBOM artifact
  C->>R: on v* tag or release=true
  R->>R: download artifacts, generate RELEASE.md, create GitHub Release
```

### eai-edge superproject (manual today)

```mermaid
sequenceDiagram
  participant Dev as Developer
  participant CM as CMake
  participant FC as FetchContent
  participant CT as CTest
  participant S as smoke_test.py
  Dev->>CM: configure superproject/eai-edge
  CM->>FC: fetch eNI, eIPC, eAI at EFAB_PIN_* (default v3.0.0)
  Dev->>CM: build target eai_edge
  Dev->>CT: ctest
  CT->>S: run with --build-dir, timeout 60 s
  S-->>CT: exit 0 (pass) or 1 (fail)
```

## Build, test and release flow through the workflows

| Workflow | Triggers | Jobs | On the organisation allowlist |
| --- | --- | --- | --- |
| `ci.yml` | push to `master` or `develop`, `v*` tags, PRs to `master` | `test` (Python 3.11 to 3.13 on Ubuntu, macOS, Windows), `build` (wheel), `release` (GitHub Release on tags) | Yes (name) |
| `unified-build.yml` | pushes touching the manifest files, PRs to `master`, nightly 03:00 UTC, `v*` tags, dispatch | `kev-gate`, `discover`, 12 `build-*` jobs, `coverage-summary`, `update-manifest`, `release` | No |
| `ecad-simulation.yml` | pushes and PRs touching simulation files, nightly 02:00 UTC, dispatch | Inline and checkout-based CAD power-budget simulations | No |
| `check-canon.yml` | pushes and PRs touching `.md` or `.html`, dispatch | `validate` (`scripts/check-product-canon.py`) | No |
| `sync-release-branch.yml` | `vX.Y.Z` and `vX.Y.Z-rc.N` tags | Force-update branch `release` to the tag commit | No |
| `linked-issue.yml` | `pull_request` | Calls `.github` `linked-issue-policy.yml` at a pinned commit | No |

The organisation allowlist is `ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml` and `docs.yml` ([architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes)). Releases are created from two places today: `ci.yml` job `release` (the `efab` package) and `unified-build.yml` job `release` (organisation-wide bundle). There is no `release.yml`.

## Place in the end-to-end flow

| Stage | Role named for embeddedos-stack | State at bf799e0 |
| --- | --- | --- |
| 1 Intent and discovery | Portal pages generated from embeddedos-stack data (evidence lane) | No generator in this repository |
| 2 Engineering plan | Stack locks consumed by the ebuild plan (EC08, input only) | No stack lock exists |
| 6 Composition | Owner: stack locks, recipes, profiles, integrated tests, support record | One profile; superproject not built in CI; no lock; no ledger |
| 7 Release | Integrated releases | `unified-build.yml` release job exists; not an EP6 release record |
| 9 Deploy | Profile; profile-level deployment tests in `ci.yml` or `scheduled.yml` (jobs TBD) | No deployment profile or test |
| 11 Update and recovery | Compatible sets and migrations | Nothing in this repository |
| 12 Feedback and change | Support ledger | Nothing in this repository |

Source: [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md), stages 1, 2, 6, 7, 9, 11 and 12.

## Current state

- `ci.yml` runs the test suite on 9 platform and Python combinations, builds a wheel and creates a GitHub Release on `v*` tags (`.github/workflows/ci.yml`).
- `unified-build.yml` is the organisation-wide pipeline; its recent runs on `master` concluded `failure` (`gh run list -w unified-build.yml`, runs from 2026-12-12 to 2026-12-15), consistent with audit IDs ES-02 and ES-03. Comments in the workflow record that the organisation artifact quota is exhausted (job `kev-gate` and step "Upload SBOM").
- No workflow configures or builds `superproject/eai-edge`. The smoke test's mock stages do run in `ci.yml`, because `tests/test_smoke.py` imports `tests/eai-edge/smoke_test.py` and calls `run_smoke`; `TASKS.md` still lists that wiring as task T-007 "todo".
- No `scheduled.yml` exists, so the online drift check in `scripts/validate_ecosystem.py` is not run on a schedule.
- `release-all.sh` tags every listed repository with one shared tag at its `master` head (`scripts/release-all.sh`).
- GitHub releases of this repository include titles "v1.0.0 - Production Release" and "eFab v1.4.0 — Production Ready" (`gh release list`, 2026-12-15), and `CHANGELOG.md` headings for 3.0.0 and 3.0.1 read "Production Release".

## Target state (v10.2.1)

- The composer's organisation-wide build runs only in allowlisted files (`ci.yml`, `scheduled.yml`, `release.yml`) under the `.github` reusable workflow guard and approval gate; `unified-build.yml` and the other non-allowlisted files fold into allowlisted names without dropping jobs (ADR-203 decision 5; EI18; issue [#63](https://github.com/embeddedos-org/embeddedos-stack/issues/63)).
- A `ci.yml` job checks pin agreement, configures and builds the eai-edge superproject and runs a collected smoke test (ADR-203 verification table; EI01).
- A `scheduled.yml` job compares the inventory with `gh repo list` (EI01; ADR-203 verification table), and profile-level deployment tests run in `ci.yml` or `scheduled.yml` (end-to-end flow stage 9).
- Ledger schema validation runs in `ci.yml`, and drill receipts are produced from `scheduled.yml` before G8 (ADR-210 verification table; EI12).
- One tag-triggered `release.yml` publishes only from a green run, with checksums, SBOM and provenance (EI01; [architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes)); signing is done by a separate authority under the eSec release policy, never by the composer (ADR-205).
- Release titles and status statements use the organisation maturity scale and link evidence (EI16).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| EF-1 | Five workflow files are outside the organisation allowlist, and `pr-policy.yml`, `scheduled.yml`, `release.yml` and `docs.yml` do not exist | `.github/workflows/` (`unified-build.yml`, `ecad-simulation.yml`, `check-canon.yml`, `sync-release-branch.yml`, `linked-issue.yml`) | ADR-203 decision 5; EI18 | [embeddedos-stack#63](https://github.com/embeddedos-org/embeddedos-stack/issues/63) |
| EF-2 | The organisation-wide pipeline is not green | `gh run list -w unified-build.yml` (failures on `master`, 2026-12-12 to 2026-12-15); quota comments in `.github/workflows/unified-build.yml`; audit IDs ES-02, ES-03 | EI01 acceptance; EI18 | EI01 |
| EF-3 | No CI job builds the superproject or checks pin agreement | No reference to `superproject/` under `.github/workflows/` | ADR-203 verification table | EI01 |
| EF-4 | No scheduled inventory drift check | No `scheduled.yml`; `scripts/validate_ecosystem.py` online mode is manual | EI01 acceptance; ADR-203 verification table | EI01 |
| EF-5 | No tag-triggered `release.yml`; releases come from `ci.yml` and `unified-build.yml`, and release records with checksums, SBOM and provenance are not verified | `.github/workflows/ci.yml` job `release`; `.github/workflows/unified-build.yml` job `release` | EI01 acceptance; ADR-205; [architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes) | EI01 |
| EF-6 | Release titles and changelog headings use "Production Release" and "Production Ready" without evidence for that maturity | `CHANGELOG.md` (3.0.0, 3.0.1); `gh release list` (v1.0.0, v1.4.0); `run_all_tests.py` ("production-ready tests") | ADR-208 decision 6; EI16 acceptance | EI16 |
| EF-7 | The organisation design says the smoke test is collected by nothing; at bf799e0 `tests/test_smoke.py` collects it into the `ci.yml` pytest run, and `TASKS.md` still lists T-007 as todo. The design text and the local task ledger need updating, while the superproject build remains missing (EF-3) | `tests/test_smoke.py`; `TASKS.md` (T-007); [architecture.md §1.3](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#13-operational-domains-and-profile-placement) ("pytest collects nothing from it"); OD-2 evidence | OD-2; ADR-203 verification table | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| EF-8 | `release-all.sh` imposes one tag on every listed repository | `scripts/release-all.sh` | End-to-end flow stage 6 "Do not"; ADR-203 | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
