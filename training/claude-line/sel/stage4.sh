#!/bin/bash
# League self-play for the look-ahead selector: 60 iterations x 200 games (EMUL=1, PFSP over CHL/ga9/ga7/adA/esb3),
# then ONE SPRT (greedy, T=0) vs CHL at the normal elixir rate, max 600 games. Commits + pushes. Resumable (state.json).
cd "$(dirname "$0")/.." || exit 1
python3 sel/train.py 60 200 runs/sel1 >> runs/sel1.log 2>&1
python3 - <<'PY'
import json; st = json.load(open("runs/sel1/state.json")); V = json.load(open("runs/polrec/variants.json"))
a = dict(V["CHL"]); a["SEL"] = {"T": 0, "w": st["w"]}; json.dump({"A": a, "B": V["CHL"]}, open("runs/bv39/sel1-variants.json", "w"))
PY
EMUL=1 ENGINE=/home/user/engines/bv39-sel.html BUILD_VER=39 node sprt.js runs/bv39/sel1-variants.json sel1 15 39600000 > runs/bv39/sel1.out 2>&1
python3 sins.py runs/sprt/sel1-*.jsonl >> runs/bv39/sel1.out 2>&1
git add -f runs/sel1/state.json runs/sel1/log.txt runs/bv39/sel1.out runs/bv39/sel1-variants.json
git commit -qm "League self-play selector (12k games, EMUL=1) vs CHL: $(grep verdict runs/bv39/sel1.out)" && git push -q origin claude/a3-claude-line
echo "STAGE4 DONE $(grep verdict runs/bv39/sel1.out)" >> runs/sel1.log
