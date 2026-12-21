# audit_pairs.py — re-score SPRT raw games by seed pair (both seats), so the error bar uses pairs, not single games.
# usage: python3 tools/audit_pairs.py tag...
import json, glob, sys, collections, math
for tag in sys.argv[1:]:
    P = collections.defaultdict(list); same = collections.defaultdict(list)
    for f in glob.glob(f"runs/sprt/{tag}-[0-9]*.jsonl"):
        for l in open(f):
            r = json.loads(l); seat = "P" if r["a"] == "A" else "E"; w = r["winner"]
            P[r["seed"]].append(1 if w == seat else 0 if w in ("P", "E") else .5)
            same[r["seed"]].append((w, r.get("hpP"), r.get("hpE")))
    s = [sum(v) / len(v) for v in P.values() if len(v) == 2]; n = len(s)
    if n < 2: print(tag, "no data"); continue
    m = sum(s) / n; se = math.sqrt(sum((x - m) ** 2 for x in s) / (n - 1) / n)
    mir = sum(v[0] == v[1] for v in same.values() if len(v) == 2)
    print(f"{tag}: {m:.3f} +- {1.96*se:.3f} over {n} pairs, z {((m-.5)/se if se else 0):.2f}; seat-swapped game identical on {mir}/{n} seeds")
