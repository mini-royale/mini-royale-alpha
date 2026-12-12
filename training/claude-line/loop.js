// THE LOOP (A3 ga2+): node loop.js <nGens>. State in runs/loop/state.json, ledger rows appended to LOOP.md.
// Per generation: (1) train: POP candidates mutated from the elites, each vs house pool + standing bests + exploiters,
// deck-identity draws, fitness = result - 0.5 on a loss with answer in hand, - 0.25 per idle tower loss (owner 2026-12-07);
// (2) validate gen-best AND standing best on the SAME fresh seeds (Champion, Master, pool); (3) promote on a higher
// panel score; (4) every 4 gens refresh exploiters vs the standing best; (5) update per-card deck weights; (6) checkpoint.
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const D2 = process.env.D2 === "1"; // E2 (12-12): also evolve zero-init hidden-layer bias deltas (96 params; inner nets were frozen in ga3-ga8)
const SOFF = +(process.env.SEED_OFF || 0); // seed offset for parallel Loop lines (0 = ga3 seeds unchanged)
const D = path.join(__dirname, "runs", process.env.LOOP_DIR || "loop"), TAGP = process.env.TAGP || "ga2", ESHA = process.env.ENGINE_SHA || "fecb6e8a", EBV = +(process.env.BUILD_VER || 16), VAL_EX = 24, HOUSE = ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull"];
fs.mkdirSync(D, { recursive: true });
const ROOT = path.join(__dirname, "..", ".."), NETS = {}; HOUSE.forEach(n => NETS[n] = JSON.parse(fs.readFileSync(path.join(ROOT, "training/house-pool", n + ".json"))));
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "decklib.json")));
const POP = 8, ELITE = 3, SPO = 12, VAL_ESB = 100, VAL_ADB = 50, VAL_OTH = 25, TILT = 4;
let rs; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
const SCAL = ["spellBar", "saveFor", "holdBias", "tieEps"], WK = ["tower", "elixir", "unit", "threat", "crown"];
const FLAGS = ["gauntlet", "prince", "zerkSwarm", "openHold", "freezeDisc", "prince2", "zerk2", "openBook", "deckAware", "tiebreak", "leakClock", "counterPush", "cycle"];
function mutate(p, sc){ sc = sc || 1; const c = JSON.parse(JSON.stringify(p));
  if(rnd() < 0.05) c.base = HOUSE[Math.floor(rnd() * 4)];
  SCAL.forEach(k => { if(rnd() < 0.5) c.s[k] = k === "holdBias" ? c.s[k] + 0.05 * sc * gauss() : k === "tieEps" ? Math.max(0, c.s[k] + 0.003 * sc * gauss()) : c.s[k] * Math.exp(0.10 * sc * gauss()); });
  WK.forEach(k => { if(rnd() < 0.5) c.W[k] = c.W[k] * Math.exp(0.12 * sc * gauss()); });
  FLAGS.forEach(k => { if(rnd() < 0.06) c.F[k] = !(k in c.F ? c.F[k] : true); });
  c.d3 = c.d3 || { w3: new Array(32).fill(0), b3: 0 }; if(rnd() < 0.6){ for(let i = 0; i < 32; i++) c.d3.w3[i] += 0.03 * sc * gauss(); c.d3.b3 += 0.015 * sc * gauss(); }
  if(D2){ c.d2 = c.d2 || { b1: new Array(64).fill(0), b2: new Array(32).fill(0) }; if(rnd() < 0.6){ for(let i = 0; i < 64; i++) c.d2.b1[i] += 0.03 * sc * gauss(); for(let i = 0; i < 32; i++) c.d2.b2[i] += 0.03 * sc * gauss(); } }
  return c; }
function toVariant(g){ const v = { base: g.base, FAIR: true, W: Object.assign({}, g.W, { win: 100000 }), F: Object.assign({ lookahead: true }, g.F) };
  SCAL.forEach(k => v[k] = g.s[k]);
  if(g.d3){ const M = JSON.parse(JSON.stringify(NETS[g.base])); M.w3 = M.w3.map((w, i) => w + g.d3.w3[i]); M.b3 += g.d3.b3; if(g.d2){ M.b1 = M.b1.map((x, i) => x + g.d2.b1[i]); M.b2 = M.b2.map((x, i) => x + g.d2.b2[i]); } v.MLP = M; } return v; }
// deck-identity draw: P(deck) ∝ exp(T · mean log w[card]); house bots (no measured weights yet) draw uniformly
function drawDeck(st, bot, seed){ const fam = st.family[bot] || "house", w = st.cardW[fam] || {}, T = fam === "claude" ? TILT : 0;
  let h = 2166136261; const key = seed + "|" + bot; for(let i = 0; i < key.length; i++){ h ^= key.charCodeAt(i); h = Math.imul(h, 16777619); }
  let u = ((h >>> 0) % 1000003) / 1000003;
  const sc = LIB.map(d => Math.exp(T * d.reduce((a, k) => a + Math.log(w[k] || 1), 0) / 8)), tot = sc.reduce((a, b) => a + b, 0);
  for(let i = 0; i < LIB.length; i++){ u -= sc[i] / tot; if(u <= 0) return i; } return LIB.length - 1; }
function jobsFor(st, pairs, seed0, n){ const jobs = []; pairs.forEach(([a, b]) => { for(let k = 0; k < n; k++){ const seed = seed0 + k, dA = drawDeck(st, a, seed), dB = drawDeck(st, b, seed);
  jobs.push({ pair: a + "|" + b, seed, a, b, dA, dB, deckP: LIB[dA], deckE: LIB[dB] }, { pair: a + "|" + b, seed, a: b, b: a, dA, dB, deckP: LIB[dB], deckE: LIB[dA] }); } }); return jobs; }
function runBatch(tag, variants, jobs){ const jf = path.join(D, tag + "-jobs.json"), vf = path.join(D, tag + "-variants.json"), of = path.join(D, tag + ".jsonl.part");
  const fin = of.slice(0, -5), hf = path.join(D, tag + ".sha"), js0 = JSON.stringify(jobs), vs0 = JSON.stringify(variants), hsh = require("crypto").createHash("sha256").update(js0 + "|" + vs0).digest("hex");
  if(fs.existsSync(fin) && ((fs.existsSync(hf) && fs.readFileSync(hf, "utf8") === hsh) || (!fs.existsSync(hf) && process.env.RESUME_TRUST === "1"))){ fs.writeFileSync(hf, hsh); return Promise.resolve(fs.readFileSync(fin, "utf8").trim().split("\n").map(l => JSON.parse(l))); } // finished batch from before a restart: reuse (inputs are deterministic)
  const js = js0, vs = vs0, same = fs.existsSync(jf) && fs.existsSync(vf) && fs.readFileSync(jf, "utf8") === js && fs.readFileSync(vf, "utf8") === vs; // resume: identical batch after a restart keeps its finished games
  fs.writeFileSync(jf, js); fs.writeFileSync(vf, vs); if(!same){ try{ fs.unlinkSync(of); }catch(e){} }
  const ps = [0, 1, 2, 3].map(s => cp.spawn("node", [path.join(__dirname, "pool.js"), jf, of, String(s), "4", vf], { stdio: ["ignore", "ignore", "pipe"] }));
  return Promise.all(ps.map(p => new Promise(r => { let e = ""; p.stderr.on("data", d => e += d); p.on("close", c => r(c ? e.slice(0, 300) : "")); })))
    .then(errs => { const bad = errs.filter(Boolean); if(bad.length) throw new Error("worker failed: " + bad[0]);
      const rows = fs.readFileSync(of, "utf8").trim().split("\n").map(l => JSON.parse(l)); fs.unlinkSync(jf); fs.unlinkSync(vf); fs.renameSync(of, fin); fs.writeFileSync(hf, hsh); return rows; }); }
// auto-checkpoint: commit this generation's ledger row, state and results to the local branch (never pushes)
function commitGen(tag, verdict){ try{ cp.execSync(`git add -A LOOP.md standing-best.json ${path.relative(__dirname, D)} && git commit -q -m "Loop ${tag}: ${verdict} (auto-checkpoint)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT"`, { cwd: __dirname, stdio: "ignore" }); }catch(e){ log("auto-commit skipped: " + e.message.split("\n")[0]); } }
function pfspN(st, o){ const p = (st.pfsp || {})[o]; if(p == null) return SPO; return Math.max(Math.round(SPO * 0.5), Math.min(SPO * 2, Math.round(SPO * Math.pow(1 - p, 2) / 0.25))); }
function res(r, A){ const seat = r.a === A ? "P" : "E"; return r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; }
function shape(r, seat){ // owner doctrine 12-08: small potential-based shaping, never outweighs a win: crown diff 0.2, tower-HP diff 0.1, leak 0.01/elixir; died-with-answer = gate only
  if(r.cP == null) return 0; const my = seat === "P", cd = ((my ? r.cP : r.cE) - (my ? r.cE : r.cP)) / 3, hm = my ? r.hpP : r.hpE, hf = my ? r.hpE : r.hpP;
  const hd = (hm - hf) / Math.max(1, hm + hf), lk = r.leak ? (r.leak[seat] || 0) : 0; return 0.2 * cd + 0.1 * hd - 0.01 * lk; }
function fit(r, A){ const seat = r.a === A ? "P" : "E"; return res(r, A) + shape(r, seat); }
function scoreOf(rows, A, B){ let s = 0, n = 0; rows.forEach(r => { const [x, y] = r.pair.split("|"); if(x !== A || (B && y !== B)) return; s += res(r, A); n++; }); return n ? s / n : NaN; }
const log = m => { fs.appendFileSync(path.join(D, "loop.log"), new Date().toISOString().slice(0, 16) + " " + m + "\n"); console.log(m); };
function ledger(row){ const f = path.join(__dirname, "LOOP.md"); if(!fs.existsSync(f)) fs.writeFileSync(f, "# THE LOOP — ledger (numbers only)\nEngine: index.html BUILD_VER 16, sha256 fecb6e8a… (from gen ga2-0). Validation = fresh seeds, both seats, deck-identity draws (non-mirror).\n\n| gen | best (parent) | train games | val games | vs esb3-g1 | vs adB-g3 | pool | panel | standing panel | verdict | dwa fired | inv trips |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n");
  fs.appendFileSync(f, row + "\n"); }
(async () => {
  const sf = path.join(D, "state.json"); let st;
  if(fs.existsSync(sf)) st = JSON.parse(fs.readFileSync(sf));
  else { const ga1 = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "ga1", "state.json"))), g0 = ga1.pop.find(p => p.id === ga1.bestId).g;
    st = { gen: 0, rs: 777, standing: [{ id: "g11c5", g: g0 }], exploiters: [], elites: [{ id: "g11c5", g: g0, sc: 0, n: 0 }], family: {}, cardW: { claude: {} }, noImprove: 0, totalGames: 0 }; }
  if((st.noImprove || 0) >= 6){ fs.writeFileSync(path.join(D, "..", "PAUSE_" + TAGP.toUpperCase()), "plateau " + new Date().toISOString() + "\n"); log("PLATEAU already reached (noImprove " + st.noImprove + ") - wrote runs/PAUSE_" + TAGP.toUpperCase() + "; keepalive stops relaunching"); return; }
  const N = +process.argv[2] || 1;
  for(let it = 0; it < N; it++){
    const gen = st.gen; rs = st.rs; const t0 = Date.now(), tag = TAGP + "-" + gen, best = st.standing[st.standing.length - 1];
    // (1) train
    const pop = st.elites.slice(0, ELITE).map(e => Object.assign({}, e, { sc: e.sc || 0, n: e.n || 0 }));
    for(let i = 0; pop.length < POP; i++) pop.push({ id: `${tag}c${i}`, g: mutate(pop[i % Math.min(ELITE, st.elites.length)].g), sc: 0, n: 0, parent: pop[i % Math.min(ELITE, st.elites.length)].id });
    const variants = {}, opps = HOUSE.concat(st.standing.slice(-3).map(s => "SB:" + s.id), st.exploiters.map(e => "EX:" + e.id));
    pop.forEach(c => { variants[c.id] = toVariant(c.g); st.family[c.id] = "claude"; });
    st.standing.slice(-3).forEach(s => { variants["SB:" + s.id] = toVariant(s.g); st.family["SB:" + s.id] = "claude"; });
    st.exploiters.forEach(e => { variants["EX:" + e.id] = toVariant(e.g); st.family["EX:" + e.id] = "house"; });
    const pairs = []; pop.forEach(c => opps.forEach(o => { if(o !== "SB:" + c.id) pairs.push([c.id, o]); }));
    // PFSP (owner goal v4): games per opponent ∝ (1 - our win rate)^2, clamped 0.5x..2x SPO; win rates = EMA from training rows
    const pj = []; opps.forEach(o => { const pr = pairs.filter(q => q[1] === o); if(pr.length) pj.push(...jobsFor(st, pr, 300000 + gen * 1000 + SOFF, pfspN(st, o))); });
    const rows = await runBatch(tag, variants, pj);
    st.pfsp = st.pfsp || {}; opps.forEach(o => { let s = 0, n = 0; rows.forEach(r => { const [a, b] = r.pair.split("|"); if(b === o){ s += res(r, a); n++; } }); if(n) st.pfsp[o] = st.pfsp[o] == null ? s / n : 0.5 * st.pfsp[o] + 0.5 * s / n; });
    log(`  pfsp: ${opps.map(o => o + " " + (st.pfsp[o] || 0).toFixed(2) + "x" + pfspN(st, o)).join(", ")}`);
    let dwaN = 0, dwaHit = 0, inv = 0, idleT = 0; rows.forEach(r => { if(r.dwa){ dwaN++; if(r.dwa.hit) dwaHit++; } if(r.inv && r.inv.bad) inv++; if(r.idle) idleT += (r.idle.P || 0) + (r.idle.E || 0); });
    pop.forEach(c => { let s = 0, n = 0; rows.forEach(r => { if(r.pair.split("|")[0] !== c.id) return; s += fit(r, c.id); n++; }); c.sc += s; c.n += n; c.last = s / n; });
    pop.sort((a, b) => b.sc / b.n - a.sc / a.n); const top = pop[0];
    // (5) card weights from this generation's candidate games (shrunk toward 1)
    const cs = {}; rows.forEach(r => { const A = r.pair.split("|")[0]; const d = r.a === A ? r.deckP : r.deckE, s = res(r, A); d.forEach(k => { cs[k] = cs[k] || [0, 0]; cs[k][0] += s; cs[k][1]++; }); });
    const mean = rows.reduce((a, r) => a + res(r, r.pair.split("|")[0]), 0) / rows.length, cw = st.cardW.claude;
    Object.keys(cs).forEach(k => { const [s, n] = cs[k], est = Math.exp(2 * (s / n - mean) * n / (n + 60)); cw[k] = Math.round(((cw[k] || 1) * 0.5 + est * 0.5) * 1000) / 1000; });
    // (2) validation: gen-best and standing best on the same fresh seeds
    const vv = { CAND: toVariant(top.g), STAND: toVariant(best.g) }; st.family.CAND = st.family.STAND = "claude";
    const vs0 = 900000 + gen * 1000 + SOFF, vp = [];
    ["CAND", "STAND"].forEach(x => { st.exploiters.forEach((e, ei) => { vv["EX:" + e.id] = toVariant(e.g); st.family["EX:" + e.id] = "house"; vp.push(...jobsFor(st, [[x, "EX:" + e.id]], vs0 + 800 + ei * 50, VAL_EX)); }); vp.push(...jobsFor(st, [[x, "esb3-g1"]], vs0, VAL_ESB), ...jobsFor(st, [[x, "adB-g3"]], vs0 + 200, VAL_ADB), ...jobsFor(st, [[x, "adA-g3"]], vs0 + 400, VAL_OTH), ...jobsFor(st, [[x, "gradFXfull"]], vs0 + 600, VAL_OTH)); });
    const vr = await runBatch(tag + "-val", vv, vp); vr.forEach(r => { if(r.inv && r.inv.bad) inv++; });
    const exS = x => { const rr = vr.filter(r => r.pair.split("|")[0] === x && r.pair.split("|")[1].startsWith("EX:")); return rr.length ? rr.reduce((a, r) => a + res(r, x), 0) / rr.length : NaN; };
    const dwaR = x => { let n = 0, h = 0; vr.forEach(r => { if(r.pair.split("|")[0] !== x || r.pair.split("|")[1].startsWith("EX:")) return; const seat = r.a === x ? "P" : "E"; if(res(r, x) === 0){ n++; if(r.dwa && r.dwa.hit && r.dwa.side === seat) h++; } }); return n ? h / n : 0; };
    const panel = x => scoreOf(vr.filter(r => !r.pair.split("|")[1].startsWith("EX:")), x), c = { e: scoreOf(vr, "CAND", "esb3-g1"), a: scoreOf(vr, "CAND", "adB-g3"), p: panel("CAND") }, sp = panel("STAND");
    // (3) promote
    // cumulative validation tallies per bot id: every re-validation adds evidence instead of replacing it
    st.valT = st.valT || {}; const tally = (id, x) => { const t = st.valT[id] || (st.valT[id] = [0, 0]); vr.forEach(r => { if(r.pair.split("|")[0] === x && !r.pair.split("|")[1].startsWith("EX:")){ t[0] += res(r, x); t[1]++; } }); return t[0] / t[1]; };
    const cumC = tally(top.id, "CAND"), cumS = top.id === best.id ? cumC : tally(best.id, "STAND");
    const exC = exS("CAND"), exSt = exS("STAND"), exOK = isNaN(exC) || (exC >= 0.45 && exC >= exSt - 0.05), dwC = dwaR("CAND"), dwS = dwaR("STAND"), dwOK = dwC <= dwS + 0.02;
    let verdict; if(top.id !== best.id && cumC > cumS && c.p > sp && !exOK) verdict = `blocked: folds to exploiters (${exC.toFixed(3)} vs standing ${exSt.toFixed(3)})`; else if(top.id !== best.id && cumC > cumS && c.p > sp && !dwOK) verdict = `blocked: died-with-answer worse (${dwC.toFixed(3)} vs ${dwS.toFixed(3)})`;
    let sprtNote = "";
    if(!verdict && top.id !== best.id && cumC > cumS && c.p > sp){ // survival rule (owner 12-08): (a) BEAT THE LEAGUE POOL incl. past champions: SPRT .50 vs .55 on pooled games; (b) NO CLEAR LOSS to the parent: SPRT .50 vs .45, blocked only if "worse" is accepted. alpha=beta=.05, 40-game blocks, <=600 games each
      const AB = Math.log(19), lg = (x, p1) => x * Math.log(p1 / 0.5) + (1 - x) * Math.log((1 - p1) / 0.5);
      const league = HOUSE.concat(st.standing.slice(-3).filter(z => z.id !== top.id).map(z => "SB:" + z.id)), lv = { CAND: toVariant(top.g) };
      st.standing.slice(-3).forEach(z => { lv["SB:" + z.id] = toVariant(z.g); st.family["SB:" + z.id] = "claude"; });
      let la = 0, ls = 0, ln = 0, lsv = "max";
      for(let b = 0; b < 15; b++){ const pr = league.map(o => ["CAND", o]), jj = []; for(let k = 0; k < 20; k++){ const o = pr[(b * 20 + k) % pr.length]; jj.push(...jobsFor(st, [o], 710000 + gen * 1000 + SOFF + b * 20 + k, 1)); }
        const hr = await runBatch(tag + "-lg" + b, lv, jj); st.totalGames += hr.length; hr.forEach(r => { const x = res(r, "CAND"); ls += x; ln++; la += lg(x, 0.55); });
        if(la >= AB){ lsv = "H1"; break; } if(la <= -AB){ lsv = "H0"; break; } }
      sprtNote = ` | league ${(ls / ln).toFixed(3)}/${ln} ${lsv}`;
      if(lsv !== "H1") verdict = "blocked: did not beat the league" + sprtNote;
      else { let pa = 0, ps = 0, pn = 0, psv = "max";
        for(let b = 0; b < 15; b++){ const hr = await runBatch(tag + "-par" + b, { CAND: toVariant(top.g), STAND: toVariant(best.g) }, jobsFor(st, [["CAND", "STAND"]], 760000 + gen * 1000 + SOFF + b * 20, 20)); st.totalGames += hr.length;
          hr.forEach(r => { const x = res(r, "CAND"); ps += x; pn++; pa += lg(x, 0.45); }); if(pa >= AB){ psv = "worse"; break; } if(pa <= -AB){ psv = "not worse"; break; } }
        sprtNote += ` | parent ${(ps / pn).toFixed(3)}/${pn} ${psv}`; if(psv === "worse") verdict = "blocked: clear loss to parent" + sprtNote; } }
    if(verdict) st.noImprove++; else if(top.id !== best.id && cumC > cumS && c.p > sp){ st.standing.push({ id: top.id, g: top.g, panel: c.p }); st.noImprove = 0; verdict = "NEW STANDING BEST" + sprtNote; fs.writeFileSync(path.join(__dirname, "standing-best.json"), JSON.stringify({ name: "claude-line-" + top.id, engine_sha256_prefix: ESHA, buildVer: EBV, profile: toVariant(top.g) })); }
    else { st.noImprove++; verdict = top.id === best.id ? "standing best re-selected" : "no improvement"; }
    st.totalGames += rows.length + vr.length;
    ledger(`| ${tag} | ${top.id} (${top.parent || "elite"}) | ${rows.length} | ${vr.length} | ${c.e.toFixed(3)} | ${c.a.toFixed(3)} | ${c.p.toFixed(3)} | ${c.p.toFixed(3)} (cum ${cumC.toFixed(3)}) | ${sp.toFixed(3)} (cum ${cumS.toFixed(3)}) | ${verdict} | ${dwaHit}/${dwaN} | ${inv} |`);
    log(`${tag}: ${rows.length}+${vr.length} games, ${Math.round((Date.now() - t0) / 60000)} min | top ${top.id} train ${(top.sc / top.n).toFixed(3)} | val cand ${c.p.toFixed(3)} (esb ${c.e.toFixed(3)}) vs standing ${sp.toFixed(3)} | ${verdict} | dwa ${dwaHit}/${dwaN} | idleTowerLoss ${idleT} | inv ${inv} | noImprove ${st.noImprove}`);
    // (4) exploiters every 2 gens (playbook scale-up), 4 rounds x 24 paired seeds: a short evolution vs the standing best only, from each house net
    if((gen + 1) % 2 === 0){ const sb = st.standing[st.standing.length - 1], xp = HOUSE.map(b => ({ id: `x${gen}${b}`, g: mutate({ base: b, s: { spellBar: 2.9188, saveFor: 6.4296, holdBias: 0, tieEps: 0.005 }, W: { tower: 1.5637, elixir: 60.1592, unit: 68.8237, threat: 0.3802, crown: 2512.3771 }, F: {}, d3: null }, 2) })); st.exploiters.forEach((e, ei) => xp.push({ id: `x${gen}keep${ei}`, g: mutate(e.g, 0.7) })); st.exploiters.forEach(e => xp.push({ id: e.id, g: e.g, fixed: true })); // incumbents compete unmutated: a dominating exploiter STAYS (owner 12-08)
      ["P1", "P2"].forEach((k, ki) => { const b = HOUSE[ki % HOUSE.length]; xp.push({ id: `x${gen}pat${k}`, g: mutate({ base: b, s: { spellBar: 2.9188, saveFor: 9.0, holdBias: 0.15, tieEps: 0.005 }, W: { tower: 1.5637, elixir: 60.1592, unit: 68.8237, threat: 0.3802, crown: 2512.3771 }, F: { counterPush: true, leakClock: true, cycle: true }, d3: null }, 1) }); }); // anti-instant-play: patient counter-pushers that punish cadence plays // warm-start: the current exploiters keep evolving (league exploiters accumulate, owner 12-08)
      for(let r2 = 0; r2 < 4; r2++){ const xv = { SBX: toVariant(sb.g) }; st.family.SBX = "claude"; xp.forEach(x => xv[x.id] = toVariant(x.g));
        const xr = await runBatch(tag + "-ex" + r2, xv, jobsFor(st, xp.map(x => [x.id, "SBX"]), 500000 + gen * 1000 + SOFF + r2 * 100, 24)); st.totalGames += xr.length;
        xp.forEach(x => { const r1 = scoreOf(xr, x.id), n1 = xr.filter(r => r.pair.split("|")[0] === x.id).length; x.sw = (x.sw || 0) + r1 * n1; x.sn = (x.sn || 0) + n1; x.s = x.sw / x.sn; }); xp.sort((a, b) => b.s - a.s); log(`  exploiters round ${r2}: best ${xp[0].id} ${xp[0].s.toFixed(3)} vs standing best`);
        if(r2 < 3){ const mov = xp.filter(x => !x.fixed); for(let i = 2; i < xp.length; i++) if(!xp[i].fixed) xp[i] = /pat/.test(xp[i].id) ? { id: xp[i].id + "m", g: mutate(xp[i].g, 1) } : { id: xp[i].id + "m", g: mutate(mov[i % 2].g, 1.5) }; } }
      const keep = xp.slice(0, 2); xp.forEach(x => { if(x.s >= 0.55 && !keep.includes(x)) keep.push(x); }); // dominators (pooled >=0.55 vs best, fixed or not) stay as sparring partners until the line catches up
      const pat = xp.filter(x => /pat/.test(x.id) && !keep.includes(x))[0]; if(pat && !keep.some(x => /pat/.test(x.id))) keep.push(pat); // keep one anti-instant-play exploiter in the league for diversity
      st.exploiters = keep.map(x => ({ id: x.id, g: x.g, s: x.s })); log(`  exploiters kept: ${st.exploiters.map(x => x.id + " " + x.s.toFixed(3)).join(", ")}`); }
    st.elites = pop.slice(0, ELITE).map(p => ({ id: p.id, g: p.g, sc: p.sc, n: p.n })); st.gen++; st.rs = rs;
    fs.writeFileSync(sf, JSON.stringify(st)); commitGen(tag, verdict);
    if(st.noImprove >= 6){ log("PLATEAU: no new standing best in 6 consecutive generations"); fs.writeFileSync(path.join(D, "..", "PAUSE_" + TAGP.toUpperCase()), "plateau " + new Date().toISOString() + "\n"); break; }
  }
  log("STOP after gen " + (st.gen - 1) + ", total games " + st.totalGames);
})().catch(e => { log("FAILED: " + e.stack.split("\n").slice(0, 3).join(" | ")); process.exit(1); });
