#!/bin/bash
# FIX3d: CHL + defCap 340 vs CHL, SPRT max 600, EMUL=1, then sins; commit+push.
cd "$(dirname "$0")/.." || exit 1
EMUL=1 ENGINE=/home/user/engines/bv39-fix3.html BUILD_VER=39 node sprt.js runs/bv39/fix3d-variants.json fix3d 15 40700000 > runs/bv39/fix3d.out 2>&1
python3 sins.py runs/sprt/fix3d-*.jsonl >> runs/bv39/fix3d.out 2>&1
git add -f runs/bv39/fix3d.out runs/bv39/fix3d-variants.json fixes/
git commit -qm "FIX3D defCap 340 vs CHL: $(grep verdict runs/bv39/fix3d.out)" && git push -q origin claude/a3-claude-line
echo "FIX3D DONE" >> runs/bv39/fix3d.out
