/* THE BERSERKER, YOURS TO EDIT, MUSE. As it stands it is exactly the test room's "Unit chaser whack" (cards/berserker-versions.js).
   As soon as a number or the code changes it is a version of its own and shows up there as "Muse's file".

   HOW TO USE IT
   1. Change numbers in MUSE below. Change the code in slap() only if numbers are not enough.
   2. Give the owner the whole text of this file. He pastes it in his test room (More, "Paste Muse's file") and plays it at once.
      Or commit it here, on branch claude/new-cards. Claude builds it into the test room.
   3. See what it does without watching: node cards/try-muse.js   (needs only node and python3, no browser). It plays 8 bridge fights and prints a table.

   RULES: test only, the live game (index.html on main) never reads this file. No Math.random (use sRand()), both sides must play the same.
   Distances are in px: one tile = 30 px, a Knight is 26 px wide. Times are in seconds, the game runs 60 steps a second. */

var MUSE = {
  health: 1750,                  // she enrages at half of it
  damage: 179,                   // one slap; enraged 1.5 times as much
  secondsBetweenSlaps: 0.2,      // 0.2 = 5 a second; enraged 1.5 times as fast (7.5 a second)
  runSpeed: 70,                  // 70 = about 91 px a second, enraged about 130

  push: {                        // px he slides from one plain slap until her next one. The game's name of the card : px
    knight: 12, valkyrie: 12, giantskel: 7, giant: 6, royalgiant: 6, pekka: 5, golem: 4,
    otherMedium: 12,             // not named above, weight 5 or more: Musketeer, Wizard, Witch, Prince, Dark Prince, Miner
    otherLight: 18               // not named above, weight below 5: Archers, Goblins, Barbarians, Mini P.E.K.K.A, Hog Rider
  },

  pushBesideTower: 0,            // while she slaps a tower: how much of the push a defender beside her gets (0 to 1). 0 = none, he only takes the damage (your rule of 12-28)

  whackEvery: 4,                 // every 4th slap of hers is a WHACK
  whackEveryEnraged: 6,
  whackTimesFarther: 1.85,       // 1 = no WHACK at all
  spinSeconds: 0.55,             // 0.55 = the live spin, one full turn. While he spins he does not walk back
  finishSwingSeconds: 0.3,       // after a WHACK she stands this long before she runs after him
  chaseSpeed: 1                  // how fast she follows a pushed troop, times her run speed
};

/* What happens to him on every slap. Called for the troop she is slapping, not for the others the slap touches (your rule of 12-28); the damage is already done.
   her, him: troops. Useful: .x .y .hp .key .side .enraged .targetRef .cd (seconds until his next hit)
   K: the numbers above as the game uses them. K.slapSeconds = time until her next slap, K.push = px for him
   Give back what should happen: { px, away:[dx,dy], whack:true/false }. Give back null for no push */
function slap(her, him, K){
  var whack = K.slapNumber % (her.enraged ? K.whackEveryEnraged : K.whackEvery) === 0 && K.whackTimesFarther > 1;
  return {
    px: K.push * (whack ? K.whackTimesFarther : 1),
    away: [him.x - her.x, him.y - her.y],   // straight away from her
    whack: whack                            // true = the spin, BOING, and she finishes her swing
  };
}
