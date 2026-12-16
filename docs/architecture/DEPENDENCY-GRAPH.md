# embeddedos-stack: Dependency graph

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Build and runtime dependencies

### Python

| Dependency | Version constraint | Where pinned | Used by |
| --- | --- | --- | --- |
| Python | `>=3.10` | `pyproject.toml` `requires-python` | `efab`, scripts, tests |
| setuptools, wheel | `setuptools>=68`, `wheel` unpinned | `pyproject.toml` `[build-system]` | Wheel build |
| Runtime dependencies of `efab` | none (standard library only) | `pyproject.toml` `dependencies = []` | `efab/` |
| pytest, pytest-cov, pytest-benchmark, mypy, ruff, pyyaml | unpinned | `pyproject.toml` `dev` extra | Tests, lint, type check, `scripts/validate_component_manifest.py` |
| markdown, weasyprint | unpinned, optional | `pyproject.toml` `docs` extra | `scripts/md-to-pdf.py` (falls back to copying Markdown when absent) |
| mujoco, pillow, embeddedos-ebuild, embeddedos-eosim | unpinned; ebuild and EoSim from Git default branch | [`docs/mvp.md`](../mvp.md) install commands | `scripts/mvp_pipeline.py` |
| CI Python versions | 3.11, 3.12, 3.13 | `.github/workflows/ci.yml` matrix | `ci.yml` test job |

### Node.js

| Dependency | Version constraint | Where pinned | Used by |
| --- | --- | --- | --- |
| Node.js | `>=18.0.0` | `package.json` `engines` | `scripts/*.mjs` |
| npm packages | none (`"dependencies": {}`) | `package.json` | n/a |
| CI Node version | 22 | `.github/workflows/unified-build.yml` `env.NODE_VERSION`; `manifest-config.json` `node_version` | `unified-build.yml` |

### CMake superproject

| Dependency | Version constraint | Where pinned | Used by |
| --- | --- | --- | --- |
| CMake | `3.20` minimum | `superproject/eai-edge/CMakeLists.txt` | Superproject |
| eNI, eIPC, eAI | Tag `v3.0.0` by default, overridable | `superproject/eai-edge/CMakeLists.txt` (`EFAB_PIN_*`, `GIT_SHALLOW TRUE`) | FetchContent |
| eNI, eIPC, eAI (profile record) | Tag `v0.1.0` | `manifests/eai-edge.yml` `repos[].rev` | Documentation of the profile; not read by CMake |
| Python 3 interpreter | any found by `find_package(Python3)` | `superproject/eai-edge/CMakeLists.txt` | CTest `eai_edge.smoke` |

### GitHub Actions and CI tools

| Dependency | Reference used | Where pinned |
| --- | --- | --- |
| `actions/checkout`, `actions/upload-artifact`, `actions/download-artifact`, `actions/setup-node` | `@v4` | `.github/workflows/*.yml` |
| `actions/setup-python`, `actions/setup-go` | `@v5` | `.github/workflows/*.yml` |
| `actions/setup-java`, `codecov/codecov-action` | `@v4` | `.github/workflows/unified-build.yml`, `.github/workflows/ci.yml` |
| `actions/github-script` | `@v7` | `.github/workflows/unified-build.yml` |
| `anchore/sbom-action` | `@v0` | `.github/workflows/unified-build.yml` |
| `softprops/action-gh-release` | `@v2` | `.github/workflows/unified-build.yml`, `.github/workflows/ci.yml` |
| `peter-evans/create-pull-request` | `@v8` | `.github/workflows/unified-build.yml` |
| `android-actions/setup-android` | `@v3` | `.github/workflows/unified-build.yml` |
| `embeddedos-org/.github` `linked-issue-policy.yml` | commit `9c70a2440f2cfca5551523fc0a18d7e77bf31ab3` | `.github/workflows/linked-issue.yml` |
| Go | `1.22` | `.github/workflows/unified-build.yml` `env.GO_VERSION` |
| Ubuntu packages (cmake, gcc-arm-none-eabi, ninja-build, lcov, gcovr and others) | distribution version at run time | `apt-get install` steps in `.github/workflows/unified-build.yml` |
| Container base image | `python:3.12-slim` | `Dockerfile` |

Dependabot is configured for the `github-actions` ecosystem only; the pip, npm, Go and Docker entries are commented out (`.github/dependabot.yml`).

### External services

| Service | Used by | Purpose |
| --- | --- | --- |
| GitHub REST API | `scripts/discover.mjs`, `scripts/generate-release-docs.mjs`, `scripts/release-all.sh`, `scripts/validate_ecosystem.py` (through `gh`) | Repository metadata, commit SHAs, tags |
| CISA KEV CSV feed | `scripts/kev_scan.py` | Known Exploited Vulnerabilities catalog |
| Codecov | `.github/workflows/ci.yml` | Coverage upload (`fail_ci_if_error: false`) |

### Vendored and embedded components

No third-party source tree, submodule or lockfile is committed at bf799e0 (`git ls-files` holds no `vendor/`, `third_party/`, `node_modules/`, `.gitmodules`, `package-lock.json` or `poetry.lock`). Three things are embedded copies or samples rather than dependencies, and are named here so that the dependency picture is complete:

| Embedded item | What it copies | Path | Note |
| --- | --- | --- | --- |
| Inline power-budget simulations | Simulation logic of ePhysicalAI-PCB-Hardware-Designs products, embedded so the suite runs without that repository | `tests/simulation/test_ecad_product_simulations.py` | Duplicate of hardware-domain code (gap CD-8 in [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md)) |
| Product-name canon list | The organisation-wide forbidden-name list, kept in sync by hand with other repositories | `scripts/check-product-canon.py` | No single source (gap CD-10) |
| Reference board | A KiCad board file used as sample input | `samples/eos_reference_board.kicad_pcb` | Sample data; no build depends on it |

### Exact organisation repositories built by `unified-build.yml`

| Job | Repositories | Ref |
| --- | --- | --- |
| `build-firmware` | eos, eBoot, eAI, eosllm, ebuild, eNI | `master` |
| `build-python` | eDB, EoSim, EoStudio, eVera | `master` |
| `build-go` | eIPC | `master` |
| `build-web` | eApps, `www.embeddedos.org`, eOffice | `master` |
| `build-hardware` | ePhysicalAI-PCB-Hardware-Designs | `master` |
| `build-health-firmware`, `build-healthkey-app` | eos-health | `main` |
| `build-mobile` | EoSim, eVera | `master` |
| `build-browser-extension` | eBrowser, eVera | `master` |
| `build-vscode-extension`, `build-electron-desktop` | eVera | `master` |
| `build-simulation` | EoSim, eNI | `master` |

Each checkout uses `${{ needs.discover.outputs.source_org }}/<repo>` (`.github/workflows/unified-build.yml`). `eosllm` is the historical name of eLLM ([crosswalk](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/crosswalk.md)); `ecosystem.json` lists eLLM, not eosllm (gap CD-3).

## Organisation repositories consumed and consuming

| Direction | Repository | How | Evidence |
| --- | --- | --- | --- |
| Consumed | eNI, eIPC, eAI | Fetched by the eai-edge superproject | `superproject/eai-edge/CMakeLists.txt` |
| Consumed | Repositories in the unified-build job lists (for example eos, eBoot, eAI, ebuild, eNI, eDB, EoSim, EoStudio, eVera, eApps, eOffice, eBrowser) | Checked out at `master` and built in CI | `.github/workflows/unified-build.yml` |
| Consumed | Every repository listed in `ecosystem.json` | Cloned and built locally; tagged by `release-all.sh` | `scripts/build-all.sh`, `scripts/sync.sh`, `scripts/release-all.sh` |
| Consumed | ePhysicalAI-PCB-Hardware-Designs | Power-budget simulations and MVP golden case | `scripts/run-ecad-simulations.py`, `.github/workflows/ecad-simulation.yml`, `scripts/mvp_pipeline.py` |
| Consumed | ebuild, EoSim, eNI | MVP pipeline stages | [`docs/mvp.md`](../mvp.md) |
| Consumed | `.github` | Reusable linked-issue policy; Dependabot template; release-branch template | `.github/workflows/linked-issue.yml`, `.github/dependabot.yml`, `.github/workflows/sync-release-branch.yml` (header comment) |
| Consuming (claimed) | ebuild | The profile header says `ebuild --profile eai-edge` treats the file as an `ebuild repos` manifest; not verified in this repository | `manifests/eai-edge.yml` header |
| Consuming (target) | ebuild, portals, release reviewers | `stack.lock` (EC08); generated stack pages; release records | Contract index EC08; EI11b |
| Consuming (target) | Release reviewers, Foundation governance | Maintenance ledger (EC12) | Contract index EC12; ADR-210 |

## Dependency diagram

```mermaid
flowchart LR
  subgraph stack["embeddedos-stack"]
    efab["efab (stdlib only)"]
    scripts["scripts/*.mjs (Node 18+, no npm deps)"]
    py["scripts/*.py (Python 3.10+)"]
    sup["superproject/eai-edge (CMake 3.20+)"]
    wf[".github/workflows"]
  end
  sup -->|"tag v3.0.0 default"| eni["eNI"]
  sup --> eipc["eIPC"]
  sup --> eai["eAI"]
  wf -->|"checkout ref master"| comps["Listed component repositories"]
  wf -->|"pinned by SHA"| dg[".github linked-issue-policy.yml"]
  wf --> actions["Third-party actions (tag references)"]
  py --> cisa["CISA KEV CSV"]
  scripts --> ghapi["GitHub REST API"]
  py -->|"mvp_pipeline.py"| hw["ePhysicalAI-PCB-Hardware-Designs, ebuild, EoSim, eNI"]
  stack -.->|"target: stack.lock (EC08)"| ebuild["ebuild"]
  stack -.->|"target: generated pages"| portals["Portals"]
```

## Licence notes

- The repository is MIT licensed (`LICENSE`, `pyproject.toml`, `package.json`, `CITATION.cff`).
- `docs/manifest.json` declares `license: Apache-2.0`; see [DATA-FLOW.md](DATA-FLOW.md) gap DF-5.
- The superproject fetches eNI, eIPC and eAI under their own licences; the profile records `license: MIT` for the profile itself (`manifests/eai-edge.yml` `metadata.license`), not for the fetched components.
- A component manifest must list `compliance.licenses` to pass the publication gate (`scripts/validate_component_manifest.py`).
- Release assets built from other repositories by `unified-build.yml` carry those repositories' licences; no licence inventory is attached to the release at bf799e0 (not verified beyond the release job's file list).

## Current state

- `efab` has no runtime dependencies; development tools are unpinned (`pyproject.toml`).
- The Node scripts use only built-in modules (`package.json` has no dependencies), and no lockfile is committed.
- Component versions appear in two places that disagree: the profile pins tags `v0.1.0` and the superproject defaults to `v3.0.0`.
- Organisation repositories are consumed at their default-branch heads in CI and local orchestration, not at pinned commits (`.github/workflows/unified-build.yml`, `scripts/build-all.sh`).
- No consumer of this repository's manifests is verified at bf799e0.
- The repository reports several version numbers: `package.json` and `pyproject.toml` say `1.0.0`, `CITATION.cff` says `3.0.0`, the superproject `project()` says `3.0.0`, `CHANGELOG.md` tops out at `3.0.1`, the highest tag is `v3.0.1` (`git tag`), and the GitHub release marked "Latest" is `v1.6.0` (`gh release list`, 2026-12-15).

## Target state (v10.2.1)

- Consumers use pinned references with digests, not vendored copies or branch heads (ADR-203 decision 7); ebuild consumes composer locks with commit SHAs and digests (EI01; EB:B03).
- Superproject pins are generated from, or checked against, the single pin authority chosen under OD-2.
- Supply-chain dependencies follow EB:B13: reuse the shared `reusable-sbom` and `reusable-kev-scan` workflows with one KEV owner, pin actions by commit SHA, and use hashed lockfiles.
- One version source per component (EC07 "single version source"), and package versions are not reset to architecture document numbers ([architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership)).
- Components still build and release without the composer; the composer never becomes a build dependency of a component (end-to-end flow stage 6).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| DG-1 | Two disagreeing pin sources for eai-edge | `manifests/eai-edge.yml` (`v0.1.0`); `superproject/eai-edge/CMakeLists.txt` (`v3.0.0`) | OD-2; EC08 | EI01 |
| DG-2 | Several disagreeing version sources for the repository itself | `package.json`, `pyproject.toml` (`1.0.0`); `CITATION.cff`, superproject `project()` (`3.0.0`); `CHANGELOG.md` (`3.0.1`); release marked Latest `v1.6.0` | EC07 single version source; EI01 composer pipeline acceptance | EI01 |
| DG-3 | This repository runs its own KEV scanner beside the shared `reusable-kev-scan` workflow; one KEV owner is still to be chosen | `scripts/kev_scan.py` header ("Mirrors the matching logic of the org's reusable workflow"); `.github/workflows/unified-build.yml` job `kev-gate` | [architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes) CI rules; EB:B13 | EB:B13 |
| DG-4 | The claimed ebuild consumer (`ebuild --profile eai-edge`) is not verified from this repository, and the organisation design states the option does not exist in ebuild | `manifests/eai-edge.yml` header; [architecture.md §3.2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#32-adapter-boundary-and-compatibility) | ADR-203 decision 7; EB:B03 | EI01 |
