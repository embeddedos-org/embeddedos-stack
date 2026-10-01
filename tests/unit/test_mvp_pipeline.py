"""scripts/mvp_pipeline.py: the parts that decide verdicts, without the tools."""
import importlib.util
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit

_spec = importlib.util.spec_from_file_location(
    "mvp_pipeline", Path(__file__).resolve().parents[2] / "scripts" / "mvp_pipeline.py")
mvp = importlib.util.module_from_spec(_spec)
sys.modules["mvp_pipeline"] = mvp  # dataclasses resolve the module by name
_spec.loader.exec_module(mvp)


def test_trace_is_the_executed_intents_in_order():
    out = "\n".join([
        "2026-10-01 [INFO] [fw.service] started",
        "[effector] #1 cursor.left via move_left -> cursor=(40,50) selections=0 active=no",
        "[effector] #2 select via select -> cursor=(40,50) selections=1 active=no",
        "[WARN] [tool_reg] tool not found: move_right",          # not executed
        "[effector] final cursor=(40,50) selections=1 active=no actions=2",
    ])
    assert mvp.parse_effector_trace(out) == ["move_left", "select"]


def test_no_effector_lines_is_an_empty_trace():
    assert mvp.parse_effector_trace("[WARN] [tool_reg] tool not found: move_left") == []


def test_limits_pass_only_when_every_requirement_holds():
    good = {"track_peak_torque_abs_nm": 2.1, "track_peak_speed_rad_s": 2.5,
            "setpoints_reached_fraction": 1.0, "range_violation": 0.0, "torque_saturated_fraction": 0.0}
    assert mvp.check_limits(good) == []
    assert mvp.check_limits({**good, "track_peak_torque_abs_nm": 3.2}) == ["track_peak_torque_abs_nm=3.2 not <= 3"]
    assert mvp.check_limits({**good, "setpoints_reached_fraction": 0.9}) == [
        "setpoints_reached_fraction=0.9 not >= 1"]


def test_a_missing_metric_is_a_violation_not_a_pass():
    assert mvp.check_limits({}) == [f"{m} missing" for m, _, _ in mvp.TRACKING_LIMITS]


def test_a_stage_that_crashes_fails_the_run(tmp_path, monkeypatch):
    def boom(args):
        raise RuntimeError("kaboom")
    monkeypatch.setattr(mvp, "STAGES", [boom])
    assert mvp.main(["--ecad", str(tmp_path), "--out", str(tmp_path / "out")]) == 1


def test_blocked_fails_only_under_strict(tmp_path, monkeypatch):
    monkeypatch.setattr(mvp, "STAGES", [lambda args: mvp.Stage("x", mvp.BLOCKED, "no tool")])
    assert mvp.main(["--ecad", str(tmp_path), "--out", str(tmp_path / "a")]) == 0
    assert mvp.main(["--ecad", str(tmp_path), "--out", str(tmp_path / "b"), "--strict"]) == 1
