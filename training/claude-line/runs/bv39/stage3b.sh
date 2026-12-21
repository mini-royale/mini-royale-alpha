#!/bin/bash
# LOOP 3b unattended: CHL + net-suggested plays verified by fair look-ahead (top-3, horizon 150, margin 120) vs CHL; one SPRT, max 600; commit+push.
cd "$(dirname "$0")/../.." || exit 1
ENGINE=/home/user/engines/bv39-pol.html BUILD_VER=39 node sprt.js runs/bv39/ns4-variants.json ns4 15 39500000 > runs/bv39/ns4.out 2>&1
python3 sins.py runs/sprt/ns4-*.jsonl >> runs/bv39/ns4.out 2>&1
git add -f runs/bv39/ns4.out runs/bv39/ns4-variants.json runs/bv39/stage3b.sh policy/mkpol.py
git commit -qm "LOOP 3b: net-suggested search-verified plays vs CHL: $(grep verdict runs/bv39/ns4.out)" && git push -q origin claude/a3-claude-line
echo "STAGE3B $(grep verdict runs/bv39/ns4.out)"
