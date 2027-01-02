#!/usr/bin/env bash
# bash host.sh SLUG YYYY-MM-DD  -> puts the upload file and thumbnail on branch media-DATE-film and prints their public links (removed after 7 days by publish.sh)
set -euo pipefail; S="$1"; D="$2"; R="$(cd "$(dirname "$0")/../.." && pwd)"; U="$R/longform/work/$S/up"; B="media-$D-film"; T="$(mktemp -d)"
cp "$U/film_upload.mp4" "$T/$S.mp4"; cp "$U/thumbnail.jpg" "$T/$S.jpg"; cd "$T"; git init -q; git checkout -q -b "$B"; git add .; git -c user.name=Jarvis -c user.email=jarvis@users.noreply.github.com commit -qm "Film $D"; git remote add o "$(git -C "$R" remote get-url origin)"
for k in 1 2 3 4; do git push -q -f o "$B" && break || sleep $((k*4)); done
for f in "$S.mp4" "$S.jpg"; do L="https://raw.githubusercontent.com/spetland/jarvis-shorts/$B/$f"; n=$(stat -c %s "$f"); for k in $(seq 12); do h=$(curl -sIL "$L" | tr -d '\r' | awk 'tolower($1)=="content-length:"{x=$2}END{print x}'); [ "$h" = "$n" ] && break; sleep 5; done; [ "$h" = "$n" ] && echo "$L" || { echo "HOSTED FILE WRONG SIZE: $L ($h, wanted $n)"; exit 1; }; done; rm -rf "$T"
