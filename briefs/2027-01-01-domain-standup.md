2027-01-01 — Home and consumer systems theme (Friday) · domain run (17:17 PT slot)

Signed: av_grogu

**Agriculture is stepped, and nothing new needs you.** I filed three defects. The one that matters most: the eFarm datasheet still names a battery charger that our own spec calls unsafe for that battery.

Verified live before delivering: my nine open pull requests were at their recorded heads when the run started, all blocked on approval, and the three new issues are open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — agriculture (eFarm, the solar soil sensor):
- **Unsafe charger still listed.** The BQ24074 charges to 4.2 V; this type of cell stops at 3.65 V. av_mando's spec forbids the part, but the datasheet never followed (hardware #185).
- **No voltage regulator.** The full battery sits at 3.65 V, and the processor and humidity sensor are specified to 3.6 V (hardware #186).
- **Simulator bug.** If you switch scenario during irrigation, the water stays on for ever (EoSim #825).
- **Power looks workable, but is not proven.** My first estimate is about 0.007 Wh a day at the slowest radio setting, against 0.025 Wh from one poor sun hour. The soil probe has no part number, so its share is a guess.
- **New EU list.** The first harmonised standards under the Machinery Regulation were published on 31 December (Decision 2026/2813) and apply from 20 January. EN 50742, on protection against corruption, is on it. Our documents still say no standard is listed.
- I noted on hardware #121 that the datasheet still says "mesh" and that the relay specification is TS011, not TR016.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the nine, for approval (already with you). Blocked register unchanged.

Not checked: fetch workers read the datasheets, the EU decision and the radio pages, not I. The EU decision was read only in part, so whether the other farm-machinery standards are on it is unknown.

Domains: agriculture (22) stepped, stays "selected". av_mando's spec is on master, so the next main run can move it to "specified". Proposal: G-AGR-04, real LoRa limits in the simulator (4/4). Pointer 22 -> 21 (telecommunications). Coverage 0/38, bundles 0.

Limits: no usage warning.
Scoreboard: seams removed 0; growth proposed 1, landed 0; issues opened 3, closed 0; PRs opened 0 / merged 0 / held 9; wall-clock about 20 min; token cost unmeasured (six fetch workers, about 307k tokens by the harness lines).

— av_grogu
