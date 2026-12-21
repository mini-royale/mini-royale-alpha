// Evolution loop on BV39 (owner pick 12-21): (mu+lambda) over the CHL variant (Champion brain ga2-20c1), warm start, EMUL=1, fair look-ahead.
// Each gen: POP candidates; c0 of gen 0 = CHL unchanged (control). Fitness: vs CHL 12 seeds + ga7/ga9/adA 4 seeds each, both seats, decks hashed.
// Elites carry cumulative score (fights winner's curse). End: evo/final.sh runs SPRT of the best vs CHL on fresh seeds.
// node evo/ga39.js <outDir> <gens> [pop=8]
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const [outDir, gensS, popS] = process.argv.slice(2), GENS = +gensS, POP = +(popS || 8), ELITE = 3, D = __dirname + "/..";
fs.mkdirSync(outDir, { recursive: true });
const V = JSON.parse(fs.readFileSync(D + "/runs/polrec/variants.json")), LIB = JSON.parse(fs.readFileSync(D + "/runs/decklib.json"));
const OPP = { CHL: V.CHL, BEST: V.BEST, ga9: JSON.parse(fs.readFileSync(D + "/runs/bv39/pan-ga9-variants.json")).A, adA: JSON.parse(fs.readFileSync(D + "/runs/bv39/pan-adA-variants.json")).A };
const NS = process.env.EXPLOIT ? { CHL: 24 } : { CHL: 12, BEST: 4, ga9: 4, adA: 4 }; // EXPLOIT=1: exploiter run, fitness = beat CHL only
let rs = process.env.EXPLOIT ? 77001 : 39012; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
const deckOf = (seed, slot) => { let h = 2166136261; const k = seed + "|" + slot; for(let i = 0; i < k.length; i++){ h ^= k.charCodeAt(i); h = Math.imul(h, 16777619); } return LIB[(h >>> 0) % LIB.length]; };
const SCAL = ["spellBar", "saveFor", "holdBias", "tieEps"], WK = ["tower", "elixir", "unit", "threat", "crown"];
const FLAGS = ["gauntlet", "prince", "zerkSwarm", "openHold", "freezeDisc", "prince2", "zerk2", "openBook", "deckAware", "tiebreak", "leakClock", "counterPush", "cycle"];
function mutate(p){
  const c = JSON.parse(JSON.stringify(p));
  SCAL.forEach(k => { if(rnd() < 0.4) c[k] = k === "holdBias" ? c[k] + 0.05 * gauss() : k === "tieEps" ? Math.max(0, c[k] + 0.002 * gauss()) : c[k] * Math.exp(0.1 * gauss()); });
  WK.forEach(k => { if(rnd() < 0.4) c.W[k] = c.W[k] * Math.exp(0.12 * gauss()); });
  FLAGS.forEach(k => { if(rnd() < 0.05) c.F[k] = !(k in c.F ? c.F[k] : true); });
  if(rnd() < 0.5 && c.MLP && c.MLP.w3){ c.MLP.w3 = c.MLP.w3.map(w => w + 0.03 * gauss()); c.MLP.b3 += 0.015 * gauss(); }
  return c;
}
function runBatch(tag, variants, jobs){
  const jf = path.join(outDir, tag + "-jobs.json"), vf = path.join(outDir, "variants.json"), of = path.join(outDir, tag + ".jsonl");
  fs.writeFileSync(jf, JSON.stringify(jobs)); fs.writeFileSync(vf, JSON.stringify(variants)); try{ fs.unlinkSync(of); }catch(e){}
  const ps = [0, 1, 2, 3].map(s => cp.spawn("nice", ["-n", "5", "node", D + "/pool.js", jf, of, String(s), "4", vf], { stdio: ["ignore", "ignore", "pipe"] }));
  return Promise.all(ps.map(p => new Promise(r => { let e = ""; p.stderr.on("data", d => e += d); p.on("close", c => r(c ? e.slice(0, 300) : "")); })))
    .then(errs => { const bad = errs.filter(Boolean); if(bad.length) throw new Error("worker failed: " + bad[0]);
      const rows = fs.readFileSync(of, "utf8").trim().split("\n").map(l => JSON.parse(l)); fs.unlinkSync(jf); fs.unlinkSync(of); return rows; });
}
const log = m => { fs.appendFileSync(path.join(outDir, "ga.log"), m + "\n"); };
(async () => {
  const sf = path.join(outDir, "state.json"); let st = fs.existsSync(sf) ? JSON.parse(fs.readFileSync(sf)) : null;
  let pop = st ? st.pop : [{ id: "CHL0", v: V.CHL, sc: 0, n: 0, sChl: 0, nChl: 0 }].concat(Array.from({ length: POP - 1 }, (_, i) => ({ id: "g0c" + (i + 1), v: mutate(V.CHL), sc: 0, n: 0, sChl: 0, nChl: 0 })));
  let games = st ? st.games : 0; const g0 = st ? st.gen + 1 : 0; if(st) rs = st.rs;
  for(let gen = g0; gen < GENS; gen++){
    const variants = Object.assign({}, OPP); pop.forEach(c => variants[c.id] = c.v);
    const jobs = []; pop.forEach(c => Object.keys(NS).forEach(o => { for(let k = 0; k < NS[o]; k++){ const seed = 70000000 + gen * 1000 + k + (o === "CHL" ? 0 : o === "BEST" ? 100 : o === "ga9" ? 200 : 300), dP = deckOf(seed, 0), dE = deckOf(seed, 1);
      jobs.push({ pair: c.id + "|" + o, seed, a: c.id, b: o, deckP: dP, deckE: dE }, { pair: c.id + "|" + o, seed, a: o, b: c.id, deckP: dP, deckE: dE }); } }));
    const rows = await runBatch("gen" + gen, variants, jobs); games += rows.length;
    pop.forEach(c => { let s = 0, n = 0, sc2 = 0, n2 = 0; rows.forEach(r => { const [A, O] = r.pair.split("|"); if(A !== c.id) return; const seat = r.a === A ? "P" : "E", x = r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; n++; s += x; if(O === "CHL"){ n2++; sc2 += x; } });
      c.sc += s; c.n += n; c.sChl += sc2; c.nChl += n2; c.last = s / n; });
    pop.sort((a, b) => b.sc / b.n - a.sc / a.n);
    const ctl = pop.find(c => c.id === "CHL0");
    log(`gen ${gen}: games ${rows.length} (total ${games}) | best ${pop[0].id} ${(pop[0].sc / pop[0].n).toFixed(3)}/${pop[0].n} vsCHL ${(pop[0].sChl / pop[0].nChl).toFixed(3)}/${pop[0].nChl} | control ${ctl ? (ctl.sc / ctl.n).toFixed(3) + "/" + ctl.n : "dropped"} | pop mean ${(pop.reduce((a, c) => a + c.last, 0) / pop.length).toFixed(3)}`);
    const elite = pop.slice(0, ELITE); pop = elite.concat(Array.from({ length: POP - ELITE }, (_, i) => ({ id: `g${gen + 1}c${i}`, v: mutate(elite[i % ELITE].v), sc: 0, n: 0, sChl: 0, nChl: 0 })));
    fs.writeFileSync(sf, JSON.stringify({ gen, games, rs, pop, best: elite[0].v, bestId: elite[0].id }));
  }
  log("DONE");
})().catch(e => { log("FAILED: " + e.message); process.exit(1); });
