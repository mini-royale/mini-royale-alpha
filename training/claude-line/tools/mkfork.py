# mkfork.py <n19-m.html> <n19-f.html>: adds the two recorder hooks fork_rec.js needs (training copy only; without the hooks set it plays exactly the same)
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("    if(pickL === 0) return;\n","    if(window.__fkA && ROLLING === 0) pickL = window.__fkA(side, rowsL, pickL, valsL, LC, D);\n    if(pickL === 0) return;\n")
r("._pH = S.elapsed; doP(cP[b]); } };","._pH = S.elapsed; if(window.__fkD && ROLLING === 0) window.__fkD(side, cP, b, sc, D, P, A, vP, kP); doP(cP[b]); } };")
open(sys.argv[2],'w').write(s)
