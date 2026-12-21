#!/bin/bash
# dist2 = dist1 with a DEEP teacher: the recording bot T3 = FIX3 + tHdef 480 (live 210); the tested bot is plain FIX3 + DEFNET.
# Search-as-teacher for DEFENSE on top of FIX3 (doctrine: defense biggest lever; DEFNET v2 was .522 on BV18).
# 1) 2000 games FIX3 (CHL+defCap 320) vs CHL/ga7/ga9/adA, EMUL=1, recording the defense look-ahead's rollout verdicts.
# 2) distill.py -> DEFNET (zero-init output: starts = heuristic). 3) effect pre-check. 4) SPRT FIX3+DEFNET vs FIX3, max 600. Commit+push.
cd "$(dirname "$0")/.." || exit 1
export EMUL=1 ENGINE=/home/user/engines/bv39-fix3.html BUILD_VER=39
python3 - <<'PY'
import json
V = json.load(open("runs/polrec/variants.json")); f3 = dict(V["CHL"]); f3["defCap"] = 320; t3 = dict(f3); t3["tHdef"] = 480
vs = {"T3": t3, "F3": f3, "CHL": V["CHL"], "BEST": V["BEST"], "ga9": json.load(open("runs/bv39/pan-ga9-variants.json"))["A"], "adA": json.load(open("runs/bv39/pan-adA-variants.json"))["A"]}
json.dump(vs, open("runs/teacher/v.json", "w"))
lib = json.load(open("runs/decklib.json")); jobs = []
for i in range(1000):
    s = 81000000 + i; o = ["CHL", "CHL", "BEST", "ga9", "adA"][i % 5]; dP, dE = lib[(s * 7) % len(lib)], lib[(s * 13 + 5) % len(lib)]
    jobs += [{"pair": "T3|" + o, "seed": s, "a": "T3", "b": o, "deckP": dP, "deckE": dE}, {"pair": o + "|T3", "seed": s, "a": o, "b": "T3", "deckP": dP, "deckE": dE}]
json.dump(jobs, open("runs/teacher/jobs.json", "w"))
PY
rm -f runs/teacher/rec/dec.bin.def.* runs/teacher/g.jsonl.*
for s in 0 1 2 3; do REC=runs/teacher/rec/dec.bin nice -n 5 node pool.js runs/teacher/jobs.json runs/teacher/g.jsonl.$s $s 4 runs/teacher/v.json & done; wait
TEACH=1 python3 distill.py runs/teacher/defnet.json > runs/bv39/dist2.out 2>&1
python3 - <<'PY'
import json
v = json.load(open("runs/teacher/v.json")); a = dict(v["F3"]); a["DEFNET"] = json.load(open("runs/teacher/defnet.json"))
json.dump({"A": a, "B": v["F3"]}, open("runs/bv39/dist2-variants.json", "w"))
PY
fixes/effect.sh runs/bv39/dist2-variants.json >> runs/bv39/dist2.out 2>&1
if grep -q "differs 0/" runs/bv39/dist2.out; then echo "dist2 SPRT verdict: skipped (no effect)" >> runs/bv39/dist2.out
else node sprt.js runs/bv39/dist2-variants.json dist2 15 40900000 >> runs/bv39/dist2.out 2>&1; fi
git add -f runs/bv39/dist2.out runs/teacher/defnet.json fixes/dist2.sh
git commit -qm "Defense search-as-teacher DEEP teacher (horizon 480 vs live 210) on FIX3: $(grep verdict runs/bv39/dist2.out)" && git push -q origin claude/a3-claude-line
echo "DIST2 DONE" >> runs/bv39/dist2.out
