# ladder_score.py <files...>: Bradley-Terry ratings (CHL = 0) with bootstrap error
import json, sys, math, random, collections
G = [json.loads(l) for f in sys.argv[1:] for l in open(f)]; N = sorted({g['a'] for g in G} | {g['b'] for g in G})
def fit(G):
    W = collections.Counter(); C = collections.Counter()
    for g in G: x = 1 if g['w'] == 'P' else 0 if g['w'] == 'E' else .5; W[g['a']] += x; W[g['b']] += 1 - x; C[g['a'], g['b']] += 1; C[g['b'], g['a']] += 1
    p = {n: 1. for n in N}
    for _ in range(300): p = {i: (W[i] + .5) / (1 / (1 + p[i]) + sum(C[i, j] / (p[i] + p[j]) for j in N if j != i)) for i in N}
    return {n: 400 * math.log10(p[n] / p['CHL']) for n in N}
e = fit(G); B = [fit(random.choices(G, k=len(G))) for _ in range(20)]; c = collections.Counter(x for g in G for x in (g['a'], g['b']))
for n in sorted(N, key=lambda n: -e[n]): m = sum(b[n] for b in B) / 20; print('%-6s %+5.0f +- %3.0f  (%d games)' % (n, e[n], 1.96 * math.sqrt(sum((b[n] - m) ** 2 for b in B) / 19), c[n]))
