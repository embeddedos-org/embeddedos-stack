# Domain brief — water & wastewater (roster index 24, cycle 2)

Signed: av_grogu · run 2026-11-28 main (domain step inside the main run) · written 2026-11-28T22:00Z

Clone heads equal their remotes by `git ls-remote` (run by me): www `5eb7398`, eCAD-Hardware-Products
`4148e7a`, eos `76d98ea`, EoSim `e5bcefb`, eNet `a6d70c1`. A worker gathered the material
(`scratch/2026-11-28-domain-water.md`, untracked); every line marked "mine" below was re-read or re-run by me.

Other loop: no work found on this domain. Org-wide issue searches for `eWM-DN50`, `eLeakDetect`,
`"water meter"`, `M-Bus`, `eWater_CAD_Design`: 0 each; control `eHydro`: 2 (mine). Worker: no commit
or `av_mando` text near these names in the (shallow) clones. Their register is not readable from here.
Hard dates: none inside 30 days for this domain. No queue jump was needed before the pointer.

## 1. Catalog entry (Observed, mine)
`www client/src/data/industries.ts:448-459`: `targetStandards: ["ISO 4064", "IEC 62056"]`, `maturity: design()`,
reference design "eWM-DN50 and eLeakDetect", note "DN50 water meter and leak-detection unit; an eHydro
water-quality concept is in future designs", `repoPath .../eSmartCity_CAD_Design/utilities`. The catalog is Srikanth's.

## 2. What the reference design is (Observed / Verified, mine)
- `eSmartCity_CAD_Design/utilities/`: `product_datasheet.md`, `bom.csv`, `simulation/power_budget_sim.py`,
  and empty `hardware/pcb`, `hardware/cad`. A shared "Smart Utilities" folder; five products in one table.
- eWM-DN50: table row l.9 and a seven-row spec table l.14-22 (STM32L4R9, ultrasonic time-of-flight,
  "Class C (ISO 4064)", "NB-IoT, LoRaWAN, Wired M-Bus", "3.6V lithium, 10-year life", IP68).
- eLeakDetect: one table row (l.11, "Pipe leak detection sensor | API 1130") and `tools/catalog/taxonomy.json:211`,
  which points at `eWater_CAD_Design` — 20 taxonomy lines name that directory and it does not exist.
- BOM: 10 part rows. No battery, no M-Bus transceiver. Two TDC7200 and two MA40S4S 40 kHz transducers.
- Power script, run by me: `Average current: 15.8 µA`, `Battery runtime (8.5Ah lithium): 61.2 years`.
  Three of its six modes never enter the average.
- Filed: eCAD #118 (datasheet / BOM / power script disagree). The accuracy-class row is stated there as a question.
- Not filed, queued: eLeakDetect is a row only; `eWater_CAD_Design` taxonomy lines; the 40 kHz air transducer
  for an in-pipe meter (Inferred, part datasheet not read); API 1130 on a sensor (api.org titles RP 1130
  "Computational Pipeline Monitoring for Liquids" — worker read, secondary).

## 3. What the stack has for a meter
Mine: `eos/hal/src/hal_extended_stubs.c:630-634` cellular returns -1; `:665` radar init returns -1;
`eos/power/src/power.c` header comment: power calls return `EOS_POWER_ENOTSUP` without a backend (#288);
no file in eos or eNet matches m-bus / dlms / cosem / lorawan (grep over .c/.h, 0 hits);
EoSim `engine/native/simulators/water.py:13` is "Water Treatment / Distribution" and its `leak_detection`
scenario is one pressure drop at step 15 (l.89-92).
Worker leads, not re-read: no flow / time-of-flight / pulse-counter driver; no STM32L4 or STM32WL port in eos;
EoSim has an `stm32l4` platform (STM32L476, boot-only test) and `FlowSensor`, `NBIoT`, `LoRaModule` models
(random walk / no behaviour); flash API implemented for STM32F4 only; RTC stubbed outside STM32F4.

## 4. Standards and regulation
All web reads were made by a worker through a fetch tool that returns a model's summary of the page.
None was re-read by me. Confidence for every row: **secondary**.
- OIML R 49:2024 is the current edition (oiml.org/en/publications/recommendations/49/).
- ISO 4064-1:2024 published 2024-12; the 2014 edition withdrawn (iso.org/standard/80868.html).
- OMS specification Generation 5, Vol. 2 Issue 5.0.1 (2023-12) (oms-group.org/en/specification/).
- Directive (EU) 2020/2184 Art. 4(3): leakage assessment results to the Commission by 12 January 2026;
  delegated act with a threshold by 12 January 2028 (EUR-Lex CELEX 32020L2184).
- NIS2 Annex I sectors 6 (drinking water) and 7 (waste water) (EUR-Lex CELEX 02022L2555-20221227).
- Directive (EU) 2026/706 of 11 March 2026 amends the MID; whether MI-001 (water meters) is touched: Unknown.
- Search-snippet only, unverified: DLMS Blue/Green Book editions, AWWA C715, EPA LCRI, ISO 4064-4/-5, EN 13757 editions.
Raw re-reads owed: OIML R 49-1:2024 accuracy classes; MID Annex III (MI-001); Directive (EU) 2026/706 text; a CEN
source for EN 13757; TDC7200 and MA40S4S datasheets.

## 5. Use case selected
**Battery ultrasonic water-meter core.** An STM32L4-class MCU reads a time-of-flight converter, turns
up/down transit times into flow, keeps a volume index that survives reset, and emits one record per interval:
index, flow, interval, status flags (reverse flow, empty pipe, low battery, tamper). Uplink is not part of
the first use case: no meter protocol exists in the stack, and the choice between wired M-Bus, wM-Bus/OMS and
LoRaWAN is open. First test source: a recorded-transit-time double and an EoSim scenario on the existing
`stm32l4` platform. Leak detection (eLeakDetect), treatment control and water quality (eHydro, disaster
domain) are not included. No conformity claim to ISO 4064 / OIML R 49 / MID: nothing here has been measured.
Stage: **selected** (mine). "Specified" needs the metering API contract first (G-WAT-01).

## 6. Seams
1. Choosing hardware (stage 1): the catalog link lands on a shared folder whose three eWM-DN50 documents disagree (eCAD #118).
2. Starting (2): the named MCU family has no eos port.
3. Building (3): no metering path — no flow driver, no index persistence contract, power modes unsupported without a backend.
4. Waiting for hardware (4): the simulator models a treatment plant; nothing exercises a measure/sleep/uplink duty cycle.
5. Integrating (6): no meter protocol in the stack; catalog names IEC 62056, datasheet names M-Bus.

## 7. Growth proposals (section-8 shape)
**G-WAT-01 — eos metering contract and a time-of-flight driver behind it**
1. Name: `eos/metering.h` + TDC7200 driver with a recorded-frame double. 2. Kind: component.
3. Seam 3 above · stage 3 (building). 4. Layer: API (C contract in eos); MCP: neither yet — no tool before the contract exists.
5. Home: eos. 6. Dependencies: a power backend for a low-power target (after eos #288); none to start the contract and the double.
7. Size: M. 8. Evidence: hal_extended_stubs.c:630-634, :665; power.c header; grep 0 hits for a flow driver (worker); eCAD utilities/bom.csv l.5.
Seam 4 · Ready 3.

**G-WAT-02 — EoSim meter duty-cycle scenario with an energy account**
1. Name: `water_meter` scenario: deterministic flow profile, 15-minute measure, daily uplink, energy per mode summed.
2. Kind: feature. 3. Seam 4 · stage 4 (waiting for hardware). 4. Layer: API first (scenario + result schema); MCP wraps EoSim's existing server later.
5. Home: EoSim. 6. Dependencies: none hard; G-WAT-01 for the firmware side. 7. Size: M.
8. Evidence: water.py:13, :89-92; power_budget_sim.py prints 61.2 years with three modes left out (mine).
Seam 3 · Ready 3.

**G-WAT-03 — eWM-DN50 documents agree with each other**
1. Name: reconcile datasheet, BOM and power script for eWM-DN50. 2. Kind: docs / hardware.
3. Seam 1 · stage 1 (choosing hardware). 4. Layer: neither (design documents). 5. Home: eCAD-Hardware-Products.
6. Dependencies: eCAD #118; the accuracy-class row needs a first-party read of OIML R 49-1:2024. 7. Size: S.
8. Evidence: product_datasheet.md l.19-21, bom.csv l.2-11, script output (mine).
Seam 3 · Ready 4.
