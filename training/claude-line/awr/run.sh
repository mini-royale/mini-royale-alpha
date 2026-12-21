#!/bin/bash
# Self-play AWR for the policy net (owner 12-21: learn to WIN, not copy). Warm start net4 (copy of CHL, 0.467/120 vs CHL alone).
# v2 (v1 T=1/beta .5/LR 3e-4 degraded .383->.315 in 1 gen): T .5, beta 1, LR 1e-4, 1 epoch, L2 tether 1.0 to the warm start.
# Per generation: 400 games, learner (POL_T exploration) vs CHL 50% / ga7 25% / previous gen 25%, both seats, EMUL=1, recorded;
# then train the learner's own samples weighted exp((win - V)/.5), warm start, 2 epochs, LR 3e-4. Check vs CHL (greedy, 120 g) every 5 gens.
# End: SPRT greedy learner vs CHL, max 600. Resumable by generation. Usage: awr/run.sh NGEN
cd "$(dirname "$0")/.." || exit 1
N=${1:-20}; R=runs/awr; mkdir -p $R; LOG=$R/log.txt
export EMUL=1 ENGINE=/home/user/engines/bv39-pol.html BUILD_VER=39 POLQT=30
[ -f $R/net0.pt ] || cp runs/polrec/net4.pt $R/net0.pt
mkv(){ python3 policy/export.py $1 runs/polrec/variants.json $R/tmp.json >/dev/null; python3 - "$R" "$2" "$3" <<'PY'
import json, sys
R, k, prev = sys.argv[1], int(sys.argv[2]), sys.argv[3]
V = json.load(open("runs/polrec/variants.json")); a = json.load(open(R + "/tmp.json"))["A"]; a["POL_COMMIT"] = 1
L = dict(a); L["POL_T"] = 0.5; G = dict(a)
out = {"POL": L, "GRD": G, "CHL": V["CHL"], "BEST": V["BEST"]}
if prev != "-": json.dump(out, open(R + "/v.json", "w")); p = json.load(open(R + "/vprev.json"))["GRD"]; out["PREV"] = p
else: out["PREV"] = G
json.dump(out, open(R + "/v.json", "w"))
jobs = []
lib = json.load(open("runs/decklib.json"))
for i in range(200):
    s = 60000000 + k * 1000 + i; foe = "CHL" if i % 4 < 2 else ("BEST" if i % 4 == 2 else "PREV")
    dP, dE = lib[(s * 7) % len(lib)], lib[(s * 13 + 5) % len(lib)]
    jobs += [{"pair": "POL|" + foe, "seed": s, "a": "POL", "b": foe, "deckP": dP, "deckE": dE}, {"pair": foe + "|POL", "seed": s, "a": foe, "b": "POL", "deckP": dP, "deckE": dE}]
json.dump(jobs, open(R + "/jobs.json", "w"))
json.dump({"A": out["GRD"], "B": V["CHL"]}, open(R + "/eval.json", "w"))
PY
}
for k in $(seq 0 $((N-1))); do
  [ -f $R/net$((k+1)).pt ] && continue
  prev=-; [ $k -gt 0 ] && prev=1
  mkv $R/net$k.pt $k $prev; cp $R/v.json $R/vprev.json
  rm -f $R/rec.? $R/g.jsonl.?
  for s in 0 1 2 3; do POLREC=$R/rec nice -n 5 node pool.js $R/jobs.json $R/g.jsonl.$s $s 4 $R/v.json & done; wait
  wr=$(cat $R/g.jsonl.? | python3 -c "
import sys, json; w = n = 0; f = {}
for l in sys.stdin:
    r = json.loads(l); seat = 'P' if r['a'] == 'POL' else 'E'; foe = r['b'] if r['a'] == 'POL' else r['a']; x = 1 if r['winner'] == seat else (0 if r['winner'] in 'PE' else .5)
    w += x; n += 1; f.setdefault(foe, []).append(x)
print(f'{w/n:.3f}/{n}', ' '.join(f'{k} {sum(v)/len(v):.2f}' for k, v in f.items()))")
  python3 policy/featurize.py $R/rec.? $R/data.npz > /dev/null 2>&1
  INIT=$R/net$k.pt AWR=1.0 LR=1e-4 ANCHOR=1.0 python3 policy/train.py $R/data.npz $R/net$((k+1)).pt 1 POL > $R/train.out 2>&1
  echo "gen $k: learner $wr | $(grep AWR $R/train.out) | $(tail -2 $R/train.out | head -1 | grep -o 'same card.*')" >> $LOG
  if [ $(( (k+1) % 5 )) -eq 0 ]; then mkv $R/net$((k+1)).pt 0 - ; node sprt.js $R/eval.json awr-e$((k+1)) 3 $((61000000 + k * 1000)) | tail -1 >> $LOG; fi
done
mkv $R/net$N.pt 0 -; cp $R/eval.json runs/bv39/awr-variants.json
node sprt.js runs/bv39/awr-variants.json awr 15 39900000 > runs/bv39/awr.out 2>&1
git add -f $LOG $R/net$N.pt runs/bv39/awr.out awr/run.sh policy/train.py policy/mkpol.py
git commit -qm "Self-play AWR policy ($N gens x 400 games, EMUL=1) vs CHL: $(grep verdict runs/bv39/awr.out)" && git push -q origin claude/a3-claude-line
echo "AWR DONE $(grep verdict runs/bv39/awr.out)" >> $LOG
