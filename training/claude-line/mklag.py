# mklag.py: build /home/user/engines/bv18-lag.html = ship + per-profile D.laLag (ticks). Prices TIME-SLICED look-ahead (W3 step 3): a sliced
# look-ahead is deterministic only if its verdict lands a FIXED number of ticks after the decision point, so strength cost of slicing ==
# strength cost of "decide at T on the T snapshot, act at T+laLag, no other plays meanwhile". laLag 0/absent = identical to ship.
s = open('/home/user/engines/bv18-ship.html').read()
def rep(a, b):
    global s; assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
rep('function aiBrain(dt, side, prof){', 'var LA_PEND = { P:null, E:null };\nfunction aiBrain(dt, side, prof){')
rep('''  var tKey = side==="E" ? "aiTimer" : "aiTimerP";''', '''  var tKey = side==="E" ? "aiTimer" : "aiTimerP";
  var LAG = (D.laLag|0), pend = LA_PEND[side]; if(pend && pend.S !== S){ LA_PEND[side] = pend = null; }
  if(LAG > 0 && pend && ROLLING===0){ if(S.tick >= pend.at){ LA_PEND[side] = null; if(pend.fn){ pend.run = 1; pend.fn(); } } return; } // a sliced look-ahead is still computing: no other play until its verdict lands''')
rep('''  function PC(idx, x, yBrain){ return playCard(side, idx, x, Y(yBrain)); }''', '''  function PC(idx, x, yBrain){ var lp = LA_PEND[side]; if(LAG > 0 && ROLLING===0 && lp && lp.S === S && !lp.run) return false; return playCard(side, idx, x, Y(yBrain)); }''')
rep('''      if(bestCand === "HOLD") return false; // the heuristic's''', '''      if(LAG > 0){ var lagC = bestCand, lagTop = ranked[0]; LA_PEND[side] = { S:S, at:S.tick + LAG, fn: lagC === "HOLD" ? null : function(){ var c0 = lagC || lagTop, pl = placeFor(c0.c); mem.lastDefKey = c0.k; PC(c0.i, pl[0], pl[1]); } }; return true; }
      if(bestCand === "HOLD") return false; // the heuristic's''')
rep('''        if(hSc <= pSc + 120){ PC(choice.i, choice.x, choice.y); return; }''', '''        if(LAG > 0){ var lagCh = choice, lagGo = hSc <= pSc + 120; LA_PEND[side] = { S:S, at:S.tick + LAG, fn: lagGo ? function(){ PC(lagCh.i, lagCh.x, lagCh.y); } : null }; return; }
        if(hSc <= pSc + 120){ PC(choice.i, choice.x, choice.y); return; }''')
open('/home/user/engines/bv18-lag.html', 'w').write(s); print('built')
