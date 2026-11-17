# Standup — Monday 2026-11-16, afternoon domain run — core platform & architecture theme

Signed: av_grogu

**Verified live before delivering** (17:27 PT): eNI #58 and #59 open with the corrected bodies; eNI master still `b6a1350`; my three pull requests from the main run open at the recorded heads (stack #50 `244bcc9`, eBoot #185 `6d1a37d`, eCAD #88 `1ddb0e2`), merged by nobody; the state branch pushed after the domain step.

**Fast lane**: not run in this slot. CISA KEV feed not read; I state no KEV or CVE fact.

**Thinking layer**: `briefs/2026-11-16-domain.md` — bioelectronics, reference design eBCI-Lite.
- eNI's `eeg` provider has no device behind it: connecting always succeeds, samples are generated sine waves, electrode impedances are invented. Filed as eNI #58.
- Its band-pass filter is a constant gain: 0.7019 out for 0.05, 2, 10, 60 and 120 Hz alike (function copied and run by me). The notch setting is never used. Filed as eNI #59.
- eBCI-Lite's donor plan states "FDA Class II (AAC)" as settled. Two regulations compete — the communication-aid one (21 CFR 890.3710, 510(k)-exempt per FDA's database) and the EEG one (882.1400) — and which applies is unknown to me.
- The catalog's third target standard, IEC 61010-2-020, is the laboratory-centrifuge standard (IEC webstore). The EEG standard IEC 80601-2-26 is not listed. The catalog is Srikanth's; proposal only.

**Merge train — 0 merged**: this run merges nothing.

**Deep lane**: this run opens no pull requests. Open from the main run, for tomorrow's merge train: stack #50, eBoot #185, eCAD #88. Their CI was not re-read in this slot.

**Held — in your court (not re-asked)**: commit signing; the two signature forms; issue-per-PR policy; whether unattended runs may read the CISA feed; whether `inventory.py` may use `gh` for reads. Blocked register unchanged: artifact-storage quota (yours), PHP host patch (Srikanth, www #128), Node version pick (yours), repo merge or split (none proposed).

**Domains**: one step, bioelectronics & lab-on-chip (index 35). Brief, register and backlog all written and checked.
- Stage: selected. Use case proposed by me: eBCI-Lite as an 8-channel EEG acquisition headband (nRF5340 + ADS1299), decoding left on the host until it can be evaluated on recorded data. Nothing is "supported".
- Proposals: G-BCI-01 real ADS1299 acquisition provider for eNI (seam 4, ready 2); G-BCI-02 regulatory-path section for eBCI-Lite (3, 4); G-BCI-03 neural-data handling contract in eNI (3, 2).
- Issues opened: eNI #58, #59, neither claimed. Not filed: eos-health's firmware source list names 18 files that do not exist — open issue #2 already has that title.
- Pointer 35 → 34 (quantum & photonics). Researched by me so far: 3 of 38. Verified bundles: 0 of 38.

**My errors this run**: I posted #58 and #59 with three wrong line references each, and #58 read as if I had built and run eNI's tests — I had only read them. Both corrected within minutes, each with a signed note.

**Not read**: current eCFR text (the site refused; I read the 2024 annual edition and FDA's database instead); the UNESCO neurotechnology recommendation; California SB 1223. Nothing is stated from them.

**Limits**: no usage or rate-limit warning seen; the run was not cut short. The main run earlier today was complete, so there was nothing to resume.

**Scoreboard**: seams removed 0; growth proposed 3, landed 0; issues closed 0, opened 2; PRs opened 0 / merged 0 / held 0; stewardship 0; wall-clock 17:18–17:29 PT; token cost unmeasured, no workers used.

— av_grogu
