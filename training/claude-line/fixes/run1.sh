#!/bin/bash
# FIX1 punish window: CHL + punishAdv 2.5 vs CHL, SPRT max 600, EMUL=1, then sins; commit+push.
cd "$(dirname "$0")/.." || exit 1
EMUL=1 ENGINE=/home/user/engines/bv39-fix.html BUILD_VER=39 node sprt.js runs/bv39/fix1-variants.json fix1 15 40100000 > runs/bv39/fix1.out 2>&1
python3 sins.py runs/sprt/fix1-*.jsonl >> runs/bv39/fix1.out 2>&1
git add -f runs/bv39/fix1.out runs/bv39/fix1-variants.json fixes/
git commit -qm "FIX1 punish window (punishAdv 2.5) vs CHL: $(grep verdict runs/bv39/fix1.out)" && git push -q origin claude/a3-claude-line
echo "FIX1 DONE" >> runs/bv39/fix1.out
