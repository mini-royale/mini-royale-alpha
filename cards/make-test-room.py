"""The owner's test room: the real build plus sliders. A private page, never the live game.
python3 cards/make-test-room.py <build.html> <out.html> "<version label>" """
import sys, re, os
src, out, ver = sys.argv[1:4]; ENGINE = "--engine" in sys.argv; h = open(src, encoding="utf8", newline="").read()
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
t = re.search(r"<title>[^<]*</title>", h).group(0)
h = re.sub(r'<meta name="claude:search"[^>]*>', '', h)
rep(t, '<title>Mini Royale test room</title><meta name="claude:search" content="A test room for a browser card-battle game with two lanes and towers. A person taps the arena to place any card for either side, slows down or repeats the scene, and changes card and tower numbers with sliders while the game runs.">')
i = h.index("var BUILD_VER"); h = h[:i] + 'var TR = { ver:"%s", sp:1 }, TR_K = { gapL:1.4, gapS:0.7, dist:1, shove:1, twirl:3, shape:0, ahead:178, side:245, tdmg:109, tcd:0.8, thp:2534, ver:0, push:1, big:1.9, every:4 };\n' % ver + h[i:]
# Berserker versions, the same code as the recordings (tests/zerk-variants.py), chosen while the game runs: ver 0 live, 1 a push on every slap (push, big, every), and she stays close enough to be hit
rep('u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? 0.7 : 1);', 'u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? (TR_K.ver === 1 ? 0.665 : 0.7) : 1);')
rep('o.lastHitT = S.tick; if(c.knock && u.key==="berserker"){', 'o.lastHitT = S.tick; if(TR_K.ver === 1 && u.key==="berserker"){ if(zkPush(u, o) && !launched) launched = o; } else if(c.knock && u.key==="berserker"){')
rep('function flingApply(fq){\n  var v = fq.v;\n', '''function zkPush(att, v){ if(v.hp <= 0 || CARDS[v.key].building) return false; v.zkN = (v.zkN||0) + 1; var m = MASS[v.key] || 3, T = CARDS.berserker.atkSpd * (att.enraged ? 0.665 : 1), D = (m >= 10 ? 9 : m >= 4 ? 14 : 21) * TR_K.push, ev = Math.round(TR_K.every), big = v.zkN % (att.enraged ? ev + 2 : ev) === 0, w = D * (big ? TR_K.big : 1) * 7 / (1 - Math.exp(-7*T)), dx = v.x - att.x, dy = v.y - att.y, d = Math.hypot(dx, dy) || 1, q = { zk:1, v:v, kx:dx/d*w, ky:dy/d*w, twirl:big }; if(FLING_Q) FLING_Q.push(q); else flingApply(q); return big; }
function flingApply(fq){
  var v = fq.v; if(fq.zk){ v.kbx = fq.kx; v.kby = fq.ky; v.pushedT = Math.max(v.pushedT||0, 0.1); if(fq.twirl) v.spinT = 0.45; return; }
''')
rep('if(d <= rng && !riverBlock){', 'if(TR_K.ver === 1 && u.key === "berserker" && !tgt.isTower && !CARDS[tgt.key].building && !riverBlock && d <= rng + 14){ var near = Math.min(rng, Math.max(CARDS[tgt.key].range > 40 ? 16 : CARDS[tgt.key].range, (tgt.r||13) - 3) + (u.r||13)) - 1; if(d > near){ moveToward(u, tgt.x, tgt.y, Math.min(dt, (d - near) / 60)); d = Math.hypot(tgt.x-u.x, tgt.y-u.y); if(d > rng) return; } }\n    if(d <= rng && !riverBlock){')
rep('t:0.24, dur:0.24, rake:1', 't:(TR_K.ver === 1 ? 0.17 : 0.24), dur:(TR_K.ver === 1 ? 0.17 : 0.24), rake:1')
rep('nowT - v.lastFlingT < (small ? 0.7 : 1.4)', 'nowT - v.lastFlingT < (small ? (TR_K.gapS === 0.7 ? 0.7 : TR_K.gapS - 0.001) : (TR_K.gapL === 1.4 ? 1.4 : TR_K.gapL - 0.001))')
rep('kx:(dx/dd)*p,', 'kx:(dx/dd)*p*TR_K.dist,')
rep('ky:(dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF', 'ky:((dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF)*TR_K.dist')
rep('v.bonkN % 3 === 0', 'v.bonkN % Math.max(1, Math.round(TR_K.twirl)) === 0')
rep('skv40=Math.max(18, 100*mf85(MASS[o.key]||3))', 'skv40=Math.max(18, 100*mf85(MASS[o.key]||3))*TR_K.shove')
rep('b = f/166; if(f <= 0)', 'b = f/TR_K.ahead; if(!TR_K.shape) return Math.hypot(o.x - t.x, o.y - t.y) <= t.range && f <= TR_K.ahead; /* the live game, 47 */ if(f <= 0)')
rep('rsg*166*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4)', 'rsg*(TR_K.shape ? TR_K.ahead*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4) : Math.min(TR_K.ahead, rt.range*Math.sqrt(Math.max(0, 1 - rcs*rcs))))')
rep('simAcc += dt * (', 'simAcc += dt * TR.sp * (')
j = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "test-room.js"), encoding="utf8").read(); assert "</script" not in j
k = h.rindex("</body>"); h = h if ENGINE else h[:k] + "<script>\n" + j + "</script>\n" + h[k:]
open(out, "w", encoding="utf8", newline="").write(h); print("test room", ver, len(h.encode()))
