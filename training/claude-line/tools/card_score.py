# card_score.py <files..>: per new card: win share with it, with the old card, paired difference, uses per game
import json, sys, math, collections
G = collections.defaultdict(dict); bad = 0
for f in sys.argv[1:]:
    for l in open(f): r = json.loads(l); G[r['c']][r['p'], r['seat'], r['v']] = r; bad += r.get('bad') or 0
print('%-12s %5s %5s %14s  %s' % ('card', 'new', 'old', 'difference', 'uses/game new, old'))
for c, g in sorted(G.items()):
    k = [x[:2] for x in g if x[2] == 'new' and (x[0], x[1], 'old') in g]
    if len(k) < 2: continue
    a = [g[p, s, 'new'] for p, s in k]; b = [g[p, s, 'old'] for p, s in k]; d = [x['w'] - y['w'] for x, y in zip(a, b)]; n = len(d); m = sum(d) / n; e = 1.96 * math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n); A = lambda v, q: sum(x[q] for x in v) / n
    print('%-12s %.3f %.3f %+.3f +- %.3f  %.1f %.1f  (%d games)' % (c, A(a, 'w'), A(b, 'w'), m, e, A(a, 'use'), A(b, 'use'), n))
print('engine faults', bad)
