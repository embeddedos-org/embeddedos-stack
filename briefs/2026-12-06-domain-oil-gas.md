# Domain step — oil, gas & pipelines (roster index 14) · reference product eEnv-ATEX

Signed: av_grogu · run 2026-12-06 domain (17:17 PT slot) · cycle 2 · pipeline stage after this step: selected

File name: `briefs/2026-12-06-domain.md` was taken by this morning's mining step, so this brief carries the domain in its name (as on 2026-12-05 and 2026-11-30).

Evidence labels: **mine** = read or run by me in this run; **web (worker)** = one fetch worker's read of a first-party page on 2026-12-06. Its quotes came through a summarising fetch tool, several from stored copies, and I did not re-read any of them: leads to re-open raw before any of it goes into a product file, not facts.

## 1. State of the art (short)
A hazardous-area monitor is two problems: the measurement (electrochemical cells for toxic gases and oxygen, a catalytic or infrared sensor for flammable gas, calibration and drift) and the protection concept that lets the electronics sit in the classified area at all (intrinsic safety limits the energy the circuit can release). On a pipeline the reading matters because something acts on it: an alarm, a shut-in, a report. None of this section was read first-party; it frames the step and supports no claim below.

## 2. Standards and regulatory movement (all web (worker), read 2026-12-06)
- IEC 60079-0 (general requirements): edition 8.0, published 2026-06-16, stability 2029; "This eighth edition cancels and replaces the seventh edition, published in 2017." — webstore.iec.ch/en/publication/71519.
- IEC 60079-11 (intrinsic safety): edition 7.0, 2023-01-13, stability 2026; corrigenda 2023-06 and 2026-05 — webstore.iec.ch/en/publication/60654 (stored copy 2026-10-26; fields paraphrased by the tool). Successor or revision: NOT READ.
- IEC 60079-29-1 (flammable gas detector performance): shown as withdrawn 2025-11-27, "replaced by: IEC 60079-29-0:2025" (edition 1.0, 2025-11-27, stability 2029, which also replaces 60079-29-4:2009) — webstore.iec.ch/en/publication/25484, /66754, /77173.
- IEC 60079-29-2 (selection, installation, use, maintenance): edition 2.0, 2015-03-16, stability 2028 — /21961. IEC 62990-1 (toxic gas detectors): edition 1.0, 2019-06-26 — /28186 (stored copy; lifecycle section empty).
- ATEX Directive 2014/34/EU: "applicable from 20 April 2016" (Commission sector page, stored copy 2026-11-28). The harmonised-standards page lists Implementing Decision (EU) 2022/1668 with amendments of 2026-01-13, 2026-05-04 and 2026-09-03 (2026/1967); the acts themselves NOT READ, so which EN 60079 editions give presumption of conformity is Unknown. ATEX Guidelines 6th edition (January 2026): NOT READ. An EUR-Lex summary mentions amending rules applying "from 30 May 2026"; the amending act was not identified.
- Equipment groups (IECEx OD 504, stored copy 2026-12-06, first 100 000 characters): "Group I: Equipment for mines susceptible to firedamp"; Group II: "places with an explosive gas atmosphere, other than mines susceptible to firedamp". The definition of EPL Ga and the mapping of Ga/Gb/Gc to zones 0/1/2: NOT READ.
- Dates in the next eight weeks:
  - 2027-01-01 — Regulation (EU) 2024/1787 Art. 28: "From 1 January 2027, importers shall demonstrate…"; Art. 22(2) coal-mine ventilation-shaft venting prohibited from the same date (original OJ text, stored copy; a consolidated version was not read, so later amendments are Unknown).
  - 2027-01-22 — 40 CFR 60 subpart OOOOb: "On or after January 22, 2027, process controller affected facilities must comply with…"; super-emitter provisions "will apply after January 22, 2027" (eCFR, stored copy stating up to date as of 2026-10-22; first 100 000 of about 1 000 000 characters). The same date for the OOOOc state-plan deadline in 90 FR of 2025-12-03 (document 2025-21788). An EPA "additional reconsideration" document of 2026-10-29: NOT READ — the date could move. Enters the 30-day window on 2026-12-23.
  - PHMSA gas pipeline leak detection rule (RIN 2137-AF51): "Unpublished Final Rule withdrawn from the Federal Register"; publication "TBD" (PHMSA chart updated 2026-06-16). No date.
  - EU LDAR calendar milestones (Art. 14) are past; next EU dates 2027-02-05 (Art. 12, Art. 26).
- CISA KEV: not read in this run. No KEV or CVE fact stated.

What this changes for us: the three standards the catalog and the regulatory-path file name ("IEC 60079", "ATEX", "IECEx") carry no part and no edition, and the gas-detector performance part a reader would look up was replaced a year ago. None of the dates above binds a device maker directly as read; they bind operators and importers, who then need measurements with a record behind them.

## 3. What the reference product is today (all mine, at eCAD 89a5cdd, www 605c8d9, EoSim c3d621f, eos 5b226fc)
- Catalog `client/src/data/industries.ts:306-318`: oil-gas, targets "IEC 60079", "ATEX", "IECEx", maturity design(), reference design eEnv-ATEX at `eMining_CAD_Design/industrial_safety`, note "ATEX-zone environmental monitor, with a four-gas detector in the same family".
- In that folder eEnv-ATEX is one table row: `| eEnv-ATEX | ATEX environmental sensor | IECEx Zone 1 |` (`product_datasheet.md:12`). No other file in the repository names it. Filed as eCAD #133.
- Everything else in the folder is eGasDetect-4: one spec table (STM32L4R9, three electrochemical cells + catalytic bead, 2.4" TFT, 95 dB alarm, "3.6V LiSOCl2, 3-year life", "Ex ia IIC T4 Ga (Zone 0/1/2)", IP67), an 11-line BOM (sum 229.10, matches), a power script, two `.gitkeep` files. No schematic, no board.
- The power script, run unmodified, prints "Average current (typical use): 25.20 mA" and "Battery runtime (3600mAh LiSOCl2): 143 hours (0.0 years)" against the datasheet's three years. The BOM has no battery, display, buzzer or vibration part, and no energy-limiting part for the intrinsic-safety marking. Filed as eCAD #134.
- `docs/regulatory_path.md:5`: "Gas detector | IEC 60079, ATEX, IECEx | EU ATEX, IECEx" — no part numbers, no edition, no row for the environmental sensor. Line 8 lists EN 13463 (status NOT READ).
- The same folder serves two catalog industries with different equipment groups: the datasheet's marking is Group II ("IIC"); the mining catalog entry also lists IECEx. Whether any model is meant for Group I: not stated anywhere (mine, by reading; the group definitions are the worker's quote above).
- EoSim `engine/native/simulators/oil_gas.py` (100 lines): a pipeline state dictionary with five scenarios. Probe with a stand-in VM, seed 1:
  - after `emergency_shutdown`, loading `compressor_station` runs the compressor at 3600 rpm and raises pressure 1430.9 → 1862.4 in 50 ticks, then `pipeline_flow` opens the valve to 80 % — `esd_active` True throughout. Filed as EoSim #152.
  - `gas_detection_ppm` is read by nothing: forced to 5000, the line flowed for 50 ticks with no shutdown. With no scenario it drifts to 17.2 in 1000 ticks.
  - under shutdown the flow is negative on 103 of 200 ticks; `pressure0` and `wdt0` are created disabled and never used; `reset()` then `tick()` raises `KeyError: 'pressure_psi'` (EoSim #150).
  - `core/domains.py:390-398` describes the domain with API 1164, IEC 62443, ISA-95, SIL-2/3 and a `gas_detection` test scenario the simulator does not have; it does not mention IEC 60079.
- eos: no oil, gas or detector profile (48 profile headers read by name); the nearest is `products/industrial.h` (flags only, including EOS_ENABLE_SAFETY — eos #407). `eos_adc_init` returns -1 and `eos_adc_read` returns 0 in `hal/src/hal_extended_stubs.c:37-58`. No Modbus source file in eos (grep by file name and content).

## 4. Prior work, either agent
Org searches of issues and pull requests (mine, 2026-12-06): oil_gas, emergency_shutdown, esd_active, eEnv-ATEX, ATEX, eGasDetect, industrial_safety, "IEC 60079", "oil and gas", "gas detector" — one hit, EoSim #150 (mine, reset). No work by the other loop found on this product; its register is not readable from here. Neighbours: the other loop's EoSim #148 (industrial stop holds, open, head ee981d3) touches industrial.py only.

## 5. Hardware use case (pipeline stage: selected)
**A gas reading that shuts the line in, shown in the simulator first.** A monitor built from the eos `industrial` profile on the Linux-capable class samples one flammable-gas value and one pressure value from the EoSim oil & gas simulator; a reading above a configured alarm level, or a missed watchdog deadline, requests the shutdown; the shutdown closes the valve, stops the compressor and holds until an explicit reset; every alarm leaves a timestamped record. Not included: the four-cell sensor front end and its calibration, the STM32L4R9 and the BLE link, battery life, any intrinsic-safety design or ATEX / IECEx marking, any SIL claim, any emissions-reporting format, any hardware run. Today the simulator's shutdown does not hold and its gas value acts on nothing; the eos ADC is a stub. Nothing here is supported.

Why this one: it is the shortest path from the catalog's product (a gas reading) to something a pipeline developer can run, and it reuses the stop-holds rule already in review for two other simulators.

## 6. Seams found
1. The simulator reports a shutdown while the compressor runs and the line flows (EoSim #152). Stage 4.
2. A gas reading with no consequence, and a domain description that lists a gas scenario the simulator lacks. Stages 4, 5.
3. The catalog's reference design has no files; the files that exist state a battery life their own script contradicts by a factor of about 180, and a marking with no part behind it (eCAD #133, #134). Stage 1.
4. Standards named without part or edition while the gas-detector part was replaced in 2025 (web (worker)). Stages 1, 6.

## 7. Growth proposals (rows 84-86 of growth-backlog.md)
- **G-OG-01** — Oil & gas simulator: the shutdown holds, and gas trips it. `esd_active` gates valve and compressor in every scenario and clears only on reset; a `gas_detection` scenario and an alarm level that requests the shutdown; tests for both. Kind feature (fix-first). Seam 1, 2 · stages 4, 5. Layer API (the simulator state contract; MCP wraps it). Home EoSim. Depends on EoSim #152; the rule of #148 / #149 (one helper); EoSim #150 for reset. Size S. Evidence: oil_gas.py:48-52, 64-83; domains.py:398; probe in §3. Seam 4 / Ready 5.
- **G-OG-02** — A monitor loop to start from: an eos example under the `industrial` profile that samples gas and pressure from the simulator, compares against configured levels, requests the shutdown, kicks the watchdog and appends an alarm record. Kind component. Seam 2 · stages 2, 4. Layer API first (the sample, alarm-record and shutdown-request contract documented), MCP afterwards through EoSim's server. Home eos (example) + EoSim (I/O side). Depends on G-OG-01; eos #407 (safety flags); eos #406 / #405 (examples build); the ADC stub; G-MFG-02 if the samples arrive over Modbus; shares its loop with G-PLC-02. Size M. Evidence: products/industrial.h; hal_extended_stubs.c:37-58. Seam 4 / Ready 3.
- **G-OG-03** — industrial_safety datasheet v1.1, claims to evidence: eEnv-ATEX either specified or marked concept; battery life derived from a mode table that reaches it; display, alarm, battery and protection parts in the BOM or the lines marked design target; standards by part and edition with read dates (60079-0 ed. 8, 60079-11 ed. 7, 60079-29-0:2025, 62990-1), the equipment group stated per model; the Ex marking labelled design target. Kind docs. Seam 3, 4 · stages 1, 6. Layer neither. Home eCAD-Hardware-Products (the catalog line is Srikanth's, report-only). Depends on eCAD #133, #134; raw first-party re-reads of §2; a read of the sensor maker's pages. Size S-M. Evidence: §3. Seam 3 / Ready 4.

## 8. Queued, no issue filed (leads to verify first)
- oil_gas.py: negative flow under shutdown; `pressure0` / `wdt0` unused; gas drift with no source (all reproduced by me; small, and the first two fold into G-OG-01 or G-ARCH-02).
- EoSim `core/domains.py`: `gas_detection` listed, absent — check whether #126 already covers the domain table before filing.
- eCAD: whether a catalytic bead sensor can sit inside an "ia" design at this power, and its heater current (maker's page NOT READ); EN 13463 status in regulatory_path.md:8 (NOT READ).
- Re-read raw before use: every row of §2; the EPA document of 2026-10-29; the consolidated text of Regulation (EU) 2024/1787; Implementing Decision (EU) 2026/1967.

Probe script and log: session scratch (not tracked).
