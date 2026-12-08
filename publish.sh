#!/usr/bin/env bash
# Puts a day's videos on their own branch (media-YYYY-MM-DD) so each gets a permanent public
# download URL on raw.githubusercontent.com (Buffer needs a public URL).
# Also deletes media branches older than 7 days so the repo stays small.
# Usage: bash publish.sh YYYY-MM-DD
set -euo pipefail
DAY="$1"; REPO="spetland/jarvis-shorts"; BR="media-$DAY"
ROOT="$(cd "$(dirname "$0")" && pwd)"; WT="$(mktemp -d)"
cd "$ROOT"
git worktree add --detach "$WT" >/dev/null 2>&1
(
  cd "$WT"
  git checkout -q --orphan "$BR"
  git rm -rqf . >/dev/null 2>&1 || true
  cp "$ROOT"/out/"$DAY"/*.mp4 .
  git add *.mp4
  git -c user.name="Jarvis" -c user.email="jarvis@users.noreply.github.com" commit -qm "Shorts for $DAY"
  git push -q -f origin "$BR" 2>&1 | grep -v "^remote:" || true
)
git worktree remove --force "$WT"
git branch -D "$BR" >/dev/null 2>&1 || true

# prune media branches older than 7 days
CUTOFF=$(date -d "7 days ago" +%F)
for b in $(git ls-remote --heads origin 'media-*' | sed 's#.*refs/heads/##'); do
  d="${b#media-}"; [[ "$d" < "$CUTOFF" ]] && git push -q origin --delete "$b" && echo "pruned $b"
done

for f in out/"$DAY"/*.mp4; do
  echo "https://raw.githubusercontent.com/$REPO/$BR/$(basename "$f")"
done
