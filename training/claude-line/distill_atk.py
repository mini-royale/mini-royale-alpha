# distill_atk.py — W1 attack distillation v2: a small ZERO-INIT residual head on the attack choice (MLP untouched), v = MLP(row) + head(row).
# Data: runs/offteach*/rec.jsonl.* (116-wide rows on bv18-om). Only clear teacher verdicts (best - 2nd best >= MARGIN) train the head.
# Loss: listwise CE vs one-hot teacher best, on logits (MLP + head)/TEMP; L2 on head. Held-out = last 20% of games. Reports agree/regret on ALL held-out decisions.
# usage: python3 distill_atk.py <variants.json (key A = parent)> <out-variants.json> [MARGIN=120] [H=16] [l2=1e-3] [iters=600] [lr=3e-3]
import glob, json, sys, numpy as np
src, out = sys.argv[1], sys.argv[2]; MARGIN = float(sys.argv[3]) if len(sys.argv) > 3 else 120; H = int(sys.argv[4]) if len(sys.argv) > 4 else 16
L2 = float(sys.argv[5]) if len(sys.argv) > 5 else 1e-3; IT = int(sys.argv[6]) if len(sys.argv) > 6 else 600; LR = float(sys.argv[7]) if len(sys.argv) > 7 else 3e-3
V = json.load(open(src)); A = V["A"]; M = A["MLP"]; nM = M.get("nIn", 104); hb = A.get("holdBias", 0) or 0; NIN = int(__import__("os").environ.get("NIN", "116"))
mu0, sd0 = np.array(M["mu"]), np.array(M["sd"]); W1 = np.array(M["w1"]).reshape(M["h1n"], nM); W2 = np.array(M["w2"]).reshape(M["h2n"], M["h1n"]); w3 = np.array(M["w3"])
def mlp(R): Z1 = np.tanh(((R[:, :nM] - mu0) / sd0) @ W1.T + M["b1"]); Z2 = np.tanh(Z1 @ W2.T + M["b2"]); return Z2 @ w3 + M["b3"]
D = [dict(json.loads(l), i=f.split("/")[1] + ":%04d" % json.loads(l)["i"]) for f in sorted(glob.glob(__import__("os").environ.get("OFFGLOB", "runs/offteach*/rec.jsonl.*"))) for l in open(f) if l.strip()]  # all teacher batches; game ids tagged by batch
D = [d for d in D if len(d["sc"]) > 1 and all(len(r) == NIN for r in d["rows"])]
games = sorted({d["i"] for d in D}); cut = set(games[: int(len(games) * 0.8)])
def pack(S):
    R = np.concatenate([np.array(d["rows"], float) for d in S]); seg = np.repeat(np.arange(len(S)), [len(d["sc"]) for d in S]); sc = np.concatenate([np.array(d["sc"], float) for d in S])
    h0 = np.concatenate([[1.0] + [0.0] * (len(d["sc"]) - 1) for d in S]); return R, seg, sc, mlp(R) + hb * h0, len(S)
tr_all = [d for d in D if d["i"] in cut]; te = [d for d in D if d["i"] not in cut]
def clear(d): s = sorted(d["sc"]); return s[-1] - s[-2] >= MARGIN
tr = [d for d in tr_all if clear(d)]
R, seg, sc, base, n = pack(tr); TE = pack(te)
mu = R.mean(0); sd = R.std(0) + 1e-3
def evals(P, S):
    R_, seg_, sc_, base_, n_ = S; v = base_ + head(P, R_)[0]; ag = 0; rg = 0.0
    for k in range(n_):
        idx = np.where(seg_ == k)[0]; p = idx[np.argmax(v[idx])]; b = idx[np.argmax(sc_[idx])]; ag += p == b; rg += sc_[b] - sc_[p]
    return ag / n_, rg / n_
def head(P, R_): Z = np.tanh(((R_ - mu) / sd) @ P[0].T + P[1]); return Z @ P[2] + P[3], Z
rng = np.random.default_rng(11); P = [rng.normal(0, 0.1, (H, NIN)), np.zeros(H), np.zeros(H), 0.0]
print(f"train clear decisions {n} (of {len(tr_all)}), held-out {TE[4]} (all); margin {MARGIN} H {H}")
print("before: held-out agree %.3f regret %.1f" % evals(P, TE))
X = (R - mu) / sd; best = np.zeros(len(seg)); 
for k in range(n): idx = np.where(seg == k)[0]; best[idx[np.argmax(sc[idx])]] = 1
m = [np.zeros_like(P[0]), np.zeros(H), np.zeros(H), 0.0]; v2 = [np.zeros_like(P[0]), np.zeros(H), np.zeros(H), 0.0]; keep = (evals(P, TE)[1], [p.copy() if hasattr(p, "copy") else p for p in P], 0)
for it in range(1, IT + 1):
    Z = np.tanh(X @ P[0].T + P[1]); v = base + Z @ P[2] + P[3]
    mx = np.full(n, -1e18); np.maximum.at(mx, seg, v); e = np.exp(v - mx[seg]); ssum = np.zeros(n); np.add.at(ssum, seg, e); q = e / ssum[seg]
    g = (q - best) / n
    G = [((np.outer(g, P[2]) * (1 - Z ** 2)).T @ X) + L2 * P[0], (np.outer(g, P[2]) * (1 - Z ** 2)).sum(0), Z.T @ g + L2 * P[2], g.sum()]
    for j in range(4):
        m[j] = 0.9 * m[j] + 0.1 * G[j]; v2[j] = 0.999 * v2[j] + 0.001 * G[j] ** 2; P[j] = P[j] - LR * (m[j] / (1 - 0.9 ** it)) / (np.sqrt(v2[j] / (1 - 0.999 ** it)) + 1e-8)
    if it % 100 == 0:
        a, r = evals(P, TE); print(f"it {it}: held-out agree {a:.3f} regret {r:.1f}")
        if r < keep[0]: keep = (r, [p.copy() if hasattr(p, "copy") else p for p in P], it)
print(f"best held-out regret {keep[0]:.1f} at it {keep[2]}")
Pb = keep[1]; B = json.loads(json.dumps(A))
B["ATKNET"] = { "n": NIN, "h": H, "mu": [round(float(x), 5) for x in mu], "sd": [round(float(x), 5) for x in sd], "w1": [round(float(x), 6) for x in Pb[0].ravel()], "b1": [round(float(x), 6) for x in Pb[1]], "w2": [round(float(x), 6) for x in Pb[2]], "b2": round(float(Pb[3]), 6) }
json.dump({"A": B, "B": A}, open(out, "w")); print("wrote", out, "(A = parent + attack head, B = parent)")
