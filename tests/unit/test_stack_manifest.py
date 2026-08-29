# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project

"""manifest.json — the org's list of what exists.

Nothing validated it. `scripts/validate-manifest.py` is a Chrome MV3
browser-extension validator that happens to share the filename; run against
this file it fails on `manifest_version`, which is correct behaviour for a
different kind of manifest and no coverage at all for this one.

When the manifest drifts, every consumer drifts with it: sync.sh clones repos
that no longer exist, build-all.sh skips repos nobody added, and the release
docs describe a stack that is not the one shipping.
"""

import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_stack_manifest import (  # noqa: E402
    REQUIRED_PROJECT_FIELDS,
    check_offline,
    load,
)


@pytest.fixture
def manifest():
    return load(ROOT / "manifest.json")


def _minimal(**over):
    m = {
        "version": "1.0.0",
        "org": "embeddedos-org",
        "totalRepos": 1,
        "projects": [{
            "name": "eos", "repo": "embeddedos-org/eos",
            "path": "rtos/eos", "type": "rtos", "tier": 1,
        }],
    }
    m.update(over)
    return m


class TestTheRealManifest:
    """Offline checks only. Reachability needs the network and is a separate,
    opt-in check, so it must not decide whether this suite passes."""

    def test_it_is_self_consistent(self, manifest):
        assert check_offline(manifest) == []

    def test_total_repos_matches_the_entries(self, manifest):
        assert manifest["totalRepos"] == len(manifest["projects"])

    def test_every_project_carries_what_consumers_need(self, manifest):
        for p in manifest["projects"]:
            for field in REQUIRED_PROJECT_FIELDS:
                assert p.get(field) or p.get(field) == 0, \
                    f"{p.get('name')} is missing {field!r}"

    def test_names_are_unique(self, manifest):
        names = [p["name"] for p in manifest["projects"]]
        assert len(names) == len(set(names))

    def test_paths_are_unique(self, manifest):
        """Two projects checked out to one path silently overwrite each
        other during sync."""
        paths = [p["path"] for p in manifest["projects"]]
        assert len(paths) == len(set(paths))


class TestOfflineChecks:
    def test_a_clean_manifest_has_no_problems(self):
        assert check_offline(_minimal()) == []

    def test_a_missing_top_level_field_is_caught(self):
        m = _minimal()
        del m["org"]
        assert any("org" in p for p in check_offline(m))

    def test_a_stale_total_is_caught(self):
        """totalRepos is quoted in the README and the release docs, so a
        stale value is a number people trust."""
        problems = check_offline(_minimal(totalRepos=99))
        assert any("totalRepos" in p for p in problems)

    def test_a_duplicate_name_is_caught(self):
        m = _minimal()
        m["projects"] = m["projects"] * 2
        m["totalRepos"] = 2
        assert any("more than once" in p for p in check_offline(m))

    def test_a_repo_in_another_org_is_caught(self):
        """eVera's entry points at embeddedos-org/eVera, which redirects to
        a different org entirely."""
        m = _minimal()
        m["projects"][0]["repo"] = "SomeoneElse/eos"
        assert any("not under the declared org" in p for p in check_offline(m))

    def test_a_repo_that_disagrees_with_its_name_is_caught(self):
        m = _minimal()
        m["projects"][0]["repo"] = "embeddedos-org/something-else"
        assert any("does not match name" in p for p in check_offline(m))

    def test_a_malformed_repo_string_is_caught(self):
        m = _minimal()
        m["projects"][0]["repo"] = "eos"
        assert any("not 'org/name'" in p for p in check_offline(m))

    def test_a_missing_project_field_is_caught(self):
        m = _minimal()
        del m["projects"][0]["tier"]
        assert any("tier" in p for p in check_offline(m))

    def test_an_empty_project_list_is_caught(self):
        assert check_offline(_minimal(projects=[], totalRepos=0)) != []


class TestNamedButNonexistentComponents:
    """The architecture document lists eSec and eNet among the platform
    components. Neither is a repo, and neither is in the manifest — their
    functionality lives inside eos today (net/ and services/security/).

    This is not a defect to fix here; it is a fact worth pinning so that
    'the manifest is missing eNet' is never mistaken for the reason a build
    failed.
    """

    @pytest.mark.parametrize("component", ["eNet", "eSec"])
    def test_they_are_not_claimed_by_the_manifest(self, manifest, component):
        names = {p["name"] for p in manifest["projects"]}
        assert component not in names, (
            f"{component} is now in the manifest — if the repo was created, "
            f"delete this test; if not, the manifest promises something that "
            f"cannot be cloned"
        )
