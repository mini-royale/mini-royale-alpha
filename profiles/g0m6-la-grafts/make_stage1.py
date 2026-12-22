#!/usr/bin/env python3
# BV29 deploy + profile-only ATKNET (offense residual) + SPELLNET (spell timing)
# + teacher recorders (rollout labels). Champion profile untouched.
import pathlib, sys, hashlib
# Usage: make_stage1.py [input.html] [output.html]  (defaults: index.html -> index-stage1.html)
# Originally BV29 deploy (sha 90633cc3); anchors verified against BV39 live
# index.html (sha e8045617...fbcd5) 2026-12-22.
inp = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('index.html')
out = pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path('index-stage1.html')
s = inp.read_text()
print('src', inp, hashlib.sha256(s.encode()).hexdigest())

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# ---- spell helper + gate, inserted at spell section head ----
rep("""  if(brain>=2){
    var pKing = FOET[2];""",
"""  if(brain>=2){
    var pKing = FOET[2];
    /* BV30 SPELLNET: learned spell-timing head. Rules generate the aim/value and
       kingSafe guardrail; net decides cast-now vs hold around the rule bar.
       Teacher mode rollouts cast vs hold (h210) and records advantage labels. */
    function spellF(kind, c, val, bar, ax, ay){
      var nIn=0, hpIn=0, killV=0;
      foesNR.forEach(function(u){ if(Math.hypot(u.x-ax,u.y-ay) <= (c.radius||60)){ nIn++; hpIn+=u.hp; if(u.hp<=c.dmg) killV+=CARDS[u.key].cost/(CARDS[u.key].count||1); } });
      var foeWeak=1; FOET.forEach(function(t){ if(!t.king&&t.alive) foeWeak=Math.min(foeWeak,t.hp/2534); });
      var myWeak=1; MYT.forEach(function(t){ if(!t.king&&t.alive) myWeak=Math.min(myWeak,t.hp/2534); });
      return [1, kind===0?1:0, kind===1?1:0, kind===2?1:0, kind===3?1:0,
        val, val/Math.max(0.5,bar), bar, c.cost/10, c.dmg/800, (c.radius||0)/100, (c.towerDmg||0)/400,
        ELIX()/10, EST()/10, (ELIX()-EST())/10, (ELIX()-c.cost)/10,
        hot.danger/100, cold.danger/100, Math.max(0,Math.min(1,S.t/180)), S.ot?1:0, tbDiff/3000,
        Y(ay)/820, ax<270?0:1, nIn/6, hpIn/3000, killV, foeWeak, myWeak,
        (MYC()-FOEC())/2, foesNR.length/8, hot.wincon?1:0, hot.berserker?1:0];
    }
    function spellGate(kind, idx, ax, ay, val, bar){
      var c = CARDS[HAND[idx]];
      if(D.TEACH_SPELL && ROLLING===0 && val >= 0.5*bar && S.elapsed-(mem._tspT||-9) > 2.0
         && typeof window!=="undefined" && window.__mrRecSpell){
        mem._tspT = S.elapsed;
        var fxT = spellF(kind, c, val, bar, ax, ay), W = D.W || LA_W;
        var scC = rollout(side, D, function(){ PCS(idx, ax, ay); }, W, 210);
        var scH = rollout(side, D, null, W, 210);
        window.__mrRecSpell({fx:fxT, adv:scC-scH, val:val, bar:bar, kind:kind});
      }
      if(!D.SPELLNET) return val >= bar;
      var N=D.SPELLNET, fx=spellF(kind,c,val,bar,ax,ay), o=N.b2;
      for(var j=0;j<N.h;j++){ var z=N.b1[j]; for(var q=0;q<N.nIn;q++) z+=N.w1[j*N.nIn+q]*((fx[q]-N.mu[q])/N.sd[q]); o+=N.w2[j]*Math.tanh(z); }
      o *= (D.SPELLSCALE==null?1:D.SPELLSCALE);
      if(val >= bar) return o > -(D.SPELLVETO==null?0.6:D.SPELLVETO);
      return val >= 0.6*bar && o > (D.SPELLCUT==null?0.35:D.SPELLCUT);
    }""")

rep("if(bAim && bVal >= D.spellBar){ PCS(fi, bAim.x, bAim.y); return; }",
    "if(bAim && spellGate(0, fi, bAim.x, bAim.y, bVal, D.spellBar)){ PCS(fi, bAim.x, bAim.y); return; }")
rep("if(zBest && zVal >= (brain>=3 ? 1.5 : 1.6) && kingSafe(zBest.x, zBest.y, zc.radius)){ PCS(zi, zBest.x, zBest.y); return; }",
    "if(zBest && kingSafe(zBest.x, zBest.y, zc.radius) && spellGate(1, zi, zBest.x, zBest.y, zVal, brain>=3 ? 1.5 : 1.6)){ PCS(zi, zBest.x, zBest.y); return; }")
rep("if(aBest && aVal >= (brain>=3 ? 2.1 : 2.3)){ PCS(ai2, aBest.x, aBest.y); return; }",
    "if(aBest && spellGate(2, ai2, aBest.x, aBest.y, aVal, brain>=3 ? 2.1 : 2.3)){ PCS(ai2, aBest.x, aBest.y); return; }")
rep("if(fBest && (fVal >= (brain>=3 ? 4.2 : 5.4) || (emergencyF && fVal >= 3) || (zerkClose && fVal >= 2.2)) && kingSafe(fBest.x, fBest.y, fzc.radius)){ PCS(fzi, fBest.x, fBest.y); return; }",
    "if(fBest && kingSafe(fBest.x, fBest.y, fzc.radius) && spellGate(3, fzi, fBest.x, fBest.y, fVal, Math.min(brain>=3 ? 4.2 : 5.4, emergencyF ? 3 : 99, zerkClose ? 2.2 : 99))){ PCS(fzi, fBest.x, fBest.y); return; }")


# ---- richer defF 24->37 (bv28/bv29); 24-in DEFNET still reads first 24 ----
rep("""    function defF(k, c, A, sc){ var dps = c.dmg / Math.max(0.15, c.atkSpd || 1);
      return [1, c.cost/10, c.hp/2500, c.dmg/800, Math.min(2.5, dps/350), (c.splash||0) > 0 ? 1 : 0, c.canAir ? 1 : 0, c.flying ? 1 : 0, c.building ? 1 : 0,
        c.spell ? 1 : 0, (c.range||0)/220, (c.count||1)/4, isSwarm(c) ? 1 : 0, A.danger/100, A.wincon ? 1 : 0, A.tank ? 1 : 0, A.berserker ? 1 : 0,
        (A.swarm||0)/4, A.air ? 1 : 0, A.bldg ? 1 : 0, Math.min(2, (A.hp||0)/2000), ELIX()/10, EST()/10, sc/10]; }""",
"""    function defF(k, c, A, sc){ var dps = c.dmg / Math.max(0.15, c.atkSpd || 1);
      var lc = A.lead ? CARDS[A.lead.key] : null, laneI = A.x < 270 ? 0 : 1;
      var eta2 = A.lead ? Math.max(0, (Y(A.lead.y) - 300) / Math.max(14, lc.speed*1.5)) : 3;
      return [1, c.cost/10, c.hp/2500, c.dmg/800, Math.min(2.5, dps/350), (c.splash||0) > 0 ? 1 : 0, c.canAir ? 1 : 0, c.flying ? 1 : 0, c.building ? 1 : 0,
        c.spell ? 1 : 0, (c.range||0)/220, (c.count||1)/4, isSwarm(c) ? 1 : 0, A.danger/100, A.wincon ? 1 : 0, A.tank ? 1 : 0, A.berserker ? 1 : 0,
        (A.swarm||0)/4, A.air ? 1 : 0, A.bldg ? 1 : 0, Math.min(2, (A.hp||0)/2000), ELIX()/10, EST()/10, sc/10,
        Math.min(3, eta2)/3, A.lead ? Y(A.lead.y)/400 : 1, A.lead ? Math.min(1.5, A.lead.hp/Math.max(1, lc.hp)) : 0,
        lc ? lc.speed/80 : 0, A.value/10, A.units.length/6, Math.min(2, A.dps/600),
        Math.max(0, MYT[laneI].hp)/2534, Math.max(0, MYT[2].hp)/4008, Math.max(0, FOET[laneI].hp)/2534,
        S.elapsed/180, (A.cx - A.x)/150, A.cy/400]; }""")

# ---- offense: answer features for ATKNET/teacher ----
rep('var ansNeed = !!(D.MLP && D.MLP.nIn > 104) || !!(typeof window !== "undefined" && window.__mrRec), ansIntel = null;',
    'var ansNeed = !!(D.MLP && D.MLP.nIn > 104) || !!D.ATKNET || !!D.TEACH_ATK || !!(typeof window !== "undefined" && window.__mrRec), ansIntel = null;')

# ---- ATKNET residual + teacher rollouts over all offense candidates ----
rep("""      var valsL = rowsL.map(valOf);
      valsL[0] += (D.holdBias || 0);""",
"""      var valsL = rowsL.map(valOf);
      valsL[0] += (D.holdBias || 0);
      if(D.ATKNET){ var AN=D.ATKNET, aScale=(D.ATKSCALE==null?1:D.ATKSCALE);
        for(var ai3=0;ai3<rowsL.length;ai3++){ var ao=AN.b2;
          for(var aj=0;aj<AN.h;aj++){ var az=AN.b1[aj]; for(var aq=0;aq<AN.nIn;aq++) az+=AN.w1[aj*AN.nIn+aq]*((rowsL[ai3][aq]-AN.mu[aq])/AN.sd[aq]); ao+=AN.w2[aj]*Math.tanh(az); }
          valsL[ai3] += aScale*ao; } }
      if(D.TEACH_ATK && ROLLING===0 && LC.length>=1 && S.elapsed-(mem._tatkT||-9) > 0.6
         && typeof window!=="undefined" && window.__mrRecAtk){
        mem._tatkT = S.elapsed;
        var Wt = D.W || LA_W, scoresT = [rollout(side, D, null, Wt, 252)];
        LC.forEach(function(cn){ scoresT.push(rollout(side, D, function(){ PC(cn.i, cn.x, cn.y); }, Wt, 252)); });
        window.__mrRecAtk({rows:rowsL, scores:scoresT, kinds:["hold"].concat(LC.map(function(cn){return cn.kind;})), vals:valsL});
      }""")

out.write_text(s)
print('wrote', out, len(s), hashlib.sha256(s.encode()).hexdigest())
