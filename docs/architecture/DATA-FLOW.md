# embeddedos-stack: Data flow

- Status: Proposed
- Last verified against: master at bf799e0
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Data objects and formats

| Object | Format | Producer | Consumers | Cross-repository contract |
| --- | --- | --- | --- | --- |
| Organisation inventory | JSON, `ecosystem.json` (`version`, `org`, `totalRepos`, `projects[]`) | `scripts/discover.mjs` (scheduled `update-manifest` job opens a pull request) | `unified-build.yml` (`discover` tier filter), `scripts/build-all.sh`, `scripts/sync.sh`, `scripts/release-all.sh`, `scripts/generate-release-docs.mjs`, `scripts/generate-coverage-report.mjs`, `scripts/stats.mjs` | None; the organisation inventory authority is OD-1 |
| Build matrix list | JSON, `build-matrix.json` (`repos[]`, `total`, `excluded[]`) | `scripts/discover.mjs` | `unified-build.yml` `discover` job | None |
| Source organisation and tiers | JSON, `manifest-config.json` | Hand-edited | `scripts/resolve-org.mjs`, `unified-build.yml` | None |
| Stack profile | YAML, `apiVersion: efab.embeddedos.org/v1`, `kind: Profile` | Hand-edited (`manifests/eai-edge.yml`) | Readers of the repository; the superproject repeats its pins as defaults | EC08 (current binding) |
| Superproject pins | CMake cache variables `EFAB_PIN_*` | `superproject/eai-edge/CMakeLists.txt` | CMake FetchContent | EC08 (pin authority is OD-2) |
| Component manifest | YAML, `apiVersion: components.embeddedos.org/v1`, `kind: Component` | Component authors (`manifests/enet-wifi.yml` is the example) | `scripts/validate_component_manifest.py` | EC07 |
| SBOM | CycloneDX JSON `sbom.cyclonedx.json` of this repository | `anchore/sbom-action` in `unified-build.yml` (`kev-gate`, `coverage-summary`) | `scripts/kev_scan.py`; artifact `sbom-unified-build` | None |
| KEV catalog | CSV from cisa.gov | CISA | `scripts/kev_scan.py` | External |
| Build and coverage artifacts | Workflow artifacts (`firmware-*`, `python-*`, `go-*`, `web-*`, `coverage-*`, `simulation-*` and others) | `unified-build.yml` build jobs | `coverage-summary` and `release` jobs | None |
| Release notes and tables | Markdown `RELEASE.md`, `COVERAGE_REPORT.md`, `RELEASE_TABLES.md` | `scripts/generate-release-docs.mjs`, `scripts/generate-coverage-report.mjs` | GitHub Release body and assets | None |
| MVP evidence | JSON `mvp-evidence.json` (stage, verdict, evidence dictionary) | `scripts/mvp_pipeline.py` | Humans; not consumed by CI | Not an EC06 receipt |
| `efab` results | Python data classes; CSV or JSON from `BOMGenerator.to_csv` and `to_json` | `efab/` | Library callers | None; advisory only (ADR-203 decision 6) |
| Second project list | JSON `docs/manifest.json` (21 projects, `license: Apache-2.0`) | Hand-edited | Not referenced by any script or workflow | None; see gap DF-5 |

## Flow diagram

```mermaid
flowchart LR
  ghapi["GitHub REST API"] -->|"repo metadata"| disc["scripts/discover.mjs"]
  disc --> eco["ecosystem.json"]
  disc --> bm["build-matrix.json"]
  eco -->|"pull request from update-manifest"| master["master branch"]
  bm --> master
  cfg["manifest-config.json"] --> resolve["scripts/resolve-org.mjs"]
  resolve --> ub["unified-build.yml"]
  eco --> ub
  ub -->|"checkout ref master"| repos["Component repositories"]
  repos -->|"build and coverage artifacts (3 to 7 day retention)"| art["Workflow artifacts"]
  art --> cov["generate-coverage-report.mjs"]
  art --> rel["GitHub Release"]
  cov --> rel
  sbom["sbom.cyclonedx.json"] --> kev["scripts/kev_scan.py"]
  cisa["CISA KEV CSV"] --> kev
  prof["manifests/eai-edge.yml (v0.1.0 pins)"] -.->|"documented only"| sup["superproject (v3.0.0 defaults)"]
  sup -->|"FetchContent"| fetched["eNI, eIPC, eAI sources"]
```

## Persistence

| Data | Where it persists | Retention |
| --- | --- | --- |
| Inventory and matrix | Git, on `master` (`ecosystem.json`, `build-matrix.json`) | Git history |
| Profile and component manifests | Git (`manifests/`) | Git history |
| Workflow artifacts | GitHub Actions artifact storage | 3 or 7 days (`retention-days` in `.github/workflows/unified-build.yml` and `.github/workflows/ci.yml`) |
| Release assets | GitHub Releases of this repository | Until deleted |
| Rolling release pointer | Git branch `release`, force-updated to the latest `vX.Y.Z` tag | `.github/workflows/sync-release-branch.yml` |
| Coverage uploads | Codecov (`codecov/codecov-action` in `ci.yml`) | External service |
| MVP evidence | The `--out` directory chosen by the caller | Local only |

The `kev-gate` job deliberately uploads no artifact because the organisation artifact quota is exhausted (comment in `.github/workflows/unified-build.yml`, job `kev-gate`).

## Provenance and evidence records produced

ADR-205 and ADR-208 ask for typed evidence per exact target, operation and artifact, and for release records that bind exact inputs. At bf799e0:

- No EC06 receipt is produced or consumed. `mvp-evidence.json` records a verdict (PASS, FAIL or BLOCKED) and free-form evidence per stage, but not artifact digests, tool versions, environment or the required-versus-advisory flag that EC06 lists (`scripts/mvp_pipeline.py`).
- An SBOM of this repository is generated in `unified-build.yml` and uploaded as `sbom-unified-build` with 7-day retention. Provenance attestations and checksum files for release assets are not verified at this commit.
- `scripts/generate-release-docs.mjs` writes a projects table with commit SHAs fetched from the GitHub API at release time; this records what was at the head of each repository, not a pinned lock.
- The profile manifest records tags, not commit SHAs or digests (`manifests/eai-edge.yml`).

## Current state

- The inventory flows from the GitHub API through `scripts/discover.mjs` into `ecosystem.json` and `build-matrix.json`, and reaches `master` only through the pull request opened by the `update-manifest` job (`.github/workflows/unified-build.yml`, step "Open manifest update PR").
- Three repository counts disagree inside this repository: `ecosystem.json` has 29 projects, `build-matrix.json` has 26 plus 3 excluded, and the README badge and tier table say 27 ([`README.md`](../../README.md)). `manifest-config.json` tier descriptions name `HEALTH-BAND-Neuro`, `HealthKey-Ulta` and `www.embeddedos.org`, which are not `ecosystem.json` entries. No entry has an owner field.
- Organisation-wide builds read every component at its default branch head (`ref: master` in the `unified-build.yml` build jobs; `git clone --depth=1 -b "$BRANCH"` in `scripts/build-all.sh`), not at pinned commits.
- The profile's pins and the superproject's pins are two separate data sources that disagree (v0.1.0 versus v3.0.0).

## Target state (v10.2.1)

- **Stack lock (EC08).** `stack.lock` plus a per-release `release.json` hold pinned commits and digests, target roles, boot images, models, policies, data schemas, migrations and evidence references. Negative tests cover mixed versions, wrong board, stale evidence and unauthorised recovery (contract index EC08). The project lock references the stack lock digest; the stack lock never references the project lock; the release record references both ([end-to-end flow stage 2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md#stage-2-engineering-plan-ep0-to-ep3)).
- **Component release (EC07).** Component manifests carry artifact bytes, API, schema and ABI range, dependency and licence, supported operation and evidence, with a single version source (contract index EC07; [architecture.md §6.2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#62-contracts-19-cross-project-interfaces)).
- **Receipts (EC06).** The composer consumes EC06 receipts from component owners and EoSim; skip, timeout, unavailable, incomplete or wrong profile never pass (ADR-208).
- **Maintenance record (EC12).** A ledger in this repository records exact configuration, support term, owners, funding, upstream end of life, spares and migration, and drill results (ADR-210; EI12).
- **Evidence store.** The evidence store, its retention and its owner are named; uploads are conditional and the artifact quota is fixed (EI18).
- **One inventory.** The OD-1 inventory is the source; this repository derives or validates its list against it (EI01).

## Gaps

| ID | Gap | Evidence | Design reference | Tracked by |
| --- | --- | --- | --- | --- |
| DF-1 | Repository counts and names disagree across the inventory files and the README, there is no owner field, and none of them covers the 33 organisation repositories | `ecosystem.json` (29); `build-matrix.json` (26 plus 3 excluded); [`README.md`](../../README.md) (27); `manifest-config.json` tier text; no `owner` key in `ecosystem.json` entries | OD-1; EI01 acceptance | EI01 |
| DF-2 | Org-wide builds use default-branch heads, not pinned commits, so a unified build is not a reproducible combination | `.github/workflows/unified-build.yml` (`ref: master`); `scripts/build-all.sh` (`git clone --depth=1 -b "$BRANCH"`) | ADR-203 decisions 1 and 7 | EI01 |
| DF-3 | The component manifest format lacks fields EC07 requires: API, schema and ABI range, supported operation, evidence reference and single version source; publication integrity is one `sha256` with no SBOM or provenance reference | `schemas/component-v1.md` ("The eight facets") | EC07 minimum semantics; [architecture.md §6.2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md#62-contracts-19-cross-project-interfaces) ("add single version source") | EI02 |
| DF-4 | No EC06 receipt is consumed, `mvp-evidence.json` is not EC06-shaped, and no evidence store, retention or owner is named beyond 3 to 7 day workflow artifacts | `scripts/mvp_pipeline.py` (`Stage` fields); `retention-days` in `.github/workflows/unified-build.yml` | EC06; ADR-208 decisions 2 and 7 | EI18 |
| DF-5 | `docs/manifest.json` is a further project list (21 entries) that no script reads, and it declares `license: Apache-2.0` while the repository `LICENSE` is MIT | `docs/manifest.json`; `LICENSE` | OD-1 (one inventory); ADR-208 decision 6 | EI01 |
| DF-6 | 18 MB of committed video under `docs/videos/` | `docs/videos/efab_marketing.mp4` (`du -sh docs/videos`: 18M) | EI18 acceptance (large media removed with owner approval); ADR-208 decision 7 | EI18 |
