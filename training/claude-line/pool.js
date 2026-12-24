// House-pool bots on the seated scaffold + a paired-seed duel runner (A3 setup).
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const { load } = require("./engine.js");
const { FAIR_SRC } = require("./fair.js");
// Engine-ticket detector (invariants, read-only, checked every 30 ticks): non-finite unit/tower numbers,
// units far outside the arena, a tower GAINING hp, elixir outside [0,10]. A game that trips it is an
// engine ticket, never training strength.
const INV_SRC = `(function(){ if(window.__invInstalled) return; window.__invInstalled = true; window.__inv = {bad:0, first:""};
  var orig = step; step = function(dt){ var r = orig.apply(this, arguments);
    if(ROLLING <= 0 && S && S.duel && (S.tick % 30) === 0){ var why = "", prev = window.__invT || {};
      S.units.forEach(function(u){ if(!why && (!isFinite(u.x) || !isFinite(u.y) || !isFinite(u.hp))) why = "nonfinite " + u.key; if(!why && (u.x < -80 || u.x > AW + 80 || u.y < -80 || u.y > AH + 80)) why = "oob " + u.key; });
      ["P","E"].forEach(function(sd){ var e = S["elixir" + sd]; if(!why && !(e >= -1e-6 && e <= 10 + 1e-6)) why = "elixir " + sd + " " + e;
        S["towers" + sd].forEach(function(t, i){ var k = sd + i; if(!why && prev[k] != null && t.hp > prev[k] + 1e-6) why = "tower heal " + k; prev[k] = t.hp; }); });
      window.__invT = prev; if(why){ window.__inv.bad++; if(!window.__inv.first) window.__inv.first = "t" + S.tick + " " + why; } }
    return r; }; })();`;
// Idle tower loss (owner 2026-12-07: punish losing a tower when nothing was placed): a side's tower falls
// and that side placed NO card in the 10 s (600 ticks) before. Read-only observation; counted per side.
const IDLE_SRC = `(function(){ if(window.__idleInstalled) return; window.__idleInstalled = true;
  var oPlay = playCard; playCard = function(side){ var r = oPlay.apply(this, arguments);
    if(r !== false && ROLLING <= 0 && S && S.duel){ var I = S.__idle || (S.__idle = {lastP:0, lastE:0, P:0, E:0, dead:{}}); I["last" + side] = S.tick || 0; }
    return r; };
  var oStep = step; step = function(dt){ var r = oStep.apply(this, arguments);
    if(ROLLING <= 0 && S && S.__sv && S.__sv.tq && S.__sv.tq.length){ var V9 = S.__sv; V9.ta = V9.ta || {P:0,E:0}; V9.tp = V9.tp || {P:0,E:0};
      V9.tq = V9.tq.filter(function(q){ if(S.elapsed - q.t > 4) return false; var first = null;
        S.units.forEach(function(u){ if(!first && u && u.uid >= q.u0 && u.uid < q.u1 && u.targetRef && u.targetRef.key && u.targetRef.hp > 0) first = u.targetRef; });
        if(!first) return true; V9.ta[q.side]++; var fc = CARDS[first.key];
        if(fc && fc.hp >= 1300){ var near = S.units.some(function(v){ return v && v.hp > 0 && v.side === first.side && CARDS[v.key] && CARDS[v.key].hp < 1300 && CARDS[v.key].dmg >= 100 && Math.hypot(v.x - first.x, v.y - first.y) <= 200; }); if(near) V9.tp[q.side]++; }
        return false; }); }
    if(ROLLING <= 0 && S && S.duel){ var I = S.__idle || (S.__idle = {lastP:0, lastE:0, P:0, E:0, dead:{}});
      var Lk = S.__leak || (S.__leak = {P:0, E:0}), er = elixirRate() * dt; if(S.elixirP >= 10) Lk.P += er; if(S.elixirE >= 10) Lk.E += er;
      ["P","E"].forEach(function(sd){ S["towers" + sd].forEach(function(t, i){ var k = sd + i;
        if(t.hp <= 0 && !I.dead[k]){ I.dead[k] = 1; if((S.tick || 0) - I["last" + sd] > 600) I[sd]++; } }); }); }
    return r; };
  // sin statistics (owner doctrine v3, loss review only — not a reward): kw = woke the foe's sleeping King (free activation), pd = panic-dump episodes (2+ plays within 3 s while own tower is being hit, ending <= 1 elixir; max 1 per 5 s)
  var oDT = damageTower; damageTower = function(t, dmg, bySide, silent){ if(ROLLING <= 0 && S && S.duel && t && t.alive){ var Z = S.__sins || (S.__sins = {kw:{P:0,E:0}, pd:{P:0,E:0}, hitT:{P:-9,E:-9}});
      if(t.king && !t.active && !silent && (bySide === "P" || bySide === "E")) Z.kw[bySide]++; if(t.side === "P" || t.side === "E") Z.hitT[t.side] = S.elapsed; }
    return oDT.apply(this, arguments); };
  // sins v2 (loss review only): nt = negative trades (foe push = foe plays within 4 s; over the next 10 s the defender spends >= push cost + 2 on its own half), ex = pushes faced;
  // pa/sa = poor answers among spells that hit a tank (tank hit, every nearby damage-dealer missed); ps = passivity (foe left with <= 3 elixir after a play while we hold >= 6, and we make no play on their half within 5 s), po = such openings
  var oPC3 = playCard; playCard = function(side, hi){ var hand = side === "P" ? S.handP : S.handE, eB = side === "P" ? (S && S.elixirP) : (S && S.elixirE), key = hand && hand[hi], cost = key && CARDS[key] ? CARDS[key].cost : 0, y = arguments[3];
    var pa = 0, sa = 0; if(ROLLING <= 0 && S && S.duel && key && CARDS[key] && CARDS[key].spell && CARDS[key].radius && CARDS[key].dmg > 0){ var sx = arguments[2], sy = y, rad = CARDS[key].radius, hitT = 0, hitS = 0, nearS = 0, tanks = [];
      S.units.forEach(function(u){ if(!u || u.hp <= 0 || u.side === side || !CARDS[u.key]) return; var c = CARDS[u.key], hit = Math.hypot(u.x - sx, u.y - sy) <= rad + 8; if(c.hp >= 1300){ if(hit){ hitT++; tanks.push(u); } } });
      if(hitT){ sa = 1; S.units.forEach(function(u){ if(!u || u.hp <= 0 || u.side === side || !CARDS[u.key]) return; var c = CARDS[u.key]; if(c.hp >= 1300 || !(c.dmg >= 100)) return;
        if(tanks.some(function(t){ return Math.hypot(u.x - t.x, u.y - t.y) <= 200; })){ nearS++; if(Math.hypot(u.x - sx, u.y - sy) <= rad + 8) hitS++; } }); if(nearS > 0 && hitS === 0) pa = 1; } }
    var uid0 = (ROLLING <= 0 && S) ? S.uid : null;
    var r = oPC3.apply(this, arguments);
    if(r !== false && ROLLING <= 0 && S && S.duel){ var EB = S.__eb || (S.__eb = {P:[0,0,0,0],E:[0,0,0,0]}), q = EB[side]; q[0]++; q[1] += eB; if(eB <= 4.5) q[2]++; if(eB >= 7) q[3]++; /* elixir in hand before each play: plays, sum, at 4.5 or less, at 7 or more */ var V = S.__sv || (S.__sv = { nt:{P:0,E:0}, ex:{P:0,E:0}, ps:{P:0,E:0}, po:{P:0,E:0}, push:{P:null,E:null}, open:{P:null,E:null} }), me = side, foe = side === "P" ? "E" : "P";
      var own = side === "P" ? y >= RIVER : y < RIVER, t = S.elapsed;
      // close stale windows
      ["P","E"].forEach(function(d){ var pu = V.push[d]; if(pu && t - pu.t0 > 10){ if(pu.hit){ V.ex[d]++; if(pu.def >= pu.cost + 2) V.nt[d]++; } V.push[d] = null; } var op = V.open[d]; if(op && t - op > 5){ V.ps[d]++; V.open[d] = null; } });
      // a foe threat = foe units alive on MY half right now
      var thr = 0; for(var ui = 0; ui < S.units.length; ui++){ var u = S.units[ui]; if(u && u.side === foe && u.hp > 0 && (me === "P" ? u.y >= RIVER : u.y < RIVER)) thr++; }
      // this play as attacker: every play opens/extends the push against the foe (a push only counts as an exchange if the foe then defends under threat)
      var pf = V.push[foe]; if(!pf) V.push[foe] = { t0:t, cost:cost, def:0 }; else if(t - pf.t0 <= 4) pf.cost += cost;
      if(!own && V.open[me] != null) V.open[me] = null;
      // this play as defender: on own half, while foe units are on my half, inside the foe's push window
      if(own && thr > 0 && V.push[me] && t - V.push[me].t0 <= 10){ V.push[me].def += cost; V.push[me].hit = 1; }
      // troop answer review: under a tank+support push, remember the troops just deployed; the step hook checks their FIRST target
      if(own && thr > 0 && key && CARDS[key] && !CARDS[key].spell && uid0 != null && S.uid > uid0){ var hasT = false, hasS = false;
        S.units.forEach(function(u){ if(!u || u.hp <= 0 || u.side !== foe || !CARDS[u.key] || !(me === "P" ? u.y >= RIVER : u.y < RIVER)) return; var c = CARDS[u.key]; if(c.hp >= 1300) hasT = true; else if(c.dmg >= 100) hasS = true; });
        if(hasT && hasS){ V.tq = V.tq || []; V.tq.push({ side:me, u0:uid0, u1:S.uid, t:t }); } }
      // passivity opening for the foe: we are now low, they are rich
      var eMe = side === "P" ? S.elixirP : S.elixirE, eFoe = side === "P" ? S.elixirE : S.elixirP;
      if(sa){ V.sa = V.sa || {P:0,E:0}; V.pa = V.pa || {P:0,E:0}; V.sa[me]++; V.pa[me] += pa; } // poor answer: a spell that caught a tank but none of the damage-dealers within 200 px of it
      if(eMe <= 3 && eFoe >= 6 && V.open[foe] == null){ V.po[foe]++; V.open[foe] = t; } }
    return r; };
  var oPC2 = playCard; playCard = function(side){ var r = oPC2.apply(this, arguments);
    if(r !== false && ROLLING <= 0 && S && S.duel && S.__sins){ var Z2 = S.__sins, lp = (Z2.lp || (Z2.lp = {P:-9,E:-9})), lc = (Z2.lc || (Z2.lc = {P:-9,E:-9}));
      if(S.elapsed - Z2.hitT[side] <= 3 && S.elapsed - lp[side] <= 3 && S["elixir" + side] <= 1 && S.elapsed - lc[side] > 5){ Z2.pd[side]++; lc[side] = S.elapsed; } lp[side] = S.elapsed; }
    return r; }; })();`;
const ROOT = path.join(__dirname, "..", "..");
const POOL = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
// POLREC=<file> (12-13, copy-then-improve step 1): read-only recorder of what each bot SAW and DID, in its own brain frame
// (y mirrored so both seats look the same). Visible info only: own hand/elixir, tracked foe elixir estimate, board, towers, foe's recent plays.
// One sample per bot play (action = hand slot + spot) and one "wait" sample every 120 ticks per side with no play in the last 60 ticks. No RNG, no state writes.
const POLREC_SRC = `(function(){ if(window.__polInstalled) return; window.__polInstalled = true; window.__polBuf = [];
  function by(side, y){ return side === "E" ? y : AH - y; }
  function snap(side){ var foe = side === "P" ? "E" : "P", R = function(v){ return Math.round(v); }, T = function(t){ return [R(t.hp), t.max ? R(t.max) : 0, t.king ? (t.active ? 1 : 0) : -1]; };
    var Q = S.__polQ || {P:[], E:[]};
    return { t: Math.round(S.elapsed * 100) / 100, ot: S.ot ? 1 : 0, el: Math.round((S["elixir" + side]) * 100) / 100, fe: Math.round((side === "E" ? S.estP : (S.estE || 0)) * 100) / 100,
      hand: (S["hand" + side] || []).slice(), nx: (S["queue" + side] || [])[0] || null, cr: [S["crowns" + side], S["crowns" + foe]],
      tw: S["towers" + side].map(T), ft: S["towers" + foe].map(T),
      u: S.units.filter(function(u){ return u && u.hp > 0 && (u.side === side || (u.born || 0) <= (S.tick || 0) - 22); }).slice(0, 60).map(function(u){ return [u.side === side ? 1 : 0, u.key, R(u.x), R(by(side, u.y)), u.max ? Math.round(100 * u.hp / u.max) / 100 : 1]; }),
      fp: Q[foe].filter(function(p){ return p[1] <= S.elapsed - 22 / 60 + 1e-9; }).slice(-8) }; } /* 22-tick floor: foe units/plays younger than that are invisible, as at runtime */
  window.__polSnap = snap; var dagOff = function(sd){ var pr = S && S.duel && (sd === "P" ? S.duel.profP : S.duel.profE); return !!(pr && pr.DAG_T && !window.__dagIn); }; // DAgger: the policy side's own plays/grid are not expert data
  var oPC = playCard; playCard = function(side, hi, x, y){ var pre = (ROLLING <= 0 && S && S.duel && !dagOff(side)) ? snap(side) : null, key = pre && pre.hand[hi];
    var r = oPC.apply(this, arguments);
    if(pre && r !== false){ window.__polBuf.push({ s: side, k: S.tick || 0, o: pre, a: [hi, key, Math.round(x), Math.round(by(side, y))] });
      var Q = S.__polQ || (S.__polQ = {P:[], E:[]}); Q[side].push([key, Math.round(S.elapsed * 10) / 10]); var L = S.__polL || (S.__polL = {P:-999, E:-999}); L[side] = S.tick || 0; }
    return r; };
  var oSt = step; step = function(dt){ var r = oSt.apply(this, arguments);
    if(ROLLING <= 0 && S && S.duel && !S.winner){ var QT = +(window.__polQT || 120);
      ["P","E"].forEach(function(sd){ if(!dagOff(sd) && ((S.tick || 0) + (sd === "E" ? Math.floor(QT / 2) : 0)) % QT === 0){ var L = S.__polL || (S.__polL = {P:-999, E:-999});
        if(QT < 120 || (S.tick || 0) - L[sd] >= 60) window.__polBuf.push({ s: sd, k: S.tick || 0, o: snap(sd), a: null, g: 1 }); } }); }
    return r; }; })();`;
function setup(file){
  const g = load(file || process.env.ENGINE || path.join(ROOT, "index.html")); // ENGINE=<path> runs another build (BV18 brain work)
  const run = c => vm.runInContext(c, g);
  const scaffold = run(`cloneProf(CHAMP_GENS[CHAMP_KEY])`); // the seated Champion's scaffold (think/react/flags/W) — shared by both seated bots
  delete scaffold.MLP;
  g.__POOL = {};
  POOL.forEach(n => { const p = JSON.parse(JSON.stringify(scaffold)); p.label = n; p.MLP = JSON.parse(fs.readFileSync(path.join(ROOT, "training/house-pool", n + ".json"), "utf8")); g.__POOL[n] = p; });
  run(FAIR_SRC);
  run(INV_SRC);
  run(IDLE_SRC);
  if(process.env.SELREC) run("window.__selBuf = [];");
  if(process.env.POLREC) run((process.env.POLQT ? "window.__polQT = " + (+process.env.POLQT) + ";" : "") + POLREC_SRC);
  if(process.env.AUDIT) run(require("./audit.js").AUDIT_SRC);
  // REC=<file.bin>: decision recorder for gradient training (BV18+ engines): every net-scored free play, the chosen
  // candidate row (110 features) + side + tick; the worker labels it with the game result and appends float32 records
  if(process.env.LA_DEF) run("LA_HORIZON_DEF = " + (+process.env.LA_DEF)); // teacher-only: longer defense lookahead for recording (never shipped)
  if(process.env.OFFT) run(`window.__offBuf = []; window.__offTeachH = ${+process.env.OFFT_H || 252}; window.__offTeach = function(side, rows, sc, pick){ window.__offBuf.push({ seat: side, pick: pick, sc: sc.map(function(v){ return Math.round(v); }), rows: rows.map(function(r){ return r.map(function(v){ return Math.round(v * 1e4) / 1e4; }); }) }); };`); // OFFT=<file.jsonl>: attack-choice teacher records (teacher engine only)
  if(process.env.REC) run(`window.__recBuf = []; window.__recH = 0; window.__defBuf = []; window.__mrRecDef = function(side, c, h){ var r = [side === "P" ? 0 : 1, h, c.length]; for(var q = 0; q < 2; q++){ var x = c[q]; if(x && x.fx && x.ro != null){ r.push(x.ro); r = r.concat(x.fx); } else { r.push(0); for(var z = 0; z < 24; z++) r.push(0); } } window.__defBuf.push(r); }; window.__mrRec = function(side, rows, pick){ var w = 1; if(pick === 0){ if((++window.__recH) % ${+process.env.REC_HOLD || 200}) return; w = ${+process.env.REC_HOLD || 200}; } window.__recBuf.push([side === "P" ? 0 : 1, S.tick || 0, w].concat(rows[pick])); }; /* every play choice; holds sampled 1 in REC_HOLD (default 200, weight = REC_HOLD), deterministic counter */`);
  return { g, run, scaffold };
}
function duel(env, seed, a, b, deck, deckE){ // a plays P, b plays E; deckE defaults to deck (mirror)
  env.g.__job = { seed, a, b, deck, deckE: deckE || deck };
  return env.run(`(function(j){ window.__inv = {bad:0, first:""}; window.__invT = null;
    var r = runDuel(j.seed, __POOL[j.a] || j.a, __POOL[j.b] || j.b, j.deck, j.deckE);
    var au = window.__audit || null; window.__audit = {};
    var dwa = null; // died-with-answer: the King fell while the loser held elixir >= the cheapest card in hand
    if(/King/.test(r.reason || "") && (r.winner === "P" || r.winner === "E")){ var L = r.winner === "P" ? "E" : "P", el = S["elixir" + L], h = S["hand" + L] || [];
      var mc = Math.min.apply(null, h.map(function(k){ return CARDS[k] ? CARDS[k].cost : 99; })); dwa = { side:L, elixir:Math.round(el*10)/10, minCost:mc, hit: el >= mc }; }
    var id = S && S.__idle ? { P:S.__idle.P, E:S.__idle.E } : { P:0, E:0 };
    return { eb:(S && S.__eb ? {P:S.__eb.P.map(function(v){ return Math.round(v*10)/10; }), E:S.__eb.E.map(function(v){ return Math.round(v*10)/10; })} : null), audit:au, dwa:dwa, inv:window.__inv, idle:id, sins:(S && S.__sins ? {kw:S.__sins.kw, pd:S.__sins.pd, nt:(S.__sv||{}).nt, ex:(S.__sv||{}).ex, ps:(S.__sv||{}).ps, po:(S.__sv||{}).po, pa:(S.__sv||{}).pa, sa:(S.__sv||{}).sa, tp:(S.__sv||{}).tp, ta:(S.__sv||{}).ta} : null), leak:(S && S.__leak ? {P:Math.round(S.__leak.P*10)/10, E:Math.round(S.__leak.E*10)/10} : null), winner:r.winner, cP:r.crownsP, cE:r.crownsE, hpP:r.hpP, hpE:r.hpE, ticks:r.ticks, reason:r.reason, zerk:r.zerkGame }; })(__job)`);
}
module.exports = { setup, duel, POOL, addVariants };
// variants: {name:{base:"esb3-g1", MLP?:{...}, F?:{...}, W?:{...}, <top-level genes>...}} -> profiles on top of a pool bot
function addVariants(env, variants){
  Object.keys(variants || {}).forEach(n => { const v = variants[n], p = JSON.parse(JSON.stringify(env.g.__POOL[v.base]));
    Object.keys(v).forEach(k => { if(k === "base") return; if((k === "F" || k === "W") && v[k]) p[k] = Object.assign(p[k] || {}, v[k]); else p[k] = v[k]; });
    p.label = n; env.g.__POOL[n] = p; });
}
module.exports.addVariants = addVariants;
// worker mode: node pool.js <jobs.json> <out.jsonl> <shard> <nShards> [variants.json]
if(require.main === module){
  const [jobsF, outF, shard, n, varF] = process.argv.slice(2);
  const env = setup(); if(varF) addVariants(env, JSON.parse(fs.readFileSync(varF, "utf8")));
  if(process.env.EMUL){ const em = +process.env.EMUL; Object.keys(env.g.__POOL).forEach(n => { env.g.__POOL[n].eMul = em; }); } // EMUL=1: every bot at the normal elixir rate (owner 12-21: normal tiers 1.0, no hidden multiplier)
  const jobs = JSON.parse(fs.readFileSync(jobsF, "utf8"));
  const decks = env.run("AI_DECKS");
  const done = new Set(); if(fs.existsSync(outF)) fs.readFileSync(outF, "utf8").split("\n").forEach(l => { try{ done.add(JSON.parse(l).i); }catch(e){} }); // resume after a container restart
  jobs.forEach((j, i) => { if(i % +n !== +shard || done.has(i)) return;
    const r = j.deckP ? duel(env, j.seed, j.a, j.b, j.deckP, j.deckE) : duel(env, j.seed, j.a, j.b, decks[j.deck]);
    if(process.env.REC){ const buf = env.run("var __b = window.__recBuf; window.__recBuf = []; __b"), out = [];
      buf.forEach(x => { const seat = x[0] ? "E" : "P", lab = r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5;
        out.push(lab, x[1] / 10800, x[0], i, x[2], ...x.slice(3, 113)); }); // record = [label, tickFrac, seat, jobIndex, weight, 110 features] = 115 float32
      if(out.length) fs.appendFileSync(process.env.REC + "." + shard, Buffer.from(new Float32Array(out).buffer)); }
    if(process.env.REC){ const db = env.run("var __d = window.__defBuf || []; window.__defBuf = []; __d"), o2 = [];
      db.forEach(x => { const seat = x[0] ? "E" : "P", lab = r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; o2.push(lab, i, ...x); }); // def record = [label, job, seat, holdSc, n, ro0, 24 f0, ro1, 24 f1] = 55 float32
      if(o2.length) fs.appendFileSync(process.env.REC + ".def." + shard, Buffer.from(new Float32Array(o2).buffer)); }
    if(process.env.OFFT){ const ob = env.run("var __o = window.__offBuf || []; window.__offBuf = []; __o"); if(ob.length) fs.appendFileSync(process.env.OFFT + "." + shard, ob.map(x => JSON.stringify(Object.assign({ i, win: r.winner === x.seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5 }, x))).join("\n") + "\n"); }
    if(process.env.SELREC){ const sb = env.run("var __s = window.__selBuf || []; window.__selBuf = []; __s"); fs.appendFileSync(process.env.SELREC + "." + shard, JSON.stringify({ i, a: j.a, b: j.b, winner: r.winner, cP: r.cP, cE: r.cE, hpP: r.hpP, hpE: r.hpE, d: sb }) + "\n"); }
    if(process.env.POLREC){ const pb = env.run("var __p = window.__polBuf || []; window.__polBuf = []; __p"); if(pb.length) fs.appendFileSync(process.env.POLREC + "." + shard, pb.map(x => JSON.stringify(Object.assign({ i, w: r.winner === x.s ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5, bot: x.s === "P" ? j.a : j.b }, x))).join("\n") + "\n"); }
    fs.appendFileSync(outF, JSON.stringify(Object.assign({ i }, j, r)) + "\n"); });
}
