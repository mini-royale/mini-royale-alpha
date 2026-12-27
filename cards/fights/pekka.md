# Fight report (test room 16 · version 48)

Real engine, same seed, same start in every version. 60 frames a second. Distances in px, one tile = 30 px. x goes right (0 to 540), y goes down (0 to 820), the river is at 410; blue is at the bottom.

Start: P.E.K.K.A red at 422,390; Berserker OP blue at 422,456

## Side by side

|  | Live now | Muse's idea | Unit chaser | Unit chaser whack |
|---|---|---|---|---|
| First slap (s) | 0.42 | 0.42 | 0.42 | 0.42 |
| Fight ends after (s) | 3.85 | 4.02 | 2.87 | 3.48 |
| Who is left | P.E.K.K.A 246 | P.E.K.K.A 394 | P.E.K.K.A 1739 | P.E.K.K.A 1111 |
| Slaps (WHACKs, live: big knocks) | 21 (3) | 15 (3) | 10 (0) | 12 (3) |
| He flies per normal slap | 0.7 | 3.7 | 5 | 4.8 |
| He flies per WHACK or big knock | 2.3 | 4.8 | - | 8 |
| Out of her reach (s) | 0.00 | 0.72 | 0.00 | 0.60 |
| Widest gap | 0 | 4 | 0 | 5.7 |
| He hits her (times) | 3 | 3 | 2 | 2 |
| Moved back in total | -3 | 54.6 | 48.6 | 61.7 |

He flies = the farthest he gets before her next hit. Moved back = where he dies against where the first slap hit him; between slaps he also walks towards her.

## Settings against what the game did

|  | Live now | Muse's idea | Unit chaser | Unit chaser whack |
|---|---|---|---|---|
| Damage a slap: set | 134 | 179 | 179 | 179 |
| measured | 134 | 179 | 179 | 179 |
| Enraged measured | 201 | 269 | - | 269 |
| Seconds between slaps: set | 0.14 | 0.20 | 0.20 | 0.20 |
| measured (middle) | 0.15 | 0.20 | 0.20 | 0.20 |
| WHACK or big knock on slap number | 1, 11, 15 | 4, 8, 12 | - | 4, 8, 12 |
| Spin lasts (s) | 0.55 | 0.55 | 0.55 | 0.55 |

## Pure push, Muse's idea: wanted against measured

This version uses the normal weights, so OFF is expected for Archers, Valkyrie, Giant and P.E.K.K.A.

| Card | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|
| Archers | 18 | 24.7 | 33.3 | 45.7 | OFF |
| Knight | 12 | 12.4 | 22.2 | 22.9 | OK |
| Valkyrie | 12 | 14.8 | 22.2 | 27.4 | OFF |
| Giant Skeleton | 7 | 7.4 | 13 | 13.7 | OK |
| Santa Giant | 6 | 6.2 | 11.1 | 11.4 | OK |
| Giant | 6 | 4.1 | 11.1 | 7.6 | OFF |
| P.E.K.K.A | 5 | 4.1 | 9.3 | 7.6 | OFF |
| Baby Golem | 4 | 4.1 | 7.4 | 7.6 | OK |

## Pure push, Unit chaser: wanted against measured

He stands still and nobody walks: px from the slap to the moment of her next one.

| Card | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|
| Archers | 18 | 18.5 | - | - | OK |
| Knight | 12 | 12.4 | - | - | OK |
| Valkyrie | 12 | 12.4 | - | - | OK |
| Giant Skeleton | 7 | 7.2 | - | - | OK |
| Santa Giant | 6 | 6.2 | - | - | OK |
| Giant | 6 | 6.2 | - | - | OK |
| P.E.K.K.A | 5 | 5.2 | - | - | OK |
| Baby Golem | 4 | 4.1 | - | - | OK |

## Pure push, Unit chaser whack: wanted against measured

He stands still and nobody walks: px from the slap to the moment of her next one.

| Card | slap wanted | slap measured | WHACK wanted | WHACK measured |  |
|---|---|---|---|---|---|
| Archers | 18 | 18.5 | 33.3 | 34.3 | OK |
| Knight | 12 | 12.4 | 22.2 | 22.9 | OK |
| Valkyrie | 12 | 12.4 | 22.2 | 22.9 | OK |
| Giant Skeleton | 7 | 7.2 | 13 | 13.3 | OK |
| Santa Giant | 6 | 6.2 | 11.1 | 11.4 | OK |
| Giant | 6 | 6.2 | 11.1 | 11.4 | OK |
| P.E.K.K.A | 5 | 5.2 | 9.3 | 9.5 | OK |
| Baby Golem | 4 | 4.1 | 7.4 | 7.6 | OK |

## What happens, Live now

0.42  BIG KNOCK, slap 1: Berserker OP blue hits P.E.K.K.A red for 134, he has 3395 left, he flies 2.3 px and is 1.3 px away when she hits again, because he walks back
0.57  slap 2: Berserker OP blue hits P.E.K.K.A red for 134, he has 3261 left, he flies 1.7 px
0.62  P.E.K.K.A red hits Berserker OP blue for 790, 960 left
0.72  slap 3: Berserker OP blue hits P.E.K.K.A red for 134, he has 3127 left, he flies 0.6 px
0.87  slap 4: Berserker OP blue hits P.E.K.K.A red for 134, he has 2993 left, he flies 0.3 px
1.02  slap 5: Berserker OP blue hits P.E.K.K.A red for 134, he has 2859 left, he flies 0.4 px
1.17  slap 6: Berserker OP blue hits P.E.K.K.A red for 134, he has 2725 left, he flies 0.2 px
1.32  slap 7: Berserker OP blue hits P.E.K.K.A red for 134, he has 2591 left, he flies 0.4 px
1.47  slap 8: Berserker OP blue hits P.E.K.K.A red for 134, he has 2457 left, he flies 0.2 px
1.62  slap 9: Berserker OP blue hits P.E.K.K.A red for 134, he has 2323 left, he flies 0.3 px
1.77  slap 10: Berserker OP blue hits P.E.K.K.A red for 134, he has 2189 left, he flies 0.4 px
1.92  BIG KNOCK, slap 11: Berserker OP blue hits P.E.K.K.A red for 134, he has 2055 left, he flies 2.3 px and is 1.7 px away when she hits again, because he walks back
2.07  slap 12: Berserker OP blue hits P.E.K.K.A red for 134, he has 1921 left, he flies 0.4 px
2.22  slap 13: Berserker OP blue hits P.E.K.K.A red for 134, he has 1787 left, he flies 0.2 px
2.37  slap 14: Berserker OP blue hits P.E.K.K.A red for 134, he has 1653 left, he flies 3.1 px
2.43  P.E.K.K.A red hits Berserker OP blue for 790, 170 left
2.43  Berserker OP blue is at half health: stands and charges up
3.52  Berserker OP blue is ENRAGED
3.60  BIG KNOCK, slap 15 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 1452 left, he flies 2.3 px
3.70  slap 16 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 1251 left, he flies 0.5 px
3.80  slap 17 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 1050 left, he flies 0.9 px
3.90  slap 18 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 849 left, he flies 0.2 px
4.00  slap 19 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 648 left, he flies 0.3 px
4.10  slap 20 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 447 left, he flies 0.4 px
4.20  slap 21 (enraged): Berserker OP blue hits P.E.K.K.A red for 201, he has 246 left, last hit
4.27  P.E.K.K.A red hits Berserker OP blue for 790, 0 left
4.27  Berserker OP blue DIES

## What happens, Muse's idea

0.42  slap 1: Berserker OP blue hits P.E.K.K.A red for 179, he has 3350 left, he flies 4 px
0.58  P.E.K.K.A red hits Berserker OP blue for 790, 960 left
0.62  slap 2: Berserker OP blue hits P.E.K.K.A red for 179, he has 3171 left, he flies 4 px
0.82  slap 3: Berserker OP blue hits P.E.K.K.A red for 179, he has 2992 left, he flies 4 px
1.02  WHACK, slap 4: Berserker OP blue hits P.E.K.K.A red for 179, he has 2813 left, he flies 4.8 px and is 2.9 px away when she hits again, because he walks back
1.07  gap opens: he is out of her reach, she has to run
1.30  slap 5: Berserker OP blue hits P.E.K.K.A red for 179, he has 2634 left, he flies 3 px
1.30  gap closed: he is in reach again
1.50  slap 6: Berserker OP blue hits P.E.K.K.A red for 179, he has 2455 left, he flies 4 px
1.70  slap 7: Berserker OP blue hits P.E.K.K.A red for 179, he has 2276 left, he flies 4 px
1.90  WHACK, slap 8: Berserker OP blue hits P.E.K.K.A red for 179, he has 2097 left, he flies 4.8 px and is 2.9 px away when she hits again, because he walks back
1.95  gap opens: he is out of her reach, she has to run
2.18  slap 9: Berserker OP blue hits P.E.K.K.A red for 179, he has 1918 left, he flies 3 px
2.18  gap closed: he is in reach again
2.38  slap 10: Berserker OP blue hits P.E.K.K.A red for 179, he has 1739 left, he flies 3.6 px and is 1.4 px away when she hits again, because he walks back
2.53  P.E.K.K.A red hits Berserker OP blue for 790, 170 left
2.53  Berserker OP blue is at half health: stands and charges up
3.62  Berserker OP blue is ENRAGED
3.67  slap 11 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 1470 left, he flies 3.8 px
3.80  WHACK, slap 12 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 1201 left, he flies 7.3 px and is 5.7 px away when she hits again, because he walks back
3.85  gap opens: he is out of her reach, she has to run
4.10  slap 13 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 932 left, he flies 3.8 px
4.10  gap closed: he is in reach again
4.23  slap 14 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 663 left, he flies 3.8 px
4.37  slap 15 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 394 left, last hit
4.43  P.E.K.K.A red hits Berserker OP blue for 790, 0 left
4.43  Berserker OP blue DIES

## What happens, Unit chaser

0.42  slap 1: Berserker OP blue hits P.E.K.K.A red for 179, he has 3350 left, he flies 5 px
0.58  P.E.K.K.A red hits Berserker OP blue for 790, 960 left
0.62  slap 2: Berserker OP blue hits P.E.K.K.A red for 179, he has 3171 left, he flies 5 px
0.82  slap 3: Berserker OP blue hits P.E.K.K.A red for 179, he has 2992 left, he flies 5 px
1.02  slap 4: Berserker OP blue hits P.E.K.K.A red for 179, he has 2813 left, he flies 5 px
1.22  slap 5: Berserker OP blue hits P.E.K.K.A red for 179, he has 2634 left, he flies 5 px
1.42  slap 6: Berserker OP blue hits P.E.K.K.A red for 179, he has 2455 left, he flies 5 px
1.62  slap 7: Berserker OP blue hits P.E.K.K.A red for 179, he has 2276 left, he flies 5 px
1.82  slap 8: Berserker OP blue hits P.E.K.K.A red for 179, he has 2097 left, he flies 5 px
2.02  slap 9: Berserker OP blue hits P.E.K.K.A red for 179, he has 1918 left, he flies 5 px
2.22  slap 10: Berserker OP blue hits P.E.K.K.A red for 179, he has 1739 left, last hit
2.40  P.E.K.K.A red hits Berserker OP blue for 790, 170 left
2.40  Berserker OP blue is at half health: stands and charges up
2.48  tower, bomb or spell hits Berserker OP blue for 109, 61 left
3.28  tower, bomb or spell hits Berserker OP blue for 109, 0 left
3.28  Berserker OP blue DIES

## What happens, Unit chaser whack

0.42  slap 1: Berserker OP blue hits P.E.K.K.A red for 179, he has 3350 left, he flies 5 px
0.58  P.E.K.K.A red hits Berserker OP blue for 790, 960 left
0.62  slap 2: Berserker OP blue hits P.E.K.K.A red for 179, he has 3171 left, he flies 5 px
0.82  slap 3: Berserker OP blue hits P.E.K.K.A red for 179, he has 2992 left, he flies 5 px
1.02  WHACK, slap 4: Berserker OP blue hits P.E.K.K.A red for 179, he has 2813 left, he flies 7.3 px and is 5.4 px away when she hits again, because he walks back
1.07  gap opens: he is out of her reach, she has to run
1.33  slap 5: Berserker OP blue hits P.E.K.K.A red for 179, he has 2634 left, he flies 4.5 px
1.33  gap closed: he is in reach again
1.53  slap 6: Berserker OP blue hits P.E.K.K.A red for 179, he has 2455 left, he flies 5 px
1.73  slap 7: Berserker OP blue hits P.E.K.K.A red for 179, he has 2276 left, he flies 5 px
1.93  WHACK, slap 8: Berserker OP blue hits P.E.K.K.A red for 179, he has 2097 left, he flies 8.7 px and is 6.5 px away when she hits again, because he walks back
1.98  gap opens: he is out of her reach, she has to run
2.27  slap 9: Berserker OP blue hits P.E.K.K.A red for 179, he has 1918 left, he flies 4.2 px and is 1.8 px away when she hits again, because he walks back
2.27  gap closed: he is in reach again
2.40  P.E.K.K.A red hits Berserker OP blue for 790, 170 left
2.40  Berserker OP blue is at half health: stands and charges up
2.67  tower, bomb or spell hits Berserker OP blue for 109, 61 left
3.48  Berserker OP blue is ENRAGED
3.55  slap 10 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 1649 left, he flies 4.8 px
3.68  slap 11 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 1380 left, he flies 4.8 px
3.82  WHACK, slap 12 (enraged): Berserker OP blue hits P.E.K.K.A red for 269, he has 1111 left, last hit
3.85  gap opens: he is out of her reach, she has to run
3.90  tower, bomb or spell hits Berserker OP blue for 109, 0 left
3.90  Berserker OP blue DIES
