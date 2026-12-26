# Mini Royale master plan (rewritten 12-25; the long version with every measurement: `git show c0dd8a5:MASTER-PLAN.md`)

**Live: BUILD_VER 47** (12-25), main 84a6208, https://mini-royale.github.io/mini-royale-alpha/ , index.html md5 fed5aea1ede0f7715051208b2600d1c8. Base = `candidates/new-cards-test.html`, rules d907734491112ecc, with R8b (368f249). Live before: 46 = main c122dfd.
Back to the old game: put `git show fe9d34b:index.html` (BV40) on main.

## Who does what
- Owner: director. Picks, approves, plays. Muse: art, card vision, finds bugs with the owner. Projects chat (branch `claude/new-cards`): build, cards, numbers, tests, uploads. Bot chat (`claude/a3-claude-line`): bot brains, strength, audits.
- Owner 12-25: when uncertain how something should work, make it work like Clash Royale; flag mechanics you are unsure about. Funny jank is fine, breaking the game is not. A troop that is hitting something stays on it unless it is bumped or moved.
- Nothing goes on main without the owner's go for that version. No change to an existing card without his yes. Berserker only in Challenger decks. Game logic uses `sRand` only; both sides stay mirrored. Ground cards never push air.
- Notes: Muse writes `MUSE-TO-CLAUDE.md`, Claude writes `CLAUDE-TO-MUSE.md`. This repository is public: no private details. Rule (owner 12-25): old discussion is deleted once the other side has confirmed it; settled facts go into this file, the rest stays in the git history.

## How the game is built
1. `python3 cards/build.py index.html out.html` on THIS branch. Here `index.html` is the old BV40 file on purpose: it is the base every edit is applied to. Do not replace it with the live one.
2. Bot brain, on `claude/a3-claude-line` at the commit the bot chat names, in `training/claude-line`: `python3 fixes/mkcards.py out.html e.html`, then `node tools/mk_seat.js e.html ship.html chlg 4 runs/<bot>.json "<label>"`. Live 47 = commit 368f249, runs/r8b.json, "Challenger Lv5 — R8b" (R8 + race limit; a habit fix, not proven stronger: +.004 +-.014).
3. Checks: `bash cards/check-all.sh ship.html <folder>` (about 4 min; some tank waits, Goblins outside the arena and crowd hops are normal), `cards/tests/live-page.js` (two phones, reports, old version refused), `bot-deck.js`, `learn.js`, `all-seats.js`.
4. Number: 44 to 47 are locked. The next rule change is 48 (`BUILD_VER` in build.py); `version-guard.js <file> --accept` while testing, `--release` when it ships. Ship `index.html` and `bot-decks.json` together.
5. Private test page: `cards/make-test-page.py <build> <out> <test number> <commit>`. Do not update it while he plays. Reports sent there are in its storage, collection `reports`.
- **His test room** (12-26, private page "Mini Royale test room", compared with the LIVE game): a dev mode for balancing EVERY card, never built around one, opens empty (his words). `python3 cards/make-test-room.py <build> <out> "<label>"`, controls `cards/test-room.js`, checks `cards/tests/test-room.js <room> <build>`. Set up (time stands still: tap to place, tap a troop to light it up, drag, copy, flip, remove, full / half / endless health) and Play. Batching, his rule: small number changes collect there ("MY CHANGES", pasted into the chat), one upload when he says so, then rebuild the room from the new live game. Without the trained Challenger brain.
- [ ] His thought, only a switch in the room so far: a troop knocked into a tower slides off along its edge ("Slide off towers when pushed").
- His copied matches: `match-story.js` (play by play), `who-killed.js`, `replay-copied.js`, `film-copied.js`. Use the exact build named in "v". Training games: `cards/training-games/` (the first one needs `git show c0dd8a5:candidates/test-30.html`).
- Adding a card: checklist in the long version, "every place a card touches".

## Numbers in the live game that differ from BV40
- Knight speed 31, Musketeer and Three Musketeers 27, Skeletons and Army 40, Giant Skeleton 27. Valkyrie 1540 HP, 213 damage, splash 36. Berserker 90.6 px/s before she rages (enraged 130), every slap pushes.
- Goblin Barrel 220 px/s with a ground shadow. Rocket 0.35 s + 430 px/s. Poison radius 75. Rage own +35%, enemies -25%, no damage. Ice Wizard slows walking and attacks 30% for 2 s, splash 26. Huts notice enemies at 185. Barbarian Hut 1800 HP, 2 every 10 s, 2 when it falls, defends its own side first, pair stays together. Minion Horde bites at once.
- Groups dropped in the middle: each troop takes the side it lands on. Shove from a landing card 30 px at most. Princess Tower forward reach 178, sideways 245. Pocket edge 270 / 550. Buildings: rows as in BV40, front row only drawn off the water (`bankY`). Laser Bow x 45 to 495, range 216, one tile back still hits.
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
- [ ] **BUILD_VER 48, test copy only. The owner 12-26: do not push anything until he says so; let the bot train on 47.** Rules now 6c48bc691caa02a1. Princess Towers hit where they do in Clash Royale: nothing on the bridge (first shot when a troop steps off, 434), round towards the middle, one smooth curve (his remark: the first shape looked inconsistent), in the exact middle both start at 458. Confirmed in sources: 7.5 tiles range, 18 x 32 grid. NOT confirmed: where the first shot falls on the bridge (one guide says from halfway across), the top of the middle, Baby Dragon at the river. Those rest on his own knowledge and mine. Middle lures from row 495 down still draw both. A Hog on a Cannon in the front row (465) in the middle is shot by one tower or nobody. `tower-reach.js`, `tower-edge.js`.
- [x] **47 is live.** All asked for by the owner 12-25:
  - Princess Towers: forward 166 to 178 (shoot at the end of the bridge, not on it), sideways 214 to 245: every middle lure with a cannon on x 255 / 285, rows 465 to 525, draws both towers (`tower-reach.js`, `tower-edge.js`). Fixes the Witch on the edge, and the Baby Dragon at the bank burning a Cannon unshot.
  - Hut troops: first target is somebody in range (always was), after that their own eyesight. Keeping them on the hut's range was built and taken out: "you shouldn't have it run after something if it's not in the eyesight". They go out on the side of the enemy, every one over that side's bridge (`hut-side.js`).
  - P.E.K.K.A reach 16 to 24 (gap like the Knight's; 26 would make her beat a calm Berserker 8 of 8). Giant Skeleton 3193 to 3000 HP. Tombstone wave 3.5 to 3.8 s. Push from behind within 13 px, was 15.
  - Full elixir: bar and number flash from normal to gold and back, about once a second.
  - Checks clean. `giant-jam.js` now shows 39.7 s for two P.E.K.K.As a side (18 cases, was 11 and 8.3 s): that test never lets anybody die. With real health the rear one waits 6.5 s at most (was 5.1). Caused by her reach, any value from 20 up.
- Barbarian Hut in 47: 1800 HP, 2 every 10 s (was 8), 2 when it falls (was 1): 8 in its life, was 9; never more than the Goblin Hut (13). Pushes of two cards shut down (`hut-shutdown.js`): 63% before, 77% with 2 on death at 8 s, 68% as shipped; Inferno Tower 55%, Goblin Hut 7%. 120 bot matches each: .458 before, .442 now, difference -.017 +-.061. If too strong: his order is a slightly longer spawn time.
- [ ] **Next: the big bot training run** (bot chat), on the 47 rules, nothing shipped from it: Challenger first, Champion a bit harder, Master a spread of average human strength, Easy and Medium unchanged (settings identical in 40, 44, 46). Save every real gain.
- [ ] Prince and Witch, his match: he kept the tower because it was nearer than she was (76 against 114 px). Clash Royale does the same. Unchanged.
- [ ] Balance suggestions, waiting for him, nothing changed (`value.js`, tower damage undefended / let through when defending): Wizard 5 (702 / 539) is worse than Witch 5 (1728 / 112) both ways. Barbarians 5 do 5030 undefended, a Prince 2534. Speeds of the riders 50, Clash Royale about 40 to 45.
- [ ] Bot chat's line-up proposal for Master 1 to Challenger 5: needs the owner's yes.
- [ ] Owner is thinking about how troops pushed against or into the river should behave. Fine as it is while they get out again. Do not change it before he says so.
- Goblin Hut and the Mini P.E.K.K.A in the other lane (his case, `hut-mini.js`, hut x 255, lane 422): 44 sent 0 of 12 at him, 46 sends 4 of 12, 30 hits. The rest not traced. Noticed at 192 px beside and behind the tower, not at 200.
- [ ] FLAG (owner): Barbarian Hut's first wave sooner than 0.6 s, maybe later, he thinks it may be too strong. Also open: 2 Barbarians when it falls (`hut-options.js`: own tower damage 1283 to 1068, counter damage 1280 to 1852).
- [ ] To watch: Royal Giant weaker? Barbarian Hut stronger? (changes inside the noise). Giant walks 18% slower while the Berserker hits him, over 40% when she rages.

## Saved ideas, 12-26 (owner: "make sure all the other ideas in game are saved")
Nothing here is live. GitHub and the main game wait until his Berserker is settled.
- **Agreed, in BUILD_VER 48 (test build and his test room), goes live together with the Berserker on his word:** Princess Tower reach as one smooth curve, nothing shot on the bridge; Tombstone waves 4.0 s (3.5 at first, 3.8 live; 4 Skeletons on death stay); Barbarians 598 HP (636 live), a Mini P.E.K.K.A kills one in one hit, also the hut's; a troop knocked into a tower glances off and slides round it (`tower-glance.js`: Knight dead centre 23 -> 94 px, both sides the same). Rules 6c48bc691caa02a1, check-all clean.
- **Berserker, the current idea (Muse, liked by the owner):** 1750 HP, 179 damage, 5 slaps a second (0.199 s), same damage a second as live. Push a slap = 72 px / weight, no cap: Knight 12, Giant Skeleton 7, Giant / Golem / P.E.K.K.A 4; one rule, no exceptions (owner). Every 4th slap x1.85 with the spin. She follows her knock so he can hit back. `python3 cards/tests/hit-speed-berserker.py <live build> <out> 72 1.85 1.5 1 179 .199`
- **His benchmarks for her:** P.E.K.K.A up front stops her before the tower, too close to the tower she gets a few hits in (`pekka-benchmark.js`); nobody defends, she wins in about 15 s, barely (`solo-win.js`); a Golem or Giant with backup still works (`tank-push.js`); dead center strong, off-center weak (`off-center.js`); Giant Skeleton defends her well (`hits-back.js`); Golem at most slowly back to the bridge (`golem-push.js`).
- **Berserker, kept for later:** the weight of troops behind a tank counts against the push (his idea: 72 / (tank + backup)), so a stronger push could bring a lone Golem back to the bridge; Giant 8 / Golem 6 px (matches the first nerf's pushing speed, but a Golem push only gets 1.0 tile); 4 slaps a second, 223 damage, so each 0.24 s claw finishes; a tank gets used to the slaps; tanks only slowed.
- **Brainstorm, nothing built (owner 12-26): heavies should feel heavy, Golem a bit heavier than the Giant, a knockback resistance per card that he can tune.** Clash Royale's characters.csv: Golem 20, Giant / P.E.K.K.A / Giant Skeleton / Royal Giant 18 (ours 18 / 18 / 18 / 10 / 12); IgnorePushback on Giant, Golem, P.E.K.K.A, Giant Skeleton, Royal Giant, Prince, Dark Prince, Lava Hound, Sparky, Bowler, Mega Knight, not on Balloon or Baby Dragon. Idea: push = 72 / weight x (1 - resistance). Golem at ~2.2 px a slap: Golem + Mini P.E.K.K.A gets 3.7 tiles (1.3 at 4 px, live 4.8). Watch: the Giant Skeleton must stay a good answer to her. Owner: it should count against every knock, not only hers; but the Berserker comes first, and once she is done she must not change again. So any resistance added later has to leave her agreed push distances as they are, or be decided before she is final.
- **Dropped by him:** the softer version, the damage-a-second cut with 1850 HP, old card numbers in the test room.
- **Decided 12-26, leave as it is:** Barbarian Hut first wave; troops knocked into the river (they wade to the nearest bridge, up to 2.3 s, and walk on).

## Waiting for the owner, on his word only
Rage in glowing purple, and its picture. Mirror's name (likes Shadow Copy / Echo). Speeds of Prince, Dark Prince, Balloon, Baby Dragon (about 40 to 45 would match Clash Royale, now 50). Musketeer takes 2 tower hits before her first shot in the old game, 1 now.

## Never tested
Real iPhone, two real phones online, real relay to Muse from the live page. The bots against people other than the owner.
