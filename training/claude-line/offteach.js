// offteach.js <nSeeds> [seed0] [shards]: attack-choice teacher (W1 policy distillation) — every attack candidate + hold rolled out 420 ticks
// on the teacher-only engine bv18-teachoff.html (ship + __offTeach hook); ga2-20c1 vs house pool, paired seeds, both seats. Out: runs/offteach/rec.jsonl.<shard>
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const N = +process.argv[2] || 30, S0 = +process.argv[3] || 9500000, SH = +process.argv[4] || 2, D = path.join(__dirname, "runs", process.env.OTDIR || "offteach"); fs.mkdirSync(D, { recursive: true });
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "decklib.json"))), sb = JSON.parse(fs.readFileSync(process.env.OT_SB || path.join(__dirname, "runs", "sprt", "nola-variants.json")))[process.env.OT_SB ? "A" : "A"];
const deckOf = (seed, slot) => { let h = 2166136261; const k = seed + "|" + slot; for(let i = 0; i < k.length; i++){ h ^= k.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0) % LIB.length; };
const jobs = []; ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull", "SB2"].forEach(o => { for(let k = 0; k < N; k++){ const seed = S0 + k, dA = deckOf(seed, 0), dB = deckOf(seed, 1);
  jobs.push({ pair: "SB|" + o, seed, a: "SB", b: o, deckP: LIB[dA], deckE: LIB[dB] }, { pair: "SB|" + o, seed, a: o, b: "SB", deckP: LIB[dA], deckE: LIB[dB] }); } });
const jf = path.join(D, "jobs.json"), vf = path.join(D, "variants.json"); fs.writeFileSync(jf, JSON.stringify(jobs)); fs.writeFileSync(vf, JSON.stringify({ SB: sb, SB2: sb }));
Promise.all([...Array(SH).keys()].map(s => new Promise(r => cp.spawn("nice", ["-n", "10", "node", path.join(__dirname, "pool.js"), jf, path.join(D, "games.jsonl"), String(s), String(SH), vf],
  { stdio: "ignore", env: Object.assign({}, process.env, { ENGINE: process.env.OT_ENGINE || "/home/user/engines/bv18-teachoff.html", OFFT: path.join(D, "rec.jsonl"), OFFT_H: "420" }) }).on("close", r)))).then(() => console.log("offteach done", jobs.length, "games"));
