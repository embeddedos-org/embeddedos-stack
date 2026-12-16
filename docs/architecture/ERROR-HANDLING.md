# embeddedos-stack: Error handling

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Error model and codes

The repository has no shared error type or status contract (EC17 is still to be drafted organisation-wide). Each tool reports through its process exit code and console output.

| Tool | Result values | Exit codes | Defined in |
| --- | --- | --- | --- |
| `scripts/validate-schema.mjs` | Per-field errors counted | 0 valid; 1 one or more errors | `scripts/validate-schema.mjs` |
| `scripts/validate_ecosystem.py` | Offline errors; online check reported as `SKIP` when `gh` is unavailable or `--offline` is given | 0 pass; 1 errors; 2 usage or load failure | `scripts/validate_ecosystem.py` |
| `scripts/validate_component_manifest.py` | List of error strings; empty means valid | 0 valid; 1 invalid; 2 usage or read error | `scripts/validate_component_manifest.py` |
| `scripts/kev_scan.py` | KEV matches by CVE ID | 0 no match; 1 match (also on an unexpected traceback); 2 nothing to compare or usage error | `scripts/kev_scan.py`; [`docs/kev-gate.md`](../kev-gate.md) |
| `scripts/mvp_pipeline.py` | `PASS`, `FAIL`, `BLOCKED` per stage; a crash inside a stage becomes `FAIL` | 1 when any stage fails, or any stage is blocked under `--strict`; otherwise 0 | `scripts/mvp_pipeline.py` |
| `tests/eai-edge/smoke_test.py` | "smoke OK" or "smoke FAIL" | 0 pass; 1 fail (any exception) | `tests/eai-edge/smoke_test.py` |
| `scripts/build-all.sh` | Per-repository pass, fail, skip counters | 1 when any repository fails; otherwise 0 | `scripts/build-all.sh` |
| `scripts/release-all.sh` | Tagged, failed counters; an existing tag counts as tagged | 1 when any tag creation fails; otherwise 0 | `scripts/release-all.sh` |
| `scripts/run-ecad-simulations.py` | Per-product `PASS` or failure | 0 all passed; 1 any failed | `scripts/run-ecad-simulations.py` |
| `efab.drc.DRCEngine.run` | `DRCResult` with `ERROR`, `WARNING`, `INFO` violations; `passed` is true when there is no `ERROR` | Library, no exit code | `efab/drc.py` |
| `efab.gerber.ManufacturingValidator.validate` | `PackageValidationResult` with `is_valid` and missing layers | Library, no exit code | `efab/gerber.py` |

### Error types in the code

| Type | Raised by | Meaning | Handled by |
| --- | --- | --- | --- |
| `ManifestError` (subclass of `ValueError`) | `parse_size` in `scripts/validate_component_manifest.py` | One size value cannot be parsed to bytes | `validate_manifest`, which turns it into an error string |
| `ScanError` | `kev_entries` in `scripts/kev_scan.py` | The download is not the catalog, or no product is comparable | `main`, which prints `::error::` and returns 2 |
| `MissingEntryError` (subclass of `LookupError`) | `find_entry` in `scripts/mvp_pipeline.py` | A golden case or scenario named by the pipeline is missing from the hardware data | `main`, which records the stage as `FAIL` with the message |
| `RuntimeError` | `stage_eipc_loopback` and `stage_eai_agent_stub` in `tests/eai-edge/smoke_test.py` | Payload changed in the loopback, or the sink received an unexpected event type | `main`, which prints "smoke FAIL" and returns 1 |
| `Error("GitHub API error <status>")` | `fetchAllRepos` in `scripts/discover.mjs` | A non-2xx API response | The top-level `catch`, which exits 1 |
| `DRCViolation` with `Severity.ERROR`, `WARNING` or `INFO` | `DRCEngine` checks in `efab/drc.py` | A rule result, not an exception | Caller reads `DRCResult.passed` |

## Timeouts and retries

| Operation | Timeout | Behaviour on timeout | Defined in |
| --- | --- | --- | --- |
| CTest `eai_edge.smoke` | 60 s | CTest marks the test failed | `superproject/eai-edge/CMakeLists.txt` (`TIMEOUT 60`) |
| Smoke test `--timeout` | 60 s default | Used to compute elapsed time in the report; the script does not abort on it | `tests/eai-edge/smoke_test.py` (`deadline`) |
| Profile integration test | `timeout_seconds: 60` | Declarative only | `manifests/eai-edge.yml` |
| MVP pipeline subprocesses | 600 s default in `run`, 120 s for `eni run-fw`, `--timeout 60` passed to `ebuild sim` | `subprocess.TimeoutExpired` propagates out of the stage and `main` records the stage as `FAIL` ("a crash is a failure, never a skip") | `scripts/mvp_pipeline.py` (`run`, `main`) |
| KEV catalog download | 60 s (`urlopen(..., timeout=60)`) | The exception ends the script with a traceback and exit 1 | `scripts/kev_scan.py` (`kev_entries`) |
| Online inventory check | 120 s for `gh repo list` | Treated as "could not list"; the check prints `SKIP` | `scripts/validate_ecosystem.py` (`org_repos`) |
| CAD power-budget script | 60 s per script | `subprocess.TimeoutExpired` is not caught in `run_sim`; the run aborts | `scripts/run-ecad-simulations.py` (`run_sim`) |

No tool in the repository retries. `scripts/build-all.sh` tolerates a failed `git pull --ff-only` on an existing clone and continues with the old checkout.

## Pass, fail and not run (ADR-208)

ADR-208 decision 3: unexpected timeout, missing tool, unavailable, skipped, stale or different bytes, incomplete and inconclusive results are never a pass; a stub is never a pass ([architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md)). Against that rule, at bf799e0:

| Place | Behaviour | Consistent with ADR-208? |
| --- | --- | --- |
| `scripts/mvp_pipeline.py` | `BLOCKED` is a separate verdict and is never reported as a pass; a timeout or crash is `FAIL` | Per stage, yes. Without `--strict` the process exits 0 when stages are blocked |
| `scripts/validate_ecosystem.py` | Online check unavailable is printed as `SKIP`, not pass | Yes |
| `scripts/kev_scan.py` | An empty SBOM or a download that is not the catalog exits 2 instead of passing | Yes |
| `pyproject.toml` pytest markers | Only categories with tests are registered, so an absent category stays "not run" | Yes (see comment in `pyproject.toml`) |
| `tests/eai-edge/smoke_test.py` | Missing real component packages are printed "not present (ok)" and the run passes on mock stages | No: unavailable components do not fail the run |
| `.github/workflows/unified-build.yml` build jobs | Build and test failures are echoed as "non-fatal", missing tests as "No test target", placeholder source files are generated for referenced sources that are absent, and many steps end in `\|\| true` or `\|\| echo` (105 occurrences by `grep -c`) | No: a green build job is not a build or test pass |
| `.github/workflows/ci.yml` | Ruff, mypy and benchmark steps use `continue-on-error: true`; Codecov upload uses `fail_ci_if_error: false`; the pytest step and its 100 % `efab` coverage gate (`.coveragerc` `fail_under = 100`) are blocking | Partly: the test step is blocking, the lint and type-check steps are not |
| `.github/workflows/unified-build.yml` job `coverage-summary` | Runs with `if: always()` after all build jobs | Reports whatever artifacts exist; not a pass signal |
| `scripts/generate-coverage-report.mjs` | An inventory entry with no coverage artifact is reported as `Built` | No: an absent result is shown as a positive status |
| `scripts/run-ecad-simulations.py` | With a hardware checkout that holds no simulation file, prints a warning and returns 0 | No: a run that executed nothing exits as a pass |
| `scripts/build-all.sh` | A failing test command is printed as a warning and not counted in `FAIL`; a failing install is non-fatal; `--dry-run` increments `PASS` | No: the summary counts builds, not tests, and a dry run counts as passed |
| `scripts/discover.mjs` | A new entry without curated commands gets `echo "No test command defined"` (and the same for build and install), which exits 0 | No: an echo-only command succeeds without doing the work |

The diagram shows how a step result maps to a reported verdict today (`scripts/mvp_pipeline.py`, `tests/eai-edge/smoke_test.py`, `.github/workflows/unified-build.yml`), next to the ADR-208 rule.

```mermaid
flowchart TD
  step["Step or stage runs"] --> ok{"Command exit 0?"}
  ok -->|"yes"| real{"Real component exercised?"}
  real -->|"yes"| pass["Reported PASS"]
  real -->|"no: mock or stub (smoke_test.py)"| mockpass["Reported pass today; ADR-208: never a pass"]
  ok -->|"no"| masked{"Masked by an always-true fallback or continue-on-error?"}
  masked -->|"yes (unified-build.yml, ci.yml lint steps)"| green["Job green today; ADR-208: not a pass"]
  masked -->|"no"| fail["Reported FAIL"]
  step --> blocked{"Prerequisite missing (mvp_pipeline.py)?"}
  blocked -->|"yes"| blk["BLOCKED verdict; exit 0 unless --strict"]
  step --> to{"Timed out?"}
  to -->|"yes (mvp_pipeline.py, CTest TIMEOUT 60)"| fail
```

## Recovery and rollback

- **Inventory.** Changes reach `master` only through the pull request opened by `update-manifest`; a bad refresh is reverted with Git (`.github/workflows/unified-build.yml`, step "Open manifest update PR").
- **Release pointer.** `sync-release-branch.yml` force-updates branch `release` to the commit of the newest `vX.Y.Z` tag; pushing an older tag again moves it back.
- **Tags on other repositories.** `scripts/release-all.sh` creates tags and has no removal path; `--dry-run` prints the intended tags first.
- **Superproject pins.** A consumer recovers from a bad pin by overriding `EFAB_PIN_*` on the CMake command line (`superproject/eai-edge/CMakeLists.txt`).
- **Profiles and migrations.** No migration or rollback record exists for stack profiles.

## Logging

- Console output from every script; GitHub job summaries (`$GITHUB_STEP_SUMMARY`) from `unified-build.yml`, `ecad-simulation.yml` and `sync-release-branch.yml`.
- `scripts/mvp_pipeline.py` writes `mvp-evidence.json` in the output directory.
- `scripts/generate-coverage-report.mjs` writes `COVERAGE_REPORT.md`, attached to unified-build artifacts and releases.
- No structured log format and no log retention beyond GitHub's run logs and 3 to 7 day artifacts.

## Current state

- Validators and the MVP pipeline distinguish pass, fail and not run explicitly (`scripts/mvp_pipeline.py`, `scripts/validate_ecosystem.py`, `scripts/kev_scan.py`).
- The organisation-wide build does not: its job status does not represent build or test results (`.github/workflows/unified-build.yml`).
- The profile smoke test passes on mock stages without the real components (`tests/eai-edge/smoke_test.py`).
- The README's "Known gaps" says 7 tests in `tests/unit/test_ecosystem.py` fail; a local run of the `ci.yml` selection on 2026-12-15 (Python 3.13, macOS) passed 193 tests, so that statement is out of date ([`README.md`](../../README.md), "Status").

## Target state (v10.2.1)

- Required jobs have no `continue-on-error` and no `|| true`; evidence lanes run only in allowlisted workflow files (ADR-208 decision 5; EI18).
- Composer evidence is typed per target, operation and artifact, with the EC06 fields: native exit status, completeness, expected versus unexpected timeout, result (pass, fail, blocked, not run, unsupported, cancelled), required versus advisory, measurements and artifact digests (ADR-208 decision 2).
- Integrated profile tests fail when a declared component is unavailable; a mock-only run is labelled as such and never counts as integrated evidence (ADR-208 decisions 1 and 3).
- EC08 negative tests (mixed version, wrong board, stale evidence, unauthorised recovery) fail closed (contract index EC08).
- Status and error codes follow EC17 once it is drafted (contract index EC17).
- Release records declare a mixed-version window and an explicit maintenance transition instead of assuming atomic multi-component updates ([architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes); EI10).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| ERRGAP-1 | Unified-build job status does not represent build or test results: failures are non-fatal, placeholder sources are generated, and `\|\| true` fallbacks are common | `.github/workflows/unified-build.yml` (`build-firmware` "Configure" and "Build" steps; 105 `\|\| true` or `\|\| echo` occurrences) | ADR-208 decisions 3 and 5; EI18 acceptance | EI18 |
| ERRGAP-2 | Lint and type-check steps in `ci.yml` are non-blocking | `.github/workflows/ci.yml` (`continue-on-error: true` on "Lint (ruff)", "Type check (mypy)" and benchmarks) | ADR-208 decision 5; EI18 acceptance | EI18 |
| ERRGAP-3 | The profile smoke test treats unavailable components as acceptable | `tests/eai-edge/smoke_test.py` ("Their absence is *not* a failure") | ADR-208 decision 3 | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| ERRGAP-4 | `mvp_pipeline.py` exits 0 when stages are `BLOCKED` unless `--strict` is passed, so a caller reading only the exit code cannot tell a full pass from a partial run | `scripts/mvp_pipeline.py` (`main`) | ADR-208 decision 3 | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| ERRGAP-5 | No EC08 negative tests and no migration or rollback record for profiles | No such tests under `tests/`; no lock or migration file | Contract index EC08 negative tests; EI08 | EI08 |
| ERRGAP-6 | README "Known gaps" is out of date (failing tests, 27 entries) | [`README.md`](../../README.md) "Status"; local test run 2026-12-15; `ecosystem.json` (`totalRepos: 29`) | ADR-208 decision 6 | [embeddedos-stack#51](https://github.com/embeddedos-org/embeddedos-stack/issues/51) |
| ERRGAP-7 | Four further places report a pass for work that did not run: coverage status `Built` without a coverage artifact, an empty simulation run that exits 0, test failures not counted in the local build summary, and echo-only default commands for new inventory entries | `scripts/generate-coverage-report.mjs`; `scripts/run-ecad-simulations.py` (`main`); `scripts/build-all.sh`; `scripts/discover.mjs` (`testCommand` default) | ADR-208 decision 3; EI28 acceptance ("Placeholder, stub and all-skipped suites are reported as not run") | EI28 |
