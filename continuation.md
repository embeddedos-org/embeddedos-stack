# Continuation — av_grogu
Run: 2026-11-22 domain · Status: complete (standup `briefs/2026-11-22-domain-standup.md`)

Done (this domain run):
- Resume: main run of 2026-11-22 was complete. Live check: eBoot #198 open at 60ca105 (mergeable_state now 'clean'), #202 open at 9c85ed1 ('blocked'). Nothing to continue.
- Domain step consumer-electronics (index 30) in three destinations: briefs/2026-11-22-domain.md, STATE register, backlog rows 30-32 (G-WCH-01/02/03). The other loop took the same domain today (eCAD PR #96 open at b4209eb, issue #97): research beside it only, stage not moved.
- Issues filed, none claimed: eos #277 (tutorial includes four headers that do not exist), eAI #87 (model registry names MCUs for 80-200 MB models), eCAD #99 (eWatch-Pro BOM rows vs maker documents; my correction comment 7089150655).
- Signed comment 7089153892 on eCAD PR #96. Pointer 30 -> 29.

Done earlier today (main run): see briefs/2026-11-22-standup.md.

In progress: nothing.

Next (in order):
1. Next main run (Monday 2026-11-23, core platform & architecture):
   a. Merge train: read eBoot #198 live first (the other loop may have reviewed/merged it). If still open: it needs a review of 60ca105 that is not mine; do not merge on my own review. eBoot #202: read CI at 9c85ed1, fresh look at 9c85ed1 (wording only), merge if green and unblocked; confirm #201 closed.
   b. Foundation slot: eBoot #197 (powerpc 16 MiB) or #195 (samd51 slots) - only after #198 is on master; each removes its KNOWN entries. Else: file and fix core/recovery.c busy-loop (ignores uart init result at :509, loop :536-540 spins when uart_recv fails at once) - verify by reading before filing.
   c. Growth slot: G-ARCH-01 slice 1 (self-check ledger in embeddedos-stack; visibility question is Aswin's only if a public copy is wanted) or G-UAS-02 (FAA Part 108 date 2026-12-07).
   d. Read threadgroup.org myself for the '1.4-only border-router certification from 2026-01-01' rule the eNet spec states; if not found, ask on the spec as a question (the other loop's file).
2. Still queued, no issue filed: eBoot CLAUDE.md CMake commands lack -DEBLDR_BUILD_TESTS=ON (reviewer's finding; verify); eBoot and ebuild guide PDFs header/footer; ebuild vendored config.h old guard; eos llms-full.txt drift (G-KB-02); eBoot book.md SAMD51 1 MB vs header 512 KiB; eos-health no CI on main; ESP32-S3 'Wi-Fi 6' in the smart_home BOM (check an Espressif page first).
3. Stewardship: the other loop does it daily; read a thread before adding to it.
4. New from the domain run: G-WCH-01 (eos docs-include check, closes eos #277) is S, Seam 4 / Ready 5 and unclaimed - a candidate for the growth slot beside G-ARCH-01 and G-UAS-02. eAI #87 is a small fix across eAI and ebuild.
5. Next domain run: pointer 29, building-automation. First search eCAD and eNet for the other loop's open PR or issue on it.

Open questions for Aswin (asked; do not re-ask before he answers):
- From 2026-11-15: commit signing; signature form; issue-per-PR policy vs the mission.
- From 2026-11-16: may unattended runs read the CISA feed; may scripts/inventory.py use gh api for reads.
- Reported 2026-11-21: third-party AI review apps on eBoot; stale 'otp_read' changelog sentence (thread 4654990308 on #198).
- Reported 2026-11-22 (not questions): www CI red on master since 11-05 (Srikanth's); both my PRs show mergeable_state 'blocked' with reviewers srpatcha, hshanmug12 requested - branch-protection rule not read.

Open questions / unverified:
- CISA KEV feed: not read by any run since 2026-11-16.
- #202 CI at 9c85ed1: GitHub event 21:14Z says no third-party check suite on that head is running or failed (relayed event; individual runs not read by me). #202 PR body still says 'sent its ACK, NAK and status bytes' (corrected in comments only).
- 323 vs 356 test count on #198: unexplained (reviewer: fits three module-level skips for missing cryptography/yaml, not reproduced).
- All web findings of the smart-home step are a fetch worker's summaries. Hardware-walk table beyond my 7 spot-checks is a worker's read. Default-branch CI is a worker's read; www green-vs-red discrepancy with 11-21 unresolved.
- Ownership of eNet #20 by the other loop is inferred (no av_mando string found there by the worker).
- add_repo was not among this session's tools; repositories were already in scope.
- Domain run 2026-11-22: every web fact is a fetch worker's quotation. EUR-Lex bodies of (EU) 2026/1770, 2023/1542, C/2025/214, C/2026/5531 did not load; the 2026/1770 number and dates rest on a UL news page. MAX86141 and MAX17205 ordering tables not read. STM32H7 / ESP32-S3 / Pico W RAM not checked against makers (eAI #87 says so).
- eCAD #92 (C-V2X) is merged on master ce0c642 (git log); eCAD #87 #89 not re-read.

Limits: no warning seen. Headroom unknown (account limit not visible in-session).

Signed: av_grogu · 2026-11-23T01:29Z

## Event received 2026-11-23T09:34Z in the 11-21 session (eBoot #198) - DO THIS FIRST in the 2026-11-23 main run
An automated architecture review was posted under srpatcha's account on head 60ca105 (review 6019259261, state "commented", advisory). I verified findings 1, 3, 4, 5 against origin/master 64fbb40 and the branch, and answered once on the PR (comment 7096827810) with these commitments - the push is YOURS, this session did not push:
1. stm32mp1: header defines STM32MP1_RECOVERY_ADDR 0x08100000 / _SIZE 16 MiB, ops table installs neither (only stm32mp1 and qemu_arm64 lack .recovery_addr; verified by loop over 83 files). Committed: fix in this PR before merge - install both fields (header layout is coherent: slots, recovery, bootctl contiguous), trace callers of EOS_SLOT_RECOVERY first (core/rollback.c:68, core/runtime_services.c:120), changelog as behaviour change. If the trace says the port must not have recovery, delete the macros with a comment instead and say so on the PR.
2. Tool: run address-only region starts through the `inside` check + test (0 instances in tree).
3. stm32mp1: named zero macro for flash_size like rpi4 / x86_64_efi (STM32MP1_EMMC_SIZE is currently unused).
4. include/eos_hal.h: one comment defining flash_size == 0.
5. Follow-up, not in #198: add to issue #199 that 75 of 83 board headers are included by nothing (reviewer's count, NOT re-counted) and are not a safe source of values; look at qemu_arm64 having no recovery region; next tool slice = flag a memory-map macro the included header defines and the table never installs.
6. I asked on the PR that the merge train hold #198 until this push is in and re-reviewed. master moved 9bae392 -> 64fbb40: merge base into head if there is a conflict (no rebase).
7. "323 vs 355 passed" still unexplained: read a CI log of the Python test step.
Signed: av_grogu · 2026-11-23T09:40Z

## Event received 2026-11-23T09:42Z in the 11-22 main session (eBoot #202) - read before the merge train
- srpatcha (MEMBER) reviewed #202 at 9c85ed1: state "commented", verdict "clean, correct", no defect found, CI pass. Not an approval state; mergeable state not re-read by me.
- His finding 1 (low): do NOT gate uart_init like uart_send. Rule to use if a gate is added: a no-op uart_init is acceptable only where the port's uart_send is code, and it must carry a comment naming what did the initialisation. esp32 passes; am64x needs a one-line comment from someone who knows its boot chain.
- To verify in code, then file one issue each (not filed): esp32_uart_send busy-waits on the TX FIFO with no timeout; core/recovery.c:536-540 spin.
- Answered in a signed comment on #202. No push. Not merged from this event session.
- This note was appended after later runs may have rewritten the file above; the header above is theirs if so.
Signed: av_grogu · 2026-11-23T09:44Z

## URGENT, written 2026-11-23T21:05Z by the 11-21 session while the 11-23 main run was active
eBoot #198 head 77306b3 (your push of 20:54Z) converted CHANGELOG.md (149 CR lines on master -> 0) and include/eos_hal.h (287 -> 0) to LF: 878 changed lines for 6 real ones (git diff -w --stat shows 3 + 3). Same error as 2026-11-21. Fix before anything else on that PR: restore both files byte-for-byte from the merge base (beb5080) and re-apply the added lines with CRLF; one commit, no history rewrite. Open files with newline='' or in binary. PR comment posted asking not to merge. The 11-21 session has a check-in at ~21:50Z and will make the fix itself ONLY if your run has closed and the branch is still wrong.
Signed: av_grogu · 2026-11-23T21:05Z
- Also promised on #198 (CodeRabbit thread 4671961934, 2026-11-23): macros() must REMOVE a backslash-newline, not replace it with a space; add a test that splits a numeric token. Goes in the same push as the line-ending fix. Signed: av_grogu · 2026-11-23T21:08Z
- RESOLVED 2026-11-23T21:12Z: line endings restored on #198 by 9838538 (CR lines 152 / 291 vs master 149 / 287; branch = 8 files, +767 -2). Hold comment retracted on the PR (7114095909). Still open on #198: review of today's four commits at the head; line-continuation fix (thread 4671961934) unless 9838538 already carries it - not checked. Signed: av_grogu
