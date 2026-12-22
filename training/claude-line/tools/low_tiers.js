// low_tiers.js — Easy/Medium at the player's own elixir rate (eMul 1.0), made easy by playing slower (playGap = min seconds between plays) instead of less elixir.
// Finds, per level, how a 1.0-elixir version with a longer gap scores vs the live handicapped level. usage: ENGINE=.. BUILD_VER=39 node tools/low_tiers.js <out.jsonl> <shard> <n> <pairs> [gaps csv]
const fs = require("fs"), { setup, duel } = require("../pool.js"); const [out, sh, n, pairs, gs] = process.argv.slice(2); const env = setup(), P = env.g.__POOL;
const lib = JSON.parse(env.run("JSON.stringify(AI_DECKS)")), gaps = (gs || "same,3,4,5,6.5,8").split(","); let i = 0;
for(const t of ["easy", "medium"]) for(let l = 0; l < 5; l++){ P["L" + t + l] = JSON.parse(env.run(`JSON.stringify(BOT_LEVELS.${t}[${l}]())`));
  for(const g of gaps){ const c = JSON.parse(JSON.stringify(P["L" + t + l])); c.eMul = 1; if(g !== "same") c.playGap = +g; c.label = "N"; P["N" + t + l + g] = c;
    for(let k = 0; k < +pairs; k++) for(const s of [0, 1]){ if(i++ % n != sh) continue; const N = "N" + t + l + g, L = "L" + t + l, d1 = lib[(k * 7 + l) % lib.length], d2 = lib[(k * 13 + 5) % lib.length];
      const r = duel(env, 89000000 + k, s ? L : N, s ? N : L, d1, d2); fs.appendFileSync(out + "." + sh, JSON.stringify({ t: t + (l + 1), g, k, s, w: r.winner === (s ? "E" : "P") ? 1 : (r.winner === "P" || r.winner === "E") ? 0 : .5, leak: r.leak }) + "\n"); } } }
