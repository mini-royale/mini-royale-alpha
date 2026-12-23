# card_balance.py <dirs..>: worth of each card = win-chance change from holding it instead of an average card, rest of both decks held equal (ridge logistic on deck differences; range = bootstrap over decks)
import json, glob, sys, collections, numpy as np
G = []
for d in sys.argv[1:]:
    J = json.load(open(d + '/jobs.json'))
    for f in glob.glob(d + '/[dg].?'):
        for l in open(f):
            try: r = json.loads(l)
            except ValueError: continue
            j = J[r['i']]; w = r.get('winner'); w = r.get('w') if w is None else w; w = 1 if w == 'P' else 0 if w == 'E' else w if isinstance(w, (int, float)) else .5
            if w is None or sorted(j['deckP']) == sorted(j['deckE']): continue
            G.append((j['deckP'], j['deckE'], w))
K = sorted({k for g in G for k in g[0] + g[1]}); I = {k: i for i, k in enumerate(K)}; X = np.zeros((len(G), len(K))); Y = np.array([g[2] for g in G])
for n, (a, b, _) in enumerate(G):
    for k in a: X[n, I[k]] += 1
    for k in b: X[n, I[k]] -= 1
A = [tuple(sorted(g[0])) for g in G]; B = [tuple(sorted(g[1])) for g in G]; DK = sorted(set(A) | set(B)); di = {d: i for i, d in enumerate(DK)}; ai = np.array([di[a] for a in A]); bi = np.array([di[b] for b in B])
def fit(w, l=8):
    b = np.zeros(X.shape[1])
    for _ in range(12): p = 1 / (1 + np.exp(-X @ b)); H = (X * (w * p * (1 - p))[:, None]).T @ X + l * np.eye(len(b)); b += np.linalg.solve(H, X.T @ (w * (Y - p)) - l * b)
    return b - b.mean()
rng = np.random.default_rng(1); b = fit(np.ones(len(G))); bs = []
for _ in range(200): c = rng.multinomial(len(DK), np.ones(len(DK)) / len(DK)); bs.append(fit((c[ai] * c[bi]).astype(float)))
lo, hi = np.percentile(bs, [5, 95], 0); P = lambda v: 100 / (1 + np.exp(-v)); NEW = set("skelarmy minionhorde threemusk goblinhut barbhut tesla rocket gobbarrel rage mirror darkprince poison icewizard princess log".split())
print(len(G), 'games', len(DK), 'decks')
for i in np.argsort(-b): print('%s %-13s %.0f%%  (%.0f-%.0f)  decks %d' % ('NEW' if K[i] in NEW else '   ', K[i], P(b[i]), P(lo[i]), P(hi[i]), sum(K[i] in d for d in DK)))
