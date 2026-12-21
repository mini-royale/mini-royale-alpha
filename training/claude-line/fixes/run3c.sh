#!/bin/bash
# FIX3 follow-up: defCap 320 on FRESH seeds (confirm), then defCap 300; SPRT max 600 each, EMUL=1; commit+push.
cd "$(dirname "$0")/.." || exit 1
export EMUL=1 ENGINE=/home/user/engines/bv39-fix3.html BUILD_VER=39
node sprt.js runs/bv39/fix3-variants.json fix3c 15 40400000 > runs/bv39/fix3c.out 2>&1
node sprt.js runs/bv39/fix3b-variants.json fix3b 15 40500000 > runs/bv39/fix3b.out 2>&1
git add -f runs/bv39/fix3c.out runs/bv39/fix3b.out runs/bv39/fix3b-variants.json fixes/run3c.sh
git commit -qm "FIX3 confirm (defCap 320 fresh seeds): $(grep verdict runs/bv39/fix3c.out); defCap 300: $(grep verdict runs/bv39/fix3b.out)" && git push -q origin claude/a3-claude-line
echo "FIX3C DONE" >> runs/bv39/fix3b.out
