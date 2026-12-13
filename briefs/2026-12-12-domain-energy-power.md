# Domain step — energy & power (roster index 11) · reference product eDCDC-5kW

Signed: av_grogu · run 2026-12-12 domain (17:17 PT slot) · cycle 2 · pipeline stage after this step: selected

Evidence labels: **mine** = read or run by me in this run. **web (worker)** = one fetch worker's read on 2026-12-12 through a tool that returns a summarising model's account of the page; I re-read none of it, so each such row is a lead to re-open raw before it is relied on. Nothing here is a "supported" claim.

Access note: the hardware repository was renamed ePhysicalAI-PCB-Hardware-Designs; the new name is outside this session's scope (API answer: "not enabled for this session", mine). Its files were read from the session's clone of the old URL (master 7db7811, 2026-12-12, mine). No issue could be filed there. The plain file name `2026-12-12-domain.md` is the main run's smart-grid step.

## 1. State of the art (short)
An isolated bidirectional DC-DC converter in the kilowatt class is usually a dual active bridge: two full bridges (eight switches) either side of a high-frequency transformer, power steered by the phase shift between them. The fast loop (phase shift, dead time, protection trips in microseconds) lives on a real-time controller; a supervisory processor owns the state machine, the limits, the fieldbus and the log. What sizes the design is current at the low-voltage port and voltage at the high-voltage port, and rated power is normally tied to a voltage range or a current limit.

## 2. Standards and regulatory movement (all web (worker), read 2026-12-12)
- IEC 62477-1:2022, Ed 2.0 (2022-05-20), "Safety requirements for power electronic converter systems and equipment - Part 1: General"; stability date 2027; no amendment listed, corrigendum of April 2024 included; scope "rated system voltages not exceeding 1 000 V AC or 1 500 V DC"; a group safety publication, minimum requirements where "no product standard exists" — webstore.iec.ch/en/publication/28936.
- IEC 62477-1:2012+AMD1:2016 (Ed 1.1): withdrawn 2022-05-20 — /25535. The datasheet's "IEC 62477-1" names no edition.
- IEC 62909-1:2025, Ed 2.0 (2025-07-02), "Bi-directional grid-connected power converters - Part 1: General and safety requirements"; stability 2029; scope is a "grid-side inverter with two or more types of DC power ports": it does not describe a stand-alone DC-DC converter (worker's paraphrase) — /69114. Ed 1.0 (2017) withdrawn 2025-07-02 — /32993.
- Dated items inside 30 days for a DC-DC converter design: none looked for beyond the above and none found. NERC PRC-029-1 / PRC-030-1 2027-01-01 (worker read of 2026-12-11) binds owners and operators of inverter-based resources, not this product. No queue jump follows.
- NOT READ: EMC standards, UL 1741 / UL 9741, IEC 61851-23, the EU Low Voltage Directive text, CiA CANopen profiles, the Cyber Resilience Act text. KEV: not read; no KEV or CVE fact is stated.

## 3. What the reference product is today (mine, except the part-page rows)
`eEnergy_CAD_Design/power_electronics/`: product_datasheet.md (v1.0, 2026-06-03, "Design Phase"), bom.csv, simulation/power_budget_sim.py, two empty hardware directories (.gitkeep). `eEnergy_CAD_Design/docs/regulatory_path.md` has rows for BMS, solar inverter, UPS and motor drive; none for the DC-DC converter.
- Datasheet: STM32H7B3 + TMS320F28379D; "Dual active bridge (DAB), SiC MOSFETs"; input 200–800 VDC; output "48–400VDC (adjustable)"; "98.2% peak"; "4kV galvanic isolation"; "CAN FD, Modbus RTU, CANopen"; 5 kW. No current limit and no derating line.
- bom.csv: eight C3M0065090D ("900V 65mΩ SiC MOSFET", TO247-4), eight IXDN609SI ("9A SiC gate driver", SOT89-5), two ACS758LCB-100B current sensors ("100A"), four ISO7741, one TCAN1042V, one MAX3485, one ATECC608B. No transformer, no inductor, no DC-link capacitor, no voltage sensing, no isolated gate supply. Line costs add up to 179.95, the file's total (added by me).
- Arithmetic (mine): 5 kW at the 48 V end of the stated output range is 104 A. The BOM's current sensor is a 100 A part. Through two 65 mΩ switches in series, 104 A DC is about 1.4 kW of conduction loss, against 54 W for all eight switches in the product's own script.
- Part pages, web (worker): C3M0065090D continuous drain current 36 A at 25 °C case, 23 A at 100 °C; 900 V; package TO-247-3 (BOM says TO247-4). IXDN609SI is titled "9-Ampere, Low-Side, Ultrafast MOSFET Drivers", 8-pin power SOIC (BOM says SOT89-5); the datasheet says nothing about isolation or high-side use. TMS320F28379D: ACTIVE, "CAN modules (ISO 11898-1/CAN 2.0B-compliant)", no CAN FD on the page.
- Power script (run by me): efficiency 0.982 is an input; it allocates 60 % and 25 % of the resulting loss, adds 11.1 W of fixed items and prints "Efficiency: 98.25%". It has no operating point and nothing to fail against. Same pattern as hardware issue #139 (solar inverter).
- Inferred, not verified: a dual active bridge needs floating (high-side) gate drive for four of the eight switches; the BOM's eight low-side drivers and four digital isolators have no isolated supply beside them. 900 V switches on an 800 V input leave 100 V for overshoot. CAN FD, if real, has to come from the STM32 side; that MCU's page was not read.

So the product's headline range does not fit its own parts list: 5 kW over "48–400 V" needs about three times the switch's 25 °C current rating at the low end, on one device per position.

## 4. Platform side (mine)
- EoSim (9c69c5a): `energy.py` is a solar / battery / grid model with five scenarios; no converter plant (no port voltages, no phase shift, no transferred power, no fault inputs). `peripherals/buses.py` has CANBusController and ModbusController classes.
- eos (d094fe4): `eos_can_*` is declared in hal/include/eos/hal_extended.h (classic frames, `data[8]`, no FD) and its only C definition is hal/src/hal_extended_stubs.c. No file matches canopen or modbus (git grep -i, 0 files each). boards/generic-c28x.yaml names the TMS320F28379D; boards/stm32h743.yaml exists; STM32H7B3 appears only in a book chapter. eBoot has boards/c28x and boards/stm32h7 directories (contents not read).
- Other loop: no issue or pull request names eDCDC, power_electronics, CANopen, eUPS, F28379D (0 each); "DC-DC converter" 2 unrelated hardware issues (#106, #27); "dual active bridge" 4 unrelated closed PRs — sixteen org searches, mine.

## 5. Hardware use case (selected)
The converter's supervisory controller, shown in the simulator first: a task on the STM32 class reads both port voltages, port current and heatsink temperature from an EoSim converter plant, walks a precharge → run → fault state machine, latches a trip on over-current, over-voltage and over-temperature with a timestamped event, accepts a power setpoint and direction in a classic CAN frame and reports state back. Not included: the phase-shift loop on the C2000, CAN FD, CANopen, Modbus, any IEC 62477-1 conformance, any efficiency figure, any hardware run. Today there is no converter plant in EoSim and the eos CAN functions are stubs; nothing supported.

## 6. Seams found
1. Choosing hardware (stage 1): a developer who picks eDCDC-5kW gets 5 kW over 48–400 V on parts that carry about a third of the low-end current, and gate drivers that cannot drive the high side as listed.
2. Waiting for hardware (stage 4): no simulated converter to write a supervisory task against.
3. Building (stage 3): the CAN contract in eos has no implementation behind it on any board, so a fieldbus task links against stubs.

## 7. Growth proposals
| ID | Name | Kind | Seam · stage | Layer | Home | Dependencies | Size | Seam | Ready | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| G-PWR-01 | power_electronics datasheet v1.1, claims to parts: rated power tied to a voltage range or a stated current limit; isolated gate drive and switch package corrected in the BOM; magnetics and DC link either in the BOM or named as excluded; efficiency as a design target with its operating point; the script given something to fail against; IEC 62477-1 cited by edition; a DC-DC row in regulatory_path.md | hardware / docs | 5 kW at 48 V on a 36 A switch · 1 | neither | ePhysicalAI-PCB-Hardware-Designs (renamed; out of session scope) | repository access; raw re-read of the Wolfspeed, IXYS, TI and IEC pages | S | 4 | 2 | §3; bom.csv lines 4-6; datasheet lines 18-23 |
| G-PWR-02 | EoSim converter plant: two DC ports with voltage, current and transferred power as state, a setpoint input, heatsink temperature, injectable over-current / over-voltage / over-temperature faults, a precharge scenario; reset contract per EoSim #150 | component | no simulated converter to build against · 4 | API (simulator state; MCP wraps it) | EoSim | EoSim #150 (reset rule) | M | 4 | 4 | §4; energy.py |
| G-PWR-03 | eos CAN, first real backend: `eos_can_*` implemented on one board the simulator can run (loopback first), with a test that fails on the stub; CAN FD and CANopen stated as not present in docs/architecture.md | feature | a CAN contract with only stubs behind it · 3 | API | eos (architecture delta in the same PR) | which board (STM32F407 class is the self-check target); EoSim CANBusController as the peer | M | 4 | 3 | §4; hal_extended.h:89-107; hal_extended_stubs.c:133-156 |

Queued issue, NOT filed (repository out of scope): "eDCDC-5kW: 5 kW over a 48–400 V output needs 104 A; the BOM's switch and current sensor do not carry it, and its gate drivers are low-side parts" with the lines of §3. File it from a session that has the renamed repository, after a duplicate search there and a raw re-read of the three part pages.

## 8. Leads, not verified
- The ISO7741 "4kV" BOM description against the datasheet's "4kV galvanic isolation": which rating (working, withstand, surge) was not read.
- TCAN1042VDRQ1 footprint "SOT23-8" and MAX3485 "SOT23-8" in the BOM: not checked.
- The same family's eUPS-10kVA, eMotorDrive-22kW, ePDU-Smart and eBreaker-Smart rows have no specification table, BOM lines or script of their own.
