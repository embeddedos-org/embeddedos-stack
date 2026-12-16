# embeddedos-stack: System overview

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Purpose and scope

embeddedos-stack decides which embeddedos-org components are built together, at which versions, for which named use case. In the organisation design it is the single composer (ADR-203): it owns stack locks, recipes and profiles, integrated test execution and the maintenance and support record, while every component still builds and releases without it ([end-to-end flow stage 6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md#stage-6-composition-embeddedos-stack-locks-and-profiles)).

At bf799e0 the repository holds five kinds of content, all cited in [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md):

1. An organisation repository inventory: `ecosystem.json`, `build-matrix.json`, `manifest-config.json` and the scripts that refresh and validate them (`scripts/discover.mjs`, `scripts/validate-schema.mjs`, `scripts/validate_ecosystem.py`).
2. Stack profiles: one profile, `manifests/eai-edge.yml` (eNI, eIPC and eAI), with a CMake FetchContent superproject in `superproject/eai-edge/CMakeLists.txt` and a structural smoke test in `tests/eai-edge/smoke_test.py`.
3. The component manifest specification `components.embeddedos.org/v1` (`schemas/component-v1.md`), its validator (`scripts/validate_component_manifest.py`) and one worked example (`manifests/enet-wifi.yml`).
4. Organisation-wide build, test and release orchestration: `.github/workflows/unified-build.yml` and the local scripts `scripts/build-all.sh`, `scripts/sync.sh` and `scripts/release-all.sh`.
5. Non-composition code: the legacy `efab` PCB toolkit (`efab/bom.py`, `efab/drc.py`, `efab/gerber.py`), CAD helper scripts, a CISA KEV scanner (`scripts/kev_scan.py`) and a cross-repository MVP pipeline (`scripts/mvp_pipeline.py`).

The [README subsystem coverage table](README.md#subsystem-coverage) splits these into 19 subsystems (S1 to S19), each described in [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md#subsystem-detail). Three of them have no home in the organisation design: the MVP pipeline, the CAD helpers and simulations, and the content checks (gaps CD-8 to CD-10).

## Out of scope

- Product implementation. ADR-203 decision 1 says the composer contains no product implementation (target); the legacy `efab` toolkit stays, advisory only, until OD-5 decides where it goes.
- Building a single component. That is ebuild's job; the earlier architecture note says the same ([`docs/architecture.md`](../architecture.md), "What eFab is not responsible for").
- Per-component release tagging. Each component repository tags its own releases ([`docs/architecture.md`](../architecture.md)); see gap SO-4 for a script that does otherwise.
- Release signing. The composer may pin tested combinations and record profiles and support, but must never sign artifacts or override component owners' releases ([end-to-end flow authority table](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md#cross-stage-authority-and-credential-separation)).
- Hardware validation evidence. `efab` output is never V0 to V4 evidence (ADR-203 decision 6).
- Contract payload schemas owned by other domains (ADR-203 decision 3).

## Context diagram

```mermaid
flowchart LR
  subgraph org["embeddedos-org (outside this repository)"]
    eni["eNI"]
    eipc["eIPC"]
    eai["eAI"]
    repos["Other component repositories"]
    ebuild["ebuild"]
    dotgithub[".github (org design, contract index, reusable workflows)"]
    portals["embeddedos-org.github.io and www.embeddedos.org"]
  end
  subgraph stack["embeddedos-stack"]
    inv["Inventory (ecosystem.json, build-matrix.json)"]
    prof["Profile manifests (manifests/*.yml)"]
    sup["Superproject (superproject/eai-edge)"]
    ub["unified-build.yml"]
    efab["efab toolkit (legacy, advisory)"]
  end
  gh["GitHub REST API"] -->|"repository metadata"| inv
  prof -->|"pins (tags)"| sup
  eni --> sup
  eipc --> sup
  eai --> sup
  inv --> ub
  repos -->|"checkout at master"| ub
  ub -->|"GitHub Release"| rel["Releases of embeddedos-stack"]
  kev["CISA KEV CSV feed"] --> ub
  dotgithub -->|"linked-issue-policy.yml (pinned by SHA)"| stack
  prof -.->|"target: stack.lock (EC08)"| ebuild
  prof -.->|"target: generated pages"| portals
```

Dashed arrows are target state.

## Deployment or build targets

| Target | What is produced | Where defined | Evidence at bf799e0 |
| --- | --- | --- | --- |
| `efab` Python wheel and sdist | `efab-1.0.0` package (standard library only) | `pyproject.toml`; `ci.yml` jobs `build` and `release` | `ci.yml` builds the wheel and uploads it with 7-day retention; tag pushes create a GitHub Release from `ci.yml` |
| Organisation-wide release | GitHub Release of this repository bundling artifacts built from other repositories, plus `ecosystem.json`, `build-matrix.json`, `manifest-config.json` | `.github/workflows/unified-build.yml` job `release` | Recent `unified-build.yml` runs on `master` concluded `failure` (`gh run list`, 2026-12-12 to 2026-12-15); audit ID ES-02 |
| eai-edge superproject | CMake build of eNI, eIPC and eAI with target `eai_edge` and CTest `eai_edge.smoke` | `superproject/eai-edge/CMakeLists.txt` | No workflow configures or builds it (no reference to `superproject/` in `.github/workflows/`) |
| Container image | `test-runner` and `production` stages | `Dockerfile` | No workflow builds it; see gap SO-6 |

No host or device runtime target exists: the composer ships no code that runs on an EoS device.

## Current state

- The repository describes itself as "the repository that lists the projects of the embeddedos-org GitHub organization, pins component versions into named stack profiles, and drives the org-wide build, test and release workflows" ([`README.md`](../../README.md)).
- `ecosystem.json` lists 29 projects (`totalRepos: 29`, `lastUpdated: 2026-12-13`); `node scripts/validate-schema.mjs` reported "ecosystem.json is valid (29 projects, 0 errors)" when run on 2026-12-15. `build-matrix.json` lists 26 repositories and excludes `.github`, `embeddedos-org` and `embeddedos-stack`.
- One profile, eai-edge, exists (`manifests/eai-edge.yml`, `version: 0.1.0`); the roadmap lists five more as planned ([`docs/roadmap.md`](../roadmap.md)).
- The superproject's `EFAB_PIN_*` defaults are `v3.0.0` while the manifest pins `v0.1.0` (`superproject/eai-edge/CMakeLists.txt`, `manifests/eai-edge.yml`); the README records the disagreement ([`README.md`](../../README.md), "Status").
- Six workflow files exist: `ci.yml`, `unified-build.yml`, `ecad-simulation.yml`, `check-canon.yml`, `sync-release-branch.yml` and `linked-issue.yml` (`.github/workflows/`).
- `pytest tests/` collects 194 tests (run locally on 2026-12-15 with `--collect-only`); the `ci.yml` selection (`--ignore=tests/performance`) passed 193 tests locally on Python 3.13 on macOS on the same date. This is a local observation, not CI evidence.
- Audited maturity: Alpha.

## Target state (v10.2.1)

- **One composer.** embeddedos-stack selects and pins exact component commits and artifact digests in `stack.lock` and a per-release `release.json` (names proposed; ADR-203 decision 1; EC08). No other repository holds a competing runtime component pin.
- **One inventory.** The organisation inventory is chosen under OD-1; the other lists are derived from it or validated against it, with an owner field and a `scheduled.yml` drift check against `gh repo list` (33 repositories on 2026-12-15) (EI01).
- **One pin authority for eai-edge** after OD-2, with the other value generated from it and a `ci.yml` job that checks agreement, builds the superproject and runs a collected smoke test (EI01; ADR-203 verification table).
- **Green composer pipeline** inside the allowlisted workflow files, with a matrix taken from the inventory and releases that carry checksums, SBOM and provenance (EI01; ADR-203 decision 5; EI18).
- **EnviroSense profiles** (`virtual-device`, `physical-device`, `device-gateway`) as recipes in this composer (ADR-209 ratification consequence; EI08), blocked on OD-6 for hardware choices and OD-8 for the `developer-stack` versus `devkit` naming.
- **Maintenance ledger** (EC12) opened at G0 and kept in this repository next to the stack records (ADR-210 decision 6; EI12).
- **Evidence-derived portal pages** generated from this repository's manifests, linking to `embeddedos-stack/blob/master` ([architecture.md §7](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#7-developer-and-website-experience); EI11b).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| SO-1 | The repository ships non-composition code (the `efab` toolkit, CAD helper scripts) while its own documents say it owns no source; `efab` outputs carry no advisory label | `efab/bom.py`, `efab/drc.py`, `efab/gerber.py`; [`docs/architecture.md`](../architecture.md) ("It owns no source"); `SECURITY.md` ("ships no product code of its own"); `superproject/eai-edge/CMakeLists.txt` comment ("eFab is a manifest, not a product"); no "advisory" text under `efab/` | ADR-203 decisions 1 and 6; OD-5 | EI01 |
| SO-2 | `docs/kev-gate.md` calls this repository private in several dated entries; the repository is public | `docs/kev-gate.md` (for example "spending-limit block on this private repo"); `gh api repos/embeddedos-org/embeddedos-stack` returns `"private": false` | Adoption map key action "Correct private wording"; EI01 acceptance (record that the composer is public) | EI01 |
| SO-3 | The eai-edge superproject has no CI build target, so the "known good targets" and the roadmap's "Shipped" status rest on no CI evidence in this repository | `manifests/eai-edge.yml` (`known_good_targets`, "Adding a target requires green CI on that target"); [`docs/roadmap.md`](../roadmap.md) (graduation criterion 4, eai-edge "Shipped"); no workflow references `superproject/` | ADR-203 verification table; ADR-208 decision 6 | EI01 |
| SO-4 | `scripts/release-all.sh` creates one shared tag on the `master` head of every listed repository that declares a `releaseTarget`, which conflicts with the design rule that components release independently and the composer does not force one version on every repository | `scripts/release-all.sh`; `CHANGELOG.md` ("synchronized production release across all 18 EmbeddedOS-org repos") | End-to-end flow stage 6 "Do not" row; [architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership); ADR-203 | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| SO-5 | No EnviroSense profile exists; the only profile is eai-edge | `manifests/` holds only `eai-edge.yml` and `enet-wifi.yml` | ADR-209 ratification consequence; EI08; OD-6; OD-8 | EI08 |
| SO-6 | The `Dockerfile` `production` stage runs `python3 -m ebuild`, and no `ebuild` module exists in this repository; the file appears to be inherited from ebuild | `Dockerfile` (header "ebuild/eFab Dockerfile", `CMD ["python3", "-m", "ebuild"]`); `pyproject.toml` packages only `efab` | ADR-203 decision 1 (composer scope) | [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
