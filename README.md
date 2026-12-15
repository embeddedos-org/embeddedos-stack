# embeddedos-stack

**EmbeddedOS Unified Build, Test & Release Manifest** — the repository that
lists the projects of the [embeddedos-org](https://github.com/embeddedos-org)
GitHub organization, pins component versions into named stack profiles, and
drives the org-wide build, test and release workflows. It also contains
`efab`, a small standard-library-only Python toolkit for PCB fabrication checks.

[![CI](https://github.com/embeddedos-org/embeddedos-stack/actions/workflows/ci.yml/badge.svg)](https://github.com/embeddedos-org/embeddedos-stack/actions/workflows/ci.yml)
[![Repos](https://img.shields.io/badge/repos-27-blue)](ecosystem.json)
[![License](https://img.shields.io/badge/license-MIT-orange)](LICENSE)

> **On the name.** This repository began as **eFab** and was renamed in commit
> `e6cd0d5`. `github.com/embeddedos-org/eFab` still resolves here as a GitHub
> redirect — it is the same repository, not a fork or a mirror. The `efab/`
> Python package keeps its original name and is documented under
> [eFab fabrication toolkit](#efab-fabrication-toolkit) below.

---

## Status

| Part | Maturity | Notes |
|------|----------|-------|
| `ecosystem.json` manifest + Node scripts | In use | Updated automatically by CI (`lastUpdated` 2026-12-09, 27 entries). Some entries are placeholders whose build/test commands are `echo "No ... command defined"`. |
| Unified build (org-wide pipeline in `ci.yml`) | In use | Runs on manifest changes, pull requests, nightly and `v*` tags. Jobs for repos the workflow token cannot read fail at checkout (see [docs/token-scope-runbook.md](docs/token-scope-runbook.md)). |
| `efab` Python package (BOM / DRC / Gerber) | Beta (`Development Status :: 4 - Beta` in `pyproject.toml`) | Standard library only; covered by the test suite. |
| `eai-edge` stack profile | v0.1.0, the only shipped profile | See [Stack profiles](#stack-profiles). Further profiles are planned in [docs/roadmap.md](docs/roadmap.md). |
| Component manifest schema (`components.embeddedos.org/v1`) | Spec + validator | One worked example: `manifests/enet-wifi.yml`. |
| MVP pipeline (`scripts/mvp_pipeline.py`) | Needs external setup | Needs other org repos and tools (QEMU, MuJoCo, eNI build); reports unavailable stages as BLOCKED. |

Known gaps at the time of writing:

- `python3 scripts/validate_ecosystem.py` (online mode) reports drift between
  `ecosystem.json` and the org: `eosllm` is listed but now redirects to `eLLM`,
  and `eFPGA`, `eLLM`, `epu` and `www.embeddedos.org` exist in the org but are
  not in the manifest.
- 7 tests in `tests/unit/test_ecosystem.py` (`TestPlaceholderComponents`) fail
  against the current `ecosystem.json`: the automatic manifest update dropped
  the `status: planned` / `implementedIn: eos` markers on `eSec`, `eNet` and
  `eFlow` and replaced their empty build/test commands with `echo` placeholders.
- The `eai-edge` pins disagree: `manifests/eai-edge.yml` pins `v0.1.0`, while
  the `EFAB_PIN_*` defaults in `superproject/eai-edge/CMakeLists.txt` are
  `v3.0.0`.

---

## Where it fits in EoS

In the EoS repository architecture this is the **composition** layer: the one
place that pins component revisions and declares profiles, manifests and
release evidence. It depends on the component repositories; they do not depend
on it. `ebuild` builds a single repository; this repository decides which
repositories are built together, at which versions, for which use case
(see [docs/architecture.md](docs/architecture.md)).

---

## What it does

- **Ecosystem manifest** — [`ecosystem.json`](ecosystem.json) lists org
  repositories with its platform, stack, tier, default branch and install /
  build / test commands. [`build-matrix.json`](build-matrix.json) holds the
  repo list used by the CI matrix.
- **Auto-discovery** — `scripts/discover.mjs` queries the GitHub API, detects
  platform/stack/tier and rewrites `ecosystem.json` and `build-matrix.json`.
- **Validation** — `scripts/validate-schema.mjs` checks required fields and
  allowed values; `scripts/validate_ecosystem.py` checks self-consistency
  offline and, by default, compares the manifest against the live org (needs
  `gh` and network).
- **Local orchestration** — `scripts/build-all.sh`, `scripts/sync.sh` and
  `scripts/release-all.sh` clone, build, test, sync and tag the listed repos.
- **Unified CI** — the unified-build jobs in [`.github/workflows/ci.yml`](.github/workflows/ci.yml)
  build the listed repos per toolchain and create GitHub Releases on `v*` tags.
- **CISA KEV gate** — the unified build scans an SBOM of this repository against the CISA
  Known Exploited Vulnerabilities catalog with `scripts/kev_scan.py`
  (see [docs/kev-gate.md](docs/kev-gate.md) for what a green gate does and
  does not show).
- **Stack profiles** — `manifests/*.yml` pins component revisions for a named
  use case; `superproject/` assembles them with CMake FetchContent.
- **PCB fabrication checks** — the `efab` package: BOM aggregation and costing,
  IPC-2221B Class B design rule checks, RS-274X Gerber parsing and package
  validation.

The manifest pattern was modeled after the
[AGL Unified Manifest](https://github.com/AmericanGroupLLC/agl-manifest).

---

## The EoS stack as listed in `ecosystem.json`

Tiers are assigned by `scripts/discover.mjs` (unlisted names default to tier 5);
tier names follow `manifest-config.json`. Run `node scripts/stats.mjs` for the current counts.

| Tier | Repositories (27 total) |
|------|-------------------------|
| **1 — Core OS** | `eos`, `eBoot`, `eAI`, `eDB`, `eIPC`, `eosllm`, `ebuild` |
| **2 — Platform tools** | `EoSim`, `EoStudio`, `eVera`, `eBrowser`, `ePhysicalAI-PCB-Hardware-Designs` |
| **3 — Applications** | `eApps`, `eNI`, `eOffice` |
| **4 — Web & docs** | `embeddedos-org.github.io` |
| **5 — Meta / other** | `.github`, `embeddedos-org`, `embeddedos-stack`, `eBooks`, `eFirmware`, `eFlow`, `eNet`, `eSec`, `eos-aero`, `eos-health`, `eSyncBridge-Agents` |

---

## Quick start

Requirements: Node.js 18+ (`package.json` `engines`) and Python 3.10+
(`pyproject.toml`). The Node scripts have no npm dependencies.

```bash
git clone https://github.com/embeddedos-org/embeddedos-stack.git
cd embeddedos-stack

# Validate the manifest and print statistics (no network)
npm test

# Offline self-consistency check of ecosystem.json
python3 scripts/validate_ecosystem.py --offline

# Show what build-all would do, without cloning or building
EOS_WORKDIR=/tmp/eos-build bash scripts/build-all.sh --dry-run
```

Commands that clone repositories, call the GitHub API, or create tags:

```bash
bash scripts/build-all.sh                  # clone/pull, install, build, test every repo
bash scripts/build-all.sh --tier 1         # one tier
bash scripts/build-all.sh --repo eVera     # one repo
bash scripts/sync.sh [--dry-run]           # run discover.mjs, then sync every repo
node scripts/discover.mjs [--dry-run]      # refresh ecosystem.json from the GitHub API
python3 scripts/validate_ecosystem.py      # compare manifest with the live org (needs gh)

# Tags every repo that has a releaseTarget; requires GH_TOKEN
GH_TOKEN=... bash scripts/release-all.sh v1.0.0 [--dry-run]
```

`build-all.sh` and `sync.sh` work in `$EOS_WORKDIR` (default `~/eos-build`).

---

## Manifest structure

Each entry in [`ecosystem.json`](ecosystem.json) has this shape (real entry,
abridged):

```json
{
  "name": "eVera",
  "repo": "embeddedos-org/eVera",
  "path": "desktop/eVera",
  "type": "desktop",
  "platform": "desktop",
  "stack": ["python"],
  "tier": 2,
  "language": "Python",
  "defaultBranch": "master",
  "testCommand": "echo \"No test command defined\"",
  "buildCommand": "echo \"No build command defined\"",
  "installCommand": "echo \"No install command defined\"",
  "releaseTarget": [],
  "ciRunner": "ubuntu-latest",
  "eosConfig": true,
  "archived": false
}
```

`scripts/validate-schema.mjs` requires `name`, `repo`, `path`, `type`,
`platform`, `tier`, `description`, `language`, `defaultBranch`, `testCommand`,
`buildCommand` and `releaseTarget`. Valid platforms: `firmware`, `desktop`,
`mobile`, `web`, `backend`, `hardware`, `ai`, `meta`, `unknown`. Valid tiers: 1–5.

---

## CI/CD workflows

| Workflow | Triggers | Purpose |
|----------|----------|---------|
| [`ci.yml`](.github/workflows/ci.yml) — unified build (`kev-gate` … `release`) | push to `master`/`develop` touching the manifest files, approved PRs to `master`, nightly 03:00 UTC, `v*` tags, manual | Org-wide build, test and release |
| [`ci.yml`](.github/workflows/ci.yml) — `test`, `build`, `efab-release` | push to `master`/`develop`, approved PRs to `master`, `v*` tags | `efab` tests on Python 3.11–3.13 (Ubuntu, macOS, Windows), wheel build, release |
| [`ci.yml`](.github/workflows/ci.yml) — `inline-simulation`, `real-file-simulation`, `simulation-summary` | push to `master`/`develop` and approved PRs to `master` touching the simulation tests or script, nightly 02:00 UTC, manual | CAD product simulations |
| [`ci.yml`](.github/workflows/ci.yml) — `validate` | pushes to `master`/`develop` and approved PRs changing `.md` / `.html` files, every tag push, manual | Runs `scripts/check-product-canon.py` |
| [`ci.yml`](.github/workflows/ci.yml) — `workflow-guard` | every push and PR (before review) | Fails when `.github/workflows/` holds a file the org allowlist does not allow |
| [`release.yml`](.github/workflows/release.yml) — `sync` | `vX.Y.Z` / `vX.Y.Z-rc.N` tag push | Points the `release` branch at the latest released tag |
| [`pr-policy.yml`](.github/workflows/pr-policy.yml) — `policy` | `pull_request` (before review) | Org linked-issue policy |

`governance/workflows.json` in `embeddedos-org/.github` limits this repository
to a fixed set of workflow files; add a job to an existing file instead of
adding a file. On pull requests the CI/CD jobs in `ci.yml` run only after an
approving review; the workflow guard and the PR policy run before review.

Unified build job flow:

```
kev-gate   discover (resolve source org, read manifest)
               ↓
  build-firmware · build-python · build-go · build-web · build-hardware
  build-health-firmware · build-healthkey-app · build-mobile
  build-browser-extension · build-vscode-extension
  build-electron-desktop · build-simulation      update-manifest (after discover;
               ↓                                 nightly or manual non-dry run)
        coverage-summary
               ↓ (v* tag or manual release input)
            release
```

---

## Scripts reference

| Script | Description |
|--------|-------------|
| `scripts/discover.mjs` | Discovers org repos via the GitHub API and updates `ecosystem.json` / `build-matrix.json` |
| `scripts/validate-schema.mjs` | Field and value validation of `ecosystem.json` (part of `npm test`) |
| `scripts/validate_ecosystem.py` | Offline consistency + online org-drift check of `ecosystem.json` |
| `scripts/stats.mjs` | Summary by platform, tier and language |
| `scripts/build-all.sh` | Local build of all repos (`--tier`, `--repo`, `--dry-run`) |
| `scripts/sync.sh` | Refreshes the manifest, then syncs all repos to their default branch |
| `scripts/release-all.sh` | Tags all repos that declare a `releaseTarget` |
| `scripts/generate-release-docs.mjs` | Generates `RELEASE.md` for GitHub Releases |
| `scripts/kev_scan.py` | Scans a CycloneDX/SPDX SBOM against the CISA KEV catalog |
| `scripts/validate_component_manifest.py` | Validates a `components.embeddedos.org/v1` manifest |
| `scripts/validate-extension-manifest.py` | Validates a browser-extension `manifest.json` (not `ecosystem.json`) |
| `scripts/mvp_pipeline.py` | Runs the cross-repo MVP pipeline ([docs/mvp.md](docs/mvp.md)) |
| `scripts/check-product-canon.py` | Checks Markdown/HTML for outdated product names and counts |

---

## Fork support

`manifest-config.json` sets `source_org`. When you fork this repository, set
`source_org` (or `override_org`) to your organization and add a `GH_TOKEN`
secret with read access to the source repositories; the unified build in `ci.yml` reads
the org at runtime. Note that `scripts/discover.mjs` currently hard-codes
`embeddedos-org`.

---

## Stack profiles

`manifests/eai-edge.yml` declares the **eai-edge** profile (v0.1.0), which pins
`eNI`, `eIPC` and `eAI` at tagged revisions and describes the intelligent-edge
dataflow:

```
eNI ──event──► eIPC ──intent──► eAI
```

The profile is consumed two ways:

- `superproject/eai-edge/CMakeLists.txt` reads the pins from `EFAB_PIN_*` CMake
  cache variables and assembles a FetchContent superproject. (Its defaults do
  not currently match the manifest pins — see [Status](#status).)
- The manifest header states that `ebuild --profile eai-edge` treats the same
  file as an `ebuild repos` manifest.

`tests/eai-edge/smoke_test.py` drives the assembled stack end to end. It is
deliberately structural rather than behavioural — it catches integration
regressions (ABI breaks, missing symbols, wire-format drift) and leaves
component correctness to each component's own suite. It needs the built
superproject and is not part of the default `pytest tests/` run.

The manifest format is declared stable. Bumping any `rev:` is a minor version
bump; adding a top-level entry is a major one. Planned profiles
(`embedded-core`, `smart-edge`, `devkit`, `appsuite`, `full-system`) are listed
in [docs/roadmap.md](docs/roadmap.md).

### Component manifests

[`schemas/component-v1.md`](schemas/component-v1.md) specifies the
`components.embeddedos.org/v1` component manifest (identity, compatibility,
dependencies, capabilities, permissions, resources, and — for publication —
integrity and compliance fields). `manifests/enet-wifi.yml` is the worked
example:

```bash
python3 scripts/validate_component_manifest.py manifests/enet-wifi.yml
python3 scripts/validate_component_manifest.py --publication manifests/enet-wifi.yml
```

The validator needs PyYAML (included in the `dev` extra).

---

## eFab fabrication toolkit

### Install

```bash
pip install -e .            # runtime dependencies: none (standard library only)
pip install -e ".[dev]"     # adds pytest, pytest-cov, pytest-benchmark, mypy, ruff, pyyaml
```

Requires Python 3.10 or newer.

### Bill of Materials — `efab.bom`

Aggregates a flat component list into BOM lines by `(value, footprint)`,
applies quantity price breaks, and exports JLCPCB-style CSV or JSON.

```python
from efab.bom import BOMGenerator, Component

components = [
    Component("R1", "10k",   "Resistor_SMD:R_0402"),
    Component("R2", "10k",   "Resistor_SMD:R_0402"),
    Component("C1", "100nF", "Capacitor_SMD:C_0402"),
    Component("U1", "STM32F4", "Package_QFP:LQFP-64", mpn="STM32F407VGT6"),
]

result = BOMGenerator().generate(components, board_quantity=100)
print(result.unique_parts, result.total_parts, result.estimated_cost)
print(BOMGenerator().to_csv(result))
```

Components marked `dnp=True` (Do Not Place) are counted separately and excluded
from the cost estimate.

### Design rule checking — `efab.drc`

Checks a `PCBDesign` against IPC-2221B Class B rules: trace width (with a wider
minimum for power nets), via drill and pad size, via annular ring, and
pad-to-pad clearance between differing nets.

```python
from efab.drc import DRCEngine, DRCRules, PCBDesign, TraceSegment

design = PCBDesign(
    name="reference-board",
    traces=[TraceSegment("GND", 0.2, 12.0, "F.Cu", (0, 0), (12, 0))],
)

result = DRCEngine(DRCRules()).run(design)
print(result.passed, result.error_count, result.warning_count)
for violation in result.violations:
    print(violation.rule, violation.severity.value, violation.message)
```

The example above fails: `GND` is a power net, so it requires 0.5 mm rather
than the 0.127 mm general minimum.

### Gerber validation — `efab.gerber`

Parses RS-274X Gerber files (aperture definitions, format and unit
specifications, draw/flash/arc commands) and validates a complete
manufacturing package for required layers and unit consistency.

```python
from efab.gerber import ManufacturingValidator, ManufacturingPackage, GerberLayer

package = ManufacturingPackage(layers={GerberLayer.COPPER_TOP: gerber_text}, layer_count=2)
result = ManufacturingValidator(layer_count=2).validate(package)
print(result.is_valid, [layer.value for layer in result.missing_layers])
```

A 2-layer package requires top and bottom copper, top and bottom mask, edge
cuts, and drill. A 4-layer package additionally requires top silkscreen.

### Supporting scripts

| Script | Purpose |
|--------|---------|
| `scripts/kicad-erc-check.py` | Electrical rule check over a KiCad design |
| `scripts/gerber-fab-readiness.py` | Fabrication-readiness report for a Gerber set |
| `scripts/run-ecad-simulations.py` | Runs the ePhysicalAI-PCB-Hardware-Designs product simulations |

`samples/eos_reference_board.kicad_pcb` is a sample board for exercising these.

---

## Tests

```bash
pytest tests/                 # full suite (194 tests collected)
pytest tests/unit/            # unit
pytest tests/functional/      # functional end-to-end
pytest tests/simulation/      # ePhysicalAI-PCB-Hardware-Designs / emulation simulations
pytest tests/performance/     # benchmarks (needs pytest-benchmark)
python3 run_all_tests.py      # unit + functional + performance + simulation, verbose
```

```bash
npm test                      # manifest schema validation + stats
```

CI (`ci.yml`) runs `pytest tests/ --ignore=tests/performance` with
`--cov=efab`; `.coveragerc` sets `fail_under = 100`. See
[TESTING.md](TESTING.md) and [VERIFY.md](VERIFY.md) for the testing and
verification standards.

Node.js is not installed system-wide in the reference WSL environment. Put the
local toolchain on `PATH` first:

```bash
export PATH="$HOME/.local/node/bin:$PATH"
```

---

## Repository layout

```
ecosystem.json           org manifest (auto-updated)
build-matrix.json        repo list for the CI matrix (auto-updated)
manifest-config.json     source org, fork settings, tier names
manifests/               stack profiles and component manifests
superproject/            CMake FetchContent superprojects per profile
schemas/                 component manifest specification
efab/                    PCB fabrication toolkit (Python package)
scripts/                 discovery, validation, build/sync/release, KEV scan
tests/                   unit, functional, simulation, performance, eai-edge smoke
samples/                 sample KiCad board
docs/                    architecture, roadmap, MVP pipeline, KEV gate, runbooks, wiki
```

---

## Documentation

- [docs/architecture.md](docs/architecture.md) — where this repository sits relative to `ebuild` and the product repos
- [docs/roadmap.md](docs/roadmap.md) — stack profile roadmap
- [docs/mvp.md](docs/mvp.md) — MVP pipeline stages and how to run them
- [docs/kev-gate.md](docs/kev-gate.md) — CISA KEV gate behaviour
- [docs/token-scope-runbook.md](docs/token-scope-runbook.md) — workflow token scope for private repos
- [schemas/component-v1.md](schemas/component-v1.md) — component manifest spec
- [BUILD_GUIDE.md](BUILD_GUIDE.md) — building EoS components from source
- [RELEASE_TABLES.md](RELEASE_TABLES.md) — release tables
- [CHANGELOG.md](CHANGELOG.md) — release history
- [docs/wiki/Home.md](docs/wiki/Home.md) — wiki navigation pages

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report security issues as described in
[SECURITY.md](SECURITY.md). Citation metadata is in [CITATION.cff](CITATION.cff).

---

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2024-2026 EmbeddedOS (EoS) Research Foundation.

*Maintained by the [EmbeddedOS Foundation](https://www.embeddedos.org)*
