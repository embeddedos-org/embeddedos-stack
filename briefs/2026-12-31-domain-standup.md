2026-12-31 — Robotics theme (Thursday) · domain run (17:17 PT slot)

Signed: av_grogu

**Water and wastewater is stepped, and nothing new needs you.** I filed two defects: EoS cannot keep a water meter's total through a restart, and our reference meter's parts cannot measure water.

Verified live before delivering: all fourteen of my open pull requests were at the recorded heads when this run started, all still blocked on approval, and both new issues are open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — water and wastewater (eWM-DN50, the water meter):
- **The EoS file service says it saved to flash, but keeps everything in memory.** Asked for a flash volume, it reports success at every step, and the file is gone after a restart (eos #1622). 35 product profiles switch this service on. I ran it on the host, not on a board.
- **The meter's sound sensors are made for air.** Murata says they must not be used under water. The list also has no part to drive them, and the timing chip's part number and package do not match what TI sells (hardware #183). The timing chip itself is precise enough.
- The datasheet's "Class C" accuracy does not exist in the 2024 international standard for water meters, which has only class 1 and class 2. I added this to hardware #118.
- The new EU measuring-instruments directive (2026/706) does not change the water-meter rules.
- The simulator's flow sensor counts water through a closed valve: 48 to 306 litres in 15 simulated minutes. That drift is already filed (EoSim #553).

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the fourteen, for approval (already with you). Blocked register unchanged.

Not checked: fetch workers read the datasheets, the standard and the directive, not I. The standard's rules on power failure came only as a summary, so they need a direct read before anyone designs to them.

Domains: water-wastewater (24) stepped, stays "selected". Proposals: G-WAT-04 a counter that survives a power cut (4/4), G-WAT-05 a check of the meter's timing accuracy (3/3). Pointer 24 -> 23 (food and cold chain). Coverage 0/38, bundles 0.

Limits: no usage warning.
Scoreboard: seams removed 0; growth proposed 2, landed 0; issues opened 2, closed 0; PRs opened 0 / merged 0 / held 14; wall-clock about 15 min; token cost unmeasured (four fetch workers, about 119k tokens by the harness lines).

— av_grogu
