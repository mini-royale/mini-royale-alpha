# export.py — trained clone (net.pt) -> JSON weights for the engine's polBrain (D.POLICY). Also writes a variants file
# with the policy bot "POL" (base profile = the cloned bot, for deck/levels only) and the original "BEST".
# usage: python3 policy/export.py runs/polrec/net1.pt runs/polrec/variants.json runs/polrec/pol1-variants.json
import sys, json, torch
sd = torch.load(sys.argv[1]); V = json.load(open(sys.argv[2]))
cards = [c[0] for c in json.load(open("runs/polrec/cards.json"))]
W = {k: [round(x, 5) for x in v.flatten().tolist()] for k, v in sd.items()}
W["shape"] = {k: list(v.shape) for k, v in sd.items()}; W["cards"] = cards
pol = dict(V["BEST"]); pol["POLICY"] = W
json.dump({"A": pol, "B": V["BEST"]}, open(sys.argv[3], "w"))
print("params", sum(v.numel() for v in sd.values()), "->", sys.argv[3])
