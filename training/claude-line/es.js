// es.js — BRAIN TRAINING (owner 2026-12-08: "training the main brain a lot seems like the best thing we can do").
// Evolution strategies on the FULL value net (MLP 104-64-32-1, ~8.8k weights) of the standing best, not just its
// last layer. Per iteration: N antithetic noise directions (+e/-e), every variant plays the SAME paired seeds
// vs the house pool + standing best (common random numbers); step = rank-weighted sum of directions (Adam).
// Fitness = loop.js fit() + tiebreaker that never touches a win (owner: giving up a tower to win stays a full win):
// a loss/draw earns +0.1 x (enemy tower hp destroyed share). Every VAL iters: center vs standing best on fresh seeds.
// usage: node es.js <iters> [N=8] [K=6]   state: runs/es/
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const D = path.join(__dirname, "runs", process.env.ES_DIR || "es"); fs.mkdirSync(D, { recursive: true }); // ENGINE=<index.html> (inherited by workers) + ES_DIR=es18 + WIDEN=1: BV18 answer-aware net
const ROOT = path.join(__dirname, "..", ".."), HOUSE = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
const NETS = {}; HOUSE.forEach(n => NETS[n] = JSON.parse(fs.readFileSync(path.join(ROOT, "training/house-pool", n + ".json"))));
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "decklib.json")));
const ITERS = +process.argv[2] || 1, N = +process.argv[3] || 8, K = +process.argv[4] || 6, VAL = +process.env.VAL || 5, VALN = +process.env.VALN || 100;
const LAYERS = ["w1", "b1", "w2", "b2", "w3"], SIG = 0.05, LR = 0.02;
let rs; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
const log = m => { fs.appendFileSync(path.join(D, "es.log"), new Date().toISOString().slice(0, 16) + " " + m + "\n"); console.log(m); };
// deck draw: uniform over the library, hashed from seed+slot (even deck coverage: the brain must learn bad matchups too)
function deckOf(seed, slot){ let h = 2166136261; const k = seed + "|" + slot; for(let i = 0; i < k.length; i++){ h ^= k.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0) % LIB.length; }
function jobsFor(pairs, seed0, n){ const jobs = []; pairs.forEach(([a, b]) => { for(let k = 0; k < n; k++){ const seed = seed0 + k, dA = deckOf(seed, 0), dB = deckOf(seed, 1);
  jobs.push({ pair: a + "|" + b, seed, a, b, dA, dB, deckP: LIB[dA], deckE: LIB[dB] }, { pair: a + "|" + b, seed, a: b, b: a, dA, dB, deckP: LIB[dA], deckE: LIB[dB] }); } }); return jobs; } // decks stay with the seat: each bot plays both decks
function runBatch(tag, variants, jobs){ const jf = path.join(D, tag + "-jobs.json"), vf = path.join(D, tag + "-variants.json"), of = path.join(D, tag + ".jsonl.part");
  fs.writeFileSync(jf, JSON.stringify(jobs)); fs.writeFileSync(vf, JSON.stringify(variants)); // keep a .part from a restarted container: same iteration => same jobs, workers skip finished games
  if(fs.existsSync(of)) fs.writeFileSync(of, fs.readFileSync(of, "utf8").split("\n").filter(l => { try{ JSON.parse(l); return true; }catch(e){ return false; } }).map(l => l + "\n").join(""));
  const ps = [0, 1, 2, 3].map(s => cp.spawn("nice", ["-n", process.env.NICE || "0", "node", path.join(__dirname, "pool.js"), jf, of, String(s), "4", vf], { stdio: ["ignore", "ignore", "pipe"] }));
  return Promise.all(ps.map(p => new Promise(r => { let e = ""; p.stderr.on("data", d => e += d); p.on("close", c => r(c ? e.slice(0, 300) : "")); })))
    .then(errs => { const bad = errs.filter(Boolean); if(bad.length) throw new Error("worker failed: " + bad[0]);
      const rows = fs.readFileSync(of, "utf8").trim().split("\n").map(l => JSON.parse(l)); fs.unlinkSync(jf); fs.unlinkSync(vf); fs.unlinkSync(of); return rows; }); }
function res(r, A){ const seat = r.a === A ? "P" : "E"; return r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; }
function fit(r, A){ const s = res(r, A), seat = r.a === A ? "P" : "E";
  let f = s - (s === 0 && r.dwa && r.dwa.hit && r.dwa.side === seat ? 0.5 : 0) - 0.25 * ((r.idle && r.idle[seat]) || 0);
  if(s < 1 && r.hpP != null){ const foeHp = seat === "P" ? r.hpE : r.hpP; f += 0.1 * Math.max(0, Math.min(1, 1 - foeHp / 9076)); } // tiebreak (never on a win); 9076 = full side tower hp
  return f; }
function scoreOf(rows, A, B){ let s = 0, n = 0; rows.forEach(r => { const [x, y] = r.pair.split("|"); if(x !== A || (B && y !== B)) return; s += res(r, A); n++; }); return n ? s / n : NaN; }
const flat = M => LAYERS.flatMap(k => M[k]), unflat = (M, v) => { const o = JSON.parse(JSON.stringify(M)); let i = 0; LAYERS.forEach(k => { o[k] = o[k].map(() => v[i++]); }); return o; };
(async () => {
  const sf = path.join(D, "state.json"); let st;
  if(fs.existsSync(sf)) st = JSON.parse(fs.readFileSync(sf));
  else { const sb = JSON.parse(fs.readFileSync(path.join(__dirname, "standing-best.json"))).profile;
    if(process.env.WIDEN && !sb.MLP.nIn){ const M = sb.MLP, n = 104, w1 = []; // zero-extend to 110 inputs: identical play until trained
      for(let j = 0; j < M.h1n; j++){ for(let i = 0; i < n; i++) w1.push(M.w1[j * n + i]); for(let i = 0; i < 6; i++) w1.push(0); }
      M.w1 = w1; M.nIn = 110; M.mu = M.mu.concat([0, 0, 0, 0, 0, 0]); M.sd = M.sd.concat([1, 1, 1, 1, 1, 1]); }
    const scale = []; LAYERS.forEach(k => { const a = sb.MLP[k], rms = Math.sqrt(a.reduce((s, x) => s + x * x, 0) / a.length) || 0.1; a.forEach(() => scale.push(rms)); });
    st = { it: 0, rs: 4242, base: sb, theta: flat(sb.MLP), scale, m: null, v: null, best: { it: -1, val: null }, games: 0 }; }
  const D0 = st.theta.length; st.m = st.m || new Array(D0).fill(0); st.v = st.v || new Array(D0).fill(0);
  const variant = th => Object.assign(JSON.parse(JSON.stringify(st.base)), { MLP: unflat(st.base.MLP, th) });
  for(let t = 0; t < ITERS; t++){
    rs = st.rs; const t0 = Date.now(), tag = "es-" + st.it, eps = [], vars = { SB: st.base };
    for(let i = 0; i < N; i++){ const e = st.theta.map(() => gauss()); eps.push(e);
      vars["p" + i] = variant(st.theta.map((x, j) => x + SIG * st.scale[j] * e[j])); vars["m" + i] = variant(st.theta.map((x, j) => x - SIG * st.scale[j] * e[j])); }
    const opps = HOUSE.concat(["SB"]), pairs = []; Object.keys(vars).filter(k => k !== "SB").forEach(c => opps.forEach(o => pairs.push([c, o])));
    const rows = await runBatch(tag, vars, jobsFor(pairs, 2000000 + st.it * 1000, K)); st.games += rows.length;
    const F = {}; Object.keys(vars).forEach(c => { let s = 0, n = 0; rows.forEach(r => { if(r.pair.split("|")[0] === c){ s += fit(r, c); n++; } }); F[c] = n ? s / n : 0; });
    // centered ranks over all 2N variants, gradient = sum_i (rank(+i) - rank(-i)) e_i
    const ids = Object.keys(F).filter(k => k !== "SB").sort((a, b) => F[a] - F[b]), R = {}; ids.forEach((k, i) => R[k] = i / (ids.length - 1) - 0.5);
    const g = new Array(D0).fill(0); for(let i = 0; i < N; i++){ const w = R["p" + i] - R["m" + i]; for(let j = 0; j < D0; j++) g[j] += w * eps[i][j] / N; }
    st.it++; for(let j = 0; j < D0; j++){ st.m[j] = 0.9 * st.m[j] + 0.1 * g[j]; st.v[j] = 0.999 * st.v[j] + 0.001 * g[j] * g[j];
      const mh = st.m[j] / (1 - Math.pow(0.9, st.it)), vh = st.v[j] / (1 - Math.pow(0.999, st.it)); st.theta[j] += LR * st.scale[j] * mh / (Math.sqrt(vh) + 1e-8); }
    const mean = ids.reduce((a, k) => a + F[k], 0) / ids.length, top = ids[ids.length - 1];
    let msg = `${tag}: ${rows.length} games, ${Math.round((Date.now() - t0) / 60000)} min | mean fit ${mean.toFixed(3)} | best ${top} ${F[top].toFixed(3)} | vs SB mean ${(ids.reduce((a, k) => a + scoreOf(rows, k, "SB"), 0) / ids.length).toFixed(3)}`;
    if(st.it % VAL === 0){ // fresh seeds: center vs standing best, and both vs the live Champion brain
      const vv = { CEN: variant(st.theta), SB: st.base }, vs0 = 3000000 + st.it * 1000;
      const vr = await runBatch(tag + "-val", vv, jobsFor([["CEN", "SB"]], vs0, VALN).concat(jobsFor([["CEN", "esb3-g1"], ["SB", "esb3-g1"]], vs0 + 500, VALN / 2))); st.games += vr.length;
      const h = scoreOf(vr, "CEN", "SB"), ce = scoreOf(vr, "CEN", "esb3-g1"), se = scoreOf(vr, "SB", "esb3-g1");
      msg += ` | VAL center vs SB ${h.toFixed(3)} (n ${2 * VALN}), vs esb3-g1 center ${ce.toFixed(3)} / SB ${se.toFixed(3)}`;
      if(h > 0.5 && ce >= se && (!st.best.val || h > st.best.val)){ st.best = { it: st.it, val: h, ce }; fs.writeFileSync(path.join(D, "es-best.json"), JSON.stringify({ name: "es-it" + st.it, buildVer: process.env.ENGINE ? 18 : 16, profile: vv.CEN })); msg += " | ES BEST saved"; } }
    st.rs = rs; fs.writeFileSync(sf, JSON.stringify(st)); log(msg);
  }
})().catch(e => { log("FAILED " + e.message); process.exit(1); });
