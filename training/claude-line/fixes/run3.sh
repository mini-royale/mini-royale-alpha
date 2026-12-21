#!/bin/bash
# FIX3 defend in our half: CHL + defCap 320 vs CHL, SPRT max 600, EMUL=1, then sins; commit+push.
cd "$(dirname "$0")/.." || exit 1
EMUL=1 ENGINE=/home/user/engines/bv39-fix3.html BUILD_VER=39 node sprt.js runs/bv39/fix3-variants.json fix3 15 40300000 > runs/bv39/fix3.out 2>&1
python3 sins.py runs/sprt/fix3-*.jsonl >> runs/bv39/fix3.out 2>&1
git add -f runs/bv39/fix3.out runs/bv39/fix3-variants.json fixes/
git commit -qm "FIX3 defend in our half (defCap 320) vs CHL: $(grep verdict runs/bv39/fix3.out)" && git push -q origin claude/a3-claude-line
echo "FIX3 DONE" >> runs/bv39/fix3.out
