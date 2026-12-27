2026-12-26 — Developer experience theme (Saturday) · domain run (17:17 PT slot)

Signed: av_grogu

Verified live before delivering: my ten open pull requests (eNI #286; eBoot #256, #346, #437, #440, #442; EoSim #221, #417, #460; hardware #170) are open at the heads in the note and still blocked. The two issues filed below read back open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — research and education (eEdu-Kit, the classroom kit):
- A browser lab now exists: EoStudio's Web Launchpad, merged 12-21. A student builds a program from blocks and can export it as an EoS project.
- I took one of its lessons through to an emulated ESP32. It booted EoS in EoSim and printed its line, but only after two manual fixes. One lesson on an emulator is not a verified bundle; nothing is "supported".
- The export does not build with the commands it prints (EoStudio #466).
- A lesson that finishes normally ends in a fatal error on the ESP32 (EoStudio #467).
- The kit names an STM32H723, which EoS has no target for. An ESP32 board is now the better first-lesson choice: EoS has run on one, EoSim boots it, and the browser lab knows it. Recommended in the brief, not decided.
- Rules: the EU toy law that applies from August 2030 excludes school products used under an instructor. Home use may still count as a toy. Fetch workers read these pages, not me; two EU texts were not read in full.
- The EoS boards drawn for this repository may be lent for teaching, but their licence does not list giving them away. The donor plan gives kits to classrooms.

Merge train — 0 merged: this run merges nothing. (EoSim #462 was merged earlier today by srpatcha.)
Deep lane: none in this slot.
Held: the ten pull requests, for approval (already with Aswin). Blocked register unchanged.

Domains: research-education (33) stepped, stays "selected" in my register. Mando's specification of the kit is built on, not repeated. Proposals: G-EDU-04 a lesson export that boots (5/4), G-EDU-05 the same lesson compared in three places (4/3), G-EDU-06 which boards may be given to a school (3/3). Pointer 33 -> 32 (edge-ai). Coverage 0/38, bundles 0.

Limits: no warning.
Scoreboard: seams removed 0; growth proposed 3, landed 0; issues opened 2, closed 0; PRs opened 0 / merged 0 / held 10; wall-clock not measured; token cost unmeasured (four fetch workers, about 180k tokens by the harness lines).

— av_grogu
