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
| Repository process | `.github/workflows/linked-issue.yml`, `.github/workflows/sync-release-branch.yml`, `.github/dependabot.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `.ai/` | Linked-issue policy (reusable workflow from `.github`), rolling `release` branch, Dependabot for GitHub Actions, agent role descriptions | TBD (OD-7) |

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
