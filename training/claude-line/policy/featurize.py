# featurize.py — copy-then-improve step 2a: recorder JSONL (runs/polrec/pol.*) -> numpy arrays.
# Everything is in the bot's own brain frame (own half = small y). Visible info only.
# usage: python3 policy/featurize.py runs/polrec/pol.* -> runs/polrec/data.npz
import json, sys, numpy as np
CARDS = json.load(open("runs/polrec/cards.json"))          # [key, cost, spell, building, hp]
KID = {c[0]: i + 1 for i, c in enumerate(CARDS)}            # 0 = none
COST = {c[0]: c[1] for c in CARDS}
MAXU, MAXF, GW, GH = 24, 8, 18, 28                          # units kept (nearest our king first), foe recent plays, placement grid 30 px
AW, AH = 540, 820

def row(x):
    o = x["o"]; el = o["el"]
    g = [el / 10, o["fe"] / 10, min(o["t"], 300) / 180, o["ot"], o["cr"][0] / 3, o["cr"][1] / 3]
    for tw in o["tw"] + o["ft"]: g += [tw[0] / tw[1] if tw[1] else 0, 1.0 if tw[2] == 1 else 0.0, 1.0 if tw[2] == -1 else 0.0]
    hand = [KID.get(k, 0) for k in o["hand"][:4]] + [0] * (4 - len(o["hand"][:4]))
    afford = [1.0 if (k and COST.get(k, 99) <= el + (0.4 if x.get("g") else 1e-6)) else 0.0 for k in (o["hand"][:4] + [None] * 4)[:4]]
    nx = KID.get(o["nx"], 0)
    us = sorted(o["u"], key=lambda u: u[3])[:MAXU]            # closest to our side first
    uk = np.zeros(MAXU, np.int64); uf = np.zeros((MAXU, 4), np.float32)
    for i, u in enumerate(us): uk[i] = KID.get(u[1], 0); uf[i] = [u[0], u[2] / AW, u[3] / AH, u[4]]
    fp = o["fp"][-MAXF:]; fk = np.zeros(MAXF, np.int64); fa = np.zeros(MAXF, np.float32)
    for i, p in enumerate(fp): fk[i] = KID.get(p[0], 0); fa[i] = min(max(o["t"] - p[1], 0), 30) / 30
    if x["a"] is None: act, cell, off = 0, 0, (0.0, 0.0)
    else:
        hi, key, ax, ay = x["a"]; act = hi + 1
        cx, cy = min(max(int(ax // 30), 0), GW - 1), min(max(int(ay // 30), 0), GH - 1)
        cell = cy * GW + cx; off = ((ax - cx * 30) / 30, (ay - cy * 30) / 30)
    return g, hand, afford, nx, uk, uf, fk, fa, act, cell, off

QT = 30; SOON = 0.4  # elixir gained in 30 ticks is <= ~0.36 (double elixir): a card is "playable this ask" if cost <= elixir + SOON
def games(f):  # the recorder appends one game at a time -> consecutive lines share "i"
    cur, buf = None, []
    for l in open(f):
        try: x = json.loads(l)
        except Exception: continue
        if x["i"] != cur and buf: yield buf; buf = []
        cur = x["i"]; buf.append(x)
    if buf: yield buf

def main(files, out):
    G, H, A, N, UK, UF, FK, FA, ACT, CELL, OFF, W, GAME, BOT, GRID = ([] for _ in range(15))
    for f in files:
        for gm in games(f):
            plays = {"P": sorted([x for x in gm if x["a"] and not x.get("g")], key=lambda x: x["k"]), "E": []}
            plays["E"] = sorted([x for x in gm if x["a"] and x["s"] == "E" and not x.get("g")], key=lambda x: x["k"]); plays["P"] = [x for x in plays["P"] if x["s"] == "P"]
            for x in gm:
                if x.get("g"):  # grid snapshot (runtime cadence): label = first play of this side in [k, k+QT)
                    nxt = next((p for p in plays[x["s"]] if x["k"] <= p["k"] < x["k"] + QT), None)
                    if nxt and (nxt["a"][1] not in x["o"]["hand"] or COST.get(nxt["a"][1], 99) > x["o"]["el"] + SOON): nxt = None  # not in hand / not affordable within the window -> wait
                    if nxt: x = dict(x, a=[x["o"]["hand"].index(nxt["a"][1])] + nxt["a"][1:])
                g, hand, afford, nx, uk, uf, fk, fa, act, cell, off = row(x)
                G.append(g); H.append(hand); A.append(afford); N.append(nx); UK.append(uk); UF.append(uf); FK.append(fk); FA.append(fa)
                ACT.append(act); CELL.append(cell); OFF.append(off); W.append(x["w"]); GAME.append(x["i"]); BOT.append(x["bot"]); GRID.append(1 if x.get("g") else 0)
    np.savez_compressed(out, g=np.array(G, np.float32), hand=np.array(H, np.int64), afford=np.array(A, np.float32), nx=np.array(N, np.int64),
        uk=np.array(UK), uf=np.array(UF), fk=np.array(FK), fa=np.array(FA), act=np.array(ACT, np.int64), cell=np.array(CELL, np.int64),
        off=np.array(OFF, np.float32), win=np.array(W, np.float32), game=np.array(GAME, np.int64), bot=np.array(BOT), grid=np.array(GRID, np.int8))
    print(out, len(G), "samples,", int((np.array(ACT) > 0).sum()), "plays")

if __name__ == "__main__":
    main(sys.argv[1:-1], sys.argv[-1])
