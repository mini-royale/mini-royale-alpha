// frame_cost.js — wall time of each LIVE brain call (rollouts included in the call that runs them), per bot. Run on an idle machine.
// usage: ENGINE=.. EMUL=1 node tools/frame_cost.js <variants.json> <botA> <botB> [games=6]
const fs = require("fs"), { setup, duel, addVariants } = require("../pool.js"); const [vf, A, B, n] = process.argv.slice(2);
const env = setup(); addVariants(env, JSON.parse(fs.readFileSync(vf, "utf8"))); if(process.env.EMUL) Object.values(env.g.__POOL).forEach(p => { p.eMul = +process.env.EMUL; });
const T = {}; env.g.__clk = () => Number(process.hrtime.bigint()) / 1e6; env.g.__rec = (k, ms) => (T[k] = T[k] || []).push(ms);
env.run("(function(){ var o = aiBrain; aiBrain = function(dt, side, prof){ if(ROLLING > 0) return o.apply(this, arguments); var t = __clk(), r = o.apply(this, arguments); __rec(prof && prof.label || '?', __clk() - t); return r; }; })()");
const lib = JSON.parse(fs.readFileSync(__dirname + "/../runs/decklib.json"));
for(let i = 0; i < (+n || 6); i++) duel(env, 83000000 + i, i % 2 ? B : A, i % 2 ? A : B, lib[(i * 7) % lib.length], lib[(i * 13 + 5) % lib.length]);
Object.keys(T).forEach(k => { const v = T[k].slice(200).sort((a, b) => a - b), q = p => v[Math.floor(p * (v.length - 1))].toFixed(2); console.log(`${k}: calls ${v.length} p50 ${q(.5)} p99 ${q(.99)} p99.9 ${q(.999)} max ${q(1)} ms; over 17ms ${v.filter(x => x > 17).length}`); });
