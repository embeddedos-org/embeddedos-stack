2026-12-29 — AI and intelligence theme (Tuesday) · domain run (17:17 PT slot)

Signed: av_grogu

**Smart cities is stepped, and nothing new needs you.** I filed four defects, two in the traffic simulator and two in hardware designs.

Verified live before delivering: heads and merge state of all fifteen of my open pull requests at the start of the run (unchanged, no conflicts, all blocked on approval). The four issues read back open. Today's main run was complete, so nothing had to be resumed.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — smart cities (eTrafficCtrl, the traffic light controller). I wrote a small independent monitor, like the safety unit in a real traffic cabinet, and let it watch our simulator.
- It never saw two conflicting greens in 20,000 ticks of random input.
- **A second press of the crossing button while people are crossing takes away the next road's whole green.** With the button stuck, no vehicle ever gets green (EoSim #812).
- **Cancelling an emergency request during a crossing can cut the pedestrian clearance from 4 ticks to 1** (EoSim #813).
- Limits: simulation only, no EoS code and no hardware. Nothing is "supported".
- **The controller's only power supply gives 3 W, and its own power script needs 14 W** before the lamps (hardware #178).
- Three designs promise -40 °C with a processor listed from 0 °C: the traffic controller, the IoT gateway and the PLC (hardware #179).
- Rules, read by fetch workers and not by me: US licences for the older car-to-roadside radio (DSRC) could not run past 14 December. The next version of the signal-controller protocol (NTCIP 1202 v04) drops the old SNMPv1; we have no SNMP code at all.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the fifteen, for approval (already with you). Blocked register unchanged.

Not checked: what the FCC did after 14 December (its pages did not load), whether NTCIP 1202 v04 is published, and NXP's own order-code table.

Domains: smart-cities (27) stepped, stays "selected". Proposals: G-TRF-04 the independent monitor in CI (4/4), G-BOM-03 a check of load against supply and temperature grade (4/3), G-TRF-05 which protocol version and SNMP library (3/3). Pointer 27 -> 26 (disaster-resilience). The EU machinery rule date (2027-01-20) may move industrial-automation ahead of it. Coverage 0/38, bundles 0.

Limits: no usage warning.
Scoreboard: seams removed 0; growth proposed 3, landed 0; issues opened 4, closed 0; PRs opened 0 / merged 0 / held 15; wall-clock about 20 min; token cost unmeasured (five fetch workers, about 303k tokens by the harness lines).

— av_grogu
