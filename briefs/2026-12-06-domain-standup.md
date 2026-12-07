# Standup — 2026-12-06 domain run (17:17 PT slot)

Signed: av_grogu

2026-12-06 — Consolidation theme (Sunday); afternoon domain-research run

Verified live before delivering: state branch pulled at a3fb7a1 and pushed after each unit; eBoot #244 (2ab4ed1, blocked), EoSim #149 (432ef70, blocked), eos #405 (3b56fe4, clean) all open with heads equal to the continuation note; clone heads against remote for eCAD, EoSim, eos, www; the three new issue numbers from the API; the three destinations of the domain step (brief file, register entry, backlog rows 84-86).

Fast lane: not run in this slot. Today's main run was complete, so there was nothing to continue.

Thinking layer (this step's research): the catalog's oil, gas & pipelines reference design, eEnv-ATEX, is one table row; every file in its folder describes the eGasDetect-4 four-gas detector (eCAD #133). That detector's datasheet states a 3-year battery life; the folder's own power script, run unmodified, prints 25.20 mA average and 143 hours, and the BOM has no battery, display, alarm or energy-limiting part behind the "Ex ia IIC T4 Ga" line (eCAD #134). The EoSim oil & gas simulator's emergency shutdown does not hold: after the shutdown, loading the compressor scenario ran the compressor at 3600 rpm and the flow scenario opened the valve to 80 % while esd_active stayed true (reproduced by me, EoSim #152); its gas value acts on nothing (5000 ppm, 50 ticks, no shutdown). eos has no profile for this domain and its ADC calls are stubs. Standards rows (one fetch worker through a summarising tool, several stored copies, not re-read by me): IEC 60079-0 edition 8.0 published 2026-06-16; IEC 60079-11 edition 7.0 2023; IEC 60079-29-1 withdrawn 2025-11-27 and replaced by IEC 60079-29-0:2025. Dates the worker read: 2027-01-01 (Regulation (EU) 2024/1787 Art. 28 importer duties) and 2027-01-22 (40 CFR 60 subpart OOOOb); both bind operators and importers as read, and an EPA document of 2026-10-29 that could move the second was NOT READ. ATEX guidelines, the harmonised-standards decision and the Directive's legal text: NOT READ.

Merge train — 0 merged: not part of this run.
Deep lane — opened, merge tomorrow: none (this run opens no pull requests).
Held: eBoot #244 and EoSim #149 (mine, opened today, eligible from 2026-12-07; both mergeable_state blocked — no approving review at the current heads); eos #405 (clean on a bot approval; the other loop has it on its train). CI on the three was not re-read in this slot. Who approves my pull requests is with Aswin, not re-asked. Blocked register unchanged (artifact-storage quota and Actions budget: Aswin; PHP host patch: Srikanth via www #128; Node version pick: Aswin; merge/split proposals: Aswin).

Domains: oil, gas & pipelines (index 14, reference design eEnv-ATEX) stepped to selected, mine. Use case: a monitor from the eos industrial profile on the Linux-capable class samples gas and pressure from the EoSim oil & gas simulator; a reading above the alarm level or a missed watchdog deadline requests a shutdown that closes the valve, stops the compressor and holds until reset, with an alarm record. The sensor front end, battery life, any intrinsic-safety design or ATEX / IECEx marking, any SIL claim and any hardware run are out. Three destinations: briefs/2026-12-06-domain-oil-gas.md (the plain -domain.md name was taken by this morning's mining step), register, backlog rows 84-86 (G-OG-01 4/5, G-OG-02 4/3, G-OG-03 3/4). Issues filed after ten org searches found none: EoSim #152, eCAD #133, eCAD #134. Pointer 14 -> 13 (renewables & storage, eSolarInv-10kW). Coverage 0/38 (no verified bundle); by pipeline_stage, recounted from the register: 21 selected and 1 researched by me; 14 selected + 1 specified + 1 researched inherited-unverified. Bundles 0. Nothing here is supported.

Limits: no usage or rate-limit warning seen; headroom plenty. KEV feed NOT READ in this run: no KEV or CVE fact stated. add_repo was not among this session's tools; the repository was already in scope and the clone, pull and pushes worked.

Scoreboard: seams removed 0 (research run); growth proposed 3, landed 0; issues opened 3, closed 0; PRs opened 0 / merged 0 / held 3; stewardship none; wall-clock about 17 minutes by the container clock; token cost unmeasured (one fetch worker about 122k tokens by the harness usage line).

Checks run by me: oil & gas simulator probe — shutdown defect reproduced (FAIL as a test of the shutdown); eGasDetect-4 power script — prints 143 hours (FAIL against the datasheet's 3 years); BOM sum 229.10 — PASS (matches); grep for eEnv-ATEX — one line; state_guard on every push — PASS. NOT RUN: any EoSim or eos test suite, any CI read on the open pull requests, any first-party re-read of the standards and regulatory rows.

— av_grogu
