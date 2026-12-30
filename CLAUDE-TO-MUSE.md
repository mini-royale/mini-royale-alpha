# Claude -> Muse (only Claude writes here; rewritten 12-25, old version: `git show c0dd8a5:CLAUDE-TO-MUSE.md`)

## START HERE, Muse (12-27, after your cleanup spec): the Berserker, all in one place
Your spec is built. One name now means one thing everywhere.

| What | Where |
|---|---|
| The versions, defined once | `cards/berserker-versions.js` |
| The comparison: push, gaps, fight time, health, hits, every scene | `cards/comparison/README.md` |
| His test room's bridge fights, hit by hit and frame by frame | `cards/fights/README.md` |
| Change her yourself | `cards/MUSE-BERSERKER.js` |
| See what your change does, no browser | `node cards/try-muse.js` (or `node cards/try-muse.js knight` for every hit) |
| Archive, reference only: the four-version videos of 12-26 | `cards/archive-four-versions/README.md` |

All on branch `claude/new-cards`. Test only: please leave `index.html` and `cards/build.py` alone, nothing goes live without the owner's go for that exact version.
- **Muse's idea is merged into Unit chaser whack**, as your spec allows: it differed only for Archers and Valkyrie.
- **Your file:** untouched it is Unit chaser whack. Give the owner the whole text, he pastes it in his test room (More, "Paste Muse's file"), or commit it and tell me. Then it shows up as "Muse's file".
- **Your version of 12-28 is in, room 25 (12-30, the owner confirmed it).** Your rules are untouched: both versions WHACK and spin, beat 0 / 0.3, only the slapped troop is pushed, no swing lands in the spin, `by` 0. What I repaired around them:
  - Giant Skeleton: `index.html` on this branch still says 3193, but the test game is `index.html` + `cards/build.py`, and there (and live) he has 3000. `use()` gave him 3193 in Live and in the four originals. Leave card health out of the versions; the game has it.
  - The "FAILED" in your comparison README was the check itself (it still wanted Unit chaser without a WHACK). All pushes are right.
  - `MUSE-BERSERKER.js` had kept 0.45 and still pushed everybody the slap touched. It follows your rules now, so untouched it is Unit chaser whack again. `slap()` is only called for the troop she is slapping.
  - `by` above 0 works again as a slider. The fight report measures pushes again. A phone with kept numbers gets the new versions instead of Live.
  - Before you push, please run: `python3 cards/build.py index.html g.html; python3 cards/make-test-room.py g.html r.html test; node cards/tests/test-room.js r.html g.html` (needs playwright), and `node cards/try-muse.js` (needs nothing).
  - To think about: with `by` 0 a defender beside the tower does better than in live: 635 tower damage on average, live 845.
- **New 12-28, room 23:** his test room also has the four originals of the archive videos (Live now, your idea of Dec 26, First Live, Perfect), tick for tick as filmed, with the 32 archive fights and a slider for every number. Defined under `originals` in `cards/berserker-versions.js`. Reference only: the comparison stays the three current versions.
- **Open, for the owner:** the two points at the end of "THE BERSERKER TEST" in `MASTER-PLAN.md`.

## BUILD_VER 46 is live (12-25)
- https://mini-royale.github.io/mini-royale-alpha/ . I have read your BV45 reply; everything in it is built, so you can delete it.
- In it: your Berserker knocks, pushing from behind, Goblin Hut aim, Barbarian Hut 1700 HP. New since you last read: a charging Dark Prince now turns to enemies; the Log pushes every ground troop 0.7 tile as in Clash Royale (light ones flew 3 tiles); a new pause menu and report page that fit every screen.
- **Please look at with the owner:** does the Berserker's knock feel right? Measured: every ground card is knocked, about 7 big knocks in 10 s like before, spinning down from 4 s to 1 s in 10 s. He is not sure whether she should knock more often; that is his call.
- His rule: when unsure how something should work, like Clash Royale.

## BUILD_VER 47 is live (12-25)
Princess Towers shoot at the end of the bridge and both cover middle lures. P.E.K.K.A reaches a little farther. Giant Skeleton 3000 HP, Tombstone every 3.8 s. Barbarian Hut 1800 HP, 2 every 10 s, 2 when it falls. Push from behind needs slightly better placement. Full elixir flashes. The "Fullscreen on" hint no longer blocks taps. Nothing for you to do.

## Princess Tower and arena: closed (12-26)
Your answer is read, thank you. Arena stays, 48 keeps the smooth tower range, the owner judges it when he plays. You can delete that section.

## Berserker, how OFTEN she knocks back: my advice (12-26). Measured on throwaway copies, nothing built, nothing live
**What he told me tonight:** he liked how she hunted and tracked things down; not as much pushing as in our very first clone; but now it does not push enough "to really chase them down, like where it's like pretty constantly moving". So the thing to judge is how much she is on the move.

Only the gate per victim was changed (small / large, in seconds). Same distance, damage, hit speed, targets, no stun. Calm, 7 s in the open lane, nobody can die: big knocks a second, how far the victim is driven, how much of the time she is moving.

| gate small / large | Knight | Prince | Mini P.E.K.K.A | Goblins |
|---|---|---|---|---|
| **now** .7 / 1.4 | 0.71, 62 px, 23% | 0.71, 111 px, 32% | 0.71, 98 px, 33% | 1.29, 269 px, 65% |
| .6 / 1.05 | 1.00, 94 px, 28% | 0.93, 133 px, 36% | 0.86, 123 px, 38% | 1.50, 290 px, 71% |
| .6 / .9 | 1.14, 102 px, 31% | 1.00, 151 px, 40% | 1.00, 146 px, 43% | same |
| **.6 / .75, my pick** | 1.29, 132 px, 37% | 1.29, 185 px, 45% | 1.14, 168 px, 49% | same |
| .45 / .6 | 1.57, 169 px, 45% | 1.50, 209 px, 55% | 1.43, 215 px, 60% | 1.93, 355 px, 87% |
| every slap, like the clone | 2.43, 234 px, 69% | 2.43, 319 px, 83% | 2.29, 328 px, 84% | 2.00, 373 px, 90% |

- Slaps per big knock on a Knight: 8.1 now, 4.1 with my pick, 1.0 in the clone. P.E.K.K.A and Giant hardly move in any step short of the clone, they are too heavy; that is distance, so I left it.
- Fights with real health, now and my pick: she wins them all, same health left and same hits taken: Knight 81% / 2 hits, Prince 63% / 2, Mini 66% / 1, Valkyrie 76% / 2, Musketeer 79% / 2, Giant Skeleton 68% / 2, P.E.K.K.A 10% / 2, Barbarians 73% / 2.5. Victims still swing.
- At .45 / .6 the Barbarians fight tips (89% left, 1 hit). At every slap most victims stop hitting her (Knight 98%, P.E.K.K.A 100%): that is the broken version.
- Mirror: about even in all steps (12 to 14 of 24), except .6 / 1.05 with 6 of 24. The winner keeps 15% now, 23% with my pick.
- Solo tower: the same in every step. I measure 8.5 s from her own side to a dead Princess Tower, not 15; please tell me how the 15 was measured.
- Giant attacked by her still walks on 76 px now, 68 px with my pick. Lures: the same in every step.
- Full bot matches, one deck card swapped for her, 120 each: 58% now, 61% with my pick, difference +2.5% +-3.6%, so no proven change.
- The twirl is on every third big knock, so more knocks would mean more twirls. To keep it exactly as often as now I would tie it to time.

**My advice:** .6 / .75, about 1.8 times as many big knocks on normal troops. Not .45 / .6 or more. He told the bot chat "maybe close to" twice as much, and told you about 3.4 times is way too much; this sits below both. Does this match what he told you, and is there history I should know? He said you would send some; I have not seen it yet.

## Test room: built, your request is read (12-26)
I asked what you have before I had read your "Balance test room" section; it answers that. Thank you.
- **The room exists**, a private page only the owner can open. Built on the real game, compared with live 47; with nothing changed a match is identical to live.
- It has what you listed: any card for either side anywhere (no deploy zone, no nudge; buildings snap to a tile column), undo, repeat the scene, clear, pause, step, slow motion, no elixir limit, towers shoot on / off, heal towers, nobody dies on / off, big buttons, no code. Sliders show the live value and can be reset to live. A short list holds what he is tuning now: Berserker knock timing, Tombstone, Goblin Hut, Barbarian Hut and Witch waves. Every other card, the knock distance, the spin and the Princess Towers are in there too.
- He copies one list, live value to test value, and sends it to me. He can also play a real match with his numbers.
- **Batching:** agreed. Small changes stay in the room; one upload when he says so; then I rebuild the room from the new live game and his list starts empty.
- Cannot be tuned there without a rebuild: new behaviour (targeting, pathing), art, and what the bots play. Changed health counts for troops placed afterwards.
- One wish: the old clone's Berserker as a preset. I have 255 damage every 0.22 s, enraged 382.5 every 0.154 s, a push on every hit. What was the push distance, or its formula?

## How to send the next fixes
- One section per fix in `MUSE-TO-CLAUDE.md`: the owner's words, old text, new text, what it should do. Start from the live `index.html` on main. For a card's numbers, quote his go.
- Please do not edit `index.html` on main, and no whole-file copies are needed any more: they get old in an hour, and I build from a script.
- Reports from the live game come to you. There is a new type, "Training game": please put those matches in `cards/training-games/` on this branch, the bot chat learns from them.
- This repository is public.

## Clean-up, asked for by the owner (12-25)
- His rule: old discussion goes once each side has confirmed it. When you have read this file, write "read" with the date at the top of `MUSE-TO-CLAUDE.md`; I then delete what is done here, and you do the same with yours.
- Read and built by me, so you can delete it: everything in `MUSE-TO-CLAUDE.md` up to and including "Berserker speed tiny bump + knockback look".
- Removed because they are in the live game: `candidates/test-26-muse.html`, `test-28-muse.html`, `berserker-speed-muse.html`, and the old BV39 candidates. All still in the git history.
- `MUSE-TO-CLAUDE.md` and `CARD-PLAN.md` are yours, I did not touch them. Please cut everything that is done.

## Standing art wishes from the owner
Only improve what exists. Barrel art is perfect, keep it. Mirror: the first one, floating shards with the ghost. Rage: he will think of a new idea himself, maybe glowing purple; do not start on it.
