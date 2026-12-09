# distill_off.py — W1 attack-choice policy distillation (search as TEACHER).
# Data: runs/offteach/rec.jsonl.* — each attack decision: rows (hold + candidates, 110 feats; net reads first nIn), teacher rollout scores sc, net pick.
# Target: softmax(sc / T) over the candidates; model: the shipped valOf MLP (warm start, all layers), listwise cross-entropy + L2 anchor to the start weights.
# Held-out = last 20% of games (by job index). Reports teacher top-1 agreement and mean regret (teacher score lost vs teacher's best), before/after.
# usage: python3 distill_off.py <variants.json key A> <out-variants.json> [T=60] [anchor=1e-3] [iters=400] [nIn=116 to use answer + opponent-model inputs; needs engine bv18-om]
import os
import glob, json, sys, numpy as np
src, out = sys.argv[1], sys.argv[2]; T = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0; LAM = float(sys.argv[4]) if len(sys.argv) > 4 else 1e-3; IT = int(sys.argv[5]) if len(sys.argv) > 5 else 400
V = json.load(open(src)); A = V["A"]; M0 = A["MLP"]; nIn = M0.get("nIn", 104); hb = A.get("holdBias", 0) or 0
mu, sd = np.array(M0["mu"]), np.array(M0["sd"]); H1, H2 = M0["h1n"], M0["h2n"]
NEW = int(sys.argv[6]) if len(sys.argv) > 6 else nIn   # grow the input layer (e.g. 116 = + answer-awareness 6 + opponent-model 6): new columns ZERO-init, mu 0 sd 1
w1_0 = np.array(M0["w1"]).reshape(H1, nIn)
if NEW > nIn: w1_0 = np.concatenate([w1_0, np.zeros((H1, NEW - nIn))], 1); mu = np.concatenate([mu, np.zeros(NEW - nIn)]); sd = np.concatenate([sd, np.ones(NEW - nIn)])
nIn0, nIn = nIn, NEW
P0 = [w1_0, np.array(M0["b1"]), np.array(M0["w2"]).reshape(H2, H1), np.array(M0["b2"]), np.array(M0["w3"]), np.array([M0["b3"]])]
D = [json.loads(l) for f in sorted(glob.glob(os.environ.get("OT_GLOB", "runs/offteach/rec.jsonl.*"))) for l in open(f) if l.strip()]
D = [d for d in D if len(d["sc"]) > 1 and max(d["sc"]) - min(d["sc"]) > 1]
games = sorted({d["i"] for d in D}); cut = set(games[: int(len(games) * 0.8)])
tr = [d for d in D if d["i"] in cut]; te = [d for d in D if d["i"] not in cut]
def pack(S):
    X = np.concatenate([(np.array(d["rows"])[:, :nIn] - mu) / sd for d in S]); seg = np.repeat(np.arange(len(S)), [len(d["sc"]) for d in S])
    sc = np.concatenate([np.array(d["sc"], float) for d in S]); h0 = np.concatenate([[1.0] + [0.0] * (len(d["sc"]) - 1) for d in S]); return X, seg, sc, h0, len(S)
def fwd(P, X):
    Z1 = np.tanh(X @ P[0].T + P[1]); Z2 = np.tanh(Z1 @ P[2].T + P[3]); return Z2 @ P[4] + P[5][0], Z1, Z2
def segsoftmax(v, seg, n):
    m = np.full(n, -1e18); np.maximum.at(m, seg, v); e = np.exp(v - m[seg]); s = np.zeros(n); np.add.at(s, seg, e); return e / s[seg]
def evals(P, S):
    X, seg, sc, h0, n = S; v = fwd(P, X)[0] + hb * h0; agree = 0; regret = 0.0; off = 0
    for k in range(n):
        idx = np.where(seg == k)[0]; p = idx[np.argmax(v[idx])]; b = idx[np.argmax(sc[idx])]; agree += p == b; regret += sc[b] - sc[p]
    return agree / n, regret / n
TR, TE = pack(tr), pack(te)
print(f"decisions train {TR[4]} / held-out {TE[4]} (games {len(cut)} / {len(games) - len(cut)}); T {T} anchor {LAM}")
print("before: held-out agree %.3f regret %.1f | train agree %.3f regret %.1f" % (*evals(P0, TE), *evals(P0, TR)))
X, seg, sc, h0, n = TR; tgt = segsoftmax(sc / T, seg, n)
P = [p.copy() for p in P0]; Mo = [np.zeros_like(p) for p in P]; Vo = [np.zeros_like(p) for p in P]; lr = float(__import__("os").environ.get("LR", "3e-4")); best = (evals(P0, TE)[1], [p.copy() for p in P0], 0)
for it in range(1, IT + 1):
    v, Z1, Z2 = fwd(P, X); q = segsoftmax(v + hb * h0, seg, n); g = (q - tgt) / n          # dCE/dv
    gw3 = Z2.T @ g; gb3 = np.array([g.sum()]); d2 = np.outer(g, P[4]) * (1 - Z2 ** 2); gw2 = d2.T @ Z1; gb2 = d2.sum(0); d1 = (d2 @ P[2]) * (1 - Z1 ** 2); gw1 = d1.T @ X; gb1 = d1.sum(0)
    G = [gw1, gb1, gw2, gb2, gw3, gb3]
    for j in range(6):
        G[j] = G[j] + LAM * (P[j] - P0[j]); Mo[j] = 0.9 * Mo[j] + 0.1 * G[j]; Vo[j] = 0.999 * Vo[j] + 0.001 * G[j] ** 2
        P[j] -= lr * (Mo[j] / (1 - 0.9 ** it)) / (np.sqrt(Vo[j] / (1 - 0.999 ** it)) + 1e-8)
    if it % 50 == 0:
        a, r = evals(P, TE); print(f"it {it}: held-out agree {a:.3f} regret {r:.1f}");
        if r < best[0]: best = (r, [p.copy() for p in P], it)
print(f"best held-out regret {best[0]:.1f} at it {best[2]}")
Pb = best[1]; M = dict(M0); M.update(nIn=nIn, mu=[round(x, 6) for x in mu], sd=[round(x, 6) for x in sd], w1=[round(x, 6) for x in Pb[0].ravel()], b1=[round(x, 6) for x in Pb[1]], w2=[round(x, 6) for x in Pb[2].ravel()], b2=[round(x, 6) for x in Pb[3]], w3=[round(x, 6) for x in Pb[4]], b3=round(float(Pb[5][0]), 6))
B = json.loads(json.dumps(A)); B["MLP"] = M; json.dump({"A": B, "B": A}, open(out, "w")); print("wrote", out, "(A = distilled, B = parent)")
