# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project

"""scripts/kev_scan.py matching — no network; the catalog is passed in."""

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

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
