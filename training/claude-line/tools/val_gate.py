# val_gate.py <recdir> <old.json> <new.json>: two judges on the same held-out boards (every 5th match, same reading as val2_train.py); log-loss difference with error by match, by quarter and by card on the board.
# The best epoch was picked on these same matches (tiny edge for the new one); the halves only show stability.
import json, glob, sys, numpy as np
D, A, C = sys.argv[1:4]; MU = 48
def load(p):
    W = json.load(open(p)); K = W['k']; n = len(K); e, h, c = W['e'], W['h'], W['c']; m = lambda k, *s: np.array(W[k]).reshape(s) if s else np.array(W[k])
    ue = m('ue.w' if 'ue.w' in W else 'uew', 2 * n + 1, e); f = lambda a: a + '.w' if a + '.w' in W else a + 'w'; g = lambda a: a + '.b' if a + '.b' in W else a + 'b'
    return {k: i for i, k in enumerate(K)}, n, ue, m(f('u1'), h, e + 3), m(g('u1')), m(f('g1'), c, -1), m(g('g1')), m(f('o'), 1, c)[0]
def one(W, us, gl, me):
    KI, n, ue, uw, ub, gw, gb, ow = W; u = [(KI[q[0]] + (0 if q[1] == me else n), q[2] / 540, (q[3] if me else 820 - q[3]) / 820, q[4] / 1000) for q in us if q[0] in KI][:MU]
    z = np.zeros(uw.shape[0])
    if u: a = np.array(u); z = np.maximum(np.concatenate([ue[a[:, 0].astype(int)], a[:, 1:]], 1) @ uw.T + ub, 0).sum(0) / 8
    return np.maximum(gw @ np.concatenate([gl, z]) + gb, 0) @ ow
def view(s, me):
    a, b = (s[4], s[5]) if me else (s[5], s[4]); ea, eb = (s[2], s[3]) if me else (s[3], s[2]); ka, kb = (s[6], s[7]) if me else (s[7], s[6])
    return np.array([ea / 10, eb / 10, s[0] / 10800, s[1]] + [v / 2534 for v in a + b] + [float(v <= 0) for v in a + b] + [ka, kb])
WA, WC = load(A), load(C); gi = 0; M = []; cards = {}; q4 = [[] for _ in range(4)]
ll = lambda p, y: np.logaddexp(0, p) - y * p
for f in sorted(glob.glob(D + '/g.?')):
    for l in open(f):
        try: g = json.loads(l)
        except ValueError: continue
        if gi % 5 == 4:
            r = []
            for s in g['s'][::2]:
                v1, v0 = view(s, 1), view(s, 0); y = g['w']
                x = [ll(one(W, s[9], v1, 1) - one(W, s[9], v0, 0), y) for W in (WA, WC)]; r.append(x); q4[min(3, int(s[0] // 2700))].append(x[1] - x[0])
                for k in {u[0] for u in s[9]}: cards.setdefault(k, []).append(x[1] - x[0])
            if r: M.append((len(r), *np.sum(r, 0)))
        gi += 1
M = np.array(M); n = M[:, 0]
def rep(t, m):
    n = m[:, 0]; d = (m[:, 2] - m[:, 1]); mu = d.sum() / n.sum(); se = np.sqrt(((d - mu * n) ** 2).sum()) / n.sum(); print('%-11s %5d matches %7d boards | old %.4f new %.4f | gain %+.4f +- %.4f (95%%)' % (t, len(m), n.sum(), m[:, 1].sum() / n.sum(), m[:, 2].sum() / n.sum(), -mu, 1.96 * se))
rep('all', M); rep('even half', M[::2]); rep('odd half', M[1::2]); print('gain by quarter', ' '.join('%+.4f' % -np.mean(q) for q in q4 if q))
print('gain by card on board:', ' '.join('%s %+.3f' % (k, -np.mean(v)) for k, v in sorted(cards.items(), key=lambda t: np.mean(t[1])) if len(v) > 300))
