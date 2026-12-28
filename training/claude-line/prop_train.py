# prop_train.py <recdir[,older recdir..]> <out.json> [epochs] (keys.json and the held-out games come from the FIRST dir; older dirs only add training data): PROP1 = proposal net for defense options. Input = own-frame board as a set of units + globals + one option; output = predicted teacher advantage over the usual pick.
# Lane mirrored so the attacked lane is always left. Split by GAME (every 8th game held out). Labels are single noisy tries, so compare with the held-out baselines, not with 0 regret.
import json, glob, sys, numpy as np, torch, torch.nn as nn
DS, out = sys.argv[1].split(','), sys.argv[2]; D = DS[0]; EP = int(sys.argv[3]) if len(sys.argv) > 3 else 12; torch.manual_seed(1); torch.set_num_threads(4)
K = json.load(open(D + '/keys.json')); KI = {k: i for i, k in enumerate(K)}; NK = len(K); TG = {'ans': 0, 'hold': 1, 'race': 2}
NEW = set(K[37:]); NW = []; U, UL, GL, O, OL, S, HO = [], [], [], [], [], [], []
for f in [f for d in DS for f in sorted(glob.glob(d + '/g.?'))]:
    for l in open(f):
        try: g = json.loads(l)
        except ValueError: continue  # last line cut when a recording is stopped
        for x in g['d']:
            if len(x['o']) < 2: continue
            fl = x['ax'] >= 270; X = (lambda v: (540 - v if fl else v) / 540); tm, tf = x['tm'], x['tf']
            if fl: tm = [tm[1], tm[0], tm[2]]; tf = [tf[1], tf[0], tf[2]]
            us = [(KI[u[0]] + (0 if u[1] else NK), X(u[2]), u[3] / 820, u[4] / 2000) for u in x['u'] if u[0] in KI][:40]
            hand = [0.] * NK
            for k in x['h']:
                if k in KI: hand[KI[k]] = 1.
            U.append(us); GL.append([x['el'] / 10, x['es'] / 10, x['ot'], x['t'] / 10800] + [v / 2534 for v in tm + tf] + [X(x['lx']), x['ly'] / 820, min(x['dg'], 2000) / 1000] + hand)
            os_ = [(NK if o[0] is None else KI[o[0]], X(o[1]) if o[0] else 0, o[2] / 820, TG[o[3]], 1. if i == 0 else 0.) for i, o in enumerate(x['o'])]; s = np.array([o[4] for o in x['o']], float); s = np.where(s < -1e17, s[0] - 3000, s)
            O.append(os_); S.append(np.clip(s - s[0], -3000, 3000) / 500); HO.append(f.startswith(D + '/') and g['i'] % 8 == 7); NW.append(any(k in NEW for k in [u[0] for u in x['u']] + [o[0] for o in x['o']]))
N = len(S); HO = np.array(HO); MO = max(map(len, O)); MU = 40; print(N, 'decisions, held out', HO.sum(), 'max options', MO, flush=True)
uk = np.full((N, MU), 2 * NK); uf = np.zeros((N, MU, 3), 'f'); ok = np.full((N, MO), NK); of = np.zeros((N, MO, 6), 'f'); sc = np.zeros((N, MO), 'f'); m = np.zeros((N, MO), bool)
for i in range(N):
    for j, u in enumerate(U[i]): uk[i, j] = u[0]; uf[i, j] = u[1:]
    for j, o in enumerate(O[i]): ok[i, j] = o[0]; of[i, j, :2] = o[1:3]; of[i, j, 2 + o[3]] = 1; of[i, j, 5] = o[4]; sc[i, j] = S[i][j]; m[i, j] = 1
T = lambda a: torch.tensor(a); uk, uf, ok, of, sc, m, G = map(T, (uk, uf, ok, of, sc, m, np.array(GL, 'f'))); NG = G.shape[1]
class Net(nn.Module):
    def __init__(s, e=24, h=64, c=96):
        super().__init__(); s.ue = nn.Embedding(2 * NK + 1, e, padding_idx=2 * NK); s.oe = nn.Embedding(NK + 1, e); s.u1 = nn.Linear(e + 3, h); s.uo = nn.Linear(e + 3 + e + 6 + 2, h); s.g1 = nn.Linear(NG + h, c); s.o1 = nn.Linear(c + h + e + 6, c); s.o2 = nn.Linear(c, 1); nn.init.zeros_(s.o2.weight); nn.init.zeros_(s.o2.bias)
    def forward(s, uk, uf, ok, of, G):
        n, a, b = uk.shape[0], uk.shape[1], ok.shape[1]; w = (uk < 2 * NK).float(); ue = torch.cat([s.ue(uk), uf], -1); oe = torch.cat([s.oe(ok), of], -1)
        z = (torch.relu(s.u1(ue)) * w[..., None]).sum(1) / 8; st = torch.relu(s.g1(torch.cat([G, z], -1)))
        rel = uf[:, None, :, :2] - of[:, :, None, :2]; pr = torch.cat([ue[:, None].expand(n, b, a, -1), oe[:, :, None].expand(n, b, a, -1), rel], -1); q = (torch.relu(s.uo(pr)) * w[:, None, :, None]).sum(2) / 8
        return s.o2(torch.relu(s.o1(torch.cat([st[:, None].expand(n, b, -1), q, oe], -1))))[..., 0]
tr, te = np.where(~HO)[0], np.where(HO)[0]; NW = torch.tensor(NW); print('held-out decisions with a new card', NW[te].sum().item()); net = Net(); print('weights', sum(p.numel() for p in net.parameters())); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=1e-3); STEPS = EP * (len(tr) // 256); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=STEPS + 1)
import os
def load(f):  # WARM=<net.json>: start from this net; its own held-out score is printed first (the bar to beat)
    W0 = json.load(open(f)); assert W0['k'] == K; net.load_state_dict({n: torch.tensor(W0[n.replace('.weight', 'w').replace('.bias', 'b')]).reshape(p.shape) for n, p in net.named_parameters()})
def pred(ix):
    net.eval()
    with torch.no_grad(): r = torch.cat([net(uk[i], uf[i], ok[i], of[i], G[i]) for i in np.array_split(ix, len(ix) // 1024 + 1)])
    net.train(); return r - r[:, :1]
def ev():
    v = pred(te).masked_fill(~m[te], -1e9); s = sc[te].masked_fill(~m[te], -1e9); p = v.argmax(1); take = s.gather(1, p[:, None])[:, 0]; v2 = v.clone(); v2[:, 0] = -1e9; p2 = v2.topk(2, 1).indices; o1 = torch.maximum(s[:, 0], s.gather(1, p2[:, :1])[:, 0]); o2 = torch.maximum(o1, s.gather(1, p2[:, 1:])[:, 0]) if MO > 2 else o1
    print('  held-out gain over usual pick (x500 score): net alone %.3f | usual+1 checked %.3f | usual+2 checked %.3f | every option %.3f | net keeps usual %.2f' % (take.mean(), o1.mean(), o2.mean(), s.max(1).values.mean(), (p == 0).float().mean()), flush=True); w = NW[te]; print('    of these, with a new card: net alone %.3f | usual+1 %.3f | usual+2 %.3f' % (take[w].mean(), o1[w].mean(), o2[w].mean()), flush=True); return take.mean().item()
def rnd():  # same check with RANDOM options: what the noisy max gives for free
    s = sc[te].masked_fill(~m[te], -1e9); r = torch.rand(s.shape).masked_fill(~m[te], -1); r[:, 0] = -1; q = r.topk(2, 1).indices; a = torch.maximum(s[:, 0], s.gather(1, q[:, :1])[:, 0]); b = torch.maximum(a, s.gather(1, q[:, 1:])[:, 0])
    print('  RANDOM baseline: usual+1 checked %.3f | usual+2 checked %.3f' % (a.mean(), b.mean()), flush=True)
rnd()
best = -9; st = 0
if os.environ.get('WARM'): load(os.environ['WARM']); print('START NET on the same held-out games:'); ev()
for ep in range(EP):
    for i in np.array_split(np.random.permutation(tr), len(tr) // 256):
        if st >= STEPS: break
        v = net(uk[i], uf[i], ok[i], of[i], G[i]); mi = m[i]; v = v - v[:, :1]; hub = nn.functional.smooth_l1_loss(v[mi], sc[i][mi]); tg = torch.softmax((sc[i] / .6).masked_fill(~mi, -1e9), 1); ce = -(tg * torch.log_softmax(v.masked_fill(~mi, -1e9), 1).masked_fill(~mi, 0)).sum(1).mean(); loss = hub + .3 * ce; opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); sch.step(); st += 1
    print('epoch', ep + 1, 'loss %.4f' % loss.item()); a = ev()
    if a > best: best = a; R = lambda t: [float('%.5g' % z) for z in t.detach().flatten().tolist()]; W = {'k': K, 'e': 24, 'h': 64, 'c': 96}; [W.__setitem__(n.replace('.weight', 'w').replace('.bias', 'b'), R(p)) for n, p in net.named_parameters()]; json.dump(W, open(out, 'w'))
    if a == best: tj = te[:4]; json.dump({'v': pred(tj).tolist(), 'n': [len(O[i]) for i in tj], 'ix': tj.tolist()}, open(out + '.check', 'w'))
print('best net-alone gain %.3f' % best)
