// Claude-line mega run (A3): (mu+lambda) evolution over FAIR-lookahead profiles vs the house pool.
// node ga.js <outDir> <gens> [pop=8] [seedsPerOpp=8]   — checkpoints <outDir>/state.json + ga.log every generation.
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const [outDir, gensS, popS, spoS] = process.argv.slice(2);
const GENS = +gensS, POP = +(popS || 8), SPO = +(spoS || 8), ELITE = 2, HOUSE = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
fs.mkdirSync(outDir, { recursive: true });
const ROOT = path.join(__dirname, "..", ".."), NETS = {};
HOUSE.forEach(n => NETS[n] = JSON.parse(fs.readFileSync(path.join(ROOT, "training/house-pool", n + ".json"), "utf8")));
let rs = 12345; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
const SCAL = ["spellBar", "saveFor", "holdBias", "tieEps"], WK = ["tower", "elixir", "unit", "threat", "crown"];
const FLAGS = ["gauntlet", "prince", "zerkSwarm", "openHold", "freezeDisc", "prince2", "zerk2", "openBook", "deckAware", "tiebreak", "leakClock", "counterPush", "cycle"]; // lookahead stays ON (FAIR); timing genes are frozen
const SC = { "spellBar": 2.9188, "saveFor": 6.4296, "holdBias": 0, "tieEps": 0.005 }, W0 = { tower: 1.5637, elixir: 60.1592, unit: 68.8237, threat: 0.3802, crown: 2512.3771 };
function seedGenome(base){ return { base, s: Object.assign({}, SC), W: Object.assign({}, W0), F: {}, d3: null }; }
function mutate(p){
  const c = JSON.parse(JSON.stringify(p));
  if(rnd() < 0.1) c.base = HOUSE[Math.floor(rnd() * 4)];
  SCAL.forEach(k => { if(rnd() < 0.5) c.s[k] = k === "holdBias" ? c.s[k] + 0.05 * gauss() : k === "tieEps" ? Math.max(0, c.s[k] + 0.003 * gauss()) : c.s[k] * Math.exp(0.12 * gauss()); });
  WK.forEach(k => { if(rnd() < 0.5) c.W[k] = c.W[k] * Math.exp(0.15 * gauss()); });
  FLAGS.forEach(k => { if(rnd() < 0.08) c.F[k] = !(k in c.F ? c.F[k] : true); });
  if(rnd() < 0.5){ c.d3 = c.d3 || { w3: new Array(32).fill(0), b3: 0 }; for(let i = 0; i < 32; i++) c.d3.w3[i] += 0.04 * gauss(); c.d3.b3 += 0.02 * gauss(); }
  return c;
}
function toVariant(g){
  const v = { base: g.base, FAIR: true, W: Object.assign({}, g.W, { win: 100000 }), F: Object.assign({ lookahead: true }, g.F) };
  SCAL.forEach(k => v[k] = g.s[k]);
  if(g.d3){ const M = JSON.parse(JSON.stringify(NETS[g.base])); M.w3 = M.w3.map((w, i) => w + g.d3.w3[i]); M.b3 += g.d3.b3; v.MLP = M; }
  return v;
}
function runBatch(tag, variants, jobs){
  const jf = path.join(outDir, tag + "-jobs.json"), vf = path.join(outDir, tag + "-variants.json"), of = path.join(outDir, tag + ".jsonl");
  fs.writeFileSync(jf, JSON.stringify(jobs)); fs.writeFileSync(vf, JSON.stringify(variants)); try{ fs.unlinkSync(of); }catch(e){}
  const ps = [0, 1, 2, 3].map(s => cp.spawn("node", [path.join(__dirname, "pool.js"), jf, of, String(s), "4", vf], { stdio: ["ignore", "ignore", "pipe"] }));
  return Promise.all(ps.map(p => new Promise(r => { let e = ""; p.stderr.on("data", d => e += d); p.on("close", c => r(c ? e.slice(0, 300) : "")); })))
    .then(errs => { const bad = errs.filter(Boolean); if(bad.length) throw new Error("worker failed: " + bad[0]);
      const rows = fs.readFileSync(of, "utf8").trim().split("\n").map(l => JSON.parse(l)); fs.unlinkSync(jf); return rows; });
}
const log = m => { fs.appendFileSync(path.join(outDir, "ga.log"), m + "\n"); console.log(m); };
(async () => {
  let pop = HOUSE.map(seedGenome).concat(HOUSE.map(b => mutate(seedGenome(b)))).slice(0, POP).map((g, i) => ({ id: "g0c" + i, g, sc: 0, n: 0 }));
  let prevBest = null, games = 0, t0 = Date.now();
  for(let gen = 0; gen < GENS; gen++){
    const opps = HOUSE.slice(); if(prevBest) opps.push("prevBest");
    const variants = {}; pop.forEach(c => variants[c.id] = toVariant(c.g)); if(prevBest) variants.prevBest = toVariant(prevBest);
    const jobs = []; pop.forEach(c => opps.forEach(o => { for(let k = 0; k < SPO; k++){ const seed = 10000 + gen * 100 + k, deck = (k + gen) % 10;
      jobs.push({ pair: c.id + "|" + o, seed, deck, a: c.id, b: o }, { pair: c.id + "|" + o, seed, deck, a: o, b: c.id }); } }));
    const rows = await runBatch("gen" + gen, variants, jobs); games += rows.length;
    pop.forEach(c => { let s = 0, n = 0; rows.forEach(r => { const [A] = r.pair.split("|"); if(A !== c.id) return; const seat = r.a === A ? "P" : "E"; n++; s += r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; }); c.sc += s; c.n += n; c.last = s / n; });
    pop.sort((a, b) => b.sc / b.n - a.sc / a.n);
    log(`gen ${gen}: games ${rows.length} (total ${games}, ${Math.round((Date.now() - t0) / 60000)} min) | best ${pop[0].id} mean ${(pop[0].sc / pop[0].n).toFixed(3)} over ${pop[0].n} (this gen ${pop[0].last.toFixed(3)}) | pop mean ${(pop.reduce((a, c) => a + c.last, 0) / pop.length).toFixed(3)}`);
    prevBest = pop[0].g;
    fs.writeFileSync(path.join(outDir, "state.json"), JSON.stringify({ gen, games, pop: pop.map(c => ({ id: c.id, mean: c.sc / c.n, n: c.n, g: c.g })), best: toVariant(pop[0].g), bestId: pop[0].id }));
    const elite = pop.slice(0, ELITE); pop = elite.concat(Array.from({ length: POP - ELITE }, (_, i) => ({ id: `g${gen + 1}c${i}`, g: mutate(elite[i % ELITE].g), sc: 0, n: 0 })));
  }
  log("DONE");
})().catch(e => { log("FAILED: " + e.message); process.exit(1); });
