# mkdrec.py <m engine> <out>: training copy that hands every sliced defense look-ahead (board at the decision, all options, their scores) to window.__dtRec. Read with tools/rec_def.js. Without the hook it plays exactly the same.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("var vP = propScore(PR.net, { ax:P.ax,","var prX, vP = propScore(PR.net, prX = { ax:P.ax,")
r("if(penP) sc = sc.map(function(v, i){ return v - penP[i]; }); var b = 0;","if(penP) sc = sc.map(function(v, i){ return v - penP[i]; }); if(typeof window !== \"undefined\" && window.__dtRec && ROLLING === 0 && cP.length > 1 && D.rec) window.__dtRec(Object.assign({}, prX, { sd:side, o:cP.map(function(o, i){ return [o[0], o[1], o[2], o[3], Math.round(Math.max(-1e6, sc[i]))]; }) })); var b = 0;")
open(sys.argv[2],'w').write(s)
