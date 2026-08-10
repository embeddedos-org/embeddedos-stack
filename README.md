# eFab — EmbeddedOS Fabricator

[![CI](https://github.com/embeddedos-org/eFab/actions/workflows/ci.yml/badge.svg)](https://github.com/embeddedos-org/eFab/actions/workflows/ci.yml)
[![Unified Build](https://github.com/embeddedos-org/eFab/actions/workflows/unified-build.yml/badge.svg)](https://github.com/embeddedos-org/eFab/actions/workflows/unified-build.yml)
[![License](https://img.shields.io/github/license/embeddedos-org/eFab)](LICENSE)

**Fabrication for the EmbeddedOS stack — boards and builds.**

eFab covers two kinds of fabrication that share one repository:

1. **PCB fabrication** — a pure-Python toolkit that generates and costs a Bill
   of Materials, runs IPC-2221B design rule checks, and validates RS-274X
   Gerber manufacturing packages.
2. **Stack fabrication** — profile manifests that pin several EmbeddedOS repos
   at known-good revisions and stitch them into a single CMake superproject.

---

## Relationship to `eos-stack-manifest`

`eFab` and
[`eos-stack-manifest`](https://github.com/embeddedos-org/eos-stack-manifest)
share a single git history. eFab came first; commit `e6cd0d5`
(*"transform eFab → eos-stack-manifest v1.0.0"*) grew the org-wide build
manifest on top of it, and the result was published under both remotes. The
two working trees are currently byte-identical apart from this file.

If you want the org-wide build/release manifest, use `eos-stack-manifest` —
that is its purpose. This repository documents the fabrication tooling.

---

## Install

```bash
pip install -e .            # runtime dependencies: none (standard library only)
pip install -e ".[dev]"     # adds pytest, pytest-cov, pytest-benchmark, mypy, ruff
```

Requires Python 3.10 or newer.

---

## PCB fabrication toolkit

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

## Org-wide manifest tooling

The `eos-stack-manifest` tooling also ships here, driven through npm:

```bash
npm run validate      # validate manifest.json against the schema
npm run stats         # summarise repos by platform, tier and language
npm run discover      # refresh manifest.json from the GitHub API
npm run discover:dry  # same, without writing
npm run release-docs  # generate RELEASE.md
npm test              # validate + stats
```

Node.js is not installed system-wide in this environment. Put the local
toolchain on `PATH` first:

```bash
export PATH="$HOME/.local/node/bin:$PATH"
```

---

## Tests

```bash
pytest tests/                 # full suite
pytest tests/unit/            # unit only
pytest tests/functional/      # functional end-to-end
pytest tests/performance/     # benchmarks
```

`.coveragerc` sets `fail_under = 100`, so a coverage run must cover every
measured branch to succeed.

---

## License

MIT — see [LICENSE](LICENSE).

*Maintained by the [EmbeddedOS Foundation](https://www.embeddedos.org)*
