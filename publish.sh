#!/usr/bin/env bash
# Puts a day's videos on their own branch (media-YYYY-MM-DD) so each gets a permanent public
# download URL on raw.githubusercontent.com (Buffer needs a public URL).
# Also deletes media branches older than 7 days so the repo stays small.
# Usage: bash publish.sh YYYY-MM-DD [BRANCH]
# If pushing media-YYYY-MM-DD is refused, rerun with BRANCH = the branch this session is allowed to push
# (git branch --show-current); its raw URLs work the same.
set -euo pipefail
DAY="$1"; REPO="spetland/jarvis-shorts"; BR="${2:-media-$DAY}"
ROOT="$(cd "$(dirname "$0")" && pwd)"; WT="$(mktemp -d)"
cd "$ROOT"
git worktree add --detach "$WT" >/dev/null 2>&1
(
  cd "$WT"
  git checkout -q --orphan "pubtmp-$$"
  git rm -rqf . >/dev/null 2>&1 || true
  cp "$ROOT"/out/"$DAY"/*.mp4 .
  git add *.mp4
  git -c user.name="Jarvis" -c user.email="jarvis@users.noreply.github.com" commit -qm "Shorts for $DAY"
  git push -q -f origin "HEAD:refs/heads/$BR" || { echo "PUSH FAILED for branch $BR" >&2; exit 1; }
)
git worktree remove --force "$WT"
git branch -D "pubtmp-$$" >/dev/null 2>&1 || true

# prune media branches older than 7 days
CUTOFF=$(date -d "7 days ago" +%F)
for b in $(git ls-remote --heads origin 'media-*' | sed 's#.*refs/heads/##'); do
  d="${b#media-}"; if [[ "$d" < "$CUTOFF" ]]; then git push -q origin --delete "$b" && echo "pruned $b" || true; fi
done

for f in out/"$DAY"/*.mp4; do
  U="https://raw.githubusercontent.com/$REPO/$BR/$(basename "$f")"
  for k in 1 2 3 4 5 6; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -r 0-0 "$U"); [[ "$code" == 20* ]] && break; sleep 10
  done
  [[ "$code" == 20* ]] || { echo "URL NOT REACHABLE ($code): $U" >&2; exit 1; }
  echo "$U"
done
