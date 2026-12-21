# train.py — copy-then-improve step 2b: behaviour cloning of the best bot (all play paths, defense included).
# Heads: act (wait / hand slot 0-3, unaffordable slots masked) and placement (28x18 cell of 30 px + in-cell offset), placement conditioned on the card.
# Wait samples were recorded every 120 ticks; runtime asks every QT ticks -> waits weigh 120/QT so P(play) matches the runtime cadence.
# Held-out = last 10% of games. usage: python3 policy/train.py runs/polrec/data.npz runs/polrec/net.pt [epochs=8] [bot=BEST]
import sys, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
torch.set_num_threads(4); torch.manual_seed(0)
D = np.load(sys.argv[1]); OUT = sys.argv[2]; EP = int(sys.argv[3]) if len(sys.argv) > 3 else 8; WHO = sys.argv[4] if len(sys.argv) > 4 else "BEST"
QT = 30; WAIT_W = 120 / QT; NC, E, GW, GH = 38, 16, 18, 28

class Policy(nn.Module):
    def __init__(s):
        super().__init__()
        s.emb = nn.Embedding(NC, E)
        s.unit = nn.Sequential(nn.Linear(E + 4, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU())
        s.fp = nn.Linear(E + 1, 32)
        s.trunk = nn.Sequential(nn.Linear(24 + 4 * (E + 1) + E + 128 + 32, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU())
        s.act = nn.Linear(256, 5)
        s.place = nn.Sequential(nn.Linear(256 + E, 256), nn.ReLU(), nn.Linear(256, GW * GH + 2))
        s.val = nn.Linear(256, 1)  # value head (BV39 loop step 2): P(win) from this side's visible state
    def forward(s, g, hand, afford, nx, uk, uf, fk, fa):
        ue = s.unit(torch.cat([s.emb(uk), uf], -1)) * (uk > 0).unsqueeze(-1)
        own = (uf[..., :1] > 0.5).float()
        pooled = torch.cat([(ue * own).sum(1), (ue * (1 - own)).sum(1)], -1)
        fpe = (F.relu(s.fp(torch.cat([s.emb(fk), fa.unsqueeze(-1)], -1))) * (fk > 0).unsqueeze(-1)).sum(1)
        he = torch.cat([s.emb(hand), afford.unsqueeze(-1)], -1).flatten(1)
        h = s.trunk(torch.cat([g, he, s.emb(nx), pooled, fpe], -1))
        logits = s.act(h); mask = torch.cat([torch.ones_like(afford[:, :1]), afford], -1)
        return h, logits.masked_fill(mask < 0.5, -1e9)
    def placement(s, h, card):
        return s.place(torch.cat([h, s.emb(card)], -1))

def T(k, dt=None): return torch.tensor(D[k]) if dt is None else torch.tensor(D[k], dtype=dt)
keep = (D["bot"] == WHO) if WHO != "ALL" else np.ones(len(D["bot"]), bool)
g, hand, afford, nx, uk, uf, fk, fa = (T(k)[keep] for k in ["g", "hand", "afford", "nx", "uk", "uf", "fk", "fa"])
act, cell, off, game = T("act")[keep], T("cell")[keep], T("off")[keep], D["game"][keep]
win = T("win", torch.float32)[keep]; VW = 0.5
GRIDMODE = "grid" in D.files and D["grid"][keep].any(); grid = T("grid", torch.int64)[keep] if GRIDMODE else None; print("grid mode", bool(GRIDMODE))
cut = np.quantile(np.unique(game), 0.9); te = torch.tensor(game > cut); tr = ~te
print(f"{WHO}: {int(keep.sum())} samples ({int((act > 0).sum())} plays); train {int(tr.sum())} / held-out {int(te.sum())}")
# value baseline: logistic regression on crowns, tower HP fractions and time (what the hand eval mostly sees)
def bfe(gg): return torch.stack([gg[:, 4], gg[:, 5], gg[:, 6:15:3].sum(1), gg[:, 15:24:3].sum(1), gg[:, 2], gg[:, 2] * (gg[:, 6:15:3].sum(1) - gg[:, 15:24:3].sum(1))], 1)
lr_ = nn.Linear(6, 1); o2 = torch.optim.Adam(lr_.parameters(), 0.05); Xb, Yb = bfe(g[tr]), win[tr]
for _ in range(300): l2 = F.binary_cross_entropy_with_logits(lr_(Xb).squeeze(1), Yb); o2.zero_grad(); l2.backward(); o2.step()
with torch.no_grad(): BASE = F.binary_cross_entropy_with_logits(lr_(bfe(g[te])).squeeze(1), win[te]).item()
print(f"value baseline held-out logloss {BASE:.4f}")
m = Policy(); opt = torch.optim.Adam(m.parameters(), float(__import__("os").environ.get("LR", "1e-3")))
# Self-play AWR (owner 12-21: learn to WIN, not to copy): INIT warm-starts from a net; AWR=beta weights every sample by
# exp((outcome - V_old(state)) / beta), clipped [.2, 5]: winning choices are copied harder, losing ones fade. V_old = INIT's value head.
import os
INIT, AWR = os.environ.get("INIT"), float(os.environ.get("AWR", "0"))
if INIT: m.load_state_dict(torch.load(INIT)); print("warm start", INIT)
ANC = float(os.environ.get("ANCHOR", "0")); TH0 = [q.detach().clone() for q in m.parameters()]  # L2 tether to the warm start
AW_ = torch.ones(len(win))
if AWR > 0:
    m.eval()
    with torch.no_grad():
        for b0 in range(0, len(win), 4096):
            ix = torch.arange(b0, min(b0 + 4096, len(win))); h, _ = m(g[ix], hand[ix], afford[ix], nx[ix], uk[ix], uf[ix], fk[ix], fa[ix])
            AW_[ix] = torch.exp(((win[ix] - torch.sigmoid(m.val(h).squeeze(1))) / AWR)).clamp(0.2, 5.0)
    print(f"AWR beta {AWR}: weight mean {AW_.mean():.3f}, wins {AW_[win > .5].mean():.3f}, losses {AW_[win < .5].mean():.3f}")
def batch_loss(ix, train=True):
    h, lg = m(g[ix], hand[ix], afford[ix], nx[ix], uk[ix], uf[ix], fk[ix], fa[ix])
    if GRIDMODE:  # act head learns only on runtime-cadence grid snapshots (calibrated); placement only on exact play snapshots
        w = grid[ix].float(); p = (act[ix] > 0) & (grid[ix] == 0)
    else:
        w = torch.where(act[ix] == 0, torch.tensor(WAIT_W), torch.tensor(1.0)); p = act[ix] > 0
    w = w * AW_[ix]
    la = (F.cross_entropy(lg, act[ix], reduction="none") * w).sum() / w.sum().clamp(min=1)
    if p.any():
        card = hand[ix][p].gather(1, (act[ix][p] - 1).unsqueeze(1)).squeeze(1)
        pl = m.placement(h[p], card); aw = AW_[ix][p]; lp = (F.cross_entropy(pl[:, :GW * GH], cell[ix][p], reduction="none") * aw).sum() / aw.sum() + F.mse_loss(torch.sigmoid(pl[:, GW * GH:]), off[ix][p])
    else: lp = torch.tensor(0.0)
    lv = F.binary_cross_entropy_with_logits(m.val(h).squeeze(1), win[ix])
    return la, lp + VW * lv, lg, h, lv
idx_tr = torch.nonzero(tr).squeeze(1)
for ep in range(EP):
    m.train(); perm = idx_tr[torch.randperm(len(idx_tr))]; tot = 0
    for b in range(0, len(perm), 512):
        la, lp, _, _, _ = batch_loss(perm[b:b + 512]); loss = la + lp + (ANC * sum(((q - q0) ** 2).sum() for q, q0 in zip(m.parameters(), TH0)) if ANC > 0 else 0); opt.zero_grad(); loss.backward(); opt.step(); tot += loss.item()
    m.eval()
    with torch.no_grad():
        ix = torch.nonzero(te).squeeze(1); la, lp, lg, h, lv = batch_loss(ix, False)
        pred = lg.argmax(1); a = act[ix]; pm = a > 0
        if GRIDMODE:
            gm = grid[ix] == 1; pr = torch.softmax(lg[gm], 1); pp = 1 - pr[:, 0]; ag = a[gm]
            print(f"   grid: expert play rate {(ag > 0).float().mean().item():.3f} vs net mean P(play) {pp.mean().item():.3f}; card right when expert played {(lg[gm][ag > 0][:, 1:].argmax(1) + 1 == ag[ag > 0]).float().mean().item():.3f}")
            pm = pm & (grid[ix] == 0)
        acc_play = (pred[pm] == a[pm]).float().mean().item(); acc_wait = (pred[~pm] == 0).float().mean().item()
        card = hand[ix][pm].gather(1, (a[pm] - 1).unsqueeze(1)).squeeze(1); pc = m.placement(h[pm], card)[:, :GW * GH].argmax(1)
        cx, cy = pc % GW, pc // GW; tx, ty = cell[ix][pm] % GW, cell[ix][pm] // GW
        near = ((cx - tx).abs() <= 1) & ((cy - ty).abs() <= 1)
    print(f"ep {ep}: train loss {tot / (len(perm) / 512):.3f} | held-out act loss {la.item():.3f} place+value loss {lp.item():.3f}, value logloss {lv.item():.4f} (baseline {BASE:.4f}) | same card on plays {acc_play:.3f}, wait when bot waited {acc_wait:.3f}, spot within 1 tile {near.float().mean().item():.3f}")
torch.save(m.state_dict(), OUT); print("saved", OUT)
