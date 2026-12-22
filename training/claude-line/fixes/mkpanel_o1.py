# writes runs/teacher/o1panel/jobs.json: O1 vs CHL/ga7/ga9/adA on library decks + O1 vs CHL on random never-seen decks (6000 games)
import json, random
L = json.load(open('runs/decklib.json')); rng = random.Random(1222); LIB = {tuple(sorted(d)) for d in L}
SP = ['zap', 'fireball', 'arrows', 'lightning', 'freeze']; WIN = ['hog', 'giant', 'balloon', 'miner', 'royalgiant', 'xbow', 'mortar', 'golem', 'pekka', 'prince', 'giantskel']
BL = ['cannon', 'tombstone', 'bombtower', 'infernotower']; TR = sorted({c for d in L for c in d} - set(SP) - set(WIN) - set(BL) - {'pump', 'berserker'})
def rd():
    while True:
        d = rng.sample(SP, 2) + [rng.choice(WIN)] + ([rng.choice(BL)] if rng.random() < .4 else []); d += rng.sample(TR, 8 - len(d)); rng.shuffle(d)
        if tuple(sorted(d)) not in LIB: return d
pr = []; s = 86000000
for tag, opp, n, rand in [('CHL', 'CHL', 2400, 0), ('CHL-rand', 'CHL', 1200, 1), ('ga7', 'BEST', 800, 0), ('ga9', 'ga9', 800, 0), ('adA', 'adA', 800, 0)]:
    for _ in range(n // 2):
        p, e = (rd(), rd()) if rand else (rng.choice(L), rng.choice(L)); s += 1
        pr.append([dict(pair=tag, seed=s, a=a, b=b, deckP=p, deckE=e) for a, b in (('O1', opp), (opp, 'O1'))])
rng.shuffle(pr); json.dump([x for q in pr for x in q], open('runs/teacher/o1panel/jobs.json', 'x')); print(2 * len(pr))
