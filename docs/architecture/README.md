# embeddedos-stack: Architecture document set

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

This directory is the architecture document set for embeddedos-stack, written to the organisation [architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md). The [adoption map](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/adoption-map.md) assigns embeddedos-stack the **full set** and asks it to start an ADR log, because it has none today (EI17). The adoption map names no section of the organisation architecture as a seed for this repository; the closest design sources are [architecture.md §6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#6-from-component-source-to-a-qualified-stack) and [end-to-end flow stage 6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md#stage-6-composition-embeddedos-stack-locks-and-profiles), and this set uses them for every "Target state (v10.2.1)" section.

Every "Current state" section describes only what `master` holds at commit bf799e0 and cites repository paths. Every "Target state (v10.2.1)" section describes what the organisation design asks of embeddedos-stack and cites the ADR, contract (EC), backlog item (EB:Bnn or EInn) or open decision (OD-n) it comes from. Nothing in this set claims that embeddedos-stack, any profile it declares or any component it lists is compliant, certified, production ready, qualified or supported.

## Role in the ecosystem

embeddedos-stack is the **composer** (adoption map role: "component locks, profiles, coherent release records"). Under ADR-203 it is the single place that selects and pins exact component versions into named stack profiles; ebuild executes builds and does not choose component versions. It belongs to the "EoS Ecosystem" product family in [architecture.md §1.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#11-product-families-and-responsibility). It is not a runtime layer (L1 to L10) and not an ebuild engineering plane (EP0 to EP6); it works at end-to-end flow stage 6 (composition) in trust zone Z5 (engineering, CI, simulation and offline signing).

The repository was renamed from eFab in commit `e6cd0d5`, and `github.com/embeddedos-org/eFab` redirects to it ([`README.md`](../../README.md), section "On the name"). It is public with default branch `master` (checked with `gh api repos/embeddedos-org/embeddedos-stack` on 2026-12-15). The pin format `efab.embeddedos.org/v1` and the `EFAB_PIN_*` variable names are kept because the format is declared stable ([`manifests/eai-edge.yml`](../../manifests/eai-edge.yml), header comment).

```mermaid
flowchart LR
  comps["Component repositories (EC07 producers)"] --> stack["embeddedos-stack (composer)"]
  org["GitHub organisation embeddedos-org"] -->|"discover.mjs"| stack
  stack -->|"manifests/*.yml (EC08 today)"| super["superproject/eai-edge (CMake FetchContent)"]
  stack -->|"unified-build.yml"| rel["GitHub Releases of this repository"]
  stack -.->|"target: stack.lock (EC08)"| ebuild["ebuild"]
  stack -.->|"target: generated stack pages"| portals["Portals"]
  stack -.->|"target: maintenance ledger (EC12)"| gov["Release reviewers and governance"]
```

Dashed arrows are target state; they do not exist at bf799e0.

## Audited maturity

**Alpha** (Phase 1 audit, 2026-12-15, as printed in the adoption map). The adoption map prints two audit IDs for embeddedos-stack: ES-02 (the unified build has not succeeded) and ES-03 (CI fails at artifact upload because the storage quota is exhausted). Both are tracked under EI01 and EI18. The proposed maturity mapping in ADR-208 and [architecture.md §11](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#11-evidence-and-lts-across-the-ecosystem) asks an Alpha component for blocking CI on the default branch; this set records where that is not yet true (see [EXECUTION-FLOW.md](EXECUTION-FLOW.md) and [ERROR-HANDLING.md](ERROR-HANDLING.md)).

## Document index

| File | Content |
| --- | --- |
| [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) | Purpose, scope, out of scope, context diagram, build and release targets |
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | Component table, public interfaces, and one subsection per subsystem S1 to S19 (path, responsibility, interface, internal structure, dependencies, tests), with diagrams for the large ones |
| [DATA-FLOW.md](DATA-FLOW.md) | Field-level formats of `ecosystem.json`, `build-matrix.json`, profile and component manifests, `mvp-evidence.json`, CI artifacts and release notes; flow-matrix participation with required authority and negative acceptance |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Python, Node, CMake and GitHub Actions dependencies, organisation repositories consumed and consuming, licences |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Entry points, discovery, unified-build job graph, superproject, MVP pipeline, release flow, end-to-end stages, place in diagrams 05, 07 and 08 |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Exit codes, pass, fail, blocked and not-run semantics (ADR-208), timeouts, recovery |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, trust boundaries (ADR-207), signing authority (ADR-205), supply-chain controls, forbidden flows (flow F28 to flow F34) as required controls |

### Subsystem coverage

The subsystems below are taken from `git ls-files` at bf799e0. Top-level directories that hold several independent parts (`scripts/`, `.github/workflows/`, `tests/`, `docs/`) are split one level deeper. Nothing in the tree is vendored third-party source, generated build output or a lockfile (see [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md), "Vendored and embedded components"). "Design placement" says whether the organisation design gives the subsystem a home; a subsystem without one is a gap.

| # | Subsystem | Path | Where described | Design placement | Status |
| --- | --- | --- | --- | --- | --- |
| S1 | Organisation inventory data | `ecosystem.json`, `build-matrix.json`, `manifest-config.json`, `docs/manifest.json` | [COMPONENT-DESIGN.md S1](COMPONENT-DESIGN.md#s1-organisation-inventory-data); [DATA-FLOW.md](DATA-FLOW.md) | Placed: inventory authority is OD-1; EI01 | Described |
| S2 | Inventory discovery and validation | `scripts/discover.mjs`, `scripts/resolve-org.mjs`, `scripts/validate-schema.mjs`, `scripts/validate_ecosystem.py`, `scripts/stats.mjs` | [COMPONENT-DESIGN.md S2](COMPONENT-DESIGN.md#s2-inventory-discovery-and-validation); [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Placed: EI01 drift check; ADR-203 verification table | Described |
| S3 | Stack profile | `manifests/eai-edge.yml` | [COMPONENT-DESIGN.md S3](COMPONENT-DESIGN.md#s3-stack-profile) | Placed: EC08 current binding; ADR-203 decision 1 | Described |
| S4 | eai-edge superproject | `superproject/eai-edge/CMakeLists.txt` | [COMPONENT-DESIGN.md S4](COMPONENT-DESIGN.md#s4-eai-edge-superproject) | Placed: OD-2; ADR-203 verification table | Described |
| S5 | Profile smoke test | `tests/eai-edge/smoke_test.py`, `tests/test_smoke.py` | [COMPONENT-DESIGN.md S5](COMPONENT-DESIGN.md#s5-profile-smoke-test); [ERROR-HANDLING.md](ERROR-HANDLING.md) | Placed: stage 6 integrated tests | Described |
| S6 | Component manifest contract | `schemas/component-v1.md`, `scripts/validate_component_manifest.py`, `manifests/enet-wifi.yml` | [COMPONENT-DESIGN.md S6](COMPONENT-DESIGN.md#s6-component-manifest-contract); [DATA-FLOW.md](DATA-FLOW.md) | Placed: EC07; ADR-203 decision 3 | Described |
| S7 | Organisation-wide build | `.github/workflows/unified-build.yml` | [COMPONENT-DESIGN.md S7](COMPONENT-DESIGN.md#s7-organisation-wide-build); [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Placed: ADR-203 decision 5 (must fold into allowlisted files) | Described |
| S8 | Repository CI and process workflows | `.github/workflows/ci.yml`, `.github/workflows/sync-release-branch.yml`, `.github/workflows/linked-issue.yml`, `.github/dependabot.yml`, `.github/PULL_REQUEST_TEMPLATE.md` | [COMPONENT-DESIGN.md S8](COMPONENT-DESIGN.md#s8-repository-ci-and-process-workflows) | Placed: EI18; organisation workflow allowlist | Described |
| S9 | Local orchestration | `scripts/build-all.sh`, `scripts/sync.sh`, `scripts/release-all.sh` | [COMPONENT-DESIGN.md S9](COMPONENT-DESIGN.md#s9-local-orchestration) | Partly placed: the shared-tag release conflicts with stage 6 ([#73](https://github.com/embeddedos-org/embeddedos-stack/issues/73)) | Described |
| S10 | Release documentation | `scripts/generate-release-docs.mjs`, `scripts/generate-coverage-report.mjs`, `scripts/parse-coverage.py`, `scripts/parse-hardware-coverage.py`, `scripts/parse-web-coverage.mjs`, `RELEASE_TABLES.md` | [COMPONENT-DESIGN.md S10](COMPONENT-DESIGN.md#s10-release-documentation); [DATA-FLOW.md](DATA-FLOW.md) gap DF-7 | Placed: register F10 and CP12 (generated compatibility record) | Described; conflicts with CP12 (gap DF-7) |
| S11 | KEV gate | `scripts/kev_scan.py`, `docs/kev-gate.md` | [COMPONENT-DESIGN.md S11](COMPONENT-DESIGN.md#s11-kev-gate) | Placed: EB:B13 (one KEV owner still open) | Described |
| S12 | MVP pipeline | `scripts/mvp_pipeline.py`, `docs/mvp.md` | [COMPONENT-DESIGN.md S12](COMPONENT-DESIGN.md#s12-mvp-pipeline) | Not placed: no stage, profile or lane names it (gap CD-9) | Described; gap |
| S13 | Legacy `efab` toolkit | `efab/bom.py`, `efab/drc.py`, `efab/gerber.py` | [COMPONENT-DESIGN.md S13](COMPONENT-DESIGN.md#s13-legacy-efab-toolkit) | Placed as advisory only: ADR-203 decision 6; OD-5 | Described |
| S14 | CAD helpers and simulations | `scripts/kicad-erc-check.py`, `scripts/gerber-fab-readiness.py`, `scripts/run-ecad-simulations.py`, `scripts/md-to-pdf.py`, `samples/eos_reference_board.kicad_pcb`, `tests/simulation/test_ecad_product_simulations.py`, `.github/workflows/ecad-simulation.yml` | [COMPONENT-DESIGN.md S14](COMPONENT-DESIGN.md#s14-cad-helpers-and-simulations) | Not placed: OD-5 covers only `efab/` (gap CD-8) | Described; gap |
| S15 | Content checks | `scripts/check-product-canon.py`, `.github/workflows/check-canon.yml`, `scripts/validate-extension-manifest.py` | [COMPONENT-DESIGN.md S15](COMPONENT-DESIGN.md#s15-content-checks) | Not placed (gap CD-10) | Described; gap |
| S16 | Test suite and harness | `tests/`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `pyproject.toml` (`[tool.pytest.ini_options]`) | [COMPONENT-DESIGN.md S16](COMPONENT-DESIGN.md#s16-test-suite-and-harness); [ERROR-HANDLING.md](ERROR-HANDLING.md) | Placed: ADR-208; EI28 | Described |
| S17 | Packaging and container | `pyproject.toml`, `package.json`, `Dockerfile` | [COMPONENT-DESIGN.md S17](COMPONENT-DESIGN.md#s17-packaging-and-container); [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Placed for `efab` packaging only; the container has no role ([#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74)) | Described |
| S18 | Agent and process documents | `.ai/`, `AGENTS.md`, `CLAUDE.md`, `MEMORY.md`, `HANDOFF.md`, `ORCHESTRATION.md`, `MODES.md`, `TASKS.md`, `QUALITY.md`, `TESTING.md`, `VERIFY.md`, `SECURITY-STANDARDS.md` | [COMPONENT-DESIGN.md S18](COMPONENT-DESIGN.md#s18-agent-and-process-documents) | Placed: register V1034; ADR-205 decision 9 | Described |
| S19 | Repository documentation | `README.md`, `BUILD_GUIDE.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff`, `LICENSE`, `llms.txt`, `llms-full.txt`, `docs/architecture.md`, `docs/roadmap.md`, `docs/token-scope-runbook.md`, `docs/wiki/`, `docs/screenshots/`, `docs/videos/` | [COMPONENT-DESIGN.md S19](COMPONENT-DESIGN.md#s19-repository-documentation); reconciliation in "Repository-local ADRs and design documents" below | Placed: EI16 (claims), EI17 (documents) | Described |

## Design-flow traceability

This table traces embeddedos-stack to the v10.2.1 design flow material in `embeddedos-org/.github` `docs/ecosystem/`: the [component catalog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/component-catalog.md), the [capability register](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/capability-register.md), the [flow matrix](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/flow-matrix.csv), the ecosystem diagrams, the [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md) stages and the [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv). Register entries are written by their register ID (for example F09 eDeps); flow-matrix flows are written "flow Fnn". Register owner text sometimes says "stack" or "stack release" without a repository name; this table treats those as embeddedos-stack, following [architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership) ("Composer: stack locks, recipes, integrated release and support records, conformance execution") and the [crosswalk](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/crosswalk.md) (eFab and eos-stack are embeddedos-stack). Register entries in which "stack" means a network or protocol stack (A01, A03, A04, A09, H06, S2-58) and G05 eCompositor are not this repository and are left out.

| Design element | Kind | Responsibility the design gives embeddedos-stack | Status | Evidence or reason |
| --- | --- | --- | --- | --- |
| Specifications/composer | Catalog cluster | "contracts/locks -> exact profile/release ledger"; acceptance "version/migration, tests, ownership, no duplicate code" (shared with the contract and schema home, OD-4) | Partial | Profile and component contract exist (`manifests/eai-edge.yml`, `schemas/component-v1.md`); no lock, release ledger, migration record or owner file; duplicate hardware simulation code (gap CD-8) |
| Build/SDK/CI | Catalog cluster | None by name (ebuild, `.github`, EoStudio); the composer's org-wide build is placed by ADR-203 decision 5 | Not applicable (cluster); org-wide build partial | `.github/workflows/unified-build.yml` (see S7) |
| Support/retirement | Catalog cluster | Support record kept by the composer (ADR-210 decision 6; EC12) | Not implemented | No ledger file or schema in the tree (gap CD-5) |
| Board, memory, storage; Simulation/HIL | Catalog clusters | None; these belong to ePhysicalAI-PCB-Hardware-Designs, eos and EoSim | Not applicable, but the repository holds CAD checks and simulation copies | `efab/`, `scripts/run-ecad-simulations.py`, `tests/simulation/test_ecad_product_simulations.py` (gap CD-8) |
| F09 eDeps | Register (owner "ebuild + stack lockfile", G0) | Exact revisions and licence metadata; dependency closure without floating branches | Partial | Tag pins in `manifests/eai-edge.yml`; branch heads in `.github/workflows/unified-build.yml` (`ref: master`) and `scripts/build-all.sh` (gap DF-2) |
| F10 eRelease | Register ("stack composition + release engineering", G4) | Compatibility record, support channel, immutable release manifest; promotion gated on evidence | Not implemented | `scripts/generate-release-docs.mjs` writes a fixed compatibility matrix, not a record derived from evidence (gap DF-7); no `release.json` |
| F11 eRepro | Register ("ebuild + stack", G4) | Second engineer rebuilds from pinned inputs | Not implemented | No pinned lock to rebuild from (gap CD-1) |
| F04 eArtifact | Register ("ebuild/stack; external artifact store", G4) | Store exact binary, provenance and digest; retrieve and verify an archived release | Not implemented | Workflow artifacts kept 3 to 7 days (`retention-days` in `.github/workflows/unified-build.yml`); no digest or provenance file (gap DF-4) |
| B09 eFirmwareHub | Register ("ebuild/stack release; signed artifact store", G4) | Retrieve an exact authenticated firmware artifact | Not implemented | `unified-build.yml` job `release` zips firmware artifacts with no digest or signature reference |
| F02 eCD | Register ("ebuild + stack release + eFleet", G4) | Promote a reviewed immutable artifact through evaluation and authorised release | Not implemented | Two release paths with no review step (`.github/workflows/ci.yml` job `release`, `.github/workflows/unified-build.yml` job `release`; gap EF-5) |
| L03 eCompat | Register ("eos-specs + stack compatibility manifest", G0) | Reject incompatible hardware, firmware, model and policy combinations; approved migration path | Not implemented | `known_good_targets` in `manifests/eai-edge.yml` is a list with no compatibility rules or migration record |
| CP02, CP12 | Register (owner "eos-specs + relevant implementation owner"; refs F10, L03) | Version compatibility framework; release compatibility matrix generated from pinned artifacts and target evidence | Not implemented | Fixed matrix in `scripts/generate-release-docs.mjs` and `RELEASE_TABLES.md` (gap DF-7) |
| K06 eCompliance | Register (".github/stack evidence ledger; eSec", G7) | Export scoped requirement, test and support evidence; no certification from documents alone | Not implemented | No evidence ledger; `mvp-evidence.json` is a local file (`scripts/mvp_pipeline.py`) |
| V1036 | Register ("embeddedos-stack/support", G7 and G8) | LTS-qualified release migration and the seven lifecycle drills | Not implemented | No drill, migration or ledger file; EI12 holds the ledger |
| V1030 | Register ("support/release") | Configuration-specific LTS and succession; the record lives in the composer ledger (ADR-210 decision 6) | Not implemented | As V1036 |
| V1002 | Register ("technical steering", G0) | Single schema and composer authorities; no duplicate source | Partial | Composer identity resolved (ADR-203); three inventories and two pin sources remain (gaps DF-1, DG-1) |
| B01 eRegistry, S2-01, S2-52 | Register ("eFleet device registry (local prototype in stack)") | A local device registry prototype; whether "stack" means this repository is not stated | Not implemented; placement unclear | Nothing in the tree (gap RD-6) |
| S2-02, S2-22, S2-26, S2-27, S2-28, S2-30, S2-36 | Register (source B aggregates) | Inherit F02, F04, F09, B09 and K06 above | As their canonical entries | `canonical_refs` in `baseline/capability-register.json` |
| C09 eVuln, F05 eSBOM | Register (owners `.github` and ebuild) | None by name; the repository runs its own SBOM and KEV scan | Not applicable (owner elsewhere); duplicate scanner | `scripts/kev_scan.py`; `unified-build.yml` job `kev-gate` (gap DG-3, EB:B13) |
| V1034 | Register (EoStudio, `.github`, ebuild) | Agent work and release authority; no self-approval | Not applicable (owner elsewhere); the repository carries agent role files | `.ai/`, `AGENTS.md` (S18) |
| flow F24 | Flow matrix (Z5 CI to Z5 independent signer) | Produce integrated release candidates through reviewed release intake | Not implemented | No signer intake; see [DATA-FLOW.md](DATA-FLOW.md) "Flow-matrix participation" |
| flow F25 | Flow matrix (signer to Z6 artifact service) | None directly; the release record references its result (EC08) | Not applicable | Signer's flow (ADR-205 decision 1) |
| flow F19, flow F22 | Flow matrix (to Z4 updated; Z6 fleet desired state) | None directly; the stack lock and profile are the compatible set these flows install or request | Not implemented (indirect) | No stack lock (gap CD-1) |
| flow F31 | Flow matrix, forbidden | Deny CI and coding-agent identities any production signing key | Partial: no signing exists; no negative test | No workflow step references a key or signing tool (`.github/workflows/`); see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| flow F28 to flow F30, flow F32 to flow F34 | Flow matrix, forbidden | No code path here; a recorded profile must not admit a component that breaks them (ADR-207 decision 9) | Not applicable to code; profile admission not implemented | No admission field in `manifests/eai-edge.yml` (gap SA-2) |
| flow F01 to flow F18, flow F20, flow F21, flow F23, flow F26, flow F27 | Flow matrix | None: runtime flows in zones Z0 to Z4 and Z6 | Not applicable | The repository ships no device, gateway or fleet code |
| `diagrams/00-end-to-end-flow.mmd` node S6 | Diagram | "6 Composition: embeddedos-stack locks and profiles", entered from EV "integrated stack scope" | Partial | Profile exists; no lock; no receipts consumed |
| `diagrams/01-ecosystem.mmd` node COMP | Diagram | "embeddedos-stack composer: exact component locks" feeding EB (ebuild) | Not implemented | No lock; the claimed `ebuild --profile` consumer is not verified (gap DG-4) |
| `diagrams/02-ownership-and-dependencies.mmd` node LOCK | Diagram | "embeddedos-stack composer: pins exact versions" into BUILD; ADR edge "composition ADRs ratified" | Partial; ratification not started | Tag pins only; no `decisions/` (gap RD-1) |
| `diagrams/03-adoption-journeys.mmd` node REL | Diagram | "Qualified profile + signed release when eligible" | Not implemented | No qualified profile or signed release |
| `diagrams/05-build-dag.mmd` nodes RES and LOCK | Diagram | Supplies the exact lock to RES; holds the published "exact compatibility record" | Not implemented | See [EXECUTION-FLOW.md](EXECUTION-FLOW.md) "Place in the build DAG, update loop and qualification lanes" |
| `diagrams/07-update-feedback.mmd` nodes PLAN and COMMIT | Diagram | New lock after a change; "Confirm compatible set + maintenance ledger EI12" | Not implemented | No lock, no ledger |
| `diagrams/08-qualification-lanes.mmd` nodes E0, G6, E4 | Diagram | G0 inventory (EI01); G6 `ci.yml:superproject` (architecture.md §12 gate table); G7 and G8 drills and ledger | Not implemented | No superproject job; no drills |
| `diagrams/04-hardware-authorization.mmd` node PREVIEW | Diagram | `efab` and CAD helper output stays outside GATE, like a preview (ADR-203 decision 6) | Partial: rule documented in the design only | No advisory label in `efab/` (gap SO-1) |
| `diagrams/06-runtime.mmd`, `diagrams/09-storage-and-silicon.mmd` | Diagram | None | Not applicable | No runtime or storage code |
| `baseline/diagrams/07-engineering.mmd` node L; `baseline/diagrams/08-gates.mmd` G7, G8; `baseline/diagrams/05-update.mmd` state Compatible | Diagram | "Approved release and support ledger"; maintainability and funded LTS; compatible set at update time | Not implemented | No ledger, drills or compatible-set record |
| `baseline/diagrams/01` to `04`, `06` | Diagram | None | Not applicable | Runtime, hardware, storage and control diagrams |
| Stage 1 Intent and discovery | End-to-end stage | Portal pages generated from embeddedos-stack data | Not implemented | No generator (gap CD-6) |
| Stage 2 Engineering plan | End-to-end stage | Stack lock as an input to the ebuild plan (EC08) | Not implemented | No lock |
| Stage 6 Composition | End-to-end stage | Owner: locks, recipes, profiles, integrated tests, support record | Partial | S3 to S6 exist; see [EXECUTION-FLOW.md](EXECUTION-FLOW.md) |
| Stage 7 Release | End-to-end stage | Integrated releases | Partial | `unified-build.yml` job `release`; no release record |
| Stage 9 Deploy | End-to-end stage | Profile; profile-level deployment tests in `ci.yml` or `scheduled.yml` | Not implemented | No deployment test |
| Stage 11 Update and recovery | End-to-end stage | Compatible sets and migrations | Not implemented | No migration record |
| Stage 12 Feedback and change | End-to-end stage | Support ledger | Not implemented | No ledger |
| Stages 3, 4, 5, 8, 10 | End-to-end stage | None | Not applicable, except that `scripts/mvp_pipeline.py` reaches into stages 3 to 5 informally (gap CD-9) | Hardware, build, verification, factory and operation belong to other owners |
| EC06 Test receipt | Contract | Consumer | Not implemented | No receipt consumed; `mvp-evidence.json` is not EC06-shaped (gap DF-4) |
| EC07 Component release | Contract | Consumer; schema home (ADR-203 decision 3) | Partial | `schemas/component-v1.md`, `scripts/validate_component_manifest.py` (gap DF-3) |
| EC08 Stack lock and coherent release | Contract | Producer and authority | Partial | `manifests/eai-edge.yml` (gaps CD-1, DG-1) |
| EC12 Maintenance and support record | Contract | Producer with maintainers | Not implemented | Nothing in the tree (gap CD-5) |
| EC03 Hardware validation and authorization | Contract | None (consumer is ebuild) | Not applicable; `scripts/mvp_pipeline.py` reads hardware golden cases outside any contract (gap CD-9) | `scripts/mvp_pipeline.py` (`stage_ecad`) |
| EC01, EC02, EC04, EC05, EC09 to EC11, EC13 to EC19 | Contract | None | Not applicable | Not produced or consumed in the tree |

## Organisation ADRs

The adoption map lists ADR-203, ADR-209 and ADR-210 for ratification (R) and ADR-204, ADR-206 and ADR-208 for reference (ref). The composition ADRs (ADR-203, ADR-209, ADR-210) are to be ratified in this repository; none is ratified yet. No `decisions/` directory exists at bf799e0, so no ratification or reference record exists yet. The adoption issue [embeddedos-stack#70](https://github.com/embeddedos-org/embeddedos-stack/issues/70) lists one `decisions/RATIFY-ADR-2nn.md` file per ADR.

| ADR | Relation | Ratification status at bf799e0 |
| --- | --- | --- |
| [ADR-203](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-203-one-composer-one-contract-index-domain-owned-schemas.md) One composer, one contract index, domain-owned schemas | Ratify | Not started |
| [ADR-209](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-209-envirosense-first-reference-product.md) EnviroSense is the first reference product | Ratify | Not started |
| [ADR-210](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-210-maintenance-records-now-support-declaration-later.md) Maintenance records now, support declaration later | Ratify | Not started |
| [ADR-204](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-204-two-entry-journeys-and-three-release-scopes.md) Two entry journeys and three release scopes | Reference | Not started |
| [ADR-206](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-206-hardware-silicon-and-low-level-homes.md) Hardware, silicon and low-level homes | Reference | Not started |
| [ADR-208](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-208-typed-evidence-per-target-operation-and-artifact.md) Typed evidence per exact target, operation and artifact | Reference | Not started |

ADR-205 (separate authorities) and ADR-207 (trust zones) are not listed for this repository in the adoption map; this set cites them where the composer sits inside their authority and zone tables.

## Contracts produced and consumed

Rows are taken from the [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv) where embeddedos-stack is a producer or a consumer.

| Contract | Role | Current binding named by the index | State at bf799e0 |
| --- | --- | --- | --- |
| EC06 Test receipt | Consumer | none; EoSim test receipts are not implemented | No receipt is consumed. The repository writes its own non-EC06 evidence file from `scripts/mvp_pipeline.py` |
| EC07 Component release | Consumer (authority: each producer) | `schemas/component-v1.md` (`components.embeddedos.org/v1`), existing | Specification, validator and one example exist (`schemas/component-v1.md`, `scripts/validate_component_manifest.py`, `manifests/enet-wifi.yml`) |
| EC08 Stack lock and coherent release | Producer and authority | `manifests/eai-edge.yml` (`efab.embeddedos.org/v1`), existing; pin authority is OD-2 | One profile exists; pins are tags, not commits or digests; no `stack.lock` or `release.json` |
| EC12 Maintenance and support record | Producer (with maintainers) | `.github` `baseline/contracts/release-support-draft.json`, draft | Nothing in this repository |

Under EI02 the embeddedos-stack maintainers are also the maintainers of the contract index for EC01 to EC18. The index is published in `embeddedos-org/.github` `docs/ecosystem/contracts/` until OD-4 names a permanent home; one OD-4 option is `embeddedos-stack/schemas`.

## Backlog items owned

| Item | Title | Ownership | GitHub issue |
| --- | --- | --- | --- |
| EI01 | Authoritative repo/stack identity and aliases | Primary (with `.github`, embeddedos-org) | [embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66) |
| EI02 | Cross-repository contract index and namespaced IDs | Primary | [embeddedos-stack#67](https://github.com/embeddedos-org/embeddedos-stack/issues/67) |
| EI08 | Reference EnviroSense profile and coherent deployment | Primary (with eos, ebuild, EoSim) | [embeddedos-stack#68](https://github.com/embeddedos-org/embeddedos-stack/issues/68) |
| EI12 | Funded maintenance and migration ledger | Primary | [embeddedos-stack#69](https://github.com/embeddedos-org/embeddedos-stack/issues/69) |
| EI17 | Architecture doc set wave 1 | Co-owner | [ebuild#571](https://github.com/embeddedos-org/ebuild/issues/571) |
| EI18 | Evidence store and CI hygiene | Co-owner | [.github#58](https://github.com/embeddedos-org/.github/issues/58) |

Related open issues in this repository: [#63](https://github.com/embeddedos-org/embeddedos-stack/issues/63) (consolidate CI workflows into the allowlisted files and gate PR CI on approval) and [#51](https://github.com/embeddedos-org/embeddedos-stack/issues/51) (placeholder test and regenerated manifest).

## Repository-local ADRs and design documents

No repository-local ADR exists: there is no `decisions/` or `docs/adr/` directory at bf799e0, and the decision table in [`MEMORY.md`](../../MEMORY.md) reads "None recorded yet". Per the adoption map notes, this repository records ratifications in `decisions/`.

Every design or specification document in the tree is reconciled with this set below. "Agrees" means the set repeats or refines it; "superseded" means the set and the organisation design replace it; "conflict" means it disagrees with an organisation ADR or design rule, which is recorded as a gap.

| Document | What it decides or describes | Reconciliation | Where in this set |
| --- | --- | --- | --- |
| [`docs/architecture.md`](../architecture.md) | eFab sits above ebuild; owns recipes, not source; profile lifecycle (propose, pin, build, verify, document, release); why a manifest and not a merged repository | Agrees on the ebuild split, the manifest-not-merged-repository rationale and per-component tagging (ADR-203 decisions 1 and 7; stage 6 "Do not fork recipes"). Superseded on the release step (a minor bump of eFab is replaced by `stack.lock` and `release.json`, EC08) and on "owns no source" and "canonical 13 product repos" (the tree ships `efab/`; ADR-203 counts 33 repositories) | [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) gap SO-1; [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) "Extension points" |
| [`docs/roadmap.md`](../roadmap.md) | Six recipes (eai-edge shipped; embedded-core, smart-edge, devkit, appsuite, full-system planned), five graduation criteria, cadence; a hardware-only profile out of scope | Conflict: it lists no EnviroSense profile although ADR-209 makes EnviroSense the first reference product, omits the profiles in [architecture.md §6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#6-from-component-source-to-a-qualified-stack), and rules out a hardware-only profile while the design adds `physicalai-design`. The graduation criteria agree with the design's starting promotion rule | Gap RD-5 |
| [`schemas/component-v1.md`](../../schemas/component-v1.md) | `components.embeddedos.org/v1`: eight facets, closed permission set, publication gate; cites the "v2.0 master design §10.1" | Agrees with ADR-203 decision 3 (component manifests are owned here) and is the EC07 current binding. Partial against EC07 minimum semantics. Its design source, Master Design v2.0, is listed with a supersession note in the organisation source inventory ([architecture.md §16](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#16-source-references-and-package-guide)) | [DATA-FLOW.md](DATA-FLOW.md) gap DF-3 |
| [`docs/mvp.md`](../mvp.md) | Five-stage cross-repository MVP run with PASS, FAIL and BLOCKED | Agrees with ADR-208 decision 3 per stage (BLOCKED is never a pass). Not placed by the design (gap CD-9) | [COMPONENT-DESIGN.md S12](COMPONENT-DESIGN.md#s12-mvp-pipeline) |
| [`docs/kev-gate.md`](../kev-gate.md) | What a green KEV gate shows and does not show; exit codes; dated catalog checks | Agrees with ADR-208 (a gate that compared nothing is not a pass). Its "private repo" wording conflicts with the public repository (gap SO-2); one KEV owner is still open (EB:B13). This set makes no compliance claim from the gate | [COMPONENT-DESIGN.md S11](COMPONENT-DESIGN.md#s11-kev-gate) |
| [`docs/token-scope-runbook.md`](../token-scope-runbook.md) | Decision support for issue [#26](https://github.com/embeddedos-org/embeddedos-stack/issues/26) (checkout of a private repository in `unified-build.yml`) | Agrees; a runbook, not a decision | [EXECUTION-FLOW.md](EXECUTION-FLOW.md) |
| [`BUILD_GUIDE.md`](../../BUILD_GUIDE.md) | Prerequisites and building every component from the manifest | Superseded where it builds components at branch heads; the design builds from pinned locks (ADR-203 decision 7) | [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) |
| [`RELEASE_TABLES.md`](../../RELEASE_TABLES.md) | Hand-written coverage, binary and platform tables appended to every unified release | Conflict with register CP12 and F10 (compatibility record generated from pinned artifacts and evidence) and ADR-208 decision 6 | [DATA-FLOW.md](DATA-FLOW.md) gap DF-7 |
| [`ORCHESTRATION.md`](../../ORCHESTRATION.md), [`MODES.md`](../../MODES.md), [`VERIFY.md`](../../VERIFY.md), [`TESTING.md`](../../TESTING.md), [`QUALITY.md`](../../QUALITY.md), [`SECURITY-STANDARDS.md`](../../SECURITY-STANDARDS.md), [`HANDOFF.md`](../../HANDOFF.md), [`TASKS.md`](../../TASKS.md), [`.ai/`](../../.ai/architect.md) | Agent workflow, verification states (`PASS`, `FAIL`, `NOT RUN`, `UNKNOWN`), test and quality standards (header `generated: eos-ai-scaffold`) | Agree with ADR-208 decision 3 (not run is not a pass) and ADR-205 decision 9 (roles grant no release authority). `TASKS.md` T-007 is stale (smoke test is collected) | [COMPONENT-DESIGN.md S18](COMPONENT-DESIGN.md#s18-agent-and-process-documents); [EXECUTION-FLOW.md](EXECUTION-FLOW.md) gap EF-7 |
| [`docs/wiki/`](../wiki/Home.md) | Navigation layer generated from an older commit (`666292d`); says the source tree wins | Agrees; superseded by this set for architecture | [COMPONENT-DESIGN.md S19](COMPONENT-DESIGN.md#s19-repository-documentation) |

## Organisation design

- Package: <https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem>
- End-to-end flow: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md>
- Adoption issue: <https://github.com/embeddedos-org/embeddedos-stack/issues/70>
- Backlog issues: [EI01](https://github.com/embeddedos-org/embeddedos-stack/issues/66), [EI02](https://github.com/embeddedos-org/embeddedos-stack/issues/67), [EI08](https://github.com/embeddedos-org/embeddedos-stack/issues/68), [EI12](https://github.com/embeddedos-org/embeddedos-stack/issues/69), [EI17](https://github.com/embeddedos-org/ebuild/issues/571), [EI18](https://github.com/embeddedos-org/.github/issues/58)

## How to keep the set current

1. When a change alters a path, workflow, manifest field or profile cited here, update the affected file in the same pull request.
2. Update the "Last verified against" line in every file you re-verify, with the short commit SHA of `master`.
3. When an ADR record lands in `decisions/`, update the ADR table above.
4. When a gap is closed, remove its row from the file's Gaps table and cite the evidence (test, CI job, release or document) in the "Current state" section.
5. Keep [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) free of security findings; those go to private security advisories (EI15).
6. When a subsystem is added, moved or removed, update the subsystem coverage table and its COMPONENT-DESIGN subsection; when the organisation design changes a register owner, flow or contract row that names this repository, update the design-flow traceability table.
7. Run `npx -y markdownlint-cli2 "docs/architecture/*.md"` before you push.

## Current state

At bf799e0 the repository holds one stack profile (`manifests/eai-edge.yml`), the component manifest specification and validator (`schemas/component-v1.md`, `scripts/validate_component_manifest.py`), three organisation inventory files (`ecosystem.json`, `build-matrix.json`, `manifest-config.json`) and an organisation-wide build workflow (`.github/workflows/unified-build.yml`). It has no stack lock, release record, support ledger or `decisions/` directory. Its existing design documents are reconciled in "Repository-local ADRs and design documents" above.

## Target state (v10.2.1)

- `decisions/RATIFY-ADR-203.md`, `RATIFY-ADR-209.md` and `RATIFY-ADR-210.md`, plus reference records for ADR-204, ADR-206 and ADR-208, per the adoption map and adoption issue [#70](https://github.com/embeddedos-org/embeddedos-stack/issues/70).
- The composer produces EC08 stack locks and release records and the EC12 support record (ADR-203, ADR-210; EI08, EI12).
- One organisation inventory authority, with the other inventories derived from it (OD-1, EI01).
- Each design-flow traceability row that reads "partial" or "not implemented" reaches its design acceptance or is moved by a design decision.

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the same pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml). The second pass (design-flow traceability, rules 8 and 9 of the template) added gaps RD-4 to RD-6, CD-8 to CD-10 and DF-7, and ERRGAP-7, which falls under EI28. Gaps found in the second pass (2026-12-16, design-flow traceability) are in the "Second pass" section of [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74); those whose fix belongs in the organisation design are tracked there by EI36 to EI40 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml) or by open decisions OD-13 to OD-16 ([open decisions](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/open-decisions.md)).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| RD-1 | No ADR log and no ratification or reference records for ADR-203, ADR-209, ADR-210, ADR-204, ADR-206 and ADR-208 | No `decisions/` or `docs/adr/` directory at bf799e0 | Adoption map row; ADR-203, ADR-209, ADR-210 ratification tables | EI17; [embeddedos-stack#70](https://github.com/embeddedos-org/embeddedos-stack/issues/70) |
| RD-2 | No CODEOWNERS file, so no named owner or backup for any component of this repository | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at bf799e0 | ADR-210 decision 5; OD-7 | EI12 |
| RD-3 | Nothing in this repository references, validates or versions the contract index that EI02 makes its maintainers responsible for; `schemas/` holds only `component-v1.md` | `schemas/component-v1.md` is the only file under `schemas/` | ADR-203 decision 2; EI02; OD-4 | EI02 |
| RD-4 | The capability register names the composer ("stack", "stack lockfile", "stack release", "stack composition", "stack compatibility manifest", "stack evidence ledger", "embeddedos-stack/support") as owner or co-owner of F09, F10, F11, F04, B09, F02, L03, K06 and V1036, but no backlog item allocates these entries and nothing in this repository implements them; the backlog cites no register ID for this repository | `baseline/capability-register.json` (owner fields of the listed IDs); `backlog/ecosystem-backlog.yaml` (no `F09`, `F10`, `F11`, `L03`, `K06`, `V1036` reference); no lock, compatibility manifest or ledger in the tree | Catalog cluster Specifications/composer; rule 8 of the architecture template; EI02 acceptance "Map v10 IDs" is the nearest item and names no allocation | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| RD-5 | `docs/roadmap.md` is not reconciled with the design's profile plan: no EnviroSense profile (ADR-209), none of the profiles in architecture.md §6 (`developer-stack`, `native-import`, `physicalai-design`, `virtual-device`, `physical-device`, `device-gateway`, `smart-monitor`), and a hardware-only profile declared out of scope while the design adds `physicalai-design` | [`docs/roadmap.md`](../roadmap.md) (profile table and "Out of scope"); [architecture.md §6](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#6-from-component-source-to-a-qualified-stack) | ADR-209; ADR-203 (recipes in this composer); OD-8 covers only `devkit` | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
| RD-6 | Register entry B01 eRegistry (and the source-B aggregates S2-01 and S2-52) gives a "local prototype in stack" to the composer side, and architecture.md §2 keeps fleet lifecycle in "eos services plus embeddedos-stack records", but no design text says what that record is, which flow (flow F22 or another) it feeds, or which backlog item builds it; nothing in this repository implements it | `baseline/capability-register.json` (B01 owner "eFleet device registry (local prototype in stack)"); [architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#2-repository-and-artifact-ownership) (fleet lifecycle); no registry file in the tree | Register B01; crosswalk row eFleet (deferred) | tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) |
