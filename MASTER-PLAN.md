# Mini Royale master plan (rewritten 12-25; the long version with every measurement: `git show c0dd8a5:MASTER-PLAN.md`)

**Live: BUILD_VER 46** (12-25), main c122dfd, https://mini-royale.github.io/mini-royale-alpha/ , index.html md5 673f39f569ef144cab2f7517b316439b. Base = `candidates/new-cards-test.html` at c25372b (md5 077deaacf90a4ef52545df2713eaecca, rules c1a933e4a02bda80). 45 (main b6040bb) was live for about an hour: 44 + the Dark Prince line.
Back to the old game: put `git show fe9d34b:index.html` (BV40) on main.

## Who does what
- Owner: director. Picks, approves, plays. Muse: art, card vision, finds bugs with the owner. Projects chat (branch `claude/new-cards`): build, cards, numbers, tests, uploads. Bot chat (`claude/a3-claude-line`): bot brains, strength, audits.
- Owner 12-25: when uncertain how something should work, make it work like Clash Royale; flag mechanics you are unsure about. Funny jank is fine, breaking the game is not. A troop that is hitting something stays on it unless it is bumped or moved.
- Nothing goes on main without the owner's go for that version. No change to an existing card without his yes. Berserker only in Challenger decks. Game logic uses `sRand` only; both sides stay mirrored. Ground cards never push air.
- Notes: Muse writes `MUSE-TO-CLAUDE.md`, Claude writes `CLAUDE-TO-MUSE.md`. This repository is public: no private details. Rule (owner 12-25): old discussion is deleted once the other side has confirmed it; settled facts go into this file, the rest stays in the git history.

## How the game is built
1. `python3 cards/build.py index.html out.html` on THIS branch. Here `index.html` is the old BV40 file on purpose: it is the base every edit is applied to. Do not replace it with the live one.
2. Bot brain, on `claude/a3-claude-line` at the commit the bot chat names, in `training/claude-line`: `python3 fixes/mkcards.py out.html e.html`, then `node tools/mk_seat.js e.html ship.html chlg 4 runs/<bot>.json "<label>"`. Live 46 = commit 368f249, runs/r8b.json, "Challenger Lv5 — R8b" (R8 + race limit; a habit fix, not proven stronger: +.004 +-.014).
3. Checks: `bash cards/check-all.sh ship.html <folder>` (about 4 min; some tank waits, Goblins outside the arena and crowd hops are normal), `cards/tests/live-page.js` (two phones, reports, old version refused), `bot-deck.js`, `learn.js`, `all-seats.js`.
4. Number: 44, 45 and 46 are locked. The next rule change is 47 (`BUILD_VER` in build.py); `version-guard.js <file> --accept` while testing, `--release` when it ships. Ship `index.html` and `bot-decks.json` together.
5. Private test page: `cards/make-test-page.py <build> <out> <test number> <commit>`. Do not update it while he plays. Reports sent there are in its storage, collection `reports`.
- His copied matches: `match-story.js` (play by play), `who-killed.js`, `replay-copied.js`, `film-copied.js`. Use the exact build named in "v". Training games: `cards/training-games/` (the first one needs `git show c0dd8a5:candidates/test-30.html`).
- Adding a card: checklist in the long version, "every place a card touches".

## Numbers in the live game that differ from BV40
- Knight speed 31, Musketeer and Three Musketeers 27, Skeletons and Army 40, Giant Skeleton 27. Valkyrie 1540 HP, 213 damage, splash 36. Berserker 90.6 px/s before she rages (enraged 130), every slap pushes.
- Goblin Barrel 220 px/s with a ground shadow. Rocket 0.35 s + 430 px/s. Poison radius 75. Rage own +35%, enemies -25%, no damage. Ice Wizard slows walking and attacks 30% for 2 s, splash 26. Huts notice enemies at 185. Barbarian Hut 1700 HP, one Barbarian when it falls, defends its own side first, pair stays together. Minion Horde bites at once.
- Groups dropped in the middle: each troop takes the side it lands on. Shove from a landing card 30 px at most. Princess Tower forward reach 166, sideways 214. Pocket edge 270 / 550. Buildings: rows as in BV40, front row only drawn off the water (`bankY`). Laser Bow x 45 to 495, range 216, one tile back still hits.
- Shooters hit an enemy already in range; stuck tanks slide past after 2 s; stuck enemies walk around each other.
- Champion and Challenger learn on the device which decks beat this player; `bot-decks.json` holds the strong decks.

## Settled, do not ask again
Knight, Musketeer, Skeletons, Valkyrie numbers. Laser Bow spots, range, and that it takes an undefended tower. Goblins knocked out of the arena stay. A troop that chases something may go on in the new lane. Berserker: big launch now and then, small pushes between, hunts only in range. Never: Draft Mode.

## Next update
- [x] **46 is live.** New against 44:
  - Push from behind: within 15 px of the line he stays and pushes, from 18 px he runs past (`push-offset.js`). Berserker: straight knocks, no stun, twirl on every third big knock; every ground card is knocked, about 7 big ones in 10 s as before, spinning 4 s down to 1 s (`knock-all.js`, `berserker-meets.js`). Knocked troops land a due hit in reach.
  - Goblin Hut troops go for the attacker 86%, was 50% (`hut-aim.js`). Barbarian Hut 1700 HP.
  - Charging Dark Prince turns to enemies (was: Wizard ignored 48 of 48, another Dark Prince 6 of 48; now 0) (`charge-commit.js`).
  - Log pushes every ground troop 21 px = 0.7 tile, was 13 to 92 px by weight, and no longer adds up (`log-push.js`).
  - Raging Berserker at the water's edge now hits the building beside her. A troop between wall, river and building walks back out.
  - Pause menu over the whole screen, two buttons a row, report on its own page; end screen fits sideways; the report button never locks and never opens the mail app during play (`menu-taps.js`, `menu-shots.js`).
- Audits, 12-25: `ignore-audit.js` (every troop on every troop: only an underground Miner and a target already being hit are left alone), `hit-audit.js`, `spell-audit.js`, `audit.js` (72 matches, 354,000 frames, no one stands still).
- [ ] **BUILD_VER 47, test copy only, waits for his go.** `candidates/new-cards-test.html`, rules a927a5c5c423972b. All asked for by the owner 12-25:
  - Princess Towers: forward 166 to 178 (shoot at the end of the bridge, not on it), sideways 214 to 245: every middle lure with a cannon on x 255 / 285, rows 465 to 525, draws both towers (`tower-reach.js`, `tower-edge.js`). Fixes the Witch on the edge, and the Baby Dragon at the bank burning a Cannon unshot.
  - Hut troops: first target in range 1236 of 1236 and 1200 of 1200, and they no longer walk off to the tower while somebody is in range (`hut-inrange.js`).
  - P.E.K.K.A reach 16 to 24 (gap like the Knight's; 26 would make her beat a calm Berserker 8 of 8). Giant Skeleton 3193 to 3000 HP. Tombstone wave 3.5 to 3.8 s. Barbarian Hut 1700 to 1800 HP. Push from behind within 13 px, was 15.
  - Full elixir: bar and number flash from normal to gold and back, about once a second.
  - Checks clean. `giant-jam.js` now shows 39.7 s for two P.E.K.K.As a side (18 cases, was 11 and 8.3 s): that test never lets anybody die. With real health the rear one waits 6.5 s at most (was 5.1). Caused by her reach, any value from 20 up.
- Barbarian Hut: he keeps 2 every 8 s, 1800 HP, nothing else; do not overtune. 12 s waves with 2 on death: dropped by him. Goblin Hut sends 13 in its life, Barbarian Hut 9. Defending against 18 single attackers (`huts-defend.js`, tower damage let through): no card 2516, Goblin Hut 571, Barbarian Hut 105 on the ground; both 0 against air. 1700 or 1800 HP made no difference there. Never make its rhythm faster.
- [ ] **Next: the big bot training run** (bot chat), on the 46 rules, nothing shipped from it: Challenger first, Champion a bit harder, Master a spread of average human strength, Easy and Medium unchanged (settings identical in 40, 44, 46). Save every real gain.
- [ ] Prince and Witch, his match: he kept the tower because it was nearer than she was (76 against 114 px). Clash Royale does the same. Unchanged.
- [ ] Balance suggestions, waiting for him, nothing changed (`value.js`, tower damage undefended / let through when defending): Wizard 5 (702 / 539) is worse than Witch 5 (1728 / 112) both ways. Barbarians 5 do 5030 undefended, a Prince 2534. Speeds of the riders 50, Clash Royale about 40 to 45.
- [ ] Bot chat's line-up proposal for Master 1 to Challenger 5: needs the owner's yes.
- [ ] Owner is thinking about how troops pushed against or into the river should behave. Fine as it is while they get out again. Do not change it before he says so.
- Goblin Hut and the Mini P.E.K.K.A in the other lane (his case, `hut-mini.js`, hut x 255, lane 422): 44 sent 0 of 12 at him, 46 sends 4 of 12, 30 hits. The rest not traced. Noticed at 192 px beside and behind the tower, not at 200.
- [ ] FLAG (owner): Barbarian Hut's first wave sooner than 0.6 s, maybe later, he thinks it may be too strong. Also open: 2 Barbarians when it falls (`hut-options.js`: own tower damage 1283 to 1068, counter damage 1280 to 1852).
- [ ] To watch: Royal Giant weaker? Barbarian Hut stronger? (changes inside the noise). Giant walks 18% slower while the Berserker hits him, over 40% when she rages.

## Waiting for the owner, on his word only
Rage in glowing purple, and its picture. Mirror's name (likes Shadow Copy / Echo). Speeds of Prince, Dark Prince, Balloon, Baby Dragon (about 40 to 45 would match Clash Royale, now 50). Musketeer takes 2 tower hits before her first shot in the old game, 1 now.

## Never tested
Real iPhone, two real phones online, real relay to Muse from the live page. The bots against people other than the owner.
