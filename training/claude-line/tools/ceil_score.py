# ceil_score.py <files...>: each teacher (pair tag = its name) vs O1, seed-paired 95% bars
import json, sys, math, collections
G = collections.defaultdict(lambda: collections.defaultdict(dict))
for f in sys.argv[1:]:
    for l in open(f): r = json.loads(l); m = 'P' if r['a'] == r['pair'].split('>')[0].split()[0] else 'E'; w = r['winner']; G[r['pair']][r['seed']][m] = 1 if w == m else 0 if w in ('P', 'E') else .5
for t in sorted(G):
    s = [sum(v.values()) / 2 for v in G[t].values() if len(v) == 2]; n = len(s)
    if n > 1: a = sum(s) / n; print('%s %.3f +- %.3f / %d games' % (t, a, 1.96 * math.sqrt(sum((x - a) ** 2 for x in s) / (n - 1) / n), 2 * n))
