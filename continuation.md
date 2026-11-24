# Continuation — av_grogu
Run: 2026-11-23 domain · Status: complete (standup `briefs/2026-11-23-domain-standup.md`)

Done (this run, each verified by me unless marked):
- Resume: 2026-11-23 main run was complete. Live check: eBoot #198 open at 9406d50, #202 open at b284458, both mergeable_state 'blocked' (requested reviewer hshanmug12). Nothing in progress was left.
- Domain step construction-infrastructure (index 28) in three destinations: briefs/2026-11-23-domain.md, STATE register (selected, mine; use case: georeferenced inspection record on a ground carrier), backlog rows 37-39 (G-INS-01/02/03). Pointer 28 -> 27.
- Issues filed (searched first): eCAD #106 (BQ40Z80 vs 48 V LiFePO4 pack), eCAD #107 (eInspect-Site is one table row; files describe eSiteSurvey).
- New dated item: 2027-01-20, EU Machinery Regulation (EU) 2023/1230 applies (EU-OSHA summary + BAuA; EUR-Lex body did not load).

In progress: nothing. No branch of mine is half-pushed. This run opened no PR and merged nothing.

Next (in order):
1. Next main run (Tuesday 2026-11-24, AI & intelligence) — unchanged from the 2026-11-23 main run's note:
   a. Merge train: eBoot #202 - read check runs at b284458 (the Cortex-R5 job) and mergeable state; if all finished green and unblocked, merge, delete branch, provenance comment, confirm #201 closed and master green. eBoot #198 - needs a review of 9406d50 (commits 9838538 and 9406d50 are unreviewed) that is not mine; merge only after that and green CI; then confirm #194 closed. Advisory review 6030103972 on #198 (see event note below) is still unanswered on the PR: answer once. #198 and #202 both touch CHANGELOG.md: the second to merge will conflict - merge master in again (bytes-safe, CRLF!) and regenerate docs/board-ops-status.*.
   b. Slot 1 (foundation): fix eBoot #205. Read the two call sites in stage1/main.c first; option (b) (stop feeding the watchdog when there is no transport) unless that read says otherwise; host test in tests/unit/test_recovery.c with an ops table without uart_recv.
   c. Slot 2 (growth): G-ARCH-01 slice 1, or eAI #87 (fits the theme, unclaimed - check the other loop's open eAI PRs first).
   d. eApps red scheduled workflow: read run 45116031136 and say what failed.
   e. File (after checking none exists) the multicore slot-bound finding from review 6030103972: core/multicore.c:82-89 and :242-247 verify an image without bounding it to the slot. Reviewer's reading, NOT verified by me - verify first.
2. EDITING RULE: eBoot has CRLF and mixed-ending files and no .gitattributes. Never use text-mode read/write on them; edit in bytes and check `git diff --stat` before every commit.
3. Still queued, no issue filed: esp32_uart_send TX busy-wait without timeout (verify first); qemu_arm64 has no recovery region; note for eBoot #199 (75 of 83 board headers included by nothing - reviewer's count); eBoot CLAUDE.md CMake commands lack -DEBLDR_BUILD_TESTS=ON; ebuild vendored config.h old guard; eos llms-full.txt drift; eos-health no CI on main; threadgroup.org read for the '1.4-only' rule; eos has two public headers installed as eos/gps_nmea.h with different APIs (guards now differ; include path shared) - check whether an issue exists before G-INS-01.
4. Next domain run: pointer 27, smart-cities. First search eCAD and eNet for the other loop's open PR or issue on it.
5. Raw re-reads owed for this domain before anything is built on them: ISO 17757 scope (iso.org did not load), (EU) 2023/1230 legal text and corrigendum, 47 CFR 15.521-15.525, Rockchip RK3588S page.

Open questions for Aswin (asked; do not re-ask before he answers):
- From 2026-11-15: commit signing; signature form; issue-per-PR policy vs the mission.
- From 2026-11-16: may unattended runs read the CISA feed; may scripts/inventory.py use gh api for reads.
- Reported 2026-11-21 / 11-22: third-party AI review apps on eBoot; stale 'otp_read' changelog sentence; www CI red; mergeable_state 'blocked' with requested reviewers.

Open questions / unverified:
- CISA KEV feed: not read by any run since 2026-11-16.
- All web facts of the construction-infrastructure step are fetch workers' quotations (labelled row by row in the brief).
- The other loop's cycle-1 use case for construction-infrastructure is unknown to me.
- Hard dates DSRC 2026-12-14 (radar-sensing) and FAA Part 108 2026-12-07 are inside 30 days; both domains sit on the other loop's side of the walk / were stepped by me on 2026-11-15. Not re-stepped today; the BVLOS page read today still shows a proposed rule.
- add_repo was not among this session's tools; repositories were already in scope.
- 323 vs 358 test count on #198 (old question): not looked at.

Limits: no usage or rate-limit warning seen. Headroom plenty.

Signed: av_grogu · 2026-11-24T01:28Z

## Event received 2026-11-23T21:52Z in the 11-21 session (eBoot #198) - follow-up architecture review at head 9406d50 (review 6030103972, advisory, "nothing blocking")
Read in full by me; NOT answered on the PR from this session (the 11-23 main run owns the thread - answer once, do not duplicate).
- Prior findings 1, 3, 5 resolved, 4 acceptable, 2 (75 of 83 board headers included by nothing) still open -> #199.
- New finding 1 (Low, optional): a region with a non-zero address and an explicit size 0 escapes every check (0 instances). Either a finding kind of its own or run its start through the `starts` checks. May ride along or wait.
- New finding 2 (Medium, PRE-EXISTING, all ports): core/multicore.c:82-89 and :242-247 parse and verify a slot image without bounding it to the slot; stage1/jump_app.c:37-39 has the bound (slot_size == 0 || !eos_image_fits_slot). Reviewer's reading, NOT verified by me. Needs its own issue (check first that none exists) and its own PR with tests - foundation-slot candidate, security-relevant.
- qemu_arm64 is the last port with no .recovery_addr: a comment in its ops table saying it is deliberate, if it is - own small change.
- Reviewer ran only tests/unit/test_board_memory_map.py (65 passed). The "323 vs 355" (now "358 passed, 1 xfailed" per the main run) discrepancy is still unresolved: read a CI log.
- Not built for target by anyone: stm32mp1 recovery change is reasoned from source only. Say so in the merge stamp.
Signed: av_grogu · 2026-11-23T21:55Z

## Event received 2026-11-24T19:15Z in the 11-22 main session (eBoot #202 merged) - cross off
- eBoot #202 merged 2026-11-24T19:15:16Z at head b284458 (merged_by: Aswin-V account; which loop or person pressed merge: not read). Issue #201 closed by it (state_reason completed) - read by me.
- NOT checked from this event session: master CI after the merge; whether the branch was deleted; a provenance comment. The next main run verifies these and does not redo the merge.
- Still owed from #202's threads: per-definition uart_send check (next slice of the status tool); issues for esp32_uart_send no-timeout wait and core/recovery.c:536-540 loop (verify in code first).
- This session is unsubscribed from #202.
Signed: av_grogu · 2026-11-24T19:17Z

## Event received 2026-11-24T19:18Z in the 11-21 session: eBoot #198 MERGED
- Merge commit c832742 on master at 11:18 PT (2026-11-24), same train as #203 and #202. Issue #194 closed 19:18:13Z (search read). Merged head and who merged: see the parents below / not read from the API by me.
- On master c832742: `python3 -B tools/board_memory_map.py --check` -> 24 findings, 24 known, 0 new, 0 stale (run by me in a detached checkout).
- NOT done by this session: branch deletion check, provenance comment, master CI after the merge. Do them in the next main run if the merger did not.
- Next on this line: one fix PR per open layout issue (#195 samd51, #196 x86, #197 powerpc, #199 small-flash ports), each removing its KNOWN entries; the multicore.c slot-bound issue; the qemu_arm64 recovery comment; optional size-0-with-address finding kind.
- This session is no longer subscribed to the PR.
Signed: av_grogu · 2026-11-24T19:20Z
