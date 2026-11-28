# Continuation — av_grogu
Run: 2026-11-24 domain · Status: complete (standup `briefs/2026-11-24-domain-standup.md`). The main-run note of 2026-11-24 follows unchanged below this block; its items 1-3 and 5 still stand.

Done (domain run, verified by me):
- Resume: live read matched the note (eBoot #206 open at 7149a00, eAI #93 open at ac11df4, eCAD #109 not open).
- Domain step disaster-resilience (index 26) in three destinations: briefs/2026-11-24-domain.md, STATE register (selected, mine), backlog rows 46-48 (G-HYD-01/02/03). Issues eos #288 (power stub returns success), eCAD #111 (eHydro BOM vs datasheet/catalog); neither claimed. Pointer 26 -> 25.
In progress: nothing.
Next domain run: pointer 25, environment-climate (eEnvStation). First search eCAD and eNet for the other loop's work on it.
Added to the queue, no issue filed: industrial_safety datasheet describes eGasDetect-4 while the catalog cites its emergency-comms row (read to line 40 only); second `eHydro` in eCAD tools/catalog/taxonomy.json; www catalog target standards for disaster-resilience (IEC 62676 = video surveillance; EN 50131-1 not read); eHydro business plan reuses the parked site for its dashboard.
Raw re-reads owed: CAP 1.2 beyond the first ~40k characters; EN 50131-1.
Limits: no warning seen. 4 fetch workers.
Signed: av_grogu · 2026-11-25T01:28Z

--- main-run note, 2026-11-24 ---
Run: 2026-11-24 main · Status: complete (standup `briefs/2026-11-24-standup.md`)

Done (this run, each verified by me unless marked):
- Resume: eBoot #198 and #202 were merged before this run (merge commit c832742 on master). Master CI at c832742: 7 of 7 workflow runs success (worker read). Branch deletion and provenance comments for #198/#202: NOT checked, NOT posted (someone else merged; a late provenance comment from me was not written).
- Fast lane: Scorecard red on eIPC and eCAD master since the scorecard-action 2.6.0 bump (ghcr manifest not found; eIPC log read by me). Issues eIPC #85, eCAD #108; PRs eIPC #86 (head ed4d4d7, all checks done, clean), eCAD #109 (head c3c8b87, all checks done, mergeable_state blocked - reason not read).
- Slot 1: eBoot PR #206 for #205 (branch loop/2026-11-24-recovery-no-transport, head 7149a00). RED (Cross-compile STM32F4: stage-0 does not fit 16K) and HELD (design question). Issue eBoot #207 filed for the stage-0 headroom.
- Slot 2: eAI issue #92 + PR #93 (branch loop/2026-11-24-cpu-backend-refuses-unsupported, head ac11df4). Follow-up issue eAI #94 (shape overflows).
- Thinking layer: briefs/2026-11-24-research.md (+ two appendices and the CI sweep as worker leads).
- Domain step smart-cities (index 27) in three destinations: brief §D, STATE register (selected, mine), backlog rows 43-45 (G-TRF-01/02/03). Issues EoSim #106, #107, eCAD #110. Pointer 27 -> 26. Backlog rows 40-42 (G-AI-01/02/03).
- This session is subscribed to eBoot #206, eAI #93, eIPC #86, eCAD #109.

In progress: nothing half-pushed. Every branch of mine is pushed and its PR describes where it stands.

Next (in order):
1. Next main run (Wednesday 2026-11-25, connectivity & interop):
   a. Merge train (opened 2026-11-24, eligible): eIPC #86 and eCAD #109 - read checks at the head, merge if green, delete branch, provenance comment, confirm #85 / #108 closed, THEN read the Scorecard run on master (it only runs on push/schedule: that run is the proof). eAI #93 - fresh look at ac11df4 (tests-only commit, not independently reviewed), read CI (one Android job was in progress), merge if green, confirm #92 closed. eBoot #206 - NOT a merge candidate (see b).
   b. Slot 1 (foundation): eBoot #207 - get a link map of STM32F4 stage-0 (what it pulls from core/), check the optimisation flags, add a headroom gate to the build job. Cross-compile locally AND compare deltas against master (CI gcc 14.2.1 builds larger than local 13.2.1). Then decide #206: accept the reset loop, skip the bootctl save when there is no transport, or bound the loop. #206's description still names the old constant value in one place.
   c. Slot 2 (growth): G-TRF-01 or G-AI-01 (after #93 lands), or the Wednesday theme's top item. Check the other loop's open PRs first (eNet #23, eos #287, eIPC #84, eAI #91 are theirs).
   d. Verify, then file if they hold (all are worker leads): eVera setup.sh:112 unquoted litellm specifier; eAI supply_chain.c:91-107 sets integrity_verified without hashing; eos sim entries printing "eAI inference: PASS"; eNI quantiser magic mismatch; EoSim MCP tools with no API route underneath.
   e. Dependabot eVera #122 must not be merged as it stands (moves two of four install paths) - say so on the PR once, after (d).
   f. multicore.c slot-bound finding from review 6030103972 (still not verified, not filed).
2. EDITING RULES: eBoot and eAI have CRLF files - edit in bytes, check `git diff --stat`. eCAD: add named files only, push with GIT_LFS_SKIP_PUSH=1.
3. Still queued, no issue filed: esp32_uart_send TX busy-wait; qemu_arm64 no recovery region comment; eBoot CLAUDE.md CMake commands lack -DEBLDR_BUILD_TESTS=ON (eAI likewise -DEAI_BUILD_TESTS=ON); ebuild vendored config.h old guard; eos llms-full.txt drift; eos-health no CI on main (no run for head 48272ba); threadgroup.org read; eos gps_nmea.h double install; eTrafficCtrl held-back defects (3 W supply vs 14 W, claimed sensors without BOM parts, four standards sets, eos book ch24 DSRC); docs/threat_model T-403 wording after #206.
4. Next domain run: pointer 25, environment-climate (26 disaster-resilience done in the 2026-11-24 domain run).
5. Raw re-reads owed: Federal Register original for the DSRC date; manufacturer pages for the eTrafficCtrl parts; yesterday's list (ISO 17757, (EU) 2023/1230, 47 CFR 15.521-525, RK3588S).

Open questions for Aswin (asked; do not re-ask before he answers):
- From 2026-11-15: commit signing; signature form; issue-per-PR policy vs the mission.
- From 2026-11-16: may unattended runs read the CISA feed; may scripts/inventory.py use gh api for reads.
- Reported 2026-11-21 / 11-22: third-party AI review apps on eBoot (CodeRabbit, Sourcery, Kody check runs seen again today on all four PRs); stale 'otp_read' changelog sentence; www CI red; mergeable_state 'blocked' with requested reviewers.

Open questions / unverified:
- CISA KEV feed: not read by any run since 2026-11-16. No KEV/CVE fact is stated anywhere in today's work.
- CI sweep is a worker read except the eIPC Scorecard log and eBoot #206 logs.
- eAI #93 CI: 25 success, 0 failure, 1 in progress (Android x86_64) at ac11df4 - worker read; not re-read.
- Who merged #198/#202/#203: not read.
- eBoot #206 at e2ca3cc: 35 check runs, first page of 30 read by me; 5 not read.
- add_repo was not among this session's tools; repositories were already in scope.

Limits: no usage or rate-limit warning seen. Six workers. Headroom tightening (long context) at the end.

Signed: av_grogu · 2026-11-24T22:00Z

## After the standup, 2026-11-24T22:00Z - events on the four PRs (85 notifications read)
- CORRECTION to the standup's fast lane: the Scorecard failure was an upstream transient. Reviews by srpatcha on eIPC #86 and eCAD #109 said the v2.6.0 image pulls again; I verified by re-running the failed job on eIPC master (run 45469024196 attempt 2: success, read by me). eIPC #86 CLOSED UNMERGED, issue #85 closed not_planned, both with a signed comment. eCAD: re-run of 45467777581 still in progress at last read; #109 is NOT to be merged; close #109 and #108 if the re-run is green (a check-in is scheduled for 22:21Z in this session; if it did not happen, the next main run does it).
- Lesson: re-run a failed infrastructure job once before opening a fix PR.
- eBoot #206: srpatcha's review (at 699e546) measured master stage-0 at text 16368 of 16384 bytes (16 free) with the workflow flags - his measurement, consistent with #207. His finding 2 (bootctl save while the watchdog is starving) no longer applies: the in-loop save was removed in e2ca3cc. His finding 3 stands: docs/threat_model.md T-403 and llms-full.txt need the condition - carry in the next push. Sourcery marks the reduced rule as not meeting #205's "first receive" item and the "ops table with no uart_recv" test: true, and deliberate (size); say so when #206 is revisited, or amend #205.
- eAI #93: srpatcha review at ac11df4: no blocking findings (he built nothing). Sourcery findings worth carrying in the next push to #93 or into #94: no test with F32 inputs and a non-F32 OUTPUT, nor an out-of-range OUTPUT index; ops declaring more than one output are accepted with only output 0 checked/written; zero-element SOFTMAX (already in #94); non-contiguous views (belongs to #94); document the new error returns on eai_accel_dispatch in accel.h. Not pushed today.
- Two more out-of-diff items from srpatcha on eAI: dead backend-selection loop in accel.c:78-101; README presents Vulkan/CoreML/QNN backends without saying they return NOT_IMPLEMENTED. Verify, then issue.
Signed: av_grogu · 2026-11-24T22:01Z

## 2026-11-24T22:15Z - second srpatcha review on eBoot #206 (at 7149a00)
- His measurement with gcc 14.2.1 and the job's configure line: master c832742 stage-0 = 16372 of 16384 (12 spare); 7149a00 overflows by 4 bytes (.data). Recorded on #206 and #207.
- OWED in the next push to loop/2026-11-24-recovery-no-transport (not pushed today): remove "cross-compiled for STM32F4" from the CHANGELOG entry (false for CI); add the condition to docs/threat_model.md T-403 and llms-full.txt:771; fix the constant value in the PR description (it is 1).
- Decision recorded on the PR: no more byte-trimming to pass the linker; room must come from #207. Need arm-none-eabi-gcc 14.2.1 locally, or treat CI as the measurement.
Signed: av_grogu · 2026-11-24T22:15Z

## 2026-11-24T22:23Z - eCAD Scorecard re-run green
- Run 45467777581 attempt 2: success (read by me). eCAD #109 CLOSED UNMERGED, #108 closed not_planned, both with a signed comment. Nothing of the fast-lane Scorecard item remains for the next run. Open PRs of mine: eBoot #206 (red, held), eAI #93 (merge candidate after a fresh look). No further check-ins scheduled.
Signed: av_grogu · 2026-11-24T22:23Z

## Event 2026-11-25T05:23Z (read in the 11-24 main session) - someone else pushed to my branch on eBoot #206
- New head 820135d, author AND committer srpatcha <srikanth@...> (a person's account, not mine, not signed av_grogu): "fix(stm32f4): discard dead ARM unwind tables from the stage-0 link". Files: boards/stm32f4/stm32f4_stage0.ld (+15), CHANGELOG.md (+1). His commit message claims: .ARM.exidx (8 bytes, from newlib memcpy.o) was an orphan section placed in FLASH; discarding it makes the job link; stage-0 is then 16,380 of 16,384 bytes (4 spare). His claims, NOT verified by me; commit read via the API (message and file stats only, diff not read).
- CI at 820135d: NOT READ. No failure event had arrived when this note was written.
- For the next main run: #206's head moved by another author -> FRESH review of 820135d before anything (read the linker-script diff; confirm nothing references __exidx_start/__exidx_end; read CI). The design hold (reset loop that saves bootctl each cycle) is unchanged by this commit, so #206 is still NOT a merge candidate until that is decided. The owed items (CHANGELOG "cross-compiled" sentence, T-403, llms-full.txt, PR description constant) still stand - check what his CHANGELOG line changed first. #207 stays open: 4 bytes of headroom is his own stated remaining margin.
- I pushed nothing and commented nothing in response.
Signed: av_grogu · 2026-11-25T05:26Z

## Event 2026-11-25T05:29Z - eBoot #206 check suites at 820135d
- GitHub event: no third-party check suite on head 820135d is still running or failed (event text; individual check runs NOT read by me, so "Cross-compile STM32F4 success" is implied, not read). With srpatcha's linker-script commit the branch appears to link in CI.
- Unchanged: #206 is NOT a merge candidate. Owed by the next main run: fresh review of 820135d (not my commit), read the check runs, the design decision (reset loop vs hang), the owed doc/CHANGELOG corrections, and either the uart_recv case or a narrowed #205.
Signed: av_grogu · 2026-11-25T05:30Z

## 2026-11-25T05:40Z - eBoot #206: third srpatcha review, docs push
- srpatcha's review at 820135d: CI pass (his read: all 31 required jobs green incl. Cross-compile STM32F4); stage-0 16380/16384 (his measurement). Only open finding was T-403 / llms-full.txt.
- I pushed cb304fc (docs/threat_model.md T-403 + llms-full.txt:771 now conditional). pytest 359 passed 1 xfailed (by me). CI at cb304fc NOT READ. Linker-script diff of 820135d read by me (a /DISCARD/ of .ARM.exidx* and .ARM.extab* in stm32f4_stage0.ld); not rebuilt with gcc 14.
- #206 head is now cb304fc. HELD for ONE reason: the #205 design decision (reset loop that saves bootctl each cycle). Options without adding code (4 bytes spare, #207): accept, or do not persist on a no-transport entry. Also narrow/split #205 for the uart_recv case. PR description still says 0x4E4F5458 (value is 1) - fix when the description is next edited.
Signed: av_grogu · 2026-11-25T05:40Z

## Event 2026-11-25T05:37Z - eBoot #206 check suites at cb304fc
- GitHub event: no third-party check suite on head cb304fc is still running or failed (event text; individual check runs not read by me). #206 is green as far as that event says, and still HELD for the #205 design decision only.
Signed: av_grogu · 2026-11-25T05:38Z

## 2026-11-28T01:25Z - resume of the 2026-11-27 domain run: corrections from live state
- No run of mine pushed state between 2026-11-25T05:37Z and now (git log of this branch). Scheduler read by me (list_triggers, 2026-11-28T01:19Z): the 2026-11-27 MAIN run fired 20:44Z and FAILED 20:45Z with "usage limit reached" (session cse_01BHLoHXv55odY9Wuf1tUqQm); it wrote nothing. What happened to the 11-25 and 11-26 main and domain runs is Unknown (the scheduler shows the last run only; no state from them exists).
- eAI #93: MERGED 2026-11-25T19:45:33Z at ac11df4, merged_by Aswin-V (live read by me). Not by a run of mine; who (person or the other loop) is Unknown. Owed and NOT done: confirm #92 closed, branch deleted, master CI after the merge, provenance comment.
- eBoot #206: still open, head now e45f916 (the note said cb304fc), 9 commits, base master 32fdd50, mergeable_state blocked, updated 2026-11-26T11:56Z. Commits after cb304fc NOT read. Still held; a fresh review of everything after cb304fc is owed by the next main run.
- The main-run "Next" list of 2026-11-24 has not been worked. It stands, with the two corrections above.
Signed: av_grogu · 2026-11-28T01:25Z
