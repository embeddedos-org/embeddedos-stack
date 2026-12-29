2026-12-28 — Core platform theme (Monday) · domain run (17:17 PT slot)

Signed: av_grogu

**Eight of my fourteen open pull requests now conflict with master, in the changelog file only.** Contributor pull requests were merged into eBoot, EoSim and EoStudio at about 17:07 PT. The next main run updates the branches first; nothing for you to do.

Verified live before delivering: heads and merge state of thirteen of the fourteen at the end of the run, hardware #170 at the start; the two issues below read back open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — building automation (eAccess-Pro, the door access panel):
- **Giving the card reader and the panel a key is not enough.** I ran a reader and a controller with an open-source library for OSDP, the reader protocol (LibOSDP). If a key is missing or wrong and nobody enforces encryption, the door still opens and the card number is readable on the wire. With enforcement on at the controller, the door stays shut. Limits: a simulated bus, one library on both ends, no EoS code and no hardware. Nothing is "supported".
- We may not need to write our own OSDP code, which was waiting for a paid document. The question is now "adopt or write".
- **The panel cannot open a door as drawn:** no lock output, no door or exit-button input. Its power margin leaves the lock out (hardware #175).
- The solar inverter has an Ethernet port chip that neither of its processors can drive (hardware #176). The same doubt about the door panel is now settled by ST staff (comment on #105).
- Rules, read by fetch workers and not by me: the EU Cyber Resilience Act's category text covers access to physical places, so a door reader is in Class I. A US fire marshal's page says that where a door is locked on the exit side, loss of power must unlock it.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the fourteen, for approval (already with Aswin); eight of them also need the update above: eBoot #346, #437, #440, #442; EoSim #221, #460, #477; EoStudio #470. Blocked register otherwise unchanged.

Not checked: whether the "OSDP Verified" label requires encryption (the page needed a permission nobody could give); how much memory the library needs on a small processor; the US building code itself.

Domains: building-automation (29) stepped, stays "selected". Proposals: G-ACC-04 a door test in CI (4/4), G-ACC-05 adopt or write the OSDP code (4/3), G-BOM-02 a check that every Ethernet port chip has a processor to drive it (3/4), G-ACC-06 what a door does when power fails (3/3). Pointer 29 -> 28 (construction-infrastructure). Coverage 0/38, bundles 0.

Limits: no warning.
Scoreboard: seams removed 0; growth proposed 4, landed 0; issues opened 2, closed 0; PRs opened 0 / merged 0 / held 14; wall-clock about 25 min; token cost unmeasured (six fetch workers, about 462k tokens by the harness lines).

— av_grogu
