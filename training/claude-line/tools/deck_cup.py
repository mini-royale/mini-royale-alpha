# deck_cup.py make1 <dir> <seed> <n> <card_balance dirs..> | make2 <dir> <seed> <n> <top> <prev dir> | score <dir..>
# which decks is the live brain (R1h) strongest with? Every deck meets the same n library decks on the same seeds, both seats. Stage 1 = shortlist, stage 2 = best of stage 1 on fresh seeds.
import json, re, sys, glob, os, subprocess, collections, math, random
C = os.path.dirname(os.path.abspath(__file__)) + '/..'; R = C + '/runs/'; T = R + 'teacher/'
E = open('/home/user/engines/n1b-m.html', errors='ignore').read()
def lst(n): i = E.index('var ' + n + ' = ['); return json.loads(re.sub(r'/\*.*?\*/', '', E[i + len(n) + 7:E.index(']];' if n == 'CHLG_DECKS' else '];', i) + (2 if n == 'CHLG_DECKS' else 1)], flags=re.S))
AI, CH = lst('AI_DECKS'), lst('CHLG_DECKS'); LIB = [d for d in json.load(open(R + 'decklib2.json')) if 'gobbarrel' not in d]
def jobs(dr, sd, n, D):
    rg = random.Random(sd); F = [rg.choice(LIB) for _ in range(n)]; J = []
    for i in range(n):
        for k, d in enumerate(D):
            s = i % 2; J.append(dict(pair=str(k), k=k, seed=sd + i, a='R1h', b='R1h', deckP=F[i] if s else d, deckE=d if s else F[i], seat='E' if s else 'P'))
    os.makedirs(T + dr, exist_ok=True); json.dump(J, open(T + dr + '/jobs.json', 'w')); json.dump(D, open(T + dr + '/decks.json', 'w'))
    V = json.load(open(T + 'cards/v.json')); json.dump({'R1h': V['R1h']}, open(T + dr + '/v.json', 'w')); print(len(D), 'decks', len(J), 'games')
def score(ds):
    Q = collections.defaultdict(list)
    for d in ds:
        J = json.load(open(T + d + '/jobs.json')); D = json.load(open(T + d + '/decks.json'))
        for f in glob.glob(T + d + '/d.?'):
            for l in open(f):
                r = json.loads(l); j = J[r['i']]; w = r['winner']; Q[tuple(D[j['k']])].append(1 if w == j['seat'] else 0 if w in ('P', 'E') else .5)
    return sorted(((sum(v) / len(v), len(v), list(k)) for k, v in Q.items()), reverse=True)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'make1':
        out = subprocess.run(['python3', C + '/tools/card_balance.py'] + sys.argv[5:], capture_output=True, text=True).stdout
        W = {x[0]: math.log(float(x[1]) / (100 - float(x[1]))) for x in re.findall(r'(\w+)\s+(\d+)%', out)}; v = lambda d: sum(W.get(k, 0) for k in d)
        top = sorted(LIB, key=v, reverse=True)[:40]; bz = []
        TR = lambda k: not re.search(r'\n  %s:\{[^\n]*(spell|building):true' % k, E)
        for d in top[:8]: q = [k for k in d if TR(k)]; lo = min(q, key=lambda k: W.get(k, 0)); bz.append([('berserker' if k == lo else k) for k in d])
        D = []; [D.append(d) for d in AI + CH + top + bz if sorted(d) not in [sorted(x) for x in D]]; jobs(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), D)
    elif m == 'make2':
        S = score([sys.argv[6]]); n = int(sys.argv[5]); D = [s[2] for s in S if 'berserker' not in s[2]][:n] + [s[2] for s in S if 'berserker' in s[2]][:4]; jobs(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), D)
    else:
        for p, n, d in score(sys.argv[2:]): print('%.3f +-%.3f %4d %s%s' % (p, 1.96 * math.sqrt(.25 / n), n, 'AI   ' if d in AI else 'CHLG ' if d in CH else '     ', ' '.join(d)))
