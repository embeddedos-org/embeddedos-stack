# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project

"""scripts/kev_scan.py — no network; the catalog is passed in or the download is stubbed."""

import io
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import kev_scan  # noqa: E402
from kev_scan import find_hits  # noqa: E402


def test_own_package_is_not_brocade_fabric_os():
    assert find_hits([("CVE-2025-1976", "Brocade Fabric OS")], {"efab"}) == []


def test_github_script_is_not_git():
    assert find_hits([("CVE-2025-48384", "Git")], {"actions/github-script"}) == []


def test_product_tokens_inside_dependency_match():
    hits = find_hits([("CVE-2021-44228", "Log4j2")], {"log4j2-core"})
    assert hits == [("CVE-2021-44228", "Log4j2", "log4j2-core")]


def test_dependency_tokens_inside_product_match():
    hits = find_hits([("CVE-2025-48384", "Git")], {"git"})
    assert hits == [("CVE-2025-48384", "Git", "git")]


def test_multi_word_product_matches_contiguously_only():
    entries = [("CVE-X", "HTTP Server")]
    assert find_hits(entries, {"apache-http-server"}) == [("CVE-X", "HTTP Server", "apache-http-server")]
    assert find_hits(entries, {"http-proxy-server"}) == []


def test_products_shorter_than_three_chars_are_skipped():
    assert find_hits([("CVE-Y", "OS")], {"os"}) == []


# --- main(): a scan with nothing to compare must not pass (#48) -------------
# The catalog rows below are fixtures, not statements about the real catalog.

CATALOG = "cveID,vendorProject,product\nCVE-0000-0001,ExampleVendor,ExampleProduct\n"


def run_main(monkeypatch, tmp_path, catalog_body, components):
    """Run kev_scan.main() on a CycloneDX SBOM with the download stubbed."""
    monkeypatch.setattr(
        kev_scan.urllib.request, "urlopen",
        lambda req, timeout=None: io.BytesIO(catalog_body.encode("utf-8")),
    )
    sbom = tmp_path / "sbom.cyclonedx.json"
    sbom.write_text(json.dumps({"components": [{"name": n} for n in components]}))
    return kev_scan.main(str(sbom))


def test_main_reports_a_match(monkeypatch, tmp_path, capsys):
    assert run_main(monkeypatch, tmp_path, CATALOG, ["exampleproduct"]) == 1
    assert "CVE-0000-0001" in capsys.readouterr().out


def test_main_passes_when_both_sides_were_read(monkeypatch, tmp_path, capsys):
    assert run_main(monkeypatch, tmp_path, CATALOG, ["unrelated"]) == 0
    assert "no CISA KEV matches" in capsys.readouterr().out


@pytest.mark.parametrize("body", [
    "<!DOCTYPE html><html><body>Access denied</body></html>",
    "",
    "cveId,vendorProject,product\nCVE-0000-0001,ExampleVendor,ExampleProduct\n",
    "cveID,vendorProject,product\n",
    "cveID,vendorProject,product\n,ExampleVendor,\n",
    "cveID,vendorProject,product\nCVE-0000-0002,ExampleVendor,OS\nCVE-0000-0003,ExampleVendor,***\n",
], ids=["html-page", "empty-body", "renamed-column", "header-only", "blank-rows",
        "no-matchable-product"])
def test_main_fails_when_the_download_is_not_the_catalog(monkeypatch, tmp_path, capsys, body):
    assert run_main(monkeypatch, tmp_path, body, ["exampleproduct"]) == 2
    out = capsys.readouterr().out
    assert "::error::" in out
    assert "no CISA KEV matches" not in out


def test_main_reads_a_catalog_that_starts_with_a_byte_order_mark(monkeypatch, tmp_path, capsys):
    assert run_main(monkeypatch, tmp_path, "\ufeff" + CATALOG, ["exampleproduct"]) == 1
    assert "CVE-0000-0001" in capsys.readouterr().out


@pytest.mark.parametrize("components", [[], ["---"]], ids=["none", "no-tokens"])
def test_main_fails_when_the_sbom_names_no_component(monkeypatch, tmp_path, capsys, components):
    assert run_main(monkeypatch, tmp_path, CATALOG, components) == 2
    out = capsys.readouterr().out
    assert "::error::SBOM names no component" in out
    assert "no CISA KEV matches" not in out
