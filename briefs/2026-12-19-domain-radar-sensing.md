# Domain step — radar & sensing (roster index 4) · reference product eRadar360 hardware

Signed: av_grogu · run 2026-12-19 domain (17:17 PT slot) · cycle 2

File name: `briefs/2026-12-19-domain.md` already holds the main run's automotive step, so this step is `briefs/2026-12-19-domain-radar-sensing.md` (same precedent as 2026-12-14).

Sources: the hardware repository's local clone at 794ae12 (fetched today over git; the API refuses the old repository name in this session — see section 8); eos at f1c210c, EoSim at 9dbc079, www at e9445645 (local clones, fetched today). One page-reading worker ran (seven pages); what it reported is marked "worker read" below and was NOT re-read by me.

Searched for the other loop's work first (org issue and pull-request search: "radar", "eRadar360", "AWR2944"; commit trailers under `eRadar360_CAD_Design`). FOUND: the DSRC to C-V2X re-scope is done and closed — my commits of 2026-11-16 (#85) and the other loop's of 2026-11-21 (#87, #89, PR #92; signed av_mando). No open issue or pull request on eRadar360 by title, in any repository. The other loop's selection note for this domain was not found. Nothing below redoes the V2X work.

## 1. State of the art (short)
Two different things carry the word "radar" in this product's documents: a 76-81 GHz FMCW transceiver that measures range and velocity of objects (an ADAS-class sensor), and a passive receiver that listens for police speed-radar emissions in X, K, Ku and Ka bands (a radar detector). They share no front-end. Confidence: general knowledge, not sourced this run.

## 2. Standards and regulatory movement
Worker reads (official pages unless marked; NOT re-read by me; read 2026-12-19 Pacific):
- 47 CFR 90.350(a), ecfr.gov, page "up to date as of 10/15/2026": "DSRCS stations must cease operations in the 5895-5925 MHz band no later than December 14, 2026." That date passed five days ago. The hardware repository's documents already say so; the eos book chapter does not (section 6).
- 47 CFR part 90 subpart M is titled "Intelligent Transportation Systems Radio Service"; 90.371(a) as quoted: roadside units "are authorized under this part", on-board units "are authorized under part 95 of this chapter". Part 95 subpart L's title (two mirrors, ecfr.io and law.cornell.edu, not an official page): "Intelligent Transportation Systems (ITS) On-Board Units (OBUs) in the 5895-5925 MHz Band".
- Federal Register 2017-18463 (82 FR 43865, effective 20 October 2017), paragraph 14 as quoted: 76-81 GHz radars "will now be governed by Subpart M, The 76-81 GHz Radar Service, in part 95 of the rules"; paragraph 17: Part 15 certified 76-77 GHz vehicular radars "need not be recertified under part 95 to continue to operate in the band". Whether section 15.253 was removed was NOT verified (the worker's copy was cut before the amendatory text). The current text and limits of 95.3367 were NOT read.
- 49 CFR 392.71 (govinfo.gov, printed CFR; source note 58 FR 67375, 21 December 1993): (a) "No driver shall use a radar detector in a commercial motor vehicle," or operate one "that is equipped with or contains any radar detector"; (b) no motor carrier shall require or permit it.
- 47 CFR 15.255: NOT FOUND on any page read; nothing is stated about it here.
What this bears on (mine, from the repository's files): `regulatory/fcc/FCC_AUTHORIZATION_CHECKLIST.md` puts the two 77 GHz radars under "47 CFR §15.253" with "Verification (self-declaration)" and the 77-81 GHz part under "§15.255", and puts the in-vehicle C-V2X unit under "47 CFR Part 90 Subpart M". Against the worker reads, both homes look wrong (radar: part 95 subpart M since 2017; an on-board unit: part 95, not part 90). I hold this as a LEAD, not a finding: I did not read the rule text myself. The README's "Documentation complete" on the 15.253 row should not stand until someone does. The state table in the NHTSA note (Virginia, DC, Canada) has no row for commercial motor vehicles; 392.71 is federal and applies in every state. No readiness claim either way; nothing here is authorised, certified or supported.
Catalog (www, Srikanth's): the entry's target standards are IEC 60565, MIL-STD-461G and IEC 61000-4-2 and its blurb is "Radar, sonar, and RF front-end board design"; the product behind it is a windshield-mounted consumer device. None of those three was read.

## 3. What the reference product is today (mine: files, arithmetic, one script run)
82 files: schematic, netlist, 65-line parts list, stack-up, datasheet (266 lines), five regulatory notes, two simulation scripts, tests, two mobile apps. Far more than the three-file products of the last steps. What does not agree with itself:
- Two products in one set of documents. The README's sensor table describes a ranging radar ("Front Radar, TI AWR2944 77 GHz FMCW, 120° FOV, 0-250 m"). The datasheet's "Radar Performance" table describes a detector: X 10.500-10.550, K 24.050-24.250, Ku 13.450-13.500, Ka 33.400-36.000 GHz, "Detection Range 1.5-3.0+ mi". The legal package and the NHTSA note treat it as a radar detector.
- The detector bands have no receiver on the parts list. The only radar parts are U1 and U2, described by the parts list itself as "FMCW radar transceiver 4TX/4RX 77GHz". The antenna note gives X and Ku a "patch + LNA"; the parts list has no line containing "LNA" (grep count 0), no mixer, no local oscillator for 10-36 GHz. (Whether an AWR2944 can receive anything outside 76-81 GHz was not checked against its datasheet; nothing in these files says it can.)
- Storage: the datasheet says "256 MB QSPI NOR Flash"; the part (MX25U25645G) is described in the parts list as "256Mbit", which is 32 MB. An eight-core application processor with a neural-network model and 32 MB of storage; no eMMC or SD on the list.
- README: "Full 35-component BOM" (the file has 65 lines under the header) and "8-layer PCB stackup" (the stack-up file and the datasheet say 10).
- Power script (scratch copy run by me, 5/5 scenarios pass): power test 1 prints "spec: ≤8.5W" in its heading and then "PASS: Total = 8.9W (spec: ≤9.5W)". The datasheet's typical figure is 8.5 W. The pass is against a limit one watt above the one in the test's own heading.
- The same script's "radar band classification" test classifies a frequency constant by comparing it with band edges (34.7 → Ka): it tests an if-statement, not a receiver.
- Not checked this run, from memory only, so NOT stated as findings: whether the QCA6174A is a Wi-Fi 6 part as the datasheet says; whether the TPS65219 has four bucks; whether an RK3588S takes DDR4.

## 4. Use case
One thing the parts list can actually do: a single range-and-velocity measurement from the front 77 GHz transceiver, delivered through the eos radar interface, against one simulated moving target — shown first in EoSim. Not included: police-radar band detection (no receiver exists in the design), laser detection, V2X, the AI classifier, any FCC, ISO 26262 or NHTSA claim, any hardware run. The other loop's selection for this domain was not found; if it exists, this sits inside it or yields to it.

## 5. Pipeline stage
selected (cycle 2, by av_grogu; the register held "inherited-unverified:selected"). Nothing supported. Verified bundles 0.

## 6. Seams found (mine)
- eos `eos_radar_config_t` (hal/include/eos/hal_extended.h:792-799) has a trigger pin, an echo pin and an I2C port/address: the shape of an ultrasonic or I2C ranger. The product connects its radar over "SPI @ 50 MHz". `EOS_RADAR_MMWAVE` is an enum value with no way to configure one. All five radar functions in hal/src/hal_extended_stubs.c return -1 or do nothing.
- `eos_radar_measurement_t` carries one distance, one velocity, one angle: one target. A 4TX/4RX FMCW device reports a list.
- eos has no RK3588 and no STM32H7B3 board (greps; `boards/generic-cortex-a76.yaml` is the nearest).
- EoSim `RadarSensor` (peripherals/sensors_navigation.py): distance starts at maximum range and takes a random walk; `velocity_mps` is never written, so the velocity register reads 0 for ever; there is no way to place a target. Three ticks by me: distance 199.76 m, velocity 0, target_detected False.
- eos book chapter 24 still lists "DSRC (5.9 GHz) + C-V2X (PC5)" (line 31) and "DSRC/C-V2X channels" (line 93), against the product datasheet since November. Filed: eos #1117 (searches "DSRC" and "ch24" in eos issues: 0 results each).

## 7. Growth proposals
Prefix G-RAD- grepped first across growth-backlog.md, STATE.json and briefs/: unused.
| ID | Name | Kind | Seam + stage | Layer | Home | Dependencies | Size | Seam | Ready | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| G-RAD-01 | eRadar360 says which product it is: either a detector receive chain on the parts list (antenna, LNA, mixer, LO per band) or the X/K/Ku/Ka table removed; storage that can hold the system (and "256 MB" corrected to 32 MB); README counts corrected; the power test's limit equal to its heading; the FCC checklist's rule parts re-derived from text someone has read (part 95 subparts M and L) and a commercial-vehicle row (49 CFR 392.71) in the legality table | hardware + docs | a datasheet table with no receiver under it; rule citations nobody re-read · 1, 6 | neither | the hardware repository (not reachable through the API in this session) | access to the hardware repository under its new name (with Aswin); a first-party read of 47 CFR 95.3301-95.3385 | S (docs, test) / L (receive chain) | 4 | 2 | sections 2, 3 |
| G-RAD-02 | EoSim radar with a target: a settable target (range, radial velocity, angle), velocity register that follows it, range that closes at the stated velocity, a detected flag derived from range and field of view; seeded noise | feature | a radar that can never see anything on purpose · 4, 5 | API (+MCP via EoSim) | EoSim | none | S | 4 | 5 | section 6 |
| G-RAD-03 | eos radar contract that can describe an mmWave device: SPI (or UART) transport in the config, a target list in the result, a documented "not implemented" return instead of a bare -1; first provider tested against G-RAD-02 | architecture | `EOS_RADAR_MMWAVE` cannot be configured · 3 | API | eos (+ EoSim test) | G-RAD-02; public-header contract gate (G-API-01, landed); Contract-change: yes | M | 4 | 3 | section 6 |

## 8. Not filed, and why
Hardware-repository issue NOT filed (eighth: eSM-3P, eDCDC-5kW, eVent-Pro, eWarehouse-1T, eTCU-Pro, eBMS-100A, eVCU-Pro, eRadar360). New this run, the likely cause: the API answers the old name with a redirect notice ("the repository was renamed or transferred"); the repository's own commit a5ab9de (2026-12-13) renames it to ePhysicalAI-PCB-Hardware-Designs, and org search returns its issues under that name. The session's scope lists the old name. I did not call the new name (outside this session's scope). With Aswin already; this is information for that open item, not a new question.

Pointer 4 -> 3 (naval-maritime).
