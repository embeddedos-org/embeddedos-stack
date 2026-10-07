# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project
"""Tests for scripts/validate_component_manifest.py.

Every accept case is paired with a reject case mutating exactly one field —
a validator that accepts everything passes a suite of positive tests, so the
negative half is the half that matters.
"""

import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from validate_component_manifest import (
    parse_size,
    validate_for_publication,
    validate_manifest,
    ManifestError,
)

MANIFESTS_DIR = os.path.join(os.path.dirname(__file__), "..", "manifests")


def good_manifest():
    return {
        "apiVersion": "components.embeddedos.org/v1",
        "kind": "Component",
        "metadata": {"name": "enet/wifi", "version": "1.0.0"},
        "target": {"board": "generic-esp32s3", "arch": "xtensa"},
        "components": ["eos/hal@1.0.0"],
        "capabilities": ["net/wifi"],
        "permissions": ["wifi", "network"],
        "resources": {"flash_max": "256KB", "ram_max": "64KB"},
    }


def good_published():
    m = good_manifest()
    m["integrity"] = {"sha256": "a" * 64}
    m["compliance"] = {"licenses": ["MIT"]}
    return m


def mutate(manifest, *path, value):
    m = copy.deepcopy(manifest)
    node = m
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return m


# --- happy paths -----------------------------------------------------------

def test_valid_dev_manifest_passes():
    assert validate_manifest(good_manifest()) == []


def test_valid_publication_manifest_passes():
    assert validate_for_publication(good_published()) == []


def test_minimal_manifest_passes():
    m = {"apiVersion": "components.embeddedos.org/v1", "kind": "Component",
         "metadata": {"name": "x", "version": "0.0.1"}}
    assert validate_manifest(m) == []


def test_prerelease_version_passes():
    assert validate_manifest(mutate(good_manifest(), "metadata", "version", value="1.0.0-rc.1")) == []


def test_slash_name_passes():
    assert validate_manifest(mutate(good_manifest(), "metadata", "name", value="enet/wifi")) == []


def test_empty_permissions_list_passes():
    assert validate_manifest(mutate(good_manifest(), "permissions", value=[])) == []


def test_worked_example_validates():
    import yaml
    with open(os.path.join(MANIFESTS_DIR, "enet-wifi.yml"), encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    assert validate_manifest(data) == []


# --- identity ---------------------------------------------------------------

def test_wrong_apiversion_rejected():
    assert validate_manifest(mutate(good_manifest(), "apiVersion", value="v2")) != []


def test_missing_kind_rejected():
    m = good_manifest()
    del m["kind"]
    assert validate_manifest(m) != []


def test_missing_metadata_rejected():
    m = good_manifest()
    del m["metadata"]
    assert validate_manifest(m) != []


def test_bad_name_rejected():
    assert validate_manifest(mutate(good_manifest(), "metadata", "name", value="Bad Name!")) != []


def test_missing_version_rejected():
    m = good_manifest()
    del m["metadata"]["version"]
    assert validate_manifest(m) != []


def test_bad_version_rejected():
    assert validate_manifest(mutate(good_manifest(), "metadata", "version", value="1.0")) != []


def test_unknown_top_level_field_rejected():
    assert validate_manifest(mutate(good_manifest(), "premissions", value=["wifi"])) != []


# --- permissions (closed set) -------------------------------------------------

def test_unknown_permission_rejected():
    errs = validate_manifest(mutate(good_manifest(), "permissions", value=["banana"]))
    assert errs != [] and any("banana" in e for e in errs)


def test_permissions_not_a_list_rejected():
    assert validate_manifest(mutate(good_manifest(), "permissions", value="wifi")) != []


# --- resources / sizes ----------------------------------------------------------

def test_parse_size_units():
    assert parse_size("512B") == 512
    assert parse_size("1KB") == 1024
    assert parse_size("2MB") == 2 * 1024 * 1024
    assert parse_size("1GB") == 1024 ** 3
    assert parse_size("256kb") == 256 * 1024  # case-insensitive


def test_size_bool_rejected():
    with pytest.raises(ManifestError):
        parse_size(True)


def test_size_int_rejected():
    with pytest.raises(ManifestError):
        parse_size(2048)


def test_size_unknown_unit_rejected():
    with pytest.raises(ManifestError):
        parse_size("2XB")


def test_size_negative_rejected():
    with pytest.raises(ManifestError):
        parse_size("-1KB")


def test_resources_bool_flash_rejected():
    assert validate_manifest(mutate(good_manifest(), "resources", "flash_max", value=True)) != []


def test_resources_bad_unit_rejected():
    assert validate_manifest(mutate(good_manifest(), "resources", "ram_max", value="64XB")) != []


# --- dependencies / capabilities / target ---------------------------------------

def test_bad_dependency_ref_rejected():
    assert validate_manifest(mutate(good_manifest(), "components", value=["eos/hal"])) != []


def test_dependency_not_a_list_rejected():
    assert validate_manifest(mutate(good_manifest(), "components", value="eos/hal@1.0.0")) != []


def test_capability_without_slash_rejected():
    assert validate_manifest(mutate(good_manifest(), "capabilities", value=["wifi"])) != []


def test_target_board_nonstring_rejected():
    assert validate_manifest(mutate(good_manifest(), "target", "board", value=42)) != []


def test_missing_target_ok():
    m = good_manifest()
    del m["target"]
    assert validate_manifest(m) == []


def test_non_mapping_rejected():
    assert validate_manifest(["not", "a", "mapping"]) != []


# --- publication gates ------------------------------------------------------------

def test_publication_requires_integrity():
    errs = validate_for_publication(good_manifest())
    assert any("integrity" in e for e in errs)


def test_publication_requires_compliance():
    m = good_published()
    del m["compliance"]
    errs = validate_for_publication(m)
    assert any("compliance" in e for e in errs)


def test_publication_rejects_short_sha():
    m = good_published()
    m["integrity"]["sha256"] = "abc123"
    assert validate_for_publication(m) != []


def test_publication_rejects_nonhex_sha():
    m = good_published()
    m["integrity"]["sha256"] = "z" * 64
    assert validate_for_publication(m) != []


def test_publication_rejects_empty_licenses():
    m = good_published()
    m["compliance"]["licenses"] = []
    assert validate_for_publication(m) != []


def test_dev_validation_ignores_missing_integrity():
    # integrity/compliance absence is fine for dev — placeholders are worse
    # than absence.
    assert validate_manifest(good_manifest()) == []


# --- CLI --------------------------------------------------------------------------

def test_cli_good_manifest_exit_zero(tmp_path):
    import yaml
    from validate_component_manifest import main
    p = tmp_path / "m.yml"
    p.write_text(yaml.safe_dump(good_manifest()), encoding="utf-8")
    assert main([str(p)]) == 0


def test_cli_bad_manifest_exit_one(tmp_path, capsys):
    import yaml
    from validate_component_manifest import main
    bad = mutate(good_manifest(), "permissions", value=["banana"])
    p = tmp_path / "m.yml"
    p.write_text(yaml.safe_dump(bad), encoding="utf-8")
    assert main([str(p)]) == 1
    assert "banana" in capsys.readouterr().out


def test_cli_publication_flag(tmp_path):
    import yaml
    from validate_component_manifest import main
    p = tmp_path / "m.yml"
    p.write_text(yaml.safe_dump(good_manifest()), encoding="utf-8")
    assert main([str(p), "--publication"]) == 1  # dev manifest lacks integrity
    p.write_text(yaml.safe_dump(good_published()), encoding="utf-8")
    assert main([str(p), "--publication"]) == 0
