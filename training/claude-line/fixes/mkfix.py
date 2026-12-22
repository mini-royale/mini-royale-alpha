# fixes/mkfix.py — targeted brain fixes from loss review, each behind a profile gene (absent gene = live behaviour, byte-identical play).
# usage: python3 fixes/mkfix.py <in.html> <out.html>
# FIX1 punish window (sin 6 passivity: CHL leaves 74% of rich-vs-broke openings unpunished, sel1 sins 600 g):
#   D.punishAdv replaces the hard-coded 3.5 elixir advantage that starts a push, D.punishMin the 6-elixir floor.
import sys, os, re
if os.environ.get("SHIP") and "__file__" in globals():  # SHIP=1: leave out the offline teachers (FIX8, FIX10); their code never enters a release file
    src = open(__file__).read(); src = re.sub(r"\n# FIX8 .*?(?=\n# FIX9 )", "", src, flags=re.S); src = re.sub(r"\n# FIX10 .*?(?=\nopen\(sys\.argv\[2\])", "", src, flags=re.S)
    exec(compile(src, "mkfix-ship", "exec"), {"__name__": "ship"}); sys.exit(0)
s = open(sys.argv[1]).read()
a = "(brain>=2 && advantage >= 3.5 && ELIX() >= 6)"
assert s.count(a) == 1
s = s.replace(a, "(brain>=2 && advantage >= (D.punishAdv == null ? 3.5 : D.punishAdv) && ELIX() >= (D.punishMin == null ? 6 : D.punishMin))")
# FIX2 bridge spam (owner 12-21; CHL calm troop plays: 73% at the bridge, 2.5% in the back, 1250 games of pol4):
#   split pressure fires 75% of calm ticks at >=5.5 elixir, cheap units at y 340 / Hog at 392. Genes: D.splitP (chance), D.splitEl (elixir bar), D.splitY (placement y).
a = "if(brain>=3 && ELIX() >= 5.5 && cold.danger < 8 && sRand() < 0.75 && !holdOpen"
assert s.count(a) == 1
s = s.replace(a, "if(brain>=3 && ELIX() >= (D.splitEl == null ? 5.5 : D.splitEl) && cold.danger < 8 && sRand() < (D.splitP == null ? 0.75 : D.splitP) && !holdOpen")
a = "if(splitI>=0){ PC(splitI, cold.x, 340); return; }"
assert s.count(a) == 1
s = s.replace(a, "if(splitI>=0){ PC(splitI, cold.x, D.splitY == null ? 340 : D.splitY); return; }")
# FIX3 defend in our half (owner 12-21 "spams the bridge"; CHL troop plays with foe units approaching on THEIR side (y 410-560):
#   86% placed at the bridge, 1641/1902, pol4 shard 0). placeFor aims at foe lead y minus an offset, so a foe still across the river
#   pulls the defender to the bridge (clamp 400). Gene D.defCap: max defender y for non-buildings (default 400 = live).
a = "      if(py > 400) py = 400; if(py < 120) py = 120;\n      return [px, py];"
assert s.count(a) == 1
s = s.replace(a, "      if(py > 400) py = 400; if(py < 120) py = 120;\n      if(D.defCap != null && !cc.building && py > D.defCap) py = D.defCap;\n      return [px, py];")
# FIX4 answer the support, not the tank (sin 4; CHL poorTroop 44%: first target a tank with a damage-dealer within 200 px).
#   Gene D.supAim: vs a tank push with support behind, ranged/splash/swarm defenders are placed on the support unit.
a = "      wincon:A.wincon, tank:A.tank, swarm:A.swarm, berserker:A.berserker };"
assert s.count(a) == 1
s = s.replace(a, a + "\n    if(D.supAim && A.tank && A.lead){ var supU = null; A.units.forEach(function(u){ var cu = CARDS[u.key]; if(u !== A.lead && cu && cu.hp < 1300 && cu.dmg >= 100 && Math.hypot(u.x - A.lead.x, u.y - A.lead.y) <= 200 && (!supU || Y(u.y) < Y(supU.y))) supU = u; }); P.sup = supU; }")
a = "    function placeFor(cc){\n      var px, py;"
assert s.count(a) == 1
s = s.replace(a, a + "\n      if(D.supAim && P.sup && !cc.building && cc.hp < 1300 && (cc.range > 40 || cc.splash > 0 || isSwarm(cc))){ px = P.sup.x; py = Math.max(150, Y(P.sup.y) - (cc.range > 40 ? 110 : 40)); if(py > 400) py = 400; if(D.defCap != null && py > D.defCap) py = D.defCap; return [px, py]; }")
# FIX5 cheaper answers (sin 2 negative trades: CHL answers 21% of exchanges for >= push cost + 2). The defense ranker only docks
#   an answer costing > threat value + 3.5, at 0.35/elixir (the live copy of this line; a second copy at 0.25 is not reached live). Genes D.ovpT (threshold), D.ovpK (per-elixir penalty), D.ovpD (danger ceiling; live 90 skips almost every real defense).
a = "      if(A.danger < 90 && c.cost > A.value + 3.5) s -= (c.cost - A.value - 3.5)*0.35; // overkill discipline"
assert s.count(a) == 1
s = s.replace(a, "      if(A.danger < (D.ovpD == null ? 90 : D.ovpD) && c.cost > A.value + (D.ovpT == null ? 3.5 : D.ovpT)) s -= (c.cost - A.value - (D.ovpT == null ? 3.5 : D.ovpT))*(D.ovpK == null ? 0.35 : D.ovpK); // overkill discipline")
# REC hook (training-only, no play change): the sliced defense look-ahead (the live path) never called __mrRecDef; record its verdicts.
a = "          var bSc = sc[0] + 120, bC = null; if(sc[1] > bSc){ bSc = sc[1]; bC = \"HOLD\"; }"
assert s.count(a) == 1
s = s.replace(a, "          if(typeof window !== \"undefined\" && window.__mrRecDef) window.__mrRecDef(side, rk.map(function(r, ri){ return { fx: r.fx, ro: ri === 0 ? sc[0] : sc[ri + 1] }; }), sc[1]);\n" + a)
# DEEP TEACHER (training-only gene D.tHdef): horizon of the live (sliced) defense look-ahead; default LA_HORIZON_DEF (210).
#   Recording profiles use a longer horizon so the distilled DEFNET learns verdicts the runtime search cannot see.
a = "var nCandS = Math.min(2, ranked.length), specsD = [{ fn:function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF }, { fn:null, W:W, h:LA_HORIZON_DEF }];"
assert s.count(a) == 1
s = s.replace(a, a.replace("h:LA_HORIZON_DEF", "h:(D.tHdef || LA_HORIZON_DEF)"))
a = "specsD.push({ fn:function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF });"
assert s.count(a) == 1
s = s.replace(a, a.replace("h:LA_HORIZON_DEF", "h:(D.tHdef || LA_HORIZON_DEF)"))
# FIX6 defend -> counter-push (owner 12-21): in 60 bot-games the learned attack brain was OFFERED a counter-push in 1 window (5 elixir
#   needed right after defending; mean elixir when quiet 2.54). Genes: D.convEl (elixir floor, live 5), D.convY (how far survivors may
#   have walked, live 380), D.convSup (also offer a cheap troop BEHIND the strongest survivor). The net still decides.
a = "var survL = myUnits.filter(function(u){ return u.hp < u.max && Y(u.y) < 380 "
assert s.count(a) == 1
s = s.replace(a, a.replace("< 380 ", "< (D.convY || 380) "))
a = "if(survL.length && hot.danger < 12 && cold.danger < 12 && ELIX() >= 5){"
assert s.count(a) == 1
s = s.replace(a, a.replace(">= 5", ">= (D.convEl == null ? 5 : D.convEl)"))
a = "          addL(afford(function(k,c){ return !c.spell && !c.buildingsOnly && c.hp >= 1300; }), leadSL.x, Math.min(392, Y(leadSL.y) + 60), \"conv\");\n"
assert s.count(a) == 1
s = s.replace(a, a + "          if(D.convSup) addL(afford(function(k,c){ return !c.spell && !c.buildingsOnly && !c.building && !c.pump && !c.siege && c.hp < 1300; }), leadSL.x, Math.max(130, Math.min(392, Y(leadSL.y) - 70)), \"conv\");\n")
# FIX7 OFFENSE MENU + TEACHER v2 (owner 12-21: back builds, splits, passive/aggressive learned, not hard-coded).
#   D.menu2 adds real back plays (King y 108; the old menu never went behind y 168): tank/wincon at y 62 in either lane, cheap split at (270, 48),
#   and 4 extra head inputs. D.ATKNET = learned residual on the choice (absent = no change). Teacher hook (window.__offTeach, training only)
#   rolls EVERY option + hold for __offTeachH ticks.
a = "    var rowsL = [stF.concat(holdF)];\n    LC.forEach(function(cn){ rowsL.push(stF.concat(cn.f)); });\n"
assert s.count(a) == 1
s = s.replace(a, """    if(D.menu2 && hot.danger < 12 && cold.danger < 12 && !fundL && !(holdOpen && ELIX() < 7)){
      var bkL = afford(function(k,c){ return k!=="hog" && !c.spell && !c.building && !c.pump && !c.siege && !c.miner && (c.buildingsOnly || c.hp >= 1300); });
      addL(bkL, 118, 62, "back"); addL(bkL, 422, 62, "back");
      addL(afford(function(k,c){ return !c.spell && !c.building && !c.pump && !c.siege && !c.miner && !c.buildingsOnly && c.cost <= 4 && c.hp < 1300; }), 270, 48, "back");
    }
""" + a + """    if(D.menu2){ rowsL[0] = rowsL[0].concat([0,0,0,0]); LC.forEach(function(cn, ci){ rowsL[ci+1] = rowsL[ci+1].concat([cn.kind==="back"?1:0, cn.y/410, cn.kind==="conv"?1:0, cn.kind==="back"&&cn.x===270?1:0]); }); }
""")
a = "    var ansNeed = !!(D.MLP && D.MLP.nIn > 104) "
assert s.count(a) == 1
s = s.replace(a, a + "|| !!D.menu2 ")
a = "      valsL[0] += (D.holdBias || 0);\n"
assert s.count(a) == 1
s = s.replace(a, a + "      if(D.ATKNET){ var AN = D.ATKNET; valsL = valsL.map(function(v0, ri){ var r0 = rowsL[ri], hs = AN.b2; for(var ha = 0; ha < AN.h; ha++){ var z = AN.b1[ha]; for(var hb = 0; hb < AN.n; hb++) z += AN.w1[ha*AN.n+hb] * (((r0[hb] || 0) - AN.mu[hb]) / AN.sd[hb]); hs += AN.w2[ha] * Math.tanh(z); } return v0 + hs; }); }\n")
i = s.index("if(typeof window !== \"undefined\" && window.__mrRec) window.__mrRec(side, rowsL, pickL);"); i = s.index("\n", i) + 1
s = s[:i] + """      if(typeof window !== "undefined" && window.__offTeach && D.menu2 && ROLLING===0 && rowsL.length > 1 && S.elapsed - (mem._otT||-9) >= 2.5){ /* training only */
        mem._otT = S.elapsed; var otSc = [];
        for(var oti = 0; oti < rowsL.length; oti++) otSc.push(rollout(side, D, oti === 0 ? null : (function(cn){ return function(){ PC(cn.i, cn.x, cn.y); }; })(LC[oti-1]), D.W || LA_W, +(window.__offTeachH || 780)));
        window.__offTeach(side, rowsL, otSc, pickL); }
""" + s[i:]
# FIX8 PLAYING TEACHERS (offline only, far over the frame budget; to measure a teacher's ceiling before copying it - BRAIN-PLAN step 1).
#   D.dTeach = {h, h0, keep, m}: at a defense decision roll EVERY affordable answer at several spots, HOLD (let the tower take it) and
#   RACE (ignore it, push the other lane); short pass h0 for all, long pass h for the best few + the heuristic pick; m = margin over that pick.
#   D.oTeach = {h}: the attack choice is the argmax of the long rollouts instead of the net. Absent genes = no change.
a = "      if(SL > 0){\n        var nCandS = Math.min(2, ranked.length), specsD"
assert s.count(a) == 1
s = s.replace(a, """      if(D.dTeach){
        var DT = D.dTeach, laneT = P.ax < 270 ? 118 : 422, optT = [], mkT = function(i, x, y, tag){ optT.push({ i:i, x:Math.round(x), y:Math.round(y), tag:tag, k:i < 0 ? null : HAND[i] }); };
        ranked.forEach(function(r, ri){ if(DT.top && ri >= DT.top) return; var p0 = placeFor(r.c); mkT(r.i, p0[0], p0[1], "ans"); if(r.c.spell || DT.noSpot) return;
          [[laneT, 300], [270, 290], [laneT, 190]].forEach(function(q){ if(Math.hypot(q[0] - p0[0], q[1] - p0[1]) > 45) mkT(r.i, q[0], q[1], "ans"); }); });
        if(!DT.noHold) mkT(-1, 0, 0, "hold");
        if(!DT.noRace) HAND.forEach(function(k, i){ var c = CARDS[k]; if(!c.spell && !c.building && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100)) mkT(i, 540 - laneT, 380, "race"); });
        var rollT = function(o, h){ if(!DT.jit) return rollout(side, D, o.i < 0 ? null : function(){ PC(o.i, o.x, o.y); }, W, h); var acc = 0; for(var jt = 1; jt <= DT.jit; jt++) (function(z){ acc += rollout(side, D, function(){ S.rngState = (S.rngState ^ Math.imul(z, 2654435761) ^ Math.imul(S.tick + 1, 40503)) >>> 0; if(o.i >= 0) PC(o.i, o.x, o.y); }, W, h); })(jt); return acc / DT.jit; };
        if(DT.lag){ if(mem._dtAt == null || S.tick - mem._dtAt > DT.lag + 20){ mem._dtAt = S.tick; mem._laT = S.elapsed - 9; return true; } if(S.tick - mem._dtAt < DT.lag){ mem._laT = S.elapsed - 9; return true; } mem._dtAt = null; }
        optT.forEach(function(o){ o.s = rollT(o, DT.h0); }); var top0 = optT[0];
        var keepT = optT.slice().sort(function(a, b){ return b.s - a.s; }).slice(0, DT.keep); [top0].concat(optT.filter(function(o){ return o.tag === "hold"; })).forEach(function(o){ if(keepT.indexOf(o) < 0) keepT.push(o); });
        if(DT.h) keepT.forEach(function(o){ o.s = rollT(o, DT.h); }); else keepT = optT; var bT = top0; keepT.forEach(function(o){ if(o !== top0 && o.s > (bT === top0 ? top0.s + DT.m : bT.s)) bT = o; });
        if(typeof window !== "undefined" && window.__dtRec) window.__dtRec({ sd:side, t:S.tick, el:Math.round(ELIX()*10)/10, es:Math.round(EST()*10)/10, h:HAND.slice(), q:QUEUE[0], tm:(side==="E"?S.towersE:S.towersP).map(function(t){ return Math.round(Math.max(0, t.hp)); }), tf:(side==="E"?S.towersP:S.towersE).map(function(t){ return Math.round(Math.max(0, t.hp)); }), ot:S.ot?1:0, lx:Math.round(P.leadX), ly:Math.round(P.leadYB), lk:P.leadKey, dg:Math.round(A.danger), ax:P.ax,
          u:S.units.filter(function(u){ return u.hp > 0 && (u.side === side || (u.born||0) <= S.tick - 22); }).map(function(u){ return [u.key, u.side===side?1:0, Math.round(u.x), Math.round(Y(u.y)), Math.round(u.hp)]; }), o:optT.map(function(o){ return [o.k, o.x, o.y, o.tag, Math.round(o.s)]; }), top:0, b:optT.indexOf(bT) });
        if(DT.noPlay) mem._dtHold = false; else {
        if(typeof window !== "undefined" && window.__dtLog) window.__dtLog(side, bT === top0 ? "same" : bT.tag === "ans" ? (bT.k === top0.k ? "spot" : "card") : bT.tag);
        mem._dtHold = bT.tag === "hold"; if(bT.i < 0) return false; mem.lastDefKey = bT.k; return PC(bT.i, bT.x, bT.y); }
      }
""" + a)
a = "    var top = ranked[0], pp0 = placeFor(top.c);\n    mem.lastDefKey = top.k;"
assert s.count(a) == 1
s = s.replace(a, "    if(D.dTeach && ROLLING===0 && mem._dtHold) return false; // teacher chose to hold: do not fall back to the heuristic inside the cooldown\n" + a)
a = "      if(typeof window !== \"undefined\" && window.__mrRec) window.__mrRec(side, rowsL, pickL);"
assert s.count(a) == 1
s = s.replace(a, """      if(D.oTeach && ROLLING===0 && rowsL.length > 1){ if(S.elapsed - (mem._otP||-9) < 1.0) pickL = 0; else { mem._otP = S.elapsed; var opSc = [];
        for(var opi = 0; opi < rowsL.length; opi++) opSc.push(rollout(side, D, opi === 0 ? null : (function(cn){ return function(){ PC(cn.i, cn.x, cn.y); }; })(LC[opi-1]), D.W || LA_W, D.oTeach.h));
        pickL = opSc.indexOf(Math.max.apply(null, opSc)); } }
""" + a)
# FIX9 LIVE SPOT CHECK (gene D.dLive = {h, sp, hold, alt, m}): the sliced live defense look-ahead compares SPOTS for the chosen card (what the
#   ablation showed wins) instead of hold + a second card. sp = which of front/mid/tower to try. Same slicing and commit tick as before. Absent = no change.
a = "      if(SL > 0){\n        var nCandS = Math.min(2, ranked.length), specsD"
assert s.count(a) == 1
s = s.replace(a, """      if(SL > 0 && D.dLive){
        var DL = D.dLive, r0 = ranked[0], pL = placeFor(r0.c), laneL = P.ax < 270 ? 118 : 422, SPT = { front:[laneL, 300], mid:[270, 290], tower:[laneL, 190] }, optL = [{ i:r0.i, k:r0.k, x:pL[0], y:pL[1] }];
        if(!r0.c.spell) DL.sp.forEach(function(n){ var q = SPT[n]; if(Math.hypot(q[0] - pL[0], q[1] - pL[1]) > 45) optL.push({ i:r0.i, k:r0.k, x:q[0], y:q[1] }); });
        if(DL.hold) optL.push({ i:-1 }); if(DL.alt && ranked[1]){ var pA = placeFor(ranked[1].c); optL.push({ i:ranked[1].i, k:ranked[1].k, x:pA[0], y:pA[1] }); }
        var jobL = laJob(side, D, optL.map(function(o){ return { fn:o.i < 0 ? null : function(){ PC(o.i, o.x, o.y); }, W:W, h:DL.h + (DL.dly ? SL : 0), dl:DL.dly ? SL : 0 }; }));
        LA_PEND[side] = { S:S, at:S.tick + SL, job:jobL, per:Math.ceil(jobL.total / SL), finish:function(sc){
          var b = 0; for(var q = 1; q < sc.length; q++) if(sc[q] > (b ? sc[b] : sc[0] + DL.m)) b = q;
          var o = optL[b]; if(o.i < 0) return; mem.lastDefKey = o.k; PC(o.i, o.x, o.y); } };
        return true;
      }
""" + a)
a = "restoreState(j.base); j.i = 0; j.dead = false; try{ if(sp.fn) sp.fn(); }catch(e){ j.dead = true; } }"
assert s.count(a) == 1
s = s.replace(a, "restoreState(j.base); j.i = 0; j.dead = false; try{ if(sp.fn && !sp.dl) sp.fn(); }catch(e){ j.dead = true; } }")
a = "while(n > 0 && j.i < sp.h && !j.dead){ aiBrain(SIM_H, j.foeSide, j.foeProf); aiBrain(SIM_H, j.side, j.prof); step(SIM_H);"
assert s.count(a) == 1
s = s.replace(a, "while(n > 0 && j.i < sp.h && !j.dead){ if(sp.dl && j.i === sp.dl && sp.fn) sp.fn(); aiBrain(SIM_H, j.foeSide, j.foeProf); if(!sp.dl || j.i >= sp.dl) aiBrain(SIM_H, j.side, j.prof); step(SIM_H);")
# FIX9B PATIENCE (owner games 022/023: owner holds 6.9-7.9 elixir before a play, every bot 3.0-3.2). Trace of 1002 plays: 46% are attacks at ~3 elixir while an enemy is
#   alive but far or mid - defend() declines or holds, then the attack section spends the saved elixir. Gene D.bank = {el, adv, near, sup}: once defense has had its say, start
#   nothing below el elixir unless I lead the counted elixir by adv, an enemy is inside near (own-frame y), or (sup) a strong survivor of mine is past y 330.
a = "  if(brain>=2 && cold.danger > (brain>=3 ? 26 : 34) && ELIX() >= 5 && defend(cold)) return;\n"
assert s.count(a) == 1
s = s.replace(a, a + """  if(D.bank && ELIX() < D.bank.el && ELIX() - EST() < D.bank.adv && !(hot.lead && Y(hot.lead.y) < D.bank.near) && !(cold.lead && Y(cold.lead.y) < D.bank.near)
     && !(D.bank.sup && S.units.some(function(u){ var c = CARDS[u.key]; return u.side === side && u.hp >= 350 && c && !c.building && Y(u.y) > 330; }))) return;
""")
# FIX9C LET THEM COME (owner games: every enemy is answered the moment it is on the field, 400+ away included). Gene D.defY = {y, el}: do not start a defense while the lane's
#   nearest enemy is further than y (own frame, river 410) unless el elixir is banked; enemy siege/buildings are exempt.
a = "    if(!A.lead) return false;\n    var leadC = CARDS[A.lead.key];\n"
assert s.count(a) == 1
s = s.replace(a, a + "    if(D.defY && !A.bldg && Y(A.lead.y) > D.defY.y && ELIX() < D.defY.el) return false;\n")
# FIX11 PROPOSAL NET (ablation 12-22: the defense teacher's edge = every card x spot + hold + race at 7 s; too slow live). Gene D.PROP = {net, k, h, m}: a small net scores all
#   those options from the visible board (foe units only after 22 ticks, counted elixir), then the usual sliced look-ahead compares the usual pick with the net's best k at h ticks. Absent = no change.
a = "function laJobAdvance(j, n){"
assert s.count(a) == 1
s = s.replace(a, """function propScore(N, x){ /* x = { ax, el, es, ot, t, tm, tf, lx, ly, dg, h:[keys], u:[[key, mine, x, y, hp]], o:[[key|null, x, y, tag]] } in the own frame; relu only, so identical on every device */
  var K = N.k, nk = K.length, e = N.e, H = N.h, C = N.c, fl = x.ax >= 270, X = function(v){ return (fl ? 540 - v : v) / 540; }, sw = function(t){ return fl ? [t[1], t[0], t[2]] : t; }, i, j, q, z;
  var us = []; x.u.forEach(function(u){ var ki = K.indexOf(u[0]); if(ki >= 0 && us.length < 40) us.push([(ki + (u[1] ? 0 : nk)) * e, X(u[2]), u[3] / 820, u[4] / 2000]); });
  var lin = function(W, B, v, n){ var r = new Array(n), m = v.length; for(var a = 0; a < n; a++){ var s = B[a], o = a * m; for(var b = 0; b < m; b++) s += W[o + b] * v[b]; r[a] = s > 0 ? s : 0; } return r; };
  var pool = new Array(H).fill(0), ue = us.map(function(u){ var v = N.uew.slice(u[0], u[0] + e); v.push(u[1], u[2], u[3]); lin(N.u1w, N.u1b, v, H).forEach(function(w, a){ pool[a] += w / 8; }); return v; });
  var hand = new Array(nk).fill(0); x.h.forEach(function(k){ var ki = K.indexOf(k); if(ki >= 0) hand[ki] = 1; });
  var st = lin(N.g1w, N.g1b, [x.el / 10, x.es / 10, x.ot, x.t / 10800].concat(sw(x.tm).concat(sw(x.tf)).map(function(v){ return v / 2534; }), [X(x.lx), x.ly / 820, Math.min(x.dg, 2000) / 1000], hand, pool), C);
  return x.o.map(function(o, oi){ var kk = o[0] ? K.indexOf(o[0]) : nk, oe = N.oew.slice(kk * e, kk * e + e), ox = o[0] ? X(o[1]) : 0, oy = o[2] / 820, qv = new Array(H).fill(0);
    oe.push(ox, oy, o[3] === "ans" ? 1 : 0, o[3] === "hold" ? 1 : 0, o[3] === "race" ? 1 : 0, oi === 0 ? 1 : 0);
    ue.forEach(function(v){ lin(N.uow, N.uob, v.concat(oe, [v[e] - ox, v[e + 1] - oy]), H).forEach(function(w, a){ qv[a] += w / 8; }); });
    var r = lin(N.o1w, N.o1b, st.concat(qv, oe), C), s = N.o2b[0]; for(var a = 0; a < C; a++) s += N.o2w[a] * r[a]; return s; });
}
""" + a)
a = "      if(SL > 0 && D.dLive){\n"
assert s.count(a) == 1
s = s.replace(a, """      if(SL > 0 && D.PROP){
        var PR = D.PROP, lnP = P.ax < 270 ? 118 : 422, oP = [], tw = function(t){ return Math.round(Math.max(0, t.hp)); };
        ranked.forEach(function(r){ var p0 = placeFor(r.c); oP.push([r.k, Math.round(p0[0]), Math.round(p0[1]), "ans", r.i]); if(r.c.spell) return;
          [[lnP, 300], [270, 290], [lnP, 190]].forEach(function(q){ if(Math.hypot(q[0] - p0[0], q[1] - p0[1]) > 45) oP.push([r.k, q[0], q[1], "ans", r.i]); }); });
        oP.push([null, 0, 0, "hold", -1]); HAND.forEach(function(k, i){ var c = CARDS[k]; if(!c.spell && !c.building && ELIX() >= c.cost && (c.buildingsOnly || c.hp >= 1100)) oP.push([k, 540 - lnP, 380, "race", i]); });
        var vP = propScore(PR.net, { ax:P.ax, el:Math.round(ELIX()*10)/10, es:Math.round(EST()*10)/10, ot:S.ot?1:0, t:S.tick, h:HAND, tm:(side==="E"?S.towersE:S.towersP).map(tw), tf:(side==="E"?S.towersP:S.towersE).map(tw), lx:Math.round(P.leadX), ly:Math.round(P.leadYB), dg:Math.round(A.danger),
          u:S.units.filter(function(u){ return u.hp > 0 && (u.side === side || (u.born||0) <= S.tick - 22); }).map(function(u){ return [u.key, u.side===side?1:0, Math.round(u.x), Math.round(Y(u.y)), Math.round(u.hp)]; }), o:oP });
        var kP = [0]; vP.map(function(v, i){ return [v, i]; }).slice(1).sort(function(a, b){ return b[0] - a[0] || a[1] - b[1]; }).slice(0, PR.k).forEach(function(q){ if(PR.min == null || q[0] - vP[0] > PR.min) kP.push(q[1]); });
        var doP = function(o){ if(o[4] < 0) return; if(o[3] === "ans") mem.lastDefKey = o[0]; PC(o[4], o[1], o[2]); }, cP = kP.map(function(i){ return oP[i]; });
        if(PR.direct){ var bD = 0; vP.forEach(function(v, i){ if(v > (bD ? vP[bD] : vP[0] + PR.m / 500)) bD = i; }); cP = [oP[bD]]; }
        var jobP = laJob(side, D, cP.length < 2 ? [] : cP.map(function(o){ return { fn:o[4] < 0 ? null : function(){ PC(o[4], o[1], o[2]); }, W:W, h:PR.h + SL, dl:SL }; })); if(cP.length < 2) jobP.done = true;
        LA_PEND[side] = { S:S, at:S.tick + SL, job:jobP, per:Math.ceil(jobP.total / SL), finish:function(sc){ var b = 0; for(var q = 1; q < sc.length; q++) if(sc[q] + (PR.mix || 0) * vP[kP[q]] > (b ? sc[b] + (PR.mix || 0) * vP[kP[b]] : sc[0] + (PR.mix || 0) * vP[0] + PR.m)) b = q; doP(cP[b]); } };
        return true;
      }
""" + a)
# FIX10 PUSH-PLAN TEACHER (offline only, BRAIN-PLAN 1c). D.pTeach = {h0, h, keep, jit, m, cd, strong}: at a quiet moment roll whole PLANS of 1-2 cards
#   (tank back + support behind it, bridge pair, solo, support behind a survivor, wait) against "play as usual"; strong = the simulated foe defends with
#   this bot's own brain instead of the Hard stand-in. The plan lives in mem._plan, so it also runs inside rollouts. Absent gene and no plan = no change.
a = "  if(brain>=2 && cold.danger > (brain>=3 ? 26 : 34) && ELIX() >= 5 && defend(cold)) return;\n"
assert s.count(a) == 1
s = s.replace(a, a + """  if(D.pTeach && ROLLING===0 && !mem._plan && hot.danger < 12 && cold.danger < 12 && ELIX() >= 3 && S.elapsed - (mem._ptT||-9) >= D.pTeach.cd){
    var PT = D.pTeach, plans = [null], okT = function(k){ var c = CARDS[k]; return c && !c.spell && !c.building && !c.pump && !c.siege && !c.miner; }, hx = HAND.concat([QUEUE[0]]);
    mem._ptT = S.elapsed;
    plans.push({ n:"wait", s:[], exp:S.tick + 150 }, { n:"wait", s:[], exp:S.tick + 300 });
    var supT = hx.filter(function(k){ return okT(k) && !CARDS[k].buildingsOnly && CARDS[k].hp < 1700; }).sort(function(a, b){ return (CARDS[b].range > 40 ? 1 : 0) - (CARDS[a].range > 40 ? 1 : 0) || CARDS[b].cost - CARDS[a].cost; });
    HAND.forEach(function(k){ var c = CARDS[k]; if(!okT(k) || !(c.buildingsOnly || c.hp >= 1300) || c.cost > ELIX() + 3) return;
      var sp = supT.filter(function(q){ return q !== k; }).slice(0, 2);
      [118, 422].forEach(function(lx){
        plans.push({ n:"solo", s:[{ k:k, x:lx, y:380 }], exp:S.tick + 360 });
        sp.forEach(function(q){ plans.push({ n:"pair", s:[{ k:k, x:lx, y:380, e:Math.min(10, c.cost + CARDS[q].cost) }, { k:q, f:k }], exp:S.tick + 720 });
          if(k !== "hog" && !c.flying) plans.push({ n:"back", s:[{ k:k, x:lx, y:62 }, { k:q, f:k }], exp:S.tick + 720 }); }); }); });
    var svT = null; S.units.forEach(function(u){ var c = CARDS[u.key]; if(u.side === side && u.hp > 0 && c && !c.building && u.hp >= 350 && Y(u.y) > 230 && (!svT || u.hp > svT.hp)) svT = u; });
    if(svT) supT.slice(0, 3).forEach(function(q){ if(q !== svT.key) plans.push({ n:"conv", s:[{ k:q, f:svT.key }], exp:S.tick + 240 }); });
    var foe0 = LA_FOE_OVR; if(PT.strong) LA_FOE_OVR = D;
    var rollP = function(p, h, J){ var acc = 0; for(var z = 1; z <= J; z++) (function(zz){ acc += rollout(side, D, function(){ S.rngState = (S.rngState ^ Math.imul(zz, 2654435761) ^ Math.imul(S.tick + 1, 40503)) >>> 0; var m2 = side === "E" ? S.aiMem : S.aiMemP; m2._plan = p ? JSON.parse(JSON.stringify(p)) : null; }, D.W || LA_W, h); })(z); return acc / J; };
    var scP = plans.map(function(p){ return rollP(p, PT.h0, 1); }), idP = plans.map(function(_, i){ return i; }).slice(1).sort(function(a, b){ return scP[b] - scP[a]; }).slice(0, PT.keep), b0 = rollP(null, PT.h, PT.jit) + PT.m, bI = 0;
    idP.forEach(function(i){ var v = rollP(plans[i], PT.h, PT.jit); if(v > b0){ b0 = v; bI = i; } }); LA_FOE_OVR = foe0;
    if(typeof window !== "undefined" && window.__ptLog) window.__ptLog(side, bI ? plans[bI].n : "usual");
    if(bI) mem._plan = plans[bI];
  }
  if(mem._plan){ var pN = mem._plan, sN = pN.s[0];
    if(S.tick > pN.exp || (!sN && !pN.exp)) mem._plan = null;
    else { if(!sN) return; var iN = HAND.indexOf(sN.k), xN = sN.x, yN = sN.y;
      if(sN.f){ var uN = null; S.units.forEach(function(u){ if(u.side === side && u.hp > 0 && u.key === sN.f && (!uN || Y(u.y) > Y(uN.y))) uN = u; }); if(!uN){ mem._plan = null; return; } xN = uN.x; yN = Math.max(62, Math.min(392, Y(uN.y) - 70)); }
      if(iN >= 0 && ELIX() >= Math.max(CARDS[sN.k].cost, sN.e || 0) && PC(iN, xN, yN)){ pN.s.shift(); if(!pN.s.length) mem._plan = null; }
      return; } }
""")
a = "function foeProfFor(side){\n"
assert s.count(a) == 1
s = s.replace(a, "var LA_FOE_OVR = null; // training only: a stronger simulated foe\n" + a + "  if(LA_FOE_OVR) return LA_FOE_OVR;\n")
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
