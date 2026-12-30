# shape.py <in.html> <out.html>: SPD4 = same game to the last bit, less computing. Look-aheads rebuilt units and towers field by field into {}, which the browser keeps as slow lookup tables
# (all towers and half the units in look-aheads). Now one fixed form for every unit, tower and card record. Absent fields are simply undefined. Proof: tools/prof_ply.js fingerprint, tools/same_games.py. Run after speed.py, before worker.py
import sys
h=open(sys.argv[1]).read();parts=(sys.argv[3] if len(sys.argv)>3 else "uts")
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
U="uid born key side x y hp max cd firstT frozen stun flying r chargeReady chargeDist chargeUsed deployT walk lifeT pumpT dashT dashCd atkT atkDur swingFlip faceA enraged charging chargeT dmgMul spawnT spawnPulse rampT rampKey targetRef pushedT _spawnY _lane hitFlash burrowed bx by kbx kby spinT _pvx _pvy _ax _ay _stuckT dispX dispY _preSepX _preSepY _jx _jy _jt _fbT _fbAmt _lat2526 lastHitBy lastHitT stuck _sx _sy _unstickN detourX detourY detourT dispT shield horde bigSwing hideT jamGo sideX sideT passT pendingHit hitX hitY hvyT20 slowT trio rageT weakT deathBombDone deathFxDone lastFlingT _tgt".split()
T="id side isTower x y hp max r king dmg range atkSpd cd frozen stun alive active targetRef _lastTgtUid _recentTgtUids _lastShotTick _tgt".split()
def mk(n,F): return "var %sK = {%s}; function %s(o){ var u = { %s }; for(var k in o) if(%sK[k] !== 1) u[k] = o[k]; return u; }\n"%(n,", ".join(f+":1" for f in F),n,", ".join(f+":o."+f for f in F),n)
r("function serUnit(u){","/* SPD4: one fixed form for every unit and tower, so the browser never falls back to slow lookup tables */\n"+mk("mkU",U)+mk("mkT",T)+"function serUnit(u){")
if "u" in parts:
    r('var o = {}; for(var k in u){ if(k === "targetRef") continue; o[k] = u[k]; }','var o = mkU(u); o.targetRef = undefined;')
    r('S.units = o.units.map(function(uo){ var u = {}; for(var k in uo){ if(k !== "_tgt") u[k] = uo[k]; } u._tgt = uo._tgt; return u; });','S.units = o.units.map(mkU1);')
    r("var nu21 = { uid:","var nu21 = mkU({ uid:");r("kbx:0, kby:0, spinT:0 }; if(trioU)","kbx:0, kby:0, spinT:0 }); if(trioU)")
if "t" in parts:
    r('var o = {}; for(var k in t){ if(k === "targetRef") continue; o[k] = t[k]; }','var o = mkT(t); o.targetRef = undefined;')
    for s in "PE": r('S.towers%s = o.towers%s.map(function(to){ var t = {}; for(var k in to){ if(k !== "_tgt") t[k] = to[k]; } t._tgt = to._tgt; return t; });'%(s,s),'S.towers%s = o.towers%s.map(mkT1);'%(s,s))
r("function serUnit(u){","function mkU1(o){ return mkU(o); }\nfunction mkT1(o){ return mkT(o); }\nfunction serUnit(u){")
r("var g = holder._tgt; delete holder._tgt;","var g = holder._tgt; holder._tgt = undefined;")
# SPD5: the pair pass (who pushes whom) looks only at troops that can push, and skips pairs too far apart for any of its rules (all need a centre distance under r + r + 18)
if "s" in parts:
    r("  for(var sepI=0; sepI<S.units.length; sepI++){\n    for(var sepJ=sepI+1; sepJ<S.units.length; sepJ++){\n      var sa = S.units[sepI], sb = S.units[sepJ];\n",
      "  var sepU = []; for(var sepQ = 0; sepQ < S.units.length; sepQ++){ var sepV = S.units[sepQ]; if(sepV.hp > 0 && !sepV.burrowed && !CARDS[sepV.key].building) sepU.push(sepV); }\n  for(var sepI=0; sepI<sepU.length; sepI++){\n    for(var sepJ=sepI+1; sepJ<sepU.length; sepJ++){\n      var sa = sepU[sepI], sb = sepU[sepJ], sepR = (sa.r||13) + (sb.r||13) + 18; if(Math.abs(sb.x - sa.x) >= sepR || Math.abs(sb.y - sa.y) >= sepR) continue;\n")
open(sys.argv[2],'w').write(h)
