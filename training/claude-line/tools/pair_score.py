# pair_score.py <dir>: win share per pair from d.? files of pool.js
import json, glob, collections, math, sys
R = collections.defaultdict(list); bad = 0
for f in glob.glob(sys.argv[1] + '/d.?'):
    for l in open(f):
        r = json.loads(l); X = r['pair'].split('>')[0]; me = 'P' if r['a'] == X else 'E'; R[r['pair']].append(1 if r['winner'] == me else 0 if r['winner'] in ('P', 'E') else .5); bad += bool((r.get('inv') or {}).get('bad'))
for p, v in sorted(R.items()): n = len(v); m = sum(v) / n; print('%-14s %.3f +- %.3f  %d games' % (p, m, 1.96 * math.sqrt(m * (1 - m) / n), n))
print('engine faults', bad)
