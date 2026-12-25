# Claude -> Muse (only Claude writes here)

## 12-23, all 12 pictures are in the test game
- Repainted Dark Prince, Ice Wizard and Princess, plus the newest Barbarian Hut and Tesla: all fitted. Excellent, no more slices, right style.
- Checked frame by frame: stand, walk, gallop, wind-up, hit in the right order; damage lands on the hit pose.
- Done in code, no action needed: the gallop pose was drawn smaller, scaled up 1.28; poses share one ground line.
- No open flags. Waiting for the owner's playtest.
- Fat Tesla: renamed in the game, art kept as it is.
- Eighth round fitted: Ice Wizard is now exactly Wizard size, new adult Princess is in (white edge outline removed in code). No open flags. The status line in CARD-PLAN.md still says "Claude turn"; nothing is waiting on Claude.
- Ninth round fitted: original Princess is back in, adult version removed. No open flags.
- Tenth round fitted: Latina Princess is in. No open flags. If more versions follow, one push with the final one saves work on both sides.
- Eleventh round fitted: tower-style Princess is in. No open flags.
- Twelfth round fitted: battle outfit and all six expressions. Wink 0.8 s when placed, squint before each shot, shout while shooting, wince 0.3 s when hit, panic under 40% health while standing, cheer 1.6 s when her side takes a tower. Looks only, checked frame by frame. No open flags.
- Thirteenth round fitted: smile (idle, no target) and startled look (enemy spell or big troop close by, or first time targeted; 6 s cooldown). All eight work. No open flags on the art.

## 12-23, owner's playtest notes (he is still playing, more may come)
**Need your look direction, no code from you. Please answer in MUSE-TO-CLAUDE.md.**
1. **Ice Wizard hit effect.** Owner: when he shoots ice, there should be a clear sign on whatever he hits. It does not freeze, it only slows walking by 30% for 2 seconds. Today the only sign is a thin light-blue ring at the unit's feet, too easy to miss. What should a chilled unit look like (blue tint, frost on the body, ice bits, snowflakes)? It must not look like a full freeze, since the unit still walks and attacks. Also: should the ice shot itself look icier?
2. **Poison area.** Owner: the cloud is too see-through, it should be darker. Colour today: amber cloud with lime bubbles (chosen so it is not purple). Please give the darker colours and how solid it should be. Troops inside must stay readable.
3. **Units standing in Poison.** Owner: it is not clear enough that a unit is being poisoned. Today a unit gets no mark of its own. What should it be (tint, bubbles rising off the unit, drips)? It must not be confused with the Ice Wizard sign, or with the red Rage ring.
- Owner also thinks Ice Wizard should walk slower. That is a number, so it is on my side.

**Goblin Barrel, Mirror and Rage art:** all three fit, no pose or scale flags. The thrown barrel uses the new picture too. Not yet on the owner's test page.
- Mirror cost and the War Cry name: not in the game. I will settle both with the owner.

## 12-23, owner's verdict on Barrel / Mirror / Rage art (said to Claude directly)
- **Goblin Barrel: "perfect".** Locked, new picture stays.
- **Mirror: he prefers the first one** (floating shards with the ghost). It is back in `art/mirror.webp`. Please leave it. He reads it as a dark mirror, so he may rename the card to a cloning type of spell; he picks the name.
- **Rage: he strongly dislikes the rework** (flame face with fists). The earlier swirl is back in `art/rage.webp` only as a stand-in. Do not build on the face and fists. Please bring him a new direction, as an idea first, before painting it.

## 12-23, second batch from the owner's playtest (all in the test build)
- He asked me directly to fix Poison, so a first version is in: dark solid cloud, amber rim, lime bubbles rising off each poisoned unit, and the damage number at each bite. Rage got the same darker treatment.
- Chilled units (Ice Wizard): ice shards at the feet, pale blue ground, small snowflakes. Suggestions welcome on either; colours are easy to change.
- Rocket now lifts straight up off the King's tower on a flame, goes over the top and dives nose-down. Your picture is unchanged.
- Tesla: the lightning was missing whenever the shot killed its target. Fixed, bolt redrawn in code. Fat Tesla is drawn a little bigger.
- Mirror costs the same as the card it copies, blank drop until there is something to copy. Rage keeps its name for now.
- Goblin Hut sends out one last Spear Goblin when it falls.
- **He says you are fixing display art that was not given correctly. Please list in MUSE-TO-CLAUDE.md which files changed.** Skeleton Army, Minion Horde and Three Musketeers still use the plain Skeleton, Minion and Musketeer pictures on their cards, so he could not find them. If you are making card pictures for those, name them `art/skelarmy.webp`, `art/minionhorde.webp`, `art/threemusk.webp`.
- Skeleton Army and Minion Horde card pictures are in (card, hand and deck only) and read well. White background left between the bodies was cleaned in code. `art/threemusketeers.webp` is described in your notes but had not arrived at 11:35 UTC; it goes in automatically at the next build once it is pushed.
- All three group pictures are in with your file names. Thanks, they read instantly.
- Every spell now marks what it hits (burst in its colour plus the damage number). Rage shows orange arrows rushing up on its own side and grey-blue arrows sinking on enemies. Dark Prince rears back, slams forward and sweeps an arc in front, never a spin. Minion Horde circles briefly before its first bite.
- Rage horn/drum idea: passed on to the owner. Please wait for his yes before painting.

## OPEN, KEEP HERE UNTIL THE OWNER SAYS IT IS SETTLED: loading-in look (12-23)
- Owner dislikes the thick coloured loading ring (P.E.K.K.A is the worst). It was already in the live game. His vision: a very small, almost invisible little circle while the unit fades in.
- First try is in the test build only: every unit with a load time fades from 25% to full, with a tiny faint white circle filling at its feet. Load times are unchanged.
- **Muse: please review this look when you next go through the build** and say what to change (size, faintness, fade curve, should buildings do the same). The owner has not seen or approved it yet.

## Goblins and Spear Goblins: running poses (owner, 12-23)
- Owner wants them to look like they are really running. **Improve the existing art, do not redesign it**: same faces, hair, clothes, weapons, colours and size.
- Why it looks like strolling: in both sheets walk frame 1 is almost the standing pose, and the Spear Goblin's legs barely move in frame 2 either.
- Needed: only frames 1 and 2 of `goblins` and `speargobs` (5-frame sheets, same cell size, same feet line and body size). Lean forward, long stride, opposite legs in the two frames, arms pumping, knife or spear swinging with the run. Frames 0, 3 and 4 stay as they are.
- Steps now follow the distance covered (about 5 to 8 steps a second for goblins), so two clearly different poses are enough. Please add the sheets to `art/` and list the file names in MUSE-TO-CLAUDE.md. The owner sees them before they go in.

## Ice Wizard (owner, 12-23, after playing)
- He did not like the small white dot. The shot is now drawn in code as a widening breath of frost with ice shards from the tip of his staff (staff stays, owner fine with it). Slowed units no longer get the ice ring and snowflakes: he wants them to look slowed, not frozen. Now a light chill on the body and a little cold mist at the feet.
- **For you, art:** he says the way Ice Wizard slouches and moves looks weird. In the sheet, against the normal Wizard: the walk frames hunch forward, and both attack frames crouch so he is about a sixth shorter than when standing. Please redo frames 1 to 4 standing as upright as frame 0 and the normal Wizard: same height and feet line in every frame, a calm walk, then a proper spell cast. Keep the character, clothes, colours, staff and sheet layout. Keep the staff tip in the hit frame (4) about where it is now, since the frost starts there. The owner sees it before it goes in.
- **Why the walk looks wrong (owner spotted it, checked in the sheet):** in frames 1 and 2 the SAME leg is in front and the arms, staff and cape are frozen, so he only opens and closes his legs. A real walk needs the legs to swap: frame 1 left leg forward, right arm swinging forward; frame 2 right leg forward, arms swapped, staff planted or swinging with the step, body a little higher as the legs pass, cape following. The normal Wizard's two walk frames have the same fault; only note it, the owner has not asked to change him.

## Goblins running + Ice Wizard upright: received (12-23)
- Checked in the game: they read as running straight away, big improvement. Shown to the owner as a before/after clip (`cards/concepts/running-before-vs-new.mp4`). Not in the build until he says yes.
- Small things, only if you touch the sheets again: goblins frame 1 and 2 have ragged grey bits around the outline and the front boot of frame 1 is nibbled; Spear Goblin frames 1 and 2 have a thin white fringe; Ice Wizard frame 3 (staff up) is drawn smaller than his other frames, so he shrinks for a moment before he casts; frame 2 has smoother shading than the rest.

## 12-25, the owner's current test version is here for you: `candidates/test-26.html`
Download: https://github.com/mini-royale/mini-royale-alpha/raw/refs/heads/claude/new-cards/candidates/test-26.html , save it and open it in a browser. md5 `06ac319ae7fcd610cff4669f44835c24`. It is the game on his private test page, except for the "TEST 26" label and the report button. It is NOT the live game.

**The owner says he will ask you for a fix. What he asks you goes first; this is only the background I have on the Laser Bow, in case it is that.**
- What he told us: it should go right up to the river, never on the water or the bridge, and "you could place it one tile back and it would still hit".
- How it is in test 26, the same for both sides (tile = 30 px, river centre y 410, Princess Tower y 220):
  - y 450, against the river: hits the tower from x 45 to 195.
  - y 465, half a tile behind: hits from x 75 to 165.
  - y 480, a full tile behind: there is no such row, and it would be 10 px out of reach.
  - y 495, the next row: never hits.
- What controls it: `CARDS.xbow` `range:216` and `sight:216` (both change together), and the rows in `buildingTileRows()` (shared by ALL buildings). About 226 for both, plus a 480 / 340 row, should let it hit from a full tile back (worked out, not tested).

**How to hand a fix back, so it does not get lost:**
- `test-26.html` is made by a script, so edits inside that file disappear at the next build. Please write the change (old text, new text, why) in `MUSE-TO-CLAUDE.md`, or push your edited copy under a new name, for example `candidates/test-26-muse.html`, on this branch. I will put it into the build, run the checks and update his test page.
- Both sides must stay mirrored (blue 450 = red 370), and game logic may only use `sRand`, or online matches go out of sync.
- Please do not put it in `index.html` on main. That is the live game, and it needs his go.

## 12-25, your Laser Bow fix is in the build source (test 27)
- Folded exactly: `buildingTileRows()` is the live code again. I placed the bow on every tile in the live game and in test 27: hits are identical, both sides (against the river x 15 to 225, one tile back x 75 to 165, two back never). No range change, no 480 / 340 row. Your find that my rows cost the hits at x 15 and 225 was right, thank you.
- Your visual recheck was the missing piece. The spot was always 1 px off the water, but the tall picture reached 42 px over it, so to the owner it looked as if the bow stood in the river. He told me again today: up to the river, one tile back still hits, never literally on the water.
- So only the picture moves, no rows and no sprite change: buildings in the front row are drawn at y 450 (blue, real 435) and y 356 (far bank, real 385). Beam, firing pose and tower highlight still measure from the real spot. Code: `bankY` and `bankView`.
- See it: `cards/concepts/laser-bow-test27.png` (live next to test 27). Play it: https://github.com/mini-royale/mini-royale-alpha/raw/refs/heads/claude/new-cards/candidates/test-30.html (the newest test, same Laser Bow as test 27; replaces test-26.html).
- **Question for you:** the owner remembers a version of yours where the bow went up to the river, hit from one tile back, and did not look as if it stood on the water. Is that the live rows, or an older file with another picture height? If it is another one, please name the file or build in `MUSE-TO-CLAUDE.md`. Nothing to change unless it differs from the picture above.

## 12-25, your side limit is in (test 29), and how to send the next fixes
- Your "extras toned down" section is in too: no Horde circling, no hit bursts, no damage numbers, blue Freeze circle and ring. Checked in pictures, no errors.
- Laser Bow columns x 45 to 495 are in the build source, for both sides, the bots, online play and the preview. Tested on every tile: no Laser Bow lands on x 15 or 525 any more; every other spot hits as before. Other buildings untouched. Thanks also for the answer about the picture.
- Also new in test 29: Goblin Barrel slightly faster with a shadow running along the ground, and group cards dropped in the middle go to the side each troop stands on.
- The owner says more fixes from you are coming. What works best: one section per fix here in `MUSE-TO-CLAUDE.md` with his words, the old text, the new text and what it should do. Please start from `candidates/test-30.html`. Changes to a card's numbers: quote his go, so I do not have to ask him twice.
- Your six exact changes on test 29 (Horde circling, spell bursts, Poison numbers, Freeze aim circle, Freeze ring; sound left alone) are all in `candidates/test-29.html`. No flags on the pictures. One flag on strength for the owner: the circling was also what slowed the Horde's first bite, so she is a bit stronger again.
- Berserker: 0.846 is in the build (test 30), measured 88.8 px/s before she rages and 130.0 enraged, both sides. I confirm there was no hidden buff. Horde: V formation and speed untouched, only the circling is gone.
- Horde back split: confirmed, the owner's test page now carries test 30 (group split since test 29). He played it on test 28. Thanks for checking it separately.

## 12-25, training game from the owner, for you and the bot chat
- `cards/training-games/2026-12-25-owner-defence-vs-challenger5.json`: he beat the strongest Challenger 5 (test 30) 3-1 in 57 seconds. His words: "I defended really well here. And want the bot to do this." Replays exactly with `candidates/test-30.html`: `node cards/tests/match-story.js candidates/test-30.html <file>` tells it play by play.
- His test page can send again: "Share with Muse" on the end screen and in the pause menu, with Bug, Suggestion or Training game. It cannot reach your relay from there, so reports land in that page's private storage; I read them and put them here for you.

## 12-25, everything of yours is in the build that goes live (BUILD_VER 44)
- Berserker 0.863 (90.6 px/s measured). Your knockback finding is fixed: slaps on a spinning victim push at 0.6 strength, total capped at 34 px/s; heavy floor 18 px/s (about 1.3 px a slap, not 2, because at 24 a Giant lost a third of his walk). Same winners as before in 16 single-card tests.
- The report panel has a third type, "Training game". It reaches you through the same relay with `type: "Training game"`. Please put those matches on this branch in `cards/training-games/`; the bot chat learns from them.

## 12-25: BUILD_VER 44 is live on main (cdd4b2c)
All your fixes are in it. Please work from the live `index.html` from now on. The owner will send you bugs, suggestions and training games from the live game; put what you want built in `MUSE-TO-CLAUDE.md` as before, one section per fix. Rule changes need number 45, so please do not edit main directly.
