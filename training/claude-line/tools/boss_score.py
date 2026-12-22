# boss_score.py <files...>: win rate vs the boosted Challenger, per bot and deck set, seed-paired 95% bars; plus paired difference ME - C1
import json, sys, math, collections
G = collections.defaultdict(lambda: collections.defaultdict(dict))
for f in sys.argv[1:]:
    for l in open(f):
        r = json.loads(l); m = 'P' if r['b'] == 'BOSS' else 'E'; w = r['winner']; G[r['pair']][r['seed']][m] = 1 if w == m else 0 if w in ('P', 'E') else .5
def st(s): n = len(s); a = sum(s) / n; return '%.3f +- %.3f (%d pairs)' % (a, 1.96 * math.sqrt(sum((x - a) ** 2 for x in s) / (n - 1) / n), n)
A = {t: {s: sum(v.values()) / 2 for s, v in d.items() if len(v) == 2} for t, d in G.items()}
for t in sorted(A): print(t, st(list(A[t].values())))
for d in ('lib', 'liveDecks'): a, b = A['ME ' + d], A['C1 ' + d]; print('ME - C1', d, st([a[s] - b[s] for s in a if s in b]))
