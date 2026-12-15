# embeddedos-stack: Security architecture

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

This document describes assets, trust boundaries, the controls that exist and the controls the organisation design requires. Open security findings are tracked through private security advisories (backlog item EI15); this document does not describe them.

## Assets

| Asset | Why it matters | Where it lives |
| --- | --- | --- |
| Stack profile pins | They decide which component versions are built together; their integrity is the composer's core value | `manifests/eai-edge.yml`; `superproject/eai-edge/CMakeLists.txt` (`EFAB_PIN_*`) |
| Organisation inventory | Drives which repositories are built, synced and tagged | `ecosystem.json`, `build-matrix.json`, `manifest-config.json` |
| Component manifest contract | Defines what a component may declare, including its permissions | `schemas/component-v1.md`, `scripts/validate_component_manifest.py` |
| CI credentials | Workflow tokens and repository secrets used by the composer's workflows and release scripts | Values are held by GitHub, not in the repository |
| Release assets and notes | Downstream users download them from this repository's releases | GitHub Releases; `.github/workflows/unified-build.yml` and `.github/workflows/ci.yml` jobs `release` |
| Rolling `release` branch | Points at the latest released tag | `.github/workflows/sync-release-branch.yml` |
| SBOM and KEV results | Input to the supply-chain gate | `.github/workflows/unified-build.yml` jobs `kev-gate` and `coverage-summary`; `scripts/kev_scan.py` |
| Target: `stack.lock`, `release.json`, maintenance ledger | Will bind exact commits, digests, evidence and support terms (EC08, EC12) | Not present at bf799e0 |

## Trust boundaries and zones

The whole repository sits in trust zone Z5 (engineering, CI, simulation and offline signing) under ADR-207. It ships nothing that runs in device or gateway zones Z0 to Z4, but its stack locks will describe what is installed there, so their integrity matters to those zones.

```mermaid
flowchart LR
  subgraph z5["Z5: engineering and CI"]
    subgraph repo["embeddedos-stack"]
      man["Manifests and inventory"]
      ci["Workflows (ci.yml, unified-build.yml, others)"]
    end
    contrib["Pull-request contributions"]
    comps["Component repositories and fetched sources"]
  end
  ext["External services: GitHub API, CISA KEV feed, Codecov, third-party actions"]
  rel["GitHub Releases (published output)"]
  signer["Release signer (separate authority, eSec release policy)"]
  devices["Device and gateway zones Z0 to Z4"]
  contrib -->|"boundary 1: untrusted change"| ci
  comps -->|"boundary 2: third-party source"| ci
  ext -->|"boundary 3: external data and code"| ci
  ci -->|"boundary 4: publication"| rel
  man -.->|"target: stack.lock"| signer
  signer -.->|"target: signed release record"| devices
```

| Boundary | Crossing | Design rule |
| --- | --- | --- |
| 1 Pull-request contributions into CI | PR code and manifest edits run in `ci.yml`, `unified-build.yml`, `ecad-simulation.yml`, `check-canon.yml`, `linked-issue.yml` | PR CI runs after an approving review under the `.github` approval gate and workflow guard (ADR-203 decision 5; ADR-205 decision 8) |
| 2 Component sources into builds | Other repositories checked out or fetched (`unified-build.yml`, `superproject/eai-edge/CMakeLists.txt`, `scripts/build-all.sh`) | Consumers use pinned references with digests (ADR-203 decision 7); components enter a profile only through the admission rules (ADR-207 decision 9; EI15) |
| 3 External services | GitHub REST API, CISA KEV CSV, Codecov, third-party actions | Supply-chain controls of EB:B13 |
| 4 Publication | GitHub Releases and the `release` branch | Signed artifacts and a release record from an independent signer and reviewer (ADR-205; EB:B13) |

## Identities, keys and signing (ADR-205)

- The composer's authority is to pin tested combinations and record profiles and support; it must never sign artifacts or override component owners' releases ([end-to-end flow authority table](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md#cross-stage-authority-and-credential-separation)).
- Release signing belongs to a separate signer under the eSec release policy, with an independent reviewer who is not the change author; ebuild prepares candidates and cannot self-approve (ADR-205 decision 1; [architecture.md §6.1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#61-three-release-scopes)).
- No workflow in this repository references signing keys or a signing step at bf799e0, which matches that split.
- Signing identities are never available to pull-request CI, and no new workflow file is created for signing (ADR-205 decision 8).
- No autonomous agent invokes an irreversible operation such as signing (ADR-205 decision 9). The agent role files in `.ai/` and `AGENTS.md` describe roles for contributors; they grant no release authority.

## Supply-chain controls

### Controls present today

| Control | Path |
| --- | --- |
| SBOM of this repository generated in CI | `.github/workflows/unified-build.yml` (`anchore/sbom-action` in `kev-gate` and `coverage-summary`) |
| KEV gate that fails on a catalog match and refuses to pass when either side is empty | `scripts/kev_scan.py`; [`docs/kev-gate.md`](../kev-gate.md); `tests/unit/test_kev_scan.py`; `tests/unit/test_kev_gate_workflow.py` |
| Reusable organisation workflow referenced by full commit SHA, with read-only permissions | `.github/workflows/linked-issue.yml` |
| Explicit read-only `permissions` on workflows that need no write access | `.github/workflows/check-canon.yml`, `.github/workflows/ecad-simulation.yml`, `.github/workflows/linked-issue.yml` |
| Inventory refreshes reach `master` through a pull request, not a direct push | `.github/workflows/unified-build.yml` job `update-manifest` |
| Automated update proposals for GitHub Actions | `.github/dependabot.yml` |
| Component manifests fail closed on unknown top-level fields, use a closed permission vocabulary, and need `integrity.sha256` and `compliance.licenses` to publish | `schemas/component-v1.md`; `scripts/validate_component_manifest.py`; `tests/test_component_manifest.py` |
| `efab` has no runtime dependencies | `pyproject.toml` (`dependencies = []` and comment) |
| Linked-issue policy on pull requests | `.github/workflows/linked-issue.yml` |
| Vulnerability reporting through private security advisories | `SECURITY.md` |
| Secure engineering standard for contributors | `SECURITY-STANDARDS.md` |

### Controls the design requires

These are design requirements, stated generically; they do not describe the current state of any specific code path.

| Requirement | Source |
| --- | --- |
| All lanes run only in allowlisted workflow files under the `.github` reusable workflow guard, and PR CI runs only after an approving review | ADR-203 decision 5; ADR-205 decision 8; EI18 |
| Reuse the shared `reusable-sbom` and `reusable-kev-scan` workflows with one KEV owner; pin actions by commit SHA; use hashed lockfiles | EB:B13 |
| Releases carry an artifact manifest, SBOM, provenance and checksums; signatures and evidence bindings are verified, and an unauthorised release is denied | EB:B13; EI01 |
| Stack locks pin commits and artifact digests; consumers use pinned references with digests | ADR-203 decisions 1 and 7; EC08 |
| EC08 negative tests reject mixed versions, wrong boards, stale evidence and unauthorised recovery | Contract index EC08 |
| A component with open private P0 or P1 security findings does not enter any profile until they are fixed or owner-accepted; the admission status is recorded per component | ADR-207 decision 9; EI15; EI08 acceptance |
| At least two CODEOWNERS for each repository in a profile, and a release reviewer who is not the change author | ADR-210 decision 5; OD-7 |
| Public open-project material, customer-private material, restricted vendor material and sensitive security evidence stay in separate evidence classes | [architecture.md §11](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#11-evidence-and-lts-across-the-ecosystem) |
| Security disclosure goes through private advisories; vulnerability details are never published in issues or design documents | EI15; end-to-end flow stage 12 "Do not" |

## Current state

- The repository is public (`gh api repos/embeddedos-org/embeddedos-stack`, 2026-12-15) and documents private advisory reporting in `SECURITY.md`. The advisory link in `SECURITY.md` uses the `eFab` repository URL, which redirects here.
- Supply-chain controls present today are listed above with their paths. No CODEOWNERS file exists.
- No profile admission record exists for any component.

## Target state (v10.2.1)

- The composer is the Z5 composition authority: it pins and records, and never signs (ADR-205; ADR-207).
- Every control in "Controls the design requires" is in place, with its verification job in an allowlisted workflow file (ADR-203 verification table; ADR-210 verification table; EB:B13; EI18).
- Each component in a profile has a recorded EI15 admission status before the profile passes a gate (EI08; ADR-207 decision 9).

## Gaps

Only gaps that are not security findings are listed.

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| SA-1 | No CODEOWNERS file, so the two-owner rule and an independent reviewer cannot be shown for this repository | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at bf799e0 | ADR-210 decision 5; OD-7 | EI12 |
| SA-2 | No profile admission record (EI15 status per component) exists for the eai-edge components | `manifests/eai-edge.yml` has no admission field; no admission file in the tree | ADR-207 decision 9; EI08 acceptance | EI08 |
| SA-3 | Workflow guard, approval gate and allowlisted file names are not yet adopted | `.github/workflows/` file list (see [EXECUTION-FLOW.md](EXECUTION-FLOW.md) gap EF-1) | ADR-203 decision 5; EI18 | [embeddedos-stack#63](https://github.com/embeddedos-org/embeddedos-stack/issues/63) |
| SA-4 | One KEV owner is not yet chosen between this repository's scanner and the shared workflow | `scripts/kev_scan.py`; `.github/workflows/unified-build.yml` job `kev-gate` | EB:B13 | EB:B13 |
