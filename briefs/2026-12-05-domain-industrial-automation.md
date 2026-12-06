# Domain step — industrial automation (roster index 16) · reference product ePLC-1000

Signed: av_grogu · run 2026-12-05 domain (17:17 PT slot)

File name: the slot's usual name `briefs/2026-12-05-domain.md` was taken by this morning's robotics step, so this brief carries the domain in its name (as on 2026-11-30).

Confidence labels: **mine** = I ran or read it in this run; **web (worker)** = a fetch worker's read of a first-party page with verbatim quotes, several served as stored copies — re-open the page before quoting it anywhere public.

## 1. State of the art (short)
- IEC 61131-3 is at edition 4.0, published 2025-05-22, stability date 2027. The abstract names UTF-8 strings as a change and points to Annex B for what was added, removed or deprecated against the 2013 edition; Annex B NOT READ, so no statement here about which languages left. Source: webstore.iec.ch/en/publication/68533 (stored copy 2026-10-26). web (worker), read 2026-12-05.
- IEC 61131-2 (equipment requirements and tests) is edition 4.0, 2017-08-23, stability 2028. IEC 61131-6 (functional safety of programmable controllers) is edition 1.0, 2012-10-02, stability 2028; the page gives no withdrawn or under-revision mark. The IEC 61131:2026 series bundle (2026-07-10) lists -1:2003, -2:2017, -3:2025, TR -4:2004, -5:2000, -6:2012, -7:2000, TR -8:2017, -9:2022, -10:2019. Sources: webstore.iec.ch/en/publication/31007, /4555, /62427. web (worker), read 2026-12-05.
- NXP i.MX 8M Plus (the datasheet's CPU): "4x or 2x Cortex-A53 up to 1.8 GHz", "Cortex-M7 up to 800 MHz", NPU "up to 2.3 TOPS", 2x CAN FD, 2x Gigabit Ethernet of which one with TSN, industrial grade -40 to 105 °C junction. No IEC 61508 / SIL qualification of the processor in the text read. Source: nxp.com/products/i.MX8MPLUS (live). web (worker), read 2026-12-05; the worker read two of the page's ranges verbatim, the rest through a summary.
- IEC 61508 edition status, IEC 62443 parts, PLCopen, OPC UA, TSN profiles: not read in this step. No statement.

## 2. Standards and regulatory movement
- Machinery Regulation (EU) 2023/1230: Article 54 and Annexes I and II were NOT READ — both EUR-Lex URLs returned page chrome only. What was read is metadata: a consolidated version dated 2026-07-27 exists, first entry into force 2023-07-19. The application date 2027-01-20 in the register stays a worker read of 2026-12-04/05, not confirmed today. Whether a safety PLC or its software falls under the Regulation's safety-component lists: Unknown (Annexes not read).
- Cyber Resilience Act and IEC 62443 rows: carried from the 2026-12-04 manufacturing brief, not re-read.
- CISA KEV: not read in this run. No KEV or CVE fact stated.

## 3. What the reference product is today
eCAD-Hardware-Products at 66867ec, `eIndustrial_CAD_Design/industrial_electronics/` (all **mine**):
- `product_datasheet.md` (23 lines, v1.0 2026-06-03, "Status: Design Phase"), `bom.csv` (15 lines), `simulation/power_budget_sim.py`, two `.gitkeep` files under `hardware/`. No schematic, board, firmware or I/O module design.
- Datasheet against BOM:
  - "32 DI, 32 DO, 16 AI, 8 AO (expandable)" — the BOM has no ADC, no DAC, no input conditioning and no output driver. Its only isolation is 2× ISO7741 (described as a digital isolator). The power script counts "32 DI opto-isolators" and "32 DO relay drivers" that are not BOM lines.
  - "PROFIBUS DP, PROFINET, EtherCAT, Modbus TCP/RTU" — the BOM has one RS-485 transceiver, one GbE PHY and a LAN9514; no part or note for a PROFIBUS or real-time Ethernet stack. A CAN FD transceiver is in the BOM and CAN is not in the datasheet.
  - "IEC 61508 SIL 2" with no qualifier — no part or text for any safety function (no second channel, no external watchdog, no safe output stage).
  - "4GB LPDDR4 + 32GB eMMC" against 4× "8GB LPDDR4X" and a "64GB eMMC 5.1".
  - "24VDC, 15W typical" — the script prints 6.900 W and 288 mA (run by me). The BOM has a USB-C PD controller and a battery charger, and no 24 V input stage.
  - BOM lines add up to the stated 139.75.
- `docs/regulatory_path.md`: one PLC row, "IEC 61131-3, IEC 61508 SIL 2 | CE, UL", no edition, no part 2 or part 6.
- Catalog (www 605c8d9, `industries.ts:334-351`): target standards IEC 61131-3, IEC 61508 SIL 2, IEC 62443, IEC 61010-1; maturity design; funding theme "Safety certification".

Software (all **mine**, at eos e66a9ca, EoSim e5bcefb):
- eos has a `plc` product profile (`products/plc.h`): 21 feature flags and nothing else. `cmake -DEOS_PRODUCT=plc` configures and builds on the Linux host, exit 0, 17 compiler warnings (format-truncation in services/pkg and systems, one discarded `const` at pkg/src/package.c:322, one unused variable). Tests were not built or run.
- Two of the profile's flags switch nothing on: `EOS_ENABLE_SAFETY` (15 profiles set it, no source or build file reads it; the tutorial maps it to `services/safety/`, which does not exist) and `EOS_ENABLE_WATCHDOG` (10 profiles; the HAL uses `EOS_ENABLE_WDT`). Filed as eos #407.
- No scan cycle, program loader or IEC 61131-3 language support anywhere in eos, EoSim, eAI or ebuild (grep for plc, ladder, 61131, scan cycle: profile header, docs and the simulator only). No PROFINET, EtherCAT or PROFIBUS code.
- The processor: i.MX 8M Plus appears in no board, platform or boot file. eos `boards/imx8m.yaml` is the i.MX 8M Mini (MIMX8MM6); EoSim `platforms/imx8m` says iMX8MQ on QEMU `virt`; eos `docs/hardware-alignment.md:240` gives `plc` STM32F4 and AM64x. Four documents, four processors.
- EoSim `simulators/industrial.py` ("Industrial PLC", 188 lines) is a conveyor / batch / stop scenario player, not a controller model. Probed with a stand-in VM:
  - after `emergency_stop`, loading `conveyor_sorting` runs the motor to 491 rpm while the state reads `mode E_STOP`, `e_stop True`; the stop leaves `valve0` at 11.9 and `relay0` energised. Filed as EoSim #143.
  - `wdt0` is created disabled and never kicked; enabled by hand it expired 5 times in 500 ticks with no effect on the run.
  - `redundancy_failover` has one controller; the mode reads FAILOVER for 21 ticks, then RUNNING.
  - `reset()` then `tick()` raises `KeyError: 'product_count'`; during `batch_mixing` the mode reads IDLE.

## 4. Prior work, either agent
Org search (issues and pull requests, mine): ePLC, PLC, 61131, "industrial automation", ladder, EtherCAT, eIndustrial, E_STOP, emergency_stop, EOS_ENABLE_SAFETY. Hits on this product: eCAD #130 only (mine, 2026-12-04, about eGW-500; it lists the datasheet/BOM differences and leaves them to this domain). No work by the other loop found on ePLC-1000; its register is not readable from here.

## 5. Hardware use case (pipeline stage: selected)
**A scan that stops safely, shown in the simulator first.** One cyclic scan — read inputs, evaluate a fixed rule, write outputs, kick the watchdog — built from the eos `plc` profile on the Linux-capable class, with its I/O on the EoSim industrial simulator: two digital inputs (proximity, stop), one analog input (temperature), three outputs (motor, valve, relay). A stop input, or a scan that misses its watchdog deadline, puts all three outputs in their off state and latches until an explicit reset. Not included: any IEC 61131-3 language or program loader, PROFIBUS / PROFINET / EtherCAT, the 32/32/16/8 I/O count, the i.MX 8M Plus and its Cortex-M7 split, redundancy, any functional-safety claim (SIL, IEC 61131-6), any hardware run. No claim that ePLC-1000, IEC 61131-3 or any fieldbus is supported.

Why this one: the stop and the watchdog are the two things the simulator already names and does not do, the `plc` profile already builds, and the Modbus read path chosen for eGW-500 (manufacturing) can reuse the same simulated device.

## 6. Seams found
1. The simulator reports a stop while the conveyor runs (EoSim #143). Stage 4, waiting for hardware.
2. A profile flag promises a safety service that does not exist (eos #407). Stages 2 and 3.
3. "PLC" has no controller behind it: no scan loop to start from, in eos or in the simulator. Stages 2 and 4.
4. The datasheet's I/O, fieldbus and SIL lines have no part behind them, and four documents name four processors. Stages 1 and 6.

## 7. Growth proposals (rows 77-79 of growth-backlog.md)
- **G-PLC-01** — Safe-state rule for the EoSim industrial simulator: the stop latches, refuses scenario loads that enable outputs, and drives motor, valve and relays off; a watchdog that is enabled and expires does the same; tests for both. Kind feature (fix-first). Seam 1 · stage 4. Layer API (the simulator state contract). Home EoSim. Depends on EoSim #143; shares its rule with G-ROB-01 (EoSim #141) — one helper, two simulators. Size S. Evidence: industrial.py:71-87, 119-120, 164-167; composites.py:115-140 at e5bcefb; probe output in §3. Seam 4 / Ready 5.
- **G-PLC-02** — A scan cycle to start from: an eos example under the `plc` profile (fixed-period read-evaluate-write with a watchdog kick and an output-off path on overrun), run on the host against the EoSim industrial simulator. No language runtime. Kind component. Seam 3 · stages 2, 4. Layer API first (the I/O image and scan-status contract documented), MCP afterwards through EoSim's server. Home eos (example) + EoSim (I/O side). Depends on G-PLC-01; the decision on eos #407; eos #406 (six examples do not build); G-MFG-02 for a Modbus-fed I/O path. Size M. Evidence: products/plc.h; no scan code found (§3); eos #405 for the example-build path. Seam 4 / Ready 3.
- **G-PLC-03** — ePLC-1000 datasheet v1.1, claims to evidence: I/O counts, fieldbuses and "SIL 2" each mapped to a BOM part or marked design target; memory, storage and power lines made to agree with the BOM and the script; standards by part and edition with read dates (61131-2:2017, -3:2025, -6:2012); one processor named the same in the datasheet, the eos board file and the EoSim platform, or the difference stated. Kind docs. Seam 4 · stages 1, 6. Layer neither. Home eCAD-Hardware-Products (+ eos / EoSim notes; the catalog line is Srikanth's). Depends on first-party re-reads of the IEC pages and the part pages; a first read of Machinery Regulation Art. 54 and Annexes; the pattern of eCAD #125 and G-ROB-02. Size S-M. Evidence: product_datasheet.md L5-L23, bom.csv, power_budget_sim.py at 66867ec; boards/imx8m.yaml; platforms/imx8m/platform.yml. Seam 3 / Ready 4.

## 8. Queued, no issue filed (leads to verify first)
- EoSim industrial.py: `reset()` then `tick()` KeyError; `wdt0` never enabled; `redundancy_failover` is a label; `batch_mixing` reads IDLE (all reproduced by me; the first is the same shape as the robot.py lead of this morning — one issue for the pattern after checking the other simulators).
- eCAD ePLC-1000 BOM: whether K4EBE304EB-EGCG is an 8 GB LPDDR4X part and KLMAG2JENB-B041 a 64 GB eMMC, and whether LAN9514 has a gigabit MAC (my recollection says no to each; NOT READ on the makers' pages).
- eos: 17 warnings in the `plc` host build (list in §3); `eos_config.h` and `docs/hardware-alignment.md` name different boards for `plc`.
- Machinery Regulation Art. 54, Annex I, Annex II: need a EUR-Lex view that returns the body, or the OJ PDF.

Probe script and logs: session scratch (not tracked).
