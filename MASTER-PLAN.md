# Mini Royale master plan (rewritten 12-25; the long version with every measurement: `git show c0dd8a5:MASTER-PLAN.md`)

**Live: BUILD_VER 44** (`candidates/new-cards-test.html` on this branch is already 45; the live base is at e45429e), main cdd4b2c (files cleaned up after, game unchanged), https://mini-royale.github.io/mini-royale-alpha/ , index.html md5 98b4a16e80daaf94a07986713172c004.
Back to the old game: put `git show fe9d34b:index.html` (BV40) on main.

## Who does what
- Owner: director. Picks, approves, plays. Muse: art, card vision, finds bugs with the owner. Projects chat (branch `claude/new-cards`): build, cards, numbers, tests, uploads. Bot chat (`claude/a3-claude-line`): bot brains, strength, audits.
- Nothing goes on main without the owner's go for that version. No change to an existing card without his yes. Berserker only in Challenger decks. Game logic uses `sRand` only; both sides stay mirrored. Ground cards never push air.
- Notes: Muse writes `MUSE-TO-CLAUDE.md`, Claude writes `CLAUDE-TO-MUSE.md`. This repository is public: no private details. Rule (owner 12-25): old discussion is deleted once the other side has confirmed it; settled facts go into this file, the rest stays in the git history.

## How the game is built
1. `python3 cards/build.py index.html out.html` on THIS branch. Here `index.html` is the old BV40 file on purpose: it is the base every edit is applied to. Do not replace it with the live one.
2. Bot brain, on `claude/a3-claude-line` at the commit the bot chat names, in `training/claude-line`: `python3 fixes/mkcards.py out.html e.html`, then `node tools/mk_seat.js e.html ship.html chlg 4 runs/<bot>.json "<label>"`. Live 44 = commit 5fba3be, runs/r8.json, "Challenger Lv5 — R8", on `candidates/new-cards-test.html` (fcf542b3).
3. Checks: `bash cards/check-all.sh ship.html <folder>` (about 4 min; some tank waits, Goblins outside the arena and crowd hops are normal), `cards/tests/live-page.js` (two phones, reports, old version refused), `bot-deck.js`, `learn.js`, `all-seats.js`.
4. Number: 44 is locked. The next rule change is 45 (`BUILD_VER` in build.py); `version-guard.js <file> --accept` while testing, `--release` when it ships. Ship `index.html` and `bot-decks.json` together.
5. Private test page: `cards/make-test-page.py <build> <out> <test number> <commit>`. Do not update it while he plays. Reports sent there are in its storage, collection `reports`.
- His copied matches: `match-story.js` (play by play), `who-killed.js`, `replay-copied.js`, `film-copied.js`. Use the exact build named in "v". Training games: `cards/training-games/` (the first one needs `git show c0dd8a5:candidates/test-30.html`).
- Adding a card: checklist in the long version, "every place a card touches".

## Numbers in the live game that differ from BV40
- Knight speed 31, Musketeer and Three Musketeers 27, Skeletons and Army 40, Giant Skeleton 27. Valkyrie 1540 HP, 213 damage, splash 36. Berserker 90.6 px/s before she rages (enraged 130), every slap pushes.
- Goblin Barrel 220 px/s with a ground shadow. Rocket 0.35 s + 430 px/s. Poison radius 75. Rage own +35%, enemies -25%, no damage. Ice Wizard slows walking and attacks 30% for 2 s, splash 26. Huts notice enemies at 185. Barbarian Hut 1500 HP, one Barbarian when it falls, defends its own side first, pair stays together. Minion Horde bites at once.
- Groups dropped in the middle: each troop takes the side it lands on. Shove from a landing card 30 px at most. Princess Tower forward reach 166, sideways 214. Pocket edge 270 / 550. Buildings: rows as in BV40, front row only drawn off the water (`bankY`). Laser Bow x 45 to 495, range 216, one tile back still hits.
- Shooters hit an enemy already in range; stuck tanks slide past after 2 s; stuck enemies walk around each other.
- Champion and Challenger learn on the device which decks beat this player; `bot-decks.json` holds the strong decks.

## Settled, do not ask again
Knight, Musketeer, Skeletons, Valkyrie numbers. Laser Bow spots, range, and that it takes an undefended tower. Goblins knocked out of the arena stay. A troop that chases something may go on in the new lane. Berserker: big launch now and then, small pushes between, hunts only in range. Never: Draft Mode.

## Next update
- [ ] **BUILD_VER 45, ready, waits for his go.** Rules 6ef199e8bf972717, `candidates/new-cards-test.html` md5 b1187a8cd2adeae2ba8538557fa1262d; with R8 (5fba3be) md5 033c5f67d80c841187e8607af4e86764.
  - Push from behind (broke in BV26/27): within 15 px of the line he stays and pushes, 8 of 8; at 18 px he runs past. Live: Prince 0 of 8 even dead centre. Front gains min(25%, .375 x rear/front mass). `push-offset.js`, clip `cards/concepts/push-behind.mp4`.
  - Berserker: big knock is a straight push without stun, mass 4 to 6 fly 1.5x, every third one twirls (picture). Knocked troops keep their attack clock and land a due swing in reach; she herself does not. `berserker-meets.js`, hits landed on her when calm: Prince, Knight, Valkyrie, Dark Prince, P.E.K.K.A 2, was 1. She still wins every one of these fights, with less health left (Prince 46%, was 65%; P.E.K.K.A 10%, was 55%).
  - Goblin Hut troops go for the enemy that set it off: 86%, was 50% (`hut-aim.js`). Barbarian Hut 1700 HP, was 1500.
- [ ] Bot: race limit, no Berserker or Rage that leaves it empty (gene PROP.rc, l 4 e 5). 86 matches against R8: .477 +-.106, unproven; the bot chat tests it.
- [ ] Bot chat's line-up proposal for Master 1 to Challenger 5: needs the owner's yes.
- [ ] FLAG (owner): Barbarian Hut's first wave sooner than 0.6 s, maybe later, he thinks it may be too strong. Also open: 2 Barbarians when it falls (`hut-options.js`: own tower damage 1283 to 1068, counter damage 1280 to 1852).
- [ ] To watch: Royal Giant weaker? Barbarian Hut stronger? (changes inside the noise). Giant walks 18% slower while the Berserker hits him, over 40% when she rages.

## Waiting for the owner, on his word only
Rage in glowing purple, and its picture. Mirror's name (likes Shadow Copy / Echo). Speeds of Prince, Dark Prince, Balloon, Baby Dragon (about 40 to 45 would match Clash Royale, now 50). Musketeer takes 2 tower hits before her first shot in the old game, 1 now.

## Never tested
Real iPhone, two real phones online, real relay to Muse from the live page. The bots against people other than the owner.
