#!/bin/bash
# Unattended: evolution (GENS gens) then SPRT best-by-cumulative vs CHL on fresh seeds (max 600), commit+push.
cd "$(dirname "$0")/.." || exit 1
export EMUL=1 ENGINE=/home/user/engines/bv39-fair.html BUILD_VER=39
R=runs/evo1; node evo/ga39.js $R ${1:-20} 8
python3 -c "
import json; s = json.load(open('$R/state.json')); V = json.load(open('runs/polrec/variants.json'))
json.dump({'A': s['best'], 'B': V['CHL']}, open('runs/bv39/evo1-variants.json', 'w')); print(s['bestId'])" > $R/bestid.txt
node sprt.js runs/bv39/evo1-variants.json evo1 15 39950000 > runs/bv39/evo1.out 2>&1
git add -f $R/ga.log $R/bestid.txt runs/bv39/evo1.out runs/bv39/evo1-variants.json evo/
git commit -qm "Evolution on BV39 (EMUL=1) best $(cat $R/bestid.txt) vs CHL: $(grep verdict runs/bv39/evo1.out)" && git push -q origin claude/a3-claude-line
echo "EVO DONE $(grep verdict runs/bv39/evo1.out)" >> $R/ga.log
