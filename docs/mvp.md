# EmbeddedOS MVP pipeline

`scripts/mvp_pipeline.py` runs one pass through every layer of the stack, using each project's own code. It records a verdict and evidence for each stage. A stage this machine cannot run is reported as **BLOCKED**, never as a pass. With `--strict`, BLOCKED fails the run.

| # | Stage | Project | What has to be true |
|---|---|---|---|
| 1 | `ecad.golden` | ePhysicalAI-PCB-Hardware-Designs | MuJoCo statics of `robotic_joint_001` reproduce the closed-form holding torque (REF-MECH-001, ±1e-6 N·m) |
| 2 | `firmware` | ebuild + eos | `ebuild init` + `ebuild sim` boots the rtos template on the EoS kernel under QEMU, and its consumer prints `id=3 value=40` |
| 3 | `neural` | eNI | `eni run-fw` decodes simulated intents and executes them (no `tool not found`). The executed intents form the trace for stage 4 |
| 4 | `physical` | ePhysicalAI-PCB-Hardware-Designs (MuJoCo) | That live trace drives the joint in closed loop (`intent_tracking`) within REQ-MECH-006..010: torque ≤ 3.0 N·m, speed ≤ 5.0 rad/s, every setpoint reached, no range violation, no saturation |
| 5 | `image` | MuJoCo renderer | The final pose is rendered to PNG |

## Run it (Ubuntu / WSL2)
```sh
sudo apt install gcc-arm-none-eabi qemu-system-arm cmake
python3 -m venv .venv && . .venv/bin/activate
pip install mujoco pillow \
  "embeddedos-ebuild @ git+https://github.com/embeddedos-org/ebuild" \
  "embeddedos-eosim @ git+https://github.com/embeddedos-org/EoSim"
ebuild setup
ebuild repos update   # setup never pulls an existing ~/.ebuild/repos clone (ebuild#180)
git clone https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs
git clone https://github.com/embeddedos-org/eNI && cmake -S eNI -B eNI/build && cmake --build eNI/build -j
python3 scripts/mvp_pipeline.py --ecad ePhysicalAI-PCB-Hardware-Designs --eni-bin eNI/build/cli/eni --out /tmp/mvp --strict
```

Output from verified runs (Ubuntu 20.04 WSL2, 2026-10-01; re-run 2026-10-06 against eos dc13c59, eNI 1667dce, ebuild 3.0.1, identical verdicts):
```
PASS     ecad.golden  holding torque 1.682279813 N*m vs closed form 1.682279813
PASS     firmware     EoS kernel booted on QEMU and the app printed its output
PASS     neural       10 decoded intents executed
PASS     physical     live eNI trace tracked within REQ-MECH-006..010
PASS     image        rendered robotic_joint_001_final_pose.png (640x480)
```
Stage 4 metrics for that trace (`move_left, move_right, select, scroll_up, scroll_down, activate, deactivate, move_left, move_right, select`): peak torque 2.13 N·m, peak speed 1.23 rad/s, 10/10 setpoints reached, no saturation, no range violation.

## What this is not
- The QEMU machine is a Cortex-M3 stand-in. It is not the STM32F4 board, and its peripherals are not modelled.
- eNI's input is its **simulator provider**, not a real neural signal.
- The joint actuator is an ideal saturated torque source (REDUCED_ORDER fidelity), not a motor model. REQ-MECH-006..010 are illustrative requirements, not safety or certification requirements.
- Rendering needs an OpenGL context. Without one (a headless runner with no EGL/OSMesa), the image stage is BLOCKED.

## Depends on
- ePhysicalAI-PCB-Hardware-Designs#44: the `intent_tracking` scenario and REQ-MECH-006..010.
- eNI#34: `run-fw` executes intents and prints `[effector]` lines.
