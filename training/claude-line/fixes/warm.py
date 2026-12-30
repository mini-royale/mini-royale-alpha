# warm.py <in.html> <out.html>: PRC41 = hidden practice before the first match. The browser compiles the match code the first time it meets it; without this that bill comes mid-fight.
# Plays short made-up fights (both sides the bot, all cards in turn, full elixir so that many units meet) on a state of their own, in pieces of about 6 ms while the page is idle.
# Runs as a look-ahead does (ROLLING > 0: no sound, no screen, no saved data), on seeded numbers of its own, never while a match is live, once per page load; an error just ends it.
# After shape.py. Page only: skipped in training runs and workers.
import sys
h=open(sys.argv[1]).read()
J=r'''
var PRC = { n:0, left:1500, ms:0, max:0, done:0, err:null };
function prcFight(q){ var r = mulberry(0x9e37 + q * 7919), all = Object.keys(CARDS).filter(function(k){ return k !== "berserker" && !CARDS[k].hidden; }), d = [[], []];
  for(var i = 0; i < 16; i++) d[i & 1].push(all[(q * 16 + i) % all.length]);
  var p = shuffledDeck(d[0], r), e = shuffledDeck(d[1], r), m = function(){ return { plays:[], seen:{}, lastSpendT:-9, lastSpendAmt:0, lastDefKey:"", lastSupportT:-9 }; };
  return { t:180, over:false, ot:false, units:[], parts:[], floats:[], elapsed:0, estP:5, estE:5, elixirP:10, elixirE:10, handP:p.hand, queueP:p.queue, handE:e.hand, queueE:e.queue, towersP:makeTowers("P"), towersE:makeTowers("E"), crownsP:0, crownsE:0, sel:-1, aiTimer:.2, aiElixirSpend:0, uid:1, winner:null, enemyDeck:d[1].slice(), shake:0, botManual:true, seed:q + 1, rngState:q + 1, tick:0, inputLog:[], endReason:"", aiMem:m(), aiMemP:m(), aiTimerP:.2 }; }
function prcRun(until){ /* until(steps so far in this piece) = true ends the piece */ var s0 = S, m0 = mode, d0 = difficulty, l0 = botLevel, st = PRC.S, n = 0; mode = "ai"; difficulty = "chlg"; botLevel = 5; ROLLING++;
  try{ var pf = profForTier("chlg"), dq = pf.PLY && pf.PLY.dt || 1;
    while(PRC.left > 0 && !until(n)){ if(!st || st.over || st.tick > (PRC.n % 2 ? 720 : 300)){ st = null; S = prcFight(PRC.n++); restoreState(snapState()); st = S; }
      S = st; if(PRC.left % 100 === 0) S.elixirP = S.elixirE = 10; var k = PRC.n % 2 ? dq : 1, H = SIM_H * k; aiBrain(H, "P", pf); aiBrain(H, "E", pf); if(k > 1) S.tick += k - 1; step(H); st = S; n++; PRC.left--; } }
  catch(e){ PRC.err = String(e && e.message); PRC.left = 0; }
  finally{ ROLLING--; S = s0; mode = m0; difficulty = d0; botLevel = l0; PRC.S = st; if(PRC.left <= 0){ PRC.S = null; PRC.done = 1; } } return n; }
(function(){ if(typeof document === "undefined" || typeof window === "undefined" || self.__PLYWORK || typeof performance === "undefined") return;
  function go(){ if(window.__HEADLESS || PRC.done) return; if(typeof S !== "undefined" && S && !S.over){ setTimeout(go, 1000); return; }
    var a = performance.now(); prcRun(function(){ return performance.now() - a > 6; }); var d = performance.now() - a; PRC.ms += d; if(d > PRC.max) PRC.max = d; if(!PRC.done) nxt(); }
  function nxt(){ if(window.requestIdleCallback) window.requestIdleCallback(go, { timeout:1500 }); else setTimeout(go, 30); }
  window.addEventListener("load", function(){ setTimeout(nxt, 800); }); })();
'''
a='function plyLook(side, prof, G, cP, b, sc, done){'
assert h.count(a)==1
h=h.replace(a,J.strip('\n')+'\n'+a)
open(sys.argv[2],'w').write(h)
