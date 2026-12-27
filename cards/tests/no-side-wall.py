# TRIAL, owner 12-27 ("get rid of that rule"): no invisible wall at the sides for a troop that is being pushed; it flies out and walks back in by itself, without a snap. python3 no-side-wall.py <build> <out>
import sys
src,out=sys.argv[1:3]; h=open(src,encoding='utf8',newline='').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b)
# walking: never further out than he already is, so he walks back in instead of being put at the wall (same for the back edge)
rep('u.x = Math.max(24, Math.min(AW-24, u.x)); u.y = Math.max(10, Math.min(AH-10, u.y)); // BV26: body stays inside side walls','u.x = Math.max(Math.min(24, px27), Math.min(Math.max(AW-24, px27), u.x)); u.y = Math.max(Math.min(10, py27), Math.min(Math.max(AH-10, py27), u.y)); // no side wall for a pushed troop: he walks back in')
# after the bodies are sorted out: only a troop that is not being pushed and is still inside is kept inside
rep('u26.x = Math.max(24, Math.min(AW-24, u26.x)); }); // BV26 post-separation wall clamp','{ var wx26 = u26.x; if(Math.hypot(u26.kbx||0,u26.kby||0) > 1 || S.tick - (u26.lastHitT||-99) < 30) u26.outT = S.tick; if(S.tick - (u26.outT||-999) > 90 || !u26.outT) u26.x = wx26 < 24 ? Math.min(24, wx26 + 1) : wx26 > AW-24 ? Math.max(AW-24, wx26 - 1) : wx26; } }); // BV26 post-separation wall clamp, now a gentle 1 px a tick')
rep('var drawXU = Math.max(wU/2 + 1, Math.min(AW - wU/2 - 1, u.x + jx + lx + recX));','var drawXU = u.x < 24 || u.x > AW-24 ? u.x + jx + lx + recX : Math.max(wU/2 + 1, Math.min(AW - wU/2 - 1, u.x + jx + lx + recX));')
open(out,'w',encoding='utf8',newline='').write(h)
