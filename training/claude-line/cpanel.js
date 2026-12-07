// Full pre-registered Champion-criteria panel for the current standing best (fresh seeds, deck-identity draws).
// node cpanel.js <tag> <seed0>  -> runs/<tag>-jobs.json + variants (then run.sh <tag> with AUDIT=1)
"use strict";
const fs = require("fs"), path = require("path");
const [tag, s0] = process.argv.slice(2), seed0 = +s0;
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs/decklib.json"))), st = JSON.parse(fs.readFileSync(path.join(__dirname, "runs/loop/state.json")));
const sb = JSON.parse(fs.readFileSync(path.join(__dirname, "standing-best.json"))), cw = st.cardW.claude;
function drawDeck(bot, seed){ const T = bot === "CAND" ? 4 : 0; let h = 2166136261; const key = seed + "|" + bot; for(let i = 0; i < key.length; i++){ h ^= key.charCodeAt(i); h = Math.imul(h, 16777619); }
  let u = ((h >>> 0) % 1000003) / 1000003; const sc = LIB.map(d => Math.exp(T * d.reduce((a, k) => a + Math.log(cw[k] || 1), 0) / 8)), tot = sc.reduce((a, b) => a + b, 0);
  for(let i = 0; i < LIB.length; i++){ u -= sc[i] / tot; if(u <= 0) return i; } return LIB.length - 1; }
const jobs = [];
function add(a, b, base, n){ for(let k = 0; k < n; k++){ const seed = base + k, dA = drawDeck(a, seed), dB = drawDeck(b, seed);
  jobs.push({ pair: a + "|" + b, seed, a, b, deckP: LIB[dA], deckE: LIB[dB] }, { pair: a + "|" + b, seed, a: b, b: a, deckP: LIB[dB], deckE: LIB[dA] }); } }
add("CAND", "esb3-g1", seed0, 600);
["adA-g3", "adB-g3", "gradFXfull"].forEach((o, i) => { add("CAND", o, seed0 + 1000 + i * 200, 100); add("esb3-g1", o, seed0 + 1000 + i * 200, 100); });
fs.writeFileSync(path.join(__dirname, "runs", tag + "-jobs.json"), JSON.stringify(jobs));
fs.writeFileSync(path.join(__dirname, "runs", tag + "-variants.json"), JSON.stringify({ CAND: sb.profile }));
console.log(tag, jobs.length, "jobs for", sb.name);
