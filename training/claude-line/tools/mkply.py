# mkply.py <m engine> <out>: training copy that hands out what "play it out" (D.PLY) found at every defense pick (window.__plyR). Without the hook it plays exactly the same.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("plyLook(side, D, D.PLY, cP, b, sc, endP);","plyLook(side, D, window.__plyR ? Object.assign({}, D.PLY, { rec:window.__plyR(side, cP, b, sc, P, A) }) : D.PLY, cP, b, sc, endP);")
r("  function go(L, z0, r, next){ var n = Math.round(G.h / G.dt)","  if(G.rec){ var done0 = done; done = function(x){ G.rec(o, V, x); done0(x); }; }\n  function go(L, z0, r, next){ var n = Math.round(G.h / G.dt)")
open(sys.argv[2],'w').write(s)
