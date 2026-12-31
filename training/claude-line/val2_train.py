# val2_train.py (HANDS=1: each side's hand is an input, from rec_play.js) <recdir> <out.json> <keys.json> [epochs]: VAL1 = learned "who is ahead" from boards (rec_state.js). Set of units + globals -> win logit for side P. Antisymmetric by construction: f(board) - f(board seen from the other side), so equal boards give 50%.
# Split by game (every 5th held out). Compared on the same held-out boards with evalFor (own best scale, also per time bucket) and evalFor + tower/time terms.
import os; HANDS = int(os.environ.get('HANDS', '0')); E_, H_, C_ = map(int, os.environ.get('SIZE', '16,48,48').split(','))
import json, glob, sys, numpy as np, torch, torch.nn as nn
D, out = sys.argv[1:3]; K = json.load(open(sys.argv[3])); EP = int(sys.argv[4]) if len(sys.argv) > 4 else 10; KI = {k: i for i, k in enumerate(K)}; NK = len(K); torch.manual_seed(1); np.random.seed(1); torch.set_num_threads(4); MU = 48
GID = []; B, UK, UF, Y, EV, HO, TM = [], [], [], [], [], [], []; gi = 0
for f in sorted(glob.glob(D + '/g.?')):
    for l in open(f):
        try: g = json.loads(l)
        except ValueError: continue
        for s in g['s'][::2]:
            views = []
            for me in (1, 0):  # own frame: own side at the bottom (y large), as P sees it
                a, b = (s[4], s[5]) if me else (s[5], s[4]); ea, eb = (s[2], s[3]) if me else (s[3], s[2]); ka, kb = (s[6], s[7]) if me else (s[7], s[6])
                gl = [ea / 10, eb / 10, s[0] / 10800, s[1]] + [v / 2534 for v in a + b] + [float(v <= 0) for v in a + b] + [ka, kb]
                if HANDS:
                    h = [0.] * NK
                    for c in (s[10] if me else s[11]):
                        if c in KI: h[KI[c]] = 1.
                    gl += h
                us = [(KI[u[0]] + (0 if u[1] == me else NK), u[2] / 540, (u[3] if me else 820 - u[3]) / 820, u[4] / 1000) for u in s[9] if u[0] in KI][:MU]
                views.append((gl, us))
            for q, (gl, us) in enumerate(views):
                k = np.full(MU, 2 * NK, 'i2'); x = np.zeros((MU, 3), 'f')
                for j, u in enumerate(us): k[j] = u[0]; x[j] = u[1:]
                B.append(np.array(gl, 'f')); UK.append(k); UF.append(x)
            Y.append(g['w']); EV.append(s[8]); HO.append(gi % 5 == 4); GID.append(gi); TM.append(s[0])
        gi += 1
N = len(Y); T = torch.tensor; G = torch.from_numpy(np.stack(B)).view(N, 2, -1); B = 0; UK = torch.from_numpy(np.stack(UK)).view(N, 2, MU); UF = torch.from_numpy(np.stack(UF)).view(N, 2, MU, 3); Y = T(np.array(Y, 'f')); EV = T(np.array(EV, 'f')) / 1000; TM = np.array(TM); HO = np.array(HO); tr, te = np.where(~HO)[0], np.where(HO)[0]; print(gi, 'games', N, 'boards', len(te), 'held out')
bce = nn.functional.binary_cross_entropy_with_logits
class Net(nn.Module):
    def __init__(s, e=E_, h=H_, c=C_):
        super().__init__(); s.ue = nn.Embedding(2 * NK + 1, e, padding_idx=2 * NK); s.u1 = nn.Linear(e + 3 + 0, h); s.g1 = nn.Linear(G.shape[2] + h, c); s.o = nn.Linear(c, 1)
    def one(s, k, x, g): w = (k < 2 * NK).float()[..., None]; z = (torch.relu(s.u1(torch.cat([s.ue(k.int()), x], -1))) * w).sum(1) / 8; return s.o(torch.relu(s.g1(torch.cat([g, z], -1))))[:, 0]
    def forward(s, i): return s.one(UK[i, 0], UF[i, 0], G[i, 0]) - s.one(UK[i, 1], UF[i, 1], G[i, 1])
def fit_lin(X):  # logistic baseline
    w = torch.zeros(X.shape[1], requires_grad=True); o = torch.optim.LBFGS([w], max_iter=200)
    def cl(): o.zero_grad(); l = bce(X[tr] @ w, Y[tr]); l.backward(); return l
    o.step(cl); return (X @ w).detach()
bk = [torch.tensor((TM >= a) & (TM < b)).float() for a, b in ((0, 2700), (2700, 5400), (5400, 8100), (8100, 99999))]
w0 = torch.zeros(1, requires_grad=True); o0 = torch.optim.LBFGS([w0], max_iter=100)
def c0(): o0.zero_grad(); l = bce(EV[tr] * w0, Y[tr]); l.backward(); return l
o0.step(c0); VS = 1000 / w0.item(); print('evalFor points per logit %.0f' % VS)
def show(n, p):
    q, y = p[te], Y[te]; acc = lambda m: ((q[m] > 0).float() == y[m]).float().mean().item(); s = ' '.join('%.3f' % bce(q[b[te] > 0], y[b[te] > 0]).item() for b in bk); print('%-26s log-loss %.4f right %.3f | by quarter %s' % (n, bce(q, y).item(), acc(torch.ones(len(te), dtype=bool)), s), flush=True)
show('evalFor', fit_lin(EV[:, None])); show('evalFor, scale by time', fit_lin(torch.stack([EV * b for b in bk], 1)))
d = G[:, 0] - G[:, 1]; cols = [0, 4, 5, 6, 10, 11, 12, 16]; X = torch.cat([torch.stack([EV * b for b in bk], 1)] + [d[:, cols] * b[:, None] for b in bk], 1); base = fit_lin(X); show('+ towers, crowns, by time', base)
net = Net(); print('weights', sum(p.numel() for p in net.parameters())); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=.02); ST = EP * (len(tr) // 256 + 1); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3, total_steps=ST + 1); best = 9
for ep in range(EP):
    net.train()
    for i in np.array_split(np.random.permutation(tr), len(tr) // 256 + 1): i = T(i); l = bce(net(i), Y[i]); opt.zero_grad(); l.backward(); opt.step(); sch.step()
    with torch.no_grad(): p = torch.cat([net(T(i)) for i in np.array_split(np.arange(N), N // 4096 + 1)])
    show('learned, epoch %d (train %.3f)' % (ep + 1, bce(p[tr], Y[tr]).item()), p); v = bce(p[te], Y[te]).item()
    if v < best: np.savez(out + '.npz', p=p[te].numpy(), b=base[te].numpy(), e=fit_lin(EV[:, None])[te].numpy(), y=Y[te].numpy(), g=np.array(GID)[te])
    if v < best: best = v; R = lambda t: [float('%.5g' % z) for z in t.detach().flatten().tolist()]; W = {'k': K, 'e': E_, 'h': H_, 'c': C_, 'vs': round(VS)}; json.dump({'ix': te[:200].tolist(), 'v': p[te[:200]].tolist()}, open(out + '.check', 'w')); [W.__setitem__(n.replace('.weight', 'w').replace('.bias', 'b'), R(q)) for n, q in net.named_parameters()]; json.dump(W, open(out, 'w'))
print('best %.4f' % best)
