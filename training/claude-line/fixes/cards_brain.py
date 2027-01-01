# CARD2 (run by mkcards.py): plays for cards the old brain cannot use. Gene D.SPX = {h, m, cd, k, on?:[keys]}; absent = no change.
#   At most every cd seconds, for each such card in hand: name the sensible aims, keep the best k by a cheap value, and let the sliced look-ahead compare them with "play on as usual". Options, not rules.
#   D.saveBig = {el}: while holding a card of 6+ elixir and nothing threatens, bank up to its cost (needs D.bank).
a = "    var fi = afford(function(k,c){ return c.spell && c.dmg>=400; });\n"
r(a, """    if(D.SPX && ROLLING === 0 && SL > 0 && !emergency && S.elapsed - (mem._spxT == null ? -99 : mem._spxT) >= D.SPX.cd){
      var XO = [], uv = function(u){ var c = CARDS[u.key]; return (c.cost || 1) / (c.count || 1) * Math.max(0.3, u.hp / u.max); }, el0 = ELIX(), up = Y(1) < Y(2) ? 1 : -1; /* up: +1 when own-frame y grows with world y */
      var myL = S.units.filter(function(u){ return u.side === side && u.hp > 0 && !u.burrowed && !CARDS[u.key].building; }), prT = FOET.filter(function(t){ return !t.king && t.alive; }).sort(function(p, q){ return p.hp - q.hp; });
      var ledX = function(o, t){ var tr = o.targetRef, near = tr && Math.hypot(tr.x - o.x, tr.y - o.y) <= (CARDS[o.key].range || 15) + 30, sp = near ? 0 : (CARDS[o.key].speed || 0) * 1.2 * t; return [o.x + Math.cos(o.faceA || 0) * sp, o.y + Math.sin(o.faceA || 0) * sp]; };
      var clus = function(rad, cap){ var b = null, bv = 0; foesNR.forEach(function(o){ var v = 0; foesNR.forEach(function(q){ if(Math.hypot(q.x - o.x, q.y - o.y) <= rad) v += uv(q) * Math.min(1, cap / q.hp); }); if(v > bv){ bv = v; b = o; } }); return b && { o:b, v:bv }; };
      var addX = function(i, x, y, v){ XO.push({ i:i, k:HAND[i], x:Math.max(12, Math.min(528, Math.round(x))), y:Math.round(y), v:v }); }; /* world y */
      var troop = function(i, c, dv){ var thr = hot.lead && hot.danger > 24; if(thr) addX(i, hot.x + (hot.x < 270 ? 30 : -30), Y(Math.max(150, Math.min(330, Y(hot.lead.y) - 60))), 2 + dv);
        if(!thr || el0 >= c.cost + 4){ var ld = null; myL.forEach(function(u){ if(Y(u.y) > 300 && u.hp >= 350 && (!ld || u.hp > ld.hp)) ld = u; }); if(ld) addX(i, ld.x, Y(Math.max(130, Math.min(380, Y(ld.y) - 60))), 2.2 + dv); if(el0 >= Math.max(7, c.cost)) { addX(i, prT.length && prT[0].x > 270 ? 422 : 118, Y(380), 1.4 + dv); addX(i, prT.length && prT[0].x > 270 ? 422 : 118, Y(80), 1.2 + dv); } } };
      HAND.forEach(function(k0, i){ var c = realCard(k0, side), k = realKey(k0, side); if(k === "mirror" || el0 < c.cost || (D.SPX.on && D.SPX.on.indexOf(k0) < 0)) return; var b, p;
        if(k === "gobbarrel"){ prT.concat(!prT.length && pKing.active ? [pKing] : []).forEach(function(t, q){ var tk = myL.some(function(u){ return u.hp >= 350 && !u.flying && Math.hypot(u.x - t.x, u.y - t.y) <= 175 + t.r; }); /* owner 12-23: tank for it, defend first */
          if(tk && hot.danger < 350) addX(i, t.x, t.y, 4 - q * .3); else if(!tk && el0 >= 8 && hot.danger < 24) addX(i, t.x, t.y, .6 - q * .2); }); }
        else if(k === "rage"){ b = null; var bv = 0; myL.forEach(function(o){ if(Y(o.y) < 330 && !foesNR.some(function(q){ return Math.hypot(q.x - o.x, q.y - o.y) < 110; })) return; var v = 0; myL.forEach(function(q){ if(Math.hypot(q.x - o.x, q.y - o.y) < 70) v += uv(q); }); foesNR.forEach(function(q){ if(Math.hypot(q.x - o.x, q.y - o.y) < 80) v += .5 * uv(q); }); if(v > bv){ bv = v; b = o; } }); if(b && bv >= 4){ p = ledX(b, 1); addX(i, p[0], p[1], bv / 3); } }
        else if(k === "log"){ b = null; bv = 0; foesNR.forEach(function(o){ if(o.flying || Y(o.y) > 560) return; var v = 0; foesNR.forEach(function(q){ if(!q.flying && Math.abs(q.x - o.x) < 40 && Y(q.y) >= Y(o.y) - 15 && Y(q.y) < Y(o.y) + 120) v += uv(q) * Math.min(1, 200 / q.hp) + .15; }); if(v > bv){ bv = v; b = o; } }); if(b && bv >= .8) addX(i, b.x, Y(Math.max(60, Math.min(382, Y(b.y) - 45))), bv); }
        else if(k === "poison"){ var pR = CARDS.poison.radius; b = clus(pR - 4, 450); if(b && b.v >= 1.8){ p = ledX(b.o, 1); if(kingSafe(p[0], p[1], pR)) addX(i, p[0], p[1], b.v); prT.forEach(function(t){ if(Math.hypot(t.x - b.o.x, t.y - b.o.y) < 90){ var mx = (t.x + b.o.x) / 2, my = (t.y + b.o.y) / 2; if(kingSafe(mx, my, pR)) addX(i, mx, my, b.v + .3); } }); } }
        else if(k === "rocket"){ var kt = prT.filter(function(t){ return t.hp <= CARDS.rocket.towerDmg; })[0]; if(kt) addX(i, kt.x, kt.y, 9); b = clus(36, 1484); if(b && b.v >= 2.5){ p = ledX(b.o, 1.3); if(kingSafe(p[0], p[1], 38)) addX(i, p[0], p[1], b.v); } if(prT.length && el0 >= 8.5 && hot.danger < 40) addX(i, prT[0].x, prT[0].y, 1); }
        else if(k === "threemusk"){ if(hot.danger < 60){ addX(i, 270, Y(80), 3); addX(i, 270, Y(380), 2); } }
        else if(k === "barbhut" || k === "goblinhut"){ if(hot.danger > 24 || el0 >= c.cost + 1.5) addX(i, hot.x < 270 ? 225 : 315, Y(295), 2); }
        else if(D.SPX.old && c.spell && !c.stun && c.dmg >= 400){ /* Fireball, Lightning: smaller hits are options too, aimed where the troop will be, and between a troop and a tower */
          b = clus(c.radius - 6, c.dmg); if(b && b.v >= 1.2){ p = ledX(b.o, k === "fireball" ? 1 : .3); if(kingSafe(p[0], p[1], c.radius)) addX(i, p[0], p[1], b.v); prT.forEach(function(t){ if(Math.hypot(t.x - p[0], t.y - p[1]) < c.radius + t.r){ var mx = (t.x + p[0]) / 2, my = (t.y + p[1]) / 2; if(kingSafe(mx, my, c.radius)) addX(i, mx, my, b.v + .8); } }); } }
        else if(D.SPX.old && c.buildingsOnly && c.speed >= 50 && !c.flying){ /* Hog: with a friend already going, with a cheap troop alongside, or when the foe is low */
          if(hot.danger < 200){ var tkH = null; myL.forEach(function(u){ if(Y(u.y) > 360 && Y(u.y) < 620 && u.hp >= 350 && (!tkH || Y(u.y) > Y(tkH.y))) tkH = u; }); var lnH = tkH ? tkH.x : prT.length ? prT[0].x : 118, xH = lnH > 270 ? 422 : 118; if(tkH) addX(i, xH, Y(380), 3);
            var j2 = -1; HAND.forEach(function(q, qi){ var d = CARDS[q]; if(qi !== i && q !== "mirror" && !d.spell && !d.building && !d.pump && !d.siege && !d.miner && d.cost <= 3 && el0 >= c.cost + d.cost && (j2 < 0 || d.cost < CARDS[HAND[j2]].cost)) j2 = qi; });
            if(j2 >= 0){ addX(i, xH, Y(380), 2.4); XO[XO.length - 1].i2 = j2; } if(EST() <= 4) addX(i, xH, Y(380), 2); } }
        else if(k0 === "mirror" && !c.spell && !c.siege && !c.pump){ if(c.building) addX(i, hot.x < 270 ? 225 : 315, Y(290), 1.5); else troop(i, c, 0); } });
      if(XO.length){ XO.sort(function(p, q){ return q.v - p.v || p.i - q.i; }); XO = XO.slice(0, D.SPX.k); mem._spxT = S.elapsed;
        var doX = function(o){ var ok = CARDS[o.k].spell || CARDS[o.k].building ? PCS(o.i, o.x, o.y) : PC(o.i, o.x, Y(o.y)); if(ok !== false && o.i2 != null) PCS(o.i2, o.x + (o.x < 270 ? 26 : -26), o.y + (Y(1) < Y(2) ? -22 : 22)); if(ok !== false && typeof window !== "undefined" && window.__spx) window.__spx(side, o.k); return ok; };
        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:D.SPX.h + SL, dl:SL }].concat(XO.map(function(o){ return { fn:function(){ PCS(o.i, o.x, o.y); if(o.i2 != null) PCS(o.i2, o.x + (o.x < 270 ? 26 : -26), o.y + (Y(1) < Y(2) ? -22 : 22)); }, W:D.W || LA_W, h:D.SPX.h + SL, dl:SL }; })));
        LA_PEND[side] = { S:S, at:S.tick + SL, job:jobX, per:Math.ceil(jobX.total / SL), finish:function(sc){ var b = 0; for(var q = 1; q < sc.length; q++) if(sc[q] > (b ? sc[b] : sc[0] + D.SPX.m)) b = q; if(b) doX(XO[b - 1]); } };
        return; }
    }
    var fi = afford(function(k,c){ return c.spell && c.dmg>=400 && !(D.SPX && k === "rocket"); });
""")
a = "  if(D.bank && ELIX() < D.bank.el && ELIX() - EST() < D.bank.adv"
r(a, "  var bankEl = D.bank ? D.bank.el : 0; if(D.saveBig) HAND.forEach(function(k){ var c = CARDS[k]; if(c.cost >= 6 && c.cost > bankEl && (k === \"threemusk\" || k === \"barbhut\" || k === \"rocket\")) bankEl = Math.min(9.5, c.cost + D.saveBig.el); });\n  if(D.bank && ELIX() < bankEl && ELIX() - EST() < D.bank.adv")
# CARD3 fair play: look-ahead no longer sees a foe spell in flight, a Poison/Rage area or the foe's last card before the 22-tick reaction time (the Goblin Barrel flies 2.6 s, so this now matters).
r("  o.units = o.units.filter(function(u){ return u.side === side || (u.born || 0) <= tick - RT; });\n  return o;\n", """  o.units = o.units.filter(function(u){ return u.side === side || (u.born || 0) <= tick - RT; });
  if(o.projs) o.projs = o.projs.filter(function(p){ return p.side === side || !(CARDS[p.key] && CARDS[p.key].spell) || p.t >= RT * SIM_H; });
  if(o.zones) o.zones = o.zones.filter(function(z){ return z.side === side || z.t >= RT * SIM_H; });
  o["last" + foe] = plays.length ? plays.map(function(p){ return p.key; }).filter(function(k){ return k !== "mirror"; }).pop() || null : null;
  return o;
""")
# CARD4: evalFor priced EVERY body of a group card at the full card cost (3 Minions = 9 elixir, a Horde = 18, 15 Skeletons = 15). Gene W.cnt = 1 divides by the bodies per card; W.up = {card: worth multiplier} (both absent = no change).
r("    var v = c.cost * (u.hp / c.hp) * W.unit + u.hp * tw", "    var v = c.cost / (W.cnt ? c.count || 1 : 1) * (W.up && W.up[u.key] != null ? W.up[u.key] : 1) * (u.hp / c.hp) * W.unit + u.hp * tw")
# VAL1: learned "who is ahead" at the end of a look-ahead. Gene W.VN = net (val_train.py), W.vm = share of the learned score (0..1), W.vs = points per logit (puts it on evalFor's scale). Absent = no change.
r("function evalFor(side, W){\n", """function valOne(N, side){ /* one side's view of the board, own side at the bottom */
  var K = N.k, nk = K.length, e = N.e, H = N.h, C = N.c, foe = side === "P" ? "E" : "P", a = S["towers" + side], b = S["towers" + foe], hp = function(t){ return Math.max(0, t.hp); }, i, j, q, z, n = 0;
  var g = [S["elixir" + side] / 10, S["elixir" + foe] / 10, (S.tick || 0) / 10800, S.ot ? 1 : 0]; a.concat(b).forEach(function(t){ g.push(hp(t) / 2534); }); a.concat(b).forEach(function(t){ g.push(hp(t) <= 0 ? 1 : 0); }); g.push(a[2].active ? 1 : 0, b[2].active ? 1 : 0);
  var pool = new Array(H).fill(0), F = e + 3; 
  for(i = 0; i < S.units.length && n < 48; i++){ var u = S.units[i]; if(u.hp <= 0) continue; var ki = K.indexOf(u.key); if(ki < 0) continue; n++; var eo = (ki + (u.side === side ? 0 : nk)) * e, x0 = u.x / 540, x1 = (side === "P" ? u.y : 820 - u.y) / 820, x2 = u.hp / 1000;
    for(j = 0; j < H; j++){ z = N.u1b[j]; var o = j * F; for(q = 0; q < e; q++) z += N.u1w[o + q] * N.uew[eo + q]; z += N.u1w[o + e] * x0 + N.u1w[o + e + 1] * x1 + N.u1w[o + e + 2] * x2; if(z > 0) pool[j] += z / 8; } }
  var G = g.length, M = G + H, s = N.ob[0]; for(j = 0; j < C; j++){ z = N.g1b[j]; for(q = 0; q < G; q++) z += N.g1w[j * M + q] * g[q]; for(q = 0; q < H; q++) z += N.g1w[j * M + G + q] * pool[q]; if(z > 0) s += N.ow[j] * z; }
  return s; }
function evalFor(side, W){
  if(W.VN && !S.over){ var vl = (valOne(W.VN, side) - valOne(W.VN, side === "P" ? "E" : "P")) * W.vs; if(W.vm >= 1) return vl; return vl * W.vm + (1 - W.vm) * evalFor(side, Object.assign({}, W, { VN:null })); }
""")
# BIG1 (owner ideas 12-23): gene D.BIG = {min, dg, st}. Three Musketeers: from elixir >= min a saving mode starts and spends nothing until 9 (max 14 s) unless a lane's danger passes dg or a tower hitter crosses; then SPX offers the back play. Rocket: when a visible stack is worth >= st elixir, wait for 6; a stack next to a tower counts extra. Absent = no change.
r("  var bankEl = D.bank ? D.bank.el : 0; if(D.saveBig)", """  if(D.BIG && !emergency){ var hasB = function(k){ return HAND.indexOf(k) >= 0; };
    if(hasB("rocket") && ELIX() < 6 && ELIX() >= 3 && hot.danger < 110){ var stB = 0; foesNR.forEach(function(o){ var v = 0; foesNR.forEach(function(q){ var c = CARDS[q.key]; if(Math.hypot(q.x - o.x, q.y - o.y) <= 40) v += c.cost / (c.count || 1) * Math.min(1, 1484 / q.hp) * Math.max(.3, q.hp / q.max); }); if(v > stB) stB = v; }); if(stB >= D.BIG.st) return; } }
  var bankEl = D.bank ? D.bank.el : 0; if(D.saveBig)""")
r("addX(i, p[0], p[1], b.v); } if(prT.length && el0 >= 8.5", "addX(i, p[0], p[1], b.v); if(D.BIG) prT.forEach(function(t){ if(Math.hypot(t.x - b.o.x, t.y - b.o.y) < 75){ var mx = (t.x + b.o.x) / 2, my = (t.y + b.o.y) / 2; if(kingSafe(mx, my, 38)) addX(i, mx, my, b.v + 1); } }); } if(prT.length && el0 >= 8.5")
# BIG2: the saving mode itself, ahead of spells, defense and attack.
r("    var fi = afford(function(k,c){ return c.spell && c.dmg>=400 && !(D.SPX", """    if(D.BIG && HAND.indexOf("threemusk") >= 0 && ELIX() < 9){ var dgB = Math.max(hot.danger, cold.danger);
      if(mem._svT == null && ELIX() >= D.BIG.min && dgB < D.BIG.dg * .6) mem._svT = S.elapsed;
      if(mem._svT != null && (S.elapsed - mem._svT > 16 || emergency || dgB >= D.BIG.dg || (hot.lead && CARDS[hot.lead.key].buildingsOnly && Y(hot.lead.y) < 400))) mem._svT = null;
      if(mem._svT != null) return; }
    else if(mem._svT != null) mem._svT = null;
    var fi = afford(function(k,c){ return c.spell && c.dmg>=400 && !(D.SPX""")
# DTH (owner idea 12-23): gene D.dth = danger a lane may reach before the bot answers it (default 10; a real push reads 250-700). Leaves small pressure to the towers and keeps the elixir for a counter-push.
r("  var defThresh = brain>=3 ? 10 : 14;\n", "  var defThresh = brain>=3 ? 10 : 14; if(D.dth && !emergency && !(hot.lead && CARDS[hot.lead.key].buildingsOnly)) defThresh = D.dth;\n")
# CARD4 patient style (a human habit no bot in the league had: 77% of their plays came at 4.5 elixir or less). Gene D.PAT = {el, st, sup, sg}: outside defense, play only with el elixir, or when the foe is counted at st or less (and we hold sg+), or, with sup, behind an own 350+ HP troop over the river; tk/ty = a living tank of tk+ full health past own-frame height ty may be supported at any elixir. Absent = no change.
r("  var bankEl = D.bank ? D.bank.el : 0; if(D.saveBig)", """  if(D.PAT && !emergency && ELIX() < D.PAT.el && !(EST() <= D.PAT.st && ELIX() >= D.PAT.sg) && !(D.PAT.tk && S.units.some(function(u){ return u.side === side && u.hp >= 700 && u.max >= D.PAT.tk && !CARDS[u.key].building && Y(u.y) > D.PAT.ty; })) && !(D.PAT.sup && S.units.some(function(u){ var c = CARDS[u.key]; return u.side === side && u.hp >= 350 && c && !c.building && Y(u.y) > 330; }))) return;
  var bankEl = D.bank ? D.bank.el : 0; if(D.saveBig)""")
# PAT.dg = seconds to wait after an own play before adding another defender (is one card enough?), never in an emergency (enemy in reach of a tower) and never against Berserker.
r("  var defThresh = brain>=3 ? 10 : 14;", """  if(D.PAT && D.PAT.dg){ var elP = ELIX(); if(mem._patE != null && elP < mem._patE - 0.9) mem._patT = S.elapsed; mem._patE = elP; if(!emergency && !hot.berserker && mem._patT != null && S.elapsed - mem._patT < D.PAT.dg) return; }
  var defThresh = brain>=3 ? 10 : 14;""")
# LEAK3 gene D.leakMax = seconds at a full bar before something must be played from the back (12-24: two bots stood at 10 elixir for a whole match, each look-ahead said "holding is better"). Cheap troop first, else the troop with the most health. Absent = no change.
r("  if(D.PAT && !emergency && ELIX() < D.PAT.el", """  if(D.leakMax != null){ if(ELIX() < 9.9) mem._fullT = null; else if(mem._fullT == null) mem._fullT = S.elapsed; else if(!emergency && S.elapsed - mem._fullT >= D.leakMax){ var lkI = afford(function(k,c){ return !c.spell && !c.building && c.cost <= 3; }); if(lkI < 0){ var lkH = -1; HAND.forEach(function(k, i){ var c = realCard(k, side); if(!c.spell && !c.building && c.cost <= ELIX() && c.hp > lkH){ lkH = c.hp; lkI = i; } }); } if(lkI < 0) lkI = afford(function(k,c){ return !c.spell; }); if(lkI >= 0){ mem._fullT = null; PC(lkI, hot.lead ? hot.x : 118 + 304*(S.tick % 2), 175); return; } } }
  if(D.PAT && !emergency && ELIX() < D.PAT.el""")
# HOLD5 the defense look-ahead chose "hold", but the next think (0.05 s later, still inside the 0.7 s look-ahead cooldown) skipped the look-ahead and played the usual card anyway, so a hold never lasted.
# dHold = seconds a chosen hold stands. dChk = 1: no defense play at all between look-aheads (also no unchecked second card). Absent = no change.
r('b = q; doP(cP[b]); } };', 'b = q; if(D.dHold && cP[b][4] < 0) (side === "E" ? S.aiMem : S.aiMemP)._pH = S.elapsed; doP(cP[b]); } };')
i5 = s.index('  function defend(A){'); j5 = s.index('    var ranked = [];', i5); assert j5 - i5 < 2500
s = s[:j5] + '    if(ROLLING===0 && ((D.dHold && mem._pH != null && S.elapsed - mem._pH < D.dHold) || (D.dChk && mem._laT != null && S.elapsed - mem._laT <= (D.laDefCd == null ? 0.7 : D.laDefCd)))) return false;\n' + s[j5:]
# TEACH6 teacher engine only: dTeach.prop = k keeps just the options the live bot would check (usual card + the net's k picks), to split the teacher's gain into "more options" and "less noise".
if 'if(D.dTeach){' in s:
    r('if(DT.lag){ if(mem._dtAt == null', '''if(DT.prop && D.PROP && (!DT.lag || (mem._dtAt != null && S.tick - mem._dtAt >= DT.lag && S.tick - mem._dtAt <= DT.lag + 20))){ var twT = function(t){ return Math.round(Math.max(0, t.hp)); };
          var vT = propScore(D.PROP.net, { ax:P.ax, el:Math.round(ELIX()*10)/10, es:Math.round(EST()*10)/10, ot:S.ot?1:0, t:S.tick, h:HAND, tm:(side==="E"?S.towersE:S.towersP).map(twT), tf:(side==="E"?S.towersP:S.towersE).map(twT), lx:Math.round(P.leadX), ly:Math.round(P.leadYB), dg:Math.round(A.danger),
            u:S.units.filter(function(u){ return u.hp > 0 && (u.side === side || (u.born||0) <= S.tick - 22); }).map(function(u){ return [u.key, u.side===side?1:0, Math.round(u.x), Math.round(Y(u.y)), Math.round(u.hp)]; }), o:optT.map(function(o){ return [o.k, o.x, o.y, o.tag]; }) });
          optT = [optT[0]].concat(vT.map(function(v, i){ return [v, i]; }).slice(1).sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; }).slice(0, DT.prop).map(function(q){ return optT[q[1]]; })); }
        if(DT.lag){ if(mem._dtAt == null''')
# WIDE7 PROP.cut = { at, keep }: look at many options (PROP.k large) for `at` steps, then only the usual card and the `keep` best so far run to the full length. Same sliced job, steps counted, deterministic. Absent = no change.
r('function laJobAdvance(j, n){', '''function laCutJob(j, cut){ var n = j.specs.length, h = j.specs.length ? j.specs[0].h : 0, kp = Math.min(n, cut.keep + 1); if(n <= kp || cut.at >= h) return j; j.cut = cut; j.ds = 0; j.total = n * cut.at + kp * (h - cut.at); j.doneSteps = function(){ return j.ds; }; j.st = []; j.pv = []; j.todo = j.specs.map(function(s, i){ return i; }); j.phase = 0; j.q = 0; return j; }
function laCutAdvance(j, n){ var live = S; ROLLING++;
  try{ while(n > 0 && !j.done){
      var k = j.todo[j.q], sp = j.specs[k], end = j.phase ? sp.h : j.cut.at, o = j.st[k], sc = null;
      if(!o){ S = Object.assign({}, live); restoreState(j.base); o = j.st[k] = { S:S, i:0, dead:false }; try{ if(sp.fn && !sp.dl) sp.fn(); }catch(e){ o.dead = true; } } else S = o.S;
      try{ while(n > 0 && o.i < end && !o.dead){ if(sp.dl && o.i === sp.dl && sp.fn) sp.fn(); aiBrain(SIM_H, j.foeSide, j.foeProf); if(!sp.dl || o.i >= sp.dl) aiBrain(SIM_H, j.side, j.prof); step(SIM_H); o.i++; j.ds++; n--; if(!S || S.over){ j.ds += end - o.i; o.i = end; o.fin = true; break; } }
        if(o.i >= end || o.dead) sc = o.dead ? -1e18 : evalFor(j.side, sp.W); }catch(e){ sc = -1e18; o.dead = true; }
      o.S = S; S = live;
      if(sc !== null){ if(o.dead){ j.ds += end - o.i; o.i = end; } j.pv[k] = sc; j.q++;
        if(j.q >= j.todo.length){ if(j.phase){ j.scores = j.specs.map(function(s, i){ return j.todo.indexOf(i) >= 0 ? j.pv[i] : -1e18; }); j.done = true; j.st = null; }
          else { j.phase = 1; j.q = 0; j.todo = [0].concat(j.pv.map(function(v, i){ return [v, i]; }).slice(1).sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; }).slice(0, j.cut.keep).map(function(x){ return x[1]; })); j.specs.forEach(function(s, i){ if(j.todo.indexOf(i) < 0) j.st[i] = null; else if(j.st[i].fin || j.st[i].dead){ j.ds += s.h - j.cut.at; j.st[i].i = s.h; } }); } } } } }
  finally { ROLLING--; S = live; } }
function laJobAdvance(j, n){ if(j.cut){ if(!j.done && n > 0) laCutAdvance(j, n); return; }''')
r('if(cP.length < 2) jobP.done = true;', 'if(cP.length < 2) jobP.done = true; else if(PR.cut) laCutJob(jobP, PR.cut);')
# COARSE8 PROP.dt = n: the defense look-ahead simulates in steps n times as long (n = 2: half the work per option). PROP.sl = ticks to spread that look-ahead over (default: the usual 15). Absent = no change.
r('while(n > 0 && j.i < sp.h && !j.dead){ if(sp.dl && j.i === sp.dl && sp.fn) sp.fn(); aiBrain(SIM_H, j.foeSide, j.foeProf); if(!sp.dl || j.i >= sp.dl) aiBrain(SIM_H, j.side, j.prof); step(SIM_H); j.i++; n--;',
  'while(n > 0 && j.i < sp.h && !j.dead){ var dq = j.dt || 1, HQ = SIM_H * dq; if(sp.dl && j.i === sp.dl && sp.fn) sp.fn(); aiBrain(HQ, j.foeSide, j.foeProf); if(!sp.dl || j.i >= sp.dl) aiBrain(HQ, j.side, j.prof); if(dq > 1) S.tick += dq - 1; step(HQ); j.i++; n--;')
r('W:W, h:PR.h + SL, dl:SL }; })); if(cP.length < 2)', 'W:W, h:Math.round((PR.h + slP) / dtP), dl:Math.round(slP / dtP) }; })); jobP.dt = dtP; if(cP.length < 2)')
r('var jobP = laJob(side, D, cP.length < 2', 'var dtP = PR.dt || 1, slP = PR.sl || SL, jobP = laJob(side, D, cP.length < 2')
r('LA_PEND[side] = { S:S, at:S.tick + SL, job:jobP, per:Math.ceil(jobP.total / SL), finish:function(sc){ var b = 0;', 'LA_PEND[side] = { S:S, at:S.tick + slP, job:jobP, per:Math.ceil(jobP.total / slP), finish:function(sc){ var b = 0;')
# PROP.cap = most sim steps per tick for the defense look-ahead: the step length is the smallest of 1..PROP.dt that keeps under it (few options = fine steps, many = coarse).
r('var dtP = PR.dt || 1, slP = PR.sl || SL,', 'var slP = PR.sl || SL, dtP = PR.dt || 1; if(PR.cap) dtP = Math.max(1, Math.min(dtP, Math.ceil(cP.length * (PR.h + slP) / slP / PR.cap))); var')
# FOE9 gene D.FM = "self": the look-ahead imagines a foe who plays like this bot itself, not like the Hard bot. Still starts from what the bot has seen (fair mask). Absent = no change.
r('function foeProfFor(side){', 'function foeProfFor(side, own){\n  if(own && own.FM === "self") return own;')
r('foeProf: foeProfFor(side), specs', 'foeProf: foeProfFor(side, prof), specs')
r('  var foeProf = foeProfFor(side);', '  var foeProf = foeProfFor(side, prof);')
# TWO10 gene PROP.two = "avg" | "min": every defense option is tried against two imagined foes, D.FM's and the Hard bot; score = average, or the worse one. Needs PROP.cap (steps get coarser to pay for it). Absent = no change.
r('Math.ceil(cP.length * (PR.h + slP) / slP / PR.cap)', 'Math.ceil(cP.length * (PR.two ? 2 : 1) * (PR.h + slP) / slP / PR.cap)')
r('dl:Math.round(slP / dtP) }; })); jobP.dt = dtP;', 'dl:Math.round(slP / dtP) }; })); if(PR.two && cP.length > 1){ var fpT = profForTier("hard"); jobP.specs = jobP.specs.concat(jobP.specs.map(function(s){ return Object.assign({ fp:fpT }, s); })); jobP.total *= 2; } jobP.dt = dtP;')
r('aiBrain(HQ, j.foeSide, j.foeProf);', 'aiBrain(HQ, j.foeSide, sp.fp || j.foeProf);')
r('finish:function(sc){ var b = 0; for(var q = 1; q < sc.length; q++) if(sc[q] + (PR.mix', 'finish:function(sc){ if(PR.two){ var nT = cP.length; sc = cP.map(function(_, i){ return PR.two === "min" ? Math.min(sc[i], sc[i + nT]) : (sc[i] + sc[i + nT]) / 2; }); } var b = 0; for(var q = 1; q < sc.length; q++) if(sc[q] + (PR.mix')
# RACE11 gene PROP.rc = {l, e}: no "race" play (a big troop at the other lane instead of an answer) that would leave less than l elixir while the foe is counted at e or more (l 99, e 0 = never race). Why: the owner beat R8 (12-25) after two such Berserkers left it at 2 and 1 elixir against his 7 and 10. Absent = no change.
r('if(!c.spell && !c.building && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100)) oP.push(', 'if(!c.spell && !c.building && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100) && !(PR.rc && ELIX() - c.cost < PR.rc.l && EST() >= PR.rc.e)) oP.push(')# RSV12 gene PROP.rs = {l, e, p}: in the defense look-ahead every option pays p points per elixir it would leave below l while the foe is counted at e or more (a cheap answer or holding wins ties; a needed answer still wins). Why: owner matches 12-25, R8 was at 0.9-2.4 elixir when his real threat landed. Absent = no change.
r('dl:Math.round(slP / dtP) }; })); if(PR.two', 'dl:Math.round(slP / dtP) }; })), penP = PR.rs && EST() >= PR.rs.e ? cP.map(function(o){ return o[4] < 0 ? 0 : PR.rs.p * Math.max(0, PR.rs.l - (ELIX() - CARDS[o[0]].cost)); }) : null; if(PR.two')
r('(sc[i] + sc[i + nT]) / 2; }); } var b = 0;', '(sc[i] + sc[i + nT]) / 2; }); } if(penP) sc = sc.map(function(v, i){ return v - penP[i]; }); var b = 0;')
# PRE13 gene D.defY.hv / hy / hel: a push holding a troop of hv+ full HP may be answered from depth hy (not only defY.y) once hel elixir is there (not only defY.el). Why: R8 watched a P.E.K.K.A walk up for 13 s. Absent = no change.
r('if(D.defY && !A.bldg && Y(A.lead.y) > D.defY.y && ELIX() < D.defY.el) return false;', 'if(D.defY && !A.bldg && Y(A.lead.y) > D.defY.y && ELIX() < D.defY.el && !(D.defY.hv && ELIX() >= D.defY.hel && Y(A.lead.y) <= D.defY.hy && A.units.some(function(u){ return u.max >= D.defY.hv; }))) return false;')

# PKT14 gene D.PKT = {el, k, m, h, dg}: once a foe Princess Tower is down, troops may be dropped past the river next to the King (one strong card, or two together), as options the look-ahead compares with playing on. Until 47 no bot ever did (0 of 110,946 troop plays in play47); the owner wins that way (runs/human/2026-12-26). el = least elixir, k = options kept, m = margin, h = look length, dg = no pocket play above this danger. Absent = no change.
r('      if(XO.length){ XO.sort(function(p, q){ return q.v - p.v || p.i - q.i; }); XO = XO.slice(0, D.SPX.k); mem._spxT = S.elapsed;', """      var hX = D.SPX.h, mX = XO.length ? null : null, KO = [];
      if(D.PKT && el0 >= D.PKT.el && hot.danger < D.PKT.dg && FOET.some(function(t){ return !t.king && !t.alive; })){
        var tkI = []; HAND.forEach(function(k0, i){ var c = realCard(k0, side); if(k0 !== "mirror" && !c.spell && !c.building && !c.pump && !c.siege && !c.miner && !(c.lifetime > 0) && el0 >= c.cost) tkI.push([i, c]); });
        FOET.forEach(function(t){ if(t.king || t.alive) return; var xK = t.x < 270 ? 178 : 362, push = function(i, i2, v){ KO.push({ i:i, i2:i2, k:HAND[i], x:xK, y:Math.round(Y(545)), v:v, pk:1 }); };
          tkI.forEach(function(p){ var c = p[1]; push(p[0], null, c.cost + (c.buildingsOnly ? 2 : 0));
            tkI.forEach(function(q){ if(q[0] !== p[0] && c.hp >= 700 && q[1].hp < c.hp && !(c.count > 1) && el0 >= c.cost + q[1].cost) push(p[0], q[0], c.cost + q[1].cost + 1 + (c.buildingsOnly ? 2 : 0)); }); }); });
        KO.sort(function(p, q){ return q.v - p.v || p.i - q.i || (p.i2 || 0) - (q.i2 || 0) || p.x - q.x; }); var one = KO.filter(function(o){ return o.i2 == null; })[0]; KO = KO.slice(0, D.PKT.k); if(one && KO.indexOf(one) < 0) KO[KO.length - 1] = one; if(KO.length) hX = Math.max(hX, D.PKT.h); }
      if(XO.length || KO.length){ XO.sort(function(p, q){ return q.v - p.v || p.i - q.i; }); XO = XO.slice(0, D.SPX.k).concat(KO); mem._spxT = S.elapsed;""")
r('      var hX = D.SPX.h, mX = XO.length ? null : null, KO = [];', '      var hX = D.SPX.h, KO = [];')
r('[{ fn:null, W:D.W || LA_W, h:D.SPX.h + SL, dl:SL }].concat(XO.map(', '[{ fn:null, W:D.W || LA_W, h:hX + SL, dl:SL }].concat(XO.map(')
r('W:D.W || LA_W, h:D.SPX.h + SL, dl:SL }; })));', 'W:D.W || LA_W, h:hX + SL, dl:SL }; })));')
r('if(sc[q] > (b ? sc[b] : sc[0] + D.SPX.m)) b = q; if(b) doX(XO[b - 1]); }', 'if(sc[q] > sc[0] + (XO[q - 1].pk ? D.PKT.m : D.SPX.m) && (!b || sc[q] > sc[b])) b = q; if(b) doX(XO[b - 1]); }')

# net.brd = 1 (BRD=1 in fork_net.py): attack rows also carry the whole board seen from the option (units in its lane / the other lane, hand, card, spot, towers).
# FKN15 genes D.FKA (attack) and D.FKD (defense) = {net, m, hm, lock}: second look at the bot's own pick by a small net taught on REAL branches (fork_net.py: full bots played every option on for 20 s). Candidates = own pick, hold, the bot's next best (4 in all, as recorded). Another option replaces the pick when the net likes it by more than m (hm for holding; hm 9 = never). Attack hold = no attack for one second, as in the recordings. Inputs are what the bot knows; no look-ahead, so about free. Absent = no change.
r('function propScore(N, x){', """function fkScore(N, x, dv){ var s = N.k * Math.max(-6, Math.min(6, dv)), i, j, z, q = [], n = N.nIn; for(i = 0; i < n; i++){ z = Math.max(-5, Math.min(5, ((x[i] || 0) - N.mu[i]) / N.sd[i])); q.push(z); s += N.l[i] * z; } for(j = 0; j < N.h; j++){ z = N.b1[j]; for(i = 0; i < n; i++) z += N.w1[j * n + i] * q[i]; if(z > 0) s += N.w2[j] * z; } return s; }
function fkPick(G, pick, hold, vals, rowOf, div){ var o = [pick], ix = vals.map(function(v, i){ return i; }).sort(function(a, b){ return vals[b] - vals[a] || a - b; }); if(hold >= 0 && hold !== pick) o.push(hold); ix.forEach(function(i){ if(o.length < 4 && o.indexOf(i) < 0) o.push(i); });
  var s0 = fkScore(G.net, rowOf(pick), 0), b = pick, bv = 0; for(var q = 1; q < o.length; q++){ var v = fkScore(G.net, rowOf(o[q]), (vals[o[q]] - vals[pick]) / div) - s0 + G.net.o - (o[q] === hold ? G.hm : G.m); if(v > bv){ bv = v; b = o[q]; } } return b; }
function fkRowA(K, x, c, own, side){ var Y = function(y){ return side === "E" ? y : 820 - y; }, tw = function(t){ return Math.round(Math.max(0, t.hp)) / 2534; }, z = function(n){ var a = []; while(n--) a.push(0); return a; }, s = c || own, fl = Math.round(s.x) >= 270, n = K.length, g = z(4 * n), hk = z(n), cd = z(n), a = [0, 0, 0, 0], H = side === "E" ? S.handE : S.handP, tm = (side === "E" ? S.towersE : S.towersP).map(tw), tf = (side === "E" ? S.towersP : S.towersE).map(tw), j;
  S.units.forEach(function(u){ if(!(u.hp > 0)) return; var me = u.side === side, w = (me ? 0 : 2) + ((Math.round(u.x) >= 270) === fl ? 0 : 1), y = Math.round(Y(u.y)), k = K.indexOf(u.key); if(k >= 0) g[w * n + k] += Math.round(u.hp) / 1000; a[w] = Math.max(a[w], (me ? y : 820 - y) / 820); });
  H.forEach(function(h){ var k = K.indexOf(h); if(k >= 0) hk[k] = 1; }); if(c && (j = K.indexOf(H[c.i])) >= 0) cd[j] = 1; if(fl){ tm = [tm[1], tm[0], tm[2]]; tf = [tf[1], tf[0], tf[2]]; }
  return x.concat([S.tick / 10800, (side === "E" ? S.elixirE : S.elixirP) / 10, (side === "E" ? S.estP : S.estE) / 10, (fl ? 540 - Math.round(s.x) : Math.round(s.x)) / 540, Math.round(s.y) / 820], a, tm, tf, g, hk, cd); }
function fkRowD(K, c, P, A, el, est, tm, tf, us){ var fl = P.ax >= 270, X = c[0] ? (fl ? 540 - c[1] : c[1]) / 540 : 0, zero = function(){ return K.map(function(){ return 0; }); }, hk = zero(), ld = zero(), j = K.indexOf(c[0]), nf = 0, no = 0, sf = 0, so = 0, bd = 1e9, lk = null, lx = Math.round(P.leadX), ly = Math.round(P.leadYB); if(j >= 0) hk[j] = 1;
  if(fl){ tm = [tm[1], tm[0], tm[2]]; tf = [tf[1], tf[0], tf[2]]; }
  us.forEach(function(u){ var near = c[0] && Math.hypot(u[2] - c[1], u[3] - c[2]) < 110; if(u[1]){ so += u[4]; if(near) no += u[4]; } else { sf += u[4]; if(near) nf += u[4]; var d = Math.hypot(u[2] - lx, u[3] - ly); if(d < bd){ bd = d; lk = u[0]; } } }); j = K.indexOf(lk); if(j >= 0) ld[j] = 1;
  return [el / 10, est / 10, S.tick / 10800, Math.min(Math.round(A.danger), 2000) / 1000, ly / 820].concat(tm.concat(tf).map(function(v){ return v / 2534; }), [X, c[2] / 820, c[3] === "hold" ? 1 : 0, c[3] === "race" ? 1 : 0, c[3] === "ans" ? 1 : 0, nf / 2000, no / 2000, sf / 4000, so / 4000, c[0] ? (c[2] - ly) / 820 : 0], hk, ld); }
function propScore(N, x){""")
r("    if(pickL === 0) return;\n    var ccL = LC[pickL-1];", "    if(D.FKA && valsL && ROLLING === 0 && !D.FKA.off){ if(S.elapsed < (mem._fkH || -9)) pickL = 0; else if(pickL !== 0){ pickL = fkPick(D.FKA, pickL, 0, valsL, function(i){ return D.FKA.net.brd ? fkRowA(D.FKA.net.keys, rowsL[i], i ? LC[i-1] : null, LC[pickL-1], side) : rowsL[i]; }, 1); if(pickL === 0) mem._fkH = S.elapsed + 1; } }\n    if(pickL === 0) return;\n    var ccL = LC[pickL-1];")
r("if(D.dHold && cP[b][4] < 0) (side", """if(D.FKD && cP.length > 1){ var Yf = function(y){ return side === "E" ? y : 820 - y; }, twF = function(t){ return Math.round(Math.max(0, t.hp)); }, tmF = (side === "E" ? S.towersE : S.towersP).map(twF), tfF = (side === "E" ? S.towersP : S.towersE).map(twF), usF = S.units.filter(function(u){ return u.hp > 0; }).map(function(u){ return [u.key, u.side === side ? 1 : 0, Math.round(u.x), Math.round(Yf(u.y)), Math.round(u.hp)]; }), elF = ELIX(), esF = side === "E" ? S.estP : S.estE;
          b = fkPick(D.FKD, b, cP.findIndex(function(o){ return o[4] < 0; }), sc, function(i){ return fkRowD(D.FKD.net.keys, cP[i], P, A, elF, esF, tmF, tfF, usF); }, 500); } if(D.dHold && cP[b][4] < 0) (side""")

# FRZ16 gene D.FRZ = {a, d, h, m, old}: Freeze used on purpose, judged by the SPX look-ahead. a = 1: on a foe tower and its defenders while own troops are at it; d = 1: on a push at the own tower or king with at least 3 elixir of troops in it. h = look-ahead ticks for these, m = margin. old = 1 keeps the old rule (which mostly froze lone tanks walking on THEIR side); 0 = planner only. Never touches a sleeping King. Absent = no change.
r('        else if(D.SPX.old && c.spell && !c.stun && c.dmg >= 400){ /* Fireball', """        else if(k === "freeze"){ if(D.FRZ){ var fR = c.radius, n0 = XO.length, dpsF = function(u){ var q = CARDS[u.key]; return (q.dmg || 0) / (q.atkSpd || 1); };
          if(D.FRZ.a) FOET.forEach(function(t){ if(!t.alive || (t.king && !t.active)) return; var at = 0; myL.forEach(function(u){ if(Math.hypot(u.x - t.x, u.y - t.y) <= (CARDS[u.key].range || 15) + t.r + 45) at += Math.min(u.hp, 1600) / 1600 * dpsF(u); }); if(at < 90) return;
            var gx = 0, gy = 0, gv = 0; foesNR.forEach(function(q){ if(Math.hypot(q.x - t.x, q.y - t.y) <= 2 * fR){ var w = uv(q); gx += q.x * w; gy += q.y * w; gv += w; } });
            if(kingSafe(t.x, t.y, fR)) addX(i, t.x, t.y, 2 + at / 100); if(gv >= 1){ gx /= gv; gy /= gv; var gd = Math.hypot(gx - t.x, gy - t.y), gk = Math.min(1, fR / Math.max(1, gd)); gx = t.x + (gx - t.x) * gk; gy = t.y + (gy - t.y) * gk; if(kingSafe(gx, gy, fR)) addX(i, gx, gy, 2.2 + at / 100 + gv / 4); } });
          if(D.FRZ.d){ var gB = null, gb = 0; foesNR.forEach(function(o){ if(Y(o.y) > 330) return; var v = 0; foesNR.forEach(function(q){ if(Math.hypot(q.x - o.x, q.y - o.y) <= fR) v += uv(q); }); if(v > gb){ gb = v; gB = o; } }); if(gB && gb >= 3 && kingSafe(gB.x, gB.y, fR)) addX(i, gB.x, gB.y, gb); }
          for(; n0 < XO.length; n0++) XO[n0].fz = 1; } }
        else if(D.SPX.old && c.spell && !c.stun && c.dmg >= 400){ /* Fireball""")
r('if(sc[q] > sc[0] + (XO[q - 1].pk ? D.PKT.m : D.SPX.m) &&', 'if(sc[q] > sc[0] + (XO[q - 1].pk ? D.PKT.m : XO[q - 1].fz ? D.FRZ.m : D.SPX.m) &&')
r("        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:hX + SL, dl:SL }]", "        if(D.FRZ && XO.some(function(o){ return o.fz; })) hX = Math.max(hX, D.FRZ.h);\n        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:hX + SL, dl:SL }]")
r('var fzi = afford(function(k,c){ return c.spell && !!c.freeze; });', 'var fzi = D.FRZ && !D.FRZ.old ? -1 : afford(function(k,c){ return c.spell && !!c.freeze; });')

# BAN17 test gene D.BAN = [keys]: the bot never casts these spells (what is a card worth as the bot plays it?). Not for a shipped bot. Absent = no change.
r('if(ELIX()>=c.cost && pred(k,c)) return i; } return -1; }', 'if(ELIX()>=c.cost && !(D.BAN && D.BAN.indexOf(k) >= 0) && pred(k,c)) return i; } return -1; }')
r('if(k === "mirror" || el0 < c.cost || (D.SPX.on', 'if(k === "mirror" || el0 < c.cost || (D.BAN && D.BAN.indexOf(k) >= 0) || (D.SPX.on')

# SPA18 genes in D.SPX: all = 1: Lightning and Fireball (2: also Arrows and Zap) are only cast through the look-ahead and the old rules for them are off. (Old: Lightning, 6 elixir, was cast by the ZAP rule for 1.5 elixir of targets.) ep = extra price per elixir of any planned damage spell, on top of the margin m; chip = 0 drops "Rocket at a tower because there is elixir". Absent = no change.
r('        else if(k === "freeze"){ if(D.FRZ){', """        else if(D.SPX.all && (k === "lightning" || k === "fireball" || (D.SPX.all > 1 && (k === "arrows" || k === "zap")))){
          var sR = c.radius, sv = function(x, y){ var h = foesNR.filter(function(q){ return Math.hypot(q.x - x, q.y - y) <= sR; }); if(k === "lightning") h = h.sort(function(p, q){ return q.hp - p.hp || p.uid - q.uid; }).slice(0, 3); return h.reduce(function(a, q){ return a + uv(q) * Math.min(1, c.dmg / q.hp) * (q.hp <= c.dmg ? 1 : .6); }, 0); }, sP = [];
          foesNR.forEach(function(o){ var q = ledX(o, k === "fireball" ? 1 : .3); sP.push(q); foesNR.forEach(function(u){ if(u.uid > o.uid && Math.hypot(u.x - o.x, u.y - o.y) < 1.8 * sR){ var w = ledX(u, k === "fireball" ? 1 : .3); sP.push([(q[0] + w[0]) / 2, (q[1] + w[1]) / 2]); } }); prT.forEach(function(t){ if(Math.hypot(t.x - q[0], t.y - q[1]) < 1.8 * sR) sP.push([(t.x + q[0]) / 2, (t.y + q[1]) / 2]); }); });
          var s1 = null, s1v = 0; sP.slice(0, 60).forEach(function(q){ if(!kingSafe(q[0], q[1], sR)) return; var v = sv(q[0], q[1]) + (c.towerDmg && prT.some(function(t){ return Math.hypot(t.x - q[0], t.y - q[1]) <= sR + t.r; }) ? c.towerDmg / 250 : 0); if(v > s1v){ s1v = v; s1 = q; } }); if(s1 && s1v >= .6 * c.cost) addX(i, s1[0], s1[1], s1v);
          prT.forEach(function(t){ if(c.towerDmg && t.hp <= c.towerDmg && kingSafe(t.x, t.y, sR)) addX(i, t.x, t.y, 9); }); }
        else if(k === "freeze"){ if(D.FRZ){""")
r('if(prT.length && el0 >= 8.5 && hot.danger < 40) addX(i, prT[0].x', 'if(prT.length && el0 >= 8.5 && hot.danger < 40 && D.SPX.chip !== 0) addX(i, prT[0].x')
r('XO[q - 1].fz ? D.FRZ.m : D.SPX.m)', 'XO[q - 1].fz ? D.FRZ.m : D.SPX.m + (D.SPX.ep && CARDS[XO[q - 1].k].spell && CARDS[XO[q - 1].k].dmg ? D.SPX.ep * CARDS[XO[q - 1].k].cost : 0))')
r('c.dmg>=400 && !(D.SPX && k === "rocket")', 'c.dmg>=400 && !(D.SPX && (k === "rocket" || D.SPX.all))')
r('var zi = afford(function(k,c){ return c.spell && !!c.stun; });', 'var zi = afford(function(k,c){ return c.spell && !!c.stun && !(D.SPX && D.SPX.all && (k === "lightning" || D.SPX.all > 1)); });')
r('var ai2 = afford(function(k,c){ return c.spell && c.dmg>0 && c.radius>=56 && !c.stun && !c.freeze; });', 'var ai2 = afford(function(k,c){ return c.spell && c.dmg>0 && c.radius>=56 && !c.stun && !c.freeze && !(D.SPX && D.SPX.all && (k === "fireball" || (D.SPX.all > 1 && k === "arrows"))); });')

# FKZ19 gene D.FKZ = {FKA, FKD}: these nets take over once the rival has SHOWN the Berserker (seenK: her first play is at least 22 ticks old; tracked info only). Absent = no change.
r("if(D.FKA && valsL && ROLLING === 0 && !D.FKA.off){", "var fkA = D.FKZ && D.FKZ.FKA && seenK(\"berserker\") ? D.FKZ.FKA : D.FKA;\n    if(fkA && valsL && ROLLING === 0 && !fkA.off){")
r("pickL = fkPick(D.FKA, pickL, 0, valsL, function(i){ return D.FKA.net.brd ? fkRowA(D.FKA.net.keys,", "pickL = fkPick(fkA, pickL, 0, valsL, function(i){ return fkA.net.brd ? fkRowA(fkA.net.keys,")
r("if(D.FKD && cP.length > 1){ var Yf", "var fkD = D.FKZ && D.FKZ.FKD && seenK(\"berserker\") ? D.FKZ.FKD : D.FKD; if(fkD && cP.length > 1){ var Yf")
r("b = fkPick(D.FKD, b, cP.findIndex(function(o){ return o[4] < 0; }), sc, function(i){ return fkRowD(D.FKD.net.keys,", "b = fkPick(fkD, b, cP.findIndex(function(o){ return o[4] < 0; }), sc, function(i){ return fkRowD(fkD.net.keys,")

# CAP20 gene D.SPX.cap = most look-ahead steps per game tick for the spell planner: a bigger job is simulated in steps of 2 (3, ..) ticks, as PR.cap does. (R11 with 5 options ran 105-111 steps a tick, the live bots at most 71 -> 50 ms spikes.) Absent = no change.
r("        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:hX + SL, dl:SL }].concat(", "        var dtX = D.SPX.cap ? Math.max(1, Math.ceil((XO.length + 1) * (hX + SL) / SL / D.SPX.cap)) : 1, hS = Math.round((hX + SL) / dtX), dS = Math.round(SL / dtX);\n        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:hS, dl:dS }].concat(")
r("(Y(1) < Y(2) ? -22 : 22)); }, W:D.W || LA_W, h:hX + SL, dl:SL }; })));", "(Y(1) < Y(2) ? -22 : 22)); }, W:D.W || LA_W, h:hS, dl:dS }; }))); jobX.dt = dtX;")

# ECO25 gene D.ECO = {el, est}: Elixir Collector goes down in quiet moments from `el` elixir on while the rival is counted at `est` or less (tracked count, no hidden data). (Old rule: 9+ elixir and nothing better to do = 13 plays in 64 matches, a dead card in hand.) Absent = no change.
r("    if(D.SPX && ROLLING === 0 && SL > 0 && !emergency && ", """    if(D.ECO && ROLLING === 0 && !emergency && hot.danger < 10 && cold.danger < 10 && S.t > 70 && !S.ot && ELIX() >= D.ECO.el && EST() <= D.ECO.est && !foesNR.some(function(u){ return u.hp > 0 && Y(u.y) < 430; })){
      var ecI = afford(function(k, c){ return !!c.pump; }); if(ecI >= 0 && PC(ecI, (MYT[0].hp <= MYT[1].hp ? 336 : 204), 168)) return; }
    if(D.SPX && ROLLING === 0 && SL > 0 && !emergency && """)

# SPOT25 gene D.PROP.sx = {n, all, k}: more defense spots. For the n best-rated plain answers (ranged troops only, or every troop / building with all = 1) two spots further back go into the look-ahead for certain: behind the tower of the attacked lane and in front of the own King; only k of the usual options are kept, so the work per tick stays the same. (12-27: 60% of all Musketeers and Wizards landed on 280,280.) Absent = no change.
r("if(PR.min == null || q[0] - vP[0] > PR.min) kP.push(q[1]); });", """if(PR.min == null || q[0] - vP[0] > PR.min) kP.push(q[1]); });
        if(PR.sx){ kP = kP.slice(0, 1 + PR.sx.k); var sxN = 0, sxD = {}; vP.map(function(v, i){ return [v, i]; }).sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; }).forEach(function(q){ var o = oP[q[1]], c = o[0] && CARDS[o[0]]; if(sxN >= PR.sx.n || !c || o[3] !== "ans" || c.spell || c.miner || sxD[o[0]] || !(PR.sx.all || (c.ranged && !c.building))) return; sxD[o[0]] = 1; sxN++;
          [[lnP, 110], [270, 190]].forEach(function(p){ if(oP.some(function(z){ return z[4] === o[4] && Math.hypot(z[1] - p[0], z[2] - p[1]) < 45; })) return; oP.push([o[0], p[0], p[1], "ans", o[4]]); vP.push(q[0]); kP.push(oP.length - 1); }); }); }""")

# SPOT28 gene D.PROP.sp = 1: the two spots of SPOT25 are ordinary options of the defense menu for every troop and building, so the option net rates them and they must earn their place among the k. Needs a net trained on them (prop4). Absent = no change.
r("        oP.push([null, 0, 0, \"hold\", -1]); HAND.forEach(function(k, i){ var c = CARDS[k]; if(!c.spell && !c.building && ELIX()", """        if(PR.sp) ranked.forEach(function(r){ if(r.c.spell || r.c.miner) return; [[lnP, 110], [270, 190]].forEach(function(p){ if(!oP.some(function(z){ return z[4] === r.i && Math.hypot(z[1] - p[0], z[2] - p[1]) < 45; })) oP.push([r.k, p[0], p[1], "ans", r.i]); }); });
        oP.push([null, 0, 0, "hold", -1]); HAND.forEach(function(k, i){ var c = CARDS[k]; if(!c.spell && !c.building && ELIX()""")

# BAN29 test gene D.BAN now holds for troops and buildings too (defense menu, race play, two-card pushes, anti-leak play). Not for a shipped bot. Absent = no change.
r('HAND.forEach(function(k,i){ var c=CARDS[k]; if(ELIX() < c.cost) return; var sc = defScore(', 'HAND.forEach(function(k,i){ var c=CARDS[k]; if(ELIX() < c.cost || (D.BAN && D.BAN.indexOf(k) >= 0)) return; var sc = defScore(')
r('if(!c.spell && !c.building && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100)', 'if(!c.spell && !c.building && !(D.BAN && D.BAN.indexOf(k) >= 0) && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100)')
r('if(qi !== i && q !== "mirror" && !d.spell', 'if(qi !== i && q !== "mirror" && !(D.BAN && D.BAN.indexOf(q) >= 0) && !d.spell')
r('if(!c.spell && !c.building && c.cost <= ELIX() && c.hp > lkH)', 'if(!c.spell && !c.building && !(D.BAN && D.BAN.indexOf(k) >= 0) && c.cost <= ELIX() && c.hp > lkH)')

# SPW30 genes in D.SPX: w = {..} changes evaluation weights for the spell planner only (w.cnt 1 = a group's body counts as its share of the card, not as a whole card, so Barbarians or Goblins no longer make Lightning look cheap); pr = {card: price per elixir} instead of ep. Absent = no change.
r("        var jobX = laJob(side, D, [{ fn:null, W:D.W || LA_W, h:hS, dl:dS }]", "        var wX = D.SPX.w ? Object.assign({}, D.W || LA_W, D.SPX.w) : D.W || LA_W;\n        var jobX = laJob(side, D, [{ fn:null, W:wX, h:hS, dl:dS }]")
r("(Y(1) < Y(2) ? -22 : 22)); }, W:D.W || LA_W, h:hS, dl:dS }", "(Y(1) < Y(2) ? -22 : 22)); }, W:wX, h:hS, dl:dS }")
r("(D.SPX.ep && CARDS[XO[q - 1].k].spell && CARDS[XO[q - 1].k].dmg ? D.SPX.ep * CARDS[XO[q - 1].k].cost : 0)", "(D.SPX.ep && CARDS[XO[q - 1].k].spell && CARDS[XO[q - 1].k].dmg ? (D.SPX.pr && D.SPX.pr[XO[q - 1].k] != null ? D.SPX.pr[XO[q - 1].k] : D.SPX.ep) * CARDS[XO[q - 1].k].cost : 0)")

# REAL31 gene D.RF = {a, s, d}: the bots inside the look-ahead play more like the real ones (both sides, as FM self gives the foe this profile). a = 1: the learned attack net (FKA, with its one-second hold) also steers plays in the imagined seconds; s = 1: Fireball, Arrows and Zap are cast there by the simple rules (with SPX.all nobody cast any damage spell in the imagination); d = 1: the defense answer there is the option net's pick (PROP.net, net RF.net if given; one look every .7 s) instead of the first rule answer. Nothing changes outside the look-ahead. Absent = no change.
r("if(fkA && valsL && ROLLING === 0 && !fkA.off)", "if(fkA && valsL && (ROLLING === 0 || (D.RF && D.RF.a)) && !fkA.off)")
r("    var fi = afford(function(k,c){ return c.spell && c.dmg>=400 && !(D.SPX && (k === \"rocket\" || D.SPX.all)); });", "    var spA = D.SPX && D.RF && D.RF.s && ROLLING > 0 ? 0 : D.SPX && D.SPX.all; /* spell rules inside the look-ahead */\n    var fi = afford(function(k,c){ return c.spell && c.dmg>=400 && !(D.SPX && (k === \"rocket\" || (k === \"lightning\" && D.SPX.all) || spA)); });")
r('!(D.SPX && D.SPX.all && (k === "lightning" || D.SPX.all > 1))', '!(D.SPX && D.SPX.all && (k === "lightning" || spA > 1))')
r('!(D.SPX && D.SPX.all && (k === "fireball" || (D.SPX.all > 1 && k === "arrows")))', '!(D.SPX && D.SPX.all && (k === "fireball" || (spA > 1 && k === "arrows")))')
r("    var top = ranked[0], pp0 = placeFor(top.c);", """    if(D.RF && D.RF.d && ROLLING > 0 && D.PROP && brain >= 3){ if(S.elapsed < (mem._rfH || -9)) return false; mem._rfH = S.elapsed + .7;
      var lnR = P.ax < 270 ? 118 : 422, oR = [], twR = function(t){ return Math.round(Math.max(0, t.hp)); };
      ranked.forEach(function(r){ var p0 = placeFor(r.c); oR.push([r.k, Math.round(p0[0]), Math.round(p0[1]), "ans", r.i]); if(r.c.spell) return; [[lnR, 300], [270, 290], [lnR, 190]].forEach(function(q){ if(HYP(q[0] - p0[0], q[1] - p0[1]) > 45) oR.push([r.k, q[0], q[1], "ans", r.i]); }); });
      oR.push([null, 0, 0, "hold", -1]);
      var vR = propScore(D.RF.net || D.PROP.net, { ax:P.ax, el:Math.round(ELIX()*10)/10, es:Math.round(EST()*10)/10, ot:S.ot?1:0, t:S.tick, h:HAND, tm:(side==="E"?S.towersE:S.towersP).map(twR), tf:(side==="E"?S.towersP:S.towersE).map(twR), lx:Math.round(P.leadX), ly:Math.round(P.leadYB), dg:Math.round(A.danger),
        u:S.units.filter(function(u){ return u.hp > 0 && (u.side === side || (u.born||0) <= S.tick - 22); }).map(function(u){ return [u.key, u.side===side?1:0, Math.round(u.x), Math.round(Y(u.y)), Math.round(u.hp)]; }), o:oR }), bR = 0;
      vR.forEach(function(v, i){ if(v > (bR ? vR[bR] : vR[0] + D.PROP.m / 500)) bR = i; }); if(oR[bR][4] < 0) return false; mem.lastDefKey = oR[bR][0]; return PC(oR[bR][4], oR[bR][1], oR[bR][2]); }
    var top = ranked[0], pp0 = placeFor(top.c);""")
# FKS32 gene D.SPX.fk = {net, m, hm}: correction net for the spell planner, learned from real branches (tools/fork_rec.js KINDS=S, fork_net.py S). It sees the board the way the player does (foe troops after 22 ticks, no burrowed ones) and may swap the planner's pick for another cast (margin m) or for no cast (margin hm). Absent = no change.
r("function propScore(N, x){", """function fkRowS(K, b, t, el, est, o, ref){ /* b = {h, tm, tf, u:[[key, mine, x, y, hp]]} own frame; o = [key, x, y] or null = no cast; ref = spot whose lane counts */
  var z = function(n){ var a = []; while(n--) a.push(0); return a; }, s = o || ref, fl = s[1] >= 270, N = K.length, g = z(4 * N), hk = z(N), cd = z(N), a = [0, 0, 0, 0], n = [0, 0, 0, 0, 0, 0], j;
  b.u.forEach(function(u){ var w = (u[1] ? 0 : 2) + ((u[2] >= 270) === fl ? 0 : 1); a[w] = Math.max(a[w], (u[1] ? u[3] : 820 - u[3]) / 820); j = K.indexOf(u[0]); if(j >= 0) g[w * N + j] += u[4] / 1000;
    if(o){ var dx = u[2] - s[1], dy = u[3] - s[2], d2 = dx * dx + dy * dy, q = u[1] ? 0 : 3; if(d2 < 3600){ n[q] += u[4] / 1000; n[q + 1] += .2; } if(d2 < 14400) n[q + 2] += u[4] / 1000; } });
  b.h.forEach(function(h){ j = K.indexOf(h); if(j >= 0) hk[j] = 1; }); if(o && (j = K.indexOf(o[0])) >= 0) cd[j] = 1;
  var f = function(q){ q = fl ? [q[1], q[0], q[2]] : q; return q.map(function(v){ return v / 2534; }); };
  return [t / 10800, el / 10, est / 10, o ? 0 : 1, o ? (fl ? 540 - s[1] : s[1]) / 540 : 0, o ? s[2] / 820 : 0].concat(n, a, f(b.tm), f(b.tf), g, hk, cd); }
function propScore(N, x){""")
r("&& (!b || sc[q] > sc[b])) b = q; if(b) doX(XO[b - 1]); } };", """&& (!b || sc[q] > sc[b])) b = q;
          if(D.SPX.fk && !XO.some(function(o){ return o.i2 != null; })){ var Fs = D.SPX.fk, tS = function(t){ return Math.round(Math.max(0, t.hp)); }, bS = { h:HAND.slice(), tm:(side==="E"?S.towersE:S.towersP).map(tS), tf:(side==="E"?S.towersP:S.towersE).map(tS), u:S.units.filter(function(u){ return u.hp > 0 && (u.side === side || (!u.burrowed && (u.born||0) <= S.tick - 22)); }).map(function(u){ return [u.key, u.side===side?1:0, Math.round(u.x), Math.round(Y(u.y)), Math.round(u.hp)]; }) };
            var eS = Math.round(ELIX()*10)/10, fS = Math.round(EST()*10)/10, oS = function(q){ var o = XO[q - 1]; return [o.k, Math.round(o.x), Math.round(Y(o.y))]; }, rS = oS(b || 1), b0S = b, wS = function(q){ return fkScore(Fs.net, fkRowS(Fs.net.keys, bS, S.tick, eS, fS, q ? oS(q) : null, rS), (sc[q] - sc[b0S]) / 500); }, s0S = wS(b), vS = 0;
            for(var qS = 0; qS <= XO.length; qS++) if(qS !== b0S){ var dS2 = wS(qS) - s0S + Fs.net.o - (qS ? Fs.m : Fs.hm); if(dS2 > vS){ vS = dS2; b = qS; } } }
          if(b) doX(XO[b - 1]); } };""")

# PLY33 (12-30) gene D.PLY {net, h, dt, k, r1, r2, m, cap, pool}: "play it out". After every defense net the own pick, holding and the next best options are played on for h ticks by the light brains on both sides, from what the bot may know (22 ticks, seen cards; unseen ones drawn from pool; rival = itself), r1 drawn rivals each, judged by the win-chance net; a leader is checked on r2 more. Sliced: cap steps a tick, and the play-outs include that delay.
r("function rollout(side, prof, playFn, W, horizon){", """function plyU(q){ return function(){ q = (Math.imul(q, 1664525) + 1013904223) >>> 0; return q / 4294967296; }; }
function plyBelief(side, z, pool){ var o = laFairMask(side, snapState()), foe = side === "E" ? "P" : "E", mem = side === "E" ? o.aiMem : o.aiMemP, sn = {}, used = {}, u = plyU((Math.imul(z + 7, 2654435761) ^ Math.imul((o.tick || 0) + 1, 40503)) >>> 0); for(var i = 0; i < 5; i++) u();
  ((mem && mem.plays) || []).forEach(function(p){ if(p.t <= o.elapsed - 22 * SIM_H) sn[p.key] = 1; }); ["hand", "queue"].forEach(function(w){ o[w + foe].forEach(function(k){ if(sn[k]) used[k] = 1; }); });
  ["hand", "queue"].forEach(function(w){ o[w + foe] = o[w + foe].map(function(k){ if(sn[k]) return k; do{ k = pool[Math.floor(u() * pool.length)]; } while(used[k]); used[k] = 1; return k; }); }); return o; }
function plyWin(N, side){ if(S.over) return S.winner === side ? 1 : S.winner === "P" || S.winner === "E" ? 0 : .5; var l = Math.max(-30, Math.min(30, valOne(N, side === "P" ? "E" : "P") - valOne(N, side))), e = 1 + l / 1048576; for(var i = 0; i < 20; i++) e *= e; return 1 / (1 + e); } /* e^l by products only: same bits on every device */
function plyLook(side, prof, G, cP, b, sc, done){ var o = [b], h = cP.findIndex(function(c){ return c[4] < 0; }), base = {}, foe = side === "E" ? "P" : "E"; if(h >= 0 && h !== b) o.push(h);
  sc.map(function(v, i){ return [v, i]; }).sort(function(p, q){ return q[0] - p[0] || p[1] - q[1]; }).forEach(function(q){ if(o.length < G.k && o.indexOf(q[1]) < 0) o.push(q[1]); }); if(o.length < 2) return done(b);
  var V = o.map(function(){ return []; }), mean = function(r){ return r.reduce(function(p, q){ return p + q; }, 0) / r.length; };
  function go(L, z0, r, next){ var n = Math.round(G.h / G.dt), D = Math.max(1, Math.ceil(L.length * r * n / G.cap)), dl; D = Math.max(1, Math.ceil(L.length * r * (n + D / G.dt) / G.cap)); dl = Math.max(1, Math.round(D / G.dt)); base = {}; for(var z = z0; z < z0 + r; z++) base[z] = plyBelief(side, z, G.pool);
    var specs = []; L.forEach(function(q){ for(var z = z0; z < z0 + r; z++) (function(z, c){ specs.push({ h:n + dl, dl:dl, base:base[z], init:function(){ S.rngState = (S.rngState ^ Math.imul(z, 2654435761)) >>> 0; var u = plyU((Math.imul(z, 40503) ^ (S.tick || 0)) >>> 0); u(); S.aiTimer += u() * .4; S.aiTimerP += u() * .4; var f = "elixir" + foe; S[f] = Math.max(0, Math.min(10, S[f] + u() - .5)); }, fn:c[4] < 0 ? function(){} : function(){ playCard(side, c[4], c[1], side === "E" ? c[2] : AH - c[2]); }, sc:function(){ return plyWin(G.net, side); } }); })(z, cP[o[q]]); });
    var job = laJob(side, prof, specs); job.dt = G.dt; job.foeProf = prof; laStat(side, "plySteps", job.total);
    LA_PEND[side] = { S:S, at:S.tick + D, job:job, per:G.cap, finish:function(sv){ L.forEach(function(q, i){ for(var z = 0; z < r; z++) V[q].push(sv[i * r + z]); }); next(); } }; }
  function lead(){ var k = 0; V.forEach(function(v, i){ if(i && mean(v) > mean(V[k])) k = i; }); return k && mean(V[k]) > mean(V[0]) + G.m ? k : 0; }
  go(o.map(function(_, i){ return i; }), 1, G.r1, function(){ var k = lead(); if(!k || !G.r2) return done(o[k]); go([0, k], G.r1 + 1, G.r2, function(){ done(mean(V[k]) > mean(V[0]) + G.m ? o[k] : o[0]); }); }); }
function rollout(side, prof, playFn, W, horizon){""")
r("restoreState(j.base); j.i = 0; j.dead = false;", "restoreState(sp.base || j.base); j.i = 0; j.dead = false; if(sp.init) sp.init();")
r("if(j.i >= sp.h || j.dead) sc = j.dead ? -1e18 : evalFor(j.side, sp.W);", "if(j.i >= sp.h || j.dead) sc = j.dead ? -1e18 : sp.sc ? sp.sc() : evalFor(j.side, sp.W);")
r("if(D.dHold && cP[b][4] < 0) (side === \"E\" ? S.aiMem : S.aiMemP)._pH = S.elapsed; doP(cP[b]); } };", "var endP = function(b){ if(D.dHold && cP[b][4] < 0) (side === \"E\" ? S.aiMem : S.aiMemP)._pH = S.elapsed; doP(cP[b]); }; if(D.PLY && cP.length > 1) plyLook(side, D, D.PLY, cP, b, sc, endP); else endP(b); } };")

# PLY42 (12-30) genes D.PLY.s / .a: "play it out" also decides spells and free attacks. s = 1: when the spell planner wants to cast, that cast, no cast and its next best casts are played on like the defense options (a tower-finishing cast goes at once); while the bot thinks, the aim follows the troop it was aimed at (plyAim: same shift in the play-outs and in the real cast). a = 1: the same for a free attack play against holding (then a second of rest) and the next best attacks. sk / ak = most options (default k). Absent = no change.
r("function plyLook(side, prof, G, cP, b, sc, done){", """function plyAnch(side, x, y, k){ var a = null, bd = 3600, t; if(S.towersP.concat(S.towersE).some(function(q){ return Math.abs(q.x - x) < 3 && Math.abs(q.y - y) < 3; })) return null;
  S.units.forEach(function(u){ if(u.hp <= 0 || u.burrowed || (u.side !== side && (u.born||0) > S.tick - 22)) return; t = (u.x - x) * (u.x - x) + (u.y - y) * (u.y - y); if(t < bd){ bd = t; a = u; } }); return a && [a.uid, a.x, k === "log" ? null : a.y]; } /* the Log keeps its row: it must start on the own half */
function plyAim(side, x, y, a){ if(!a) return [x, y]; var u = S.units.filter(function(q){ return q.uid === a[0] && q.hp > 0; })[0]; if(!u) return [x, y]; var nx = Math.max(12, Math.min(528, Math.round(x + u.x - a[1]))), ny = Math.max(12, Math.min(AH - 12, Math.round(a[2] == null ? y : y + u.y - a[2])));
  return (side === "E" ? S.towersP : S.towersE).some(function(t){ return t.king && t.hp > 0 && !t.active && HYP(t.x - nx, t.y - ny) <= 125 + t.r; }) ? [x, y] : [nx, ny]; }
function plyLook(side, prof, G, cP, b, sc, done){""")
r("playCard(side, c[4], c[1], side === \"E\" ? c[2] : AH - c[2]); }, sc:function(){ return plyWin", "var w = side === \"E\" ? c[2] : AH - c[2], p = c[5] ? plyAim(side, c[1], w, c[5]) : [c[1], w]; playCard(side, c[4], p[0], p[1]); }, sc:function(){ return plyWin")
r("          if(b) doX(XO[b - 1]); } };", """          if(b && D.PLY && D.PLY.s && XO[b - 1].v < 9 && !XO.some(function(o){ return o.i2 != null; })){ laStat(side, "plyS"); var cS = [[null, 0, 0, "hold", -1]].concat(XO.map(function(o){ return [o.k, o.x, Y(o.y), "spell", o.i, CARDS[o.k].spell && !CARDS[o.k].building ? plyAnch(side, o.x, o.y, realKey(o.k, side)) : null]; }));
            plyLook(side, D, D.PLY.sk ? Object.assign({}, D.PLY, { k:D.PLY.sk }) : D.PLY, cS, b, sc, function(z){ if(z !== b) laStat(side, z ? "plySo" : "plySn"); if(z){ var o = XO[z - 1], p = plyAim(side, o.x, o.y, cS[z][5]); doX(Object.assign({}, o, { x:p[0], y:p[1] })); } }); }
          else if(b) doX(XO[b - 1]); } };""")
r("    if(pickL === 0) return;\n    var ccL = LC[pickL-1];\n", """    if(pickL === 0) return;
    if(D.PLY && D.PLY.a && ROLLING === 0 && SL > 0 && valsL){ laStat(side, "plyA"); plyLook(side, D, D.PLY.ak ? Object.assign({}, D.PLY, { k:D.PLY.ak }) : D.PLY, [[null, 0, 0, "hold", -1]].concat(LC.map(function(c){ return [HAND[c.i], c.x, c.y, "atk", c.i]; })), pickL, valsL, function(z){ if(z !== pickL) laStat(side, z ? "plyAo" : "plyAn"); if(!z){ mem._fkH = S.elapsed + 1; return; }
        var c = LC[z - 1]; if(c.kind === "support") mem.lastSupportT = S.elapsed; if(c.kind === "conv") mem.lastConvT = S.elapsed; PC(c.i, c.x, c.y); }); return; }
    var ccL = LC[pickL-1];
""")
# ALT44 (01-02) gene D.ALT {min, c:{card:weight}, set:{genes}}: weights by OWN deck. The bot knows its own eight cards (hand + queue) from the start, nothing about the rival is used. Sum of c over the eight >= min -> the genes in set replace the normal ones, else nothing changes.
#   Two fixed profiles without ALT are made once, so look-aheads and imagined rivals never choose again. Absent = no change.
r("  var D = prof || profForTier(difficulty), brain = D.brain, F = D.F || {};\n  var FOESIDE", "  var D = altProf(prof || profForTier(difficulty), side), brain = D.brain, F = D.F || {};\n  var FOESIDE")
r("function aiBrain(dt, side, prof){\n", """function altProf(D, side){ var A = D.ALT; if(!A || !S) return D; var H = side === "E" ? S.handE : S.handP, Q = side === "E" ? S.queueE : S.queueP, n = 0, i; if(!H || !Q) return D;
  for(i = 0; i < H.length; i++) n += A.c[H[i]] || 0; for(i = 0; i < Q.length; i++) n += A.c[Q[i]] || 0;
  if(!A._p){ var a = Object.assign({}, D), b = Object.assign({}, D, A.set); delete a.ALT; delete b.ALT; A._p = [a, b]; } return A._p[n >= A.min ? 1 : 0]; }
function aiBrain(dt, side, prof){
""")
