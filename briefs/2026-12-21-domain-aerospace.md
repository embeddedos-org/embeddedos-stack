# Domain step — aerospace (roster index 0) · reference product eFC-1000 Primary Flight Computer

Signed: av_grogu · run 2026-12-21 domain (17:17 PT slot) · cycle 2

Sources: the hardware repository's local clone at 794ae12 (fetched today, equal to origin/master), eos f1c210c, eBoot 9e34e24, EoSim 9dbc079, ebuild d30ae52, eos-aero c4df0d5, www a63ab383 (local clones, fetched today). One fetch worker read six faa.gov URLs (section 2). What I read or ran myself is marked "mine"; the worker's reads are leads. This file is named -aerospace because the plain name holds the main run's space-satellite step.

## 0. The other loop's work, found first
`grep -rn av_mando eAerospace_CAD_Design`: nothing. Org-wide search for "eFC-1000", issues and pull requests: 0 and 0. Hardware-repository issue and pull request titles, all states (161 entries), grepped for efc/avionic/certif/DO-178/DO-254/aero/flight: nothing on this product (only #125, the UAV regulatory-path section, and #114, V2X rows). The register's "inherited-unverified:researched" has no artifact I could find. The other loop has not worked this product.

## 1. State of the art (short, from memory — not a source)
A primary flight computer at the highest assurance level is built as independent lanes that compute the same outputs and monitor each other, on simple, analysable processors; a large multi-core application processor sits outside the control path (displays, mission functions) or is brought in only with an interference analysis. The product's parts list has that shape available: two STM32H7B3 (single-core Cortex-M7) beside one RK3588S. The datasheet does not say which of them flies the aircraft.

## 2. Standards and regulatory movement (one worker read of faa.gov, 2026-12-21; all six URLs answered; each was a stored copy dated 2026-12-13 to 2026-12-21; quotes as returned; NOT opened by me)
- AC 20-193, Use of Multi-Core Processors — Active, issued 2024-01-08 (page: faa.gov document 1036408; PDF AC_20-193.pdf read whole by the worker). Applies to systems with "two or more activated cores" where the IDAL of at least one hosted application or of the hardware item "is A, B, or C"; "The AC does not apply when the IDALs are all level D or E." Para 2.7 excludes cores "set up in lock-step mode". The PDF does not name AMC 20-193 or CAST-32A, and has no sentence about a multi-core part with one active core.
- AC 20-115D, Airborne Software Development Assurance Using EUROCAE ED-12( ) and RTCA DO-178( ) — Active, issued 2017-07-21 (document 1032046; PDF read whole). Recognises "RTCA DO-178C, Software Considerations in Airborne Systems and Equipment Certification, dated December 13, 2011"; describes it as "an acceptable means of compliance for the software aspects of type certification or TSO authorization." No sentence describes software as certified by itself.
- AC 20-152A, Development Assurance for Airborne Electronic Hardware — Active, issued 2022-10-07 (document 1041323; the PDF was read verbatim only to character 39,862 of 71,909). Recognises "RTCA DO-254, Design Assurance Guidance for Airborne Electronic Hardware, dated April 19, 2000". Verbatim: "The availability of a COTS IP does not guarantee that it is suitable to be used in a custom device for aircraft systems." The COTS-device section (section 6) was NOT read verbatim; nothing is taken from it.
- NOT read: DO-178C, DO-254, ARP4754B, ARP4761A, ARINC 429, MIL-STD-1553B, MIL-STD-704F, VITA 46 (none is a free first-party page), any EASA text. The website's four target standards for this product are therefore unverified by me.
- What it changes for us (Inferred, from the worker's quotes): (a) "Level A certified" cannot be a property of a board datasheet — approval is of an aircraft, engine or TSO article; (b) the RK3588S with its cores active in a Level A, B or C function falls inside AC 20-193; the two single-core H7B3 parts do not. A design that keeps the flight-critical function on the two H7B3 lanes and the RK3588S outside it avoids that analysis for the critical function. No compliance claim follows from any of this.
No KEV or CVE fact is stated (the feed was not read in this slot).

## 3. Checks on the product's own files (mine: files, arithmetic, one script run)
- The directory is a datasheet, a parts list, a power script and two empty placeholder folders. No netlist, no schematic, no layout.
- **The datasheet states certification as a fact.** Line 2 "Status: Design Phase"; lines 26-27 "Level A certified software", "Level A certified hardware"; the PCB table "Class 3 / DO-254 Level A". The division's own regulatory_path.md lists both under "Certifications Required", 36 months. Filed: hardware #162.
- **Datasheet and parts list disagree.** "CAN FD ×4" against two TCAN1042 transceivers; "8GB LPDDR5" against two parts each described as 8GB; "28VDC MIL-STD-704F" against a list with no power part at all (the script assumes an 85 % converter that is not listed); an XC7A100T, two ZED-F9P and two IMUs on the list and nowhere in the datasheet. Filed: hardware #163.
- Parts-list arithmetic holds: extended costs sum to 1312.65, equal to the TOTAL line.
- Power script run: TOTAL 13.940 W; "28V bus current: 498 mA (at 85% DCDC efficiency: 16.40 W)" — 498 mA is the current before the loss the same line names; no line for the CAN transceivers or the ATECC608B. Noted in #163.
- The XC7A100T is the same part the plan names for FPGA phase 3 (eArm-7 servo workload). Here it is "I/O management" with no role written down.
- Not checked: any part's data sheet.

## 4. What the platform holds for it today (mine)
- eos: `boards/generic-cortex-a76.yaml` names RK3588; `boards/stm32h743.yaml` and `layers/bsp/stm32h7` exist; no STM32H7B3 board. `grep -rli arinc` over .c/.h/.yaml/.md: one hit, the book's bibliography. `grep -rli 1553` over .c/.h: one hit, a crypto table (a number, not the bus). `grep -rln -i "lockstep|cross.monitor|voter"` over .c/.h: one unrelated hit (`services/pkg/eos_pkg.h`). So: no ARINC 429 code, no MIL-STD-1553 code, no lane cross-monitor. Not built by me.
- eBoot: `boards/cortex_a76` (RK3588) and `boards/stm32h7` both register flash_read, flash_write, flash_erase and jump as NULL (lines 31-34 of each board file). Neither processor of this product can be installed to or verified by the bootloader today.
- ebuild: RK3588 appears in two generator files; STM32H7B3 nowhere.
- eos-aero: three AeroSwift app directories and docs; nothing on a flight computer (directory listing only).
- EoSim: an `ARINC429` peripheral exists (word packing: label, SDI, 19 data bits, SSM; bit 31 is never set — whether that is the parity position is my memory of the standard, a lead) and a `MIL1553Bus`. The aircraft simulator registers `arinc0` and never puts a word on it: after 20,000 ticks of cruise, takeoff and engine_failure the bus counters read tx 0, rx 0 (probe, mine). The flight state exists only as a Python dict; firmware under test has no bus to read it from.
- **EoSim cruise never reaches its targets** (probe, mine, 100,000 ticks): it declares 35,000 ft and 250 kts and settles at 34,129 ft, 152.2 kts, throttle 100 %, pitch 6.5 degrees. Thrust and drag balance near 160 kts, and state rounded every tick discards the last increments. Filed: EoSim #459 (searched: 4 aircraft issues and 5 open pull requests, none on this).

## 5. The use case (selected by me)
**Two flight-control lanes that catch each other:** each STM32H7B3 runs EoS and the same control law on air data and attitude received as ARINC 429 words; each sends its surface command and a heartbeat; when one lane goes silent or its command disagrees beyond a threshold for a set time, the other takes the surfaces and says so. The RK3588S is outside this path. Shown first in EoSim (two lanes, one simulated aircraft, an injected lane fault), then on two STM32H7 boards. Pipeline stage: **selected** (cycle 2, by me against the files; before: inherited-unverified:researched). Today 0 of its pieces exist: no ARINC 429 contract or driver in eos, no cross-monitor, no bus traffic or lane fault in the simulator, no bootloader flash ops on either processor. Nothing is supported and nothing here is a certification statement.

## 6. Seams
1. A reference datasheet that says "certified" and does not match its parts (stage 1, choosing hardware).
2. A simulated aircraft that carries nothing on its avionics bus and cannot hold its own cruise (stages 4, 5).
3. No avionics-bus contract in the operating system: every flight-computer project starts by writing its own ARINC 429 packing (stage 3).

## 7. Growth proposals
Prefixes G-AERO-, G-AVI-, G-FC- grepped first across growth-backlog.md, STATE.json and briefs/: unused. G-AERO- taken.
| ID | Name | Kind | Seam + stage | Layer | Home | Dependencies | Size | Seam | Ready | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| G-AERO-01 | eFC-1000 datasheet that states targets and matches its parts list: certification rows reworded as design targets; CAN count, memory, 28 V front end, FPGA, GNSS and IMU rows reconciled; which processor holds the flight-critical function written down | hardware + docs | "Level A certified" on a design-phase board; a 28 V product with no power part · 1 | neither | the hardware repository (reachable through the old name) | none | S | 4 | 5 | section 3; hardware #162, #163 |
| G-AERO-02 | EoSim aircraft that talks on its bus and can lose a lane: the simulator publishes air data and attitude as ARINC 429 words on `arinc0` from a small label table; two-lane fixture with lane-silent and lane-disagree scenarios; cruise that reaches its targets | feature | flight state exists only as a Python dict; no fault to test a monitor against · 4, 5 | API (+MCP via EoSim) | EoSim | EoSim #459; contributor pull requests on the same file (#373, #161, #211) landing first | M | 4 | 3 | section 4 |
| G-AERO-03 | eos ARINC 429 contract and lane cross-monitor: a public header for word pack/unpack and a receive/transmit HAL interface with host tests, then a small service that compares two lanes' commands and heartbeats and reports the takeover; API first, no MCP tool until the contract exists | component | no avionics-bus code in eos (one bibliography hit); each project writes its own · 3 | API | eos | none for the word contract; G-AERO-02 to show the monitor; a first-party read of the ARINC 429 word layout (not free) before the header is called conformant | M | 4 | 3 | section 4 |

## 8. Not filed, and why
- ARINC 429 parity in the EoSim peripheral: my memory of the standard, no first-party read. Lead.
- eBoot NULL flash ops on cortex_a76 and stm32h7: the STM32H7 half is G-SAT-03 (row 128); the changelog of eBoot #190 already records the NULL ops. Not a new issue.
- `aircraft_components` datasheet line 14 "0–50,000 ft (certified)": seen in a grep, not looked into; mentioned inside #162.
- "arinc0 never carries a word": my own new work (G-AERO-02), so no issue.
- The nine hardware-repository notes queued by earlier runs: still NOT filed (this step filed its own two only).

Pointer 0 -> 37 (sustainable-electronics): the backward walk has reached the start; I wrapped it so the slot has a next step. The next cycle's order is still the main run's decision and may replace this.
