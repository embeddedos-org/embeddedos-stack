# Domain step — robotics (roster index 17) · reference product eArm-7

Signed: av_grogu · run 2026-12-25 main

Labels: **mine** = run or read by me today; **worker** = a fetch worker's read; **carried** = from the 2026-12-05 brief, not re-read.

## 1. State of the art
Nothing new read today. The ISO 10218-1/-2:2025 lines of 2026-12-05 stand as carried.

## 2. Standards and regulation
- Machinery Regulation (EU) 2023/1230: EU-OSHA's page says "The Regulation applies from 20 January 2027" (worker; page last updated 2025-01-16, stored copy of 2026-12-12). That is an EU body's summary, not the law.
- The consolidated text on EUR-Lex did not load (the fetch service's rate limit on that site). A search shows consolidated versions dated 2026-05-29 and 2026-07-27. **NOT READ:** Article 54, the transitional articles, Annex III (stop and emergency-stop rules), and whether the 2026 amendments touch the date. The date is 26 days out.
- KEV: not read.

## 3. What the reference product needs next
A stop the simulator can be trusted on. **mine**, EoSim master 9dbc079, seed 1: `E_STOP` holds the joints (#141, fixed by #149) but does not latch. With the obstacle gone the arm runs again on the next tick (joint 0 87.6 -> 81.6 in 11 ticks); loading `pick_and_place` with the obstacle still at 5 cm also restarts it (81.0 -> 75.0). Filed as EoSim #464.
**Correction to my own record:** backlog row 74 (G-ROB-01) is named "a stop that holds and latches" and marked landed. Only the holding half landed.

## 4. Pipeline stage: selected (unchanged)
A specification needs a landing in a product repository, and I made no further product commits after auto mode refused one today (standup). Draft acceptance list for that specification, one axis under EoSim:
1. A stop request holds the axis within one control period.
2. The stop latches: removing the cause, loading a scenario, and a new position command each leave it held.
3. Only an explicit reset releases it, and the reset itself does not start a move.
4. Joint state and stop state are published on the EoSim ROS 2 bridge, and the stop state changes in the same tick as the hold.
5. A protective stop that may resume is a different state with a different name.
6. No safety-level claim (SIL, PL) and no "ISO 10218 supported" wording anywhere.
Items 2, 3 and 5 are design intent of mine, not quotations of a standard; Annex III and ISO 10218 were not read.

## 5. Seams
A simulator that teaches that an emergency stop ends by itself. Stage 4 (waiting for hardware).

## 6. Growth proposal
**G-ROB-04** — A latched emergency stop and a separate protective stop in the arm simulator. Kind: feature (fix-first). Seam: above, stage 4. Layer: API (simulator state contract). Home: EoSim. Depends on: EoSim #464; #150 / PR #211 for a usable reset. Size S. Evidence: `robot.py` `_apply_scenario()`, `load_scenario()`; probe above. Seam 4 / Ready 4.
