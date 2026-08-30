# eos-stack-manifest

**EmbeddedOS Unified Build, Test & Release Manifest**

[![Unified Build](https://github.com/embeddedos-org/eos-stack-manifest/actions/workflows/unified-build.yml/badge.svg)](https://github.com/embeddedos-org/eos-stack-manifest/actions/workflows/unified-build.yml)
[![CI](https://github.com/embeddedos-org/eos-stack-manifest/actions/workflows/ci.yml/badge.svg)](https://github.com/embeddedos-org/eos-stack-manifest/actions/workflows/ci.yml)
[![Repos](https://img.shields.io/badge/repos-22-blue)](ecosystem.json)
[![Platforms](https://img.shields.io/badge/platforms-firmware%20%7C%20desktop%20%7C%20mobile%20%7C%20web%20%7C%20hardware-green)](ecosystem.json)
[![License](https://img.shields.io/badge/license-MIT-orange)](LICENSE)

> **On the name.** This repository began as **eFab** and was renamed in commit
> `e6cd0d5`. `github.com/embeddedos-org/eFab` still resolves here as a GitHub
> redirect — it is the same repository, not a fork or a mirror. The `efab/`
> Python package keeps its original name and is documented under
> [eFab fabrication toolkit](#efab-fabrication-toolkit) below.

---

## What is this?

`eos-stack-manifest` is the **single source of truth** for building, testing, and releasing every project in the [embeddedos-org](https://github.com/embeddedos-org) GitHub organization. It is modeled after the [AGL Unified Manifest](https://github.com/AmericanGroupLLC/agl-manifest) pattern but built specifically for the EmbeddedOS stack — covering firmware, desktop tools, AI agents, mobile apps, web services, and hardware designs.

One manifest file. One CI workflow. Every repo. Every platform.

---

## The EoS Stack

| Tier | Projects | Description |
|------|----------|-------------|
| **1 — Core OS** | `eos`, `eBoot`, `eAI`, `eDB`, `eIPC`, `eosllm`, `ebuild` | RTOS, bootloader, AI layer, database, IPC, on-device LLM, build tool |
| **2 — Platform Tools** | `EoSim`, `EoStudio`, `eVera`, `eBrowser`, `eCAD` | Simulator, IDE, AI agent, browser, hardware CAD |
| **3 — Applications** | `eOffice`, `eApps`, `HEALTH-BAND-Neuro`, `HealthKey-Ulta`, `eNI` | Office suite, app store, health wearable, neural interface |
| **4 — Web & Docs** | `www.embeddedos.org`, `embeddedos-org.github.io` | Foundation website, developer docs |
| **5 — Meta** | `.github`, `eos-stack-manifest` | Org config, this manifest |

---

## Quick Start

```bash
git clone https://github.com/embeddedos-org/eos-stack-manifest.git
cd eos-stack-manifest
npm install

# Build everything
bash scripts/build-all.sh

# Build a specific tier
bash scripts/build-all.sh --tier 1

# Build a specific repo
bash scripts/build-all.sh --repo eVera

# Dry run (validate only, no builds)
bash scripts/build-all.sh --dry-run

# Sync all repos to latest master
bash scripts/sync.sh

# Release all repos with a new version tag
GH_TOKEN=your_token bash scripts/release-all.sh v1.0.0

# Print manifest statistics
node scripts/stats.mjs

# Auto-discover and update manifest from GitHub API
node scripts/discover.mjs
```

---

## Manifest Structure

Each project entry in [`ecosystem.json`](ecosystem.json):

```json
{
  "name": "eVera",
  "repo": "embeddedos-org/eVera",
  "platform": "desktop",
  "stack": ["python", "fastapi", "electron", "react", "ollama"],
  "tier": 2,
  "defaultBranch": "master",
  "testCommand": "pytest tests/",
  "buildCommand": "pyinstaller vera.spec && cd electron && npm run build:linux",
  "installCommand": "pip install -r requirements.txt && cd electron && npm install",
  "releaseTarget": ["exe", "dmg", "appimage", "deb", "apk", "vsix"],
  "eosConfig": true
}
```

---

## CI/CD Pipeline

The [`unified-build.yml`](.github/workflows/unified-build.yml) runs on every push to `master`, nightly at 03:00 UTC, and on every `v*` tag push.

```
push to master  →  discover + validate
                         ↓
         ┌───────────────┼────────────────┬─────────────┐
   build-firmware  build-python    build-go      build-web
         └───────────────┼────────────────┴─────────────┘
                   build-hardware
                         ↓ (on v* tag only)
                      release
               (GitHub Release + all artifacts)
```

---

## Scripts Reference

| Script | Description |
|--------|-------------|
| `scripts/discover.mjs` | Auto-discovers all org repos, detects platform/stack/tier, updates `ecosystem.json` |
| `scripts/validate-schema.mjs` | Validates `ecosystem.json` — runs in CI on every push |
| `scripts/stats.mjs` | Prints repo summary by platform, tier, and language |
| `scripts/build-all.sh` | Builds all repos locally (supports `--tier`, `--repo`, `--dry-run`) |
| `scripts/sync.sh` | Syncs all repos to latest master |
| `scripts/release-all.sh` | Tags all repos with a version and triggers their CI release jobs |
| `scripts/generate-release-docs.mjs` | Generates `RELEASE.md` for GitHub Releases |

---

## Fork Support

Fork this repo and set `source_org` in `manifest-config.json` to build the entire EoS stack from your own organization. Set `GH_TOKEN` in your fork's secrets for cross-org access.

---

## Comparison with agl-manifest

| Feature | agl-manifest | eos-stack-manifest |
|---------|-------------|-------------------|
| Auto-discovery | Manual | **Automatic via GitHub API** |
| Schema validation | None | **JSON schema + CI validation** |
| Local build script | None | **`build-all.sh` with tier/repo filters** |
| Release automation | Manual | **`release-all.sh` tags all repos** |
| Fork support | No | **Yes — `manifest-config.json`** |
| Stats reporting | None | **`stats.mjs`** |
| Release notes | Manual | **Auto-generated from manifest** |
| Nightly builds | No | **Yes — 03:00 UTC** |
| Hardware support | No | **Yes — KiCad/Gerber** |

---

## Install

```bash
pip install -e .            # runtime dependencies: none (standard library only)
pip install -e ".[dev]"     # adds pytest, pytest-cov, pytest-benchmark, mypy, ruff
```

Requires Python 3.10 or newer.

---

## eFab fabrication toolkit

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
| `scripts/run-ecad-simulations.py` | Runs the eCAD product simulations |
| `scripts/check-product-canon.py` | Verifies product definitions against the canon |

`samples/eos_reference_board.kicad_pcb` is a sample board for exercising these.

---

## Stack fabrication

`manifests/eai-edge.yml` declares the **eai-edge** profile, which pins `eNI`,
`eIPC` and `eAI` at tagged revisions and describes the canonical
intelligent-edge dataflow:

```
eNI ──event──► eIPC ──intent──► eAI
```

The profile is consumed two ways:

- `superproject/eai-edge/CMakeLists.txt` reads the pins from `EFAB_PIN_*` CMake
  cache variables and assembles a FetchContent superproject.
- `ebuild --profile eai-edge` treats the same file as an `ebuild repos`
  manifest.

`tests/eai-edge/smoke_test.py` drives the assembled stack end to end. It is
deliberately structural rather than behavioural — it catches integration
regressions (ABI breaks, missing symbols, wire-format drift) and leaves
component correctness to each component's own suite.

The manifest format is stable. Bumping any `rev:` is a minor version bump;
adding a top-level entry is a major one.

---

## Tests

```bash
pytest tests/                 # full suite
pytest tests/unit/            # unit only
pytest tests/functional/      # functional end-to-end
pytest tests/performance/     # benchmarks
```

```bash
npm test                      # manifest schema validation + stats
```

`.coveragerc` sets `fail_under = 100`, so a coverage run must cover every
measured branch to succeed.

Node.js is not installed system-wide in the reference WSL environment. Put the
local toolchain on `PATH` first:

```bash
export PATH="$HOME/.local/node/bin:$PATH"
```

---

## License

MIT — see [LICENSE](LICENSE).

*Maintained by the [EmbeddedOS Foundation](https://www.embeddedos.org)*
