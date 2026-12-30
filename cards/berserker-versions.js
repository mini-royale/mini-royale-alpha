/* THE ONLY PLACE WHERE THE BERSERKER'S TEST VERSIONS ARE DEFINED (owner's spec, 12-27).
   The test room, its reports, the comparison videos and try-muse.js all read this file, so one name can never mean two things.
   Test only: the live game (index.html on main) does not contain it. */
var BZ = {
  /* px he slides from one plain slap until her next one. Fixed. If the game misses one, the weight is adjusted, never the push */
  push:{ giantskel:7, giant:6, royalgiant:6, pekka:5, golem:4, medium:12, light:18 }, // medium: normal weight 5 or more (Knight, Valkyrie, Musketeer ...), light: below 5
  pushOf:function(k, mass){ return this.push[k] || (mass >= 5 ? this.push.medium : this.push.light); },
  weightOf:function(k, mass){ return 72 / this.pushOf(k, mass); }, // push = 72 / weight: light 4, Knight 6, Giant Skeleton 10.3, Giant 12, P.E.K.K.A 14.4, Golem 18

  /* by: while she slaps a tower or building, whoever only stands beside her gets this much of the push, and no WHACK. 1 = all of it (defenders came 1.5 s too late and the tower fell), 0 = none (defenders became better than in live).
     Owner fix 12-28: by:0 in both added versions - only the primary troop she is slapping is pushed; tower/building slaps do not shove defenders beside her and splash victims are not pushed (splash damage unchanged). The earlier .45 was a first pick for playtesting, not owner-approved */
  /* Muse's version, asked for by the owner (12-28, confirmed 12-30). Both WHACK and spin; the only difference is beat: whether she finishes the swing before she runs. Giant Skeleton has his 3000 health from the game itself (build 48 and live) */
  versions:[
    { id:"live", name:"Live now", what:"In the game today, for reference: 134 damage, almost 7 slaps a second, small nudges and a big knock now and then.", set:{} },
    { id:"chaser", name:"Unit chaser", what:"179 damage (268 enraged), 5 slaps a second (7.5 enraged), 1750 health, enrage at 875. Every slap pushes the primary troop by the list (light 18, Knight/Valkyrie 12, Giant Skeleton 7 at 3000 health, Giant/Royal Giant 6, P.E.K.K.A 5, Golem 4) and she chases with no finish beat (beat 0). Every 4th slap (6th enraged) is a WHACK: 1.85 times as far, he spins 0.55 s. Tower/building slaps do not shove defenders (by:0); splash damage unchanged, splash victims not pushed.",
      set:{ berserker:{ hp:1750, dmg:179, atkSpd:.2 }, zv:{ push:1, chase:1, list:1, big:1.85, every:4, beat:0, by:0 } } },
    { id:"whack", name:"Unit chaser whack", what:"The same numbers and the same push. Every 4th slap (6th when enraged) is a WHACK: 1.85 times as far, he spins 0.55 s, she finishes her swing for 0.3 s before she runs. Only the troop she is slapping is pushed; the others beside him, and defenders beside a tower she slaps, only take the damage.",
      set:{ berserker:{ hp:1750, dmg:179, atkSpd:.2 }, zv:{ push:1, chase:1, list:1, big:1.85, every:4, beat:.3, by:0 } } }
  ],
  /* THE ORIGINALS: the four versions of the archive videos of 12-26, played with the code that was filmed (owner 12-28: "original versions labeled ... frame by frame the way it is in the archive"). Reference only, a list of its own: reports and comparison videos keep the three above.
     old = the game rules of build 47, on which they were filmed; kn = whose big knock (1 First Live, 2 Perfect); the rest are plain numbers, all with a slider in the test room. tests/originals.js proves them against the filmed builds */
  originals:[
    { id:"olive", short:"Live now", name:"ORIGINAL Live now", what:"The live game as filmed (version 47).", set:{ zerk:{ old:1 } } },
    { id:"omuse", short:"Muse's idea", name:"ORIGINAL Muse's idea (Dec 26)", what:"179 damage, 5 slaps a second. Every slap pushes 72 / normal weight, every 4th on the same troop 1.85 times as far, he rocks for 0.45 s, she follows at 1.5 times her speed.", set:{ berserker:{ dmg:179, atkSpd:.2 }, zv:{ push:1, per:1, air:1 }, zerk:{ old:1, rock:1, spin:.45 } } },
    { id:"ofirst", short:"First Live", name:"ORIGINAL First Live (copy)", what:"155 damage, 1800 health. A big knock every 0.7 s on small troops, 1.4 s on big ones, the same for every weight. No push in between.", set:{ berserker:{ hp:1800, dmg:155, atkSpd:.15 }, zerk:{ old:1, kn:1, rnd:27, run:1, runR:1.35, ring:0, dash:0, wind:.594, shove:0, twirl:1, rock:1 } } },
    { id:"operfect", short:"Perfect", name:"ORIGINAL Perfect (copy)", what:"134 damage, 1710 health. The same rhythm, but the big knock goes by weight.", set:{ berserker:{ hp:1710 }, zerk:{ old:1, kn:2, rnd:27, run:1, runR:1.27, shove:0, twirl:1, rock:1 } } }
  ],
  oldCards:{ barbarians:{ hp:636 }, tombstone:{ spawnCd:3.8 } }, // numbers of build 47 that changed in 48
  perfectWeight:{ skeletons:1, goblins:1, speargobs:1, archers:2, bomber:2, musketeer:3, wizard:3, berserker:3, babydrag:4, knight:4, valkyrie:4, miner:4, hog:5, prince:6, minipekka:7, giant:9, pekka:10, barbarians:4, giantskel:9, royalgiant:9, golem:10, skelarmy:1, darkprince:6, witch:3, icewizard:3 }, // Perfect had weights of its own
  get:function(id){ return this.versions.concat(this.originals).filter(function(v){ return v.id === id; })[0]; },
  /* names for the reports: the game has no other Golem, and its Royal Giant is drawn as a Santa */
  label:function(k){ return k === "golem" ? "Baby Golem (proxy for Golem)" : k === "royalgiant" ? "Royal Giant (Santa Giant)" : CARDS[k].name; },

  /* sets a version straight in the engine, for builds without the test room (videos, text) */
  use:function(id){ var s = this.get(id).set, d = { push:0, wt:1, big:1.85, every:4, chase:1.5, list:0, beat:0, hug:1, by:1, shape:1, ahead:166, shove:1, twirl:3, old:0, kn:0, stun:1, rnd:0, run:.863, runR:1.2381, ring:1, dash:1, wind:1.1, rock:0, spin:.55, per:0, air:0 }, b = s.berserker || {}, k; for(k in d) TR_K[k] = d[k]; for(k in s.zv || {}) TR_K[k] = s.zv[k]; for(k in s.zerk || {}) TR_K[k] = s.zerk[k];
    if(TR_K.old){ TR_K.shape = 0; TR_K.ahead = 178; } CARDS.barbarians.hp = TR_K.old ? 636 : 598; CARDS.tombstone.spawnCd = TR_K.old ? 3.8 : 4;
    CARDS.berserker.dmg = b.dmg || 134; CARDS.berserker.atkSpd = b.atkSpd ? b.atkSpd - (TR_K.kn ? 0 : .001) : .14; CARDS.berserker.hp = b.hp || 1750; for(k in CARDS) if(CARDS[k].hp > 0) TR_W[k] = TR_K.kn === 2 ? this.perfectWeight[k] || 3 : TR_K.push && !TR_K.list ? MASS[k] || 3 : this.weightOf(k, MASS[k] || 3); }
};
if(typeof module !== "undefined" && module.exports) module.exports = BZ;
