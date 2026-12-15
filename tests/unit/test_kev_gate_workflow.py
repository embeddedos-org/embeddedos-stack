# SPDX-License-Identifier: MIT
# Copyright (c) 2026 EoS Project

"""The unified build's KEV gate must scan without depending on artifact storage.

From 2026-11-02 to 2026-11-15 the gate's SBOM step failed on the artifact
quota (anchore/sbom-action uploads by default) and the scan step was skipped
(#46). These tests read the workflow file; no network.
"""

import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
# The unified build (old unified-build.yml) now lives in ci.yml.
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"

SBOM_STEP = "Generate CycloneDX SBOM"
SCAN_STEP = "Scan SBOM against CISA KEV catalog"


def _kev_gate_steps():
    workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    return workflow["jobs"]["kev-gate"]["steps"]


def _step(name):
    matches = [s for s in _kev_gate_steps() if s.get("name") == name]
    assert len(matches) == 1, f"expected exactly one step named {name!r}"
    return matches[0]


def test_sbom_step_does_not_upload_an_artifact():
    step = _step(SBOM_STEP)
    assert step["uses"].startswith("anchore/sbom-action@")
    assert step["with"]["upload-artifact"] is False


def test_sbom_step_writes_the_file_the_scan_reads():
    output_file = _step(SBOM_STEP)["with"]["output-file"]
    assert _step(SCAN_STEP)["run"].split()[-1] == output_file


def test_scan_step_follows_the_sbom_step_unconditionally():
    names = [s.get("name") for s in _kev_gate_steps()]
    assert names.index(SCAN_STEP) == names.index(SBOM_STEP) + 1
    scan = _step(SCAN_STEP)
    assert "if" not in scan
    assert "continue-on-error" not in scan


def test_gate_job_does_not_upload_artifacts_at_all():
    for step in _kev_gate_steps():
        assert "upload-artifact" not in step.get("uses", "")
