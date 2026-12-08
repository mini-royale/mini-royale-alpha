# distill.py — expert iteration, step 1: teach the DEFNET head what the defense lookahead judges.
# Data: runs/es18/rec/dec.bin.def.* (55 float32 = [label, job, seat, holdSc, n, ro0, 24 f0, ro1, 24 f1]).
# For decisions where the lookahead rolled two answers, the target is which one its rollout scored higher.
# Model: score = heuristic sc + net(f), net = 24 -> 16 tanh -> 1 with a ZERO-INIT output layer (starts = heuristic).
# Loss: logistic on the score difference, weighted by the rollout margin (clear verdicts count more).
# Held-out = the last 20% of records (later games). Prints agreement of heuristic vs net-adjusted ranking; writes DEFNET json.
# usage: python3 distill.py [out.json]
import glob, sys, json, numpy as np
R = 55
X = np.concatenate([np.fromfile(f, dtype=np.float32) for f in sorted(glob.glob("runs/teacher/rec/dec.bin.def.*" if __import__("os").environ.get("TEACH") else "runs/es18/rec/dec.bin.def.*"))]).reshape(-1, R).astype(np.float64)
X = X[(X[:, 4] == 2)]
ro0, f0, ro1, f1 = X[:, 5], X[:, 6:30], X[:, 30], X[:, 31:55]
import os; MARGIN = float(os.environ.get('MARGIN', '0'))  # MARGIN=120: only verdicts as clear as the lookahead's own override bar
ok = np.isfinite(ro0) & np.isfinite(ro1) & (np.abs(ro1 - ro0) > max(1e-6, MARGIN)); ro0, f0, ro1, f1 = ro0[ok], f0[ok], ro1[ok], f1[ok]
y = (ro1 > ro0).astype(np.float64); w = np.minimum(np.abs(ro1 - ro0) / 120.0, 1.0)
n = len(y); cut = int(n * 0.8); tr, te = slice(0, cut), slice(cut, n)
sc0, sc1 = f0[:, 23] * 10, f1[:, 23] * 10
rng = np.random.default_rng(7); H = 16
W1 = rng.normal(0, 0.3, (H, 24)); b1 = np.zeros(H); w2 = np.zeros(H)
def fwd(F): Z = np.tanh(F @ W1.T + b1); return Z @ w2, Z
def acc(sl, use):
    if not use: d = sc1[sl] - sc0[sl]
    else: d = (sc1[sl] + fwd(f1[sl])[0]) - (sc0[sl] + fwd(f0[sl])[0])
    pred = (d > 0).astype(float); return float((w[sl] * (pred == y[sl])).sum() / w[sl].sum()), float((pred == y[sl]).mean())
print(f"records {n} (train {cut}, held-out {n - cut}); alt-better share {y.mean():.3f}")
print("heuristic  held-out agreement (margin-weighted, plain): %.3f %.3f" % acc(te, False))
P = [W1, b1, w2]; M = [np.zeros_like(p) for p in P]; V = [np.zeros_like(p) for p in P]; lr = 0.01
for it in range(1, 801):
    o0, Z0 = fwd(f0[tr]); o1, Z1 = fwd(f1[tr]); d = (sc1[tr] + o1) - (sc0[tr] + o0)
    p = 1 / (1 + np.exp(-np.clip(d, -30, 30))); g = w[tr] * (p - y[tr]) / w[tr].sum()   # dLoss/dd
    gw2 = Z1.T @ g - Z0.T @ g
    gZ1 = np.outer(g, w2) * (1 - Z1 ** 2); gZ0 = -np.outer(g, w2) * (1 - Z0 ** 2)
    gW1 = gZ1.T @ f1[tr] + gZ0.T @ f0[tr]; gb1 = gZ1.sum(0) + gZ0.sum(0)
    for k, gr in enumerate([gW1, gb1, gw2]):
        M[k] = 0.9 * M[k] + 0.1 * gr; V[k] = 0.999 * V[k] + 0.001 * gr ** 2
        P[k] -= lr * (M[k] / (1 - 0.9 ** it)) / (np.sqrt(V[k] / (1 - 0.999 ** it)) + 1e-8)
    if it % 200 == 0: print(f"  step {it}: train %.3f  held-out %.3f (weighted)" % (acc(tr, True)[0], acc(te, True)[0]))
print("net-adjusted held-out agreement (margin-weighted, plain): %.3f %.3f" % acc(te, True))
out = sys.argv[1] if len(sys.argv) > 1 else "runs/es18/defnet.json"
json.dump({"nIn": 24, "h": H, "w1": W1.flatten().round(6).tolist(), "b1": b1.round(6).tolist(), "w2": w2.round(6).tolist(), "b2": 0}, open(out, "w"))
print("wrote", out)
