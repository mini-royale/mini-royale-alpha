# Hand-off to the bot chat, 12-23

**Build to train on:** `candidates/new-cards-test.html` on branch `claude/new-cards` (md5 742f4d0e2a7b64a77127004763dbdf7c, BUILD_VER 43). Made by `cards/build.py` from `index.html` (BV40). Not live, not shipped.

**Owner, 12-23:** once it is good enough and mechanically bug free, start with the bot chat and have it "coordinate and comprehensively retrain the bots on all the new cards and continue to upgrade all the models".

**Still true:** nothing ships and no change to live `index.html` without his go for that exact version. No change to existing cards without his yes. Berserker only in Challenger decks. No Math.random in game logic.

## The 15 cards
| key | name | cost | what it does |
|---|---|---|---|
| skelarmy | Skeleton Army | 3 | 15 Skeletons at once · melts to any splash |
| minionhorde | Minion Horde | 5 | Six flying Minions |
| threemusk | Three Musketeers | 9 | Three Musketeers side by side |
| goblinhut | Goblin Hut | 4 | Building · sends a Spear Goblin every 2.5s, but only while an enemy troop is near · one more pops out when it falls · decays in 30s |
| barbhut | Barbarian Hut | 6 | Building · sends 2 Barbarians every 8s, but only while an enemy ground troop is near · decays in 30s |
| tesla | Fat Tesla | 4 | Building · hides underground until an enemy comes close, then zaps one target at a time, air or ground · decays in 30s |
| rocket | Rocket | 6 | Slow, huge hit on a small spot |
| gobbarrel | Goblin Barrel | 3 | Throws 3 Goblins anywhere on the arena |
| rage | Rage | 2 | For 6s, your side moves and attacks 35% faster inside, and enemies there are 25% slower at both · no damage |
| mirror | Mirror | same as copied card | Plays your last card again, for the same elixir |
| darkprince | Dark Prince | 4 | Shield takes the first hits · wide swing hits everything IN FRONT of him, never behind · after a run-up the swing is bigger and hits twice as hard |
| poison | Poison | 4 | 75 damage a second for 8s to everything inside · 30 a second to towers · no slow |
| icewizard | Ice Wizard | 3 | Weak splash, but every hit slows walking and attacks by 30% for 2s |
| princess | Princess | 3 | Very long range splash arrows · dies to almost anything |
| log | The Log | 2 | Play it on your side or an open pocket · rolls forward, pushing ground troops back · weak damage |

## What bots do not understand yet
- `rage`, `mirror`, `gobbarrel`, `log`: no logic at all. `rocket`, `poison`, `threemusk`, `barbhut`: stock bots hardly ever play them because they spend elixir before they can afford them.
- All 15 have `noBot`, which keeps them out of automatic bot decks. Remove it per card when a bot can really play it.
- `realKey(key, side)` / `realCard(key, side)` give the card Mirror stands for and its cost. `CARDS.mirror.cost` is only a placeholder (1). Mirror cannot be played before that side has played something.
- `skelarmy`, `minionhorde`, `threemusk` put existing units on the field (`unitKey`). `S.zones` holds Poison and Rage areas. Units carry `slowT`, `rageT`, `weakT`, `shield`, `burrowed` (Tesla), `firstT` (Horde circling).
- Goblin Barrel now takes about 2.6 s to reach a Princess Tower, so it can be read and answered.
- `cards/tests/coached.js` has simple scripted plays for 11 cards. A starting point, not good play.

## Also different from BV40 for bots
- Pocket is shallower: far edge y 270 / 550 with one or both Princesses down.
- Valkyrie 1540 HP, 213 damage, splash 36 (owner approved).
- The bot's deck for the next match is drawn ahead (`aiNextSeed`); forced seeds and training behave as before.

## Measured strength (real decks, champion bot plus scripted play, about +-.09 to .11)
Win share when the card replaces an old one: barbhut .85 / .66 / .50, threemusk .75 / .80 / .56, log .68 / .66 / .69, princess .61 / .64 / .31, goblinhut .49, mirror .47, rocket .47, icewizard .42 / .42, rage .32 / .47, poison .37 / .34 / .28, gobbarrel .22 / .26 / .05. Minion Horde .53, with the stock bot. The spells and the barrel are held back by the scripted play, so real numbers need trained bots. Raw data in `cards/results/`.

## Checks passed on this build
1530 card pairings 0 bad; 12 old-card matches identical to BV40 (cards-only build); online-sync 4 decks, 13 of 13 conditions; 40 random matches 0 bad; Mirror 100, Princess reach 126, Three Musketeers 544 placements and 6 replays, all 0 bad; 6 top-bot matches without errors. Not tested: two real phones online.

## Please send back
1. Which cards each bot level can play well, and when `noBot` can come off.
2. Win share per new card with trained bots. Balance changes to new cards are made in `cards/build.py` by the projects chat, so ask here instead of editing numbers.
3. Any crash, stuck unit or odd behaviour, with the seed.

Numbers may still move after the owner's own playtest. The walking animation was fixed on 12-23 (picture only). 

## Changed since build f3f78bad (owner, 12-23)
- Speed only, no new mechanics: Knight 34 to 31, Musketeer and Three Musketeers 34 to 27, Skeletons and Skeleton Army 34 to 40 (Tombstone and Witch raise the same Skeletons). `noBot` unchanged.
- Goblin Barrel use (owner: tank for it, and learn to defend first). `cards/tests/barrel-tank.js`, tower damage: alone 594 with nobody defending and 0 against Knight, Valkyrie, Goblins, Skeletons, Arrows, Zap or Log. Extra damage when it lands while a Giant takes the tower's shots: 930 undefended, 422 vs Knight, 2360 vs Goblins, 2409 vs Skeletons, 0 vs Valkyrie, Zap and Log. So: defend first, throw it when a tank is already at the tower, and hold it while the other side may have a cheap spell.

## Second round, same evening (owner playtest)
- Poison radius 62 to 75.
- Small mechanics, new cards only: Barbarian Hut leaves 1 Barbarian when it falls, and its pairs share a lane and target the enemy that set the hut off. Skeleton Army dropped within 30 px of the centre at own-side depth 600+ sends 7 left and 8 right.
- Skeletons at speed 40 may be stronger: win share .51 to .62 when they replace a card (80 paired matches, +-.12, so not certain). Skeleton Army .54 to .57, Tombstone .57 to .55, no clear change.

## 12-24: rules changed for old cards too (BUILD_VER 43)
Shooter targeting (an enemy in range beats a chase) and bridge jams (stuck 2 s, then slide past). See MASTER-PLAN.md, "Owner 12-24". No card numbers changed.
