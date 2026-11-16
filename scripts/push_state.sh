#!/usr/bin/env bash
# Signed: av_grogu
#
# Commit everything in the state directory and push it to the state branch.
#   scripts/push_state.sh "<commit subject>"
#
# Rules this script enforces (Aswin, 2026-11-15, recorded in PLAN.md A3):
#   - state lives only on the branch named below, never on master;
#   - every file is signed av_grogu (scripts/state_guard.py refuses otherwise);
#   - commits are authored as aswin and end with "Signature: av_grogu";
#   - no pull request, no force-push: if the push is rejected, rebase onto
#     the remote branch and push again.
set -euo pipefail
cd "$(dirname "$0")/.."
BRANCH="av/grogu-state"
SUBJECT="${1:?usage: push_state.sh \"<commit subject>\"}"

# symbolic-ref, not rev-parse: it also answers on a branch with no commit yet.
current="$(git symbolic-ref --short HEAD)"
if [ "$current" != "$BRANCH" ]; then
    echo "push_state: on '$current', not '$BRANCH' - refusing to commit state here" >&2
    exit 2
fi

python3 scripts/state_guard.py

git add -A
if git diff --cached --quiet; then
    echo "push_state: nothing new to commit"
else
    git -c user.name="aswin" -c user.email="Aswin-V@users.noreply.github.com" \
        -c commit.gpgsign=false commit -q -m "$SUBJECT" -m "Signature: av_grogu"
fi

for attempt in 1 2 3; do
    if git push -q origin "$BRANCH"; then
        echo "push_state: $BRANCH is at $(git rev-parse HEAD)"
        exit 0
    fi
    echo "push_state: push rejected (attempt $attempt) - rebasing onto origin/$BRANCH" >&2
    git -c user.name="aswin" -c user.email="Aswin-V@users.noreply.github.com" \
        -c commit.gpgsign=false pull -q --rebase origin "$BRANCH"
done
echo "push_state: still rejected after 3 attempts. The state is committed locally and NOT pushed." >&2
exit 1
