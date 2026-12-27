/* reads cards/MUSE-BERSERKER.js for the test room and for try-muse.js: checks it, and turns its plain names into the room's own. Never part of the live game */
var MUSE_NOW = null;
function museRead(M, slap){ var bad = [], lim = { health:[100, 9000], damage:[0, 2000], secondsBetweenSlaps:[.05, 3], runSpeed:[10, 250], whackEvery:[1, 50], whackEveryEnraged:[1, 50], whackTimesFarther:[1, 8], spinSeconds:[.05, 2], finishSwingSeconds:[0, 2], chaseSpeed:[0, 4] };
  if(!M || typeof M !== "object") return { bad:["there is no  var MUSE = { ... }  in it"] };
  for(var k in lim) if(typeof M[k] !== "number" || !isFinite(M[k])) bad.push(k + " is missing or not a number"); else if(M[k] < lim[k][0] || M[k] > lim[k][1]) bad.push(k + " must be between " + lim[k][0] + " and " + lim[k][1]);
  for(var q in M) if(q !== "push" && !lim[q]) bad.push("the game does not know \"" + q + "\"");
  var P = M.push || {}; if(typeof P.otherMedium !== "number" || typeof P.otherLight !== "number") bad.push("push needs otherMedium and otherLight");
  for(var c in P){ if(c !== "otherMedium" && c !== "otherLight" && !(CARDS[c] && CARDS[c].hp > 0)) bad.push("push: there is no troop called \"" + c + "\""); if(typeof P[c] !== "number" || !(P[c] >= 0 && P[c] <= 200)) bad.push("push: " + c + " must be a number from 0 to 200"); }
  if(bad.length) return { bad:bad };
  return { bad:bad, slap:typeof slap === "function" ? slap : null, M:M, px:function(k){ return P[k] != null ? P[k] : (MASS[k] || 3) >= 5 ? P.otherMedium : P.otherLight; },
    zerk:{ berserker:{ hp:M.health, dmg:M.damage, atkSpd:M.secondsBetweenSlaps, speed:M.runSpeed }, zv:{ push:1, chase:M.chaseSpeed, list:3, big:M.whackTimesFarther, every:M.whackEvery, beat:M.finishSwingSeconds } } }; }
/* one slap by his own code; anything that goes wrong is told and the normal slap goes on */
function museSlap(att, v, T){ var N = MUSE_NOW; if(!N || !N.slap) return null; try{ var r = N.slap(att, v, { push:N.px(v.key), slapNumber:att.slapC, slapSeconds:T, whackEvery:N.M.whackEvery, whackEveryEnraged:N.M.whackEveryEnraged, whackTimesFarther:N.M.whackTimesFarther });
    if(r === null) return { px:0, x:0, y:1, whack:false }; if(!r || !isFinite(r.px) || !r.away || !isFinite(r.away[0]) || !isFinite(r.away[1])) throw new Error("slap() must give back { px, away:[dx, dy], whack }"); return { px:Math.max(0, Math.min(400, r.px)), x:r.away[0], y:r.away[1], whack:!!r.whack }; }catch(e){ N.error = String(e && e.message || e).slice(0, 160); return null; } }
