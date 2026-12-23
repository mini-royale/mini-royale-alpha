# pair_score.py <dir>: win share per pair from d.? files of pool.js
import json, glob, collections, math, sys
R = collections.defaultdict(list); Q = collections.defaultdict(lambda: collections.defaultdict(list)); bad = 0
for f in glob.glob(sys.argv[1] + '/d.?'):
    for l in open(f):
        r = json.loads(l); X = r['pair'].split('>')[0]; me = 'P' if r['a'] == X else 'E'; R[r['pair']].append(1 if r['winner'] == me else 0 if r['winner'] in ('P', 'E') else .5); Q[r['pair']][r['seed']].append(R[r['pair']][-1]); bad += bool((r.get('inv') or {}).get('bad'))
for p, v in sorted(R.items()): n = len(v); m = sum(v) / n; q = [sum(x) / 2 for x in Q[p].values() if len(x) == 2]; k = len(q); a = sum(q) / k; e = 1.96 * math.sqrt(sum((x - a) ** 2 for x in q) / (k - 1) / k); print('%-14s %.3f +- %.3f (paired seeds)  %d games, seat/deck decided %.2f of pairs' % (p, a, e, n, sum(x == .5 for x in q) / k))
print('engine faults', bad)
