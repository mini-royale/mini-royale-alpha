// rec_def.js — record defense-teacher decisions (full visible board + every option's score). One line per game: {i, w, d:[decisions]}. Resumable.
// usage: ENGINE=bv39-t3 BUILD_VER=39 node tools/rec_def.js <jobs.json> <out> <shard> <n> <variants.json>   (eMul comes from each variant)
const fs = require("fs"), { setup, duel, addVariants } = require("../pool.js"); const [jf, out, sh, n, vf] = process.argv.slice(2);
const env = setup(); addVariants(env, JSON.parse(fs.readFileSync(vf, "utf8"))); env.run("window.__dtBuf = []; window.__dtRec = function(x){ window.__dtBuf.push(x); };");
const done = new Set(); if(fs.existsSync(out)) fs.readFileSync(out, "utf8").split("\n").forEach(l => { const m = /^\{"i":(\d+)/.exec(l); if(m) done.add(+m[1]); });
JSON.parse(fs.readFileSync(jf, "utf8")).forEach((j, i) => { if(i % n != sh || done.has(i)) return; const r = duel(env, j.seed, j.a, j.b, j.deckP, j.deckE);
  fs.appendFileSync(out, JSON.stringify({ i, a: j.a, b: j.b, w: r.winner, d: JSON.parse(env.run("var __b = JSON.stringify(window.__dtBuf); window.__dtBuf = []; __b")) }) + "\n"); });
