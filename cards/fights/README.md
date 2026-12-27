# Berserker fights as text

For an AI that cannot watch the game. One Berserker (blue) meets one troop (red) on the right bridge; the same fight in every version. Real game engine, not a model of it, and always the same result. Made by `cards/fight-reports.js`; the owner can make the same report for any fight in his test room (More, Copy the fight report).

- `<card>.md`: read this first. All versions side by side, settings against what the game did, wanted against measured push, then every slap, WHACK, gap, hit back and death with its time.
- `<card>.<version>.csv`: every single frame, 60 a second: where both are, their health, what they do (walking, hitting, pushed, whacked, charging), how fast he slides, and `gap_beyond_reach` (above 0 = she cannot hit him and has to run).

Distances in px, one tile = 30 px. Test versions only, the live game is `Live now`.

## All fights: seconds from the first slap to the end / her health left / seconds he is out of her reach / times he hits her

| Against | Live now | Muse's idea | Unit chaser | Unit chaser whack |
|---|---|---|---|---|
| [giantskel](giantskel.md) | 3.30 / 1198 / 0.00 / 2 | 4.02 / 377 / 0.00 / 3 | 4.02 / 377 / 0.00 / 3 | 4.25 / 101 / 0.60 / 4 |
| [golem](golem.md) | 4.35 / 1491 / 0.00 / 0 | 4.60 / 1491 / 0.00 / 0 | 4.60 / 1407 / 0.00 / 0 | 4.60 / 1407 / 0.00 / 0 |
| [knight](knight.md) | 1.77 / 1307 / 0.47 / 2 | 1.60 / 1198 / 0.00 / 2 | 1.60 / 1198 / 0.00 / 2 | 2.13 / 1198 / 0.90 / 2 |
| [giant](giant.md) | 3.30 / 1750 / 0.00 / 0 | 3.60 / 1750 / 0.00 / 0 | 3.60 / 1641 / 0.00 / 0 | 4.00 / 1532 / 0.80 / 0 |
| [royalgiant](royalgiant.md) | 3.30 / 1750 / 0.00 / 0 | 3.40 / 1532 / 0.00 / 0 | 3.40 / 1641 / 0.00 / 0 | 3.80 / 1532 / 0.80 / 0 |
| [pekka](pekka.md) | 3.85 / dead / 0.00 / 3 | 3.38 / dead / 0.00 / 2 | 2.87 / dead / 0.00 / 2 | 3.48 / dead / 0.60 / 2 |
| [valkyrie](valkyrie.md) | 2.00 / 1215 / 0.57 / 2 | 1.60 / 1106 / 0.13 / 2 | 1.60 / 1106 / 0.00 / 2 | 2.10 / 1106 / 0.83 / 2 |
| [minipekka](minipekka.md) | 2.77 / 227 / 0.72 / 2 | 1.25 / 934 / 0.22 / 1 | 1.22 / 934 / 1.00 / 1 | 1.57 / 934 / 1.28 / 1 |

Frames: `<card>.live-now.csv`, `<card>.muse-s-idea.csv`, `<card>.unit-chaser.csv`, `<card>.unit-chaser-whack.csv`
