// who.js: attribute every card play to its call site (measurement only, read-only wrapper)
const pool = require("/home/user/mini-royale-alpha/training/claude-line/pool.js"), fs = require("fs"), vm = require("vm");
const env = pool.setup("/home/user/engines/bv18-rec.html");
const sb = JSON.parse(fs.readFileSync("/home/user/mini-royale-alpha/training/claude-line/standing-best.json")).profile;
pool.addVariants(env, { SB: sb });
vm.runInContext(`window.__site = {}; (function(){ var o = playCard; playCard = function(side){ var st = new Error().stack.split("\\n"), fr = "";
  for(var i = 2; i < st.length; i++){ if(!/at PC|at PCS|playCard/.test(st[i])){ fr = (st[i].match(/script(\\d+):(\\d+)/) || []).slice(1).join(":"); break; } }
  var real = (typeof ROLLING === "undefined" || ROLLING === 0); var r = o.apply(this, arguments); if(r !== false && real){ window.__site[fr] = (window.__site[fr] || 0) + 1; } return r; }; })();`, env.g);
const LIB = JSON.parse(fs.readFileSync("/home/user/mini-royale-alpha/training/claude-line/runs/decklib.json"));
for(let k = 0; k < 6; k++) pool.duel(env, 4400 + k, k % 2 ? "SB" : "esb3-g1", k % 2 ? "esb3-g1" : "SB", LIB[(k * 7) % LIB.length], LIB[(k * 11 + 3) % LIB.length]);
const site = vm.runInContext("JSON.stringify(window.__site)", env.g); fs.writeFileSync("/tmp/claude-0/s/467028420261/scratchpad/who.json", site); console.log(site);
