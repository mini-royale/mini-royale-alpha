#!/bin/bash
# validate.sh <stateDir> <tag> : fresh-seed validation of the run's best profile vs each house bot (100 paired seeds = 200 games each)
set -e; d=$1; tag=$2
python3 -c "import json; s=json.load(open('$d/state.json')); json.dump({'claude-line':s['best']}, open('runs/$tag-variants.json','w')); print('best', s['bestId'], 'gen', s['gen'], 'games', s['games'])"
python3 mkjobs.py $tag 50000 100 claude-line adA-g3,adB-g3,esb3-g1,gradFXfull && ./run.sh $tag && python3 report.py runs/$tag.jsonl > runs/$tag-report.md; cat runs/$tag-report.md
python3 - <<PY
import json, math
rows=[json.loads(l) for l in open("runs/$tag.jsonl")]
r=[x for x in rows if x["pair"]=="claude-line|esb3-g1"]; n=len(r)
s=sum((1 if x["winner"]==("P" if x["a"]=="claude-line" else "E") else 0.5 if x["winner"] not in ("P","E") else 0) for x in r); p=s/n
z=1.96; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
print(f"Champion gate (pre-registered): h2h vs esb3-g1 p={p:.3f} n={n} lower95={c-h:.3f} -> p>=0.55 {'PASS' if p>=0.55 else 'FAIL'}, lower>0.52 {'PASS' if c-h>0.52 else 'FAIL'}")
PY
