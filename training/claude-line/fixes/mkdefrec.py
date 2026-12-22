# runs/teacher/dr/{v,jobs}.json: label games for the placement brain. R* = plays as usual, teacher only labels; T1 = teacher plays. 50% library / 35% random / 15% Challenger decks.
import json, random, re, os
o = json.load(open('runs/bv39/o1-v.json')); D = dict(h0=420, h=0, keep=5, m=120); N = dict(D, noPlay=1)
V = {'R1': dict(o['O1'], eMul=1.0, dTeach=N), 'T1': dict(o['O1'], eMul=1.0, dTeach=D), 'RC': dict(o['CHL'], eMul=1.0, dTeach=N), 'RB': dict(o['CHL'], eMul=1.1, dTeach=N), 'R9': dict(o['ga9'], eMul=1.0, dTeach=N)}
L = json.load(open('runs/decklib.json')); t = re.sub(r'/\*.*?\*/', '', open('/home/user/engines/bv39-ship.html').read(), flags=re.S); C = json.loads(re.search(r'var CHLG_DECKS = (\[\[.*?\]\]);', t).group(1)); rng = random.Random(515)
SP = ['zap', 'fireball', 'arrows', 'lightning', 'freeze']; WIN = ['hog', 'giant', 'balloon', 'miner', 'royalgiant', 'xbow', 'mortar', 'golem', 'pekka', 'prince', 'giantskel']; BL = ['cannon', 'tombstone', 'bombtower', 'infernotower']
TR = sorted({c for d in L for c in d} - set(SP) - set(WIN) - set(BL) - {'pump', 'berserker'})
def deck():
    x = rng.random()
    if x < .5: return rng.choice(L)
    if x < .65: return rng.choice(C)
    d = rng.sample(SP, 2) + [rng.choice(WIN)] + ([rng.choice(BL)] if rng.random() < .4 else []); d += rng.sample(TR, 8 - len(d)); rng.shuffle(d); return d
P = [('T1', 'R1')] * 4 + [('T1', 'RC')] * 2 + [('T1', 'T1')] * 2 + [('R1', 'RC')] * 2 + [('R1', 'RB')] + [('T1', 'RB')] + [('R1', 'R9')] * 2
J = []
for k in range(8000): a, b = rng.choice(P); a, b = (a, b) if rng.random() < .5 else (b, a); J.append(dict(seed=93000000 + k, a=a, b=b, deckP=deck(), deckE=deck()))
os.makedirs('runs/teacher/dr', exist_ok=True); json.dump(V, open('runs/teacher/dr/v.json', 'w')); json.dump(J, open('runs/teacher/dr/jobs.json', 'w')); print(len(J))
