/* reads cards/MUSE-BERSERKER.js for the test room and for try-muse.js: checks it, and turns its plain names into the room's own. Never part of the live game */
var MUSE_NOW = null;
/* is it still exactly Unit chaser whack (numbers and code)? then it is no version of its own */
function museSame(N){ var M = N.M, w = BZ.get("whack").set, k, s = N.slap ? N.slap.toString().replace(/\/\/.*$/gm, "").replace(/\s+/g, "") : "", h = 7; for(k = 0; k < s.length; k++) h = (h * 31 + s.charCodeAt(k)) | 0; if(N.slap && h !== MUSE_SLAP) return false;
  if(M.health !== 1750 || M.damage !== w.berserker.dmg || M.secondsBetweenSlaps !== w.berserker.atkSpd || M.runSpeed !== 70 || M.whackEvery !== 4 || M.whackEveryEnraged !== 6 || M.whackTimesFarther !== 1.85 || M.spinSeconds !== 0.55 || M.finishSwingSeconds !== w.zv.beat || M.chaseSpeed !== w.zv.chase || M.pushBesideTower !== w.zv.by) return false;
  for(k in CARDS) if(CARDS[k].hp > 0 && !CARDS[k].building && N.px(k) !== BZ.pushOf(k, MASS[k] || 3)) return false; return true; }
var MUSE_SLAP = -1553965836; // the slap() code as delivered, without comments and spaces
function museRead(M, slap){ var bad = [], lim = { health:[100, 9000], damage:[0, 2000], secondsBetweenSlaps:[.05, 3], runSpeed:[10, 250], whackEvery:[1, 50], whackEveryEnraged:[1, 50], whackTimesFarther:[1, 8], spinSeconds:[.05, 2], finishSwingSeconds:[0, 2], chaseSpeed:[0, 4] };
  if(!M || typeof M !== "object") return { bad:["there is no  var MUSE = { ... }  in it"] };
  for(var k in lim) if(typeof M[k] !== "number" || !isFinite(M[k])) bad.push(k + " is missing or not a number"); else if(M[k] < lim[k][0] || M[k] > lim[k][1]) bad.push(k + " must be between " + lim[k][0] + " and " + lim[k][1]);
  for(var q in M) if(q !== "push" && q !== "pushBesideTower" && !lim[q]) bad.push("the game does not know \"" + q + "\"");
  var P = M.push || {}; if(typeof P.otherMedium !== "number" || typeof P.otherLight !== "number") bad.push("push needs otherMedium and otherLight");
  for(var c in P){ if(c !== "otherMedium" && c !== "otherLight" && !(CARDS[c] && CARDS[c].hp > 0)) bad.push("push: there is no troop called \"" + c + "\""); if(typeof P[c] !== "number" || !(P[c] >= 0 && P[c] <= 200)) bad.push("push: " + c + " must be a number from 0 to 200"); }
  if(M.pushBesideTower == null) M.pushBesideTower = BZ.get("whack").set.zv.by; if(!(M.pushBesideTower >= 0 && M.pushBesideTower <= 1)) bad.push("pushBesideTower must be a number from 0 to 1");
  if(bad.length) return { bad:bad };
  return { bad:bad, slap:typeof slap === "function" ? slap : null, M:M, px:function(k){ return P[k] != null ? P[k] : (MASS[k] || 3) >= 5 ? P.otherMedium : P.otherLight; },
    zerk:{ berserker:{ hp:M.health, dmg:M.damage, atkSpd:M.secondsBetweenSlaps, speed:M.runSpeed }, zv:{ push:1, chase:M.chaseSpeed, list:3, big:M.whackTimesFarther, every:M.whackEvery, beat:M.finishSwingSeconds, by:M.pushBesideTower } } }; }
/* one slap by his own code; anything that goes wrong is told and the normal slap goes on */
function museSlap(att, v, T){ var N = MUSE_NOW; if(!N || !N.slap) return null; try{ var r = N.slap(att, v, { push:N.px(v.key), slapNumber:att.slapC, slapSeconds:T, whackEvery:N.M.whackEvery, whackEveryEnraged:N.M.whackEveryEnraged, whackTimesFarther:N.M.whackTimesFarther });
    if(r === null) return { px:0, x:0, y:1, whack:false }; if(!r || !isFinite(r.px) || !r.away || !isFinite(r.away[0]) || !isFinite(r.away[1])) throw new Error("slap() must give back { px, away:[dx, dy], whack }"); return { px:Math.max(0, Math.min(400, r.px)), x:r.away[0], y:r.away[1], whack:!!r.whack }; }catch(e){ N.error = String(e && e.message || e).slice(0, 160); return null; } }
