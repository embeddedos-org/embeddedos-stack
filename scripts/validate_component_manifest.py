# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project
"""Validate an EmbeddedOS component manifest (components.embeddedos.org/v1).

Implements the schema in schemas/component-v1.md. Usable as a library::

    from validate_component_manifest import validate_manifest, validate_for_publication
    errors = validate_manifest(data)          # dev shape
    errors = validate_for_publication(data)   # dev shape + integrity + compliance

and as a CLI::

    python scripts/validate_component_manifest.py [--publication] manifests/enet-wifi.yml
"""

from __future__ import annotations

import argparse
import re
import sys

API_VERSION = "components.embeddedos.org/v1"
KIND = "Component"

# §10.1 facet 5 — closed permission vocabulary. Adding a permission is a
# schema edit (reviewed), not a spelling choice in one manifest.
PERMISSIONS = frozenset({
    "adc", "bluetooth", "camera", "can", "cellular", "crypto", "display",
    "ethernet", "filesystem", "flash", "gpio", "gnss", "i2c", "i2s", "nfc",
    "network", "pwm", "rtc", "sdio", "secure-element", "spi", "uart", "usb",
    "wifi",
})

TOP_LEVEL_FIELDS = frozenset({
    "apiVersion", "kind", "metadata", "target", "components",
    "capabilities", "permissions", "resources", "integrity", "compliance",
})

_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9._/-]{0,127}$")
_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?$")
_CAPABILITY_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*/[a-z0-9][a-z0-9._-]*$")
_SIZE_RE = re.compile(r"^(\d+)\s*([KMGT]?B)$", re.IGNORECASE)
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")

_SIZE_MULTIPLIERS = {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}


class ManifestError(ValueError):
    """A single manifest validation failure."""


def parse_size(value) -> int:
    """Parse a resource size string to bytes (binary units).

    Accepts ``256KB``, ``2MB``, ``512B`` (case-insensitive, one optional
    space). Rejects anything ambiguous: bare ints (bytes or KB?), floats,
    bools (``True`` would otherwise become 1 byte), negatives, unknown units.
    """
    # bool check first: isinstance(True, int) is True in Python.
    if isinstance(value, bool):
        raise ManifestError(f"size {value!r}: booleans are not sizes")
    if not isinstance(value, str):
        raise ManifestError(f"size {value!r}: must be a string like '256KB'")
    m = _SIZE_RE.match(value.strip())
    if not m:
        raise ManifestError(
            f"size {value!r}: expected '<int><B|KB|MB|GB>', e.g. '256KB'"
        )
    amount, unit = m.groups()
    return int(amount) * _SIZE_MULTIPLIERS[unit.upper()]


def _err(errors: list, msg: str) -> None:
    errors.append(msg)


def validate_manifest(data) -> list:
    """Validate the dev shape of a component manifest.

    Returns a list of error strings; empty means valid. `integrity` and
    `compliance` are NOT required here — see validate_for_publication().
    """
    errors: list = []
    if not isinstance(data, dict):
        return ["manifest must be a mapping"]

    for field in data:
        if field not in TOP_LEVEL_FIELDS:
            _err(errors, f"unknown top-level field {field!r}")

    if data.get("apiVersion") != API_VERSION:
        _err(errors, f"apiVersion must be {API_VERSION!r}")
    if data.get("kind") != KIND:
        _err(errors, f"kind must be {KIND!r}")

    # Facet 1 — Identity
    meta = data.get("metadata")
    if not isinstance(meta, dict):
        _err(errors, "metadata must be a mapping with name and version")
    else:
        name = meta.get("name")
        if not isinstance(name, str) or not _NAME_RE.match(name):
            _err(errors, f"metadata.name {name!r}: must match [a-z0-9._/-], e.g. 'enet/wifi'")
        version = meta.get("version")
        if not isinstance(version, str) or not _VERSION_RE.match(version):
            _err(errors, f"metadata.version {version!r}: must be semver, e.g. '1.0.0'")

    # Facet 2 — Compatibility
    target = data.get("target")
    if target is not None:
        if not isinstance(target, dict):
            _err(errors, "target must be a mapping")
        else:
            for key in ("board", "arch"):
                if key in target and not isinstance(target[key], str):
                    _err(errors, f"target.{key} must be a string")

    # Facet 3 — Dependencies
    components = data.get("components")
    if components is not None:
        if not isinstance(components, list):
            _err(errors, "components must be a list of 'name@version'")
        else:
            for dep in components:
                if not isinstance(dep, str) or "@" not in dep:
                    _err(errors, f"component {dep!r}: must be 'name@version'")
                    continue
                dname, _, dver = dep.rpartition("@")
                if not _NAME_RE.match(dname) or not _VERSION_RE.match(dver):
                    _err(errors, f"component {dep!r}: must be 'name@version' with semver")

    # Facet 4 — Capabilities
    capabilities = data.get("capabilities")
    if capabilities is not None:
        if not isinstance(capabilities, list):
            _err(errors, "capabilities must be a list of 'domain/name'")
        else:
            for cap in capabilities:
                if not isinstance(cap, str) or not _CAPABILITY_RE.match(cap):
                    _err(errors, f"capability {cap!r}: must be 'domain/name'")

    # Facet 5 — Permissions (closed set)
    permissions = data.get("permissions")
    if permissions is not None:
        if not isinstance(permissions, list):
            _err(errors, "permissions must be a list")
        else:
            for perm in permissions:
                if perm not in PERMISSIONS:
                    _err(errors,
                         f"permission {perm!r} is not in the closed vocabulary; "
                         f"known: {', '.join(sorted(PERMISSIONS))}")

    # Facet 6 — Resources
    resources = data.get("resources")
    if resources is not None:
        if not isinstance(resources, dict):
            _err(errors, "resources must be a mapping")
        else:
            for key in ("flash_max", "ram_max"):
                if key in resources:
                    try:
                        size = parse_size(resources[key])
                    except ManifestError as exc:
                        _err(errors, f"resources.{key}: {exc}")
                    else:
                        if size <= 0:
                            _err(errors, f"resources.{key}: must be positive")

    return errors


def validate_for_publication(data) -> list:
    """Dev shape plus the publication gates: integrity and compliance."""
    errors = validate_manifest(data)
    if not isinstance(data, dict):
        return errors

    # Facet 7 — Integrity
    integrity = data.get("integrity")
    if not isinstance(integrity, dict) or not isinstance(integrity.get("sha256"), str) \
            or not _SHA256_RE.match(integrity["sha256"]):
        _err(errors, "integrity is required to publish: integrity.sha256 must be 64 hex chars")

    # Facet 8 — Compliance
    compliance = data.get("compliance")
    licenses = compliance.get("licenses") if isinstance(compliance, dict) else None
    if not isinstance(licenses, list) or not licenses \
            or not all(isinstance(x, str) and x for x in licenses):
        _err(errors, "compliance is required to publish: compliance.licenses must be a non-empty list")

    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validate an EmbeddedOS component manifest.")
    parser.add_argument("manifest", help="path to the manifest YAML file")
    parser.add_argument("--publication", action="store_true",
                        help="also enforce the publication gates (integrity, compliance)")
    args = parser.parse_args(argv)

    try:
        import yaml
    except ImportError:
        print("error: pyyaml is required", file=sys.stderr)
        return 2
    try:
        with open(args.manifest, encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
    except OSError as exc:
        print(f"error: cannot read {args.manifest}: {exc}", file=sys.stderr)
        return 2
    except yaml.YAMLError as exc:
        print(f"error: invalid YAML: {exc}", file=sys.stderr)
        return 1

    validator = validate_for_publication if args.publication else validate_manifest
    errors = validator(data)
    if errors:
        print(f"FAIL: {args.manifest}")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {args.manifest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
