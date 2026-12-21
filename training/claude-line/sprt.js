// sprt.js A-variant vs B-variant, paired seeds, both seats, decks swap seats; SPRT p0 .50 / p1 .55, alpha=beta=.05, 40-game blocks <= MAXB
// usage: ENGINE=<html> node sprt.js <variants.json with keys A,B> <tag> [MAXB=10] [seed0=7000000]
"use strict";
const fs = require("fs"), path = require("path"), cp = require("child_process");
const [vf, tag] = process.argv.slice(2), MAXB = +process.argv[4] || 10, S0 = +process.argv[5] || 7000000;
const LIB = JSON.parse(fs.readFileSync(path.join(__dirname, "runs", "decklib.json"))), D = path.join(__dirname, "runs", "sprt"); fs.mkdirSync(D, { recursive: true });
const deckOf = (seed, slot) => { let h = 2166136261; const k = seed + "|" + slot; for(let i = 0; i < k.length; i++){ h ^= k.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0) % LIB.length; };
const L1 = Math.log(0.55 / 0.5), L0 = Math.log(0.45 / 0.5), AB = Math.log(19); let llr = 0, s = 0, n = 0, verdict = "max";
(async () => { for(let b = 0; b < MAXB; b++){ const jobs = [];
    for(let k = 0; k < 20; k++){ const seed = S0 + b * 20 + k, dA = deckOf(seed, 0), dB = deckOf(seed, 1);
      jobs.push({ pair: "A|B", seed, a: "A", b: "B", deckP: LIB[dA], deckE: LIB[dB] }, { pair: "A|B", seed, a: "B", b: "A", deckP: LIB[dA], deckE: LIB[dB] }); }
    const jf = path.join(D, `${tag}-${b}-jobs.json`), of = path.join(D, `${tag}-${b}.jsonl`); fs.writeFileSync(jf, JSON.stringify(jobs));
    await Promise.all([0, 1, 2, 3].map(sh => new Promise(r => cp.spawn("nice", ["-n", "5", "node", path.join(__dirname, "pool.js"), jf, of, String(sh), "4", vf], { stdio: "ignore" }).on("close", r))));
    fs.readFileSync(of, "utf8").trim().split("\n").forEach(l => { const r = JSON.parse(l), seat = r.a === "A" ? "P" : "E", x = r.winner === seat ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : 0.5; s += x; n++; llr += x * L1 + (1 - x) * L0; });
    console.log(`${tag} block ${b}: A ${(s / n).toFixed(3)} over ${n} games, llr ${llr.toFixed(2)}`);
    if(process.env.FIXED) continue; // FIXED=1: play all MAXB blocks (step tests, owner 12-21); judge with tools/audit_pairs.py
    if(llr >= AB){ verdict = "H1 (A stronger)"; break; } if(llr <= -AB){ verdict = "H0 (A not stronger)"; break; } }
  console.log(`${tag} SPRT verdict: ${verdict}; A ${(s / n).toFixed(3)} over ${n} games`); })();
