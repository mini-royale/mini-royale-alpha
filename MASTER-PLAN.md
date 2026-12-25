# Mini Royale master plan

Live game: `index.html` on main (BV40). Card work: branch `claude/new-cards`, in a separate test copy.
Nothing ships without the owner's explicit go for that exact version.

## Who does what
- RULE (owner 12-23): never change an existing card without asking the owner first. `cards/tests/old-cards.js` checks this.
- Owner: picks and approves. Muse: card vision, animation directions and art. The shared discussion is `CARD-PLAN.md`; Claude makes no animation or art choices of its own (owner 12-23).
- Projects chat (this branch): stats, code, effects, sounds, tests. Bot chat: retrains once, after approval.

## Status (12-23)
- [x] All 15 cards built with placeholder art: `cards/build.py` applies them to a base file; output `candidates/new-cards-test.html` (based on BV40 a471e68, BUILD_VER 41). NOT live.
- [x] Muse's candidate fixes: already in BV40, nothing left to merge. Bots at normal elixir: already in BV40.
- [x] Pocket far edge moved to y 270 (was 225, or 260 with both towers down). King reach ends at 261.
- [x] Draft sound cues: Miner dig/pop-out, Berserker enrage, Prince charge, Pump elixir, King waking, Inferno ramp. Need the owner's ear.
- [ ] Owner approves or changes the numbers below. [ ] Muse art batch. [ ] Bot retrain. [ ] Owner go, ship.
- Held for the owner: Laser Bow numbers. Not built: three-target Inferno, Survival/Gauntlet, Test Mode extras. Never: Draft Mode.

## Measured 12-23 (test copy)
- Goblin Barrel alone on a tower: 693 (7 hits). Pocket depth: 116 px = 3.9 tiles (was 5.4).
- Rage, 5 big pushes x 4 defences, avg tower damage: none 1883, +2 elixir of Goblins 2781, +35% buff only 2774, +30/-20 3147. Raising it further adds little on attack but a lot on defence.
- `value.js` compares every card alone (attack and defence), `rage.js` the Rage options. Bots were not used: they do not know the cards.

## Proposed answers to the open card questions (owner approves)
| Card | Elixir | Proposal |
|---|---|---|
| Skeleton Army | 3 | 15 normal Skeletons |
| Minion Horde | 5 | 6 normal Minions |
| Three Musketeers | 9 | 3 normal Musketeers, split 1/2 when placed in the centre |
| Goblin Hut | 4 | 1000 HP, 30s, 1 Spear Goblin per 2.5s only while an enemy troop is within 170; none on death |
| Barbarian Hut | 6 | 1500 HP, 30s, 2 Barbarians per 8s, same rule, ground enemies only |
| Fat Tesla | 4 | 1150 HP, 230 dmg per 1.1s, range 110, air+ground, hides when nobody is within 150 |
| Rocket | 6 | 1484, 495 to towers, radius 38, slow flight |
| Goblin Barrel | 3 | 3 Goblins anywhere, 0.7-1.5s flight, 0.5s to climb out (594 on an undefended tower, was 693) |
| Rage (rename open) | 2 | owner idea 12-23: own side +30%, enemies inside -20%, move and attack, radius 75, 6s, no damage |
| Mirror | last card -1 | replays your last card, minimum 1 |
| Dark Prince | 4 | 1000 HP + 240 shield, 190 dmg; half-circle swing in front only, bigger and 2.2x when charged (owner: distinct from Valkyrie) |
| Poison | 4 | 75/s for 8s, 30/s to towers, radius 62 (Fireball 46), no slow |
| Ice Wizard | 3 | 688 HP, 90 dmg per 1.7s, slows walking 30% for 2s |
| Princess | 3 | 261 HP, 140 dmg per 3s (outranges the Princess tower), range 175, small splash |
| The Log | 2 | 200, 40 to towers, rolls 200 forward, small push, ground only |

Existing card change (owner 12-23): Valkyrie 1571 -> 1540 HP, 221 -> 213 dmg (reach 30 -> 36 = CR 2 tiles at ~18 px per tile). Animation untouched. Cliffs: under 1537 HP she dies one Barbarian hit sooner, under 212 dmg she needs a 4th spin to kill Barbarians.

## Left before shipping
Done: cards, plan, all 12 pictures fitted. Left: owner playtests and locks the numbers -> bot chat retrains -> two-phone online test -> owner go.

## Win-rate test 12-23 (3520 matches, champion bot on both sides, one card swapped in, +-0.075)
New: Dark Prince .61, Minion Horde .60, Skeleton Army .51, Fat Tesla .50, Barbarian Hut .48 (rarely played), Ice Wizard .41, Goblin Hut .35, Princess .32. Old for scale: Mini P.E.K.K.A .71, Barbarians .65, Knight .59, Valkyrie .56, Tombstone .52, Prince .51, Wizard .39.
Not measured: Rocket, Poison and Three Musketeers (this bot almost never played them), Rage, Mirror, Goblin Barrel, Log (no bot logic). No number changes proposed; re-check Princess, Goblin Hut and Ice Wizard after the bots are trained. Data: `cards/results/`.

## Found in the live game, owner decides
- Walking units flash their standing pose on every drawn frame that has no game step in between (`flicker.js`: live 7 of 175 frames on a 60 Hz test screen, always exactly those frames). On 120 Hz phones that should be about every second frame. Fix is display only: keep the walking pose for about 0.1 s.

Known limits: all new cards are kept out of automatic bot decks (`noBot`) until the bot chat retrains; bots have no logic at all for Rage, Mirror, Goblin Barrel or Log.
Tests: `node cards/tests/<name>.js` (pairs, random-matches, online-sync, parity, duels, pocket). Parity needs `build.py --cards-only`.

## Tests every batch must pass
- Matches without new cards: identical to BV40 on the same seeds.
- Each new card against every existing card, from both sides: no crash, no stuck unit.
- Many full matches; same seed replays to the same result; snapshot/restore mid-match gives the same result.
- Real browser at phone size, screenshots checked.

## Checklist: every place a card touches
Line numbers are BV40 and will move. Search for the name instead.

Every card
- [ ] `CARDS` (568): stats, flags, description. This also puts it in `POOL` (607), so it appears in the
      deck builder, Shuffle and the archetype deck buttons. `internal:true` hides spawn-only units.
- [ ] `CHAR_MAP` (1023): art strip. With no art, the drawn fallback `switch(key)` (about 1214) needs a case.
- [ ] `BUILD_VER` (1529): new number at ship time, so old and new versions cannot join the same online match.
- [ ] Fixed deck lists (`AI_DECKS` 694, `CHLG_DECKS` 916): leave alone, the bot chat owns them.

Troops
- [ ] `ANIM` (1061): frame count and kind (`troop` or `fly`); `frameForUnit` (1065) if the frame order differs.
- [ ] `MASS` (3726): weight for pushing. Missing = 3. Prefer a mass already in `MF85` (3728).
- [ ] `DRAW_R` (4600): drawn size. `bodyR` in `CARDS` is the real collision size.
- [ ] `MR_ATK` (8336) attack sound; `MR_DEATH` / `MR_DEATH_SMALL` (8373) death sound.
- [ ] `formationOffsets` (2464): only 5 distinct spots, so a 6th unit lands on top of the 1st.
- [ ] `FLING_SMALL` (3566) for tiny swarm units.

Splash troops (easy to miss: these go by card name, not by a flag)
- [ ] Ranged splash: name list that creates the `tsplash` shot (4059).
- [ ] Same card in the "tower damage lands on arrival" list (4069), or towers are hit twice.
- [ ] Self-centred splash: Valkyrie/Berserker name checks (4056).
- [ ] Shot drawing by `fromKey` (5148).

Ranged, no splash: `ranged:true` fires an arrow; other shot types are chosen by name (4070-4071).

Buildings
- [ ] `building:true`, `lifetime`; `buildingFootR` (2581); `ANIM` kind; `MR_DEATH_BLDG` (8375).

Spells
- [ ] `ALL_SPELLS` (630); `castSpell` (2301): instant by default, travelling spells need their own branch.
- [ ] `applySpellHit` (2346): damage, stun, freeze, reset and knock work from flags. Colour is by name.
- [ ] `mrSfxSpell` (8425); aim circle colour (5576).

Spawners and death effects (all from flags)
- [ ] `spawnKey` + `spawnCd` (repeat), `deathSpawnCount`, `splitKey`, `deathBomb`, `deathDmg`.
- [ ] `mrSfxSpawn` (8403) is silent unless the card name is listed.

Brand-new abilities
- [ ] New timers live on the unit as plain numbers: `serUnit` (6781) then copies them by itself, but they
      must be set in `deployUnit` (2522) and added to `stateHash` (1559).
- [ ] New lists on the match `S` must be added to `snapState` AND `restoreState`, and to `stateHash` (1559).
- [ ] Random only through `sRand`. Mirror any up/down offset for the red side.
- [ ] Check the effect on towers, buildings, flyers and burrowed Miners.

## Overnight work, started 12-23 (owner: audit, compare with the version before the changes, balance, then hand to the bot chat)
Rules for tonight: no upload of the test page and no ship. Walking and walking speed wait for the owner's answer. Existing cards' numbers need his yes.

### Compared with the live game (BV40, before any of this work)
- 20 full matches with old cards: identical, move for move (`parity.js`, card code in, pocket and Valkyrie changes out).
- 31 old units filmed for 36 frames each: same positions, health and poses. Only Valkyrie differs, by her approved health.
- 1530 card pairings: 0 bad. Online-sync rig: 4 decks, 13 of 13 conditions each.
- Known quirks that are also in the live game: Goblins knocked slightly past the edge, 16 to 34 px crowd hops.

**Differences that are meant to be there:** 15 new cards; Valkyrie 1540 HP, 213 damage, splash 36; pocket depth 270/550; unit drawing sizes (P.E.K.K.A, Santa Giant, Giant Skeleton, Balloon smaller, Giant and Baby Golem bigger); units fade in with a tiny circle; every spell marks its hits with the damage; units change colour under Rage, chill and Poison; bot deck screen (random shown, lock, same deck again); "New" filter.

### Fixed tonight
- Three Musketeers: the third one was blocked 4 px out of range and never fired at towers. Now 544 placements, 0 stuck, all with normal Musketeer range.
- Tesla lightning missing on killing shots. Minion Horde circles 0.6 s before the first bite on a target (win rate .60 to .53, 180 matches, +-.07).

### Open for the owner
- Walking (owner approved 12-23, in the test copy): steps follow the distance covered, bigger bodies take longer strides, at most 9 steps a second, slow and Rage change the step rate, and the standing pose no longer flashes. Looks only. Clip: `cards/concepts/walk-now-vs-fixed.mp4`. Test: `cards/tests/walk-steps.js`.
- Laser Bow and all buildings: sideways limits never changed (BV22 to now). The front row moved one tile toward the river between BV30 and BV34, so it is in the live game.
- Princess is weak with the stock bot (.30, splash 46 gives .33, inside the noise).

### Owner answers (12-23)
- Placement stays exactly as it is, Laser Bow and front row included. Do not touch.
- Mirror's name: likes Shadow Copy / Echo, wants to refine it later. Rage picture: horn/drum is not it, he will think of something. Do not ask again.
- No card is called too strong or too weak without data from bots that really play it. Three Musketeers: my .56 to .80 came from one deck with scripted saving (280 matches); the bot chat has 50% but hardly any plays (stock bot 0.1 plays a match). So strength is unknown. No number changes until trained bots use it.
- Goblins: 1.5x Knight speed here, 2x in Clash Royale; their walk pictures are nearly the standing pose. Running poses offered, not decided. Speed unchanged.

### Before the bot chat starts
Balance run on this build finished and read, new-card numbers settled, then send: commit, card keys and numbers, which cards bots may use.

### Speeds against Clash Royale (checked on its wiki 12-23, idea only, owner decides)
Their values: slow 45, medium 60, fast 90, very fast 120. Our number divided by theirs: Giant .44, Golem .44, Goblins .43, Hog .47, Miner .44, Mini P.E.K.K.A .49, Skeletons .38, Balloon .33, Minions .58, Baby Dragon .56, the whole Knight group (34) .57, Prince and Dark Prince .73.
So Hog, Goblins and Giant agree with each other. The odd ones are the 34 group and the Princes (too quick), Skeletons and Balloon (too slow). Clip: `cards/concepts/speed-now-vs-idea.mp4` (Knight and Musketeer 27, Skeletons 40, Goblins 54). Nothing changed. A speed change affects bot training, so tell the bot chat first.
This chat's part is making bots able to use the cards; another chat trains strength (owner 12-23).

### Speed changes approved by the owner (12-23), in the test copy
Knight 34 to 31, Musketeer (and Three Musketeers) 34 to 31, Skeletons (and Skeleton Army) 34 to 40. Giant, Hog, Goblins, Prince, Dark Prince and Balloon unchanged; he will look at the last three later. All checks passed. Effect on win rates still being measured. Test page version 16 has this.

### Flagged for later (owner, 12-23)
- Rage look: he now thinks a glowing purple might be better than the current orange-red. Other visual ideas also open. Try them later, on his word; nothing changed. When it is tried, change the area, unit tint, arrows and card picture together, and keep Poison clearly different (he wanted Poison not purple).

### Owner playtest round, 12-23 evening (in the test copy)
- Musketeer and Three Musketeers speed 27 (he found 31 still fast). Knight stays 31.
- Ice Wizard: frost spray from the staff instead of a dot; slowed units look chilled, not frozen. New walk and upright cast poses: note left for Muse (same leg is in front in both walk frames).
- Rage: one small set of down arrows for the group, not one per enemy.
- Poison radius 62 to 75 (same as Rage and Freeze).
- Barbarian Hut: one Barbarian when it falls, pairs stay in one lane and go for the enemy that set the hut off. 1500 HP kept (he does not find it strong).
- Skeleton Army: dropped near the centre behind the Princess Towers it splits 7/8. Other groups keep the one-lane rule.
- Sound: restarts after a phone call or app switch on iPhones. Not tested on a real iPhone.
- Deck glitch: only found in Test Mode (leaving the deck screen keeps the old match) and after a refresh where the browser blocks saving. The button now says "Keep old match".

### Waiting for his yes (both also in the live game)
- Musketeer takes 2 tower hits (36%) before her first shot. Range 105 to 125 makes it 1. All other mid-range shooters except the Witch are hit first too.
- A shooter chasing a troop out of range ignores an enemy already in range (dragon beside him, first shot after 3+ s). Fix would touch all existing shooters and the bots' training.
- Bot deck (passed on by the bot chat, 12-23): the bot picks its own deck by default. One checkbox, "Keep this bot deck every match", off by default and saved with the deck. An edited or shuffled deck plays the next match only. Champion pool and Challenger's single best deck come from the bot chat. In the branch, not yet on the test page (17).
- Ice Wizard: he already slows 2 to 3 of a group per hit, the marks just ran together. Every slowed enemy now turns clearly blue. Splash unchanged (34 instead of 26 made almost no difference).
- Raged Skeleton Army "all disappeared" (owner): alive, but hidden under an arrow on every Skeleton and a heavy red tint. Now one small set of arrows per group and a lighter tint. A splash hit also really does clear a bunched army (Valkyrie took 9 in one swing). In the branch, not on the test page (17).
- Baby Dragon "launched at my tower": no lurch in 16 full matches (`cards/tests/lurch.js`, half-second peak 1.12x his speed). He is simply quick: 50, against Knight 31 now. In Clash Royale scale he would be about 40 to 45. Waiting for the owner.

### Test page (from version 18)
- Made with `cards/make-test-page.py`: the build plus a footer label ("TEST 18 · commit") and "Copy this match" in the pause menu and on the end screen, instead of the mail report, which cannot open there. Test page only, never the game.
- A copied match replays exactly: `node cards/tests/replay-copied.js <same build> <text file>`.
- **Before shipping:** BUILD_VER must get a fresh number. It has stayed 41 through all test builds, so two different test builds would be let into one online match.
- Test page is version 18 = commit 656ecc3 (candidate md5 875c128d1203641a1b10668d5c2b15ec), updated 12-23 21:35 UTC. Muse's goblin run and Ice Wizard sheets are not in it.

## Owner 12-24 (through the bot chat): one Rematch button, prepare the release, "fix everything"; goblins knocked outside the arena stay (funny)
- One Rematch button. It follows the checkbox: ticked = same bot deck, not ticked = the bot picks again.
- BUILD_VER 42. `cards/tests/version-guard.js` fails if rules change under the same number; 40 and 41 are locked in `cards/rules-by-version.json`. `cards/check-all.sh` runs it first, then every check. At release: `version-guard.js <build> --release`.
- **Old cards change here, 1:** shooters walking after something out of range now shoot the nearest enemy troop already in range, over the river too. Ignored for 1 s or more in 10 matches: 8 before, 0 after. Dragon beside a chasing Wizard, Musketeer, Ice Wizard: 3.0 to 3.5 s before, 0.4 to 0.5 s after. Win shares (50 paired matches per card, about +-.11): no clear change, Giant .50 to .62 is the biggest.
- **Old cards change here, 2:** bridge jams. Two tanks head-on could block each other for 36 s; after 2 s stuck they now slide past, and melee units stuck on a bridge walk straight at their target. Longest standstill with real health: Giant 36.3 to 4.9 s, Golem 24.4 to 6.9 s, P.E.K.K.A 37.2 to 9.0 s.
- Musketeer still takes 2 tower hits before her first shot: that is her range (105; 125 makes it 1). A number, so it waits for the owner.
- P.E.K.K.A's walk: the bot chat is making it.
- **Old cards change here, 3:** spawn impact (the shove when a card lands on an enemy; the owner keeps the rule) is now 30 px at most per played card, as the rule always said. Group cards used to add up, 64 px at worst. The shove is drawn as a 0.17 s glide instead of a hop. Ground cards never move fliers (`air.js`, 840 checks), which the owner wants kept.
- P.E.K.K.A walks with 7 poses made by the bot chat from her own sheet (`cards/art-in-use/pekka7.webp`). The owner has the bot chat's clip.
- Owner: Knight, Musketeer, Skeletons and Valkyrie changes are settled. Do not ask again.
- Test page is version 19 = commit f0f1742 (candidate md5 d11d0272a0b190114f796927b25bfad3), updated 12-24 01:31 UTC after the bot chat's audit passed. Not in it: Muse's goblin run and Ice Wizard sheets, the Champion and Challenger decks. Musketeer's range stays unless the owner brings it up.

## Owner 12-24, playing version 19
- "Why on earth can [Laser Bow] be placed on the bridge?" His copied match replayed exactly: the bot's Laser Bow stood at 105,385, on the bridge end, and took his Princess Tower. Also in the live game: the front building row was 465 / 375 until BV31, blue moved to 435 in BV32, red to 385 in BV35. **Old buildings change here, 4:** the front row is now 465 / 355 for all buildings, the same for both sides. Laser Bow and Mortar still reach the Princess Tower from the lane, but no longer from x 195. This replaces the earlier note to leave placement alone.
- "I like the idea of being able to copy [a] match", and the report should go to Muse as it already does. Both are now in the game itself: pause menu and end screen. On the test page the report copies instead, because nothing can be sent from there.
- Watch a copied match: `cards/tests/film-copied.js`.
- **Every match changes here, 5: Princess Tower reach** (owner: "it hits it after the bridge", like Clash Royale, but still hit a Hog lured into the middle). Forward reach 190 (middle of the river, from BV40) to 166 (their own bank); sideways reach 214 kept. Troops lose their first health at depth 444 to 462 instead of 421 to 442 (bridge = 386 to 434). Hog and Giant lured to the middle: every lure still shot, by the same number of towers (`cards/tests/tower-reach.js`). Musketeer now takes 1 tower hit before her first shot, not 2, with her range unchanged. Strength of cards that attack over the bridge not measured yet.
- Laser Bow taking an undefended tower is intended (owner).
- Laser Bow left to right: the limits never changed, but building tiles sit at x 105 and 135 while the lane centre is 118, so no building can stand in the exact middle of a lane (13 px off). Same in live. Asked the owner? No, only told him.
- Rocket flight (owner: speed does not scale with distance): was 330 px/s with a 0.9 s minimum and 2.0 s maximum, so everything within about 300 px took equally long. Now 0.35 s take-off plus 430 px/s at every distance: own side 0.70 s, Princess Tower 1.55 (was 1.56), enemy King 1.75 (was 1.83).
- Giant Skeleton: speed 34 to 27 (owner: "should not be fast"; the number is mine, same as Musketeer). His hit is now a real whack: bomb up before the hit, down on the target's head as the damage lands, bonk star. All his poses are drawn the same size (picture 4 was about a quarter bigger than his walk). Owner likes the bomb landing on the head. Clip: `cards/concepts/giant-skeleton-whack.mp4`.
- Princess Tower goals, in his words' sense: not on the bridge, yes for middle lures. Both hold; there is no contradiction.
- The bot chat's walk-around patch is merged since version 23 (owner: "go ahead and add any updates needed").

### Version 23, BUILD_VER 43 (12-24)
- From the bot chat: stuck units walk around each other, stuck melee units fight on the bridge edge, Baby Dragon hovers steadily, Champion draws from its 5 strongest decks, Challenger its best deck 75% and a near-equal one 25%, Master half from the strong 5.
- Giant Skeleton: first hit is a whack too (he lifts the bomb on his last steps; a very quick version if somebody is dropped on him). When he dies the bomb slips out of his hands, thuds and bounces, and he topples over. Pictures only; the 3 s fuse, its countdown ring and the damage are unchanged. Clips: `cards/concepts/giant-skeleton-whack.mp4` (before the first-hit change), `giant-skeleton-death.mp4`.
- A second tank behind the first at a tower still gets its hits (30 of 30 cases, on average after 11 s, same as in version 22).

### Version 24, BUILD_VER 43 (12-24, owner's messages the same morning)
- **Champion and Challenger learn which decks beat this player** (owner: "learns what beats that player", "replacing a card or two", "if it starts winning ... other stuff"). Remembered on the device (`mrl-botlearn-v1`), deck choice only. After two wins in a row the bot tries something else half the time (a strong deck with 1 or 2 cards swapped for the same kind and cost, or a deck it has played least); otherwise Challenger plays its best deck so far and Champion leans to its best ones. Counts real matches over 30 s only: not Test Mode, codes, or a deck the player set. Berserker stays Challenger only.
- `bot-decks.json` beside the game = the strong decks, strongest first. A new list changes the bots without a new game version. Bad or missing file = decks built in. It must go to main together with the game at shipping; every later change to it on main needs the owner's OK too.
- Measured: if the player is equally weak to every deck it costs about 1 point; if decks differ by 10 / 20 points (sd), it wins about 3 / 11 to 14 points more after 50 matches (`learn-theory.js`, simulated win chances, not matches). Real bot matches, Champion only, stopped early: learning .546 (163), old .493 (138), changed decks .419 (43); noise about .08 (.15 for changed decks), so nothing proven there.
- Possible later: practice matches on the device against the player's own deck, about 3 s each on this server at full strength; phone not measured.
- **Front building row 450 / 370** (owner: "right up next to the river, not on top"): 435 / 385 in live hung over the water, 465 / 355 in versions 20 to 23 was too far. The row behind it (465 / 355) still exists. Buildings at the far bank are drawn 14 px further back, because the picture hangs lower than its spot. Picture: `cards/concepts/laser-bow-river.png`.
- Barbarian Hut (owner's match, version 23): the pair chose the nearest enemy, two Skeletons across the river, while a Mini P.E.K.K.A walked past just out of sight. An enemy already on the hut's side now comes first, and both Barbarians keep to him. 1512 passers: met 1000 before, 1074 now (`hut-passer.js`).
- Mini P.E.K.K.A's speed never changed: 66 px a second in live and here. Prince and Dark Prince move the same, walking and charging.
- Version 25 = version 24 plus the bot chat's walks for Goblins, Spear Goblins and Ice Wizard and the soft frost shot (`cards/walk_art.py`, picture only). Owner in the bot chat, 12-24 04:46 UTC: "Your walk in the frost looks pretty good."
- Version 25 audited by the bot chat on the identical file (md5 f0432bc4), no fault. Its 1,200 matches, build 42 against version 25, change in win share of the side holding the deck: Hog -2.6 (+-5.8), Giant +0.3 (+-5.6), Laser Bow / Mortar +0.2 (+-5.1), Balloon +0.8 (+-6.7), Royal Giant -8.3 (+-9.9), Barbarian Hut +6.6 (+-9.8). All inside the noise; watch Royal Giant if it comes up again.

### Version 26 (12-25): version 25 plus the bot chat's new Challenger 5 (R7)
- Same cards and rules as version 25 (5cec8fe842a25089). The bot chat's brain code and one new seat. Its numbers: about 65% against the live Challenger, bot against bot. File md5 06ac319ae7fcd610cff4669f44835c24, rebuilt here from its recipe and identical. Recipe, at commit 985173e of `claude/a3-claude-line`, in `training/claude-line`: `python3 fixes/mkcards.py <version 25 candidate> e.html`, then `node tools/mk_seat.js e.html out.html chlg 4 runs/r7.json "Challenger Lv5 — R7"`. `candidates/new-cards-test.html` here is still version 25, without the new brain.
- Owner in the bot chat, 12-25 04:44 UTC: "That sounds fine, but I want to make sure [Laser Bow] is closer to the original intention ... you could place it one tile back and it would still hit".
- Laser Bow reach, both sides alike: against the river (450) hits a Princess Tower from x 45 to 195; the next row (465) from x 75 to 165; the row after that (495) never. A full tile back from the river spot (480) would be 10 px out of reach (260 px to the tower, reach 250), so if he means that, range has to go from 216 to about 226. His call, not changed.

### Version 27 (12-25): Laser Bow and all building rows back to the live spots
- Muse's fix, asked for by the owner, folded into `cards/build.py`: rows 435 / 385 against the river, 465 / 355 one tile back still hits, 495 never. Hits identical to live on every tile, both sides. Replaces the 450 / 370 row of versions 24 to 26 and the 465 / 355 front row of 20 to 23. The range question is closed: 216 stays.
- Why it looked wrong: the spot was off the water, the picture reached 42 px over it. The front row is now drawn at 450 / 356. Picture only (`bankY`). Pictures: `cards/concepts/laser-bow-test27.png`.
- `candidates/new-cards-test.html` = this build without the new brain; `candidates/test-27.html` = the same plus Challenger 5 R7 (recipe under version 26), which is what the test page shows. Rules 5505405711d83e19.

### Version 28 (12-25): version 27 with Challenger 5 = R8 (bot chat)
- No card or rule change (5505405711d83e19). Recipe as under version 26, but at commit 5fba3be with `runs/r8.json` and label "Challenger Lv5 — R8". Rebuilt here, identical: md5 7a385d556315bb4fb478466c4de06c11, kept as `candidates/test-28.html` (replaces test-27.html). R8 beats R7 about 56% (bot chat's number, bot against bot).
- Owner's go, typed in the bot chat 12-25 04:48: "go ahead and upload test", "with everything inlcuding fixes and bots strongest". Test page only, not live.

### Version 29 (12-25, owner played 28)
- **Goblin Barrel** "ever so slightly faster": 220 px a second, was 200; shortest flight 1.1 s, longest 2.75 s. King to Princess Tower 2.34 s, was 2.57. Its shadow now runs along the ground under it, growing as it comes down ("just like Clash Royale"); the old fixed dot on the landing spot is gone. Shadow is picture only.
- **Group cards in the middle, old cards change here, 6:** every body takes the lane of the side it lands on; exact-centre bodies even out the two groups. Before, the whole card took one lane (nearest enemy's, else left). `middle-drop.js`: 17% of 7,728 bodies crossed over, now 0. Barbarians in the centre go 3 / 2, Skeleton Army 7 / 8. The old Skeleton Army and Three Musketeers special splits are covered by it. Huts, Witch and Tombstone troops keep their own rules.
- `candidates/test-29.html` = this build plus R8 (recipe under version 28), md5 1bb91f668dbbf21f4c63b6f36fe05666. Clip: `cards/concepts/barrel-and-middle.mp4`.
- **Laser Bow one tile in from the edges, old card changes here, 7** (Muse, quoting the owner after version 27): columns x 45 to 495, was 15 to 525. Laser Bow only. Muse left open: edge columns for other buildings, and the front spots x 225 / 315. Not changed without the owner.
- Muse 12-25: no older Laser Bow version exists; the live rows are the ones the owner remembers, and the picture-only move is right.
- Also in version 29, **from Muse, quoting the owner** (`MUSE-TO-CLAUDE.md`, "extras toned down"): Minion Horde no longer circles before biting (`HORDE_CIRCLE` 0, was 0.6); no hit bursts and no damage numbers on any spell, Poison keeps its bubbles; Freeze aims with a blue circle and its ring stays visible. Note: the circling was the balance fix that took the Horde from a .60 to a .53 win rate (180 matches, +-.07), so watch her strength.
- **Goblin Hut and Barbarian Hut range** 185, was 170 (owner: "very slightly larger range buff"). They notice a Knight at 198 px, was 182 (`hut-range.js`).
- Rage does no damage (`rage-damage.js`, `rage-army.js`). His match (version 28, tick 8836): the bot's Berserker stood where his Skeleton Army landed and killed all 15 in 0.63 s; none got a swing in. Without the Rage it takes about 1 s, without her 14 live. Her card is the live one, not changed: 134 damage every 0.14 s to everything around, with knockback, 81 HP skeletons. Tools: `who-killed.js`, `versus-berserker.js`.
- Lanes of **single** troops, checked and left alone (owner felt a Dark Prince placed barely in one lane, near the King, ran to the other; he may be wrong, and he does not mind a troop chasing something and staying there). 5,000 drops around the own King: 0 wrong (`king-drops.js`). With own huts or troops in the way: 16 of 3,840, all dropped on top of a hut that nudged them over the line (`king-drops-crowded.js`). An exact centre tap (270) goes left. After a kill just across the centre a troop goes on in the new lane (`lane-audit.js`); a fix was tried and taken out, not wanted. Next step if he sees it again: his copied match.
- Does a dropped card pull an attacker off the tower? (`pull-off-tower.js`, answer for the owner, nothing changed.) Skeleton Army within about 60 px: yes, at once, because landing on somebody shoves him and a shoved troop picks its target again. Further off: he leaves only when the skeletons reach him, 0.5 to 1.7 s. The Berserker is the same, but from 100 px on she kills them before they touch her and stays on the tower.

### Version 30 (12-25): version 29 plus one change
- **Berserker 10% slower before she rages, old card changes here, 8:** 88.8 px a second, was 98.7 (measured, both sides); enraged 130 as before. Owner through Muse: "it runs too fast when it's not in enraged mode ... it just doesn't feel like enough to react to". No accidental buff was found: live and versions up to 29 are the same. The 10% is Muse's number, for him to try.
- `candidates/test-30.html` = this build plus R8, md5 c8a21bf95d895f35714e3950756af97b (replaces test-29.html).
- Goblin Hut "sometimes doesn't spawn when it should" (owner, on version 28, range 170): the hut always sends one within 0.1 s of an enemy coming into range and then every 2.5 s (`hut-spawns.js`). In his match enemies stood 170 to 185 px away for 2.3 s and 2.7 s, just outside. Range 185 (version 29) covers that. Still outside at 185: Princess from most spots, and ranged troops at a tower when the hut stands far back (285,615: Musketeer 214, Wizard 207, Baby Dragon 198) or on the other side (`hut-lane-cover.js`). His call if he wants more.

### Test page 31 (12-25): the same game as version 30, plus "Share with Muse"
- The owner wants to send bugs, suggestions and training games from the test page. `make-test-page.py` now saves each report to the page's private storage (artifact db, collection `reports`: type, note, build, at, match, status). Claude reads it with db_list, passes it on in `CLAUDE-TO-MUSE.md` and `cards/training-games/`, then sets status to "passed on". This branch is public: leave private details out. No storage = it copies, as before. Test: `cards/tests/report-send.js`. The real game still sends to Muse itself.
- First training game: he beat R8 3-1 in 57 s (Skeleton Army, Minion Horde on the raged Berserker, Freeze on the bot's tower).

### Going live as BUILD_VER 44 (owner's go, typed 12-25: "once you've gotten these major fixes laid out, you can upload the game to GitHub", then "go ahead and fix all that before GitHub")
- Before the upload: the bot's race limit (Berserker / Rage without elixir left), from the bot chat; Berserker 90.6 px a second before she rages (factor 0.863, was 0.846 for one test; owner through Muse: "the smallest tiny bump").
- **Berserker knockback, old card changes here, 9** (Muse's finding; owner 12-25: "make sure Muse gets their fixes in"): every slap pushes, also on a victim still spinning; heavy troops at least 1.3 px a slap; never faster than 35 px/s, so nobody is locked. Slaps without a push 17-59% before, about 0-19% now, the rest are victims already flying (`berserker-push.js`). Sixteen cards against her end the same as before, Barbarians slightly better.
- Build base: `cards/build.py` starts from the old live file (BV40, md5 7b532f22). After the upload it stays available as `git show fe9d34b:index.html`.
- FLAG for later (owner 12-25, wants to play first): Berserker launches Knight-size troops (mass 4 to 6) twice as far and hunts them, "knock it and chase for those bigger things too". Tried in one-on-one fights: 0.7 -> 1.5 tiles, fights 0.3-0.4 s longer, her health left the same; 3x and 4x scatter Barbarians (fight 2.3 -> 5.6 / 11.9 s). One factor in `fling()`: `power * 3.6 * mfF`. Not tested with towers or in full matches. How she hunts today is right for him (`berserker-chase.js`).
- **LIVE since 12-25: BUILD_VER 44, main cdd4b2c**, index.html md5 98b4a16e80daaf94a07986713172c004 = `candidates/new-cards-test.html` (e45429e, rules f06f1b7a83c59bec, now locked) plus R8 (brain 5fba3be), with `bot-decks.json`. Any rule change from here needs number 45. Old live file: `git show fe9d34b:index.html` (also the build base). To go back: put that file on main again.
- Next update (owner: "the non-bot changes can go ahead and ship ... I'll have another list of changes that you can add with the bot"): the bot's race limit RA {l:4, e:5}; 86 matches here against R8: .477 +-.106, so unproven either way, more matches needed. Also flagged: the bigger Berserker launch.
