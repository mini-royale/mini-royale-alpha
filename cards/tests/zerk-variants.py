"""Berserker with one readable push on every slap (Muse's brief, 12-26), as throwaway builds. python3 zerk-variants.py <build.html> <out folder>"""
import sys
src, out = sys.argv[1:3]; h0 = open(src, encoding="utf8", newline="").read()
# T seconds between slaps, R rage factor, dmg, hp, push in px per slap for light / medium / heavy, every n-th slap (calm / raging) is the big one, big = times the push, claw = seconds the claw stays on screen
V = {"A": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17),
     "B": dict(T=.199, R=.665, dmg=179, hp=1750, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17),
     "D": dict(T=.199, R=.665, dmg=170, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # A, but a troop she is pushing can still finish its swing at her: reach at least 38 px, only at her, only within 0.3 s of a slap
     "F": dict(T=.199, R=.665, dmg=179, hp=1850, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # D with today's damage a second
     "G": dict(T=.199, R=.665, dmg=179, hp=1750, l=21, m=14, h=9, e=4, er=6, big=1.9, claw=.17, grace=38), # and today's health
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
    rep('t:0.24, dur:0.24, rake:1', 't:%(claw)s, dur:%(claw)s, rake:1' % v)
    open(f"{out}/zk{n}.html", "w", encoding="utf8", newline="").write(h)
open(f"{out}/zkLIVE.html", "w", encoding="utf8", newline="").write(h0); print("built", *V)
