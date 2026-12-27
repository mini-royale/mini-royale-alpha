# mkcards.py <projects-chat build.html> <out.html> [teach.patch]: bot patches for the new cards on top of the projects chat's build (they own the card code, this owns the bot code).
import sys, subprocess, re
src = sys.argv[1]
if len(sys.argv) > 3: # training copy: teacher tools go in first
    import shutil; shutil.copy(src, sys.argv[2]); q = subprocess.run(['patch', '-s', '-N', sys.argv[2], sys.argv[3]], capture_output=True, text=True); assert q.returncode == 0, q.stdout; src = sys.argv[2]
s = open(src).read()
if 'function spellGate(' not in s and 'function spellGate(' in open(sys.argv[1]).read(): sys.exit('the patch took bot code OUT of the base (already applied there?)') # 12-27: -m engines n24..n27 lost the Muse bots' learned spell and defense parts this way
def r(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
# CARD1 the proposal net only knows the 37 old keys: indexOf = -1 sliced an empty embedding, so every score for a new card in hand was NaN. Unknown card -> closest old card (own keys win once the net is retrained).
i = s.index('function propScore(N, x){'); j = s.index('\n}\n', i); f = s[i:j]; assert f.count('K.indexOf(') == 3
s = s[:i] + 'var PROP_ALIAS = { skelarmy:"skeletons", minionhorde:"minions", threemusk:"musketeer", goblinhut:"tombstone", barbhut:"tombstone", tesla:"cannon", rocket:"fireball", gobbarrel:"miner", rage:"zap", mirror:"zap", darkprince:"valkyrie", poison:"fireball", icewizard:"wizard", princess:"archers", log:"arrows" };\nfunction propIx(K, k){ var i = K.indexOf(k); return i >= 0 ? i : K.indexOf(PROP_ALIAS[k]); }\n' + f.replace('K.indexOf(', 'propIx(K, ') + s[j:]
exec(open(__file__.replace('mkcards.py', 'cards_brain.py')).read()) if __import__('os').path.exists(__file__.replace('mkcards.py', 'cards_brain.py')) else None
open(sys.argv[2], 'w').write(s)
