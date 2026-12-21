# fixes/mkfix.py — targeted brain fixes from loss review, each behind a profile gene (absent gene = live behaviour, byte-identical play).
# usage: python3 fixes/mkfix.py <in.html> <out.html>
# FIX1 punish window (sin 6 passivity: CHL leaves 74% of rich-vs-broke openings unpunished, sel1 sins 600 g):
#   D.punishAdv replaces the hard-coded 3.5 elixir advantage that starts a push, D.punishMin the 6-elixir floor.
import sys
s = open(sys.argv[1]).read()
a = "(brain>=2 && advantage >= 3.5 && ELIX() >= 6)"
assert s.count(a) == 1
s = s.replace(a, "(brain>=2 && advantage >= (D.punishAdv == null ? 3.5 : D.punishAdv) && ELIX() >= (D.punishMin == null ? 6 : D.punishMin))")
# FIX2 bridge spam (owner 12-21; CHL calm troop plays: 73% at the bridge, 2.5% in the back, 1250 games of pol4):
#   split pressure fires 75% of calm ticks at >=5.5 elixir, cheap units at y 340 / Hog at 392. Genes: D.splitP (chance), D.splitEl (elixir bar), D.splitY (placement y).
a = "if(brain>=3 && ELIX() >= 5.5 && cold.danger < 8 && sRand() < 0.75 && !holdOpen"
assert s.count(a) == 1
s = s.replace(a, "if(brain>=3 && ELIX() >= (D.splitEl == null ? 5.5 : D.splitEl) && cold.danger < 8 && sRand() < (D.splitP == null ? 0.75 : D.splitP) && !holdOpen")
a = "if(splitI>=0){ PC(splitI, cold.x, 340); return; }"
assert s.count(a) == 1
s = s.replace(a, "if(splitI>=0){ PC(splitI, cold.x, D.splitY == null ? 340 : D.splitY); return; }")
# FIX3 defend in our half (owner 12-21 "spams the bridge"; CHL troop plays with foe units approaching on THEIR side (y 410-560):
#   86% placed at the bridge, 1641/1902, pol4 shard 0). placeFor aims at foe lead y minus an offset, so a foe still across the river
#   pulls the defender to the bridge (clamp 400). Gene D.defCap: max defender y for non-buildings (default 400 = live).
a = "      if(py > 400) py = 400; if(py < 120) py = 120;\n      return [px, py];"
assert s.count(a) == 1
s = s.replace(a, "      if(py > 400) py = 400; if(py < 120) py = 120;\n      if(D.defCap != null && !cc.building && py > D.defCap) py = D.defCap;\n      return [px, py];")
# FIX4 answer the support, not the tank (sin 4; CHL poorTroop 44%: first target a tank with a damage-dealer within 200 px).
#   Gene D.supAim: vs a tank push with support behind, ranged/splash/swarm defenders are placed on the support unit.
a = "      wincon:A.wincon, tank:A.tank, swarm:A.swarm, berserker:A.berserker };"
assert s.count(a) == 1
s = s.replace(a, a + "\n    if(D.supAim && A.tank && A.lead){ var supU = null; A.units.forEach(function(u){ var cu = CARDS[u.key]; if(u !== A.lead && cu && cu.hp < 1300 && cu.dmg >= 100 && Math.hypot(u.x - A.lead.x, u.y - A.lead.y) <= 200 && (!supU || Y(u.y) < Y(supU.y))) supU = u; }); P.sup = supU; }")
a = "    function placeFor(cc){\n      var px, py;"
assert s.count(a) == 1
s = s.replace(a, a + "\n      if(D.supAim && P.sup && !cc.building && cc.hp < 1300 && (cc.range > 40 || cc.splash > 0 || isSwarm(cc))){ px = P.sup.x; py = Math.max(150, Y(P.sup.y) - (cc.range > 40 ? 110 : 40)); if(py > 400) py = 400; if(D.defCap != null && py > D.defCap) py = D.defCap; return [px, py]; }")
# FIX5 cheaper answers (sin 2 negative trades: CHL answers 21% of exchanges for >= push cost + 2). The defense ranker only docks
#   an answer costing > threat value + 3.5, at 0.35/elixir (the live copy of this line; a second copy at 0.25 is not reached live). Genes D.ovpT (threshold), D.ovpK (per-elixir penalty), D.ovpD (danger ceiling; live 90 skips almost every real defense).
a = "      if(A.danger < 90 && c.cost > A.value + 3.5) s -= (c.cost - A.value - 3.5)*0.35; // overkill discipline"
assert s.count(a) == 1
s = s.replace(a, "      if(A.danger < (D.ovpD == null ? 90 : D.ovpD) && c.cost > A.value + (D.ovpT == null ? 3.5 : D.ovpT)) s -= (c.cost - A.value - (D.ovpT == null ? 3.5 : D.ovpT))*(D.ovpK == null ? 0.35 : D.ovpK); // overkill discipline")
# REC hook (training-only, no play change): the sliced defense look-ahead (the live path) never called __mrRecDef; record its verdicts.
a = "          var bSc = sc[0] + 120, bC = null; if(sc[1] > bSc){ bSc = sc[1]; bC = \"HOLD\"; }"
assert s.count(a) == 1
s = s.replace(a, "          if(typeof window !== \"undefined\" && window.__mrRecDef) window.__mrRecDef(side, rk.map(function(r, ri){ return { fx: r.fx, ro: ri === 0 ? sc[0] : sc[ri + 1] }; }), sc[1]);\n" + a)
# DEEP TEACHER (training-only gene D.tHdef): horizon of the live (sliced) defense look-ahead; default LA_HORIZON_DEF (210).
#   Recording profiles use a longer horizon so the distilled DEFNET learns verdicts the runtime search cannot see.
a = "var nCandS = Math.min(2, ranked.length), specsD = [{ fn:function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF }, { fn:null, W:W, h:LA_HORIZON_DEF }];"
assert s.count(a) == 1
s = s.replace(a, a.replace("h:LA_HORIZON_DEF", "h:(D.tHdef || LA_HORIZON_DEF)"))
a = "specsD.push({ fn:function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF });"
assert s.count(a) == 1
s = s.replace(a, a.replace("h:LA_HORIZON_DEF", "h:(D.tHdef || LA_HORIZON_DEF)"))
# FIX6 defend -> counter-push (owner 12-21): in 60 bot-games the learned attack brain was OFFERED a counter-push in 1 window (5 elixir
#   needed right after defending; mean elixir when quiet 2.54). Genes: D.convEl (elixir floor, live 5), D.convY (how far survivors may
#   have walked, live 380), D.convSup (also offer a cheap troop BEHIND the strongest survivor). The net still decides.
a = "var survL = myUnits.filter(function(u){ return u.hp < u.max && Y(u.y) < 380 "
assert s.count(a) == 1
s = s.replace(a, a.replace("< 380 ", "< (D.convY || 380) "))
a = "if(survL.length && hot.danger < 12 && cold.danger < 12 && ELIX() >= 5){"
assert s.count(a) == 1
s = s.replace(a, a.replace(">= 5", ">= (D.convEl == null ? 5 : D.convEl)"))
a = "          addL(afford(function(k,c){ return !c.spell && !c.buildingsOnly && c.hp >= 1300; }), leadSL.x, Math.min(392, Y(leadSL.y) + 60), \"conv\");\n"
assert s.count(a) == 1
s = s.replace(a, a + "          if(D.convSup) addL(afford(function(k,c){ return !c.spell && !c.buildingsOnly && !c.building && !c.pump && !c.siege && c.hp < 1300; }), leadSL.x, Math.max(130, Math.min(392, Y(leadSL.y) - 70)), \"conv\");\n")
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
