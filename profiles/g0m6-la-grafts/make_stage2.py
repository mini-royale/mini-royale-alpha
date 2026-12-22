#!/usr/bin/env python3
# BV29 stage1 + profile-only runtime-lookahead knobs.
# Defaults are exactly the shipped constants, so a profile without la*
# fields (incl. shipped Champion) plays bit-identically:
#   laSlice (already shipped, default 15), laDefMargin=120, laDefHoldMargin
#   (=laDefMargin), laPushMargin=120, laDefCd=0.7, laPushCd=0.9,
#   laDefH=210 (LA_HORIZON_DEF), laPushH=252, laDefCand=2 (ranked answers
#   rolled: heuristic pick + hold + laDefCand-1 alternatives).
# LA_STATS is harness-only instrumentation (null in the live game).
import pathlib, hashlib, sys
# Usage: make_stage2.py [input.html] [output.html]  (defaults: index-stage1.html -> index-bv39-g0m6.html)
src = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('index-stage1.html')
out = pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path('index-bv39-g0m6.html')
s = src.read_text()
print('src', src, hashlib.sha256(s.encode()).hexdigest())

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:100])
    s = s.replace(old, new)

# stats hook
rep("var LA_PEND = { P:null, E:null };",
    "var LA_PEND = { P:null, E:null };\n"
    "var LA_STATS = null; /* BV32 harness-only: LA job/override counters, null live */\n"
    "function laStat(side, k, n){ if(LA_STATS && LA_STATS[side]) LA_STATS[side][k] = (LA_STATS[side][k] || 0) + (n == null ? 1 : n); }")

# ---- defense lookahead ----
rep("if(brain>=3 && (F.lookahead || F.lookaheadDef) && ROLLING===0 && S.elapsed - (mem._laT||-9) > 0.7){\n      mem._laT = S.elapsed;",
    "if(brain>=3 && (F.lookahead || F.lookaheadDef) && ROLLING===0 && S.elapsed - (mem._laT||-9) > (D.laDefCd == null ? 0.7 : D.laDefCd)){\n      mem._laT = S.elapsed; laStat(side, 'defJobs');")
# sliced defense
rep("""        var nCandS = Math.min(2, ranked.length), specsD = [{ fn:function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF }, { fn:null, W:W, h:LA_HORIZON_DEF }];""",
    """        var nCandS = Math.min(D.laDefCand == null ? 2 : D.laDefCand, ranked.length), hDefS = D.laDefH == null ? LA_HORIZON_DEF : D.laDefH, specsD = [{ fn:function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W:W, h:hDefS }, { fn:null, W:W, h:hDefS }];""")
rep("specsD.push({ fn:function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W:W, h:LA_HORIZON_DEF });",
    "specsD.push({ fn:function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W:W, h:hDefS });")
rep("""        var jobD = laJob(side, D, specsD), rk = ranked.slice(0, nCandS);""",
    """        var jobD = laJob(side, D, specsD), rk = ranked.slice(0, nCandS); laStat(side, 'defSteps', jobD.total);""")
rep("""          var bSc = sc[0] + 120, bC = null; if(sc[1] > bSc){ bSc = sc[1]; bC = "HOLD"; }
          for(var q=1; q<rk.length; q++) if(sc[q+1] > bSc){ bSc = sc[q+1]; bC = rk[q]; }
          if(bC === "HOLD") return;""",
    """          var mDef = D.laDefMargin == null ? 120 : D.laDefMargin, mHold = D.laDefHoldMargin == null ? mDef : D.laDefHoldMargin;
          var bSc = sc[0] + mDef, bC = null; if(sc[1] > sc[0] + mHold){ bSc = sc[1]; bC = "HOLD"; }
          for(var q=1; q<rk.length; q++) if(sc[q+1] > bSc){ bSc = sc[q+1]; bC = rk[q]; }
          if(bC === "HOLD"){ laStat(side, 'defHold'); return; } if(bC) laStat(side, 'defAlt');""")
# synchronous defense
rep("""      var baseSc = rollout(side, D, function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W, LA_HORIZON_DEF);
      var bestSc = baseSc + 120, bestCand = null;
      var holdSc = rollout(side, D, null, W, LA_HORIZON_DEF);
      if(holdSc > bestSc){ bestSc = holdSc; bestCand = "HOLD"; }
      var nCand = Math.min(2, ranked.length);""",
    """      var hDef = D.laDefH == null ? LA_HORIZON_DEF : D.laDefH, mDef2 = D.laDefMargin == null ? 120 : D.laDefMargin, mHold2 = D.laDefHoldMargin == null ? mDef2 : D.laDefHoldMargin;
      var baseSc = rollout(side, D, function(){ var pp = placeFor(ranked[0].c); PC(ranked[0].i, pp[0], pp[1]); }, W, hDef);
      var bestSc = baseSc + mDef2, bestCand = null;
      var holdSc = rollout(side, D, null, W, hDef);
      if(holdSc > baseSc + mHold2){ bestSc = holdSc; bestCand = "HOLD"; }
      var nCand = Math.min(D.laDefCand == null ? 2 : D.laDefCand, ranked.length); laStat(side, 'defSteps', (nCand + 1) * hDef);""")
rep("var sc2 = rollout(side, D, function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W, LA_HORIZON_DEF); cand._ro = sc2;",
    "var sc2 = rollout(side, D, function(){ var pp = placeFor(cand.c); PC(cand.i, pp[0], pp[1]); }, W, hDef); cand._ro = sc2;")
rep('if(bestCand === "HOLD") return false; // the heuristic\'s answer measured as a clear blunder — keep the elixir',
    'if(bestCand === "HOLD"){ laStat(side, \'defHold\'); return false; } // the heuristic\'s answer measured as a clear blunder — keep the elixir\n      if(bestCand) laStat(side, \'defAlt\');')

# ---- push lookahead ----
rep("if(brain>=3 && (F.lookahead || F.lookaheadPush) && ROLLING===0 && S.elapsed - (mem._laP||-9) > 0.9){\n        mem._laP = S.elapsed;",
    "if(brain>=3 && (F.lookahead || F.lookaheadPush) && ROLLING===0 && S.elapsed - (mem._laP||-9) > (D.laPushCd == null ? 0.9 : D.laPushCd)){\n        mem._laP = S.elapsed; laStat(side, 'pushJobs');")
rep("""        if(SL > 0){ var chS = choice, jobP = laJob(side, D, [{ fn:function(){ PC(chS.i, chS.x, chS.y); }, W:W2, h:252 }, { fn:null, W:W2, h:252 }]);
          LA_PEND[side] = { S:S, at:S.tick + SL, job:jobP, per:Math.ceil(jobP.total / SL), finish:function(sc){ if(sc[1] <= sc[0] + 120) PC(chS.i, chS.x, chS.y); } }; return; }
        var pSc = rollout(side, D, function(){ PC(choice.i, choice.x, choice.y); }, W2, 252);
        var hSc = rollout(side, D, null, W2, 252);
        if(hSc <= pSc + 120){ PC(choice.i, choice.x, choice.y); return; }""",
    """        var hPush = D.laPushH == null ? 252 : D.laPushH, mPush = D.laPushMargin == null ? 120 : D.laPushMargin; laStat(side, 'pushSteps', 2 * hPush);
        if(SL > 0){ var chS = choice, jobP = laJob(side, D, [{ fn:function(){ PC(chS.i, chS.x, chS.y); }, W:W2, h:hPush }, { fn:null, W:W2, h:hPush }]);
          LA_PEND[side] = { S:S, at:S.tick + SL, job:jobP, per:Math.ceil(jobP.total / SL), finish:function(sc){ if(sc[1] <= sc[0] + mPush) PC(chS.i, chS.x, chS.y); else laStat(side, 'pushVeto'); } }; return; }
        var pSc = rollout(side, D, function(){ PC(choice.i, choice.x, choice.y); }, W2, hPush);
        var hSc = rollout(side, D, null, W2, hPush);
        if(hSc <= pSc + mPush){ PC(choice.i, choice.x, choice.y); return; } laStat(side, 'pushVeto');""")

out.write_text(s)
print('wrote', out, len(s), hashlib.sha256(s.encode()).hexdigest())
