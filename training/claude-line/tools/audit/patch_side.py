# patch_side.py <in> <out>: tanks walk around each other; Baby Dragon hovers gently
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# 1 jam: after 0.6 s stuck head-on, each picks a shoulder to pass on; the old slip-through stays as the last resort at 2 s
rep('      if(sa.side !== sb.side && sdd < sMin && sa.targetRef !== sb',
 '      if(sa.side !== sb.side && !sa.flying && sdd < sMin + 6 && sa.targetRef !== sb && sb.targetRef !== sa && (sa.sideT > 0 && sb.sideT > 0 || (sa._jt||0) >= 0.6 && (sb._jt||0) >= 0.6)) sideStep(sa, sb, sMin);\n      if(sa.side !== sb.side && sdd < sMin && sa.targetRef !== sb')
rep('function moveToward(u, tx, ty, dt){\n  var c = CARDS[u.key];\n  var gx = tx, gy = ty;\n',
'''function sideStep(a, b, need){ /* two enemies stuck head-on, neither fighting the other: they step apart to opposite shoulders of the lane and walk past. sideX = where this unit wants to be across the lane; it lasts while they are close */
  if(Math.abs(a.x - b.x) >= need && !(a.sideT > 0)) return; /* already beside each other */
  var half = (need + 1)/2, mid = (a.x + b.x)/2, s = a.sideT > 0 && b.sideT > 0 ? (a.sideX <= b.sideX ? 1 : -1) : Math.abs(a.x - b.x) > 0.5 ? (a.x < b.x ? 1 : -1) : (a.side === "P" ? 1 : -1);
  if(Math.min(a.y, b.y) < RIVER + 48 && Math.max(a.y, b.y) > RIVER - 48){ var lo = mid < 270 ? 84 : 388, hi = lo + 68; mid = lo + half > hi - half ? (lo + hi)/2 : Math.max(lo + half, Math.min(hi - half, mid)); }
  a.sideX = mid - s*half; b.sideX = mid + s*half; a.sideT = b.sideT = 0.7;
}
function moveToward(u, tx, ty, dt){
  var c = CARDS[u.key];
  var gx = tx, gy = ty;
''')
rep('  var px27 = u.x, py27 = u.y; /* BV39 flags-E pre-move position',
'''  if(u.sideT > 0 && !u.flying){ u.sideT = Math.max(0, u.sideT - dt); if(Math.abs(u.x - u.sideX) > 2){ gx = u.sideX; gy = u.y + (gy > u.y ? 1 : -1)*Math.abs(u.x - u.sideX)*0.25; } else { gx = u.sideX; gy = u.y + (gy > u.y ? 40 : -40); } }
  var px27 = u.x, py27 = u.y; /* BV39 flags-E pre-move position''')
# 2 hover
rep('Math.sin(performance.now()/1000*6 + (u.uid||u.x)*1.7)*5)','(u.key === "babydrag" ? Math.sin(performance.now()/1000*2.6 + (u.uid||u.x)*1.7)*2 : Math.sin(performance.now()/1000*6 + (u.uid||u.x)*1.7)*5))')
open(sys.argv[2],'w').write(s)
