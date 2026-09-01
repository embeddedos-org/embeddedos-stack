# SPDX-License-Identifier: MIT
"""Tests for the §10.1 component manifest contract.

The point of a schema is what it *rejects*. Every test here that asserts a
manifest is valid is paired with one that mutates a single field and asserts it
is not — a validator that accepts everything passes a suite of positive cases.
"""

import copy
import importlib.util
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "vcm", Path(__file__).resolve().parents[1] / "scripts"
    / "validate_component_manifest.py")
vcm = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(vcm)


VALID = {
    "apiVersion": "component.embeddedos.org/v1",
    "kind": "Component",
    "metadata": {"name": "enet/wifi", "version": "0.1.0"},
    "compatibility": {"api": "embeddedos/1.x", "arch": ["armv7e-m"]},
    "dependencies": {"eos": ">=0.1.0"},
    "permissions": ["network", "crypto"],
    "resources": {"flash_max": "64KB", "ram_max": 16384},
}


def mutate(**changes):
    doc = copy.deepcopy(VALID)
    for key, value in changes.items():
        if value is vcm:          # sentinel meaning "delete this key"
            doc.pop(key, None)
        else:
            doc[key] = value
    return doc


class TestAccepts:
    def test_a_complete_manifest(self):
        assert vcm.validate(VALID) == {"flash_max": 65536, "ram_max": 16384}

    def test_optional_sections_may_be_absent(self):
        doc = mutate(dependencies=vcm, permissions=vcm, resources=vcm)
        assert vcm.validate(doc) == {}


class TestRejects:
    """Each mutates exactly one thing away from VALID."""

    @pytest.mark.parametrize("doc,fragment", [
        (mutate(apiVersion="component.embeddedos.org/v2"), "apiVersion"),
        (mutate(kind="Profile"), "kind"),
        (mutate(metadata=vcm), "metadata is required"),
        (mutate(compatibility=vcm), "compatibility is required"),
        (mutate(metadata={"version": "0.1.0"}), "metadata.name"),
        (mutate(metadata={"name": "x", "version": "1.0"}), "semantic"),
        (mutate(metadata={"name": "Enet/WiFi", "version": "0.1.0"}), "lowercase"),
        (mutate(compatibility={"arch": ["x"]}), "compatibility.api"),
        (mutate(compatibility={"api": "embeddedos/1.x", "arch": []}), "non-empty"),
        (mutate(dependencies={"eos": 1}), "version range"),
        (mutate(dependencies="eos"), "must be a mapping"),
    ])
    def test_shape_violations(self, doc, fragment):
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate(doc)
        assert fragment in str(e.value)

    def test_a_permission_outside_the_vocabulary(self):
        # The reason permissions are a closed set: an open one cannot be
        # enforced, because nothing downstream can decide whether to grant
        # something it has never heard of.
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate(mutate(permissions=["network", "banana"]))
        assert "banana" in str(e.value)
        assert "closed vocabulary" in str(e.value)

    def test_duplicate_permissions(self):
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate(mutate(permissions=["network", "network"]))
        assert "duplicates" in str(e.value)


class TestSizeParsing:
    @pytest.mark.parametrize("text,expected", [
        ("2MB", 2 * 1024 ** 2),
        ("512KB", 512 * 1024),
        ("1GB", 1024 ** 3),
        ("1048576", 1048576),
        ("64 KB", 65536),
        ("1.5MB", int(1.5 * 1024 ** 2)),
        (4096, 4096),
        ("0", 0),
    ])
    def test_accepted_forms(self, text, expected):
        assert vcm.parse_size(text) == expected

    def test_units_are_binary(self):
        # Every linker and datasheet in this domain means 1024 by KB. A decimal
        # reading would understate a budget by 2.4% at MB and silently pass a
        # component that does not fit.
        assert vcm.parse_size("1KB") == 1024
        assert vcm.parse_size("1MB") == 1048576

    @pytest.mark.parametrize("bad", ["2 gigabytes", "MB", "-1", "", "2MB extra", None])
    def test_unparseable_sizes_raise(self, bad):
        # Refusing is deliberate. A budget nobody can parse is more dangerous
        # than one that is absent: the build would compare against a number
        # nobody intended.
        with pytest.raises(vcm.ManifestError):
            vcm.parse_size(bad)

    def test_a_boolean_is_not_a_size(self):
        # bool is a subclass of int in Python; without an explicit check,
        # `flash_max: true` would silently become 1 byte.
        with pytest.raises(vcm.ManifestError):
            vcm.parse_size(True)


class TestPublicationRequirements:
    """integrity and compliance are required only to publish."""

    def test_a_development_manifest_needs_neither(self):
        # Demanding them early pushes people to write placeholder hashes, which
        # is worse than absence — a placeholder looks satisfied.
        assert vcm.validate(VALID) is not None

    def test_publication_requires_integrity(self):
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate_for_publication(VALID)
        assert "integrity" in str(e.value)

    def test_publication_requires_compliance(self):
        doc = mutate(integrity={"sha256": "a" * 64})
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate_for_publication(doc)
        assert "compliance" in str(e.value)

    def test_integrity_needs_a_hash_or_signature(self):
        doc = mutate(integrity={"provenance": "somewhere"},
                     compliance={"license": "MIT"})
        with pytest.raises(vcm.ManifestError) as e:
            vcm.validate_for_publication(doc)
        assert "sha256 or signature" in str(e.value)

    def test_a_publishable_manifest_passes(self):
        doc = mutate(integrity={"sha256": "a" * 64},
                     compliance={"license": "MIT", "sbom": "sbom.spdx.json"})
        assert vcm.validate_for_publication(doc) == {"flash_max": 65536,
                                                     "ram_max": 16384}


class TestTheShippedExample:
    def test_manifests_enet_wifi_is_valid(self):
        # The example in manifests/ must stay valid, or the documentation and
        # the validator have drifted apart.
        yaml = pytest.importorskip("yaml")
        path = Path(__file__).resolve().parents[1] / "manifests" / "enet-wifi.yml"
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert vcm.validate(doc) == {"flash_max": 65536, "ram_max": 16384}
