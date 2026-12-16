# embeddedos-stack: Component design

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Component table

Owner is "TBD (OD-7)" for every row: the repository has no CODEOWNERS file at bf799e0, and named owners and backups are open decision OD-7.

| Component | Path | Responsibility | Owner |
| --- | --- | --- | --- |
| Organisation inventory | `ecosystem.json`, `build-matrix.json`, `manifest-config.json` | List organisation repositories with platform, stack, tier, default branch and install, build and test commands; list the repositories the CI matrix builds; name the source organisation and tier names | TBD (OD-7) |
| Inventory discovery | `scripts/discover.mjs`, `scripts/resolve-org.mjs` | Query the GitHub REST API for `embeddedos-org` repositories, classify them and rewrite `ecosystem.json` and `build-matrix.json`; resolve the source organisation from `manifest-config.json` | TBD (OD-7) |
| Inventory validation | `scripts/validate-schema.mjs`, `scripts/validate_ecosystem.py`, `scripts/stats.mjs`, `tests/unit/test_ecosystem.py` | Required fields and allowed values; offline self-consistency; optional online drift check against the live organisation (needs `gh`); summary statistics | TBD (OD-7) |
| Stack profile | `manifests/eai-edge.yml` | Declare the eai-edge profile (`apiVersion: efab.embeddedos.org/v1`, `kind: Profile`): three repositories with `rev` tags and roles, a dataflow, an integration test and known-good targets | TBD (OD-7) |
| Superproject | `superproject/eai-edge/CMakeLists.txt` | Fetch eNI, eIPC and eAI with CMake FetchContent at `EFAB_PIN_*` cache variables, add an `eai_edge` convenience target and the CTest `eai_edge.smoke` | TBD (OD-7) |
| Profile smoke test | `tests/eai-edge/smoke_test.py`, `tests/test_smoke.py` | Structural smoke test of the eNI to eIPC to eAI dataflow using in-process mock stages; `tests/test_smoke.py` collects it into the normal pytest run | TBD (OD-7) |
| Component manifest contract | `schemas/component-v1.md`, `scripts/validate_component_manifest.py`, `manifests/enet-wifi.yml`, `tests/test_component_manifest.py` | Specify and validate `components.embeddedos.org/v1` manifests (eight facets; publication gate requires `integrity.sha256` and `compliance.licenses`) | TBD (OD-7) |
| Organisation-wide CI | `.github/workflows/unified-build.yml` | KEV gate, discovery, per-toolchain builds of other repositories, coverage summary, manifest update pull request and organisation-wide GitHub Release | TBD (OD-7) |
| Local orchestration | `scripts/build-all.sh`, `scripts/sync.sh`, `scripts/release-all.sh` | Clone or pull, install, build and test listed repositories locally; refresh the manifest and sync clones; tag listed repositories | TBD (OD-7) |
| Release documentation | `scripts/generate-release-docs.mjs`, `scripts/generate-coverage-report.mjs`, `scripts/parse-coverage.py`, `scripts/parse-hardware-coverage.py`, `scripts/parse-web-coverage.mjs`, `RELEASE_TABLES.md` | Generate `RELEASE.md` and `COVERAGE_REPORT.md` from the manifest, the GitHub API and downloaded coverage artifacts | TBD (OD-7) |
| KEV gate | `scripts/kev_scan.py`, `docs/kev-gate.md`, `tests/unit/test_kev_scan.py`, `tests/unit/test_kev_gate_workflow.py` | Compare component names in a CycloneDX or SPDX SBOM with the CISA KEV catalog CSV feed | TBD (OD-7) |
| MVP pipeline | `scripts/mvp_pipeline.py`, `docs/mvp.md`, `tests/unit/test_mvp_pipeline.py` | Run five cross-repository stages (hardware golden case, firmware on QEMU, eNI intents, MuJoCo tracking, image) and record PASS, FAIL or BLOCKED per stage | TBD (OD-7) |
| Legacy `efab` toolkit | `efab/bom.py`, `efab/drc.py`, `efab/gerber.py`, `tests/test_bom_gerber.py`, `tests/test_drc.py` | BOM aggregation and costing, rule checks on a `PCBDesign` model, RS-274X Gerber parsing and package layer checks | TBD (OD-7; placement is OD-5) |
| CAD helper scripts | `scripts/kicad-erc-check.py`, `scripts/gerber-fab-readiness.py`, `scripts/run-ecad-simulations.py`, `samples/eos_reference_board.kicad_pcb`, `tests/simulation/test_ecad_product_simulations.py`, `.github/workflows/ecad-simulation.yml` | Structural KiCad checks, readiness reports and power-budget simulations for ePhysicalAI-PCB-Hardware-Designs products | TBD (OD-7; placement is OD-5) |
| Content checks | `scripts/check-product-canon.py`, `.github/workflows/check-canon.yml`, `scripts/md-to-pdf.py`, `scripts/validate-extension-manifest.py` | Organisation-wide product-name canon check on Markdown and HTML; Markdown to PDF; browser-extension `manifest.json` check | TBD (OD-7) |
| Repository CI and process | `.github/workflows/ci.yml`, `.github/workflows/linked-issue.yml`, `.github/workflows/sync-release-branch.yml`, `.github/dependabot.yml`, `.github/PULL_REQUEST_TEMPLATE.md` | Test, wheel build and tag release of `efab`; linked-issue policy (reusable workflow from `.github`); rolling `release` branch; Dependabot for GitHub Actions; pull-request checklist | TBD (OD-7) |
| Test suite and harness | `tests/`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `pyproject.toml` | Pytest suite, registered markers, the 100 % `efab` coverage floor and the Codecov targets | TBD (OD-7) |
| Packaging and container | `pyproject.toml`, `package.json`, `Dockerfile` | `efab` wheel metadata, npm script entry points, a two-stage container image that no workflow builds | TBD (OD-7) |
| Agent and process documents | `.ai/`, `AGENTS.md`, `CLAUDE.md`, `MEMORY.md`, `HANDOFF.md`, `ORCHESTRATION.md`, `MODES.md`, `TASKS.md`, `QUALITY.md`, `TESTING.md`, `VERIFY.md`, `SECURITY-STANDARDS.md` | Role descriptions and working rules for contributors and coding agents; task ledger | TBD (OD-7) |
| Repository documentation | `README.md`, `BUILD_GUIDE.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff`, `llms.txt`, `llms-full.txt`, `docs/` | Entry documentation, build guide, change log, disclosure policy, citation metadata, machine-readable summaries, design notes, wiki and media | TBD (OD-7) |

## Public interfaces

| Interface | Form | Defined in |
| --- | --- | --- |
| Profile manifest format `efab.embeddedos.org/v1`, `kind: Profile` | YAML file; fields `metadata`, `dataflow`, `repos[]` (`name`, `url`, `rev`, `role`), `integration_tests[]`, `known_good_targets` | `manifests/eai-edge.yml` (the only instance; no separate schema file) |
| `EFAB_PIN_ENI`, `EFAB_PIN_EIPC`, `EFAB_PIN_EAI` | CMake cache variables overriding the fetched tag or branch | `superproject/eai-edge/CMakeLists.txt` |
| Component manifest `components.embeddedos.org/v1`, `kind: Component` | YAML file with eight facets | `schemas/component-v1.md` |
| Component manifest validator | CLI `python3 scripts/validate_component_manifest.py [--publication] <file>`; library functions `validate_manifest` and `validate_for_publication` | `scripts/validate_component_manifest.py` |
| Inventory format | `ecosystem.json` with top-level `version`, `org`, `totalRepos`, `projects[]`; required project fields listed in `scripts/validate-schema.mjs` | `scripts/validate-schema.mjs`, `scripts/validate_ecosystem.py` |
| npm scripts | `discover`, `discover:dry`, `validate`, `stats`, `release-docs`, `test` | `package.json` |
| `efab` library | Python classes `BOMGenerator`, `DRCEngine`, `DRCRules`, `PCBDesign`, `GerberParser`, `ManufacturingValidator` and data classes | `efab/bom.py`, `efab/drc.py`, `efab/gerber.py` |
| KEV scanner | CLI `python3 scripts/kev_scan.py <sbom>`; exit 0, 1 or 2 | `scripts/kev_scan.py` |
| MVP pipeline | CLI `python3 scripts/mvp_pipeline.py --ecad ... --eni-bin ... --out <dir> [--strict]`; writes `mvp-evidence.json` | `scripts/mvp_pipeline.py` |

`pyproject.toml` declares no console scripts; `efab` is used as a library.

## Component diagram

```mermaid
flowchart TB
  subgraph inventory["Inventory"]
    disc["scripts/discover.mjs"]
    eco["ecosystem.json"]
    bm["build-matrix.json"]
    cfg["manifest-config.json"]
    val["validate-schema.mjs and validate_ecosystem.py"]
  end
  subgraph profiles["Profiles"]
    prof["manifests/eai-edge.yml"]
    sup["superproject/eai-edge/CMakeLists.txt"]
    smoke["tests/eai-edge/smoke_test.py"]
  end
  subgraph contract["Component contract (EC07)"]
    spec["schemas/component-v1.md"]
    cval["scripts/validate_component_manifest.py"]
    ex["manifests/enet-wifi.yml"]
  end
  subgraph ci["Org-wide CI"]
    ub["unified-build.yml"]
    kev["scripts/kev_scan.py"]
    rdoc["generate-release-docs.mjs and generate-coverage-report.mjs"]
  end
  subgraph legacy["Legacy, advisory (OD-5)"]
    efab["efab/ (bom, drc, gerber)"]
    cad["CAD helper scripts"]
  end
  disc --> eco
  disc --> bm
  cfg --> ub
  eco --> val
  eco --> ub
  ub --> kev
  ub --> rdoc
  prof -.->|"pins documented, not read by CMake"| sup
  sup --> smoke
  spec --> cval
  ex --> cval
```

The dotted arrow is deliberate: `superproject/eai-edge/CMakeLists.txt` hard-codes its own `EFAB_PIN_*` defaults and does not read `manifests/eai-edge.yml`.

## Extension points

| Extension | How it is done today | Where documented |
| --- | --- | --- |
| New profile | Add `manifests/<name>.yml`, `superproject/<name>/CMakeLists.txt`, `tests/<name>/smoke_test.py` and a portal page | [`docs/architecture.md`](../architecture.md) "Profile lifecycle"; [`docs/roadmap.md`](../roadmap.md) graduation criteria |
| Pin override | Pass `-DEFAB_PIN_<NAME>=<ref>` to CMake | `superproject/eai-edge/CMakeLists.txt` header comment |
| New component manifest | Write a `components.embeddedos.org/v1` file and validate it | `schemas/component-v1.md` |
| New permission | Edit the closed permission vocabulary in the validator and the specification together | `schemas/component-v1.md` ("Permissions are a closed set"); `scripts/validate_component_manifest.py` |
| Fork to another organisation | Set `source_org` or `override_org` in `manifest-config.json` | `manifest-config.json` (`fork_mode`); [`README.md`](../../README.md) "Fork support" |
| New repository in the CI matrix | Automatic for `build-matrix.json` through `scripts/discover.mjs`; the per-toolchain job lists in `unified-build.yml` are edited by hand | `scripts/discover.mjs`; `.github/workflows/unified-build.yml` |

## Subsystem detail

One subsection per subsystem in the [README coverage table](README.md#subsystem-coverage). Every name below was read from the file cited. Test counts are the number of `def test_` functions in the file (`grep -c`), not a collected or passing count.

### S1 Organisation inventory data

- **Path.** `ecosystem.json`, `build-matrix.json`, `manifest-config.json`, `docs/manifest.json`.
- **Responsibility.** The composer's list of organisation repositories and how each is installed, built, tested and released; the list the CI matrix may build; the source organisation and tier names.
- **Public interface.** `ecosystem.json` top-level keys `version`, `org`, `generatedAt`, `totalRepos`, `lastUpdated`, `defaults`, `projects[]`. Each project carries `name`, `repo`, `path`, `type`, `platform`, `stack`, `tier`, `description`, `language`, `defaultBranch`, `testCommand`, `buildCommand`, `installCommand`, `releaseTarget`, `ciRunner`, `requiresSecrets`, `tags`, `eosConfig`, `archived`, `stars`, `updatedAt`, and optionally `status` and `implementedIn`. `build-matrix.json` keys: `repos`, `total`, `updated`, `note`, `excluded` (`.github`, `embeddedos-org`, `embeddedos-stack`). `manifest-config.json` keys: `source_org`, `manifest_repo`, `default_branch`, `override_org`, `fork_mode`, `tiers` (1 to 5), `platforms`, `node_version`, `python_version`, `ci_runner_default`.
- **Internal structure.** `ecosystem.json` and `build-matrix.json` are machine-written by `scripts/discover.mjs` (S2) and reach `master` through a pull request; `manifest-config.json` is hand-edited. `docs/manifest.json` is a separate hand-written list (keys include `buildChain`, `projects`, `unifiedChangelog`, `grants`) that no script reads.
- **Dependencies.** None at run time; consumed by S2, S7, S9 and S10.
- **Tests.** `tests/unit/test_ecosystem.py` (18 test functions, imports `validate_ecosystem`), including the placeholder-component checks that `scripts/discover.mjs` cites in a comment.
- **Design placement.** The single organisation inventory is OD-1; EI01 asks for an owner field and a drift check (gaps DF-1, DF-5).

### S2 Inventory discovery and validation

- **Path.** `scripts/discover.mjs`, `scripts/resolve-org.mjs`, `scripts/validate-schema.mjs`, `scripts/validate_ecosystem.py`, `scripts/stats.mjs`.
- **Responsibility.** Refresh the inventory from the GitHub REST API, resolve the source organisation, validate the inventory offline and online, and print statistics.
- **Public interface.** `node scripts/discover.mjs [--dry-run]` (npm scripts `discover`, `discover:dry`); `node scripts/resolve-org.mjs` prints `override_org`, else `source_org`, else `embeddedos-org`; `node scripts/validate-schema.mjs` (npm `validate`; required fields `REQUIRED_FIELDS`, allowed `VALID_PLATFORMS` and `VALID_TIERS`); `python3 scripts/validate_ecosystem.py [path] [--offline]` with functions `load`, `check_offline`, `org_repos`, `check_online`, `main`; `node scripts/stats.mjs` (npm `stats`).
- **Internal structure.** `discover.mjs` pages `GET /orgs/{ORG}/repos` (`fetchAllRepos`), sorts by name, classifies each repository with `LANG_PLATFORM`, `detectTier` (a fixed name list per tier) and `detectStack` (language and topics), and merges curated fields from the previous `ecosystem.json` with `??` so that an empty command stays empty; `status` and `implementedIn` are copied when present. Repositories in `META_REPOS` and archived ones are left out of `build-matrix.json`. `validate_ecosystem.py` checks `REQUIRED_TOP_FIELDS` and `REQUIRED_PROJECT_FIELDS`, unique names, `repo` under the declared `org`, and `totalRepos` equal to the entry count; its online check compares the entries with `gh repo list <org> --limit 200` and prints `SKIP` when `gh` is not usable.
- **Dependencies.** Node 18 or later built-ins (`fs`, global `fetch`); Python standard library; the `gh` CLI for the online check; `GH_TOKEN` or `GITHUB_TOKEN` for higher API limits.
- **Tests.** `tests/unit/test_ecosystem.py` covers `validate_ecosystem.py`; `npm test` runs `validate-schema.mjs` and `stats.mjs`. No test exercises `discover.mjs` itself.
- **Design placement.** EI01 drift check in `scheduled.yml`; ADR-203 verification table.

```mermaid
flowchart LR
  api["GitHub REST API: orgs/ORG/repos"] --> fetch["fetchAllRepos"]
  prev["previous ecosystem.json"] --> merge["merge curated fields (?? keeps empty commands)"]
  fetch --> classify["detectTier, detectStack, LANG_PLATFORM"]
  classify --> merge
  merge --> eco["ecosystem.json"]
  merge --> bm["build-matrix.json (META_REPOS and archived excluded)"]
  eco --> vs["validate-schema.mjs"]
  eco --> ve["validate_ecosystem.py: check_offline"]
  ve --> online{"gh usable?"}
  online -->|"yes"| co["check_online vs gh repo list"]
  online -->|"no"| skip["SKIP, never PASS"]
  cfg["manifest-config.json"] --> ro["resolve-org.mjs"]
```

### S3 Stack profile

- **Path.** `manifests/eai-edge.yml`.
- **Responsibility.** The only stack profile: which three components make the eai-edge stack, at which tags, in which roles, with which integration test and targets.
- **Public interface.** `apiVersion: efab.embeddedos.org/v1`, `kind: Profile`; `metadata` (`name`, `version: 0.1.0`, `license`, `description`, `homepage`, `maintainers`); `dataflow` (`source: eNI`, `transport: eIPC`, `sink: eAI`); `repos[]` with `name`, `url`, `rev: v0.1.0`, `role`, `description`; `integration_tests[]` (`id: eai-edge.smoke`, `path`, `timeout_seconds: 60`); `known_good_targets` (three host triples and `target-stm32f4`, commented "smoke skipped ... build only"). The header declares the format stable: a `rev` bump is a minor version, a new top-level entry a major one.
- **Internal structure.** Hand-written YAML; no schema file and no validator reads it.
- **Dependencies.** Names eNI, eIPC and eAI by Git URL.
- **Tests.** None reads the file; `tests/eai-edge/smoke_test.py` asserts the dataflow it describes with mock stages.
- **Design placement.** EC08 current binding (ADR-203 decision 1); target `stack.lock` and `release.json` (gaps CD-1, DG-1).

### S4 eai-edge superproject

- **Path.** `superproject/eai-edge/CMakeLists.txt`.
- **Responsibility.** Fetch and build the three eai-edge components together and register the smoke test with CTest.
- **Public interface.** Cache variables `EFAB_PIN_ENI`, `EFAB_PIN_EIPC`, `EFAB_PIN_EAI` (default `v3.0.0`); option `EFAB_BUILD_TESTS` (default `ON`); custom target `eai_edge`; CTest `eai_edge.smoke` with `TIMEOUT 60`; `project(eFab_eai_edge VERSION 3.0.0)`.
- **Internal structure.** `FetchContent_Declare` for each component with `GIT_SHALLOW TRUE`, then `FetchContent_MakeAvailable(eNI eIPC eAI)`; `eai_edge` depends on the targets `eni`, `eipc` and `eai` only if they exist; the smoke test is added only when `find_package(Python3)` succeeds, otherwise a warning is printed.
- **Dependencies.** CMake 3.20 or later, C and C++ compilers, network access to github.com, Python 3 for the test.
- **Tests.** None in CI: no workflow configures this directory (gap EF-3).
- **Design placement.** OD-2 pin authority; ADR-203 verification table.

### S5 Profile smoke test

- **Path.** `tests/eai-edge/smoke_test.py`, `tests/test_smoke.py`.
- **Responsibility.** Check the eNI to eIPC to eAI hand-off shape described by the profile.
- **Public interface.** CLI `python3 tests/eai-edge/smoke_test.py [--build-dir DIR] [--timeout S]`; functions `stage_eni_mock`, `stage_eipc_loopback`, `stage_eai_agent_stub`, `run_smoke`, `main`; `DEFAULT_TIMEOUT_S = 60`.
- **Internal structure.** `stage_eni_mock` appends one synthetic `eni.intent` event; `stage_eipc_loopback` sends the bytes over a `socket.socketpair()` and back; `stage_eai_agent_stub` returns an `eai.response` and raises `RuntimeError` for any other event type. `_try_import` probes the `eai`, `eipc` and `eni` Python packages and prints "not present (ok)" when they are missing. `tests/test_smoke.py` loads the file by path (`spec_from_file_location`) and runs it under the `smoke` marker.
- **Dependencies.** Python standard library only.
- **Tests.** `tests/test_smoke.py` (4 test functions).
- **Design placement.** Stage 6 integrated tests; ADR-208 decision 3 (gaps CD-4, ERRGAP-3).

### S6 Component manifest contract

- **Path.** `schemas/component-v1.md`, `scripts/validate_component_manifest.py`, `manifests/enet-wifi.yml`.
- **Responsibility.** Specify and enforce the `components.embeddedos.org/v1` component manifest, the EC07 current binding.
- **Public interface.** Library functions `validate_manifest(data)` and `validate_for_publication(data)` (each returns a list of error strings), `parse_size(value)`, exception `ManifestError`; constants `API_VERSION`, `KIND`, `PERMISSIONS` (24 values), `TOP_LEVEL_FIELDS` (10 values). CLI `python3 scripts/validate_component_manifest.py [--publication] FILE`.
- **Internal structure.** `validate_manifest` rejects unknown top-level fields, checks `apiVersion` and `kind`, the `metadata.name` pattern `_NAME_RE` and semantic version `_VERSION_RE`, `target` strings, `components` as `name@semver`, `capabilities` as `domain/name` (`_CAPABILITY_RE`), `permissions` against the closed set, and `resources` sizes through `parse_size` (binary units; booleans, bare integers and floats refused). `validate_for_publication` adds `integrity.sha256` (64 hex characters, `_SHA256_RE`) and a non-empty `compliance.licenses`. The example `manifests/enet-wifi.yml` declares `enet/wifi` 0.1.0 for `generic-esp32s3` with permissions `wifi` and `network` and no publication facets.
- **Dependencies.** PyYAML for the CLI only (the library functions take parsed data).
- **Tests.** `tests/test_component_manifest.py` (38 test functions).
- **Design placement.** EC07; ADR-203 decision 3; EC07 minimum semantics not yet met (gap DF-3).

```mermaid
flowchart TD
  file["manifest YAML"] --> load["yaml.safe_load (CLI only)"]
  load --> vm["validate_manifest"]
  vm --> top{"only TOP_LEVEL_FIELDS?"}
  top -->|"no"| err["error list (exit 1)"]
  top -->|"yes"| facets["identity, target, components, capabilities, permissions, resources"]
  facets --> pub{"--publication?"}
  pub -->|"no"| result["OK (exit 0) or errors (exit 1)"]
  pub -->|"yes"| vp["validate_for_publication: integrity.sha256, compliance.licenses"]
  vp --> result
```

### S7 Organisation-wide build

- **Path.** `.github/workflows/unified-build.yml` (workflow name "EoS Stack -- Unified Build, Test & Release").
- **Responsibility.** Build, test and package other organisation repositories, summarise coverage, refresh the inventory and publish a bundled GitHub Release.
- **Public interface.** Triggers: pushes to `master` or `develop` touching the three inventory files or the workflow, `v*` tags, pull requests to `master`, cron `0 3 * * *`, and `workflow_dispatch` inputs `repo_filter`, `source_org_override`, `dry_run`, `release`, `tier`. Environment `NODE_VERSION` 22, `PYTHON_VERSION` 3.12, `GO_VERSION` 1.22.
- **Internal structure.** Jobs `kev-gate`, `discover`, twelve build jobs (`build-firmware`: eos, eBoot, eAI, eosllm, ebuild, eNI; `build-python`: eDB, EoSim, EoStudio, eVera; `build-go`: eIPC; `build-web`: eApps, `www.embeddedos.org`, eOffice; `build-hardware`: ePhysicalAI-PCB-Hardware-Designs; `build-health-firmware` and `build-healthkey-app`: eos-health at `ref: main`; `build-mobile`: EoSim, eVera; `build-browser-extension`: eBrowser, eVera; `build-vscode-extension` and `build-electron-desktop`: eVera; `build-simulation`: EoSim, eNI), then `coverage-summary` (`if: always()`), `update-manifest` (schedule, or dispatch with `dry_run` false) and `release` (on `v*` tags or `release: true`). Every build job checks out `${source_org}/<repo>` at `ref: master` unless noted.
- **Dependencies.** S1, S2, S10, S11, S14 scripts; the actions listed in [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md); GitHub credentials held by GitHub (asset "CI credentials" in [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md)).
- **Tests.** `tests/unit/test_kev_gate_workflow.py` (4 test functions) parses this file and checks the `kev-gate` job; nothing else tests it.
- **Design placement.** ADR-203 decision 5 (fold into allowlisted files); EI01; EI18 (gaps EF-1, EF-2, CD-3, ERRGAP-1).

```mermaid
flowchart LR
  trig["push, PR, cron 03:00, v* tag, dispatch"] --> kev["kev-gate"]
  trig --> disc["discover (resolve-org, validate-schema)"]
  disc --> fw["build-firmware x6"]
  disc --> py["build-python x4"]
  disc --> go["build-go eIPC"]
  disc --> web["build-web x3"]
  disc --> hw["build-hardware"]
  disc --> hlth["build-health-firmware, build-healthkey-app"]
  disc --> mob["build-mobile, build-browser-extension, build-vscode-extension, build-electron-desktop"]
  disc --> sim["build-simulation x2"]
  fw --> cov["coverage-summary (if always)"]
  py --> cov
  go --> cov
  web --> cov
  hw --> cov
  sim --> cov
  disc --> upd["update-manifest: discover.mjs, create-pull-request"]
  cov --> rel["release (v* tag or release=true)"]
```

### S8 Repository CI and process workflows

- **Path.** `.github/workflows/ci.yml`, `.github/workflows/sync-release-branch.yml`, `.github/workflows/linked-issue.yml`, `.github/dependabot.yml`, `.github/PULL_REQUEST_TEMPLATE.md`.
- **Responsibility.** Test and release this repository's own Python code; keep the `release` branch on the newest tag; enforce a linked issue on pull requests; propose GitHub Actions updates; give contributors a checklist.
- **Public interface.** `ci.yml` jobs `test` (Python 3.11, 3.12, 3.13 on `ubuntu-22.04`, `macos-latest`, `windows-2022`; steps "Lint (ruff)", "Type check (mypy)", "Run tests", "Run performance benchmarks", "Upload coverage"), `build` (wheel, artifact `efab-wheel`) and `release` (on `v*` tags). `sync-release-branch.yml` job `sync` on `vX.Y.Z` and `vX.Y.Z-rc.N` tags. `linked-issue.yml` job `policy` calling `embeddedos-org/.github/.github/workflows/linked-issue-policy.yml` at commit `9c70a2440f2cfca5551523fc0a18d7e77bf31ab3`. Dependabot `github-actions`, weekly on Monday.
- **Internal structure.** The pytest step runs `tests/` without `tests/performance` under `--cov=efab`, so `.coveragerc` `fail_under = 100` applies to `efab`. `sync-release-branch.yml` states that it mirrors a template in `.github`. The pull-request template asks for `Fixes #<issue>` in this repository and immutable `rev` tags in `manifests/*.yml`.
- **Dependencies.** The `.github` repository (reusable workflow and templates); Codecov.
- **Tests.** None beyond the runs themselves.
- **Design placement.** EI18 allowlist (`ci.yml` is allowlisted by name; the others are not; gap EF-1).

### S9 Local orchestration

- **Path.** `scripts/build-all.sh`, `scripts/sync.sh`, `scripts/release-all.sh`.
- **Responsibility.** On a developer machine: clone or update every inventory entry and run its commands; refresh the inventory and reset clones to the default branch; create one tag on every entry with a `releaseTarget`.
- **Public interface.** `bash scripts/build-all.sh [--tier N] [--repo NAME] [--dry-run]` (work directory `EOS_WORKDIR`, default `$HOME/eos-build`); `bash scripts/sync.sh [--dry-run]`; `bash scripts/release-all.sh <tag> [--dry-run]` (needs `GH_TOKEN`).
- **Internal structure.** `build-all.sh` writes the non-meta entries to `/tmp/eos_build_list.json`, then for each entry clones (`git clone --depth=1 -b <defaultBranch>`) or pulls, runs `installCommand`, `buildCommand` and `testCommand` with per-repository logs in `/tmp`, and counts `PASS`, `FAIL` and `SKIP`. `sync.sh` runs `discover.mjs` and then `git fetch` plus `git reset --hard origin/<branch>` on each clone. `release-all.sh` uses the GitHub REST API (`git/refs/tags`, `git/refs/heads/master`, `git/refs`) to create the tag at each repository's `master` head.
- **Dependencies.** Bash, Node, Git, `curl`, the GitHub REST API.
- **Tests.** None.
- **Design placement.** Org-wide build is the composer's (ADR-203 decision 5); the shared tag conflicts with stage 6 ("Do not force every repository to share one version"; [#73](https://github.com/embeddedos-org/embeddedos-stack/issues/73)).

### S10 Release documentation

- **Path.** `scripts/generate-release-docs.mjs`, `scripts/generate-coverage-report.mjs`, `scripts/parse-coverage.py`, `scripts/parse-hardware-coverage.py`, `scripts/parse-web-coverage.mjs`, `RELEASE_TABLES.md`.
- **Responsibility.** Write the release body and the coverage report attached to unified releases.
- **Public interface.** `node scripts/generate-release-docs.mjs` (npm `release-docs`; environment `GH_TOKEN`, `RELEASE_TAG`, `SOURCE_ORG`; writes `RELEASE.md`); `node scripts/generate-coverage-report.mjs` (writes `COVERAGE_REPORT.md`; functions `parsePythonCoverage`, `parseGoCoverage`); the three `parse-*` scripts print summaries to `$GITHUB_STEP_SUMMARY` in `unified-build.yml` and `ecad-simulation.yml`.
- **Internal structure.** `generate-release-docs.mjs` lists every non-meta inventory entry with the head commit of `master` from `GET /repos/{repo}/commits/master` (`getLatestCommit`), then writes fixed "Compatibility Matrix", host-support and runtime-dependency tables from string literals, and appends `RELEASE_TABLES.md`. `generate-coverage-report.mjs` looks for `all-coverage/coverage-{python,go,firmware,web}-<name>` directories and marks an entry "Built" when none is found.
- **Dependencies.** Node built-ins; the GitHub REST API; coverage artifacts from S7.
- **Tests.** None.
- **Design placement.** Register F10 and CP12 ask for a compatibility record generated from pinned artifacts and evidence (gap DF-7).

### S11 KEV gate

- **Path.** `scripts/kev_scan.py`, `docs/kev-gate.md`.
- **Responsibility.** Compare the component names in this repository's SBOM with the CISA KEV catalog.
- **Public interface.** CLI `python3 scripts/kev_scan.py <sbom.cyclonedx.json | sbom.spdx.json>`; functions `tokens`, `contains_run`, `comparable_product`, `find_hits`, `component_names`, `kev_entries`, `main`; exception `ScanError`; constants `KEV_URL` (CSV feed), `REQUIRED_COLUMNS` (`cveID`, `product`).
- **Internal structure.** `component_names` reads CycloneDX or SPDX JSON; `kev_entries` downloads the CSV with a 60 s timeout and raises `ScanError` when the header lacks the required columns or no product is comparable; `find_hits` matches contiguous word tokens rather than raw substrings (the header records why).
- **Dependencies.** Python standard library; the CISA CSV feed; the SBOM from `anchore/sbom-action` in S7.
- **Tests.** `tests/unit/test_kev_scan.py` (11) and `tests/unit/test_kev_gate_workflow.py` (4).
- **Design placement.** EB:B13 (reuse `reusable-kev-scan`, one KEV owner; gap DG-3).

### S12 MVP pipeline

- **Path.** `scripts/mvp_pipeline.py`, `docs/mvp.md`.
- **Responsibility.** Run one pass across five repositories' tools and record a verdict and evidence per stage.
- **Public interface.** CLI `python3 scripts/mvp_pipeline.py --ecad DIR [--eni-bin FILE] --out DIR [--strict]`; dataclass `Stage` (`name`, `verdict`, `summary`, `evidence`); verdict constants `PASS`, `FAIL`, `BLOCKED`; functions `stage_ecad`, `stage_firmware`, `stage_neural`, `stage_physical`, `stage_image`, `run`, `parse_effector_trace`, `check_limits`, `find_entry`, `tracking_scenario`; exception `MissingEntryError`; output `mvp-evidence.json`.
- **Internal structure.** Five stages run in order from `STAGES`. `ecad.golden` loads `datasets/cad/robotic_joint_001` from an ePhysicalAI-PCB-Hardware-Designs checkout and compares MuJoCo statics with golden case `REF-MECH-001`; `firmware` runs `ebuild init mvp-app --template rtos --target stm32f4` and `ebuild sim --expect "id=3 value=40"`; `neural` runs `eni run-fw 30` and parses `[effector]` lines; `physical` drives the joint with that trace and checks `TRACKING_LIMITS` (REQ-MECH-006 to 010); `image` renders a PNG. A missing tool or input leaves the stage `BLOCKED`; an exception becomes `FAIL`.
- **Dependencies.** ePhysicalAI-PCB-Hardware-Designs data and scripts, ebuild, eNI, `arm-none-eabi-gcc`, `qemu-system-arm`, MuJoCo, Pillow.
- **Tests.** `tests/unit/test_mvp_pipeline.py` (11 test functions).
- **Design placement.** None (gap CD-9).

```mermaid
flowchart LR
  ecad["ecad.golden: REF-MECH-001 (ePhysicalAI data)"] --> fw["firmware: ebuild init + ebuild sim on QEMU"]
  fw --> neu["neural: eni run-fw, effector trace"]
  neu --> phy["physical: intent_tracking vs TRACKING_LIMITS"]
  phy --> img["image: MuJoCo render to PNG"]
  img --> ev["mvp-evidence.json"]
  neu -.->|"no trace: BLOCKED"| phy
  phy -.->|"no final pose: BLOCKED"| img
```

### S13 Legacy efab toolkit

- **Path.** `efab/bom.py`, `efab/drc.py`, `efab/gerber.py` (`efab/__init__.py` is empty).
- **Responsibility.** BOM aggregation and costing, design-rule checks on an in-memory board model, and Gerber parsing with a layer-set check.
- **Public interface.** `efab.bom`: `Component`, `BOMLine` (`total_cost`), `BOMResult`, `BOMGenerator.generate(components, board_quantity=1)`, `to_csv`, `to_json`. `efab.drc`: `Severity`, `DRCViolation`, `DRCResult` (`error_count`, `warning_count`, `passed`), `TraceSegment`, `Via`, `Pad`, `PCBDesign`, `DRCRules`, `DRCEngine.run(design)`. `efab.gerber`: `GerberLayer`, `ApertureDefinition`, `GerberStats`, `ManufacturingPackage`, `PackageValidationResult`, `GerberParser.parse(content, layer=None)`, `ManufacturingValidator(layer_count=2).validate(package)`.
- **Internal structure.** `DRCEngine.run` calls four checks: `_check_trace_widths`, `_check_via_dimensions`, `_check_pad_clearances`, `_check_via_annular_rings`; the module docstring lists more checks than these four, and names IPC-2221B and IPC-7351B. `DRCRules` holds fixed millimetre limits. `ManufacturingValidator` selects `REQUIRED_LAYERS_2L` or `REQUIRED_LAYERS_4L`.
- **Dependencies.** Python standard library only (`pyproject.toml` `dependencies = []`).
- **Tests.** `tests/test_bom_gerber.py` (34) and `tests/test_drc.py` (18); `ci.yml` enforces 100 % line coverage of `efab` through `.coveragerc`. Coverage is not evidence of rule correctness against the named standards (not verified).
- **Design placement.** Advisory only, never V0 to V4 evidence (ADR-203 decision 6); placement is OD-5 (gap SO-1).

```mermaid
classDiagram
  class BOMGenerator {
    +generate(components, board_quantity) BOMResult
    +to_csv(result) str
    +to_json(result) str
  }
  class DRCEngine {
    +rules DRCRules
    +run(design) DRCResult
  }
  class GerberParser {
    +parse(content, layer) GerberStats
  }
  class ManufacturingValidator {
    +layer_count int
    +validate(package) PackageValidationResult
  }
  BOMGenerator --> BOMResult
  DRCEngine --> PCBDesign
  DRCEngine --> DRCResult
  ManufacturingValidator --> GerberParser
  ManufacturingValidator --> ManufacturingPackage
```

### S14 CAD helpers and simulations

- **Path.** `scripts/kicad-erc-check.py`, `scripts/gerber-fab-readiness.py`, `scripts/run-ecad-simulations.py`, `scripts/md-to-pdf.py`, `samples/eos_reference_board.kicad_pcb`, `tests/simulation/test_ecad_product_simulations.py`, `.github/workflows/ecad-simulation.yml`.
- **Responsibility.** Structural checks and readiness reports for KiCad schematics, power-budget simulation runs for ePhysicalAI-PCB-Hardware-Designs products, and datasheet conversion to PDF, all run from this repository.
- **Public interface.** `kicad-erc-check.py` (`check_schematic`), `gerber-fab-readiness.py` (`fab_readiness`), `md-to-pdf.py` (`convert`; falls back to copying the Markdown) are called from `unified-build.yml` job `build-hardware`. `run-ecad-simulations.py [--ecad-root DIR] [--division NAME] [--github-summary]` with `DIVISIONS` (15 division keys), `run_sim` (60 s timeout per script), `discover_sims`, `print_github_summary`. `ecad-simulation.yml` jobs `inline-simulation`, `real-file-simulation` (checks out ePhysicalAI-PCB-Hardware-Designs) and `simulation-summary`, cron `0 2 * * *`.
- **Internal structure.** With a hardware checkout, `run-ecad-simulations.py` executes each `<division>/<product>/simulation/power_budget_sim.py`; without one it runs `tests/simulation/test_ecad_product_simulations.py`, whose docstring says it embeds the simulation logic so that it can run without the hardware repository.
- **Dependencies.** ePhysicalAI-PCB-Hardware-Designs layout and scripts; optional `markdown` and `weasyprint`.
- **Tests.** `tests/simulation/test_ecad_product_simulations.py` (2 test functions, generated per product).
- **Design placement.** None: OD-5 covers only the `efab` toolkit; hardware simulation belongs to the Simulation/HIL and Board clusters (gap CD-8).

### S15 Content checks

- **Path.** `scripts/check-product-canon.py`, `.github/workflows/check-canon.yml`, `scripts/validate-extension-manifest.py`.
- **Responsibility.** Fail on retired product names and old counts in Markdown and HTML; check a browser-extension `manifest.json`.
- **Public interface.** `python scripts/check-product-canon.py` (exit 0 or 1; lists `FORBIDDEN`, `EXPECTED_AT_LEAST_ONCE`; functions `is_excluded`, `iter_files`, `main`); `check-canon.yml` job `validate` on Markdown and HTML changes. `python3 scripts/validate-extension-manifest.py [manifest.json]` (`main`).
- **Internal structure.** The canon script's docstring says it is the "same script as the other org repos" kept in sync by hand; its `FORBIDDEN` messages state canonical counts (for example "canonical is 13"). No workflow calls `validate-extension-manifest.py`; `scripts/validate_ecosystem.py` explains in its docstring that the two scripts validate different files.
- **Dependencies.** Python standard library.
- **Tests.** None for the canon script; `tests/unit/test_ecosystem.py` refers to the extension validator.
- **Design placement.** None (gap CD-10).

### S16 Test suite and harness

- **Path.** `tests/`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `pyproject.toml` (`[tool.pytest.ini_options]`).
- **Responsibility.** Hold the repository's tests and the rules for running and counting them.
- **Public interface.** Markers `unit`, `functional`, `e2e`, `smoke`, `regression`, `performance` (the comment lists `integration`, `acceptance`, `security` and `ui` as deliberately unregistered); `python3 run_all_tests.py` runs `tests/unit`, `tests/functional`, `tests/performance` and `tests/simulation`; `.coveragerc` `fail_under = 100`, `branch = True`; `codecov.yml` project and patch targets 100 %.
- **Internal structure.** Real tests: `tests/test_bom_gerber.py`, `tests/test_drc.py`, `tests/test_component_manifest.py`, `tests/test_smoke.py`, `tests/unit/test_ecosystem.py`, `tests/unit/test_kev_scan.py`, `tests/unit/test_kev_gate_workflow.py`, `tests/unit/test_mvp_pipeline.py`, `tests/simulation/test_ecad_product_simulations.py`. Placeholders with one test function each and no repository import: `tests/unit/test_unit_core.py`, `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py` (gap CD-7).
- **Dependencies.** pytest, pytest-cov, pytest-benchmark, PyYAML (`pyproject.toml` `dev` extra).
- **Design placement.** ADR-208; EI28.

### S17 Packaging and container

- **Path.** `pyproject.toml`, `package.json`, `Dockerfile`.
- **Responsibility.** Package `efab` as a wheel; expose npm scripts; define a container image.
- **Public interface.** `pyproject.toml`: project `efab` 1.0.0, `requires-python >=3.10`, packages `["efab"]`, extras `dev` and `docs`, no console scripts. `package.json`: scripts `discover`, `discover:dry`, `validate`, `stats`, `release-docs`, `test`; `engines.node >=18.0.0`; no dependencies. `Dockerfile`: stages `base` (`python:3.12-slim`), `test-runner` and `production` (`CMD ["python3", "-m", "ebuild"]`).
- **Internal structure.** The `ci.yml` jobs `build` and `release` run `python -m build`; no workflow builds the container.
- **Dependencies.** setuptools 68 or later and wheel.
- **Tests.** None for packaging.
- **Design placement.** One version source per component (EC07; gap DG-2); the container has no role ([#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74)).

### S18 Agent and process documents

- **Path.** `.ai/` (ten role files), `AGENTS.md`, `CLAUDE.md`, `MEMORY.md`, `HANDOFF.md`, `ORCHESTRATION.md`, `MODES.md`, `TASKS.md`, `QUALITY.md`, `TESTING.md`, `VERIFY.md`, `SECURITY-STANDARDS.md`.
- **Responsibility.** Working rules for contributors and coding agents: roles, modes, handoff, verification states, standards and a task ledger.
- **Public interface.** Documents only. `VERIFY.md` defines `PASS`, `FAIL`, `NOT RUN`, `UNKNOWN`; `TASKS.md` lists T-001 to T-007; `MEMORY.md` records no decisions yet.
- **Internal structure.** Most files carry the header `generated: eos-ai-scaffold`.
- **Dependencies.** None.
- **Design placement.** Register V1034 (owners EoStudio, `.github`, ebuild); ADR-205 decision 9. They grant no release or signing authority.

### S19 Repository documentation

- **Path.** `README.md`, `BUILD_GUIDE.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff`, `LICENSE`, `llms.txt`, `llms-full.txt`, `docs/architecture.md`, `docs/roadmap.md`, `docs/token-scope-runbook.md`, `docs/wiki/` (six pages), `docs/screenshots/` (seven PNG files), `docs/videos/efab_marketing.mp4`.
- **Responsibility.** Describe the repository to people and tools; record the profile roadmap and design notes.
- **Public interface.** Documents only. The README sections "On the name", "Stack profiles", "Fork support" and "Status" are cited throughout this set.
- **Internal structure.** The wiki was generated from commit `666292d` and defers to the source tree ([`docs/wiki/Home.md`](../wiki/Home.md)). Reconciliation of each design document is in the [README](README.md#repository-local-adrs-and-design-documents).
- **Dependencies.** None.
- **Design placement.** EI16 (claims), EI17 (documents), EI18 (large media; gap DF-6).

## Current state

- The inventory, the profile, the component contract and the org-wide CI are the composer's core. The `efab` toolkit, the CAD helper scripts, the content checks and the MVP pipeline are not composition functions.
- `scripts/discover.mjs` hard-codes `const ORG = 'embeddedos-org'`, while `unified-build.yml` resolves the organisation at run time from `manifest-config.json` (`scripts/resolve-org.mjs`); the README notes this ([`README.md`](../../README.md), "Fork support").
- The `discover` job in `unified-build.yml` computes `matrix_firmware`, `matrix_python` and `matrix_web` outputs, but the build jobs use fixed repository lists written in the workflow (for example `build-firmware` lists `eos, eBoot, eAI, eosllm, ebuild, eNI`). `build-matrix.json` has a single `repos` list and no per-toolchain keys.
- `tests/eai-edge/smoke_test.py` uses an in-process mock eNI provider, a `socketpair` loopback for eIPC and an eAI agent stub; importing the real `eai`, `eipc` and `eni` Python packages is optional and their absence is printed as "not present (ok)".
- The component manifest validator rejects unknown top-level fields and enforces a closed permission vocabulary (`schemas/component-v1.md`, "Why each rule is there"; `scripts/validate_component_manifest.py`).
- `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py` and `tests/unit/test_unit_core.py` assert literal values and do not import repository code.

## Target state (v10.2.1)

- The composer's components are the inventory (or a derived view of the OD-1 inventory), stack locks and profiles, the component and stack contracts (EC07, EC08), integrated test execution, release records and the maintenance ledger (EC12) (ADR-203, ADR-210, [architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership)).
- A `stack.lock` and per-release `release.json` extend the efab Profile format; the record binds exact commits, digests, target roles, boot images, models, policies, schemas, migrations and evidence references (EC08; [architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes)).
- Superproject pins are generated from the profile manifest, or checked against it in `ci.yml` (OD-2 mechanism; ADR-203 verification table).
- New profiles are recipes in this composer, not forks or repositories: `developer-stack` (or `devkit`, OD-8), `native-import`, `physicalai-design`, `virtual-device`, `physical-device`, `device-gateway` and `smart-monitor` ([architecture.md §6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#6-from-component-source-to-a-qualified-stack)).
- The `efab` toolkit moves, stays labelled advisory, or is retired under OD-5; the stable pin format is kept in every case.
- Conformance execution stays in this repository until independent consumers need a separate release cadence ([architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership)).
- Portal stack pages are generated from this repository's manifests; the proposed generator owner is the embeddedos-stack maintainers, confirmed with OD-7 ([architecture.md §7](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#7-developer-and-website-experience); EI11b).
- Every subsystem has a design home. The MVP pipeline (S12), the CAD helpers and simulations (S14) and the content checks (S15) are moved to their domain owners, retired, or placed by an organisation decision that names their stage and owner (gaps CD-8 to CD-10; OD-5 for `efab`).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| CD-1 | No stack lock or release record component exists; the only EC08 artifact is a profile manifest with tag pins and no commit SHAs, digests, boot images, migrations or evidence references | `manifests/eai-edge.yml` (`rev: v0.1.0` per repository); no `stack.lock` or `release.json` in the tree | ADR-203 decision 1; EC08 minimum semantics | EI01 |
| CD-2 | The superproject does not read the profile manifest and its pins disagree with it, although its comment says the defaults match | `superproject/eai-edge/CMakeLists.txt` ("defaults match manifests/eai-edge.yml", `EFAB_PIN_* "v3.0.0"`); `manifests/eai-edge.yml` (`rev: v0.1.0`) | OD-2; ADR-203 verification table | EI01 |
| CD-3 | The unified-build matrix is not taken from the inventory: computed matrix outputs are unused and per-job repository lists are fixed in the workflow, including names not in `ecosystem.json` (`eosllm`, `www.embeddedos.org`) | `.github/workflows/unified-build.yml` (`discover` outputs; `build-firmware`, `build-python`, `build-web` matrices); `build-matrix.json` (`repos` only) | EI01 acceptance ("matrix taken from the inventory") | EI01 |
| CD-4 | The profile smoke test is mock-only, yet the README says it "drives the assembled stack end to end" and catches "ABI breaks, missing symbols, wire-format drift"; that behaviour is not verified | `tests/eai-edge/smoke_test.py` (`stage_eni_mock`, `socketpair` loopback, `stage_eai_agent_stub`, "not present (ok)"); [`README.md`](../../README.md) "Stack profiles" | ADR-208 decision 3 (unavailable is never a pass); ADR-208 decision 6 | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| CD-5 | No maintenance ledger component or schema | No ledger file or schema in the tree | ADR-210 decisions 1 and 6; EC12 | EI12 |
| CD-6 | No portal page generator; the profile's `homepage` points at a page maintained elsewhere | `manifests/eai-edge.yml` (`homepage: https://embeddedos-org.github.io/stacks/eai-edge.html`); no script under `scripts/` references `stacks/` | [architecture.md §7](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#7-developer-and-website-experience); ADR-203 ratification (portals) | EI11b |
| CD-7 | Four test modules carry `unit`, `functional`, `e2e` or `performance` markers but assert literals and exercise no repository code, so those markers do not evidence the behaviour their names describe | `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py`, `tests/unit/test_unit_core.py` | ADR-208 decision 6 (claims follow evidence) | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| CD-8 | The composer holds hardware-domain code that OD-5 does not cover: CAD structural checks, fabrication-readiness reports and power-budget simulation runs for ePhysicalAI-PCB-Hardware-Designs products, including a test module that embeds copies of the hardware repository's simulation logic so it can run without that repository. The catalog row for the composer requires "no duplicate code", ADR-203 decision 7 asks for pinned references instead of copies, and OD-5 asks only where the `efab` toolkit goes | `scripts/kicad-erc-check.py`, `scripts/gerber-fab-readiness.py`, `scripts/run-ecad-simulations.py`, `tests/simulation/test_ecad_product_simulations.py` (docstring "embed the simulation logic directly"), `.github/workflows/ecad-simulation.yml`, `unified-build.yml` job `build-hardware` | Catalog cluster Specifications/composer ("no duplicate code"); clusters Board, memory, storage and Simulation/HIL (hardware and EoSim owners); ADR-203 decisions 6 and 7; ADR-206; OD-5 | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| CD-9 | The MVP pipeline has no place in the design: no end-to-end stage, profile, qualification lane or backlog item names a cross-repository run from hardware golden cases through ebuild, eNI and MuJoCo, and the inputs it reads from other repositories (the ePhysicalAI-PCB-Hardware-Designs golden case file and joint scripts, the `eni run-fw` effector trace) have no contract-index row; EC03 lists only ebuild as a consumer of hardware validation data, and EI29 does not list these interfaces | `scripts/mvp_pipeline.py` (`stage_ecad` reads `datasets/cad/robotic_joint_001/validation/golden/cases.json` from an ePhysicalAI-PCB-Hardware-Designs checkout; `stage_neural` parses `[effector]` lines from `eni run-fw`); `docs/mvp.md`; contract index rows EC03 and EC06; EI29 acceptance list | Stage 6 integrated tests; ADR-208; EC03; EC06; EI29 | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| CD-10 | Two content checks have no home in the design: an organisation-wide product-name canon check that its own docstring says is copied by hand into other repositories and that states canonical counts no design document defines, and a browser-extension manifest validator that no workflow runs | `scripts/check-product-canon.py` (docstring "Same script as the other org repos"; `FORBIDDEN` messages "canonical is 13"); `.github/workflows/check-canon.yml`; `scripts/validate-extension-manifest.py` | Register V1032 (public claims, owner `.github` and portals); EI16; EI33 (unplaced tooling list does not include these) | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
