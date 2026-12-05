// FAIR lookahead (Claude-line, A3). The house scaffold's lookahead rollouts replay the TRUE
// snapshot, so the foe model plays the foe's real hand/queue and evalFor reads the foe's real
// elixir — hidden information. For a profile with FAIR:true this wrapper masks exactly those
// three fields with what a strong human can know, for the duration of the rollout only:
//   queue  = the foe's last 4 PERCEIVED plays, in order (cycle tracking; plays younger than the
//            19-tick reaction floor are not yet perceived)
//   hand   = seen foe cards not in that queue, padded with fixed generic fillers
//   elixir = the brain's own estimate EST() (S.estP / S.estE)
// The true values are restored after the rollout. Deterministic: the belief is a pure function
// of state + the brain's own memory. Engine code is not edited; this is installed in the
// training vm only. Shipping it would mean adding the same few lines to rollout() in index.html.
"use strict";
const FAIR_SRC = `
(function(){
  if(window.__fairInstalled) return; window.__fairInstalled = true; window.__fairCalls = 0;
  var orig = rollout, FILL = ["knight","musketeer","arrows","valkyrie","fireball","archers","giant","zap"];
  rollout = function(side, prof, playFn, W, horizon){
    if(!prof || !prof.FAIR) return orig.apply(this, arguments);
    window.__fairCalls++;
    var foe = side === "E" ? "P" : "E", mem = side === "E" ? S.aiMem : S.aiMemP;
    var hk = "hand" + foe, qk = "queue" + foe, ek = "elixir" + foe;
    var sH = S[hk], sQ = S[qk], sE = S[ek];
    var seenUpTo = S.elapsed - 19 * SIM_H, plays = ((mem && mem.plays) || []).filter(function(p){ return p.t <= seenUpTo; });
    var q = []; for(var i = plays.length - 1; i >= 0 && q.length < 4; i--){ if(q.indexOf(plays[i].key) < 0) q.unshift(plays[i].key); }
    var seen = []; plays.forEach(function(p){ if(seen.indexOf(p.key) < 0) seen.push(p.key); });
    var h = seen.filter(function(k){ return q.indexOf(k) < 0; }).slice(-4);
    for(var f = 0; h.length < 4 && f < FILL.length; f++){ if(h.indexOf(FILL[f]) < 0 && q.indexOf(FILL[f]) < 0) h.push(FILL[f]); }
    for(f = 0; q.length < 4 && f < FILL.length; f++){ if(h.indexOf(FILL[f]) < 0 && q.indexOf(FILL[f]) < 0) q.push(FILL[f]); }
    S[hk] = h; S[qk] = q; S[ek] = side === "E" ? S.estP : (S.estE || 0);
    try{ return orig.apply(this, arguments); }
    finally{ S[hk] = sH; S[qk] = sQ; S[ek] = sE; }
  };
})();`;
module.exports = { FAIR_SRC };
