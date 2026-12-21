#!/bin/bash
# T3 = FIX3 + tHdef 480 PLAYING LIVE (not just teaching). While recording dist2 it scored ~.56 vs CHL/ga7/ga9/adA. Waits for dist2, then:
# 1) frame cost, machine idle  2) T3 vs F3 head-to-head, fresh seeds, max 600  3) F3 on T3's exact 2000 pool games = paired panel.
cd "$(dirname "$0")/.." || exit 1
while ! grep -q "DIST2 DONE" runs/bv39/dist2.out 2>/dev/null; do sleep 30; done
export EMUL=1 ENGINE=/home/user/engines/bv39-fix3.html BUILD_VER=39; O=runs/bv39/deep1.out; : > $O
cat runs/teacher/g.jsonl.? > runs/teacher/T3-panel.jsonl; cp runs/teacher/jobs.json runs/teacher/T3-jobs.json; cp runs/teacher/v.json runs/teacher/deep-v.json
node tools/frame_cost.js runs/teacher/deep-v.json T3 F3 8 >> $O 2>&1
python3 -c "
import json; v = json.load(open('runs/teacher/deep-v.json')); json.dump({'A': v['T3'], 'B': v['F3']}, open('runs/bv39/deep1-variants.json', 'w'))
j = json.load(open('runs/teacher/T3-jobs.json')); json.dump([dict(x, a=x['a'].replace('T3', 'F3'), b=x['b'].replace('T3', 'F3')) for x in j], open('runs/teacher/F3-jobs.json', 'w'))"
node sprt.js runs/bv39/deep1-variants.json deep1 15 41000000 >> $O 2>&1; python3 tools/audit_pairs.py deep1 >> $O
rm -f runs/teacher/F3g.jsonl.?; for s in 0 1 2 3; do nice -n 5 node pool.js runs/teacher/F3-jobs.json runs/teacher/F3g.jsonl.$s $s 4 runs/teacher/deep-v.json & done; wait
cat runs/teacher/F3g.jsonl.? > runs/teacher/F3-panel.jsonl
python3 - >> $O <<'PY'
import json, collections, math
def load(b):
    d = collections.defaultdict(list)
    for l in open(f"runs/teacher/{b}-panel.jsonl"):
        r = json.loads(l); me = "P" if r["a"] == b else "E"; o = r["b"] if me == "P" else r["a"]
        d[(o, r["seed"])].append(1 if r["winner"] == me else 0 if r["winner"] in ("P", "E") else .5)
    return {k: sum(v) / 2 for k, v in d.items() if len(v) == 2}
def ms(x): m = sum(x) / len(x); return m, 1.96 * math.sqrt(sum((y - m) ** 2 for y in x) / (len(x) - 1) / len(x))
T, F = load("T3"), load("F3")
for o in ["CHL", "BEST", "ga9", "adA", None]:
    k = [q for q in T if q in F and (o is None or q[0] == o)]
    print("panel %-5s pairs %4d | T3 %.3f+-%.3f | F3 %.3f+-%.3f | T3-F3 %+.3f+-%.3f" % ((o or "ALL", len(k)) + ms([T[q] for q in k]) + ms([F[q] for q in k]) + ms([T[q] - F[q] for q in k])))
PY
git add -f $O runs/bv39/deep1-variants.json
git commit -qm "Deeper live defense look-ahead (T3) vs FIX3: $(grep verdict $O)

Co-Authored-By: Claude Code <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT" && git push -q origin claude/a3-claude-line
echo "DEEP1 DONE" >> $O
