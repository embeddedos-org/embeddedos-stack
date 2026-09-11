# Development

## Contribution source of truth

[CONTRIBUTING](https://github.com/embeddedos-org/embeddedos-stack/blob/master/CONTRIBUTING.md)

Before proposing a change, also review the [README](https://github.com/embeddedos-org/embeddedos-stack/blob/master/README.md). Keep changes scoped, add tests appropriate to the affected behavior, and follow the repository's current automation and review requirements.

## Build and dependency inputs found

`Dockerfile`, `package.json`, `pyproject.toml`, `superproject/eai-edge/CMakeLists.txt`.

## Tests found in the default-branch tree

`tests/__init__.py`, `tests/eai-edge/smoke_test.py`, `tests/functional/__init__.py`, `tests/functional/test_functional_e2e.py`, `tests/performance/__init__.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/__init__.py`, `tests/simulation/test_ecad_product_simulations.py`, `tests/simulation/test_emulation_simulation.py`, `tests/test_bom_gerber.py`, `tests/test_drc.py`, `tests/test_smoke.py`, and 3 more.

## Documented test commands

These commands are reproduced from the inspected root README or contributing guide:

```bash
python3 -m pytest tests/unit/ -v
```

```bash
python3 -m pytest tests/functional/ -v
```

```bash
python3 -m pytest tests/performance/ -v
```

```bash
python3 -m pytest tests/simulation/ -v
```

```bash
python3 -m pytest tests/simulation/ -v --sim-mode=host
```

## Verification baseline

This inventory comes from `master` at [`666292d5406d`](https://github.com/embeddedos-org/embeddedos-stack/commit/666292d5406d4cdd8545ea7251945b37f2cebf04) and found 15 test-related paths among 97 files. Re-check the source tree when that commit is no longer current.
