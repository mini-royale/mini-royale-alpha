# mksel.py — LEARNED LOOK-AHEAD SELECTOR (league self-play, new part at zero weight) on top of the fair engine.
# The seated brain's look-ahead scores its options (defense: heuristic pick / hold / alternative; push: push / hold) and a
# fixed rule picks (the heuristic pick needs +120 to be overruled). With profile D.SEL = {T, w:[defense weights, push weights]}
# a linear correction (zero-initialised -> plays exactly like the rule at T=0) is added to each option's score:
#   adj_i = score_i + (i==0 ? 120 : 0) + 100 * w_kind . phi_i,   choice = argmax (T=0) or softmax(adj/T) sampled with sRand.
# phi_i = option-type one-hot (pick/hold/alt) x [1, 24 visible state features, option card cost/10]. Visible info only.
# Profiles without SEL are untouched (determinism gate). Training decisions go to window.__selBuf (harness collects).
# usage: python3 sel/mksel.py in.html out.html
import sys
s = open(sys.argv[1]).read()
H = r'''
var SEL_NF = 26;
function selG(side){ var foe = side === "P" ? "E" : "P", el = side === "E" ? S.elixirE : S.elixirP, fe = side === "E" ? S.estP : (S.estE || 0);
  var g = [el / 10, fe / 10, Math.min(S.elapsed, 300) / 180, S.ot ? 1 : 0, (side === "E" ? S.crownsE : S.crownsP) / 3, (side === "E" ? S.crownsP : S.crownsE) / 3];
  S["towers" + side].concat(S["towers" + foe]).forEach(function(t){ g.push(t.max ? Math.max(0, t.hp) / t.max : 0, t.king ? (t.active ? 1 : 0) : 0, t.king ? 0 : 1); }); return g; }
function laSel(side, D, kind, sc, costs){ /* returns chosen option index, or -1 for "no learned selector" */
  var Q = D.SEL; if(!Q || ROLLING !== 0) return -1;
  var g = selG(side), w = Q.w[kind], n = sc.length, adj = [], PH = [];
  for(var i = 0; i < n; i++){ var ty = i === 0 ? 0 : (i === 1 ? 1 : 2), ph = new Array(3 * SEL_NF).fill(0), b = ty * SEL_NF;
    ph[b] = 1; for(var k = 0; k < 24; k++) ph[b + 1 + k] = g[k]; ph[b + 25] = (costs[i] || 0) / 10; PH.push(ph);
    var c = 0; for(var k2 = 0; k2 < ph.length; k2++) c += w[k2] * ph[k2];
    adj.push(sc[i] < -1e17 ? -1e18 : sc[i] + (i === 0 ? 120 : 0) + 100 * c); }
  var ch = 0, pr = null;
  if(!(Q.T > 0)){ for(var j = 1; j < n; j++) if(adj[j] > adj[ch]) ch = j; }
  else { var mx = Math.max.apply(null, adj), z = 0; pr = adj.map(function(a){ var e = a < -1e17 ? 0 : Math.exp((a - mx) / Q.T); z += e; return e; });
    pr = pr.map(function(e){ return e / z; }); var r = sRand(), acc = 0; ch = n - 1; for(var j2 = 0; j2 < n; j2++){ acc += pr[j2]; if(r < acc){ ch = j2; break; } } }
  if(window.__selBuf && pr) window.__selBuf.push({ s: side, k: kind, ph: PH, p: pr, c: ch, T: Q.T });
  return ch; }
'''
a = "/* SLICED LOOK-AHEAD JOB:"
assert s.count(a) == 1; s = s.replace(a, H + a)
# defense verdict
d0 = '''          var bSc = sc[0] + 120, bC = null; if(sc[1] > bSc){ bSc = sc[1]; bC = "HOLD"; }
          for(var q=1; q<rk.length; q++) if(sc[q+1] > bSc){ bSc = sc[q+1]; bC = rk[q]; }'''
assert s.count(d0) == 1, s.count(d0)
d1 = '''          var bSc = sc[0] + 120, bC = null, lsI = laSel(side, D, 0, sc, [rk[0].c.cost, 0].concat(rk.slice(1).map(function(x){ return x.c.cost; })));
          if(lsI >= 0){ bC = lsI === 0 ? null : (lsI === 1 ? "HOLD" : rk[lsI - 1]); }
          else { if(sc[1] > bSc){ bSc = sc[1]; bC = "HOLD"; }
          for(var q=1; q<rk.length; q++) if(sc[q+1] > bSc){ bSc = sc[q+1]; bC = rk[q]; } }'''
s = s.replace(d0, d1)
p0 = "finish:function(sc){ if(sc[1] <= sc[0] + 120) PC(chS.i, chS.x, chS.y); } }; return; }"
assert s.count(p0) == 1
p1 = "finish:function(sc){ var lsP = laSel(side, D, 1, sc, [CARDS[S[\"hand\" + side][chS.i]] ? CARDS[S[\"hand\" + side][chS.i]].cost : 0, 0]); if(lsP >= 0 ? lsP === 0 : sc[1] <= sc[0] + 120) PC(chS.i, chS.x, chS.y); } }; return; }"
s = s.replace(p0, p1)
open(sys.argv[2], "w").write(s); print("wrote", sys.argv[2])
