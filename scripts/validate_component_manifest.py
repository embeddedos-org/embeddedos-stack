#!/usr/bin/env python3
"""Validate an EmbeddedOS component manifest against the §10.1 contract.

§10 of the v2.0 master design states the rule this format serves:

    Repositories should not be the dependency API.

A component is the unit of dependency. Several components can live in one
repository -- `eos` owns the kernel, `net/`, `services/crypto/` and the
filesystem, each separately consumable -- which is precisely why the manifest
and not the repository is the thing a resolver reads.

Shape only. A manifest may declare `flash_max: 2MB` and the component may not
fit; that comparison needs linker output and belongs to the build.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

API_VERSION = "component.embeddedos.org/v1"
KIND = "Component"

#: Permissions are a closed set on purpose. An open one cannot be enforced: if a
#: manifest may request `banana`, nothing downstream can decide whether to grant
#: it and the field is documentation rather than a control. Adding a permission
#: is an edit here, which makes it visible in review.
PERMISSIONS = frozenset({
    "network", "bluetooth", "camera", "microphone", "display", "storage",
    "gpio", "i2c", "spi", "uart", "can", "usb", "adc", "pwm",
    "crypto", "secure-storage", "ota", "power-management", "watchdog", "rtc",
})

#: Binary units, because that is what every linker and datasheet in this domain
#: means by KB.
_UNITS = {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}
_SIZE_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*(B|KB|MB|GB)?\s*$", re.IGNORECASE)

#: Semantic version, major.minor.patch with an optional pre-release suffix.
_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")

#: A component reference: `name` or `namespace/name`, lowercase and dashed.
_COMPONENT_RE = re.compile(r"^[a-z][a-z0-9-]*(?:/[a-z][a-z0-9-]*)*$")


class ManifestError(Exception):
    """A manifest violated the contract. The message names the field."""


def parse_size(value) -> int:
    """Bytes from `2MB`, `512 KB`, or a bare integer.

    Raises rather than guessing. A budget that cannot be parsed is more
    dangerous than one that is absent, because the build would compare against
    a number nobody intended.
    """
    if isinstance(value, bool):
        raise ManifestError("size must be a number or string, not a boolean")
    if isinstance(value, int):
        if value < 0:
            raise ManifestError("size must not be negative: %d" % value)
        return value
    if not isinstance(value, str):
        raise ManifestError("size must be a number or string, got %s"
                            % type(value).__name__)
    match = _SIZE_RE.match(value)
    if not match:
        raise ManifestError(
            "size %r is not a byte count; use 2MB, 512KB or a plain integer"
            % value)
    amount, unit = match.group(1), (match.group(2) or "B").upper()
    return int(float(amount) * _UNITS[unit])


def _require_mapping(node, field: str) -> dict:
    if not isinstance(node, dict):
        raise ManifestError("%s must be a mapping, got %s"
                            % (field, type(node).__name__))
    return node


def _validate_metadata(meta: dict) -> None:
    for key in ("name", "version"):
        if key not in meta:
            raise ManifestError("metadata.%s is required" % key)
    name = meta["name"]
    if not isinstance(name, str) or not _COMPONENT_RE.match(name):
        raise ManifestError(
            "metadata.name %r must be lowercase, dash-separated, optionally "
            "namespaced as namespace/name" % (name,))
    version = meta["version"]
    if not isinstance(version, str) or not _VERSION_RE.match(version):
        raise ManifestError(
            "metadata.version %r must be semantic: major.minor.patch"
            % (version,))


def _validate_compatibility(compat: dict) -> None:
    if "api" not in compat:
        raise ManifestError(
            "compatibility.api is required -- a resolver cannot tell whether "
            "a component fits a target without it")
    api = compat["api"]
    if not isinstance(api, str) or not api.strip():
        raise ManifestError("compatibility.api must be a non-empty string")
    arches = compat.get("arch")
    if arches is not None:
        if not isinstance(arches, list) or not arches:
            raise ManifestError(
                "compatibility.arch must be a non-empty list when present")
        for a in arches:
            if not isinstance(a, str) or not a.strip():
                raise ManifestError("compatibility.arch entries must be strings")


def _validate_permissions(perms) -> None:
    if not isinstance(perms, list):
        raise ManifestError("permissions must be a list")
    for p in perms:
        if not isinstance(p, str):
            raise ManifestError("permissions entries must be strings")
        if p not in PERMISSIONS:
            raise ManifestError(
                "permission %r is not in the closed vocabulary; known: %s"
                % (p, ", ".join(sorted(PERMISSIONS))))
    if len(set(perms)) != len(perms):
        dupes = sorted({p for p in perms if perms.count(p) > 1})
        raise ManifestError("permissions contains duplicates: %s"
                            % ", ".join(dupes))


def _validate_dependencies(deps) -> None:
    deps = _require_mapping(deps, "dependencies")
    for name, spec in deps.items():
        if not _COMPONENT_RE.match(str(name)):
            raise ManifestError("dependency name %r is not a component "
                                "reference" % (name,))
        if not isinstance(spec, str) or not spec.strip():
            raise ManifestError(
                "dependency %s must map to a version range string" % name)


def _validate_resources(res) -> dict:
    res = _require_mapping(res, "resources")
    parsed = {}
    for key in ("flash_max", "ram_max", "storage_max"):
        if key in res:
            parsed[key] = parse_size(res[key])
    return parsed


def validate(doc) -> dict:
    """Validate a parsed manifest. Returns normalised resource byte counts."""
    doc = _require_mapping(doc, "manifest")

    if doc.get("apiVersion") != API_VERSION:
        raise ManifestError("apiVersion must be %r, got %r"
                            % (API_VERSION, doc.get("apiVersion")))
    if doc.get("kind") != KIND:
        raise ManifestError("kind must be %r, got %r" % (KIND, doc.get("kind")))

    if "metadata" not in doc:
        raise ManifestError("metadata is required (§10.1 Identity)")
    _validate_metadata(_require_mapping(doc["metadata"], "metadata"))

    if "compatibility" not in doc:
        raise ManifestError("compatibility is required (§10.1 Compatibility)")
    _validate_compatibility(_require_mapping(doc["compatibility"],
                                             "compatibility"))

    if "dependencies" in doc:
        _validate_dependencies(doc["dependencies"])
    if "permissions" in doc:
        _validate_permissions(doc["permissions"])

    resources = _validate_resources(doc["resources"]) if "resources" in doc else {}
    return resources


def validate_for_publication(doc) -> dict:
    """Additionally require the fields the registry cannot accept without.

    Kept separate from validate() so a component under development is not
    pushed into writing placeholder hashes and licences. A placeholder is worse
    than an absence: it looks like a satisfied requirement.
    """
    resources = validate(doc)
    for field, facet in (("integrity", "Integrity"), ("compliance", "Compliance")):
        if field not in doc:
            raise ManifestError(
                "%s is required to publish (§10.1 %s)" % (field, facet))
        _require_mapping(doc[field], field)
    if "license" not in doc["compliance"]:
        raise ManifestError("compliance.license is required to publish")
    if not any(k in doc["integrity"] for k in ("sha256", "signature")):
        raise ManifestError(
            "integrity needs at least one of sha256 or signature to publish")
    return resources


def _load(path: Path):
    try:
        import yaml
    except ImportError:
        print("ERROR: PyYAML is required (pip install pyyaml)", file=sys.stderr)
        raise SystemExit(2)
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("ERROR: %s not found" % path, file=sys.stderr)
        raise SystemExit(2)
    except yaml.YAMLError as e:
        print("ERROR: %s is not valid YAML: %s" % (path, e), file=sys.stderr)
        raise SystemExit(2)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--publication", action="store_true",
                    help="also require the integrity and compliance fields "
                         "the registry needs")
    args = ap.parse_args(argv)

    doc = _load(args.manifest)
    checker = validate_for_publication if args.publication else validate
    try:
        resources = checker(doc)
    except ManifestError as e:
        print("FAIL: %s: %s" % (args.manifest, e))
        return 1

    name = doc["metadata"]["name"]
    version = doc["metadata"]["version"]
    print("OK: %s %s" % (name, version))
    for key, value in sorted(resources.items()):
        print("    %-12s %d bytes" % (key, value))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
