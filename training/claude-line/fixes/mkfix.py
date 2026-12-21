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
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
