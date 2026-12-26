"""The owner's test room: the real build plus sliders. A private page, never the live game.
python3 cards/make-test-room.py <build.html> <out.html> "<version label>" """
import sys, re, os
src, out, ver = sys.argv[1:4]; h = open(src, encoding="utf8", newline="").read()
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
t = re.search(r"<title>[^<]*</title>", h).group(0)
h = re.sub(r'<meta name="claude:search"[^>]*>', '', h)
rep(t, '<title>Mini Royale test room</title><meta name="claude:search" content="A test room for a browser card-battle game with two lanes and towers. A person taps the arena to place any card for either side, slows down or repeats the scene, and changes card and tower numbers with sliders while the game runs.">')
i = h.index("var BUILD_VER"); h = h[:i] + 'var TR = { ver:"%s", sp:1 }, TR_K = { gapL:1.4, gapS:0.7, dist:1, shove:1, twirl:3, shape:0, ahead:178, side:245, tdmg:109, tcd:0.8, thp:2534 };\n' % ver + h[i:]
rep('nowT - v.lastFlingT < (small ? 0.7 : 1.4)', 'nowT - v.lastFlingT < (small ? (TR_K.gapS === 0.7 ? 0.7 : TR_K.gapS - 0.001) : (TR_K.gapL === 1.4 ? 1.4 : TR_K.gapL - 0.001))')
rep('kx:(dx/dd)*p,', 'kx:(dx/dd)*p*TR_K.dist,')
rep('ky:(dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF', 'ky:((dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF)*TR_K.dist')
rep('v.bonkN % 3 === 0', 'v.bonkN % Math.max(1, Math.round(TR_K.twirl)) === 0')
rep('skv40=Math.max(18, 100*mf85(MASS[o.key]||3))', 'skv40=Math.max(18, 100*mf85(MASS[o.key]||3))*TR_K.shove')
rep('b = f/166; if(f <= 0)', 'b = f/TR_K.ahead; if(!TR_K.shape) return Math.hypot(o.x - t.x, o.y - t.y) <= t.range && f <= TR_K.ahead; /* the live game, 47 */ if(f <= 0)')
rep('rsg*166*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4)', 'rsg*(TR_K.shape ? TR_K.ahead*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4) : Math.min(TR_K.ahead, rt.range*Math.sqrt(Math.max(0, 1 - rcs*rcs))))')
rep('simAcc += dt * (', 'simAcc += dt * TR.sp * (')
j = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "test-room.js"), encoding="utf8").read(); assert "</script" not in j
k = h.rindex("</body>"); h = h[:k] + "<script>\n" + j + "</script>\n" + h[k:]
open(out, "w", encoding="utf8", newline="").write(h); print("test room", ver, len(h.encode()))
