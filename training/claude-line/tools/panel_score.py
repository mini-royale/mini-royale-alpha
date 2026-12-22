# panel_score.py <me> <files...>: win rate of <me> per opponent tag, seed-paired 95% bars
import json, sys, collections, math
me = sys.argv[1]; P = collections.defaultdict(lambda: collections.defaultdict(dict))
for f in sys.argv[2:]:
    for l in open(f):
        r = json.loads(l); seat = 'P' if r['a'] == me else 'E'; w = r['winner']; P[r['pair']][r['seed']][seat] = 1 if w == seat else 0 if w in ('P', 'E') else .5
def show(t, S):
    s = [sum(v.values()) / 2 for v in S if len(v) == 2]; n = len(s); m = sum(s) / n; e = 1.96 * math.sqrt(sum((x - m) ** 2 for x in s) / (n - 1) / n); print(f'{t}: {m:.3f} +- {e:.3f} / {2*n} games')
for t in sorted(P): show(t, P[t].values())
show('ALL', [v for t in P for v in P[t].values()])
