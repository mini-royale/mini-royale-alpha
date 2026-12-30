# fast.py <in.html> <out.html> [parts "hfart"]: SPD6 = same game to the last bit, less computing, second round. h: distance of (0,0) no longer goes through the slow library call | f: building footprints skip far troops first
# a: "is my target still alive" uses a small list instead of a new lookup table every step | r: the two river-edge passes look at the river band first | t: the tower list is built once per state, not on every ask. After shape.py.
import sys
h=open(sys.argv[1]).read();parts=sys.argv[3] if len(sys.argv)>3 else "hfart"
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
if "h" in parts: r("x = Math.abs(x); y = Math.abs(y); var m = x > y ? x : y;","x = Math.abs(x); y = Math.abs(y); if(x === 0 && y === 0) return 0; var m = x > y ? x : y;")
if "f" in parts: r("for(j = 0; j < B.length; j++) footPush(o, B[j], c); } }","var or = o.r || 13, b, m; for(j = 0; j < B.length; j++){ b = B[j]; m = or + (b.r || 13); if(o.x - b.x > m || b.x - o.x > m || o.y - b.y > m || b.y - o.y > m) continue; footPush(o, b, c); } } }")
if "a" in parts: r("var alive63 = {}; for(var ai63 = 0; ai63 < S.units.length; ai63++) alive63[S.units[ai63].uid] = 1; function dead63(r){ return !!r && !r.isTower && !alive63[r.uid]; }","var alive63 = []; for(var ai63 = 0; ai63 < S.units.length; ai63++) alive63.push(S.units[ai63].uid); function dead63(r){ return !!r && !r.isTower && alive63.indexOf(r.uid) < 0; }")
if "r" in parts:
    r("S.units.forEach(function(u26){ var c26=CARDS[u26.key]; if(!(u26.hp>0","S.units.forEach(function(u26){ if(!(u26.y>RIVER-24 && u26.y<RIVER+24)) return; var c26=CARDS[u26.key]; if(!(u26.hp>0")
    r("S.units.forEach(function(u26){ var c26=CARDS[u26.key]; if(u26.hp>0 && !u26.burrowed","S.units.forEach(function(u26){ if(!(u26.y>RIVER-24 && u26.y<RIVER+24)) return; var c26=CARDS[u26.key]; if(u26.hp>0 && !u26.burrowed")
if "t" in parts: r("function allTowers(){ return S ? S.towersP.concat(S.towersE) : []; }","var AT6 = null, AT6P = null, AT6E = null; function allTowers(){ if(!S) return []; if(S.towersP !== AT6P || S.towersE !== AT6E){ AT6P = S.towersP; AT6E = S.towersE; AT6 = AT6P.concat(AT6E); } return AT6; }")
open(sys.argv[2],'w').write(h)
