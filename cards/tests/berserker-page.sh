#!/bin/bash
# whole Berserker page in one go: berserker-page.sh <live build> <work folder>. Edit zerk-variants.py (versions) or zerk-scenes.js (situations) first; only clips whose version or situation changed are filmed again.
set -e; cd "$(dirname "$0")"; B=$1; S=$2; mkdir -p "$S/clips"; python3 zerk-variants.py "$B" "$S"
for v in O N LIVE A D W H1 H3; do node zerk-scene-stats.js "$S/zk$v.html" > "$S/sc$v.json" & node hits-back.js "$S/zk$v.html" > "$S/hb$v.txt" & node zerk-push.js "$S/zk$v.html" > "$S/pu$v.txt" & wait; done
node zerk-film.js "$S"; python3 ../make-clips-page.py "$S/clips" "$S/page"
