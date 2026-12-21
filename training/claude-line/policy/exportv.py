# exportv.py — net.pt (with value head) -> variants {A: base + VNET (value at look-ahead horizon, weight VK), B: base}
# usage: python3 policy/exportv.py net.pt variants.json BASE VK out-variants.json
import sys, json, torch
sd = torch.load(sys.argv[1]); V = json.load(open(sys.argv[2])); base = sys.argv[3]; VK = float(sys.argv[4])
cards = [c[0] for c in json.load(open("runs/polrec/cards.json"))]
W = {k: [round(x, 5) for x in v.flatten().tolist()] for k, v in sd.items() if not k.startswith("place") and not k.startswith("act")}
W["shape"] = {k: list(sd[k].shape) for k in W}; W["cards"] = cards
a = dict(V[base]); a["VNET"] = W; a["VK"] = VK
json.dump({"A": a, "B": V[base]}, open(sys.argv[5], "w")); print("value-net params", sum(sd[k].numel() for k in W["shape"]), "->", sys.argv[5])
