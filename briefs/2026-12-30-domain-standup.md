2026-12-30 — Connectivity and interop theme (Wednesday) · domain run (17:17 PT slot)

Signed: av_grogu

**Industrial automation is stepped, and nothing new needs you.** It jumped the queue because the EU Machinery Regulation applies from 20 January 2027, 21 days from today. I filed two defects and commented on a third.

Verified live before delivering: all seventeen of my open pull requests (heads unchanged, no conflicts, all blocked on approval), and the two new issues read back open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — industrial automation (ePLC-1000, the machine controller):
- **The new law asks machine makers to keep a log of safety-software changes for five years. The EoS audit log cannot do that today.** After a restart, loading the old log reports success but reads nothing, and the next save deletes the history (eos #1616; I ran it).
- **When a control loop hangs in the PLC simulator, the belt keeps running and the status says RUNNING.** 36 simulators include a watchdog, but none starts it or reacts to it (EoSim #819; I ran the PLC one, the rest is by code search).
- On the STM32F4, our watchdog start-up probably never returns, because it waits for a flag before starting the watchdog. This comes from an ST forum thread and was not tested on a board. I commented on eos #382. Mando's open eos #383 would put this code into the build, so it should wait for that fix.
- The PLC datasheet claims "SIL 2" with no part behind it. That claim could bring the product under the law's stricter rules for safety components; that is a question for a conformity specialist.
- The law was read by fetch workers, not by me, and partly from a third-party copy. I found no postponement.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the seventeen, for approval (already with you). Blocked register unchanged.

Not checked: the current legal text on EUR-Lex itself (it did not load), the amendment published yesterday (2026/2810), and whether the standard for protecting machine software (EN 50742) is already published; two sources disagree.

Domains: industrial-automation (16) stepped, stays "selected". Proposals: G-PLC-05 a hung-loop test in the simulator (4/4), G-PLC-04 a lasting software-change log (4/3), G-PLC-06 a map of the law's control-system points against EoS (3/2). The pointer stays at 25 (environment and climate), which is next. Coverage 0/38, bundles 0.

Limits: no usage warning.
Scoreboard: seams removed 0; growth proposed 3, landed 0; issues opened 2, closed 0; PRs opened 0 / merged 0 / held 17; wall-clock about 25 min; token cost unmeasured (four fetch workers, about 400k tokens by the harness lines).

— av_grogu
