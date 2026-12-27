"""Berserker with one readable push on every slap (Muse's brief, 12-26), as throwaway builds. python3 zerk-variants.py <build.html> <out folder>"""
import sys
src, out = sys.argv[1:3]; h0 = open(src, encoding="utf8", newline="").read()
# T seconds between slaps, R rage factor, dmg, hp, push in px per slap for light / medium / heavy, every n-th slap (calm / raging) is the big one, big = times the push, claw = seconds the claw stays on screen
V = {"A": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17),
     "B": dict(T=.199, R=.665, dmg=179, hp=1750, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17),
     "D": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # A, but a troop she is pushing can still finish its swing at her: reach at least 38 px, only at her, only within 0.3 s of a slap
     "F": dict(T=.199, R=.665, dmg=179, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # D with today's damage a second
     "G": dict(T=.199, R=.665, dmg=179, hp=1750, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # and today's health
     "H1": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1, claw=.17), # A without a big slap / with a 3x one
     "H3": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=3, claw=.17),
     "E": dict(T=.199, R=.665, dmg=170, hp=1850, l=9.45, m=6.3, h=4.05, e=4, er=6, big=1.9, claw=.17, grace=38), # softer: D with 0.45 of the push
     "M": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, close=1), # A, and she runs in until the troop can reach her too, slapping on the way. With A she stops 19+ px away, his reach is 16: his swing is ready the whole fight and never lands (why.js trace)
     "C": dict(T=.166, R=.665, dmg=149, hp=1750, l=16, m=11, h=7, e=5, er=7, big=1.9, claw=.14),
     # slap speed alone (same damage and same push per second), then push strength alone, both on D
     "S4": dict(T=0.25, R=.665, hp=1850, e=4, er=6, big=1.9, grace=38, dmg=214, l=26.4, m=17.6, h=11.3, claw=0.17),
     "S6": dict(T=0.1665, R=.665, hp=1850, e=4, er=6, big=1.9, grace=38, dmg=142, l=17.6, m=11.7, h=7.5, claw=0.14),
     "S8": dict(T=0.125, R=.665, hp=1850, e=4, er=6, big=1.9, grace=38, dmg=107, l=13.2, m=8.8, h=5.7, claw=0.11),
     "P1": dict(T=.199, R=.665, hp=1850, e=4, er=6, big=1.9, grace=38, dmg=170, l=12.6, m=8.4, h=5.4, claw=.17),
     "P3": dict(T=.199, R=.665, hp=1850, e=4, er=6, big=1.9, grace=38, dmg=170, l=29.4, m=19.6, h=12.6, claw=.17),
}
for n, v in V.items():
    h = h0
    def rep(a, b):
        global h
        assert h.count(a) == 1, (n, h.count(a), a[:80]); h = h.replace(a, b)
    rep('name:"Berserker OP", cost:6, hp:1750, dmg:134, range:16, atkSpd:0.14', 'name:"Berserker OP", cost:6, hp:%d, dmg:%d, range:16, atkSpd:%s' % (v["hp"], v["dmg"], v["T"]))
    rep('u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? 0.7 : 1);', 'u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? %s : 1);' % v["R"])
    rep('o.lastHitT = S.tick; if(c.knock && u.key==="berserker"){', 'o.lastHitT = S.tick; if(u.key==="berserker"){ if(zkPush(u, o) && !launched) launched = o; } else if(c.knock && u.key==="berserker"){')
    rep('function flingApply(fq){\n  var v = fq.v;\n', '''function zkPush(att, v){ if(v.hp <= 0 || CARDS[v.key].building) return false; v.zkN = (v.zkN||0) + 1; var m = MASS[v.key] || 3, T = CARDS.berserker.atkSpd * (att.enraged ? %(R)s : 1), D = m >= 10 ? %(h)s : m >= 4 ? %(m)s : %(l)s, big = v.zkN %% (att.enraged ? %(er)s : %(e)s) === 0, w = D * (big ? %(big)s : 1) * 7 / (1 - Math.exp(-7*T)), dx = v.x - att.x, dy = v.y - att.y, d = Math.hypot(dx, dy) || 1, q = { zk:1, v:v, kx:dx/d*w, ky:dy/d*w, twirl:big }; if(FLING_Q) FLING_Q.push(q); else flingApply(q); return big; }
function flingApply(fq){
  var v = fq.v; if(fq.zk){ v.kbx = fq.kx; v.kby = fq.ky; v.pushedT = Math.max(v.pushedT||0, 0.1); if(fq.twirl) v.spinT = 0.45; return; }
''' % v)
    if v.get("grace"): rep('if(u.key === "balloon") rng = Math.max(6, (tgt.r||13) - 8);', 'if(tgt.key === "berserker" && u.key !== "berserker" && u.zkN && S.tick - (u.lastHitT||-99) < 18) rng = Math.max(rng, %d); if(u.key === "balloon") rng = Math.max(6, (tgt.r||13) - 8);' % v["grace"])
    if v.get("close"): rep('if(d <= rng && !riverBlock){', 'if(u.key === "berserker" && !tgt.isTower && !CARDS[tgt.key].building && !riverBlock && d <= rng + 14){ var near = Math.min(rng, Math.max(CARDS[tgt.key].range > 40 ? 16 : CARDS[tgt.key].range, (tgt.r||13) - 3) + (u.r||13)) - 1; if(d > near){ moveToward(u, tgt.x, tgt.y, Math.min(dt, (d - near) / 60)); d = Math.hypot(tgt.x-u.x, tgt.y-u.y); if(d > rng) return; } }\n    if(d <= rng && !riverBlock){')
    rep('t:0.24, dur:0.24, rake:1', 't:%(claw)s, dur:%(claw)s, rake:1' % v)
    open(f"{out}/zk{n}.html", "w", encoding="utf8", newline="").write(h)
# The two originals in TODAY'S game: only her own stats and her push are old, every other card is live. From Muse's old-files packet (a4d36a3, file and line numbers there).
# The clone's arena was 360 wide, today's is 540, so speeds and pushes are x1.5 (the oldest live file did exactly that).
# O = original clone: 2100 hp, 255 every 0.22 s, raging at once at half health (x1.5 damage, x0.7 time, x1.35 speed), 105 px/s; every slap: 175 x 1.5 (small) or x 0.85 (big) x 1.5 px/s, random +-27, pop 39, spin 0.55 s, stun 0.35 / 0.12 s, lock lost, no cooldown, stacks; no hunt ring, no dash
# W = first on this website: the very first index.html in this repo (5cb8b12, Nov 21): 1710 hp, 134 every 0.14 s, 105 / 133 px/s, hunt ring, dash and 1.1 s wind-up as today; launch 175 x 3.6 x (1/weight)^0.85 with that file's weights, random +-27, pop, spin, stun and lock break, at most every 0.7 s / 1.4 s, never while still spinning; slaps in between push nothing
# N = oldest Mini Royale live file (v17): 1800 hp, 155 every 0.15 s, same speeds, a short wind-up before the rage; the same launch, but at most every 0.7 s (small) / 1.4 s (big); the slaps in between push nothing
def rep(a, b):
    global h
    assert h.count(a) == 1, ("old", h.count(a), a[:80]); h = h.replace(a, b)
for n, hp, dmg, T in (("O", 2100, 255, .22), ("N", 1800, 155, .15), ("W", 1710, 134, .14)):
    h = h0
    rep('name:"Berserker OP", cost:6, hp:1750, dmg:134, range:16, atkSpd:0.14', 'name:"Berserker OP", cost:6, hp:%d, dmg:%d, range:16, atkSpd:%s' % (hp, dmg, T))
    rep('((u.key==="berserker") ? (u.enraged ? 1.2381 : 0.863) : 1)', '((u.key==="berserker") ? (u.enraged ? %s : 1) : 1)' % (1.27 if n == "W" else 1.35))
    if n != "W":
      rep('if(u.key === "berserker" && u.enraged){ /* v37 HUNTER', 'if(false){ /* v37 HUNTER')
      rep('bdd > (c.range || 26) + 6 && bdd <= 95', 'false')
      rep('u.charging = true; u.chargeT = CHARGE_T;', 'eruptEnrage(u); return;' if n == "O" else 'u.charging = true; u.chargeT = 0.594;')
    rep('if(v.lastFlingT !== undefined && nowT - v.lastFlingT < (small ? 0.7 : 1.4)) return false;', '' if n == "O" else 'if((v.spinT||0) > 0.15 || (v.lastFlingT !== undefined && nowT - v.lastFlingT < (small ? 0.7 : 1.4))) return false;')
    rep('if(o.hp>0 && fling(u, o, 195) && !launched)', 'if(o.hp>0 && fling(u, o, 175) && !launched)')
    rep('else if(o.hp>0 && !CARDS[o.key].building){ /* BV40-zerk: launch cadence', 'else if(false){ /* BV40-zerk: launch cadence')
    rep('var p = power * 3.6 * mfF * ((MASS[v.key]||3) >= 4 && (MASS[v.key]||3) <= 6 ? 1.5 : 1);', 'var p = power * (small ? 1.5 : 0.85) * 1.5; mfF = 1;' if n != "W" else 'mfF = Math.pow(1 / ({skeletons:1,goblins:1,speargobs:1,archers:2,bomber:2,musketeer:3,wizard:3,berserker:3,babydrag:4,knight:4,valkyrie:4,miner:4,hog:5,prince:6,minipekka:7,giant:9,pekka:10}[v.key] || {barbarians:4,giantskel:9,royalgiant:9,golem:10,skelarmy:1,darkprince:6,witch:3,icewizard:3}[v.key] || 3), 0.85); var p = power * 3.6 * mfF;')
    rep('kx:(dx/dd)*p, twirl', 'kx:(dx/dd)*p + (sRand()*54 - 27), twirl')
    rep('if(fq.twirl) v.spinT = 0.55;', 'v.spinT = 0.55; v.stun = Math.max(v.stun||0, fq.stun); v.zkOld = 1;')
    rep('(Math.hypot(u.kbx||0,u.kby||0) <= 60 ? 14 : 7)*dt)', '(Math.hypot(u.kbx||0,u.kby||0) <= 60 && !(u.zkOld && u.spinT > 0) ? 14 : 7)*dt)')
    rep('ag.rotate((0.55-Math.min(0.55,u.spinT))/0.55*Math.PI*2*dirU);', 'ag.rotate(Math.sin(u.spinT*22)*0.9*((u.kbx||0)>=0?1:-1));') # rocking flight, as drawn in 5cb8b12
    open(f"{out}/zk{n}.html", "w", encoding="utf8", newline="").write(h)
open(f"{out}/zkLIVE.html", "w", encoding="utf8", newline="").write(h0); print("built", *V)
