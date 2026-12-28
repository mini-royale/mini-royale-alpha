# mkfork.py <m engine> <out>: adds the two recorder hooks fork_rec.js needs (training copy only; without the hooks set it plays exactly the same). They sit BEFORE the FKN15 nets: option 0 = the pick those nets start from, so new nets replace old ones and never stack.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    if s.count(a)==0: return print("hook line not in this engine, skipped:",a[:60]) # A and D hooks fit engines up to n27
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("    if(D.FKA && valsL && ROLLING === 0 && !D.FKA.off){","    if(window.__fkA && ROLLING === 0 && valsL && !(D.FKA && S.elapsed < (mem._fkH || -9))) pickL = window.__fkA(side, rowsL, pickL, valsL, LC, D);\n    if(D.FKA && valsL && ROLLING === 0 && !D.FKA.off){")
r("if(D.FKD && cP.length > 1){ var Yf","if(window.__fkD && ROLLING === 0) window.__fkD(side, cP, b, sc, D, P, A, vP, kP); if(D.FKD && cP.length > 1){ var Yf")
r("&& (!b || sc[q] > sc[b])) b = q; if(b) doX(XO[b - 1]); } };","&& (!b || sc[q] > sc[b])) b = q; if(window.__fkS && ROLLING === 0) window.__fkS(side, XO, b, sc, D); if(b) doX(XO[b - 1]); } };") # spell planner (kind S)
r("    if(pickL === 0) return;\n    var ccL = LC[pickL-1];","    if(window.__fkH && ROLLING === 0 && valsL && pickL !== 0) pickL = window.__fkH(side, rowsL, pickL, valsL, LC);\n    if(pickL === 0) return;\n    var ccL = LC[pickL-1];") # saving up (kind H), after every net: option 0 = what the bot really plays
r("if(D.dHold && cP[b][4] < 0) (side","if(window.__fkT && cP.length > 1) b = __fkT(side, cP, b, sc, D, P, A); if(D.dHold && cP[b][4] < 0) (side") # T: teacher, may change the final defense pick
open(sys.argv[2],'w').write(s)
