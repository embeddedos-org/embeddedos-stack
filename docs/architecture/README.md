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
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | Inventory, profiles, component manifest contract, org-wide build, KEV gate, MVP pipeline, legacy `efab` toolkit |
| [DATA-FLOW.md](DATA-FLOW.md) | `ecosystem.json`, `build-matrix.json`, profile manifests, component manifests, CI artifacts, SBOM and evidence records |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Python, Node, CMake and GitHub Actions dependencies, organisation repositories consumed and consuming, licences |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Entry points, discovery, unified build, superproject, release flow, end-to-end stages |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Exit codes, pass, fail, blocked and not-run semantics (ADR-208), timeouts, recovery |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, trust boundaries (ADR-207), signing authority (ADR-205), supply-chain controls |

## Organisation ADRs

The adoption map lists ADR-203, ADR-209 and ADR-210 for ratification (R) and ADR-204, ADR-206 and ADR-208 for reference (ref). The composition ADRs (ADR-203, ADR-209, ADR-210) are ratified in this repository. No `decisions/` directory exists at bf799e0, so no ratification or reference record exists yet. The adoption issue [embeddedos-stack#70](https://github.com/embeddedos-org/embeddedos-stack/issues/70) lists one `decisions/RATIFY-ADR-2nn.md` file per ADR.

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

## Repository-local ADRs

None. No `decisions/` or `docs/adr/` directory exists at bf799e0. [`docs/architecture.md`](../architecture.md) is an earlier architecture note (profile lifecycle, "why a manifest, not a merged repo") and points to a discussion thread for its rationale; it is not an ADR record. Per the adoption map notes, this repository records ratifications in `decisions/`.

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
6. Run `npx -y markdownlint-cli2 "docs/architecture/*.md"` before you push.

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [embeddedos-stack#74](https://github.com/embeddedos-org/embeddedos-stack/issues/74) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the same pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| RD-1 | No ADR log and no ratification or reference records for ADR-203, ADR-209, ADR-210, ADR-204, ADR-206 and ADR-208 | No `decisions/` or `docs/adr/` directory at bf799e0 | Adoption map row; ADR-203, ADR-209, ADR-210 ratification tables | EI17; [embeddedos-stack#70](https://github.com/embeddedos-org/embeddedos-stack/issues/70) |
| RD-2 | No CODEOWNERS file, so no named owner or backup for any component of this repository | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at bf799e0 | ADR-210 decision 5; OD-7 | EI12 |
| RD-3 | Nothing in this repository references, validates or versions the contract index that EI02 makes its maintainers responsible for; `schemas/` holds only `component-v1.md` | `schemas/component-v1.md` is the only file under `schemas/` | ADR-203 decision 2; EI02; OD-4 | EI02 |
