#!/bin/bash
# FIX5 cheaper answers: FIX3 + ovpT 1.5, ovpD inf vs FIX3 (CHL+defCap 320), SPRT max 600, EMUL=1, then sins; commit+push.
cd "$(dirname "$0")/.." || exit 1
EMUL=1 ENGINE=/home/user/engines/bv39-fix5.html BUILD_VER=39 node sprt.js runs/bv39/fix5-variants.json fix5 15 40600000 > runs/bv39/fix5.out 2>&1
python3 sins.py runs/sprt/fix5-*.jsonl >> runs/bv39/fix5.out 2>&1
git add -f runs/bv39/fix5.out runs/bv39/fix5-variants.json fixes/
git commit -qm "FIX5 cheaper answers vs FIX3: $(grep verdict runs/bv39/fix5.out)" && git push -q origin claude/a3-claude-line
echo "FIX5 DONE" >> runs/bv39/fix5.out
