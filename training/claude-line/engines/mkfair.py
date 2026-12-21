# mkfair.py — FAIR LOOK-AHEAD for the live engine (dev build; shipping it is the owner's call).
# Live BV39 look-ahead (laJob, and rollout() when unsliced) replays the TRUE snapshot: the foe's real hand,
# cycle queue and elixir, and foe units deployed < 22 ticks ago. This masks the rollout start state with what a
# strong human can know: foe queue = its last 4 perceived plays (>= 22 ticks old), foe hand = other seen cards
# padded with fixed fillers, foe elixir = the brain's own estimate, foe units/plays younger than 22 ticks removed.
# Foe model in duels = the same Hard stand-in used vs humans (not the opponent's real brain).
# Deterministic: pure function of state + the brain's own memory. Real timeline untouched (rollouts restore).
# usage: python3 mkfair.py in.html out.html
import sys
s = open(sys.argv[1]).read()
HELP = r'''
var LA_FAIR = true; /* fair look-ahead: rollouts start from the bot's BELIEF, never the true hidden state */
function laIsFair(side){ var p = S && S.duel && S.duel["prof" + side]; return LA_FAIR && !(p && p.UNFAIR); } /* UNFAIR: dev-only profile flag, to measure what the cheat was worth */
function laFairMask(side, o){
  if(!laIsFair(side) || !o) return o;
  var foe = side === "E" ? "P" : "E", RT = 22, tick = o.tick || 0, mem = side === "E" ? o.aiMem : o.aiMemP;
  var FILL = ["knight","musketeer","arrows","valkyrie","fireball","archers","giant","zap"];
  var seenUpTo = (o.elapsed || 0) - RT * SIM_H, plays = ((mem && mem.plays) || []).filter(function(p){ return p.t <= seenUpTo; });
  var q = []; for(var i = plays.length - 1; i >= 0 && q.length < 4; i--){ if(q.indexOf(plays[i].key) < 0) q.unshift(plays[i].key); }
  var seen = []; plays.forEach(function(p){ if(seen.indexOf(p.key) < 0) seen.push(p.key); });
  var h = seen.filter(function(k){ return q.indexOf(k) < 0; }).slice(-4);
  for(var f = 0; h.length < 4 && f < FILL.length; f++){ if(h.indexOf(FILL[f]) < 0 && q.indexOf(FILL[f]) < 0) h.push(FILL[f]); }
  for(f = 0; q.length < 4 && f < FILL.length; f++){ if(h.indexOf(FILL[f]) < 0 && q.indexOf(FILL[f]) < 0) q.push(FILL[f]); }
  o["hand" + foe] = h; o["queue" + foe] = q;
  o["elixir" + foe] = side === "E" ? (o.estP || 0) : (o.estE || 0);
  o.units = o.units.filter(function(u){ return u.side === side || (u.born || 0) <= tick - RT; });
  return o;
}
'''
a = "/* SLICED LOOK-AHEAD JOB:"
assert s.count(a) == 1; s = s.replace(a, HELP + a)
b = "foeProf: foeProfFor(side), specs:specs, k:0, i:0, roll:null, base:snapState(),"
assert s.count(b) == 1; s = s.replace(b, "foeProf: foeProfFor(side), specs:specs, k:0, i:0, roll:null, base:laFairMask(side, snapState()),")
c = "function rollout(side, prof, playFn, W, horizon){\n  var snap = snapState();\n"
assert s.count(c) == 1, s.count(c)
s = s.replace(c, c + "  if(laIsFair(side)) restoreState(laFairMask(side, snapState()));\n")
d = "  if(S.duel && S.duel.profP && S.duel.profE) return side===\"E\" ? S.duel.profP : S.duel.profE;"
assert s.count(d) == 1; s = s.replace(d, "  if(!laIsFair(side) && S.duel && S.duel.profP && S.duel.profE) return side===\"E\" ? S.duel.profP : S.duel.profE; /* fair: duels model the foe with the same stand-in a human gets */")
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
