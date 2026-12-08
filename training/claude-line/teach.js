// teach.js <nSeeds> [seed0]: record a long-horizon defense teacher (LA_DEF=480) — standing best vs the house pool and itself,
// paired seeds, both seats, uniform decks. Output: runs/teacher/rec/dec.bin.def.N (same 55-float format as ES recording).
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const N = +process.argv[2] || 60, S0 = +process.argv[3] || 9000000, D = path.join(__dirname, "runs", "teacher"); fs.mkdirSync(path.join(D, "rec"), { recursive: true });
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "decklib.json"))), sb = JSON.parse(fs.readFileSync(path.join(__dirname, "standing-best.json"))).profile;
const deckOf = (seed, slot) => { let h = 2166136261; const k = seed + "|" + slot; for(let i = 0; i < k.length; i++){ h ^= k.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0) % LIB.length; };
const jobs = []; ["adA-g3", "adB-g3", "esb3-g1", "gradFXfull", "SB2"].forEach(o => { for(let k = 0; k < N; k++){ const seed = S0 + k, dA = deckOf(seed, 0), dB = deckOf(seed, 1);
  jobs.push({ pair: "SB|" + o, seed, a: "SB", b: o, deckP: LIB[dA], deckE: LIB[dB] }, { pair: "SB|" + o, seed, a: o, b: "SB", deckP: LIB[dA], deckE: LIB[dB] }); } });
const jf = path.join(D, "jobs.json"), vf = path.join(D, "variants.json"); fs.writeFileSync(jf, JSON.stringify(jobs)); fs.writeFileSync(vf, JSON.stringify({ SB: sb, SB2: sb }));
Promise.all([0, 1, 2, 3].map(s => new Promise(r => cp.spawn("nice", ["-n", "5", "node", path.join(__dirname, "pool.js"), jf, path.join(D, "games.jsonl"), String(s), "4", vf],
  { stdio: "ignore", env: Object.assign({}, process.env, { LA_DEF: "480", REC: path.join(D, "rec", "dec.bin"), REC_HOLD: "100000" }) }).on("close", r)))).then(() => console.log("teacher done", jobs.length, "games"));
