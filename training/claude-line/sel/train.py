# sel/train.py — league self-play for the learned look-ahead selector (doctrine: warm start from the best = CHL,
# new part at zero weight, PFSP opponents, outcome reward win 1 / crown .2 / tower-HP .1). REINFORCE with a per-opponent
# baseline, Adam. Every bot at the normal elixir rate (EMUL=1). Bounded: ITERS x GAMES games, then stop.
# usage: python3 sel/train.py ITERS GAMES out_dir
import json, os, sys, random, subprocess, numpy as np
ITERS, GAMES, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
os.makedirs(OUT, exist_ok=True); random.seed(1)
V = json.load(open("runs/polrec/variants.json")); E5 = json.load(open("runs/sprt/e5-variants.json"))
LIB = json.load(open("runs/decklib.json"))
OPP = {"CHL": V["CHL"], "ga9": E5["A"], "ga7": V["BEST"], "adA": {"base": "adA-g3"}, "esb3": {"base": "esb3-g1"}}
NF, T, LR, HPMAX = 78, 60.0, 0.01, 9076.0
st = json.load(open(f"{OUT}/state.json")) if os.path.exists(f"{OUT}/state.json") else \
     {"it": 0, "w": [[0.0] * NF, [0.0] * NF], "m": [[0.0] * NF] * 2, "v": [[0.0] * NF] * 2, "wr": {k: 0.5 for k in OPP}}
w, m, v = [np.array(x) for x in st["w"]], [np.array(x) for x in st["m"]], [np.array(x) for x in st["v"]]
env = dict(os.environ, ENGINE="/home/user/engines/bv39-sel.html", BUILD_VER="39", EMUL="1")
while st["it"] < ITERS:
    it = st["it"]; L = dict(V["CHL"]); L["SEL"] = {"T": T, "w": [list(w[0]), list(w[1])]}
    var = dict(OPP); var["L"] = L; vf = f"{OUT}/var.json"; json.dump(var, open(vf, "w"))
    pw = {k: (1.0 - st["wr"][k] + 0.1) ** 2 for k in OPP}; ks = list(OPP); tot = sum(pw.values())
    jobs = []
    for g in range(GAMES // 2):
        o = random.choices(ks, [pw[k] / tot for k in ks])[0]; seed = 50000000 + it * 1000 + g
        dP, dE = random.randrange(len(LIB)), random.randrange(len(LIB))
        jobs += [{"pair": "L|" + o, "seed": seed, "a": "L", "b": o, "deckP": LIB[dP], "deckE": LIB[dE]},
                 {"pair": "L|" + o, "seed": seed, "a": o, "b": "L", "deckP": LIB[dP], "deckE": LIB[dE]}]
    jf = f"{OUT}/jobs.json"; json.dump(jobs, open(jf, "w"))
    for f in os.listdir(OUT):
        if f.startswith("rec.") or f.startswith("res."): os.remove(f"{OUT}/{f}")
    env["SELREC"] = f"{OUT}/rec"
    ps = [subprocess.Popen(["nice", "-n", "5", "node", "pool.js", jf, f"{OUT}/res.{s}", str(s), "4", vf], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for s in range(4)]
    [p.wait() for p in ps]
    games = [json.loads(l) for s in range(4) if os.path.exists(f"{OUT}/rec.{s}") for l in open(f"{OUT}/rec.{s}")]
    res = {}; G = [np.zeros(NF), np.zeros(NF)]; nd = 0
    for gm in games:
        side = "P" if gm["a"] == "L" else "E"; foe = "E" if side == "P" else "P"; o = gm["b"] if side == "P" else gm["a"]
        win = 1.0 if gm["winner"] == side else (0.0 if gm["winner"] in ("P", "E") else 0.5)
        R = win + 0.2 * (gm["c" + side] - gm["c" + foe]) / 3 + 0.1 * (gm["hp" + side] - gm["hp" + foe]) / HPMAX
        res.setdefault(o, []).append((win, R, gm))
    for o, lst in res.items():
        b = np.mean([x[1] for x in lst]); st["wr"][o] = 0.8 * st["wr"][o] + 0.2 * np.mean([x[0] for x in lst])
        for win, R, gm in lst:
            side = "P" if gm["a"] == "L" else "E"; A = R - b
            for d in gm["d"]:
                if d["s"] != side: continue
                ph = np.array(d["ph"]); p = np.array(d["p"]); G[d["k"]] += (100.0 / d["T"]) * A * (ph[d["c"]] - p @ ph); nd += 1
    t = it + 1
    for k in range(2):  # Adam ascent on expected reward
        g = G[k] / max(1, len(games)); m[k] = 0.9 * m[k] + 0.1 * g; v[k] = 0.999 * v[k] + 0.001 * g * g
        w[k] = w[k] + LR * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    st.update(it=t, w=[list(x) for x in w], m=[list(x) for x in m], v=[list(x) for x in v])
    json.dump(st, open(f"{OUT}/state.json", "w"))
    allw = np.mean([x[0] for l in res.values() for x in l])
    line = f"it {t}: games {len(games)} decisions {nd} learner win {allw:.3f} | " + " ".join(f"{o} {np.mean([x[0] for x in res[o]]):.2f}/{len(res[o])}" for o in sorted(res)) + f" | |w| {np.abs(w[0]).sum():.2f},{np.abs(w[1]).sum():.2f}"
    print(line, flush=True); open(f"{OUT}/log.txt", "a").write(line + "\n")
print("SEL TRAIN DONE")
