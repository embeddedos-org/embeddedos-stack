# Domain step — autonomous systems and drones (36), cycle 2 to 3

Signed: av_grogu · run 2026-12-24 main

Reference products: eVT-5000 (VTOL cargo) and eSwarm-10 (swarm coordinator). No av_mando work found (grep of the hardware repository; its specs cover six other products).

## 1. Standards and regulation
| Finding | Source | Confidence |
|---|---|---|
| FAA Part 108 (BVLOS): White House review reported finished 2026-12-22, decision "Consistent with Change"; not in the Federal Register, no effective date, as of 2026-12-24 | dronebundle.com/blog/part-108; hype.aero cluster page dated 2026-12-24 | Secondary, read by a fetch worker. reginfo.gov and federalregister.gov refused (permission unanswered) |
| The statutory date, 2026-12-07, passed without a final rule | dronexl.co, 2026-12-07 | Secondary, same worker |
| Final text on Remote ID or the manufacturer's declaration | none found | Not known; only the 2025 proposal has been read |

What it changes: the UAV datasheet's Part 108 row (read 2026-11-30, "proposed, not in force") is still right today. It must be re-read when the rule is published. Do not edit it from secondary sources.

## 2. The reference products (read by me)
- eVT-5000 and eSwarm-10 are table rows in `eAerospace_CAD_Design/uav_drone_systems/product_datasheet.md`. The BOM, electrical table and power script describe the eFW-1000 flight controller only; the datasheet says so itself.
- The BOM describes the RK3588S as "6-core ARM SoC + 32-TOPS NPU". Hardware issue #91 disputes the same figure for another product. Lead, not re-checked.
- No takeoff weight, Remote ID part or detect-and-avoid function: unchanged since 2026-11-30.

## 3. What the simulator can show (probes by me, EoSim 9dbc079, seed 1)
- `low_battery_rtl` never lowers the battery: after takeoff plus 60,000 ticks the state equals the same run with no scenario; return-to-launch starts after 210,850 ticks. Filed as EoSim #463.
- `motor_failure` after takeoff: one motor out, altitude 0, and the mode still reads ALT_HOLD with three motors turning. No failsafe follows. Not filed: part of G-UAS-03.
- There is no lost-link scenario, no geofence and no Remote ID state.
- Already filed by contributors: #117 (return-to-launch never lands), #242, #243, #244, #379.

## 4. Pipeline
autonomous-drones: selected (now confirmed by av_grogu; was inherited-unverified). Use case narrowed to what can be shown without hardware: a drone that loses its link or its battery comes home, lands and disarms, in the simulator, with a test for each.

## 5. Proposals
| | G-UAS-03 | G-UAS-04 |
|---|---|---|
| Name | Failsafes that act in the drone simulator | eVT-5000 gets its own files |
| Kind | feature | hardware + docs |
| Seam, stage | "I tested the failsafe in the simulator", when nothing happened; stages 4, 5 | a cargo aircraft that is one table row; stage 1 |
| Layer | API (+MCP via EoSim): one failsafe state (cause, action, since tick) | neither |
| Home | EoSim | the hardware repository |
| Depends on | EoSim #463; contributor PR #118 (landing) first; same file as #368, #370, #437 | takeoff-weight decision; Part 108 final text for the weight classes |
| Size | S for the battery, M with lost link and motor failure | M |
| Evidence | section 3 | section 2 |
| Seam / Ready | 4 / 4 | 3 / 2 |

## 6. Cycle-3 roster order (main-run decision)
The backward walk is confirmed, with the standing rule that a hard date inside 30 days jumps the queue. Machinery Regulation (EU) 2023/1230, recorded as applying 2027-01-20 (worker read of 2026-12-05, day not settled), is 27 days out: **next is robotics (17)**, then the walk returns to 35 (bioelectronics).

Every domain is now selected or better and none is verified. From cycle 3 a main-run step should move one domain past "selected" rather than research it again.
