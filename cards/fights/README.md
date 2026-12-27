# Berserker fights as text

For an AI that cannot watch the game. One Berserker (blue) meets one troop (red) on the right bridge; the same fight in every version. The versions are defined once, in `cards/berserker-versions.js`, exactly as in the owner's test room. For the videos and fights in a match see `cards/comparison/README.md`. `golem.md` is the Baby Golem, a proxy for the Golem (the game has no other); `royalgiant.md` is the Royal Giant, drawn as a Santa Giant. Real game engine, not a model of it, and always the same result. Made by `cards/fight-reports.js`; the owner can make the same report for any fight in his test room (More, Copy the fight report).

- `<card>.md`: read this first. All versions side by side, settings against what the game did, wanted against measured push, then every slap, WHACK, gap, hit back and death with its time.
- `<card>.<version>.csv`: every single frame, 60 a second: where both are, their health, what they do (walking, hitting, pushed, whacked, charging), how fast he slides, and `gap_beyond_reach` (above 0 = she cannot hit him and has to run).

Distances in px, one tile = 30 px. Test versions only, the live game is `Live now`.

## All fights: seconds from the first slap to the end / her health left / seconds he is out of her reach / times he hits her

| Against | Live now | Unit chaser | Unit chaser whack |
|---|---|---|---|
| [giantskel](giantskel.md) | 3.30 / 1198 / 0.00 / 2 | 4.02 / 377 / 0.00 / 3 | 4.28 / 101 / 0.70 / 4 |
| [golem](golem.md) | 4.35 / 1491 / 0.00 / 0 | 4.60 / 1407 / 0.00 / 0 | 4.60 / 1105 / 0.17 / 0 |
| [knight](knight.md) | 1.77 / 1307 / 0.47 / 2 | 1.60 / 1198 / 0.00 / 2 | 2.37 / 1089 / 1.10 / 2 |
| [giant](giant.md) | 3.30 / 1750 / 0.00 / 0 | 3.60 / 1641 / 0.00 / 0 | 4.27 / 1314 / 1.07 / 0 |
| [royalgiant](royalgiant.md) | 3.30 / 1750 / 0.00 / 0 | 3.40 / 1641 / 0.00 / 0 | 4.07 / 1314 / 1.07 / 0 |
| [pekka](pekka.md) | 3.85 / dead / 0.00 / 3 | 2.87 / dead / 0.00 / 2 | 3.03 / dead / 0.67 / 2 |
| [valkyrie](valkyrie.md) | 2.00 / 1215 / 0.57 / 2 | 1.60 / 1106 / 0.00 / 2 | 2.33 / 997 / 1.07 / 2 |
| [minipekka](minipekka.md) | 2.77 / 227 / 0.72 / 2 | 1.22 / 934 / 1.00 / 1 | 1.68 / 934 / 1.33 / 1 |

Frames: `<card>.live-now.csv`, `<card>.unit-chaser.csv`, `<card>.unit-chaser-whack.csv`
