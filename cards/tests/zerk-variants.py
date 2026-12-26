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
# The two old versions. Sources: Muse's notes (clone: 2100 hp, 255 every 0.22 s, raging 382.5 every 0.154 s, every slap launches, spins 0.55 s, stuns 0.35 s small / 0.12 s large, breaks the lock; first in-game file: same numbers, 10 px shove, lock broken, no spin or stun)
# and the oldest build in this repo, 5cb8b12: speeds are the old game's exact ones (70, x1.35 raging), rage was instant, no hunt ring or dash yet, one launch carried a big troop ~35 px whatever it weighed (175 x 1.4 / 7), other cards' numbers from its table. A light troop's launch distance is not written anywhere: same 35 px.
OLD = dict(knight="speed:31>34", archers="dmg:95>89", musketeer="speed:27>34", babydrag="speed:50>52", skeletons="speed:40>34", prince="hp:1317>1520", valkyrie="hp:1540>1654 dmg:213>221 splash:36>30", wizard="hp:583>598", bomber="hp:350>332 dmg:285>271", speargobs="dmg:74>67", pekka="hp:3529>3750 range:24>16")
import re
def old():
    global h
    for k, ch in OLD.items():
        m = re.search(r"^  %s: *\{name:" % k, h, re.M); e = h.index("\n", m.start()); l = h[m.start():e]
        for c in ch.split():
            f, v = c.split(":"); a, b = v.split(">"); l2 = re.sub(r"\b%s: ?%s\b" % (f, re.escape(a)), "%s:%s" % (f, b), l, count=1); assert l2 != l, (k, c); l = l2
        h = h[:m.start()] + l + h[e:]
    rep('name:"Berserker OP", cost:6, hp:1750, dmg:134, range:16, atkSpd:0.14', 'name:"Berserker OP", cost:6, hp:2100, dmg:255, range:16, atkSpd:0.22')
    rep('((u.key==="berserker") ? (u.enraged ? 1.2381 : 0.863) : 1)', '((u.key==="berserker") ? (u.enraged ? 1.35 : 1) : 1)')
    rep('u.charging = true; u.chargeT = CHARGE_T;', 'eruptEnrage(u); return;')
    rep('if(u.key === "berserker" && u.enraged){ /* v37 HUNTER', 'if(false){ /* v37 HUNTER')
    rep('bdd > (c.range || 26) + 6 && bdd <= 95', 'false')
h = h0
def rep(a, b):
    global h
    assert h.count(a) == 1, ("old", h.count(a), a[:80]); h = h.replace(a, b)
old()
rep('if(v.lastFlingT !== undefined && nowT - v.lastFlingT < (small ? 0.7 : 1.4)) return false;', '')
rep('if(o.hp>0 && fling(u, o, 195) && !launched)', 'if(o.hp>0 && fling(u, o, 175) && !launched)')
rep('if(fq.twirl) v.spinT = 0.55;', 'v.spinT = 0.55; v.stun = Math.max(v.stun||0, fq.stun); v.pendingHit = null;')
rep('var p = power * 3.6 * mfF * ((MASS[v.key]||3) >= 4 && (MASS[v.key]||3) <= 6 ? 1.5 : 1);', 'var p = power * 1.4; mfF = 0;')
open(f"{out}/zkO.html", "w", encoding="utf8", newline="").write(h)
h = h0
old()
rep('o.lastHitT = S.tick; if(c.knock && u.key==="berserker"){', 'o.lastHitT = S.tick; if(u.key==="berserker"){ if(o.hp>0 && !CARDS[o.key].building){ var ndx=o.x-u.x, ndy=o.y-u.y, ndd=Math.hypot(ndx,ndy)||1; o.x=Math.max(10,Math.min(AW-10,o.x+ndx/ndd*10)); o.y=Math.max(10,Math.min(AH-10,o.y+ndy/ndd*10)); o.targetRef=null; } } else if(c.knock && u.key==="berserker"){')
open(f"{out}/zkN.html", "w", encoding="utf8", newline="").write(h)
open(f"{out}/zkLIVE.html", "w", encoding="utf8", newline="").write(h0); print("built", *V)
