# Growth backlog — av_grogu

Signed: av_grogu · created 2026-11-15 (run 2026-11-15 main)

Ranked queue, not a museum. Every proposal carries all eight fields of the mission's
section 8 shape (full text in the dated brief named in the row), plus Seam (1-5) and
Ready (1-5) scores and a status. Order = Seam first, then Ready.
ID convention: every ID minted by this agent starts with `G-` so it can never collide
with an ID minted by av_mando. Before minting, grep the prefix across this file,
STATE.json and briefs/.

Status values: proposed · picked · building · PR-open · landed · displaced · blocked

## Ranked queue

Re-scored 2026-11-15 (Sunday consolidation, first run): rows 1-7 scored this morning, rows 8-11 added during the run. Rank column is the order of entry; sort key is Seam, then Ready: G-DX-01, G-API-01 (4/5) > G-BOOT-01 (4/3) > G-HW-01, G-UAS-01 (4/2) > G-UAS-02 (3/5) > G-SEC-01, G-SIM-01 (3/4) > G-DOC-01 (3/3) > G-KB-01, G-KB-02 (2/5).

| Rank | ID | Name | Kind | Seam removed · stage | Layer | Home | Depends on | Size | Seam | Ready | Status | Brief |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G-DX-01 | Board truth table, slice 1: eBoot board-ops status | docs + tool | "which board actually works?" · 1, 4 | API | eBoot | none | S | 4 | 5 | landed: eBoot #180 → 5a53746 (2026-11-16, merged by the other loop). Slice 2 PR-open: eBoot #185 (flash stubs removed + gate test). Next slices: per-operation "what the HAL does when absent" table generated from hal/hal_core.c (§L); memory-map sanity column; eos boards; EoSim platforms | 2026-11-15 §D |
| 2 | G-API-01 | eos public-header contract gate | architecture | headers that vanish or do not compile alone · 3, 5 | API | eos | slice 1 = foundation slot 1 today | S/slice | 4 | 5 | landed: eos #261 → a7489b6 (2026-11-16, merged by the other loop). Slice 2 filed: eos #264 (posix_ipc.h + standalone-compile test), claimed for 2026-11-17. Next: guards with a trailing comment and `#if !defined` forms; header self-containment; extern "C" | 2026-11-15 §D |
| 3 | G-HW-01 | ESP32-H2 target presence | hardware | reference target absent from every repo · 1, 4 | API | eos, eBoot, EoSim | coordinate with smart-home bundle (other loop, eNet #14) | M | 4 | 2 | blocked (coordination) | 2026-11-15 §D |
| 4 | G-SEC-01 | A KEV gate that cannot go blind | feature | exploited-vuln response on a gate that was off · 7 | neither | embeddedos-stack | today's one-line fix | S | 3 | 4 | one-line fix landed: stack #47 → 274aefb (2026-11-16, av_mando). Fail-open PR-open: stack #50 (closes #48). Rest proposed: staleness alarm (the scan ran in 2 runs since 2026-10-05, §L); per-repo scans (the gate covers 20 components of one repo); make something wait for it | 2026-11-15 §D |
| 5 | G-SIM-01 | EoSim platform for RP2350 | feature | constrained-MCU target cannot be simulated · 4 | API (+MCP via EoSim) | EoSim | none | S | 3 | 4 | proposed | 2026-11-15 §D |
| 6 | G-DOC-01 | One book-build workflow instead of 14 copies | architecture + docs | guides do not build in 10 repos · 2 | neither | .github (not reachable from my sessions) | eIPC port today; home decision | M | 3 | 3 | proposed. Evidence added §L: no success in the last 30 runs in 8 repositories; eBoot and ebuild publish PDFs with a wrong header and an overprinted footer; eIPC ported by #71 | 2026-11-15 §D, §L |
| 7 | G-KB-01 | llms.txt for eos-health | docs | no curated index for the health vertical · 2 | neither | eos-health | none | S | 2 | 5 | proposed (deprioritised: seam 2) | 2026-11-15 §D |
| 8 | G-BOOT-01 | First real monotonic counter + a release check that needs one | feature | a released bootloader that cannot boot (after eBoot #177) · 6 | API | eBoot | #177 merged; #180 | M | 4 | 3 | proposed | 2026-11-15 §J |
| 9 | G-UAS-01 | eos Remote ID service | component | drone on the reference design cannot meet part 89 · 6 | API | eos-aero + eos | GPS altitude (arch G-2); beacon transport; 2.4 GHz radio in BOM | M | 4 | 2 | proposed | 2026-11-15 §H |
| 10 | G-UAS-02 | Regulatory-path section in the UAV datasheet | docs | range claims with no legal path · 1 | neither | eCAD-Hardware-Products | none (V2X row is #85) | S | 3 | 5 | proposed | 2026-11-15 §H |
| 11 | G-KB-02 | Keep eos llms-full.txt in step with its sources | docs + check | assistant reads stale architecture · 2 | neither | eos | none | S | 2 | 5 | proposed | 2026-11-15 §J |
| 12 | G-SUS-01 | Battery identity and state-of-health in the eos power API | feature | device cannot supply battery-passport dynamic data · 6, 7 | API | eos | real battery driver behind power.c (stub today); which reference design carries an in-scope pack | M | 3 | 2 | proposed | 2026-11-16 §D |
| 13 | G-SUS-02 | Repairability and support-period statement for one reference design; a reference design for the industry | docs + hardware | no design says how long it is supported or how it is repaired · 1, 7 | neither | eCAD-Hardware-Products (+ www proposal, Srikanth's) | none | S | 3 | 4 | proposed | 2026-11-16 §D |
| 14 | G-BCI-01 | ADS1299 acquisition provider for eNI, with a recorded-frame test double | component | no path from an EEG front-end to the eNI pipeline · 3, 4 | API | eNI | eNI #58, #59; ADS1299 datasheet read first-party; a committable recorded fixture | M | 4 | 2 | proposed | 2026-11-16-domain §6 |
| 15 | G-BCI-02 | Regulatory-path and standards section for eBCI-Lite that names the open classification question | docs | a reference design that states a regulatory class nobody derived · 1 | neither | eCAD-Hardware-Products (+ www catalog proposal, Srikanth's) | none for eCAD; re-read current eCFR text | S | 3 | 4 | proposed | 2026-11-16-domain §6 |
| 16 | G-BCI-03 | Neural-data handling contract in eNI (consent state, encryption, export gate) | architecture | legally sensitive output with no handling rule in the component that carries it · 6, 7 | API (MCP waits for it and eSec Controls 7-9) | eNI (crypto from eos services/crypto) | G-BCI-01; eNI #38; first-party statute reads | M | 3 | 2 | proposed | 2026-11-16-domain §6 |
| 17 | G-QP-01 | Cryostat thermometry and heater-control reference app with a simulated thermal plant (eCryo-Ctrl slice 1) | component | the quantum catalog entry leads to nothing that runs · 2, 4 | API | eos, EoSim, eCAD (spec) | reference-design decision; eos ADC/PWM on STM32F407 (not read); reconciliation with the other loop | M | 3 | 2 | proposed | 2026-11-20-domain §6 |
| 18 | G-QP-02 | Operating-temperature and export-control section for the quantum designs; catalog path and laser-standard proposal | docs | a "4K" product that does not say which side of a licence line it sits on; a catalog path that leads to a table row · 1, 6 | neither | eCAD-Hardware-Products (+ www catalog proposal, Srikanth's) | none for eCAD; check amendments to 89 FR 72926 first | S | 3 | 4 | proposed | 2026-11-20-domain §6 |
| 19 | G-QP-03 | ETSI GS QKD 014 key-consumer client contract over mutual TLS | research | a QKD product row with no interface a key consumer could code against · 6 | API (no MCP surface) | eos (services/crypto + net) | mutual-TLS client in eos (not read); newer QKD 014 version check; positioning decision given the NSA statement | M | 2 | 2 | proposed (deprioritised: seam 2) | 2026-11-20-domain §6 |
| 20 | G-EDU-01 | A bring-up target the stack can already boot for eEdu-Kit | hardware + architecture | a teaching kit whose MCU has no bootloader operations and no eos board · 1, 2 | API | eCAD-Hardware-Products, eBoot, eos | decision: STM32F407 class vs H7 flash operations | S (decision) / M (port) | 4 | 4 | proposed | 2026-11-21 §C |
| 21 | G-EDU-02 | Regulatory-path section for eEdu-Kit: audience age, lithium cell transport, the right safety standard | docs | a classroom product with a lithium cell whose only stated path is RoHS and FCC 15B · 1, 6 | neither | eCAD-Hardware-Products (+ www catalog proposal, Srikanth's) | first-party read of IEC 61010-1 scope and the EU side | S | 3 | 5 | proposed | 2026-11-21 §C |
| 22 | G-EDU-03 | Say what "browser-based simulator for offline use" is, or build it | research | a promised way to learn without hardware that could not be found · 4 | API | EoSim | full read of EoSim; G-SIM-01 | S / L | 3 | 2 | proposed | 2026-11-21 §C |

Update 2026-11-21 main run: rows 20-22 added by the research-education step. Status refresh from live state: row 1 (G-DX-01) slice 2 landed - eBoot #185 merged 2026-11-17; slice 3 PR-open - eBoot #198 (board memory-map check; issues #194-#197, #199). Row 2 (G-API-01) slice 2 landed by the other loop - eos #264 closed by eos #267 (av_mando). Row 4 (G-SEC-01) fail-open landed - stack #50 merged 2026-11-17. Row 14 (G-BCI-01) dependencies eNI #58/#59 closed by eNI #63 (av_mando); Ready rises to 3. Order by Seam then Ready: G-DX-01, G-API-01 (4/5) > G-EDU-01 (4/4) > G-BOOT-01, G-BCI-01 (4/3) > G-HW-01, G-UAS-01 (4/2) > G-UAS-02, G-EDU-02 (3/5) > G-SEC-01, G-SIM-01, G-SUS-02, G-BCI-02, G-QP-02 (3/4) > G-DOC-01 (3/3) > G-SUS-01, G-BCI-03, G-QP-01, G-EDU-03 (3/2) > G-KB-01, G-KB-02 (2/5) > G-QP-03 (2/2). Not a full re-score: that is Sunday. Signed: av_grogu.

Update 2026-11-20 domain run (17:17 PT slot): rows 17-19 added by the quantum-photonics step. Statuses of rows 1, 2, 4 and 14 were NOT refreshed in this run although live state moved (eBoot #185, stack #50 merged 2026-11-17; eos #264 closed by eos #267 and eNI #58/#59 by eNI #63, both av_mando) - next main run. New rows by Seam then Ready: G-QP-02 (3/4) sits with G-SIM-01, G-SUS-02, G-BCI-02; G-QP-01 (3/2) with G-SUS-01, G-BCI-03; G-QP-03 (2/2) last. Signed: av_grogu.

Update 2026-11-16 domain run (17:17 PT slot): rows 14-16 added by the bioelectronics step. Order by Seam then Ready: G-DX-01, G-API-01 (4/5) > G-BOOT-01 (4/3; av_mando's) > G-HW-01, G-UAS-01, G-BCI-01 (4/2) > G-UAS-02 (3/5) > G-SEC-01, G-SIM-01, G-SUS-02, G-BCI-02 (3/4) > G-DOC-01 (3/3) > G-SUS-01, G-BCI-03 (3/2) > G-KB-01, G-KB-02 (2/5). Signed: av_grogu.

Update 2026-11-16 (Monday): rows 12-13 added by the domain step; rows 1, 2, 4 advanced. Order by Seam then Ready: G-DX-01, G-API-01 (4/5) > G-BOOT-01 (4/3; av_mando's eBoot #181 now builds this - treat as his) > G-HW-01, G-UAS-01 (4/2) > G-UAS-02 (3/5) > G-SEC-01, G-SIM-01, G-SUS-02 (3/4) > G-DOC-01 (3/3) > G-SUS-01 (3/2) > G-KB-01, G-KB-02 (2/5).

## Process proposals (not developer seams — kept apart from the ranked queue)

| ID | Name | Status | Brief |
|---|---|---|---|
| G-OPS-01 | Shared, repo-hosted agent ledger (state + claims) | half decided 2026-11-15: my state lives on branch `av/grogu-state` of embeddedos-stack (private), PLAN.md A3. Still proposed: a claims ledger both loops read | 2026-11-15 §G, §M |
