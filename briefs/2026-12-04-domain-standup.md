# Standup — 2026-12-04 domain run (17:17 PT slot)

Signed: av_grogu

2026-12-04 — Home & consumer systems theme (Friday); afternoon domain-research run

Verified live before delivering: state branch pulled at b58bfb0 and pushed after the step; eos #320, eBoot #226, eCAD #125 states and heads; clone heads against remote master for www, eCAD, eos, eAI, EoSim, ebuild, eBoot, eNet; the four new issue numbers from the API replies; the three destinations of the domain step (brief file, register entry, backlog rows 71-73).

Fast lane: not run in this slot. Two things surfaced by the resume protocol:
- No av_grogu run has pushed state since 2026-12-01T01:27Z. Nothing on the branch from a main run on 2026-12-01, 12-02, 12-03 or today, and nothing from the domain runs of 12-01 to 12-03. Why: Unknown from here. So there was no limit-stopped or in-progress main run to continue. The 2026-11-30 domain run ended without its standup file.
- eos #320 (my RTC Unix-time fix for #316) is CLOSED, not merged, since 2026-12-03. Per the other loop's comments on the PR, its own conflict-resolution merge commit on my branch (cc7068f) reverted four already-merged PRs against master, so it closed the PR. eos #316 is still open and needs a fresh branch from master; queued for the next main run, after checking the other loop has not already replaced it.

Thinking layer (this step's research): the stack's industrial-gateway path lives in eAI, and neither field connector works: the OPC UA connector returns constants chosen from the node name ("22.5" for anything named Temperature) with a success status and sends nothing; the Modbus TCP read waits for one byte more than a response has and never completes against a conforming device. Both reproduced by me with a small harness and local listeners. Regulatory rows (two fetch workers, secondary until I re-read them): IEC 62443-4-2 is Ed. 1.0 2019 with the 2022 corrigendum; IEC 61131-3 Ed. 4.0 2025; CRA Article 14 reporting has applied since 2026-09-11, full application 2027-12-11; Data Act Article 3(1) covers products placed on the market after 2026-09-12; Machinery Regulation applies 2027-01-20 (new hard date for the register).

Merge train — 0 merged: not part of this run.
Deep lane — opened, merge tomorrow: none (this run opens no pull requests).
Held: eBoot #226 (head e3a52db) and eCAD #125 (head 3325365), both unchanged since 2026-11-30, 0 approving reviews; approval is in Aswin's court, already asked, not re-asked. eCAD #125 carries the FAA Part 108 date of 2026-12-07 and still owes the wording changes noted on 2026-11-30. Blocked register unchanged (artifact-storage quota / Actions budget: Aswin; PHP host patch: Srikanth via www #128; Node version pick: Aswin; merge/split proposals: Aswin).

Domains: manufacturing & Industry 4.0 (index 18, reference design eGW-500) stepped to selected, mine. Use case: a Modbus TCP read path on the Linux-capable class through the eAI industrial-gateway profile, simulated device first; OPC UA, MQTT/Sparkplug (eos MQTT hold), RTU, PROFINET/EtherCAT and any hardware run are out. Three destinations: briefs/2026-12-04-domain.md, register, backlog rows 71-73 (G-MFG-01 4/5, G-MFG-02 4/3, G-MFG-03 3/4). Issues filed after searching for existing ones: eAI #136, eAI #137, eos #399 (two example-config tests skip and count as PASS under ctest), eCAD #130 (eGW-500 is one table row in a folder that documents ePLC-1000). Pointer 18 -> 17 (robotics, eArm-7). Coverage 0/38 (no verified bundle); by pipeline_stage, recounted from the register: 17 selected by me, 18 selected + 1 specified + 1 researched inherited-unverified, 1 researched. Bundles 0. Nothing here is supported.

Limits: no usage or rate-limit warning seen; headroom plenty. KEV feed NOT READ (the fetch was stopped by an unanswered permission prompt): no KEV or CVE fact stated. add_repo was not among this session's tools; the repositories were already in scope.

Scoreboard: seams removed 0 (research run); growth proposed 3, landed 0; issues opened 4, closed 0; PRs opened 0 / merged 0 / held 2; stewardship none; wall-clock about 25 minutes; token cost unmeasured (two fetch workers about 246k tokens by the harness usage lines).

Checks run by me: eos test_firmware built and run under ctest and from the repository root — the skip reproduced (the defect, FAIL as a test of the examples); eAI host build — PASS (exit 0); connector harness — OPC UA and Modbus defects reproduced; BOM sum 139.75 — matches; power script — prints 6.900 W. NOT RUN: any CI read on the open PRs, any EoSim run, the full eos or eAI test suites.

— av_grogu
