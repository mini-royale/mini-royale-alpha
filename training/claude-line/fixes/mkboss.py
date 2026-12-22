# BOSS yardstick: our bot at fair elixir (1.0) vs the live Challenger brain WITH its 1.16 boost. Baseline C1 = the same Challenger brain at 1.0 on identical seeds/decks.
# usage: python3 fixes/mkboss.py <variants.json> <key of our bot> <outdir> <pairs per cell>; then run pool.js WITHOUT EMUL (eMul is set per bot)
import json, random, re, sys
vf, key, out, n = sys.argv[1:5]; v = json.load(open(vf)); rng = random.Random(116)
V = {'ME': dict(v[key], eMul=1.0), 'C1': dict(v['CHL'], eMul=1.0), 'BOSS': dict(v['CHL'], eMul=1.16)}; json.dump(V, open(out + '/v.json', 'x'))
L = json.load(open('runs/decklib.json')); t = re.sub(r'/\*.*?\*/', '', open('/home/user/engines/bv39-ship.html').read(), flags=re.S); D = json.loads(re.search(r'var CHLG_DECKS = (\[\[.*?\]\]);', t).group(1)); W = [.069, .063, .042, .038, .031, .031]
pr = []
for k in range(int(n)):
    for tag in ('lib', 'liveDecks'):
        mine = rng.choice(L); his = rng.choice(L) if tag == 'lib' else rng.choices(D, W)[0]; s = 90000000 + 2 * k + (tag != 'lib')
        for me in ('ME', 'C1'):
            pr.append([dict(pair=f'{me} {tag}', seed=s, a=me, b='BOSS', deckP=mine, deckE=his), dict(pair=f'{me} {tag}', seed=s, a='BOSS', b=me, deckP=his, deckE=mine)])
json.dump([x for q in pr for x in q], open(out + '/jobs.json', 'x')); print(2 * len(pr))
