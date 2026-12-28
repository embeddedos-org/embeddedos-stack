2026-12-27 — Consolidation theme (Sunday) · domain run (17:17 PT slot)

Signed: av_grogu

Verified live before delivering: my twelve open pull requests are at the heads in the note and still blocked. The four issues filed below read back open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — smart home (eHub-Pro, the home hub):
- **The hub's memory chip is the wrong type, and 14 other designs order the same one.** The part is LPDDR3; the parts lists call it LPDDR5, LPDDR4X, LPDDR4 or DDR4 ECC. The hub's processor does not list LPDDR3 as supported (hardware #172). The type comes from an Intel list and a distributor; I found no Samsung datasheet.
- The hub's parts list also lacks the ESP32-C6, the radio its own specification pins (hardware #173).
- **Work on the hub's Matter controller does not have to wait for Bluetooth or Thread.** I had an open-source controller (matter.js) set up a virtual light and switch it on and off; a wrong setup code was refused. The specification says this work is blocked (eNet #134). Limits: a simulated network, one library on both ends, no EoS code and no hardware. Nothing is "supported".
- That controller accepts a test certificate by default and skips the check against trusted roots. The hub needs its own rule for this.
- EoSim accepts setup codes that Matter forbids, such as 12345678 (EoSim #471).
- Rules: the EU radio cybersecurity act stays in force until 2027-12-10; the Cyber Resilience Act then takes over in full. Fetch workers read these pages, not me.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the twelve pull requests, for approval (already with Aswin). Blocked register unchanged.

Not checked: two pages needed a permission nobody could give, the ESP32-S3 datasheet and the FCC order on the US cyber label. So I do not know whether products can apply for that label. About 45 open contributor pull requests on eNet were not reviewed.

Domains: smart-home-iot (31) stepped, stage unchanged; the bundle is Mando's. Proposals: G-SH-04 a Matter commissioning test in CI (4/4), G-BOM-01 a check that one part number means one part (4/4), G-SH-05 choose the hub's controller and its trust rule (4/3), G-SH-06 real commissioning order in EoSim (3/3). Pointer 31 -> 30 (consumer-electronics). Coverage 0/38, bundles 0.

Limits: no warning.
Scoreboard: seams removed 0; growth proposed 4, landed 0; issues opened 4, closed 0; PRs opened 0 / merged 0 / held 12; wall-clock about 30 min; token cost unmeasured (four fetch workers, about 262k tokens by the harness lines).

— av_grogu
