#!/bin/bash
# the Berserker page in one go: berserker-page.sh <live build> <work folder>. Situations: zerk-scenes.js. Proposal: the four numbers below (hit-speed-berserker.py).
set -e; cd "$(dirname "$0")"; python3 zerk-variants.py "$1" "$2"; python3 hit-speed-berserker.py "$1" "$2/zkNEW.html" 72 1.85 1.5 1 179 .199
git show 5cb8b12:index.html > "$2/zkR1121.html" # Perfect: the real Nov 21 game
node zerk-film.js "$2"; python3 ../make-clips-page.py "$2" "$2/page"
