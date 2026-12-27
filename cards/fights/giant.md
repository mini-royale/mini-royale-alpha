# Fight report (test room 18 · version 48)

Real engine, same seed, same start in every version. 60 frames a second. Distances in px, one tile = 30 px. x goes right (0 to 540), y goes down (0 to 820), the river is at 410; blue is at the bottom.

Start: Giant red at 422,390; Berserker OP blue at 422,456

## Side by side

|  | Live now | Muse's idea | Unit chaser | Unit chaser whack |
|---|---|---|---|---|
| First slap (s) | 0.42 | 0.42 | 0.42 | 0.42 |
| Fight ends after (s) | 3.30 | 4.00 | 3.60 | 4.00 |
| Who is left | Berserker 1750 | Berserker 1532 | Berserker 1641 | Berserker 1532 |
| Slaps (WHACKs, live: big knocks) | 23 (3) | 19 (4) | 19 (0) | 19 (4) |
| He flies per normal slap | 2.9 | 2.7 | 3.4 | 2.7 |
| He flies per WHACK or big knock | 2.6 | 9.5 | - | 9.5 |
| Out of her reach (s) | 0.00 | 0.80 | 0.00 | 0.80 |
| Widest gap | 0 | 2 | 0 | 2 |
| He hits her (times) | 0 | 0 | 0 | 0 |
| Moved back in total | -61.9 | 56.3 | 31.5 | 56.3 |

He flies = the farthest he gets before her next hit. Moved back = where he dies against where the first slap hit him; between slaps he also walks towards her.

## Settings against what the game did

|  | Live now | Muse's idea | Unit chaser | Unit chaser whack |
|---|---|---|---|---|
| Damage a slap: set | 134 | 179 | 179 | 179 |
| measured | 134, 243 | 179 | 179 | 179 |
| Enraged measured | - | - | - | - |
| Seconds between slaps: set | 0.14 | 0.20 | 0.20 | 0.20 |
| measured (middle) | 0.15 | 0.20 | 0.20 | 0.20 |
| WHACK or big knock on slap number | 1, 11, 21 | 4, 8, 12, 16 | - | 4, 8, 12, 16 |
| Spin lasts (s) | 0.55 | 0.55 | - | 0.55 |

## Pure push, Muse's idea: wanted against measured

He stands still and nobody walks: px from the slap to the moment of her next one. Wanted = 72 / his weight against her slaps, so it follows when a weight is changed; "not the list" marks a push that differs from the owner's list (here on purpose for Archers and Valkyrie).

| Card | owner's list | weight | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|---|---|
| Archers | 18 | 3 | 24 | 24.7 | 44.4 | 45.7 | OK, not the list |
| Knight | 12 | 6 | 12 | 12.4 | 22.2 | 22.9 | OK |
| Valkyrie | 12 | 5 | 14.4 | 14.8 | 26.6 | 27.4 | OK, not the list |
| Giant Skeleton | 7 | 10.3 | 7 | 7.2 | 13 | 13.3 | OK |
| Santa Giant | 6 | 12 | 6 | 6.2 | 11.1 | 11.4 | OK |
| Giant | 6 | 12 | 6 | 6.2 | 11.1 | 11.4 | OK |
| P.E.K.K.A | 5 | 14.4 | 5 | 5.2 | 9.3 | 9.5 | OK |
| Baby Golem (the game's Golem) | 4 | 18 | 4 | 4.1 | 7.4 | 7.6 | OK |

## Pure push, Unit chaser: wanted against measured

He stands still and nobody walks: px from the slap to the moment of her next one. Wanted = 72 / his weight against her slaps, so it follows when a weight is changed; "not the list" marks a push that differs from the owner's list.

| Card | owner's list | weight | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|---|---|
| Archers | 18 | 4 | 18 | 18.5 | - | - | OK |
| Knight | 12 | 6 | 12 | 12.4 | - | - | OK |
| Valkyrie | 12 | 6 | 12 | 12.4 | - | - | OK |
| Giant Skeleton | 7 | 10.3 | 7 | 7.2 | - | - | OK |
| Santa Giant | 6 | 12 | 6 | 6.2 | - | - | OK |
| Giant | 6 | 12 | 6 | 6.2 | - | - | OK |
| P.E.K.K.A | 5 | 14.4 | 5 | 5.2 | - | - | OK |
| Baby Golem (the game's Golem) | 4 | 18 | 4 | 4.1 | - | - | OK |

## Pure push, Unit chaser whack: wanted against measured

He stands still and nobody walks: px from the slap to the moment of her next one. Wanted = 72 / his weight against her slaps, so it follows when a weight is changed; "not the list" marks a push that differs from the owner's list.

| Card | owner's list | weight | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|---|---|
| Archers | 18 | 4 | 18 | 18.5 | 33.3 | 34.3 | OK |
| Knight | 12 | 6 | 12 | 12.4 | 22.2 | 22.9 | OK |
| Valkyrie | 12 | 6 | 12 | 12.4 | 22.2 | 22.9 | OK |
| Giant Skeleton | 7 | 10.3 | 7 | 7.2 | 13 | 13.3 | OK |
| Santa Giant | 6 | 12 | 6 | 6.2 | 11.1 | 11.4 | OK |
| Giant | 6 | 12 | 6 | 6.2 | 11.1 | 11.4 | OK |
| P.E.K.K.A | 5 | 14.4 | 5 | 5.2 | 9.3 | 9.5 | OK |
| Baby Golem (the game's Golem) | 4 | 18 | 4 | 4.1 | 7.4 | 7.6 | OK |

## What happens, Live now

0.42  BIG KNOCK, slap 1: Berserker OP blue hits Giant red for 134, he has 3141 left, he flies 2.3 px and is 1.1 px away when she hits again, because he walks back
0.57  slap 2: Berserker OP blue hits Giant red for 134, he has 3007 left, he flies 2.4 px
0.72  slap 3: Berserker OP blue hits Giant red for 134, he has 2873 left, he flies 2.8 px
0.87  slap 4: Berserker OP blue hits Giant red for 134, he has 2739 left, he flies 2.8 px
1.02  slap 5: Berserker OP blue hits Giant red for 134, he has 2605 left, he flies 2.8 px
1.17  slap 6: Berserker OP blue hits Giant red for 134, he has 2471 left, he flies 2.8 px
1.32  slap 7: Berserker OP blue hits Giant red for 134, he has 2337 left, he flies 2.8 px
1.47  slap 8: Berserker OP blue hits Giant red for 134, he has 2203 left, he flies 2.8 px
1.62  slap 9: Berserker OP blue hits Giant red for 134, he has 2069 left, he flies 2.8 px
1.77  slap 10: Berserker OP blue hits Giant red for 134, he has 1935 left, he flies 2.8 px
1.92  BIG KNOCK, slap 11: Berserker OP blue hits Giant red for 134, he has 1801 left, he flies 2.3 px and is 1.1 px away when she hits again, because he walks back
2.07  slap 12: Berserker OP blue hits Giant red for 134, he has 1667 left, he flies 2.4 px
2.22  slap 13: Berserker OP blue hits Giant red for 134, he has 1533 left, he flies 2.8 px
2.37  slap 14: Berserker OP blue hits Giant red for 134, he has 1399 left, he flies 2.8 px
2.52  slap 15: Berserker OP blue hits Giant red for 134, he has 1265 left, he flies 2.9 px
2.65  tower, bomb or spell hits Giant red for 109, 1156 left
2.67  slap 16: Berserker OP blue hits Giant red for 134, he has 1022 left, he flies 2.9 px
2.82  slap 17: Berserker OP blue hits Giant red for 134, he has 888 left, he flies 3 px
2.97  slap 18: Berserker OP blue hits Giant red for 134, he has 754 left, he flies 3 px
3.12  slap 19: Berserker OP blue hits Giant red for 134, he has 620 left, he flies 3.1 px
3.27  slap 20: Berserker OP blue hits Giant red for 134, he has 486 left, he flies 3.3 px
3.42  BIG KNOCK, slap 21: Berserker OP blue hits Giant red for 243, he has 243 left, he flies 3.3 px
3.57  slap 22: Berserker OP blue hits Giant red for 134, he has 109 left, he flies 3.5 px
3.72  slap 23: Berserker OP blue hits Giant red for 134, he has 0 left, last hit
3.72  Giant red DIES

## What happens, Muse's idea

0.42  slap 1: Berserker OP blue hits Giant red for 179, he has 3096 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.62  slap 2: Berserker OP blue hits Giant red for 179, he has 2917 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.82  slap 3: Berserker OP blue hits Giant red for 179, he has 2738 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.02  WHACK, slap 4: Berserker OP blue hits Giant red for 179, he has 2559 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
1.12  gap opens: he is out of her reach, she has to run
1.32  slap 5: Berserker OP blue hits Giant red for 179, he has 2380 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.32  gap closed: he is in reach again
1.52  slap 6: Berserker OP blue hits Giant red for 179, he has 2201 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.72  slap 7: Berserker OP blue hits Giant red for 179, he has 2022 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.92  WHACK, slap 8: Berserker OP blue hits Giant red for 179, he has 1843 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
2.02  gap opens: he is out of her reach, she has to run
2.22  slap 9: Berserker OP blue hits Giant red for 179, he has 1664 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.22  gap closed: he is in reach again
2.42  slap 10: Berserker OP blue hits Giant red for 179, he has 1485 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.62  slap 11: Berserker OP blue hits Giant red for 179, he has 1306 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.82  WHACK, slap 12: Berserker OP blue hits Giant red for 179, he has 1127 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
2.92  gap opens: he is out of her reach, she has to run
3.12  slap 13: Berserker OP blue hits Giant red for 179, he has 948 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.12  gap closed: he is in reach again
3.32  slap 14: Berserker OP blue hits Giant red for 179, he has 769 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.52  slap 15: Berserker OP blue hits Giant red for 179, he has 590 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.68  tower, bomb or spell hits Berserker OP blue for 109, 1641 left
3.72  WHACK, slap 16: Berserker OP blue hits Giant red for 179, he has 411 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
3.82  gap opens: he is out of her reach, she has to run
4.02  slap 17: Berserker OP blue hits Giant red for 179, he has 232 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
4.02  gap closed: he is in reach again
4.22  slap 18: Berserker OP blue hits Giant red for 179, he has 53 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
4.42  slap 19: Berserker OP blue hits Giant red for 179, he has 0 left, last hit
4.42  Giant red DIES
4.47  tower, bomb or spell hits Berserker OP blue for 109, 1532 left

## What happens, Unit chaser

0.42  slap 1: Berserker OP blue hits Giant red for 179, he has 3096 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.62  slap 2: Berserker OP blue hits Giant red for 179, he has 2917 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.82  slap 3: Berserker OP blue hits Giant red for 179, he has 2738 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.02  slap 4: Berserker OP blue hits Giant red for 179, he has 2559 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.22  slap 5: Berserker OP blue hits Giant red for 179, he has 2380 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.42  slap 6: Berserker OP blue hits Giant red for 179, he has 2201 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.62  slap 7: Berserker OP blue hits Giant red for 179, he has 2022 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.82  slap 8: Berserker OP blue hits Giant red for 179, he has 1843 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.02  slap 9: Berserker OP blue hits Giant red for 179, he has 1664 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.22  slap 10: Berserker OP blue hits Giant red for 179, he has 1485 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.42  slap 11: Berserker OP blue hits Giant red for 179, he has 1306 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.62  slap 12: Berserker OP blue hits Giant red for 179, he has 1127 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.82  slap 13: Berserker OP blue hits Giant red for 179, he has 948 left, he flies 2.7 px
3.02  slap 14: Berserker OP blue hits Giant red for 179, he has 769 left, he flies 5.5 px
3.22  slap 15: Berserker OP blue hits Giant red for 179, he has 590 left, he flies 5.6 px
3.42  slap 16: Berserker OP blue hits Giant red for 179, he has 411 left, he flies 5.7 px
3.62  slap 17: Berserker OP blue hits Giant red for 179, he has 232 left, he flies 4.9 px
3.82  slap 18: Berserker OP blue hits Giant red for 179, he has 53 left, he flies 4.5 px
4.02  tower, bomb or spell hits Berserker OP blue for 109, 1641 left
4.02  slap 19: Berserker OP blue hits Giant red for 179, he has 0 left, last hit
4.02  Giant red DIES

## What happens, Unit chaser whack

0.42  slap 1: Berserker OP blue hits Giant red for 179, he has 3096 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.62  slap 2: Berserker OP blue hits Giant red for 179, he has 2917 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
0.82  slap 3: Berserker OP blue hits Giant red for 179, he has 2738 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.02  WHACK, slap 4: Berserker OP blue hits Giant red for 179, he has 2559 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
1.12  gap opens: he is out of her reach, she has to run
1.32  slap 5: Berserker OP blue hits Giant red for 179, he has 2380 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.32  gap closed: he is in reach again
1.52  slap 6: Berserker OP blue hits Giant red for 179, he has 2201 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.72  slap 7: Berserker OP blue hits Giant red for 179, he has 2022 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
1.92  WHACK, slap 8: Berserker OP blue hits Giant red for 179, he has 1843 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
2.02  gap opens: he is out of her reach, she has to run
2.22  slap 9: Berserker OP blue hits Giant red for 179, he has 1664 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.22  gap closed: he is in reach again
2.42  slap 10: Berserker OP blue hits Giant red for 179, he has 1485 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.62  slap 11: Berserker OP blue hits Giant red for 179, he has 1306 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
2.82  WHACK, slap 12: Berserker OP blue hits Giant red for 179, he has 1127 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
2.92  gap opens: he is out of her reach, she has to run
3.12  slap 13: Berserker OP blue hits Giant red for 179, he has 948 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.12  gap closed: he is in reach again
3.32  slap 14: Berserker OP blue hits Giant red for 179, he has 769 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.52  slap 15: Berserker OP blue hits Giant red for 179, he has 590 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
3.68  tower, bomb or spell hits Berserker OP blue for 109, 1641 left
3.72  WHACK, slap 16: Berserker OP blue hits Giant red for 179, he has 411 left, he flies 9.5 px and is 8.2 px away when she hits again, because he walks back
3.82  gap opens: he is out of her reach, she has to run
4.02  slap 17: Berserker OP blue hits Giant red for 179, he has 232 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
4.02  gap closed: he is in reach again
4.22  slap 18: Berserker OP blue hits Giant red for 179, he has 53 left, he flies 2.7 px and is 1.7 px away when she hits again, because he walks back
4.42  slap 19: Berserker OP blue hits Giant red for 179, he has 0 left, last hit
4.42  Giant red DIES
4.47  tower, bomb or spell hits Berserker OP blue for 109, 1532 left
