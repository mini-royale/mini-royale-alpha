// Clean-play audit (training vm only): counts, per bot label, spells that would hit a SLEEPING enemy
// King Tower, and spells that hit enemy towers with no enemy unit in radius ("tower-only" spells).
"use strict";
const AUDIT_SRC = `
(function(){
  if(window.__auditInstalled) return; window.__auditInstalled = true; window.__audit = {};
  var orig = playCard;
  playCard = function(side, idx, x, y){
    try{
      if(ROLLING <= 0 && S && S.duel){
        var key = S["hand" + side][idx], c = CARDS[key];
        if(c && c.spell && c.radius && (side === "P" ? S.elixirP : S.elixirE) >= c.cost){
          var lab = (side === "P" ? S.duel.profP : S.duel.profE).label, a = window.__audit[lab] || (window.__audit[lab] = {spells:0, sleepingKing:0, towerOnly:0});
          a.spells++;
          var foeT = side === "P" ? S.towersE : S.towersP, foe = side === "P" ? "E" : "P";
          var hitT = foeT.filter(function(t){ return t.hp > 0 && Math.hypot(t.x - x, t.y - y) <= c.radius + (t.r || 0); });
          var hitU = S.units.some(function(u){ return u.side === foe && u.hp > 0 && Math.hypot(u.x - x, u.y - y) <= c.radius + (u.r || 0); });
          if(hitT.some(function(t){ return t.king && !t.active; })) a.sleepingKing++;
          if(hitT.length && !hitU) a.towerOnly++;
        }
      }
    }catch(e){}
    return orig.apply(this, arguments);
  };
})();`;
module.exports = { AUDIT_SRC };
