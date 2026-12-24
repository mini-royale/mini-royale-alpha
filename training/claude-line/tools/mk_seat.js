// mk_seat.js <engine.html> <out.html> <tier> <level 0-4> <bot.json> <label> — puts a tested bot in a ladder seat (fully merged with its base, nets shared), then checks that the seat plays exactly like the tested bot. Local file only.
"use strict"; const fs = require("fs"), P = require("../pool.js"), [eng, out, t, lv, bf, label] = process.argv.slice(2), bot = JSON.parse(fs.readFileSync(bf));
const env = P.setup(eng); P.addVariants(env, { X:bot }); const p = JSON.parse(JSON.stringify(env.g.__POOL.X)); delete p.base;
let s = fs.readFileSync(eng, "utf8"); const line = s.split("\n").find(l => l.startsWith("var LADDER = ")), end = line.lastIndexOf("};") + 1, L = JSON.parse(line.slice(13, end));
["MLP", "ATKNET", "DEFNET", "MATKNET", "SPELLNET", "PROP"].forEach(k => { if(p[k] && typeof p[k] === "object"){ const j = JSON.stringify(p[k]); let i = L.nets.findIndex(n => JSON.stringify(n) === j); if(i < 0){ i = L.nets.push(p[k]) - 1; console.log("new net", k, j.length); } p[k] = "#" + i; } });
p.label = label; if(p.eMul !== 1 || !p.FAIR) throw "not fair elixir"; L.seats[t][+lv] = p;
fs.writeFileSync(out, s.replace(line, () => "var LADDER = " + JSON.stringify(L) + line.slice(end)));
const D = JSON.parse(fs.readFileSync(__dirname + "/../runs/decklib2.json")), go = w => { const e = P.setup(out); P.addVariants(e, { X:bot }); e.run(`__POOL.SEAT = ladderProf("${t}", ${lv}); __POOL.FOE = ladderProf("chlg", 3)`); let r = []; for(let i = 0; i < 12; i++){ const q = P.duel(e, 4400 + i, i % 2 ? w : "FOE", i % 2 ? "FOE" : w, D[i * 7], D[i * 5 + 3]); r.push([q.winner, q.hpP, q.hpE, q.ticks, e.run("stateHash()")].join()); } return r.join("|"); };
console.log("seat plays exactly like the tested bot (12 matches):", go("SEAT") === go("X"), "size", fs.statSync(out).size);
