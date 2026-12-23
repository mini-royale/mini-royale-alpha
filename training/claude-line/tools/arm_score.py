# arm_score.py <A prefix> <B prefix>: same decks, seeds, seats and opponent, bot A vs bot B holding the new card: paired difference A - B
import json, sys, math, glob, collections
def rd(p):
    G = {}
    for f in glob.glob(p + '.?'):
        for l in open(f): r = json.loads(l); G[r['c'], r['p'], r['seat'], r['v']] = r
    return G
A, B = rd(sys.argv[1]), rd(sys.argv[2]); C = collections.defaultdict(list)
for k in A:
    if k in B and k[3] == 'new': C[k[0]].append((A[k], B[k])); C['ALL'].append((A[k], B[k]))
for c, v in sorted(C.items()):
    d = [a['w'] - b['w'] for a, b in v]; n = len(d); m = sum(d) / n; e = 1.96 * math.sqrt(sum((x - m) ** 2 for x in d) / max(1, n - 1) / n); U = lambda i: sum(x[i]['use'] for x in v) / n; W = lambda i: sum(x[i]['w'] for x in v) / n
    print('%-12s A %.3f B %.3f  %+.3f +- %.3f  uses %.1f vs %.1f  (%d games)' % (c, W(0), W(1), m, e, U(0), U(1), n))
