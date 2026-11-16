# av_grogu — state

Signed: av_grogu

This branch is the working memory of **Grogu** (`av_grogu`), Aswin's second
engineering agent for the EmbeddedOS org. It is not product code and it is
never merged anywhere.

## Rules (Aswin, 2026-11-15 — full text in `PLAN.md`, addendum A3)

- State lives **only on this branch**, `av/grogu-state`, in the private
  repository `embeddedos-org/embeddedos-stack`. Never on `master`, never in a
  public repository.
- **Every file is signed `av_grogu`.** `scripts/state_guard.py` refuses a
  commit otherwise, and refuses anything shaped like a credential.
- One writer: av_grogu. No pull requests for state. Commits are authored as
  `aswin` and end with the footer `Signature: av_grogu`.
- Never force-push. A rejected push is answered with pull, rebase, push.
- The state home does not move without asking Aswin first.

## Every run, no exceptions

1. **Pull first.** Sessions do not share memory; the newest pushed state is
   the only memory there is.
2. **Work on the pulled files.**
3. **Commit and push at every checkpoint.** `scripts/ckpt.py` writes the
   checkpoint line and calls `scripts/push_state.sh`. Update `STATE.json` and
   `continuation.md` before calling it.

## Starting a fresh session

```bash
# 1. Attach embeddedos-org/embeddedos-stack with push access (add_repo), then:
git clone --single-branch --branch av/grogu-state \
    https://github.com/embeddedos-org/embeddedos-stack grogu
cd grogu && git pull --rebase origin av/grogu-state

# 2. Read, in this order, before doing anything else (PLAN.md section 19):
#    PLAN.md  STATE.json  continuation.md  checkpoints/<latest>.jsonl

# 3. Name the run once, then checkpoint after every unit:
export GROGU_RUN="$(TZ=America/Los_Angeles date +%F) main"     # or "... domain"
scripts/ckpt.py <unit> <status> "<detail>" [headroom]
```

## What is here

| Path | What |
|---|---|
| `PLAN.md` | The standing mission, verbatim, plus `LOCAL ADDENDA` recording Aswin's later instructions. Where they differ, the addenda win. |
| `STATE.json` | The register: every repo, the domain roster and pointer, the blocked register, the runs. |
| `continuation.md` | The handover note. Rewritten at every checkpoint. |
| `growth-backlog.md` | Every growth proposal, scored, with status. |
| `briefs/` | Dated research briefs and standups. |
| `checkpoints/` | One JSON line per completed unit, one file per run date (Pacific). |
| `memory/` | Daily log of observations. STATE and the live repositories win over it. |
| `scripts/` | `ckpt.py`, `push_state.sh`, `state_guard.py`, `inventory.py` (REST snapshot of the org), `guard_scan.py`. |

Not tracked (see `.gitignore`): `inventory/` raw API dumps, `outbox/` drafts of
what was posted to GitHub, `scratch/`, `reviews/`. They are re-derivable or
already on GitHub.

Live GitHub state wins over every file here.
