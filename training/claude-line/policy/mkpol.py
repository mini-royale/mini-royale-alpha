# mkpol.py — dev engine with the cloned policy brain: bv19-ship -> bv19-pol (NOT shipped).
# A profile carrying D.POLICY (weights from export.py) plays through polBrain every 30 ticks instead of the rule brain;
# profiles without it are untouched (determinism gate: identical games). Rollouts (ROLLING>0) keep the rule brain.
# Hard rules in code: foe units younger than 22 ticks and foe plays younger than 22 ticks are invisible; no spell may hit a sleeping King.
# usage: python3 policy/mkpol.py /home/user/engines/bv19-ship.html /home/user/engines/bv19-pol.html
import sys
s = open(sys.argv[1]).read()
POL = r'''
/* POLICY BRAIN (12-13, copy-then-improve): behaviour clone of the best bot. Visible info only; deterministic (seeded sim RNG only). */
function polMat(W, k, x){ var w = W[k + ".weight"], b = W[k + ".bias"], sh = W.shape[k + ".weight"], o = sh[0], n = sh[1], y = new Array(o);
  for(var i = 0; i < o; i++){ var s2 = b[i], r = i * n; for(var j = 0; j < n; j++) s2 += w[r + j] * x[j]; y[i] = s2; } return y; }
function polRelu(v){ for(var i = 0; i < v.length; i++) if(v[i] < 0) v[i] = 0; return v; }
function polEmb(W, id){ var d = W.shape["emb.weight"][1]; return W["emb.weight"].slice(id * d, id * d + d); }
/* DAGGER SHADOW (12-14, R4 step 1): at each ask, the teacher (rule brain) plays this exact state forward up to one ask window
   from a snapshot; its first play is the label for the state the POLICY reached. Foe frozen during the shadow (its plays inside the
   window are mostly hidden by the 22-tick floor anyway). Everything is restored (state, RNG, look-ahead job, recorder queues), and an
   end inside the shadow is kept off the UI path, so the real game is bit-identical to one without the shadow (determinism gate). */
function polDagger(side, T, QT){
  var B = window.__polBuf || (window.__polBuf = []), n0 = B.length, g = { s: side, k: S.tick || 0, o: window.__polSnap(side), a: null, g: 1, d: 1 };
  var snap = snapState(), lp = LA_PEND[side], oEM = endMatch, got = null, X = {}, W0 = JSON.stringify({ t: window.__invT || null, i: window.__inv || null });
  for(var kx in S) if(kx.slice(0, 2) === "__") X[kx] = JSON.stringify(S[kx]); /* harness observers (recorder queues, sin/idle stats) live on S.__*: restored too */
  LA_PEND[side] = null; window.__dagIn = 1;
  endMatch = function(){ ROLLING++; try{ return oEM.apply(this, arguments); } finally { ROLLING--; } };
  try{ for(var i = 0; i < QT && !got; i++){ aiBrain(SIM_H, side, T);
      for(var j = n0; j < B.length; j++) if(B[j].s === side && B[j].a){ got = B[j]; break; }
      if(got || S.over) break; ROLLING++; try{ step(SIM_H); } finally { ROLLING--; } if(!S || S.over) break; } }
  finally { endMatch = oEM; window.__dagIn = 0; B.length = n0; restoreState(snap); LA_PEND[side] = lp;
    for(var ky in S) if(ky.slice(0, 2) === "__" && !(ky in X)) delete S[ky]; for(var kz in X) S[kz] = X[kz] === undefined ? undefined : JSON.parse(X[kz]);
    var w0 = JSON.parse(W0); if(w0.t) window.__invT = w0.t; if(w0.i) window.__inv = w0.i; }
  B.push(g); if(got){ got.d = 1; B.push(got); }
}
function polHidden(side, W, SOON){
  if(!W._kid){ W._kid = {}; W.cards.forEach(function(k, i){ W._kid[k] = i + 1; }); }
  var D = { POL_SOON: SOON };
  var KID = function(k){ return (k && W._kid[k]) || 0; }, foe = side === "P" ? "E" : "P", by = function(y){ return side === "E" ? y : AH - y; };
  var RT = (typeof REACT_TICKS !== "undefined" ? REACT_TICKS : 22), tick = S.tick || 0, el = side === "E" ? S.elixirE : S.elixirP, fe = side === "E" ? S.estP : (S.estE || 0);
  var MYT = S["towers" + side], FOET = S["towers" + foe], hand = S["hand" + side] || [], queue = S["queue" + side] || [];
  var mem = side === "E" ? S.aiMem : S.aiMemP;
  var g = [el / 10, fe / 10, Math.min(S.elapsed, 300) / 180, S.ot ? 1 : 0, (side === "E" ? S.crownsE : S.crownsP) / 3, (side === "E" ? S.crownsP : S.crownsE) / 3];
  MYT.concat(FOET).forEach(function(t){ g.push(t.max ? t.hp / t.max : 0, t.king ? (t.active ? 1 : 0) : 0, t.king ? 0 : 1); });
  var he = [], afford = [];
  for(var h = 0; h < 4; h++){ var k = hand[h], c = k && CARDS[k], a = (c && c.cost <= el + (D.POL_SOON == null ? 1e-6 : D.POL_SOON)) ? 1 : 0; afford.push(a); he = he.concat(polEmb(W, KID(k))); he.push(a); }
  var us = S.units.filter(function(u){ return u && u.hp > 0 && (u.side === side || (u.born || 0) <= tick - RT); }).slice(0, 60)
    .map(function(u){ return { own: u.side === side ? 1 : 0, k: u.key, x: u.x, y: by(u.y), hp: u.max ? u.hp / u.max : 1 }; })
    .sort(function(a, b){ return a.y - b.y; }).slice(0, 24);
  var poolO = new Array(64).fill(0), poolF = new Array(64).fill(0);
  us.forEach(function(u){ var id = KID(u.k); if(!id) return; var e = polRelu(polMat(W, "unit.2", polRelu(polMat(W, "unit.0", polEmb(W, id).concat([u.own, u.x / AW, u.y / AH, u.hp])))));
    var P = u.own ? poolO : poolF; for(var i = 0; i < 64; i++) P[i] += e[i]; });
  var fpS = new Array(32).fill(0), fps = ((mem && mem.plays) || []).filter(function(p){ return p.t <= S.elapsed - RT / 60; }).slice(-8);
  fps.forEach(function(p){ var id = KID(p.key); if(!id) return; var e = polRelu(polMat(W, "fp", polEmb(W, id).concat([Math.min(Math.max(S.elapsed - p.t, 0), 30) / 30]))); for(var i = 0; i < 32; i++) fpS[i] += e[i]; });
  var x0 = g.concat(he, polEmb(W, KID(queue[0])), poolO, poolF, fpS);
  var hdn = polRelu(polMat(W, "trunk.2", polRelu(polMat(W, "trunk.0", x0))));
  return { hdn: hdn, afford: afford, hand: hand, el: el, KID: KID, FOET: FOET };
}
function polValLogit(side, W){ return polMat(W, "val", polHidden(side, W).hdn)[0]; } /* value head: logit P(win) for side, visible info only */
function polBrain(side, D){
  var W = D.POLICY, QT = D.POL_QT || 30, PP = S.__polPend || (S.__polPend = {P:null, E:null}), pe = D.POL_COMMIT ? PP[side] : null;
  if(pe){ var hk = (S["hand" + side] || [])[pe.slot]; if(hk !== pe.key || (S.tick || 0) > pe.until) PP[side] = null; // committed play: fire the moment elixir allows, within this ask's window
    else if(CARDS[hk].cost <= (side === "E" ? S.elixirE : S.elixirP)){ PP[side] = null; if(playCard(side, pe.slot, pe.x, pe.y) !== false) return; } }
  if(((S.tick || 0) + (side === "E" ? Math.floor(QT / 2) : 0)) % QT !== 0) return;
  if(D.DAG_T && ROLLING === 0 && window.__polSnap) polDagger(side, D.DAG_T, QT);
  var F0 = polHidden(side, W, D.POL_SOON), hdn = F0.hdn, afford = F0.afford, hand = F0.hand, el = F0.el, KID = F0.KID, FOET = F0.FOET;
  var lg = polMat(W, "act", hdn), mx = lg[0], best = 0, z = 0, ez = [];
  for(var q = 1; q < 5; q++) if(afford[q - 1] && lg[q] > mx) mx = lg[q];
  for(var q2 = 0; q2 < 5; q2++){ ez.push((q2 === 0 || afford[q2 - 1]) ? Math.exp(lg[q2] - mx) : 0); z += ez[q2]; }
  var pPlay = 1 - Math.pow(ez[0] / z, QT / 30); /* net trained for 30-tick asks: same play rate per second at any cadence */
  if(!(pPlay > 0) || sRand() >= pPlay) return; /* play with its probability (seeded sim RNG -> deterministic) */
  for(var q3 = 1; q3 < 5; q3++) if(ez[q3] > (best ? ez[best] : 0)) best = q3;
  if(D.POL_T){ var zt = 0, wt = [0]; for(var q4 = 1; q4 < 5; q4++){ wt.push(ez[q4] > 0 ? Math.pow(ez[q4] / ez[best], 1 / D.POL_T) : 0); zt += wt[q4]; } var rr = sRand() * zt; for(var q5 = 1; q5 < 5; q5++){ rr -= wt[q5]; if(rr <= 0 && wt[q5] > 0){ best = q5; break; } } } /* exploration (self-play training only): card sampled at temperature POL_T */
  if(best === 0) return;
  var slot = best - 1, key = hand[slot], pl = polMat(W, "place.2", polRelu(polMat(W, "place.0", hdn.concat(polEmb(W, KID(key)))))), nCell = pl.length - 2;
  var order = []; for(var ci = 0; ci < nCell; ci++) order.push(ci); order.sort(function(a, b){ return pl[b] - pl[a] || a - b; });
  if(D.POL_T){ var tz = 0, tw2 = []; for(var t8 = 0; t8 < 8; t8++){ tw2.push(Math.exp((pl[order[t8]] - pl[order[0]]) / D.POL_T)); tz += tw2[t8]; } var r2 = sRand() * tz, pick = 0; for(var t9 = 0; t9 < 8; t9++){ r2 -= tw2[t9]; if(r2 <= 0){ pick = t9; break; } } if(pick){ var cpk = order.splice(pick, 1)[0]; order.unshift(cpk); } } /* exploration: spot sampled among the top 8 */
  var sg = function(v){ return 1 / (1 + Math.exp(-v)); }, cd = CARDS[key], K = FOET[2];
  for(var tr = 0; tr < 5; tr++){ var cell = order[tr], px = (cell % 18) * 30 + sg(pl[nCell]) * 30, py = Math.floor(cell / 18) * 30 + sg(pl[nCell + 1]) * 30, wy = side === "E" ? py : AH - py;
    if(cd.spell && K && K.alive && !K.active && Math.hypot(K.x - px, K.y - wy) <= (cd.radius || 0) + K.r) continue; // never spell a sleeping King
    if(cd.cost > el){ if(!D.POL_COMMIT) return; PP[side] = { slot: slot, key: key, x: px, y: wy, until: (S.tick || 0) + QT }; return; } // not affordable yet: commit, fire when elixir allows
    if(playCard(side, slot, px, wy) !== false) return; }
}

/* NET-SUGGESTED, SEARCH-VERIFIED PLAYS (LOOP 3b): the rule bot plays as usual; every 30 ticks the net proposes its top-3
   affordable plays, the fair sliced look-ahead rolls each against "no extra play" (rule bot continues in all branches), and a
   suggestion is played only if it beats that baseline by a real margin. Deterministic; rollouts restore. */
function polNS(side, D){
  var W = D.NS, NP = S.__nsPend || (S.__nsPend = {P:null, E:null}), pd = NP[side], QT = 30, H = D.NS_H || 150, SLn = 30, M = D.NS_M == null ? 120 : D.NS_M;
  var el = side === "E" ? S.elixirE : S.elixirP, hand = S["hand" + side] || [];
  if(pd){ if(pd.S !== S){ NP[side] = null; return; }
    if((S.tick || 0) < pd.at){ laJobAdvance(pd.job, pd.per); return; }
    laJobAdvance(pd.job, 1e9); NP[side] = null;
    var sc = pd.job.scores, bi = 0, bs = sc[0] + M; for(var i = 1; i < sc.length; i++) if(sc[i] > bs){ bs = sc[i]; bi = i; }
    if(bi > 0){ var c = pd.c[bi - 1]; if(hand[c.slot] === c.key && CARDS[c.key].cost <= el){ window.__nsPlays = (window.__nsPlays || 0) + 1; playCard(side, c.slot, c.x, c.y); } }
    return; }
  if(((S.tick || 0) + (side === "E" ? 15 : 0)) % QT !== 0) return;
  var F0 = polHidden(side, W), lg = polMat(W, "act", F0.hdn), cands = [], foe = side === "P" ? "E" : "P", K = S["towers" + foe][2];
  var order = [1, 2, 3, 4].filter(function(q){ return F0.afford[q - 1]; }).sort(function(a, b){ return lg[b] - lg[a] || a - b; }).slice(0, 3);
  order.forEach(function(q){ var key = hand[q - 1], cd = CARDS[key], pl = polMat(W, "place.2", polRelu(polMat(W, "place.0", F0.hdn.concat(polEmb(W, F0.KID(key)))))), n = pl.length - 2, best = -1;
    for(var ci = 0; ci < n; ci++){ var px = (ci % 18) * 30 + 15, py = Math.floor(ci / 18) * 30 + 15, wy = side === "E" ? py : AH - py;
      if(cd.spell && K && K.alive && !K.active && Math.hypot(K.x - px, K.y - wy) <= (cd.radius || 0) + K.r) continue;
      if(best < 0 || pl[ci] > pl[best]) best = ci; }
    if(best < 0) return; var sg = function(v){ return 1 / (1 + Math.exp(-v)); }, py2 = Math.floor(best / 18) * 30 + sg(pl[n + 1]) * 30;
    cands.push({ slot: q - 1, key: key, x: (best % 18) * 30 + sg(pl[n]) * 30, y: side === "E" ? py2 : AH - py2 }); });
  if(!cands.length) return;
  var Wv = D.W || LA_W, specs = [{ fn: null, W: Wv, h: H }];
  cands.forEach(function(c){ specs.push({ fn: function(){ playCard(side, c.slot, c.x, c.y); }, W: Wv, h: H }); });
  var job = laJob(side, D, specs); NP[side] = { S: S, job: job, at: (S.tick || 0) + SLn, per: Math.ceil(job.total / SLn), c: cands };
}
'''
a = "function aiBrain(dt, side, prof){"
assert s.count(a) == 1
s = s.replace(a, POL + a)
b = "  var D = prof || profForTier(difficulty), brain = D.brain, F = D.F || {};\n"
assert s.count(b) == 1
s = s.replace(b, b + "  if(D.POLICY && ROLLING===0){ polBrain(side, D); return; }\n  if(D.NS && ROLLING===0) polNS(side, D);\n")
v1 = "if(j.i >= sp.h || j.dead) sc = j.dead ? -1e18 : evalFor(j.side, sp.W);"
assert s.count(v1) == 1; s = s.replace(v1, "if(j.i >= sp.h || j.dead) sc = j.dead ? -1e18 : evalFor(j.side, sp.W) + (j.prof && j.prof.VNET ? (j.prof.VK || 1000) * polValLogit(j.side, j.prof.VNET) : 0);")
v2 = "    sc = evalFor(side, W);\n  }catch(e){ sc = -1e18; }\n  ROLLING--;"
assert s.count(v2) == 1; s = s.replace(v2, "    sc = evalFor(side, W) + (prof && prof.VNET ? (prof.VK || 1000) * polValLogit(side, prof.VNET) : 0);\n  }catch(e){ sc = -1e18; }\n  ROLLING--;")
open(sys.argv[2], "w").write(s)
print("wrote", sys.argv[2])
