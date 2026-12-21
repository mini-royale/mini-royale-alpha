# mkbv40bots.py — candidate on live BV39 (owner go 12-21 via Muse): (1) normal Master + Champion at elixir rate 1.0 every level
# (no hidden multiplier; Challenger and Easy/Medium unchanged); (2) pocket deep-edge formation clamp for BOTH colours
# (was E-bot-only: P formations landed ~23 px deeper). BUILD_VER 39 -> 40. NOT FOR UPLOAD without owner go.
# usage: python3 mkbv40bots.py index.html out.html
import sys
s = open(sys.argv[1]).read()
a = "  var bl = BOT_LEVELS[t]; if(bl) return bl[botLevel - 1]();"
assert s.count(a) == 1
s = s.replace(a, "  var bl = BOT_LEVELS[t]; if(bl){ var bp = bl[botLevel - 1](); if((t === \"master\" || t === \"champ\") && bp && bp.eMul !== 1){ var nk = t + botLevel, nc = NORM_EMUL_CACHE[nk]; if(!nc || nc.src !== bp){ var cl = JSON.parse(JSON.stringify(bp)); cl.eMul = 1.0; nc = NORM_EMUL_CACHE[nk] = { src: bp, p: cl }; } return nc.p; } return bp; } // BV40 (owner 12-21): normal Master/Champion play at elixir rate 1.0 at every level — no hidden elixir edge")
s = s.replace("function profForTier(t){", "var NORM_EMUL_CACHE = {};\nfunction profForTier(t){", 1)
b = "    if(side===\"E\" && (mode === \"ai\" || TRAINING)){ var aimDeepBot = (y > RIVER && y <= pkE5 && foeT && foeT[aLane] && !foeT[aLane].alive); if(!aimDeepBot && mxY + gy > RIVER) gy = (RIVER - 4) - mxY; if(aimDeepBot && mxY + gy > pkE5) gy = pkE5 - mxY; }"
assert s.count(b) == 1
s = s.replace(b, "    if(aimDeep && side===\"E\" && mxY + gy > pkE5) gy = pkE5 - mxY; if(aimDeep && side===\"P\" && mnY + gy < pkP5) gy = pkP5 - mnY; /* BV40 parity: the deep pocket edge holds the whole formation for BOTH colours in every mode (was E-bot-only; P formations landed ~23 px deeper) */")
c = "var BUILD_VER = 39;"
assert s.count(c) == 1
s = s.replace(c, "var BUILD_VER = 40; /* BV40 bots candidate (on live BV39): normal Master/Champion elixir 1.0 every level; pocket deep-edge formation clamp both colours. NOT UPLOADED. */")
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
