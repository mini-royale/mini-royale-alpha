# the hit-speed idea on the live build: 5 slaps a second instead of 6.7, damage a slap 134 -> 179 (raging 201 -> 268 at 7.5 a second), so damage a second stays 893 / 2010; health and speed live
# THE IDEA 12-26 (Muse, liked by the owner): python3 hit-speed-berserker.py <live build> <out> 72 1.85 1.5 1 179 .199 = 72 px / weight a slap: one rule, no exceptions, no cap: Golem, Giant, P.E.K.K.A (18) 4, Giant Skeleton (10) 7, Knight (6) 12; every 4th slap x1.85 with the spin
# earlier try, 4 slaps a second so the 0.24 s claw always finishes: python3 hit-speed-berserker.py <live build> <out> 48 1.75 1.5 .6 223 0.249   (push px = 45 / weight^.55, big slap x1.75, chase speed x1.5)
import sys
src,out,k,big,chase,p,dmg,slap=(sys.argv[1:]+['179','0.199'])[:8]; h=open(src,encoding='utf8',newline='').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b)
rep('dmg:134, range:16, atkSpd:0.14','dmg:%s, range:16, atkSpd:%s' % (dmg,slap))
rep('u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? 0.7 : 1);','u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? 0.665 : 1);')
rep('o.lastHitT = S.tick; if(c.knock && u.key==="berserker"){','o.lastHitT = S.tick; if(u.key==="berserker"){ if(slapPush(u, o) && !launched) launched = o; } else if(c.knock && u.key==="berserker"){')
rep('function flingApply(fq){\n  var v = fq.v;\n','''function slapPush(att, v){ /* every slap knocks, the heavier the shorter; every 4th (raging 6th) is the big one with the spin. No stun, no lock break, his attack clock runs on */
  if(v.hp <= 0 || CARDS[v.key].building) return false; v.slapN = (v.slapN||0) + 1; v.slapT = S.tick; if(att.slapTk !== S.tick){ att.slapTk = S.tick; if(att.enraged && !att.slapR){ att.slapR = 1; att.slapC = 0; } att.slapC = (att.slapC||0) + 1; } /* her slaps count, as in the test room */
  var T = CARDS.berserker.atkSpd * (att.enraged ? 0.665 : 1), big = att.slapC %% (att.enraged ? 6 : 4) === 0, D = %s / Math.pow(MASS[v.key] || 3, %s) * (big ? %s : 1), w = D * 7 / (1 - Math.exp(-7*T)), dx = v.x - att.x, dy = v.y - att.y, d = Math.hypot(dx, dy) || 1, q = { sp:1, v:v, kx:dx/d*w, ky:dy/d*w, twirl:big };
  if(FLING_Q) FLING_Q.push(q); else flingApply(q); return big; }
function flingApply(fq){
  var v = fq.v; if(fq.sp){ v.kbx = fq.kx; v.kby = fq.ky; v.pushedT = Math.max(v.pushedT||0, 0.1); if(fq.twirl){ v.spinT = 0.55; v.bigN = (v.bigN||0) + 1; } return; }
''' % (k,p,big))
CL='Math.min(0.24, c.atkSpd * (u.enraged ? 0.665 : 1))'; rep('t:0.24, dur:0.24, rake:1','t:%s, dur:%s, rake:1' % (CL,CL)) # one slap, one whole claw
rep('function moveToward(u, tx, ty, dt){\n','function moveToward(u, tx, ty, dt){\n  if(u.bigN && u.spinT > 0) return;\n') # WHACKED: stays where he was thrown until the spin is over, as in the test room
rep('if(d <= rng && !riverBlock){','''if(u.key === "berserker" && !tgt.isTower && !CARDS[tgt.key].building && !riverBlock && d <= rng + 40 && (d <= rng || S.tick - (tgt.slapT||-99) < 30)){ /* she follows her own knock right up to him, so he can reach her as well */
      var near = Math.min(rng, Math.max(CARDS[tgt.key].range > 40 ? 16 : CARDS[tgt.key].range, (tgt.r||13) - 3) + (u.r||13)) - 1; if(d > near){ moveToward(u, tgt.x, tgt.y, Math.min(dt*%s, (d - near) / 60)); u._pvx = u._pvy = 0; /* her follow-up steps are not a body press on him */ d = Math.hypot(tgt.x-u.x, tgt.y-u.y); if(d > rng) return; } }
    if(d <= rng && !riverBlock){''' % chase)
# the game brakes knocks under 60 px/s twice as hard and cuts them off under 6: that halved the small pushes on heavy troops. A slapped troop slides with the one normal brake, so it really moves the px asked for
rep('(Math.hypot(u.kbx||0,u.kby||0) <= 60 ? 14 : 7)*dt)','(Math.hypot(u.kbx||0,u.kby||0) <= 60 && S.tick - (u.slapT||-99) > 30 ? 14 : 7)*dt)')
rep('if(Math.abs(u.kbx) < 6) u.kbx = 0;','var cut = S.tick - (u.slapT||-99) > 30 ? 6 : 1; if(Math.abs(u.kbx) < cut) u.kbx = 0;'); rep('if(Math.abs(u.kby) < 6) u.kby = 0;','if(Math.abs(u.kby) < cut) u.kby = 0;')
# setup bug 12-26: the normal body contact shoved the one she slaps a second time, more or less depending on who stood on the field first (Giant Skeleton 97 px instead of 72). His share of that contact is dropped; hers stays, so a walking Golem or Giant still shoulders her back. setup-audit.js checks it
rep('        if(skel641){ if(saSkel641){','        if(sa.side !== sb.side){ if(sa.key === "berserker" && sa.targetRef === sb && S.tick - (sb.slapT||-99) <= 30) pushB = 0; else if(sb.key === "berserker" && sb.targetRef === sa && S.tick - (sa.slapT||-99) <= 30) pushA = 0; }\n        if(skel641){ if(saSkel641){')
# setup bug 12-27: touching enemies slide round each other; she follows him so closely that this ran all the time and turned the straight push sideways (Giant Skeleton 40 px, off the bridge into the river; the other versions 0 to 8). No slide between her and the one she slaps
rep('if(skel641 || hvy20){ slA64 = 0; slB64 = 0; }','if(skel641 || hvy20 || (sa.key === "berserker" && sa.targetRef === sb && S.tick - (sb.slapT||-99) <= 30) || (sb.key === "berserker" && sb.targetRef === sa && S.tick - (sa.slapT||-99) <= 30)){ slA64 = 0; slB64 = 0; }')
open(out,'w',encoding='utf8',newline='').write(h)
