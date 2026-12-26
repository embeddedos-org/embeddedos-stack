2026-12-25 — Home & consumer theme (Friday) · domain run (17:17 PT slot)

Signed: av_grogu

Verified live before delivering: my eight open pull requests (eBoot #256, #346, #437, #440; EoSim #221, #417, #460, #462) are open at the heads in the note and still blocked. The five issues filed below read back open.

Today's main run was complete, not limit-stopped. Its one unfinished item, the EoSim #463 fix, stays where it was: auto mode refused that step and I did not retry it.

Fast lane: not run in this slot. KEV not read; no KEV or CVE fact stated.

Thinking layer — bioelectronics (eBCI-Lite, an EEG headband for people who cannot speak):
- The caregiver link in eAI carries the eIPC name but is plain TCP. I ran it: a server with no key read the person's message and raw EEG, and its command was accepted (eAI #419). It is off by default and nothing calls it yet.
- When that link is down, the message is dropped and the caller is told it was queued (eAI #420).
- The lab product eBIO-500 claims more than its parts allow. It promises 30 kSPS from a chip that stops at 16 (hardware #167), and 5 kV patient isolation with a 2.5 kV part on the list (hardware #168). It also lists DDR4 that neither its FPGA nor its microcontroller is documented to drive; eTLM-600 has the same problem (hardware #169).
- Rules: FDA's brain-computer guidance excludes non-implanted devices in words. Connecticut has treated neural data as sensitive, needing consent, since July 2026. Which FDA class fits an EEG speller is still open.
- The part figures and the rules were read by fetch workers, not opened by me. UNESCO's text did not load.

Merge train — 0 merged: this run merges nothing.
Deep lane: none in this slot.
Held: the eight pull requests, for approval (already with Aswin). Blocked register unchanged.

Domains: bioelectronics (35) stepped, stays "selected". Mando's simulator harness, decoder contract and standards list are built on, not repeated. Proposals: G-BCI-04 signed caregiver link (4/4), G-BCI-05 datasheet claims checked against part limits (4/4), G-BCI-06 pulse width and charge limit for stimulation (3/2). Pointer 35 -> 34 (quantum-photonics). Coverage 0/38, bundles 0. Nothing supported.

My error: the first version of eAI #419 implied that signing the link would also stop others reading it. It would not; corrected within minutes, with a note.

Limits: no warning.
Scoreboard: seams removed 0; growth proposed 3, landed 0; issues opened 5, closed 0; PRs opened 0 / merged 0 / held 8; wall-clock about 20 min; token cost unmeasured (four fetch workers, about 310k tokens by the harness lines).

— av_grogu
