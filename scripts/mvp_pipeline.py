#!/usr/bin/env python3
"""EmbeddedOS MVP pipeline: one run through every stage, with evidence.

    ePhysicalAI-PCB-Hardware-Designs design data -> neural intents (eNI) -> physical simulation (MuJoCo)
    -> image output, plus the firmware path: ebuild -> EoS kernel on QEMU

Each stage runs a real tool from its own repository and records what it did:
PASS, FAIL, or BLOCKED. BLOCKED means a tool or input this machine does not
have, and is never reported as a pass. The script fails if any stage FAILs.
With --strict, any BLOCKED stage fails it too.

    python3 scripts/mvp_pipeline.py \\
        --ecad ~/eos/ePhysicalAI-PCB-Hardware-Designs \\
        --eni-bin ~/eos/eNI/build/cli/eni \\
        --out /tmp/mvp

Stages:
  1. ecad.golden  robotic_joint_001's MuJoCo statics reproduce the
                  closed-form holding torque (REF-MECH-001).
  2. firmware     ebuild init + ebuild sim: the rtos template boots on the
                  EoS kernel under QEMU and prints its consumer output.
  3. neural       eNI run-fw decodes simulated intents and executes them;
                  the executed intent trace is captured.
  4. physical     that live trace drives robotic_joint_001 in closed loop
                  (intent_tracking scenario) and must meet REQ-MECH-006..010.
  5. image        the final pose is rendered to PNG with MuJoCo's renderer.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

PASS, FAIL, BLOCKED = "PASS", "FAIL", "BLOCKED"
JOINT_ITEM = Path("datasets/cad/robotic_joint_001")
EFFECTOR_LINE = re.compile(r"^\[effector\] #\d+ \S+ via (?P<intent>[a-z_]+) ->")
# The tracking requirements REQ-MECH-006..010, as (metric, operator, limit).
TRACKING_LIMITS = (
    ("track_peak_torque_abs_nm", "<=", 3.0),
    ("track_peak_speed_rad_s", "<=", 5.0),
    ("setpoints_reached_fraction", ">=", 1.0),
    ("range_violation", "<=", 0.0),
    ("torque_saturated_fraction", "<=", 0.0),
)


@dataclass
class Stage:
    name: str
    verdict: str = BLOCKED
    summary: str = ""
    evidence: Dict[str, Any] = field(default_factory=dict)


def run(cmd: List[str], cwd: Optional[Path] = None, timeout: float = 600,
        env: Optional[Dict[str, str]] = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                          env={**os.environ, **(env or {})})


def parse_effector_trace(output: str) -> List[str]:
    """Intents eNI actually executed, in order, from its [effector] lines."""
    return [m.group("intent") for line in output.splitlines()
            if (m := EFFECTOR_LINE.match(line.strip()))]


def check_limits(metrics: Dict[str, float]) -> List[str]:
    """Human-readable violations of TRACKING_LIMITS; empty when all hold."""
    problems = []
    for metric, op, limit in TRACKING_LIMITS:
        if metric not in metrics:
            problems.append(f"{metric} missing")
            continue
        value = metrics[metric]
        ok = value <= limit if op == "<=" else value >= limit
        if not ok:
            problems.append(f"{metric}={value:g} not {op} {limit:g}")
    return problems


def load_joint_script(ecad: Path):
    from importlib import util
    spec = util.spec_from_file_location("joint_dynamics", ecad / JOINT_ITEM / "simulation" / "joint_dynamics.py")
    module = util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class MissingEntryError(LookupError):
    """An ePhysicalAI-PCB-Hardware-Designs record the pipeline depends on is not in the file it should be in."""


def find_entry(records: List[Dict[str, Any]], key: str, wanted: str, source: Path) -> Dict[str, Any]:
    """Return the record whose ``key`` equals ``wanted``, naming what is missing if none does."""
    for record in records:
        if record.get(key) == wanted:
            return record
    raise MissingEntryError(f"{key} {wanted} not found in {source}")


def tracking_scenario(ecad: Path, intents: List[str]) -> Dict[str, Any]:
    path = ecad / JOINT_ITEM / "requirements" / "requirements.json"
    requirements = json.loads(path.read_text(encoding="utf-8"))
    entry = find_entry(requirements["requirements"], "requirement_id", "REQ-MECH-006", path)
    scenario = dict(entry["scenario"])
    scenario["intents"] = intents
    return scenario


def stage_ecad(args) -> Stage:
    st = Stage("ecad.golden")
    try:
        import mujoco  # noqa: F401
    except ImportError:
        st.summary = "mujoco is not installed (pip install mujoco)"
        return st
    script = load_joint_script(args.ecad)
    model = str(args.ecad / JOINT_ITEM / "derived" / "mechanical" / "robotic_joint_001.mjcf.xml")
    metrics = script.static_sweep(script.load(model, {"name": "static_sweep"}), {"name": "static_sweep"})
    golden_path = args.ecad / JOINT_ITEM / "validation" / "golden" / "cases.json"
    golden = json.loads(golden_path.read_text(encoding="utf-8"))
    case = find_entry(golden["cases"], "id", "REF-MECH-001", golden_path)
    expected = case["expected_metrics"]["static_torque_at_zero_nm"]
    got = metrics["static_torque_at_zero_nm"]
    st.evidence = {"static_torque_at_zero_nm": got, "expected": expected["value"],
                   "tolerance": expected["absolute_tolerance"]}
    ok = abs(got - expected["value"]) <= expected["absolute_tolerance"]
    st.verdict = PASS if ok else FAIL
    st.summary = f"holding torque {got:.9f} N*m vs closed form {expected['value']:.9f}"
    return st


def stage_firmware(args) -> Stage:
    st = Stage("firmware")
    missing = [t for t in ("ebuild", "arm-none-eabi-gcc", "qemu-system-arm") if not shutil.which(t)]
    if missing:
        st.summary = f"not on PATH: {', '.join(missing)}"
        return st
    work = Path(tempfile.mkdtemp(prefix="mvp-fw-", dir=args.out))
    init = run(["ebuild", "init", "mvp-app", "--template", "rtos", "--target", "stm32f4"], cwd=work)
    if init.returncode != 0:
        st.verdict, st.summary = FAIL, f"ebuild init failed: {init.stderr.strip()[-300:]}"
        return st
    sim = run(["ebuild", "sim", "--expect", r"id=3 value=40", "--timeout", "60"], cwd=work / "mvp-app")
    lines = [line for line in sim.stdout.splitlines() if line.startswith("[")]
    st.evidence = {"exit_code": sim.returncode, "guest_output": lines[:12]}
    st.verdict = PASS if sim.returncode == 0 else FAIL
    st.summary = "EoS kernel booted on QEMU and the app printed its output" if st.verdict == PASS \
        else f"ebuild sim exit {sim.returncode}: {(sim.stderr or sim.stdout).strip()[-300:]}"
    return st


def stage_neural(args) -> Stage:
    st = Stage("neural")
    if not args.eni_bin or not Path(args.eni_bin).is_file():
        st.summary = "eNI CLI not found (build eNI and pass --eni-bin)"
        return st
    res = run([str(args.eni_bin), "run-fw", "30"], timeout=120)
    trace = parse_effector_trace(res.stdout)
    not_found = res.stdout.count("tool not found") + res.stderr.count("tool not found")
    st.evidence = {"exit_code": res.returncode, "executed_intents": trace, "tool_not_found": not_found}
    if res.returncode != 0 or not trace or not_found:
        st.verdict = FAIL
        st.summary = f"exit {res.returncode}, {len(trace)} executed intents, {not_found} 'tool not found'"
    else:
        st.verdict = PASS
        st.summary = f"{len(trace)} decoded intents executed"
    args.trace = trace
    return st


def stage_physical(args) -> Stage:
    st = Stage("physical")
    if not getattr(args, "trace", None):
        st.summary = "no executed intent trace from the neural stage"
        return st
    try:
        import mujoco  # noqa: F401
    except ImportError:
        st.summary = "mujoco is not installed"
        return st
    script = load_joint_script(args.ecad)
    model = str(args.ecad / JOINT_ITEM / "derived" / "mechanical" / "robotic_joint_001.mjcf.xml")
    scenario = tracking_scenario(args.ecad, args.trace)
    metrics = script.intent_tracking(script.load(model, scenario), scenario)
    problems = check_limits(metrics)
    st.evidence = {"intents": args.trace, "metrics": metrics, "violations": problems}
    st.verdict = FAIL if problems else PASS
    st.summary = ("live eNI trace tracked within REQ-MECH-006..010" if not problems
                  else "; ".join(problems))
    args.final_angle = metrics["final_angle_rad"]
    return st


def stage_image(args) -> Stage:
    st = Stage("image")
    if getattr(args, "final_angle", None) is None:
        st.summary = "no final pose from the physical stage"
        return st
    import mujoco
    model = mujoco.MjModel.from_xml_path(str(args.ecad / JOINT_ITEM / "derived" / "mechanical" / "robotic_joint_001.mjcf.xml"))
    data = mujoco.MjData(model)
    data.qpos[0] = args.final_angle
    mujoco.mj_forward(model, data)
    try:
        renderer = mujoco.Renderer(model, 480, 640)
        camera = mujoco.MjvCamera()
        camera.lookat[:] = [0.15, 0.03, 0.15]
        camera.distance, camera.azimuth, camera.elevation = 0.9, 90.0, -15.0
        renderer.update_scene(data, camera)
        pixels = renderer.render()
    except Exception as exc:  # no OpenGL context on this machine
        st.summary = f"MuJoCo could not open a GL context ({type(exc).__name__}); set MUJOCO_GL=egl or osmesa"
        return st
    try:
        from PIL import Image
    except ImportError:
        st.summary = "Pillow is not installed (pip install pillow)"
        return st
    out = args.out / "robotic_joint_001_final_pose.png"
    Image.fromarray(pixels).save(out)
    nonblank = int(pixels.std() > 1.0)
    st.evidence = {"png": str(out), "shape": list(pixels.shape), "pixel_std": float(pixels.std())}
    st.verdict = PASS if nonblank else FAIL
    st.summary = f"rendered {out.name} ({pixels.shape[1]}x{pixels.shape[0]})" if nonblank else "rendered a blank image"
    return st


STAGES: List[Callable] = [stage_ecad, stage_firmware, stage_neural, stage_physical, stage_image]


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ecad", type=Path, required=True, help="ePhysicalAI-PCB-Hardware-Designs checkout")
    parser.add_argument("--eni-bin", type=Path, default=None, help="built eNI CLI (eni)")
    parser.add_argument("--out", type=Path, required=True, help="directory for evidence")
    parser.add_argument("--strict", action="store_true", help="treat BLOCKED stages as failures")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    args.ecad = args.ecad.resolve()
    results = []
    for fn in STAGES:
        try:
            stage = fn(args)
        except Exception as exc:  # a crash is a failure, never a skip
            stage = Stage(fn.__name__.replace("stage_", ""), FAIL, f"{type(exc).__name__}: {exc}")
        results.append(stage)
        print(f"{stage.verdict:<8} {stage.name:<12} {stage.summary}")
    (args.out / "mvp-evidence.json").write_text(json.dumps([asdict(s) for s in results], indent=2), encoding="utf-8")
    failed = [s for s in results if s.verdict == FAIL or (args.strict and s.verdict == BLOCKED)]
    print(f"\nevidence: {args.out / 'mvp-evidence.json'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
