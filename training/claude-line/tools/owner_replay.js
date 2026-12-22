// owner_replay.js <game.json> — replay an owner game on its own build; the bot's brain runs live and must reproduce every recorded bot input, otherwise the replay is off. Prints the match as a play list.
const fs = require("fs"), { load } = require("../engine.js"); const g = load(process.env.ENGINE), G = JSON.parse(fs.readFileSync(process.argv[2])).game;
const vm = require("vm"), run = s => vm.runInContext(s, g); g.__G = JSON.stringify(G);
console.log(run(`(function(){ var G = JSON.parse(__G), out = []; mode = "ai"; difficulty = G.difficulty; botLevel = G.level; myDeck = G.deckP.slice(); window.__FORCE_SEED = G.seed; try{ challengeCode = null; }catch(e){}
  startLoop = function(){}; var eff = effectiveAiDeck; effectiveAiDeck = function(){ return { deck:G.deckE.slice(), manual:true }; }; newMatch(null);
  var P = G.inputs.filter(function(i){ return i.side === "P"; }), E = G.inputs.filter(function(i){ return i.side === "E"; }), pi = 0, seen = 0, miss = 0, fail = 0, last = G.inputs[G.inputs.length-1].tick, tw = function(a){ return a.map(function(t){ return Math.round(Math.max(0, t.hp)); }).join("/"); };
  while(!S.over && S.tick < 11400){
    while(pi < P.length && P[pi].tick <= S.tick){ var p = P[pi++], n0 = S.inputLog.length; var k = S.handP[p.hand], e0 = S.elixirP, ee = S.elixirE; if(!playCard("P", p.hand, p.x, p.y) && S.inputLog.length === n0){ fail++; out.push("  FAIL P " + k + " tick " + p.tick); } else out.push([(S.elapsed).toFixed(1), "YOU", k, p.x + "," + p.y, "el " + e0.toFixed(1) + " v " + ee.toFixed(1), tw(S.towersP) + " | " + tw(S.towersE)].join("  ")); }
    var h = S.handE.slice(), e1 = S.elixirE, e2 = S.elixirP, n = S.inputLog.length; step(SIM_H);
    for(var q = n; q < S.inputLog.length; q++){ var x = S.inputLog[q]; if(x.side !== "E") continue; var r = E[seen++]; var ok = r && r.tick === x.tick && r.hand === x.hand && r.x === x.x && r.y === x.y; if(!ok) miss++; out.push([(S.elapsed).toFixed(1), "BOT", h[x.hand], x.x + "," + x.y, "el " + e1.toFixed(1) + " v " + e2.toFixed(1), ok ? "" : "MISMATCH"].join("  ")); }
    if(miss > 3) break;
  }
  return [["seed", G.seed, "build", G.build, "bot inputs matched", seen - miss, "of", E.length, "your inputs", pi, "of", P.length, "failed", fail, "winner", S.winner, "crowns", S.crownsP, S.crownsE, "t", S.elapsed.toFixed(0), S.endReason].join(" ")].concat(out).join("\\n"); })()`));
