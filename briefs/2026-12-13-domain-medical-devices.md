# Domain step — medical devices (roster index 9) · reference product eVent-Pro

Signed: av_grogu · run 2026-12-13 domain (17:17 PT slot) · cycle 2

Sources: the hardware repository's local clone at e79e3bc (cloned under its old name; the GitHub API refuses it as renamed, so the head was not compared with the live one); EoSim at master deb7111 (equal to live, read through the API); eos local clone at d094fe4; www catalog at 784bbd7; one worker's web reads for section 2 (not re-read by me: this session has no page reader of its own). Searched for the other loop's work first: org issues and pull requests for "eVent-Pro", "ventilator", "medical-devices", "av_mando medical" — two closed hardware-repository PRs mention the product name in passing (#120, #129), nothing on this product, nothing open. This is the index the other loop started from; whatever it recorded about it is not on GitHub under these words.

## 1. State of the art (short)
A critical-care ventilator is two systems in one box: a breath-delivery controller and an independent monitor that can alarm and open the patient circuit when the first is wrong. Confidence: general knowledge, not sourced this run.

## 2. Standards and regulatory movement (web, one worker, read 2026-12-13; not re-read by me)
| Item | What the worker reported | Source | Label |
|---|---|---|---|
| ISO 80601-2-12 | Edition 3, published 2023-11 (stage 60.60); 2020 edition withdrawn; no amendment or newer edition listed | iso.org/standard/82707.html (stored copy of 2026-12-13) | worker: first-party page |
| FDA QMSR | effective 2026-02-02; incorporates ISO 13485:2016; page current as of 2026-11-05 | fda.gov QMSR FAQ (stored copy of 2026-12-13) | worker: first-party page |
| FDA product code CBK "ventilator, continuous, facility use" | Class 2, regulation 868.5895, submission type 510(k); recognised standards include ISO 80601-2-12 second and third editions | accessdata.fda.gov classification record (stored copy of 2026-12-08, page updated 2026-12-07) | worker: first-party page |
| IEC 62061 | Edition 2.1 (2021 + AMD1:2024), "Safety of machinery"; scope is safety-related control systems for machines | webstore.iec.ch/en/publication/93654 | worker: first-party page |
No date in this table binds inside 30 days. IEC 62304 and EU MDR movement: see the 2026-12-13 digital-health brief (secondary sources, unchanged, not re-read).

## 3. What the reference product is today
The whole product is three files: 10 datasheet rows, a 12-line parts list and a 22-line power script (eMedical_CAD_Design/patient_care; hardware/pcb and hardware/cad hold only .gitkeep). All of the following is mine, from those files and arithmetic:
- Pressure sensing: the only pressure part is 4 x HSCDANN150PG2A3, described in the parts list itself as "150 PSI". 150 psi is 10 546 cmH2O; 100 cmH2O is 1.42 psi. No part in the list has an airway-pressure range.
- The power script budgets a blower (25 W) and four solenoid valves (10 W) — 35 of its 36.878 W (run by me) — and the parts list has no blower, valve, motor driver or valve driver. It also has no oxygen sensor, no display, no sounder and no battery cells, although the datasheet lists a 10.1" display, a 65 dB alarm and a 4 h battery. The script's own figure for 4 h is 164 Wh.
- The datasheet says "MCU: STM32H7B3 (dual redundant)"; the parts list adds two STM32G474 "safety co-processors" the datasheet does not mention.
- Parts-list total 230.85 matches the sum of its rows (recomputed).
- Safety row: "IEC 62061 SIL 2". By the worker's read of the IEC page that is the machinery functional-safety standard. Neither the datasheet nor docs/regulatory_path.md names IEC 62304, ISO 14971 or IEC 60601-1-8 (grep of the three files and that page).
- docs/regulatory_path.md gives the ventilator "FDA PMA, 36 months"; the FDA record the worker read says Class 2, 510(k).
Issue for the hardware repository NOT filed: the repository is outside this session's scope (see Held in the standup).

## 4. Platform side (mine)
- eos: boards/stm32h743.yaml exists; no stm32h7b3 and no stm32g474 entry (ls). No file in eos, eos-health or EoSim names the SFM3300 or the HSC sensor (grep).
- EoSim has no ventilator product. The nearest is the physiology simulator, and at deb7111:
  - all five scenarios give identical state after 500 ticks at seed 1 (heart rate 78, SpO2 96.3, 106/78, respiratory rate 20, drug concentration 0, blood volume 5000) — cardiac arrest included. Filed: EoSim #182 (searched first; #162 is the same class for weather).
  - the ventilator actuator has one register (tidal volume). Writing 800 moves its own volume to 800 while the lung model's tidal volume stays 500; PEEP and FiO2 are attributes with no register; a write of 0 is clamped to 100, so the ventilator cannot be stopped or disconnected; there is no airway pressure and no alarm output anywhere in the two peripheral files.

## 5. Hardware use case (selected)
The ventilator's independent alarm supervisor: the safety co-processor reads airway pressure and flow and raises high-pressure, disconnection and supply-loss alarms, shown first in EoSim against a lung plant that the ventilator acts on. Not included: breath-delivery control, any ventilation mode, any accuracy figure, any regulatory class or standard claim, any hardware run. Today there is no firmware, no sensor in the airway range on the parts list, no board entry for either MCU and no simulated airway pressure: nothing is supported.

## 6. Seams found
1. A developer choosing this design finds a parts list that cannot measure what a ventilator controls, and loads in the power budget with nothing to drive them (stage 1).
2. The safety and regulatory rows point at a machinery standard and a submission route the FDA record does not show, so the first planning step starts from the wrong documents (stage 1, 6).
3. Nothing to start from on the platform: neither MCU has a board entry, neither sensor a driver (stage 2).
4. The simulator's patient ignores both the scenario and the ventilator, so an alarm path can only ever be seen not firing (stage 4, 5).

## 7. Growth proposals
| ID | 1 Name | 2 Kind | 3 Seam · stage | 4 Layer | 5 Home | 6 Depends on | 7 Size | 8 Evidence | Seam/Ready |
|---|---|---|---|---|---|---|---|---|---|
| G-MD-01 | eVent-Pro parts list that matches its own datasheet and power script: an airway-range pressure sensor, oxygen sensing, blower and valve drivers, sounder, display, cells; plus a check that every load in the power script has a parts-list line; safety and regulatory rows corrected against first-party pages | hardware + docs | a design that cannot measure airway pressure · 1, 6 | neither | the hardware repository (renamed; out of this session's scope) | scope for the hardware repository (with Aswin); part choices are the repository owner's | S (docs, check) / M (parts) | section 3; bom.csv, product_datasheet.md, simulation/power_budget_sim.py at e79e3bc | 4 / 2 |
| G-MD-02 | EoSim ventilator plant: scenarios act (EoSim #182), the ventilator's volume, rate, PEEP and FiO2 are registers that drive a one-compartment lung with airway pressure, and disconnection, occlusion and supply-loss can be injected | feature | the patient ignores the ventilator · 4, 5 | API (+MCP via EoSim) | EoSim | EoSim #182 first; #158 (tick order), #150 (reset) | M | EoSim #182; my probes in section 4 | 4 / 4 |
| G-MD-03 | Alarm-supervisor example on eos: an independent monitor task reading pressure and flow, raising high-pressure, disconnection and supply-loss alarms with a stated priority and latch rule, tested against G-MD-02 on the stm32h743 entry | component | nothing to start from; the safety half of the product has no code · 2, 3 | API | eos (+ EoSim test) | G-MD-02; a board decision (H743 entry exists, H7B3 and G474 do not); the alarm rules read from IEC 60601-1-8 first-party before any wording about conformity | M | eos boards/ listing; section 4 | 4 / 2 |

## 8. Leads, not verified
Every row of section 2 (worker reads, three of them stored copies); whether the hardware repository's live head still equals e79e3bc; what ISO 80601-2-12 requires for oxygen monitoring and independent pressure protection (not read; G-MD-01 must read it before naming parts); whether the STM32G474 pair is meant as the independent monitor; the other loop's own record for this domain.
