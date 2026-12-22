# mkmerge.py <out.html> (BASE=<fair engine>, default BV39): BV39 fair + Muse's g0m6-la grafts (its ATKNET renamed MATKNET) + my live fixes (no teachers, no recorders) = one engine where both families run.
import os, re, subprocess, sys
G = '/home/user/mr-notes/profiles/g0m6-la-grafts/'; T = '/tmp/mg'; F = os.environ.get('BASE', '/home/user/engines/bv39-fair.html')
for i, a, b in ((1, F, T + '1.html'), (2, T + '1.html', T + '2.html')): subprocess.run([sys.executable, G + 'make_stage%d.py' % i, a, b], check=True, stdout=subprocess.DEVNULL)
s = open(T + '2.html').read().replace('D.ATKNET', 'D.MATKNET'); open(T + '3.html', 'w').write(s)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mkfix.py')).read()
for a, b in (('# REC hook', '# FIX6'), ('# FIX8 ', '# FIX9 '), ('# FIX10 ', 'open(sys.argv[2]')): src = re.sub(r'\n' + re.escape(a) + r'.*?(?=\n' + re.escape(b) + ')', '', src, flags=re.S)
src = src.replace('var nCandS = Math.min(2, ranked.length), specsD"', 'var nCandS = "')  # Muse's look-ahead knobs reword this line
sys.argv = ['mkfix', T + '3.html', sys.argv[1]]; exec(compile(src, 'mkfix-merge', 'exec'), {'__name__': 'merge'})
