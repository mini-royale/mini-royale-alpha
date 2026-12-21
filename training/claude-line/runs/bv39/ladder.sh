#!/bin/bash
# Owner idea 12-21: fill tier levels with real archived bots of graded strength instead of handicaps.
# After stage4: every archived bot vs CHL (current Champion brain) at EMUL=1, up to 200 games each (SPRT may stop early). Commits + pushes.
cd "$(dirname "$0")/../.." || exit 1
while ! grep -q "STAGE4 DONE" runs/sel1.log; do sleep 120; done
python3 - <<'PY'
import json
V = json.load(open("runs/polrec/variants.json"))
json.dump({"A": V["BEST"], "B": V["CHL"]}, open("runs/bv39/lad-ga7-variants.json", "w"))
for n in ["ga9", "adA", "adB", "esb3", "gradfx"]:
    d = json.load(open(f"runs/bv39/pan-{n}-variants.json")); d["B"] = V["CHL"]; json.dump(d, open(f"runs/bv39/lad-{n}-variants.json", "w"))
PY
: > runs/bv39/ladder.out
for n in ga7 ga9 adA adB esb3 gradfx; do
  EMUL=1 ENGINE=/home/user/engines/bv39-fair.html BUILD_VER=39 node sprt.js runs/bv39/lad-$n-variants.json lad-$n 5 39700000 | tail -1 >> runs/bv39/ladder.out
done
git add -f runs/bv39/ladder.out runs/bv39/ladder.sh
git commit -qm "Level ladder at EMUL=1: archived bots vs CHL" && git push -q origin claude/a3-claude-line
echo "LADDER DONE" >> runs/sel1.log
