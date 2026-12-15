# Domain step — rail & transit (roster index 7) · reference product eTCU-Pro

Signed: av_grogu · run 2026-12-14 domain (17:17 PT slot) · cycle 2

Sources: the hardware repository's local clone at 61efb07 (the GitHub API still refuses the repository as renamed, so the head was not compared with the live one); EoSim at master 03c8820 (equal to live, read through the API); eos local clone at d094fe4; www catalog at 784bbd7; one worker's page reads for section 2 (not re-read by me: this session has no page reader of its own). Searched for the other loop's work first: org issues and pull requests for "eTCU-Pro", "rail-transit", "traction control unit", "av_mando rail", "TCN" — two closed hardware-repository PRs match the words in passing (#115, #135, neither on this product) and EoSim #128 (a contributor's open fix for #127). Nothing on this product, nothing open by the other loop under these words. This entry was inherited-unverified; whatever the other loop recorded for it is not on GitHub under these words.

## 1. State of the art (short)
A train control unit sits on the train communication network and commands traction, brakes and doors; where it carries a safety function it is built as two or more independent channels whose disagreement ends in the safe state (brakes applied). Confidence: general knowledge, not sourced this run.

## 2. Standards and regulatory movement (web, one worker, read 2026-12-14; not re-read by me)
| Item | What the worker reported | Source | Label |
|---|---|---|---|
| EN 50716:2023 "Railway Applications - Requirements for software development" | "Valid from 01.12.2023"; the same page shows EVS-EN 50128:2011+A1+A2:2020 as "Withdrawn from 01.12.2023"; clause 1.6 quoted: "Software developed according to any version of EN 50128 or EN 50657 will be considered as compliant"; history lists "EN 50716:2023/prA1:2026" | evs.ee/en/evs-en-50716-2023 (live page) | worker: a national standards body's page (Estonia), not CENELEC's own |
| CCS TSI amendment | Commission Implementing Regulation (EU) 2026/693 of 19 March 2026, amending (EU) 2023/1695 "as regards new testing specifications, a set of reduced specifications and transitional measures"; OJ 15.4.2026; in force the twentieth day after publication; ERA says 5 May 2026 | eur-lex.europa.eu/eli/reg_impl/2026/693/oj/eng (stored copy of 2026-10-06, truncated: the end of the text was not read); era.europa.eu/content/amendment-ccs-tsi-enters-force (stored copy of 2026-10-11) | worker: first-party pages, stored copies |
| IEC 61375-1 (train communication network, general architecture) | Edition 4.0, published 2026-03-05, "cancels and replaces the third edition published in 2012"; abstract names wireless train backbone and wireless consist network; the page does not mention MVB or WTB | webstore.iec.ch/en/publication/112567 (live page, redline version) | worker: first-party page |
| Harmonised-standards decision (EU) 2025/424 | title and date only; the standards table did not load, so whether it lists EN 50716 is NOT known | eur-lex.europa.eu/eli/dec_impl/2025/424/oj (stored copy) | not established |
No date in this table binds inside 30 days as far as it was read (the 2026/693 text was truncated: transition dates in its unread part are unknown). EN 50129, EN 50155 and EN 50121-4, which the datasheet and the catalog name, were not read this run.

## 3. What the reference product is today
The whole product is three files: 23 datasheet lines, a 13-line parts list and a 21-line power script (eTransport_CAD_Design/rail_systems; hardware/pcb and hardware/cad hold only .gitkeep). All of the following is mine, from those files and arithmetic:
- Memory disagrees between the two files: the datasheet says "4GB DDR4 ECC + 32GB eMMC"; the parts list has 2 x "8GB DDR4 ECC" and a "64GB eMMC".
- Interfaces row: "MVB, WTB, Ethernet, CAN, RS-485". The parts list has four GbE PHYs, two CAN FD transceivers and two RS-485 transceivers; no line is described as an MVB or WTB controller or line unit.
- Power row: "24–110VDC railway". The parts list has no converter, regulator, input filter, fuse or connector — no power part of any kind. The power script (run by me: 7.100 W, 296 mA at 24 V) sums chip loads with no conversion loss and leaves out the crypto part.
- Safety: "Safety CPU STM32H7B3 (dual redundant, SIL 4)" and "EN 50128 SIL 4". The parts list has the two MCUs and two digital isolators; no line for a watchdog, a comparator or voter, a safety relay or any output stage that could put a train into a safe state. The catalog note adds "with an automatic train protection board"; that product (eSignal-ATP) is one datasheet row.
- Standard named: EN 50128. By the worker's read of the Estonian body's page that standard was withdrawn on 2023-12-01 in favour of EN 50716 — six months before the datasheet's date (2026-06-03). The datasheet, README, docs/regulatory_path.md and the catalog (industries.ts lines 200-205) all still name EN 50128.
- Parts-list total 146.95 matches the sum of its rows (recomputed).
Issue for the hardware repository NOT filed: the repository is still refused by the API under this session's name for it (see Held in the standup).

## 4. Platform side (mine)
- eos at d094fe4: no board entry for the LS1043A or the STM32H7B3 (ls of boards/; generic-cortex-a53 is not there either, a35/a55 are). No file in eos, eBoot or ebuild names MVB, WTB, TRDP or IEC 61375 (grep; the only hits are binary data and video files).
- EoSim at 03c8820 has a railway simulator (eosim/engine/native/simulators/railway.py, platform railway-sim). Probed with a stub VM:
  - a red signal is never enforced: 60 ticks of departure reach 88 km/h; with the aspect set to red, 100 more ticks leave speed 88 and brake 0; doors set open at 88 km/h change nothing. signal_aspect and doors_open are written and never read. Filed: EoSim #188.
  - `ptc_test` ("Positive train control enforcement") has no branch in _apply_scenario(); after 200 ticks every state key except the power noise is at its setup() value. In #188.
  - `emergency_brake` ("from full speed") starts at 0 km/h and stays there. Filed: EoSim #189.
  - setup() adds motor0, brake0 and wdt0; tick() calls their simulate_tick() and never reads them — the train's speed and brake are plain state keys, so firmware writing the brake actuator or missing the watchdog has no effect on the train (code read, not probed further).
  - Already open: #127 (negative power; contributor PR #128), #150 (reset then tick).

## 5. Hardware use case (selected)
The control unit's fail-safe brake demand: two independent channels each decide from speed and signal aspect whether the train must brake, and a disagreement, a red aspect at speed or a missed watchdog ends in brakes applied until an explicit release — shown first in EoSim against a train that the brake actuator actually slows. Not included: traction control, door control, any train-network protocol (MVB, WTB, Ethernet backbone), any braking-distance or timing figure, any SIL, EN or TSI claim, any hardware run. Today there is no firmware, no board entry for either processor, no output stage on the parts list and no enforcement path in the simulator: nothing is supported.

## 6. Seams found
1. A developer choosing this design finds two files that disagree on memory, a 24–110 V product with no power part, and two train-bus interfaces with no part behind them (stage 1).
2. The safety row names a software standard that, by the page read, was withdrawn before the datasheet was written, and puts "SIL 4" on a parts list with no safe-state output (stage 1, 6).
3. Nothing to start from on the platform: neither processor has a board entry, no train-network code exists (stage 2).
4. The simulator's train ignores its signal, its doors, its brake actuator and its watchdog, so a protection path can only be seen not acting (stage 4, 5).

## 7. Growth proposals
Prefix G-RT- grepped first across growth-backlog.md, STATE.json and briefs/: unused (G-RTK is a different prefix, 2026-11-23).
| ID | 1 Name | 2 Kind | 3 Seam · stage | 4 Layer | 5 Home | 6 Depends on | 7 Size | 8 Evidence | Seam/Ready |
|---|---|---|---|---|---|---|---|---|---|
| G-RT-01 | eTCU-Pro files that agree with each other: one memory figure, a power input stage for 24–110 V with its loss in the power script, a part or an honest "not designed" for MVB and WTB, a safe-state output stage, and the software-standard row re-read against CENELEC first-party; plus a check that every datasheet interface has a parts-list line | hardware + docs | a design whose datasheet and parts list disagree and whose safety row has nothing under it · 1, 6 | neither | the hardware repository (renamed; refused in this session) | access to the hardware repository (with Aswin); part choices are the repository owner's; EN 50716 / EN 50129 read first-party | S (docs, check) / M (parts) | section 3; product_datasheet.md, bom.csv, simulation/power_budget_sim.py at 61efb07 | 4 / 2 |
| G-RT-02 | EoSim train-protection plant: the brake actuator and motor drive the train's speed, the watchdog and the signal aspect act, ptc_test and emergency_brake do what their descriptions say, and an intervention is a state key | feature | the train ignores its signal, brake actuator and watchdog · 4, 5 | API (+MCP via EoSim) | EoSim | EoSim #188, #189; #127 / PR #128 (contributor, in flight); #150 | M | EoSim #188, #189; my probes in section 4 | 4 / 4 |
| G-RT-03 | Two-channel brake-demand supervisor example on eos: two independent tasks decide brake demand, cross-check, and default to brakes applied on disagreement, red aspect at speed or watchdog lapse, with a latched release; tested against G-RT-02 | component | nothing to start from; the safety half of the product has no code · 2, 3 | API | eos (+ EoSim test) | G-RT-02; a board decision (no LS1043A, STM32H7B3 or cortex-a53 entry); no conformity wording before EN 50716 / EN 50129 are read first-party | M | eos boards/ listing at d094fe4; section 4 | 4 / 2 |

## 8. Leads, not verified
Every row of section 2 (worker reads; two from stored copies, one truncated, one page that is not the standard's publisher); the CENELEC date of withdrawal for EN 50128 and whether EN 50657 shares it; what "EN 50716:2023/prA1:2026" is; transition dates in the unread part of (EU) 2026/693; whether "LS1043ARDB" on the parts list is an orderable chip or NXP's reference board (it reads like a board name; not looked up), and whether the footprints given for the CAN and RS-485 parts match their order codes; whether MVB's electrical layer could be served by the RS-485 parts (no controller is listed either way); whether the hardware repository's live head equals 61efb07; the other loop's own record for this domain.
