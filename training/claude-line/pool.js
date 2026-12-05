// House-pool bots on the seated scaffold + a paired-seed duel runner (A3 setup).
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const { load } = require("./engine.js");
const { FAIR_SRC } = require("./fair.js");
const ROOT = path.join(__dirname, "..", "..");
const POOL = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
function setup(file){
  const g = load(file || path.join(ROOT, "index.html"));
  const run = c => vm.runInContext(c, g);
  const scaffold = run(`cloneProf(CHAMP_GENS[CHAMP_KEY])`); // the seated Champion's scaffold (think/react/flags/W) — shared by both seated bots
  delete scaffold.MLP;
  g.__POOL = {};
  POOL.forEach(n => { const p = JSON.parse(JSON.stringify(scaffold)); p.label = n; p.MLP = JSON.parse(fs.readFileSync(path.join(ROOT, "training/house-pool", n + ".json"), "utf8")); g.__POOL[n] = p; });
  run(FAIR_SRC);
  if(process.env.AUDIT) run(require("./audit.js").AUDIT_SRC);
  return { g, run, scaffold };
}
function duel(env, seed, a, b, deck){ // a plays P, b plays E; same deck both sides (house convention)
  env.g.__job = { seed, a, b, deck };
  return env.run(`(function(j){ var r = runDuel(j.seed, __POOL[j.a] || j.a, __POOL[j.b] || j.b, j.deck, j.deck); var au = window.__audit || null; window.__audit = {}; return { audit:au, winner:r.winner, cP:r.crownsP, cE:r.crownsE, hpP:r.hpP, hpE:r.hpE, ticks:r.ticks, reason:r.reason, zerk:r.zerkGame }; })(__job)`);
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
  jobs.forEach((j, i) => { if(i % +n !== +shard) return;
    const r = duel(env, j.seed, j.a, j.b, decks[j.deck]);
    fs.appendFileSync(outF, JSON.stringify(Object.assign({ i }, j, r)) + "\n"); });
}
