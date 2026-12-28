# The Berserker comparison

Three versions, defined once in `cards/berserker-versions.js`: **Live now** (In the game today, for reference: 134 damage, almost 7 slaps a second, small nudges and a big knock now and then.) **Unit chaser** (179 damage, 5 slaps a second, 1750 health. Every slap pushes by the list and she runs after him. No WHACK, no spin. While she slaps a tower, a defender beside her gets 45% of the push.) **Unit chaser whack** (The same numbers and the same push. Every 4th slap (6th when enraged) is a WHACK: 1.85 times as far, he spins 0.55 s, she finishes her swing for 0.3 s before she runs. While she slaps a tower, a defender beside her gets 45% of the push and no WHACK.)

Numbers, text and videos all come from the test room's own engine. One file per scene, with every hit. Test only, nothing here is live.

## Push: wanted against measured

| Card | wanted | weight against her slaps | Unit chaser slap | Unit chaser whack slap | WHACK | enraged slap | enraged WHACK |  |
|---|---|---|---|---|---|---|---|---|
| Knight | 12 | 6 | 12.4 | 12.4 | 22.9 | 12.5 | 23.1 | OK |
| Valkyrie | 12 | 6 | 12.4 | 12.4 | 22.9 | 12.5 | 23.1 | OK |
| Giant Skeleton | 7 | 10.3 | 7.2 | 7.2 | 13.3 | 7.3 | 13.5 | OK |
| Giant | 6 | 12 | 6.2 | 6.2 | 11.4 | 6.3 | 11.6 | OK |
| Royal Giant (Santa Giant) | 6 | 12 | 6.2 | 6.2 | 11.4 | 6.3 | 11.6 | OK |
| P.E.K.K.A | 5 | 14.4 | 5.2 | 5.2 | 9.5 | 5.2 | 9.6 | OK |
| Baby Golem (proxy for Golem) | 4 | 18 | 4.1 | 4.1 | 7.6 | 4.2 | 7.7 | OK |
| Barbarians | 18 | 4 | 18.5 | 18.5 | 34.3 | 18.8 | 34.7 | OK |
| Archers | 18 | 4 | 18.5 | 18.5 | 34.3 | 18.8 | 34.7 | OK |

He stands still; px from the slap until her next one.

Checks: every push hits the list, WHACK is 1.85 times as far, Unit chaser never spins, the spin lasts 0.55 s with every WHACK, nobody starts a swing while he flies back.

## On the bridge

### [Knight](br-knight.md)

Wanted: Chased and bounced, not glued and deleted.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 0.8 seen | 27.2 seen | 0.47 (0.51) | 7 (7) | 1.8 (1.8) | 81 (81)% | 2.0 (2.0) | 48 (48) | 0 (0) |
| Unit chaser | 12.4 | none | 0.00 (0.00) | 0 (0) | 1.6 (1.6) | 75 (75)% | 2.0 (2.0) | 98 (96) | 0 (0) |
| Unit chaser whack | 12.4 | 22.9 | 1.10 (1.10) | 23 (23) | 2.4 (2.4) | 68 (68)% | 2.0 (2.0) | 130 (127) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Valkyrie](br-valkyrie.md)

Wanted: Chased and bounced, and the Valkyrie hits back.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 1 seen | 32.7 seen | 0.57 (0.57) | 10 (10) | 2.0 (2.0) | 76 (76)% | 2.0 (2.0) | 56 (56) | 0 (0) |
| Unit chaser | 12.4 | none | 0.00 (0.00) | 0 (0) | 1.6 (1.6) | 69 (69)% | 2.0 (2.0) | 98 (96) | 0 (0) |
| Unit chaser whack | 12.4 | 22.9 | 1.07 (1.07) | 22 (22) | 2.3 (2.3) | 63 (63)% | 2.0 (2.0) | 131 (128) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant Skeleton](br-giantskel.md)

Wanted: Pushed back some, not way back, and he hits her.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 1 seen | 7.9 seen | 0.00 (0.00) | 0 (0) | 3.3 (3.3) | 68 (66)% | 2.0 (2.2) | 8 (8) | 0 (0) |
| Unit chaser | 7.2 | none | 0.00 (0.00) | 0 (0) | 4.0 (4.0) | 28 (28)% | 3.0 (3.0) | 108 (104) | 0 (0) |
| Unit chaser whack | 7.2 | 13.3 | 0.70 (0.70) | 7 (7) | 4.3 (4.3) | 12 (12)% | 4.0 (4.0) | 119 (117) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant](br-giant.md)

Wanted: Barely pushed.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.9 seen | 2.6 seen | 0.00 (0.00) | 0 (0) | 3.3 (3.3) | 100 (100)% | 0.0 (0.0) | -61 (-62) | 0 (0) |
| Unit chaser | 6.2 | none | 0.00 (0.01) | 0 (0) | 3.6 (3.6) | 94 (96)% | 0.0 (0.0) | 32 (11) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.07 (1.06) | 5 (5) | 4.3 (4.3) | 81 (81)% | 0.0 (0.0) | 95 (68) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [P.E.K.K.A](br-pekka.md)

Wanted: Pushed a little, keeps swinging, and beats the Berserker.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.4 seen | 2.3 seen | 0.00 (0.00) | 0 (0) | 3.9 (3.9) | 0 (0)% | 3.0 (3.0) | -21 (-18) | 0 (0) |
| Unit chaser | 5.2 | none | 0.00 (0.00) | 0 (0) | 2.9 (2.9) | 0 (0)% | 2.0 (2.0) | 3 (7) | 0 (0) |
| Unit chaser whack | 5.2 | 9.5 | 0.67 (0.65) | 8 (8) | 3.0 (3.2) | 0 (0)% | 2.0 (2.2) | 19 (31) | 0 (0) |

She wins / he wins, of 12: Live now 0 / 12, Unit chaser 0 / 12, Unit chaser whack 0 / 12

### [Baby Golem (proxy for Golem)](br-golem.md)

Wanted: Barely pushed at all.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.7 seen | 15.6 seen | 0.00 (0.19) | 0 (6) | 4.3 (4.3) | 85 (85)% | 1.0 (1.3) | -92 (-90) | 0 (0) |
| Unit chaser | 4.1 | none | 0.40 (0.27) | 5 (16) | 4.6 (4.6) | 85 (85)% | 1.0 (1.3) | -9 (-11) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.17 (0.61) | 1 (10) | 4.6 (4.6) | 73 (73)% | 1.0 (1.0) | 57 (44) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

## In a match

### [Giant Skeleton dropped toward the middle while she hits the tower](mid-giantskel.md)

Wanted: A good answer: pushed back some, his bomb and the tower matter.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.8 seen | 6.8 seen | 0.00 (0.01) | 0 (0) | 3.8 (3.7) | 3 (10)% | 3.0 (2.8) | 7 (7) | 1206 (1217) |
| Unit chaser | 7.2 | none | 0.00 (0.00) | 0 (0) | 3.6 (3.6) | 3 (7)% | 3.0 (3.0) | -20 (-17) | 895 (1029) |
| Unit chaser whack | 7.2 | 13.3 | 0.37 (0.50) | 7 (7) | 3.5 (4.1) | 3 (6)% | 3.0 (2.9) | -19 (-59) | 895 (1029) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 9 / 3

### [Knight dropped up top to defend](top-knight.md)

Wanted: Tough enough to buy time.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.7 seen | 25.6 seen | 0.25 (0.29) | 8 (8) | 3.3 (3.1) | 34 (39)% | 3.0 (2.5) | 4 (4) | 1206 (1217) |
| Unit chaser | 12.4 | none | 0.00 (0.00) | 0 (0) | 1.6 (1.6) | 66 (63)% | 1.0 (1.3) | 3 (6) | 1253 (999) |
| Unit chaser whack | 12.4 | 22.9 | 0.55 (0.56) | 23 (23) | 2.0 (2.2) | 59 (51)% | 1.0 (1.5) | 6 (8) | 1253 (999) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Baby Golem with a Mini P.E.K.K.A behind, she stands in the way](push-golem.md)

Wanted: He is barely pushed, so the push can build behind him.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.1 seen | 16.9 seen | 0.50 (0.69) | 19 (18) | 5.4 (5.4) | 45 (47)% | 3.0 (3.0) | -104 (-108) | 0 (0) |
| Unit chaser | 4.1 | none | 0.28 (0.35) | 3 (3) | 4.7 (4.7) | 32 (25)% | 1.0 (1.9) | -65 (-110) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.27 (0.66) | 2 (23) | 4.7 (5.0) | 20 (6)% | 2.0 (2.0) | 8 (-45) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 10 / 2

### [Barbarians in the middle](mid-barbarians.md)

Wanted: Light troops fly and get chased, but not across the arena.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.5 seen | 41.3 seen | 0.07 (0.08) | 6 (8) | 2.7 (2.7) | 20 (11)% | 5.0 (5.2) | 27 (11) | 0 (0) |
| Unit chaser | 18.5 | none | 0.25 (0.22) | 2 (4) | 1.4 (1.5) | 66 (65)% | 2.0 (1.4) | -11 (-9) | 0 (0) |
| Unit chaser whack | 18.5 | 34.3 | 0.20 (0.23) | 1 (4) | 2.7 (2.4) | 19 (41)% | 4.0 (2.4) | -8 (-7) | 0 (0) |

She wins / he wins, of 12: Live now 11 / 1, Unit chaser 12 / 0, Unit chaser whack 12 / 0

## Text only

### [Valkyrie dropped up top to defend](top-valkyrie.md)

Wanted: Tough enough to buy time.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.2 seen | 31.7 seen | 0.60 (0.60) | 10 (11) | 3.9 (3.5) | 32 (37)% | 2.0 (1.8) | 9 (12) | 1206 (1128) |
| Unit chaser | 12.4 | none | 0.00 (0.01) | 0 (0) | 1.6 (1.6) | 63 (62)% | 1.0 (1.0) | 9 (12) | 537 (627) |
| Unit chaser whack | 12.4 | 22.9 | 0.77 (0.71) | 22 (22) | 3.2 (2.7) | 26 (39)% | 2.0 (1.6) | 9 (13) | 537 (627) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Baby Golem dropped on their side as she attacks](def-golem.md)

Wanted: The other direction: she does not carry him to the tower.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 3 seen | 11.8 seen | 0.10 (0.05) | 11 (9) | 4.7 (4.7) | 42 (48)% | 2.0 (1.4) | -102 (-101) | 0 (0) |
| Unit chaser | 4.1 | none | 0.00 (0.03) | 0 (9) | 4.6 (4.6) | 48 (45)% | 1.0 (1.8) | -91 (-85) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.13 (0.13) | 8 (8) | 4.6 (4.6) | 42 (42)% | 2.0 (2.0) | 32 (36) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant with a Musketeer behind, she stands in the way](push-giant.md)

Wanted: Barely pushed, the push can build.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.6 seen | 12.6 seen | 0.32 (0.30) | 13 (13) | 3.2 (3.1) | 69 (69)% | 6.0 (6.0) | -68 (-67) | 0 (0) |
| Unit chaser | 6.2 | none | 0.03 (0.05) | 3 (2) | 3.6 (3.6) | 59 (59)% | 6.0 (6.0) | 31 (27) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.03 (1.04) | 5 (6) | 5.1 (5.1) | 30 (30)% | 6.0 (5.2) | 62 (39) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant dropped on their side as she attacks](def-giant.md)

Wanted: The other direction.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.9 seen | 2.3 seen | 0.00 (0.00) | 0 (0) | 3.4 (3.5) | 100 (100)% | 0.0 (0.0) | -64 (-66) | 0 (0) |
| Unit chaser | 6.2 | none | 0.00 (0.00) | 0 (0) | 3.6 (3.6) | 88 (82)% | 0.0 (0.0) | 34 (16) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.07 (1.07) | 5 (5) | 4.3 (4.3) | 75 (75)% | 0.0 (0.0) | 95 (79) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [P.E.K.K.A placed up front to stop her](front-pekka.md)

Wanted: Still a good answer: P.E.K.K.A kills the Berserker.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | 0.6 seen | 2.3 seen | 0.07 (0.05) | 0 (0) | 4.1 (4.1) | 10 (10)% | 2.0 (2.0) | -1 (-0) | 0 (0) |
| Unit chaser | 5.2 | none | 0.00 (0.00) | 0 (0) | 2.1 (2.1) | 0 (0)% | 2.0 (2.0) | -126 (-133) | 0 (0) |
| Unit chaser whack | 5.2 | 9.5 | 0.38 (0.16) | 8 (5) | 2.1 (2.1) | 0 (0)% | 2.0 (2.0) | -127 (-134) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 0 / 12, Unit chaser whack 0 / 12

### [Archers on the bridge](br-archers.md)

Wanted: They fly, but not across the arena.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | he is moved back (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|
| Live now | - | 39.8 seen | 0.48 (0.36) | 18 (20) | 0.8 (0.8) | 83 (83)% | 1.0 (1.5) | 32 (32) | 0 (0) |
| Unit chaser | 18.5 | none | 0.23 (0.16) | 3 (5) | 0.3 (0.4) | 89 (89)% | 2.0 (1.8) | 20 (17) | 0 (0) |
| Unit chaser whack | 18.5 | 34.3 | 0.23 (0.16) | 3 (5) | 0.3 (0.4) | 89 (89)% | 2.0 (1.8) | 20 (17) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

First number: the fight in the video. In brackets: the average of 12 fights with the drops moved a little. "seen" = in that fight; Live has no list.
