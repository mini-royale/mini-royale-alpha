# fixes/mkfix.py — targeted brain fixes from loss review, each behind a profile gene (absent gene = live behaviour, byte-identical play).
# usage: python3 fixes/mkfix.py <in.html> <out.html>
# FIX1 punish window (sin 6 passivity: CHL leaves 74% of rich-vs-broke openings unpunished, sel1 sins 600 g):
#   D.punishAdv replaces the hard-coded 3.5 elixir advantage that starts a push, D.punishMin the 6-elixir floor.
import sys
s = open(sys.argv[1]).read()
a = "(brain>=2 && advantage >= 3.5 && ELIX() >= 6)"
assert s.count(a) == 1
s = s.replace(a, "(brain>=2 && advantage >= (D.punishAdv == null ? 3.5 : D.punishAdv) && ELIX() >= (D.punishMin == null ? 6 : D.punishMin))")
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
