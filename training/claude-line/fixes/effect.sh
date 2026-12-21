#!/bin/bash
# Pre-check before any 600-game test: does variant A play differently from B at all? 8 games A-vs-B vs the same 8 games B-vs-B.
# usage: ENGINE=... fixes/effect.sh <variants.json>   -> prints "differs N/8" (0/8 = dead change, do not run the SPRT)
cd "$(dirname "$0")/.." || exit 1
python3 - "$1" <<'PY'
import json, sys
v = json.load(open(sys.argv[1])); json.dump({"A": v["A"], "B": v["B"], "C": v["B"]}, open("/tmp/eff-v.json", "w"))
j = json.load(open("runs/polrec/jobs4.json"))[:8]
a = [dict(x, a="A", b="B") for x in j]; b = [dict(x, a="C", b="B") for x in j]
json.dump(a + b, open("/tmp/eff-j.json", "w"))
PY
rm -f /tmp/eff.jsonl; for s in 0 1 2 3; do EMUL=1 node pool.js /tmp/eff-j.json /tmp/eff.jsonl $s 4 /tmp/eff-v.json & done; wait
python3 - <<'PY'
import json
r = [json.loads(l) for l in open("/tmp/eff.jsonl")]; k = lambda x: (x["seed"], x.get("hpP"), x.get("hpE"), x["winner"])
A = {x["seed"]: k(x) for x in r if x["a"] == "A"}; C = {x["seed"]: k(x) for x in r if x["a"] == "C"}
print("differs %d/%d" % (sum(A[s] != C[s] for s in A), len(A)))
PY
