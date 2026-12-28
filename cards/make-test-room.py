"""The owner's test room: the real build plus sliders. A private page, never the live game.
python3 cards/make-test-room.py <build.html> <out.html> "<version label>" """
import sys, re, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
src, out, ver = sys.argv[1:4]; ENGINE = "--engine" in sys.argv; h = open(src, encoding="utf8", newline="").read()
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
t = re.search(r"<title>[^<]*</title>", h).group(0)
h = re.sub(r'<meta name="claude:search"[^>]*>', '', h)
rep(t, '<title>Mini Royale test room</title><meta name="claude:search" content="A test room for a browser card-battle game with two lanes and towers. A person taps the arena to place any card for either side, slows down or repeats the scene, and changes card and tower numbers with sliders while the game runs.">')
i = h.index("var BUILD_VER"); h = h[:i] + 'var TR = { ver:"%s", sp:1 }, TR_K = { gapL:1.4, gapS:0.7, dist:1, shove:1, twirl:3, shape:0, ahead:178, side:245, tdmg:109, tcd:0.8, thp:2534, push:0, wt:1, big:1.85, every:4, chase:1.5, list:0, beat:0, hug:1, by:1 }, TR_W = {}; /* weight against her slaps, per card, filled by the room: push = 72 / weight. The normal weight (MASS) is not touched */\n' % ver + open(os.path.join(HERE, 'berserker-versions.js'), encoding='utf8').read() + open(os.path.join(HERE, 'muse-load.js'), encoding='utf8').read() + h[i:]
# his hit-speed idea, the same code as the recordings (tests/hit-speed-berserker.py), on as soon as push is above 0: push (1 = 72 px / weight a slap), wt (how much weight counts), big, every
rep('u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? 0.7 : 1);', 'u.cd = c.atkSpd * ((u.key==="berserker" && u.enraged) ? (TR_K.push ? 0.665 : 0.7) : 1);')
rep('o.lastHitT = S.tick; if(c.knock && u.key==="berserker"){', 'o.lastHitT = S.tick; if(TR_K.push && u.key==="berserker"){ if(slapPush(u, o) && !launched) launched = o; } else if(c.knock && u.key==="berserker"){')
rep('function flingApply(fq){\n  var v = fq.v;\n', '''function slapPush(att, v){ if(v.hp <= 0 || CARDS[v.key].building) return false; var tg = att.targetRef, by = tg && tg !== v && (tg.isTower || (tg.key && CARDS[tg.key].building)) ? TR_K.by : 1; /* she is on a tower or building and he only stands beside her */ if(by <= 0){ if(att.slapTk !== S.tick){ att.slapTk = S.tick; att.slapC = (att.slapC||0) + 1; } return false; } v.slapN = (v.slapN||0) + 1; v.slapT = S.tick; if(att.slapTk !== S.tick){ att.slapTk = S.tick; if(att.enraged && !att.slapR){ att.slapR = 1; att.slapC = 0; } att.slapC = (att.slapC||0) + 1; } /* HER slaps count, not his: every 4th slap is a WHACK whoever stands there (owner 12-27) */
  var T = CARDS.berserker.atkSpd * (att.enraged ? 0.665 : 1), ev = Math.round(TR_K.every), nth = att.slapC % (att.enraged ? (TR_K.list === 3 && MUSE_NOW ? MUSE_NOW.M.whackEveryEnraged : ev + 2) : ev) === 0, big = nth && TR_K.big > 1 && by === 1, D = by * TR_K.push * 72 / Math.pow(TR_W[v.key] || MASS[v.key] || 3, TR_K.wt) * (big ? TR_K.big : 1), my = TR_K.list === 3 ? museSlap(att, v, T) : null; if(my){ big = my.whack && by === 1; D = my.px * by; } var w = D * 7 / (1 - Math.exp(-7*T)), dx = my ? my.x : v.x - att.x, dy = my ? my.y : v.y - att.y, d = Math.hypot(dx, dy) || 1, q = { sp:1, v:v, kx:dx/d*w, ky:dy/d*w, twirl:big }; if(big){ v.bigN = (v.bigN||0) + 1; }
  if(TR_K.list && v.targetRef === att && (v.cd||0) <= 0.3 && Math.hypot(v.x - att.x, v.y - att.y) <= Math.max(CARDS[v.key].range, (v.r||13) - 3) + (att.r||13)){ v.swing = S.tick + 24; v.swingU = att.uid; } /* he was swinging at her: that hit still lands */
  if(big && TR_K.beat && att.targetRef === v) att.plant = S.tick + Math.round(TR_K.beat * 60); /* she finishes the WHACK before she runs after him */
  if(FLING_Q) FLING_Q.push(q); else flingApply(q); return big; }
function flingApply(fq){
  var v = fq.v; if(fq.sp){ v.kbx = fq.kx; v.kby = fq.ky; v.pushedT = Math.max(v.pushedT||0, 0.1); if(fq.twirl) v.spinT = TR_K.list === 3 && MUSE_NOW ? MUSE_NOW.M.spinSeconds : 0.55; return; }
''')
rep('ag.rotate((0.55-Math.min(0.55,u.spinT))/0.55*Math.PI*2*dirU);', '{ var spD = TR_K.list === 3 && MUSE_NOW ? MUSE_NOW.M.spinSeconds : 0.55; ag.rotate((spD-Math.min(spD,u.spinT))/spD*Math.PI*2*dirU); }')
rep('function moveToward(u, tx, ty, dt){\n', 'function moveToward(u, tx, ty, dt){\n  if(TR_K.push && u.bigN && u.spinT > 0) return; /* WHACKED: he stays where he was thrown until the spin is over, he does not walk back in the air. He still hits */\n')
rep('var rng = Math.max(c.range, (u.r||13) - 3) + (tgt.r||13);', 'var rng = Math.max(c.range, (u.r||13) - 3) + (tgt.r||13); if(TR_K.list && u.swing >= S.tick && u.swingU === tgt.uid && u.cd <= 0.31) rng += 40;')
rep('o.hp>0 && (swR ? (o === tgt', 'o.hp>0 && (TR_K.list && o === tgt && u.swing >= S.tick && u.swingU === o.uid ? true : swR ? (o === tgt')
rep('u.dmgAbs = Math.round(CARDS[u.key].dmg * 1.5);', 'u.dmgAbs = Math[TR_K.push ? "floor" : "round"](CARDS[u.key].dmg * 1.5); /* 179 -> 268, the owner\'s number */')
rep('    var airK = false; if(Math.hypot(u.kbx||0, u.kby||0) > 35){', '    if(TR_K.push && u.bigN && u.spinT > 0 && !(u.swing >= S.tick)){ u.cd = Math.max(0, u.cd - dt * atkPace(u)); u.atkT = 0; return; } /* flying back from a WHACK he cannot start a swing; one he had already started still lands (owner 12-27) */\n    var airK = false; if(Math.hypot(u.kbx||0, u.kby||0) > 35){')
rep('(airP ? 12 : 52)', '(airP && !(TR_K.list && S.tick - (u.slapT||-99) < 30) ? 12 : 52)')
rep('if(u.key === "berserker" || CARDS[u.key].building){ u.atkT = 0; return; }', 'if((u.key === "berserker" && !TR_K.list) || CARDS[u.key].building){ u.atkT = 0; return; }')
CL = '(TR_K.push ? Math.min(0.24, c.atkSpd * (u.enraged ? 0.665 : 1)) : 0.24)'; rep('t:0.24, dur:0.24, rake:1', 't:%s, dur:%s, rake:1' % (CL, CL))
rep('    var swPh = (u.atkT>0 && u.atkDur>0) ? 1 - u.atkT/u.atkDur : -1;', '    var swPh = (u.atkT>0 && u.atkDur>0) ? 1 - u.atkT/u.atkDur : -1; if(TR_K.push && u.bigN && u.spinT > 0) swPh = -1; /* a started swing still lands while he spins, but the picture stays the spin */')
rep('var whk = u.key==="giantskel" ? whackOf(u) : null;', 'var spun = whackSpin(u), whk = u.key==="giantskel" && !spun ? whackOf(u) : null; if(spun){ if(SPIN_POSE[u.uid] && SPIN_POSE[u.uid].left) ag.scale(-1, 1); } else if(SPIN_POSE[u.uid]) SPIN_POSE[u.uid].left = !!(whk && whk.left);')
# picture only: thrown by a WHACK he keeps the pose and the side he had when she hit him, until he lands; before, his own swing changed both in the middle of the spin
rep('function frameForUnit(u){\n', '''var SPIN_POSE = {}; function whackSpin(u){ return !!(TR_K.push && u.bigN && u.spinT > 0); }
function frameForUnit(u){ if(!u) return 0; var o = SPIN_POSE[u.uid]; if(whackSpin(u) && o && o.key === u.key) return o.f; var f = frameForUnit0(u); if(u.uid != null){ if(!o || o.key !== u.key) o = SPIN_POSE[u.uid] = { key:u.key, left:false }; o.f = f; } return f; }
function frameForUnit0(u){\n''')
rep('        if(u.charging) sqU *= 1 + 0.15*zChgP;\n      } else if(u.atkT>0){', '        if(u.charging) sqU *= 1 + 0.15*zChgP;\n      } else if(u.atkT>0 && !spun){')
rep('(u.targetRef.key === "princess" || (u._jt||0) >= 2 || u.jamGo > 0)', '(u.targetRef.key === "princess" || (TR_K.push && u.key === "berserker") || (u._jt||0) >= 2 || u.jamGo > 0)') # both on the planks: she steps over to him instead of waiting in the middle of the bridge
rep('if(d <= rng && !riverBlock){', '''if(TR_K.push && riverBlock && u.key === "berserker" && d <= rng && uCorr26 && tCorr26) riverBlock = false; /* both on the planks and in reach: she stood idle half a second when he was at the edge of the bridge */
    if(TR_K.beat && u.key === "berserker" && u.plant > S.tick && !tgt.isTower){ if(d > rng) return; }
    else if(TR_K.hug && TR_K.push && u.key === "berserker" && !tgt.isTower && !CARDS[tgt.key].building && !riverBlock && d <= rng + 40 && (d <= rng || S.tick - (tgt.slapT||-99) < 30)){
      var near = Math.min(rng, Math.max(CARDS[tgt.key].range > 40 ? 16 : CARDS[tgt.key].range, (tgt.r||13) - 3) + (u.r||13)) - 1; if(d > near){ moveToward(u, tgt.x, tgt.y, Math.min(dt*TR_K.chase, (d - near) / 60)); u._pvx = u._pvy = 0; d = Math.hypot(tgt.x-u.x, tgt.y-u.y); if(d > rng) return; } }
    if(d <= rng && !riverBlock){''')
rep('(Math.hypot(u.kbx||0,u.kby||0) <= 60 ? 14 : 7)*dt)', '(Math.hypot(u.kbx||0,u.kby||0) <= 60 && S.tick - (u.slapT||-99) > 30 ? 14 : 7)*dt)')
rep('if(Math.abs(u.kbx) < 6) u.kbx = 0;', 'var cut = S.tick - (u.slapT||-99) > 30 ? 6 : 1; if(Math.abs(u.kbx) < cut) u.kbx = 0;'); rep('if(Math.abs(u.kby) < 6) u.kby = 0;', 'if(Math.abs(u.kby) < cut) u.kby = 0;')
PAIR = '(sa.key === "berserker" && sa.targetRef === sb && S.tick - (sb.slapT||-99) <= 30)'; PAIR2 = '(sb.key === "berserker" && sb.targetRef === sa && S.tick - (sa.slapT||-99) <= 30)' # the three setup bugs of 12-26/27, as in tests/hit-speed-berserker.py
rep('        if(skel641){ if(saSkel641){', '        if(sa.side !== sb.side){ if(%s) pushB = 0; else if(%s) pushA = 0; }\n        if(skel641){ if(saSkel641){' % (PAIR, PAIR2))
rep('if(skel641 || hvy20){ slA64 = 0; slB64 = 0; }', 'if(skel641 || hvy20 || %s || %s){ slA64 = 0; slB64 = 0; }' % (PAIR, PAIR2))
rep('nowT - v.lastFlingT < (small ? 0.7 : 1.4)', 'nowT - v.lastFlingT < (small ? (TR_K.gapS === 0.7 ? 0.7 : TR_K.gapS - 0.001) : (TR_K.gapL === 1.4 ? 1.4 : TR_K.gapL - 0.001))')
rep('kx:(dx/dd)*p,', 'kx:(dx/dd)*p*TR_K.dist,')
rep('ky:(dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF', 'ky:((dy/dd)*p + (att.side === "P" ? -39 : 39) * mfF)*TR_K.dist')
rep('v.bonkN % 3 === 0', 'v.bonkN % Math.max(1, Math.round(TR_K.twirl)) === 0')
rep('skv40=Math.max(18, 100*mf85(MASS[o.key]||3))', 'skv40=Math.max(18, 100*mf85(MASS[o.key]||3))*TR_K.shove')
rep('b = f/166; if(f <= 0)', 'b = f/TR_K.ahead; if(!TR_K.shape) return Math.hypot(o.x - t.x, o.y - t.y) <= t.range && f <= TR_K.ahead; /* the live game, 47 */ if(f <= 0)')
rep('rsg*166*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4)', 'rsg*(TR_K.shape ? TR_K.ahead*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4) : Math.min(TR_K.ahead, rt.range*Math.sqrt(Math.max(0, 1 - rcs*rcs))))')
rep('simAcc += dt * (', 'simAcc += dt * TR.sp * (')
j = "var MUSE_FILE = " + json.dumps(open(os.path.join(HERE, "MUSE-BERSERKER.js"), encoding="utf8").read()).replace("</", "<\\/") + ";\n" + open(os.path.join(HERE, "test-room.js"), encoding="utf8").read(); assert "</script" not in j
k = h.rindex("</body>"); h = h if ENGINE else h[:k] + "<script>\n" + j + "</script>\n" + h[k:]
open(out, "w", encoding="utf8", newline="").write(h); print("test room", ver, len(h.encode()))
