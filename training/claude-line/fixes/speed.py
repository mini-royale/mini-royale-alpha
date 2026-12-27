# speed.py <in.html> <out.html>: same game, same results to the last bit, less computing. SPD1: HYP = Math.hypot(x, y) written out (V8's own sum, 3x faster); SPD2: footprint check without building lists. Proof: identical matches (tools/same_games.py)
import re,sys
h=open(sys.argv[1]).read()
def args(i):
    d=1;n=1;j=i
    while d:
        c=h[j]
        if c in '([{':d+=1
        elif c in ')]}':d-=1
        elif c==',' and d==1:n+=1
        j+=1
    return n
P='Math.hypot(';out=[];k=0;N=0;odd=0
while 1:
    i=h.find(P,k)
    if i<0:break
    two=args(i+len(P))==2;out.append(h[k:i]+('HYP(' if two else P));k=i+len(P);N+=two;odd+=not two
h=''.join(out)+h[k:]
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
r('function resolveFootprintOverlap(u){','''function HYP(x, y){ /* same bits as V8's Math.hypot for two numbers, faster */
  x = Math.abs(x); y = Math.abs(y); var m = x > y ? x : y; if(!(m > 0 && m < 1e300)) return Math.hypot(x, y);
  var a = x / m, b = y / m, s = a * a, q = b * b, t = s + q; return Math.sqrt(t) * m; }
function footPush(u, ob, c){ var obr = ob.r || 13, desired = Math.min(obr + (u.r || 13), (c.range || 15) + obr - 1), dx = u.x - ob.x, dy = u.y - ob.y; if(dx > desired || dx < -desired || dy > desired || dy < -desired) return; var d = HYP(dx, dy);
  if(d >= desired) return; if(d < 0.01){ dx = 0; dy = ob.y < RIVER ? 1 : -1; d = 1; } // dead center: step toward the river/front edge
  u.x = Math.max(14, Math.min(AW - 14, ob.x + dx / d * desired)); u.y = Math.max(14, Math.min(AH - 14, ob.y + dy / d * desired)); }
function resolveFootprintOverlap(u){''')
i=h.index('  var obstacles = [];\n  allTowers().forEach(function(t){ if(t && t.alive) obstacles.push(t); });');e=h.index('\n}\n',i)
h=h[:i]+'''  var i, o, L = S.towersP; for(i = 0; i < L.length; i++) if(L[i] && L[i].alive) footPush(u, L[i], c);
  L = S.towersE; for(i = 0; i < L.length; i++) if(L[i] && L[i].alive) footPush(u, L[i], c);
  L = S.units; for(i = 0; i < L.length; i++){ o = L[i]; if(o !== u && o.hp > 0 && CARDS[o.key] && CARDS[o.key].building) footPush(u, o, c); }'''+h[e:]
# SPD3: both whole-crowd passes gather the obstacles once instead of once per troop (the pass moves no tower or building)
assert h.count('S.units.forEach(resolveFootprintOverlap);')==2;h=h.replace('S.units.forEach(resolveFootprintOverlap);','footPushAll();')
r('function resolveFootprintOverlap(u){','''function footPushAll(){ var B = [], U = S.units, i, j, o, c; allTowers().forEach(function(t){ if(t && t.alive) B.push(t); });
  for(i = 0; i < U.length; i++){ o = U[i]; if(o.hp > 0 && CARDS[o.key] && CARDS[o.key].building) B.push(o); }
  for(i = 0; i < U.length; i++){ o = U[i]; if(o.hp <= 0 || o.burrowed) continue; c = CARDS[o.key]; if(!c || c.building || c.flying) continue; for(j = 0; j < B.length; j++) footPush(o, B[j], c); } }
function resolveFootprintOverlap(u){''')
open(sys.argv[2],'w').write(h);print('hypot calls',N,'left',odd)
