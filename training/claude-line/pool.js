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
    if(ROLLING <= 0 && S && S.duel){ var I = S.__idle || (S.__idle = {lastP:0, lastE:0, P:0, E:0, dead:{}});
      ["P","E"].forEach(function(sd){ S["towers" + sd].forEach(function(t, i){ var k = sd + i;
        if(t.hp <= 0 && !I.dead[k]){ I.dead[k] = 1; if((S.tick || 0) - I["last" + sd] > 600) I[sd]++; } }); }); }
    return r; }; })();`;
const ROOT = path.join(__dirname, "..", "..");
const POOL = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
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
  if(process.env.AUDIT) run(require("./audit.js").AUDIT_SRC);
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
    return { audit:au, dwa:dwa, inv:window.__inv, idle:id, winner:r.winner, cP:r.crownsP, cE:r.crownsE, hpP:r.hpP, hpE:r.hpE, ticks:r.ticks, reason:r.reason, zerk:r.zerkGame }; })(__job)`);
}
module.exports = { setup, duel, POOL };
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
  const jobs = JSON.parse(fs.readFileSync(jobsF, "utf8"));
  const decks = env.run("AI_DECKS");
  const done = new Set(); if(fs.existsSync(outF)) fs.readFileSync(outF, "utf8").split("\n").forEach(l => { try{ done.add(JSON.parse(l).i); }catch(e){} }); // resume after a container restart
  jobs.forEach((j, i) => { if(i % +n !== +shard || done.has(i)) return;
    const r = j.deckP ? duel(env, j.seed, j.a, j.b, j.deckP, j.deckE) : duel(env, j.seed, j.a, j.b, decks[j.deck]);
    fs.appendFileSync(outF, JSON.stringify(Object.assign({ i }, j, r)) + "\n"); });
}
