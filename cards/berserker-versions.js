/* THE ONLY PLACE WHERE THE BERSERKER'S TEST VERSIONS ARE DEFINED (owner's spec, 12-27).
   The test room, its reports, the comparison videos and try-muse.js all read this file, so one name can never mean two things.
   Test only: the live game (index.html on main) does not contain it. */
var BZ = {
  /* px he slides from one plain slap until her next one. Fixed. If the game misses one, the weight is adjusted, never the push */
  push:{ giantskel:7, giant:6, royalgiant:6, pekka:5, golem:4, medium:12, light:18 }, // medium: normal weight 5 or more (Knight, Valkyrie, Musketeer ...), light: below 5
  pushOf:function(k, mass){ return this.push[k] || (mass >= 5 ? this.push.medium : this.push.light); },
  weightOf:function(k, mass){ return 72 / this.pushOf(k, mass); }, // push = 72 / weight: light 4, Knight 6, Giant Skeleton 10.3, Giant 12, P.E.K.K.A 14.4, Golem 18

  /* by: while she slaps a tower or building, whoever only stands beside her gets this much of the push, and no WHACK. 1 = all of it (defenders came 1.5 s too late and the tower fell), 0 = none (defenders became better than in live).
     .45 = about live over ten defences: 775 tower damage against 845 (cards/comparison-defence.md); .5 gives 933, so small steps matter. A first pick for playtesting, not a final balance number */
  versions:[
    { id:"live", name:"Live now", what:"In the game today, for reference: 134 damage, almost 7 slaps a second, small nudges and a big knock now and then.", set:{} },
    { id:"chaser", name:"Unit chaser", what:"179 damage, 5 slaps a second, 1750 health. Every slap pushes by the list and she runs after him. No WHACK, no spin. While she slaps a tower, a defender beside her gets 45% of the push.",
      set:{ berserker:{ dmg:179, atkSpd:.2 }, zv:{ push:1, chase:1, list:1, big:1, by:.45 } } },
    { id:"whack", name:"Unit chaser whack", what:"The same numbers and the same push. Every 4th slap (6th when enraged) is a WHACK: 1.85 times as far, he spins 0.55 s, she finishes her swing for 0.3 s before she runs. While she slaps a tower, a defender beside her gets 45% of the push and no WHACK.",
      set:{ berserker:{ dmg:179, atkSpd:.2 }, zv:{ push:1, chase:1, list:1, beat:.3, by:.45 } } }
  ],
  get:function(id){ return this.versions.filter(function(v){ return v.id === id; })[0]; },
  /* names for the reports: the game has no other Golem, and its Royal Giant is drawn as a Santa */
  label:function(k){ return k === "golem" ? "Baby Golem (proxy for Golem)" : k === "royalgiant" ? "Royal Giant (Santa Giant)" : CARDS[k].name; },

  /* sets a version straight in the engine, for builds without the test room (videos, text) */
  use:function(id){ var s = this.get(id).set, d = { push:0, wt:1, big:1.85, every:4, chase:1.5, list:0, beat:0, hug:1, by:1, shape:1, ahead:166 }, k; for(k in d) TR_K[k] = d[k]; for(k in s.zv || {}) TR_K[k] = s.zv[k];
    CARDS.berserker.dmg = s.berserker ? s.berserker.dmg : 134; CARDS.berserker.atkSpd = s.berserker ? s.berserker.atkSpd - .001 : .14; CARDS.berserker.hp = 1750; for(k in CARDS) if(CARDS[k].hp > 0) TR_W[k] = this.weightOf(k, MASS[k] || 3); }
};
if(typeof module !== "undefined" && module.exports) module.exports = BZ;
