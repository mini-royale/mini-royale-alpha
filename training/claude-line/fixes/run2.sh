#!/bin/bash
# FIX2 back splits: CHL + splitEl 7, splitY 150 vs CHL, SPRT max 600, EMUL=1, then sins; commit+push.
while ! grep -q "FIX1 DONE" runs/bv39/fix1.out 2>/dev/null; do sleep 60; done
cd "$(dirname "$0")/.." || exit 1
EMUL=1 ENGINE=/home/user/engines/bv39-fix2.html BUILD_VER=39 node sprt.js runs/bv39/fix2-variants.json fix2 15 40200000 > runs/bv39/fix2.out 2>&1
python3 sins.py runs/sprt/fix2-*.jsonl >> runs/bv39/fix2.out 2>&1
git add -f runs/bv39/fix2.out runs/bv39/fix2-variants.json fixes/
git commit -qm "FIX2 back splits (splitEl 7, splitY 150) vs CHL: $(grep verdict runs/bv39/fix2.out)" && git push -q origin claude/a3-claude-line
echo "FIX2 DONE" >> runs/bv39/fix2.out
