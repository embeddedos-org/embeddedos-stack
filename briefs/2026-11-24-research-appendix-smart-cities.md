Signed: av_grogu (worker output - leads until checked)

# Domain research step: smart-cities / eTrafficCtrl — 2026-11-24

Read-only. Nothing was written to GitHub; no repository file was modified. Local clones were not fetched
(HEADs: ecad-hardware-products fdad17f 2026-11-24, eos 1132ad8 2026-11-24, enet 3911f39 2026-11-24,
eosim f429212 2026-11-23, eboot c832742 2026-11-24). Remote branch lists were read through `gh api`.

Evidence labels: **Verified** = I ran a command and read the output. **Observed** = I read it in the file.
**Inferred**, **Assumed**, **Unknown** as in the project rules. Web facts carry their own confidence label.

---

## PART A — first-party read

### A1. www catalog entry (Observed)

`/home/claude/www.embeddedos.org/client/src/data/industries.ts:489-502`

```
490  id: "smart-cities",
492  blurb: "Street lighting, traffic, waste management, and civic sensing.",
494  targetStandards: ["NTCIP 1202", "IEC 62264", "ISO 14906"],
495  maturity: design(),
497  name: "eTrafficCtrl",
498  note: "Traffic signal controller to NTCIP 1202, with smart parking, lighting and civic sensing units",
499  repoPath: `${CAD}/eSmartCity_CAD_Design/urban_infrastructure`,
501  fundingTheme: "Decarbonisation",
```

### A2. eTrafficCtrl in ecad-hardware-products (Observed; everything that exists)

The whole product is four small files plus three empty directories:

| File | Size | Content |
|---|---|---|
| `eSmartCity_CAD_Design/urban_infrastructure/product_datasheet.md` | 23 lines | family table (5 models) + one 7-row spec table for eTrafficCtrl |
| `eSmartCity_CAD_Design/urban_infrastructure/bom.csv` | 13 lines | 11 part rows + total |
| `eSmartCity_CAD_Design/urban_infrastructure/simulation/power_budget_sim.py` | 25 lines | sums ten constants |
| `eSmartCity_CAD_Design/urban_infrastructure/hardware/{pcb,cad,antenna}/.gitkeep` | 0 bytes each | no schematic, no PCB, no enclosure |

Other mentions: `eSmartCity_CAD_Design/README.md:9` (`| urban_infrastructure | Traffic lights, parking, streetlights | IEC 62264 | Design |`),
`eSmartCity_CAD_Design/docs/regulatory_path.md:6` (`| Traffic controller | NTCIP 1202, ITE | FHWA, local DoT |`),
`eSmartCity_CAD_Design/ebuild_simulation/README.md:3` ("traffic signal timing optimization" named as a simulation target; the only script is the power sum),
`tools/catalog/divisions/eSmartCity_CAD_Design.json:3-4` ("The hand-authored telecom, urban_infrastructure and utilities directories predate this catalog and are left as written." — so urban_infrastructure has no catalog entry),
`tools/catalog/product_inventory.json:1` (inventory row `eSmartCity_CAD_Design:urban_infrastructure`, lifecycle `design`),
`tools/catalog/taxonomy.json:120` (`["eTraffic", "eTransport_CAD_Design", "traffic_management"]` — that directory does not exist; the taxonomy file says of itself that it is a work plan, so this is a gap, not a defect).

Datasheet (full spec table, lines 14-23):
```
17 | **MCU** | NXP i.MX 8M Plus (AI traffic optimization) |
18 | **Connectivity** | 4G LTE, Wi-Fi 6, Ethernet, V2X |
19 | **Sensors** | Radar vehicle detection, camera AI |
20 | **Power** | 230VAC mains + UPS backup |
21 | **Communication** | NTCIP 1202, SNMP, MQTT |
22 | **Operating temp** | -40°C to +70°C |
23 | **IP Rating** | IP66 |
```
BOM (lines 2-10): U1 MIMX8ML8DVNLZAB; U2 2× K4EBE304EB-EGCG "8GB LPDDR4X"; U3 64GB eMMC; U4 Quectel EC25-AF;
U5 `TEKTON3,QFN,Autotalks,TEKTON3,V2X DSRC + C-V2X,120.00`; U6 `ESP32-S3 ... Wi-Fi 6 + BLE`; U7 4× KSZ9031RNXIA GbE PHY;
U8 ATECC608B; U9 `HLK-PM01 ... AC-DC 5V power module,1.80`. Total 237.30 (Verified: the extended costs sum to 237.30).

Power script (Verified, ran it): electronics 14.07 W, with LED heads 110.07 W, 964 kWh/year.

### A3. Internal contradictions and gaps in the eTrafficCtrl files

| # | What | Evidence | Label |
|---|---|---|---|
| 1 | BOM still describes the V2X part as DSRC + C-V2X. The same part was re-described in two sibling BOMs by PR #88/#92 ("C-V2X transceiver (dual-mode chipset; DSRC not used in the US)", `eAerospace_CAD_Design/uav_drone_systems/bom.csv:10`; `eRadar360_CAD_Design/hardware/bom.csv:5`). eTrafficCtrl was missed. A traffic signal controller with a V2X radio is roadside equipment — the class whose DSRC licences cancel on 2026-12-14. | `urban_infrastructure/bom.csv:6` | Observed + B1 |
| 2 | Same chip, three different packages and two prices inside one repo: `QFN` $120.00 here; `BGA-196` $18.50 in `eRadar360_CAD_Design/hardware/bom.csv:5`; "40 MHz crystal for TEKTON3" there, no crystal here. | `bom.csv:6` vs eRadar360 bom:5, :28 | Observed |
| 3 | Datasheet names radar and camera sensors; the power script budgets "Radar sensor 2.0 W" and "Camera (4K AI) 3.5 W"; the BOM has no radar, no camera, no connector for either. | datasheet:19; power_budget_sim.py:11-12; bom.csv (absent) | Observed |
| 4 | "230VAC mains + UPS backup": no battery, charger, supercap or UPS part in the BOM. | datasheet:20; bom.csv (absent) | Observed |
| 5 | The only supply part is one HLK-PM01. The script's own electronics total is 14.07 W. HLK-PM01 is, from memory, a 5 V / 600 mA / 3 W module. | bom.csv:10; script output | Observed for the mismatch being possible; part rating **from memory, unverified** (manufacturer page not loaded) |
| 6 | "Wi-Fi 6" is claimed for an ESP32-S3. From memory ESP32-S3 is 802.11 b/g/n (Wi-Fi 4); Wi-Fi 6 is the C6/C5. | datasheet:18; bom.csv:7 | Observed claim; capability **from memory, unverified** (espressif.com fetch blocked) |
| 7 | Operating range "-40°C to +70°C" with SoC order code MIMX8ML8**D**VNLZAB. From memory the "D" temperature letter is the consumer grade (0 °C lower limit); the industrial code is "C" (…CVNKZAB). | datasheet:22; bom.csv:2 | Observed claim; grade **from memory, unverified** (nxp.com fetch blocked) |
| 8 | RAM row: "8GB LPDDR4X", qty 2, part K4EBE304EB-EGCG. From memory that Samsung number is a 32 Gb (4 GB) LPDDR3 part, a memory type the i.MX 8M Plus does not support. Issue #98 (open) already records the same row in smart_home as "2 × 4 GB LPDDR4X". | bom.csv:3 | Observed row; part identity **from memory, unverified** |
| 9 | 4× GbE PHY, no Ethernet switch, no magnetics, no RJ45. From memory the i.MX 8M Plus has two Ethernet MACs. | bom.csv:8 | Observed; MAC count from memory |
| 10 | A signal controller with no signal outputs: the script powers "LED signal heads x12" (96 W), but there is no load switch, triac/SSR, current-sense or field-terminal part. | power_budget_sim.py:13; bom.csv (absent) | Observed |
| 11 | No independent safety monitor. Nothing in the datasheet, BOM or repo names a conflict monitor / MMU / CMU. Verified: `grep -rni "mmu\|conflict monitor\|NEMA TS\|ATC 5201\|ATC 5301\|NTCIP\|J2735\|SPaT"` over the repo returns only the eTrafficCtrl NTCIP lines and eRadar360's SPaT receive lines. | grep | Verified (absence) |
| 12 | No cabinet standard is named (NEMA TS 2, ATC 5201/5301, Caltrans 170/2070, or an EU equivalent such as EN 12675/EN 50556). "IP66" and "230VAC" suggest a pole-mounted European unit; "NTCIP 1202" and EC25-**AF** (from memory the North-America LTE variant) suggest the US. The files do not say which market. | datasheet:8, :20, :23; bom.csv:5 | Observed; EC25-AF region from memory |
| 13 | Standards lines disagree: www `["NTCIP 1202","IEC 62264","ISO 14906"]`; datasheet row "IEC 62264, NTCIP 1202"; division README "IEC 62264" only; regulatory path "NTCIP 1202, ITE". IEC 62264 is enterprise-control system integration and ISO 14906 is electronic fee collection — neither is a signal-controller standard (Inferred from the standards' titles; not re-read today). | industries.ts:494; datasheet:8; README.md:9; regulatory_path.md:6 | Observed |
| 14 | "MCU" row holds a quad-core application processor. | datasheet:17 | Observed |
| 15 | "Communication: NTCIP 1202, SNMP, MQTT" and README line 3 "all designed to run the eOS smart city embedded stack". No NTCIP, SNMP or smart-city stack exists in eos (A4). | datasheet:21; README.md:3 | Observed + Verified absence |
| 16 | Four of the five family models (eParkSensor, eStreetLight, eEnvStation, eSafety-Cam) are one table row each; the BOM and script cover only eTrafficCtrl. The www note promises "with smart parking, lighting and civic sensing units". | datasheet:9-12; industries.ts:498 | Observed |
| 17 | www says `maturity: design()`; `hardware/pcb`, `hardware/cad`, `hardware/antenna` contain only `.gitkeep`. | industries.ts:495; file listing | Verified |

### A4. What exists today that a traffic signal controller needs

Verified by grep over each repo (excluding .git, build, node_modules), then by reading the function bodies listed.

| Need | eos | enet | eosim | eboot |
|---|---|---|---|---|
| NTCIP / SNMP agent | absent (0 files) | absent | name only: `eosim/core/domains.py:369` `standards=["NTCIP","UTMC","ETSI ITS"]` | absent |
| SAE J2735 / SPaT / MAP encode | absent (only prose in `docs/book/part5-hardware/ch24-eradar360.md:97`) | absent | absent | absent |
| V2X / C-V2X stack | absent (prose only) | one prose line (`docs/ocpp-target-decision.md:34`, about OCPP) | toy model: `eosim/engine/native/simulators/v2x.py` (101 lines; counters and random walk, no message content) | absent |
| Modbus / RS-485 | absent (0 hits for modbus, rs485, half-duplex) | docs only (7 files) | simulated peripherals (`engine/native/peripherals/buses_industrial.py`) | absent |
| Watchdog | **real for STM32F4**: `hal/src/hal_extended.c:178-195` writes IWDG_KR/PR/RLR. Everything else stub: `hal/src/hal_extended_stubs.c:555-561` (`return -1`). API `hal/include/eos/hal_extended.h:574-579`. No window watchdog, no external-watchdog hook. | — | `WatchdogTimer` peripheral used by the sims | dispatch only: `hal/hal_core.c:92-102` forwards to `g_ops->watchdog_init/feed` if a port registers them; declared `include/eos_hal.h:185-186` |
| Ethernet driver | **stub**: `hal/src/hal_extended_stubs.c:199-232` (`eos_eth_init` → `-1`, `eos_eth_link_up` → `false`). No MAC driver in `hal/src/hal_stm32f4/` (adc, gpio, i2c, rcc, spi, timer, uart only). | repo is docs only ("Status: Implemented — in eos, at net/. Not here." README) | simulated | 1 file mentions |
| IP stack | **absent on targets**: `net/src/net.c:54-58` `eos_net_connect` is `(void)…; return -1;`. POSIX host backend `net/src/net_posix.c` exists. STATUS.md: "There is no protocol implementation of any kind." (STATUS.md is dated 29 Aug 2026 — older than the tree.) | — | — | — |
| Time: PTP / IEEE 1588 | absent (0 files) | absent | absent | absent |
| Time: GPS | NMEA parser only: `services/gps/src/gps_nmea.c` (67 lines), `drivers/src/gps_nmea.c` (65 lines), `eos_gps_parse_gprmc()`; no PPS discipline. RTC API `hal_extended.h:484-491` (64-bit unix time landed in eos #271). | — | `GPSModule` peripheral | — |
| GPIO / timers / UART on STM32F407 | present as source: `hal/src/hal_stm32f4/hal_stm32f4_{gpio,timer,uart}.c`, `boards/stm32f407_discovery`, `boards/rp2350.yaml`. Not run by me — NOT RUN. | | | |
| Traffic model | absent (no `products/traffic*.h`; 48 product headers, none for traffic) | — | `engine/native/simulators/traffic.py` (108 lines), `gui/renderers/traffic.py`, templates `gui/product_templates.py:529-540, 808-819` | — |

Summary: for a signal controller, the org has GPIO/timer/UART source for STM32F407, one real watchdog (STM32F4 IWDG), a
NMEA parser, and a toy simulator. NTCIP, SNMP, J2735, any V2X stack, Ethernet, a target IP stack, PTP, Modbus and RS-485
are absent. No file in any of the four repos defines phases, rings, intervals or a conflict table.

### A5. Coordination

Searches run (Verified, 2026-11-24; each as `is:issue` and `is:pull-request`, the API rejects the bare query):

| Query (`org:embeddedos-org …`) | Issues | PRs | Relevant hits |
|---|---|---|---|
| `traffic` | 2 | 19 | none about road traffic signals (network traffic / unrelated) |
| `smart-cities` | 0 | 0 | — |
| `eTrafficCtrl` | 0 | 0 | — |
| `V2X` | 4 | 4 | eCAD #85, #87, #89 (issues, closed), #88, #92 (PRs, closed) — all eRadar360/UAV, all signed av_grogu (#85 body: "Claimed by av_grogu … — av_grogu") |
| `DSRC` | 3 | 3 | same set |
| `repo:…/eCAD-Hardware-Products urban_infrastructure is:issue` | 0 | | — |
| `repo:…/eos ch24 DSRC is:issue` | 0 | | — |
| `repo:…/EoSim TrafficSimulator is:issue` | 0 | | — |

av_mando: search `av_mando` returns 36 issues / 67 PRs org-wide (text match, so it includes other signers). Signatures I
read directly: eNet #23 (open PR, "Scope the eHub-Pro voice split (H6)") `— av_mando`; eos #287 (open PR, "docs: scope
the MAVLink wire-protocol surface for EoS (AD1)") `— av_mando`; eNet #22 (closed) `— av_mando`; eCAD #104 (closed,
eEdu-Kit spec) `*Signature: av_mando*`. **None touches traffic, smart cities, V2X or eTrafficCtrl.**

Branches (Verified via `gh api …/branches`, identical to local `git branch -r`):
- eCAD-Hardware-Products: `chore/audit-and-ci`, `data/esp32-devkitc-v4-mechanical`, `master`, `release` — nothing on this domain.
- eNet: `chore/community-governance`, `docs/agents-md-current-tree`, `docs/status-implemented-in-eos`, `loop/2026-11-08-enet-ble-audit`, `loop/2026-11-11-enet-pin-refresh`, `loop/2026-11-13-hub-voice-split`, `loop/2026-11-22-sh7-esp32c6`, `loop/2026-11-23-sh9-c6-radio`, `loop/2026-11-24-sh-voice-split`, `master`, `pr-assets-agents-md-current-tree` — all smart-home hub / docs; nothing on this domain.

Open in eCAD-Hardware-Products: PR #102 (srpatcha, devboard data); issues #107, #106, #105, #99, #98, #95, #94, #91, #90
(Aswin-V; #105/#106/#107/#98 read and signed av_grogu), #103, #55, #28, #27. None concerns urban_infrastructure.
Related open: #98 (smart_home BOM, same K4EBE304EB row pattern).

Conclusion: the domain is unclaimed. Not checked: issue/PR comment threads, draft PRs in forks, the other 20-odd repos' branch lists.

---

## PART B — outside facts

Confidence labels: "first-party page read" means the page loaded through WebFetch and the quotation was returned by the
fetch tool's extraction (a small model reads the page; I did not see raw page bytes). "search snippet only" and
"from memory, unverified" as named.

### B1. FCC 5.9 GHz — DSRC sunset

| Fact | Source | Page date | Quotation | Confidence |
|---|---|---|---|---|
| Second Report and Order, FCC 24-123, ET Docket 19-138 | https://docs.fcc.gov/public/attachments/FCC-24-123A1_Rcd.pdf | "Adopted: November 20, 2024" / "Released: November 21, 2024" | — | first-party page read |
| Sunset clock starts at Federal Register publication, runs two years | same, ¶60 | same | "This two year period will commence on the Federal Register publication date of the rules" | first-party page read |
| Roadside: DSRC licences cancel automatically | same, ¶82 | same | ITS licences reflecting DSRC "will cancel automatically on the date two years after publication of Final Rules in the Federal Register" | first-party page read |
| Roadside: no new DSRC licences; existing may run and be modified during transition | same, ¶60 | same | "new licenses issued after the effective date of the final rules will only authorize C-V2X operations"; "Existing licensees may use DSRC technology during the two-year transition period" | first-party page read |
| Stations must stop | same, Appendix A §90.350(a) | same | DSRCS stations "must cease operations in the 5895-5925 MHz band no later than" two years after publication (tool paraphrased the date placeholder) | first-party page read (partly paraphrased) |
| On-board units: no prescribed method, "flexibility"; the Part 95 DSRC OBU rules (§§95.3105–95.3189) are removed at the two-year mark | same, ¶63 and Appendix A | same | "will provide flexibility in ceasing DSRC OBU operations"; replace with C-V2X OBUs "or cease to use DSRC OBUs altogether" | first-party page read |
| Federal Register publication 13 Dec 2024 (89 FR 100838, doc 2024-28980); rule effective 11 Feb 2025; calendar date 14 Dec 2026 | https://regulations.justia.com/regulations/fedreg/2024/12/13/2024-28980.html (Justia **mirror** of the Federal Register, not federalregister.gov itself) | Friday, December 13, 2024 | "This final rule is effective February 11, 2025."; licences may be renewed "but only for a period not to exceed December 14, 2026"; "Effective December 14, 2026, further amend § 90.7 by removing the definitions of 'Communications zone,' …" | mirror page read (layout jumbled; tool warned of it) |
| Cut-off for certifying/marketing new DSRC equipment | — | — | not found in the text read | **Unknown** |

Reading for the org: "DSRC authority ends 2026-12-14" is supported. Precisely: on 2026-12-14 DSRC roadside licences
cancel and the DSRC definitions and Part 95 DSRC OBU rules are removed; RSUs have a hard stop, OBUs get "flexibility"
in how they stop but lose their rule basis on the same date. The final 5,228 characters of the FCC PDF were not read.

### B2. Standards — current versions

| Standard | Current | Source | Page date | Quotation | Confidence |
|---|---|---|---|---|---|
| NTCIP 1202 (actuated signal controller objects) | **v03A published; v04 in ballot** | https://www.ite.org/technical-resources/topics/standards/ntcip-1202-v04-actuated-signal-control-asc/ | none on page (footer "2026 Copyright") | "BALLOTING IN PROGRESS"; "The final draft versions of this NTCIP Standard's proposed Recommended Standards (pRS) are in balloting."; "When adopted, these standards will be jointly published by ITE, NEMA and AASHTO."; status row "Published NTCIP 1202 v04 Standard and MIB": "Not Started" | first-party page read. Whether v04 was adopted after the page was last edited: Unknown |
| NTCIP 1218 (RSU objects) | v01 | https://www.standards.its.dot.gov/Standard/546 | — | "Object Definitions for Roadside Units (RSUs)"; "Version 1"; "Current Published Version"; "Published in Sep 2020" | first-party page read |
| NEMA TS 2 | TS 2-2021, v03.08 | https://www.nema.org/Standards/view/Traffic-Controller-Assemblies-with-NTCIP-Requirements-Version-03-07 | "November 9, 2021" | "NEMA TS 2-2021"; "Version 03.08"; status "Active" | first-party page read (URL slug says 03-07, page says 03.08) |
| ATC 5201 (controller) | v06A published; v06B in progress | https://ite.org/technical-resources/standards/atc-controller | none | "ATC 5201 Advanced Transportation Controller Standard v06A" "Published" "01/12/18"; v06B "Maintenance Release in progress" "2022 -TBD" | first-party page read |
| ATC 5301 (ITS cabinet) | v02.02; v02.03 draft | https://ite.org/technical-resources/standards/its-cabinet | none | "ATC Cabinet (ATC 5301 V02)" "v02.02" "Complete" "10/23/18"; "ATC 5301 V02.03 Working Group Draft (WGD)" "Under Development" | first-party page read |
| SAE J2735 (SPaT/MAP) | J2735_202409 | https://saemobilus.sae.org/standards/j2735_202409-v2x-communications-message-set-dictionary | "9/16/2024" | "J2735_202409" "V2X Communications Message Set Dictionary"; older revisions listed under "Historical". The page's Citation field reads "Revised November 2022" — an unexplained inconsistency on SAE's page | first-party page read |
| RSU Standard (CTI 4001) | v01.01 | https://www.ite.org/technical-resources/standards/rsu-standardization/ | none | "CTI 4001 v01.01 - Roadside Unit (RSU) Standard Amendment" Published 9/16/2022; "CTI 4001 v01 – Roadside Unit (RSU) Standard" Published 11/11/2021 | first-party page read. Page mentions no v02 |

Note: an NTCIP 1202 claim in a datasheet should say which version. v03A is what a product can cite today.

### B3. 2026 movement on V2X deployment

| Fact | Source | Page date | Quotation | Confidence |
|---|---|---|---|---|
| USDOT national plan "Saving Lives with Connectivity" released | https://www.transportation.gov/briefing-room/usdot-releases-national-deployment-plan-vehicle-everything-v2x-technologies-reduce | "Friday, August 16, 2024" | (date only; the release page carries no numeric targets) | first-party page read |
| Plan's numeric milestones by 2026 / 2029 / 2034 | https://its.dot.gov/research_areas/emerging_tech/pdf/Accelerate_V2X_Deployment_summary_final.pdf | — | **NOT LOADED** — returns a 404 "We're currently redesigning and improving our site" page | not read. Any figure for these targets would be from memory; none is given here |
| V2X Accelerator grants | https://its.dot.gov/research-areas/V2X-Deployment/deployment/accelerator | none | "In Fall 2024, the USDOT awarded cooperative agreements collectively worth $60 million"; "V2X Accelerator (2024 – present)"; Phase 1 "Up to 18 months"; "Sustain operations for a minimum period of five years after the program is completed" | first-party page read. No 2026-dated item on the page |
| EU: Commission report on the ITS Directive, COM(2026) 165 final | https://data.consilium.europa.eu/doc/document/ST-8425-2026-INIT/en/pdf | 21 April 2026 | "A new initiative for C-ITS specifications is provided for in the ITS working programme 2024-2028"; Member States had to transpose the amended Directive "by 21 December 2025" | first-party page read |

Reading: no 2026 US milestone could be confirmed from a loaded first-party page. EU: there is still no C-ITS delegated
regulation in force; a new specifications initiative is on the 2024-2028 working programme.

### B4. EU Cyber Resilience Act

| Fact | Source | Page date | Quotation | Confidence |
|---|---|---|---|---|
| CRA dates | https://digital-strategy.ec.europa.eu/en/factpages/cyber-resilience-act-implementation | last updated 27 July 2026 | 11 June 2026: "Entry into application of the provisions on the notification of Conformity Assessment Bodies."; 11 September 2026: "Entry into application of reporting obligations"; 11 December 2027: "Full application of the Cyber Resilience Act" | first-party page read |

Applies to a signal controller sold in the EU as a "product with digital elements" (Inferred; whether a traffic
controller falls in an "important"/"critical" class was not checked — Unknown).

### B5. Not loaded

- https://www.espressif.com/en/products/socs/esp32-s3 — NOT LOADED (permission request timed out).
- https://www.nxp.com/part/MIMX8ML8DVNLZAB — NOT LOADED (permission request timed out).
- https://its.dot.gov/research_areas/emerging_tech/pdf/Accelerate_V2X_Deployment_summary_final.pdf — NOT LOADED (404).
- Autotalks TEKTON3, Samsung K4EBE304EB, Hi-Link HLK-PM01, Quectel EC25-AF manufacturer pages — not attempted / no first-party result; all part-capability statements in A3 rows 5-9 and 12 are **from memory, unverified**.
- federalregister.gov original of 89 FR 100838 — not loaded; a Justia mirror was read instead.
- FCC-24-123A1_Rcd.pdf — final ~5 k characters not read.

---

## PART C — synthesis

### C1. One hardware use case

**"Bench intersection with an independent conflict monitor."**

A four-approach, two-phase intersection (N-S and E-W vehicle signal groups plus one pedestrian group; 8 LEDs) on a
breadboard:

- **STM32F407 Discovery** (or RP2350) runs the controller: a fixed-time interval sequencer (green → yellow → all-red
  clearance → next phase) on eos GPIO + timer, feeding the eos watchdog (`hal_extended.c:178-195`, the one real
  watchdog in the tree).
- **iCE40 UP5K** is the conflict monitor — the role a cabinet's MMU plays. It reads the same lamp-drive lines with its
  own oscillator and checks, in gateware only: (a) no two conflicting groups green/yellow at once, from a compatibility
  table; (b) every group shows exactly one of red/yellow/green; (c) minimum yellow and minimum all-red times; (d) a
  heartbeat from the controller. On any violation it takes the output-enable away from the MCU, drives flashing red,
  and latches a fault code that survives an MCU reset.
- **Linux board** receives one signal-state record per second over UART (a SPaT-shaped structure: per signal group the
  current state and min/max time to change) and logs it. No radio, no network stack, no MQTT.
- **EoSim** `TrafficSimulator` emits the same record, so the same compatibility table judges the simulator and the bench.

Hint evaluated: the MMU → iCE40 mapping holds, with two conditions. (1) The monitor must share no code, clock or reset
with the controller, otherwise it proves nothing — so it is gateware, not a soft-core running eos. (2) The EoS EPU
board (`boards/eos/eos-epu-up5k/README.md:3-8`) is "All rights reserved: not open source"; a use case that needs
outsiders to build it should say "any iCE40UP5K board" and treat the EPU board as one option. The SPaT hint also holds
as an API-layer contract, with one limit: it should be called "SPaT-shaped", not J2735-conformant, until a UPER encoder
and the J2735_202409 ASN.1 are actually used (neither exists in the org — A4).

**Seam removed: stage 4, waiting for hardware.** eTrafficCtrl has no schematic or PCB (three `.gitkeep` files), and its
BOM cannot drive a lamp. The bench gives a developer something that switches signal heads and fails safe on parts the
self-check set already has. Secondary effect at stage 5 (debugging): injected faults — stuck green, skipped yellow,
hung controller — have a defined, observable outcome.

Not claimed: any conformance to NEMA TS 2, ATC 5201/5301 or NTCIP 1202. The bench demonstrates the pattern only.

### C2. Growth proposals

**Proposal 1**
- Name: Signal-state contract v0 (signal groups, intervals, compatibility table, SPaT-shaped record)
- Kind: architecture
- Seam removed + journey stage: controller, monitor, simulator and any later NTCIP/J2735 work each need the same definition of "phase state" and today none exists in any repo — stage 6 (integrating)
- Layer: API — it is a data contract (C header + JSON schema) that every producer and consumer links against; an MCP tool can read it later but the contract itself is API
- Home repo: eos (`products/` has 48 product headers and none for traffic; a `products/traffic.h` plus schema fits the existing pattern)
- Dependencies: none at runtime (UART transport); no MQTT, no IP stack. Naming should follow J2735_202409 SPaT field names (MovementPhaseState, minEndTime/maxEndTime) — the ASN.1 was not read by me
- Size: S
- Evidence: A4 table (0 files for ntcip/snmp/j2735 in eos); `eos/products/` listing; `eosim/eosim/engine/native/simulators/traffic.py:41-50` (ad-hoc state dict)
- Seam score: 4 — everything else in the domain blocks on it. Ready score: 4 — needs no hardware and no absent subsystem; main risk is naming drift from J2735.

**Proposal 2**
- Name: iCE40 conflict monitor gateware + bench intersection
- Kind: hardware
- Seam removed + journey stage: no eTrafficCtrl hardware exists to build against — stage 4 (waiting for hardware)
- Layer: neither — the monitor must be independent of the software it supervises; only its latched fault code is exposed (read through the API of Proposal 1)
- Home repo: ecad-hardware-products (`eSmartCity_CAD_Design/urban_infrastructure/hardware/`, currently `.gitkeep` only) for wiring and gateware; controller firmware example in eos `examples/`
- Dependencies: Proposal 1 (compatibility table format); eos STM32F4 GPIO/timer/IWDG on a real board (source present, NOT RUN by me); an iCE40UP5K board (EPU board licence restricts reuse — see C1); open FPGA toolchain
- Size: M
- Evidence: `urban_infrastructure/hardware/{pcb,cad,antenna}/.gitkeep`; `eos/hal/src/hal_extended.c:178-195`; `eos/hal/src/hal_stm32f4/`; `boards/eos/eos-epu-up5k/README.md:1-8`; traffic.py:66-67 (`green_all`, the fault such a monitor exists to catch)
- Seam score: 4 — turns a paper product into something that fails safe on a desk. Ready score: 3 — parts are in the self-check set, but eos GPIO/timer on F407 has no on-hardware evidence (STATUS.md: "Nothing has been observed to boot", dated Aug 2026) and the gateware is new.

**Proposal 3**
- Name: EoSim TrafficSimulator — real interval sequence, conflict checker, fault injection
- Kind: feature
- Seam removed + journey stage: the simulator cannot show the faults a developer must debug (its `fault_mode` never changes the phase; its pre-emption shows all-green) — stage 5 (debugging)
- Layer: both — API for the state record (Proposal 1), MCP because EoSim already ships an MCP server (`eosim/eosim/mcp/server.py`, `tools.py`) through which an agent can load a scenario and read the state
- Home repo: eosim
- Dependencies: Proposal 1 for the record shape (can start without it by fixing the defects in C3 first); existing unit tests `tests/unit/test_new_simulators.py:35`, `test_all_products.py:154`
- Size: S
- Evidence: `eosim/eosim/engine/native/simulators/traffic.py:58-92`; Verified run output in C3-D4/D5
- Seam score: 3 — useful, but simulation-only. Ready score: 5 — pure Python, defects reproduced, tests exist to extend.

### C3. Defects that deserve an issue (only what I read)

**D1 — eTrafficCtrl BOM still lists the V2X part as "DSRC + C-V2X"; US DSRC roadside authority ends 2026-12-14**
- Where: `ecad-hardware-products/eSmartCity_CAD_Design/urban_infrastructure/bom.csv:6`
- What: `U5,1,TEKTON3,QFN,Autotalks,TEKTON3,V2X DSRC + C-V2X,120.00,120.00,Digi-Key`. PR #88/#92 changed the same part's description in `eAerospace_CAD_Design/uav_drone_systems/bom.csv:10` and `eRadar360_CAD_Design/hardware/bom.csv:5`; this file was not in scope of #85/#87/#89.
- Why it matters: a signal controller is roadside equipment; FCC 24-123 ¶82: DSRC licences "will cancel automatically" two years after publication (2026-12-14). It is the one product in the catalog where the RSU rule applies directly.
- Proposed approach: re-describe as the C-V2X transceiver it would be used as, matching the wording #92 used; add "V2X" → "C-V2X (PC5)" in datasheet line 18. One-line changes. Also note in the issue the package/price disagreement with eRadar360 (QFN $120.00 vs BGA-196 $18.50) for the maintainer to settle — do not pick a value.

**D2 — eTrafficCtrl datasheet claims sensors, UPS and signal outputs that its BOM does not contain**
- Where: `…/urban_infrastructure/product_datasheet.md:19-20`; `…/simulation/power_budget_sim.py:11-13`; `…/bom.csv:2-12`
- What: "Radar vehicle detection, camera AI", "230VAC mains + UPS backup"; script rows "Radar sensor": 2.0, "Camera (4K AI)": 3.5, "LED signal heads x12": 12 * 8.0. BOM has no radar, camera, battery/UPS, lamp switch or field terminal.
- Why it matters: the product is called a traffic light controller and has no part that can switch a light; the reference design the www catalog points at cannot be costed or built from its own files.
- Proposed approach: either add the rows or mark each datasheet line "external / not in this BOM". Decide with the maintainer; do not invent part numbers.

**D3 — eTrafficCtrl power: one HLK-PM01 against a 14.07 W electronics budget**
- Where: `…/bom.csv:10` (`U9,1,HLK-PM01,Module,Hi-Link,HLK-PM01,AC-DC 5V power module,1.80`); script output "TOTAL (electronics) 14.07 W" (Verified by running `power_budget_sim.py`)
- What: the only supply in the BOM is a single small AC-DC module. Its rating is not stated in the repo; from memory it is 3 W (unverified — confirm on the Hi-Link data sheet before filing).
- Why it matters: if the rating is 3 W, the board cannot power its own SoC (4.5 W in the script).
- Proposed approach: state the supply rating in the BOM row and size the part to the script total with margin.

**D4 — EoSim TrafficSimulator: `fault_mode` and `pedestrian_crossing` never change the reported phase**
- Where: `eosim/eosim/engine/native/simulators/traffic.py:63-73, 86-91`
- What: `_apply_scenario()` (called at line 63) sets `self.state["phase"] = "flash_yellow"` (line 91) / `"ped_walk"` (line 87); lines 66-73 then unconditionally overwrite `phase`. Verified run, 70 ticks, scenario `fault_mode`: `[['green_ns', 29], ['yellow_ns', 3], ['green_ew', 27], ['green_ns', 11]]` — identical to `normal_cycle`. No `flash_yellow`, no `ped_walk` ever appears.
- Why it matters: two of five advertised scenarios are no-ops; the fault scenario is the one a safety test would rely on. No test asserts the phase (grep for `flash_yellow`/`ped_walk`/`fault_mode` in tests: none).
- Proposed approach: compute the base phase first, then apply scenario overrides; add a test per scenario asserting the phase sequence.

**D5 — EoSim TrafficSimulator: emergency pre-emption reports all approaches green; E-W has no yellow**
- Where: `eosim/eosim/engine/native/simulators/traffic.py:66-67` and `:68-73`
- What: `if self.state["emergency_override"]: self.state["phase"] = "green_all"`. Verified run, `emergency_vehicle`: `['green_all', 20]` first. Separately, the cycle is green_ns → yellow_ns (3 ticks) → green_ew → green_ns: there is no `yellow_ew` and no all-red interval, in every scenario.
- Why it matters: conflicting greens are the hazard a signal controller's monitor exists to prevent; a simulator that presents it as the correct pre-emption response teaches the opposite. Domain profile claims SIL-1/2 (`core/domains.py:370`).
- Proposed approach: pre-emption gives green to one approach and red to the conflicting one after a clearance; add `yellow_ew` and all-red. (Could be one issue with D4 or two; they are separate faults.)

**D6 — eos book chapter 24 still presents DSRC as an eRadar360 V2X mode**
- Where: `eos/docs/book/part5-hardware/ch24-eradar360.md:31` and `:92-93`
- What: `| **V2X** | DSRC (5.9 GHz) + C-V2X (PC5), law enforcement BSM |`; "broadcasts law enforcement activity on DSRC/C-V2X channels."
- Why it matters: eCAD #85/#87/#89 fixed this wording in the hardware repo; the eos book copy was outside their scope (search `repo:embeddedos-org/eos ch24 DSRC is:issue` → 0). Same 2026-12-14 date.
- Proposed approach: align with the wording merged in eCAD #88/#92. Outside this domain's product, found while grepping eos for V2X.

**D7 — eTrafficCtrl standards lines disagree across www, datasheet, README and regulatory path, and name no controller or cabinet standard**
- Where: `www.embeddedos.org/client/src/data/industries.ts:494`; `…/urban_infrastructure/product_datasheet.md:8`; `eSmartCity_CAD_Design/README.md:9`; `eSmartCity_CAD_Design/docs/regulatory_path.md:6`
- What: four different standard sets (quoted in A3 row 13). NTCIP 1202 is cited with no version (v03A is the published one; v04 is in ballot — B2). No NEMA TS 2, ATC 5201/5301 or EU equivalent anywhere (Verified by grep). The files mix US (NTCIP) and European (230 VAC) assumptions without naming a market.
- Why it matters: NTCIP 1202 is a management-object dictionary; it does not define the controller, the cabinet or the safety monitor. A reader cannot tell what the product is meant to comply with.
- Proposed approach: one line per file naming market, controller/cabinet standard and NTCIP 1202 version; this crosses two repos (www and eCAD), so two linked issues.

Candidates not written up as issues because they rest on part facts I could not load today (A3 rows 6-9): "Wi-Fi 6"
on an ESP32-S3; -40 °C with a "D"-grade i.MX 8M Plus; the K4EBE304EB row described as 8 GB LPDDR4X; four PHYs on a
two-MAC SoC. Each needs the manufacturer page read before filing.

### C4. Hard dates

| Date | What | Source | Confidence |
|---|---|---|---|
| 2024-11-20 / 2024-11-21 | FCC 24-123 adopted / released | docs.fcc.gov FCC-24-123A1_Rcd.pdf | first-party page read |
| 2024-12-13 | Published in Federal Register (89 FR 100838) — starts the two-year clock | Justia mirror of FR doc 2024-28980 | mirror page read |
| 2025-02-11 | C-V2X rules effective; new licences C-V2X only | same mirror ("This final rule is effective February 11, 2025.") | mirror page read |
| **2026-12-14** | DSRC RSU licences cancel automatically; DSRC definitions and Part 95 DSRC OBU rules removed | FCC ¶82 + mirror ("not to exceed December 14, 2026"; "Effective December 14, 2026, further amend § 90.7 …") | first-party (mechanism) + mirror (calendar date) |
| 2020-09 | NTCIP 1218 v01 published | standards.its.dot.gov/Standard/546 | first-party page read |
| 2021-11-09 | NEMA TS 2-2021 v03.08 | nema.org | first-party page read |
| 2018-01-12 | ATC 5201 v06A published (v06B "2022 -TBD") | ite.org | first-party page read |
| 2018-10-23 | ATC 5301 v02.02 complete | ite.org | first-party page read |
| 2021-11-11 / 2022-09-16 | CTI 4001 v01 / v01.01 published | ite.org | first-party page read |
| 2024-09-16 | SAE J2735_202409 | saemobilus.sae.org | first-party page read |
| no date | NTCIP 1202 v04 — in ballot, not published | ite.org | first-party page read; current state Unknown |
| 2024-08-16 | USDOT national V2X deployment plan released | transportation.gov | first-party page read |
| 2025-12-21 | EU Member States' transposition deadline for amended ITS Directive | COM(2026) 165 final, 2026-04-21 | first-party page read |
| 2026-06-11 | CRA: notification of conformity assessment bodies applies | digital-strategy.ec.europa.eu (updated 2026-07-27) | first-party page read |
| 2026-09-11 | CRA: reporting obligations apply (already in force today) | same | first-party page read |
| 2027-12-11 | CRA: full application | same | first-party page read |

---

## Report (project format)

- **Status:** done, with named gaps (below).
- **Current mode:** research (read-only).
- **Completed work:** Parts A, B, C as above.
- **Files changed:** this file only. No repository file modified; nothing written to GitHub.
- **Verification:**
  - `power_budget_sim.py` output read — PASS (ran; 14.07 W / 110.07 W / 964 kWh)
  - BOM total arithmetic 237.30 — PASS (summed)
  - TrafficSimulator scenario sequences — PASS as reproduction of D4/D5 (ran under `PYTHONDONTWRITEBYTECODE=1`)
  - Absence greps in eos/enet/eosim/eboot/eCAD — PASS (ran; counts in A4)
  - GitHub searches and branch lists — PASS (ran; results in A5)
  - eos / eosim / eboot test suites — NOT RUN (not needed for a read)
  - eos STM32F4 HAL on hardware — NOT RUN
  - Part capability claims vs manufacturer pages — NOT RUN (pages not loaded)
- **Remaining work:** load manufacturer pages for A3 rows 5-9; load the USDOT plan PDF; read federalregister.gov original; confirm NTCIP 1202 v04 ballot outcome.
- **Known risks:** web quotations came through a fetch tool that summarises pages — short quotations should be re-checked against the page before they are pasted into an issue. STATUS.md in eos is dated 29 Aug 2026 and may understate the current tree.
- **Assumptions:** that `urban_infrastructure` is the only home of eTrafficCtrl (Verified by grep in eCAD; other repos grepped for "traffic" only).
- **Recommended next step:** file D1 (smallest, date-bound: 2026-12-14 is 20 days out), then D4/D5; take Proposal 1 to a lead for a decision before any hardware work.
