# mkslice.py: build /home/user/engines/bv18-slice.html = ship + TIME-SLICED look-ahead (W3 step 3), per-profile D.laSlice ticks (0/absent = ship behaviour).
# A look-ahead decision at tick T snapshots the state, then its rollouts advance a FIXED number of sim steps per tick (ceil(total/laSlice)) on that
# snapshot, interleaved with the live game (snap live -> restore rollout -> step -> snap rollout -> restore live). The verdict is applied at T+laSlice.
# Fixed ticks, not wall time: identical in the browser and headless (determinism by construction). The bot makes no other play while a job runs.
import sys
src = sys.argv[1] if len(sys.argv) > 1 else '/home/user/engines/bv18-ship.html'; dst = sys.argv[2] if len(sys.argv) > 2 else '/home/user/engines/bv18-slice.html'
s = open(src).read()
def rep(a, b):
    global s; assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('function rollout(side, prof, playFn, W, horizon){', '''/* SLICED LOOK-AHEAD JOB: the same rollouts as rollout(), run a few sim steps per tick on the decision-time snapshot */
function laJob(side, prof, specs){
  var j = { side:side, prof:prof, foeSide: side==="E" ? "P" : "E", foeProf: foeProfFor(side), specs:specs, k:0, i:0, roll:null, base:snapState(), scores:[], done:false, total:0 };
  specs.forEach(function(sp){ j.total += sp.h; }); j.doneSteps = function(){ var d = 0; for(var q = 0; q < j.k; q++) d += j.specs[q].h; return d + (j.jS ? j.i : 0); }; return j;
}
function laJobAdvance(j, n){ /* pointer swap: the job owns a private state object (filled once per rollout from the decision snapshot); a slice is S = job state ... S = live, no per-tick copies */
  if(j.done || n <= 0) return;
  var live = S; ROLLING++;
  try{
    while(n > 0 && !j.done){
      var sp = j.specs[j.k];
      if(!j.jS){ j.jS = Object.assign({}, live); S = j.jS; restoreState(j.base); j.i = 0; j.dead = false; try{ if(sp.fn) sp.fn(); }catch(e){ j.dead = true; } }
      else S = j.jS;
      var sc = null;
      try{
        while(n > 0 && j.i < sp.h && !j.dead){ aiBrain(SIM_H, j.foeSide, j.foeProf); aiBrain(SIM_H, j.side, j.prof); step(SIM_H); j.i++; n--; if(!S || S.over){ j.i = sp.h; break; } }
        if(j.i >= sp.h || j.dead) sc = j.dead ? -1e18 : evalFor(j.side, sp.W);
      }catch(e){ sc = -1e18; j.i = sp.h; }
      S = live;
      if(sc !== null){ j.scores.push(sc); j.jS = null; j.k++; if(j.k >= j.specs.length) j.done = true; }
    }
  } finally { ROLLING--; S = live; }
}
function rollout(side, prof, playFn, W, horizon){''')
rep('function aiBrain(dt, side, prof){', 'var LA_PEND = { P:null, E:null };\nfunction aiBrain(dt, side, prof){')
rep('''  var tKey = side==="E" ? "aiTimer" : "aiTimerP";''', '''  var tKey = side==="E" ? "aiTimer" : "aiTimerP";
  var SL = (D.laSlice|0), pend = LA_PEND[side]; if(pend && ROLLING===0 && pend.S !== S){ LA_PEND[side] = pend = null; }
  if(SL > 0 && pend && ROLLING===0){ /* a sliced look-ahead is computing: advance it a fixed slice, apply its verdict at T+laSlice; no other play meanwhile */
    if(pend.at <= S.tick && pend.lastT !== S.tick){ pend.lastT = S.tick; laJobAdvance(pend.job, 1e9); LA_PEND[side] = null; pend.run = 1; pend.finish(pend.job.scores); }
    else if(pend.lastT !== S.tick){ pend.lastT = S.tick; var jb = pend.job, left = jb.total - jb.doneSteps(); laJobAdvance(jb, Math.ceil(left / Math.max(1, pend.at - S.tick + 1))); } /* catch-up slice: remaining work / remaining ticks (deterministic) */
    return; }''')
rep('''  function PC(idx, x, yBrain){ return playCard(side, idx, x, Y(yBrain)); }''', '''  function PC(idx, x, yBrain){ var lp = LA_PEND[side]; if(SL > 0 && ROLLING===0 && lp && lp.S === S && !lp.run) return false; return playCard(side, idx, x, Y(yBrain)); }''')
# defense: replace the 3 sequential rollouts with a job when sliced
rep('''      var baseSc = rollout(side, D, function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W, LA_HORIZON_DEF);''', '''      if(SL > 0){
        var nCandS = Math.min(2, ranked.length), specsD = [{ fn:function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF }, { fn:null, W:W, h:LA_HORIZON_DEF }];
        for(var rs=1; rs<nCandS; rs++) (function(cand){ specsD.push({ fn:function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF }); })(ranked[rs]);
        var jobD = laJob(side, D, specsD), rk = ranked.slice(0, nCandS);
        LA_PEND[side] = { S:S, at:S.tick + SL, job:jobD, per:Math.ceil(jobD.total / SL), finish:function(sc){
          var bSc = sc[0] + 120, bC = null; if(sc[1] > bSc){ bSc = sc[1]; bC = "HOLD"; }
          for(var q=1; q<rk.length; q++) if(sc[q+1] > bSc){ bSc = sc[q+1]; bC = rk[q]; }
          if(bC === "HOLD") return; var c0 = bC || rk[0], pl = placeFor(c0.c); mem.lastDefKey = c0.k; PC(c0.i, pl[0], pl[1]); } };
        return true;
      }
      var baseSc = rollout(side, D, function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W, LA_HORIZON_DEF);''')
rep('''        var pSc = rollout(side, D, function(){ PC(choice.i, choice.x, choice.y); }, W2, 252);''', '''        if(SL > 0){ var chS = choice, jobP = laJob(side, D, [{ fn:function(){ PC(chS.i, chS.x, chS.y); }, W:W2, h:252 }, { fn:null, W:W2, h:252 }]);
          LA_PEND[side] = { S:S, at:S.tick + SL, job:jobP, per:Math.ceil(jobP.total / SL), finish:function(sc){ if(sc[1] <= sc[0] + 120) PC(chS.i, chS.x, chS.y); } }; return; }
        var pSc = rollout(side, D, function(){ PC(choice.i, choice.x, choice.y); }, W2, 252);''')
open(dst, 'w').write(s); print('built', dst)
