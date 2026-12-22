# train_def.py — defense brain: scores each option (card, spot | hold | race) from the full visible board, learned from the 7 s teacher.
# Every option looks at every unit relative to its own spot (dx, dy, distance); pooled, joined with elixir, towers, hand. Card properties + small card embedding.
# usage: python3 brain/train_def.py <out.pt> "<glob of g.*>" [epochs=12] [width=96] ; held-out = every 10th game
import json, glob, sys, random, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
OUT, GL = sys.argv[1:3]; EP = int(sys.argv[3]) if len(sys.argv) > 3 else 12; W = int(sys.argv[4]) if len(sys.argv) > 4 else 96
torch.manual_seed(1); random.seed(1); np.random.seed(1); torch.set_num_threads(4)
C = json.load(open('brain/cards.json')); K = {k: i + 1 for i, k in enumerate(sorted(C))}; NP = 16; PR = np.zeros((len(K) + 1, NP), np.float32)
for k, i in K.items(): PR[i] = C[k]
MU, MO, T = 28, 24, 300.
def enc(x):
    u = sorted(x['u'], key=lambda q: abs(q[3] - x['ly']))[:MU]; uk = np.zeros(MU, np.int16); uf = np.zeros((MU, 4), np.float32)
    for i, q in enumerate(u): uk[i] = K.get(q[0], 0); uf[i] = (q[1], q[2] / 540, q[3] / 820, q[4] / 3000)
    o = x['o'][:MO]; ok = np.zeros(MO, np.int16); of = np.zeros((MO, 6), np.float32); sc = np.full(MO, np.nan, np.float32)
    for i, q in enumerate(o): ok[i] = K.get(q[0], 0) if q[0] else 0; of[i] = (q[1] / 540, q[2] / 820, q[3] == 'hold', q[3] == 'race', i == 0, 1); sc[i] = q[4]
    g = np.array([x['el'] / 10, x['es'] / 10, x['ot'], min(1.2, x['t'] / 10800), x['dg'] / 200, x['lx'] / 540, x['ly'] / 820] + [h / 4000 for h in x['tm'] + x['tf']] + [float(h > 0) for h in x['tm'] + x['tf']], np.float32)
    return uk, uf, ok, of, sc, g, np.array([K.get(h, 0) for h in x['h']] + [K.get(x['q'], 0)], np.int16)
D = {0: [], 1: []}
for f in sorted(glob.glob(GL)):
    for l in open(f):
        try: r = json.loads(l)
        except ValueError: continue
        D[int(r['i'] % 10 == 0)] += [enc(x) for x in r['d'] if len(x['o']) > 1]
def st(L): return [torch.from_numpy(np.stack([e[j] for e in L])) for j in range(7)]
TR, TE = st(D[0]), st(D[1]); print('train', len(D[0]), 'held-out', len(D[1]), flush=True)
class Net(nn.Module):
    def __init__(s):
        super().__init__(); E = 8; s.pr = nn.Parameter(torch.from_numpy(PR), requires_grad=False); s.emb = nn.Embedding(len(K) + 1, E); P = NP + E
        s.u1 = nn.Linear(P + 4 + P + 5, W); s.u2 = nn.Linear(W, W); s.h1 = nn.Linear(P, 32)
        s.t1 = nn.Linear(2 * W + P + 6 + 19 + 32, 2 * W); s.t2 = nn.Linear(2 * W, W); s.o = nn.Linear(W, 1); nn.init.zeros_(s.o.weight); nn.init.zeros_(s.o.bias)
    def c(s, k): return torch.cat([s.pr[k], s.emb(k)], -1)
    def forward(s, uk, uf, ok, of, g, h):
        B, O, U = ok.shape[0], ok.shape[1], uk.shape[1]; cu = s.c(uk)[:, None].expand(B, O, U, -1); co = s.c(ok); fu = uf[:, None].expand(B, O, U, 4)
        dx = (fu[..., 1] - of[:, :, None, 0]); dy = (fu[..., 2] - of[:, :, None, 1]) * 820 / 540; pl = 1 - of[:, :, None, 2].expand(B, O, U); d = torch.sqrt(dx ** 2 + dy ** 2 + 1e-6)
        rel = torch.stack([dx * pl, dy * pl, d * pl, torch.exp(-4 * d) * pl, pl], -1)
        z = F.relu(s.u2(F.relu(s.u1(torch.cat([cu, fu, co[:, :, None].expand(B, O, U, -1), rel], -1))))) * (uk > 0)[:, None, :, None]; own = fu[..., :1]
        he = F.relu(s.h1(s.c(h))).sum(1)[:, None].expand(B, O, -1)
        x = torch.cat([(z * own).sum(2) / 4, (z * (1 - own)).sum(2) / 4, co, of, g[:, None].expand(B, O, -1), he], -1)
        return s.o(F.relu(s.t2(F.relu(s.t1(x))))).squeeze(-1)
def batch(S, ix, flip):
    uk, uf, ok, of, sc, g, h = [t[ix] for t in S]; uf, of, g = uf.clone(), of.clone(), g.clone()
    if flip:
        uf[..., 1] = torch.where(uk > 0, 1 - uf[..., 1], uf[..., 1]); pl = (of[..., 5] > 0) & (of[..., 2] < .5); of[..., 0] = torch.where(pl, 1 - of[..., 0], of[..., 0]); g[:, 5] = 1 - g[:, 5]
        for a in (7, 10, 13, 16): g[:, [a, a + 1]] = g[:, [a + 1, a]]
    n = int((of[..., 5] > 0).sum(1).max()); m = int((uk > 0).sum(1).max().clamp(min=1)); return uk[:, :m].long(), uf[:, :m], ok[:, :n].long(), of[:, :n], sc[:, :n], g, h.long()
def ev(net):
    net.eval(); G = [0.] * 3; A = 0; N = len(TE[0])
    with torch.no_grad():
        for i in range(0, N, 512):
            uk, uf, ok, of, sc, g, h = batch(TE, torch.arange(i, min(N, i + 512)), 0); v = net(uk, uf, ok, of, g, h).masked_fill(sc.isnan(), -1e9); s = sc.nan_to_num(-1e9); b = s.max(1).values; r = torch.arange(len(s)); p = v.argmax(1)
            c = lambda q: (q - s[:, 0]).clamp(-3000, 3000).sum().item(); G[0] += c(b); G[1] += c(s[r, p]); A += (p == s.argmax(1)).sum().item()
    net.train(); return 'gain over the usual pick: teacher %.0f, brain %.0f (%.0f%%), same choice %.2f' % (G[0] / N, G[1] / N, 100 * G[1] / G[0], A / N), G[1] / N
net = Net(); print('weights', sum(p.numel() for p in net.parameters() if p.requires_grad)); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=1e-3); N = len(TR[0]); BS = 256; tot = EP * (N // BS); best = -1e9; step = 0
for ep in range(EP):
    pm = torch.randperm(N); L = 0
    for i in range(0, N - BS + 1, BS):
        for q in opt.param_groups: q['lr'] = 1.5e-3 * min(1, step / 200) * (0.5 + 0.5 * np.cos(np.pi * step / tot))
        uk, uf, ok, of, sc, g, h = batch(TR, pm[i:i + BS], random.random() < .5); v = net(uk, uf, ok, of, g, h); mk = sc.isnan(); s = sc.nan_to_num(0.).clamp(-1e5, 1e5); mx = s.masked_fill(mk, -1e9).max(1, keepdim=True).values
        q = torch.softmax(((s - mx).clamp(min=-3000) / T).masked_fill(mk, -1e9), 1); lp = torch.log_softmax(v.masked_fill(mk, -1e9), 1); gap = (s - mx).clamp(min=-3000).masked_fill(mk, 0); w = (-gap.sum(1) / (~mk).sum(1) / 400).clamp(.1, 3)
        loss = (-(q * lp.masked_fill(mk, 0)).sum(1) * w).mean(); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); L += loss.item(); step += 1
    t, gn = ev(net); print('ep', ep + 1, 'loss %.3f' % (L / max(1, N // BS)), t, flush=True)
    if gn > best: best = gn; torch.save({'sd': net.state_dict(), 'W': W, 'K': K}, OUT)
