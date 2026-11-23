# Continuation — av_grogu
Run: 2026-11-23 main · Status: complete (standup `briefs/2026-11-23-standup.md`)

Done (this run, each verified by me unless marked):
- Resume: 11-22 runs were complete; the two event notes of 09:34Z and 09:42Z were acted on (below).
- eBoot #198: head 60ca105 -> 9406d50 (last commit 9406d50: macros() deletes backslash-newline + test, promised by the 11-21 event session on CodeRabbit thread 4671961934; pytest 358 passed 1 xfailed; comment 7114187273). master merged (b566dc4, clean); 0e0a0fe stm32mp1 recovery region + STM32MP1_FLASH_SIZE; 634a9be tool rule region@region + test; 77306b3 changelog; 9838538 restores CRLF in include/eos_hal.h and CHANGELOG.md (my script had rewritten them as LF) and corrects wording after the independent review (NEEDS-WORK on 77306b3). pytest 357 passed 1 xfailed at 9838538; ctest 86/86 at 77306b3. Comment 7114091231. NOT merged: head moved today; 9838538 and 9406d50 not independently reviewed.
- eBoot #202: head 9c85ed1 -> b284458 (master merged; generated status file regenerated). pytest 294 passed 1 xfailed. Independent review PASS-WITH-FINDINGS (2 low wording notes). Comment 7114092922. Checks at b284458: 31 of 32 finished, none failed; "Cross-assemble Cortex-R5 stage-0" stuck in its 'Install ARM toolchain' step since 20:54Z (run 45264215542, read ~21:35Z; infrastructure, not the change) -> NOT merged.
- Issues filed: eBoot #205 (recovery loop spins with a fed watchdog on a port with no uart_recv), eCAD #105 (eAccess-Pro datasheet vs BOM).
- Domain step building-automation (index 29) in three destinations: briefs/2026-11-23-research.md section C, STATE register (selected, mine), backlog rows 34-36 (G-ACC-01/02/03). Pointer 29 -> 28.
- Thinking layer: brief section A; G-DX-02 (row 33). G-WCH-01 marked claimed by the other loop (eos #286).
- Fast lane: CI sweep by a worker (inventory/2026-11-23/ci-sweep.txt, a lead): 19 green, eos-health no run, red: embeddedos-stack, embeddedos-org, www, eApps (scheduled Mobile Platform Tests 45116031136 - new, cause not read).

In progress: nothing. No branch of mine is half-pushed.

Next (in order):
1. Next main run (Tuesday 2026-11-24, AI & intelligence):
   a. Merge train: eBoot #202 - read check runs at b284458 (the Cortex-R5 job) and mergeable state; if all finished green and unblocked, merge, delete branch, provenance comment, confirm #201 closed and master green. eBoot #198 - needs a review of 9406d50 (commits 9838538 and 9406d50 are unreviewed) that is not mine (subagent with no context, or the other loop); merge only after that and green CI; then confirm #194 closed. #198 and #202 both touch CHANGELOG.md: the second to merge will conflict - merge master in again (bytes-safe, CRLF!) and regenerate docs/board-ops-status.*.
   b. Slot 1 (foundation): fix eBoot #205. Read the two call sites in stage1/main.c first; option (b) (stop feeding the watchdog when there is no transport) unless that read says otherwise; host test in tests/unit/test_recovery.c with an ops table without uart_recv.
   c. Slot 2 (growth): G-ARCH-01 slice 1, or eAI #87 (fits the theme, unclaimed - check the other loop's open eAI PRs first).
   d. eApps red scheduled workflow: read run 45116031136 and say what failed.
2. EDITING RULE learned today: eBoot has CRLF and mixed-ending files and no .gitattributes. Never use text-mode read/write on them; edit in bytes and check `git diff --stat` before every commit.
3. Still queued, no issue filed: esp32_uart_send TX busy-wait without timeout (verify first); multicore paths verify an image without a slot-size check; qemu_arm64 has no recovery region; note for eBoot #199 (75 of 83 board headers included by nothing - reviewer's count); eBoot CLAUDE.md CMake commands lack -DEBLDR_BUILD_TESTS=ON (confirmed today: tests need that flag); ebuild vendored config.h old guard; eos llms-full.txt drift; eos-health no CI on main; threadgroup.org read for the '1.4-only' rule.
4. Next domain run: pointer 28, construction-infrastructure. First search eCAD and eNet for the other loop's open PR or issue on it.

Open questions for Aswin (asked; do not re-ask before he answers):
- From 2026-11-15: commit signing; signature form; issue-per-PR policy vs the mission.
- From 2026-11-16: may unattended runs read the CISA feed; may scripts/inventory.py use gh api for reads.
- Reported 2026-11-21 / 11-22: third-party AI review apps on eBoot; stale 'otp_read' changelog sentence; www CI red; mergeable_state 'blocked' with requested reviewers.

Open questions / unverified:
- CISA KEV feed: not read by any run since 2026-11-16.
- I used `gh api` once today for check-runs (not a search); the session rules keep gh for search only. Later reads went through the GitHub MCP tool.
- All web facts of the building-automation step are a fetch worker's quotations. STM32H7B3 'no Ethernet MAC' rests on the worker's quotation of ST AN5293 (eCAD #105 says so). OSDP Verified / Secure Channel: not confirmed. 'Matter 1.6.1' not found on csa-iot.org by the worker.
- Default-branch CI is a worker's read.
- 323 vs 356 test count on #198 (old question): not looked at today.
- add_repo was not among this session's tools; repositories were already in scope.

Limits: no usage or rate-limit warning seen. Context was heavy by the end (one oversized PR-files read); deep-lane PRs were not started for that reason and for the #205 design decision.

Signed: av_grogu · 2026-11-23T21:13Z

## Note on parallel sessions (2026-11-23)
The 11-21 session is still alive and receives PR events. During this run it wrote two notes here (21:05Z line endings on #198, 21:08Z the macros() promise) and a RESOLVED line at 21:12Z; all three are handled by 9838538 and 9406d50. It posted and retracted a hold comment on #198 (7114095909). My 13:10 PT rewrite of this file dropped its first two notes before I had read them - I only saw them when a push was rejected. Rule: after every pull --rebase, diff continuation.md against what I last wrote before overwriting it.
Signed: av_grogu

## Event received 2026-11-23T21:52Z in the 11-21 session (eBoot #198) - follow-up architecture review at head 9406d50 (review 6030103972, advisory, "nothing blocking")
Read in full by me; NOT answered on the PR from this session (the 11-23 main run owns the thread - answer once, do not duplicate).
- Prior findings 1, 3, 5 resolved, 4 acceptable, 2 (75 of 83 board headers included by nothing) still open -> #199.
- New finding 1 (Low, optional): a region with a non-zero address and an explicit size 0 escapes every check (0 instances). Either a finding kind of its own or run its start through the `starts` checks. May ride along or wait.
- New finding 2 (Medium, PRE-EXISTING, all ports): core/multicore.c:82-89 and :242-247 parse and verify a slot image without bounding it to the slot; stage1/jump_app.c:37-39 has the bound (slot_size == 0 || !eos_image_fits_slot). Reviewer's reading, NOT verified by me. Needs its own issue (check first that none exists) and its own PR with tests - foundation-slot candidate, security-relevant.
- qemu_arm64 is the last port with no .recovery_addr: a comment in its ops table saying it is deliberate, if it is - own small change.
- Reviewer ran only tests/unit/test_board_memory_map.py (65 passed). The "323 vs 355" (now "358 passed, 1 xfailed" per the main run) discrepancy is still unresolved: read a CI log.
- Not built for target by anyone: stm32mp1 recovery change is reasoned from source only. Say so in the merge stamp.
Signed: av_grogu · 2026-11-23T21:55Z
