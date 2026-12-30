# The Berserker comparison

Three versions, defined once in `cards/berserker-versions.js`: **Live now** (In the game today, for reference: 134 damage, almost 7 slaps a second, small nudges and a big knock now and then.) **Unit chaser** (179 damage (268 enraged), 5 slaps a second (7.5 enraged), 1750 health, enrage at 875. Every slap pushes the primary troop by the list (light 18, Knight/Valkyrie 12, Giant Skeleton 7 at 3000 health, Giant/Royal Giant 6, P.E.K.K.A 5, Golem 4) and she chases with no finish beat (beat 0). Every 4th slap (6th enraged) is a WHACK: 1.85 times as far, he spins 0.55 s. Tower/building slaps do not shove defenders (by:0); splash damage unchanged, splash victims not pushed.) **Unit chaser whack** (The same numbers and the same push. Every 4th slap (6th when enraged) is a WHACK: 1.85 times as far, he spins 0.55 s, she finishes her swing for 0.3 s before she runs. Only the troop she is slapping is pushed; the others beside him, and defenders beside a tower she slaps, only take the damage.)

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

Checks: every push hits the list, WHACK is 1.85 times as far, both Unit chaser (beat 0) and Unit chaser whack (beat 0.3) WHACK 1.85x every 4th slap (6th enraged) and spin 0.55 s, no swing lands while he is knocked/spinning, he walks back between pushes so net moved-back is separate from cumulative push.

## On the bridge

### [Knight](br-knight.md)

Wanted: Chased and bounced, not glued and deleted.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 0.8 seen | 27.2 seen | 0.47 (0.51) | 7 (7) | 1.8 (1.8) | 81 (81)% | 2.0 (2.0) | 48 (48) | 61 (62) | 0 (0) |
| Unit chaser | 12.4 | 22.9 | 0.43 (0.44) | 3 (4) | 1.7 (1.7) | 68 (71)% | 2.0 (2.0) | 123 (121) | 120 (120) | 0 (0) |
| Unit chaser whack | 12.4 | 22.9 | 1.10 (1.10) | 23 (23) | 2.4 (2.4) | 68 (68)% | 2.0 (2.0) | 130 (127) | 129 (129) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Valkyrie](br-valkyrie.md)

Wanted: Chased and bounced, and the Valkyrie hits back.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 1 seen | 32.7 seen | 0.57 (0.57) | 10 (10) | 2.0 (2.0) | 76 (76)% | 2.0 (2.0) | 56 (56) | 75 (74) | 0 (0) |
| Unit chaser | 12.4 | 22.9 | 0.40 (0.36) | 2 (3) | 1.6 (1.6) | 82 (82)% | 1.0 (1.0) | 121 (119) | 117 (118) | 0 (0) |
| Unit chaser whack | 12.4 | 22.9 | 1.07 (1.07) | 22 (22) | 2.3 (2.3) | 63 (63)% | 2.0 (2.0) | 131 (128) | 129 (129) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant Skeleton](br-giantskel.md)

Wanted: Pushed back some, not way back, and he hits her.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 1 seen | 7.9 seen | 0.00 (0.00) | 0 (0) | 3.3 (3.3) | 68 (66)% | 2.0 (2.2) | 8 (8) | 43 (44) | 0 (0) |
| Unit chaser | 7.2 | 13.3 | 0.00 (0.00) | 0 (0) | 4.0 (4.0) | 28 (28)% | 3.0 (3.0) | 125 (121) | 121 (122) | 0 (0) |
| Unit chaser whack | 7.2 | 13.3 | 0.83 (0.83) | 7 (7) | 4.4 (4.4) | 28 (28)% | 3.0 (3.0) | 125 (121) | 132 (131) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant](br-giant.md)

Wanted: Barely pushed.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.9 seen | 2.6 seen | 0.00 (0.00) | 0 (0) | 3.3 (3.3) | 100 (100)% | 0.0 (0.0) | -61 (-62) | 62 (63) | 0 (0) |
| Unit chaser | 6.2 | 11.4 | 0.00 (0.00) | 0 (0) | 3.6 (3.6) | 81 (81)% | 0.0 (0.0) | 100 (75) | 105 (107) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.07 (1.06) | 5 (5) | 4.3 (4.3) | 81 (81)% | 0.0 (0.0) | 95 (68) | 105 (108) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [P.E.K.K.A](br-pekka.md)

Wanted: Pushed a little, keeps swinging, and beats the Berserker.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.4 seen | 2.3 seen | 0.00 (0.00) | 0 (0) | 3.9 (3.9) | 0 (0)% | 3.0 (3.0) | -21 (-18) | 33 (31) | 0 (0) |
| Unit chaser | 5.2 | 9.5 | 0.00 (0.00) | 0 (0) | 2.6 (2.6) | 0 (0)% | 2.0 (2.0) | -1 (-2) | 54 (56) | 0 (0) |
| Unit chaser whack | 5.2 | 9.5 | 0.67 (0.65) | 8 (8) | 3.0 (3.0) | 0 (0)% | 2.0 (2.0) | 18 (14) | 61 (60) | 0 (0) |

She wins / he wins, of 12: Live now 0 / 12, Unit chaser 0 / 12, Unit chaser whack 0 / 12

### [Baby Golem (proxy for Golem)](br-golem.md)

Wanted: Barely pushed at all.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.7 seen | 15.6 seen | 0.00 (0.19) | 0 (6) | 4.3 (4.3) | 85 (85)% | 1.0 (1.3) | -92 (-90) | 218 (215) | 0 (0) |
| Unit chaser | 4.1 | 7.6 | 0.02 (0.02) | 1 (1) | 4.6 (4.6) | 73 (73)% | 2.0 (2.0) | 57 (44) | 212 (224) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.30 (0.31) | 3 (4) | 4.6 (4.6) | 73 (73)% | 2.0 (2.0) | 57 (44) | 214 (225) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

## In a match

### [Giant Skeleton dropped toward the middle while she hits the tower](mid-giantskel.md)

Wanted: A good answer: pushed back some, his bomb and the tower matter.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.8 seen | 6.8 seen | 0.00 (0.01) | 0 (0) | 3.8 (3.7) | 3 (10)% | 3.0 (2.8) | 7 (7) | 50 (52) | 1206 (1217) |
| Unit chaser | 7.2 | 13.3 | 0.00 (0.00) | 0 (0) | 3.4 (4.4) | 3 (2)% | 3.0 (3.0) | -20 (-85) | 96 (104) | 895 (910) |
| Unit chaser whack | 7.2 | 13.3 | 0.30 (0.30) | 7 (7) | 3.5 (3.5) | 9 (5)% | 3.0 (3.0) | -19 (-32) | 96 (97) | 895 (910) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 7 / 5, Unit chaser whack 11 / 1

### [Knight dropped up top to defend](top-knight.md)

Wanted: Tough enough to buy time.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 1.7 seen | 25.6 seen | 0.25 (0.29) | 8 (8) | 3.3 (3.1) | 34 (39)% | 3.0 (2.5) | 4 (4) | 65 (74) | 1206 (1217) |
| Unit chaser | 12.4 | 22.9 | 0.30 (0.30) | 5 (5) | 1.7 (2.6) | 56 (28)% | 2.0 (2.8) | 13 (12) | 95 (100) | 537 (462) |
| Unit chaser whack | 12.4 | 22.9 | 0.55 (0.55) | 23 (23) | 3.1 (2.9) | 22 (24)% | 3.0 (2.9) | 12 (11) | 98 (100) | 537 (462) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Baby Golem with a Mini P.E.K.K.A behind, she stands in the way](push-golem.md)

Wanted: He is barely pushed, so the push can build behind him.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.1 seen | 16.9 seen | 0.50 (0.69) | 19 (18) | 5.4 (5.4) | 45 (47)% | 3.0 (3.0) | -104 (-108) | 255 (284) | 0 (0) |
| Unit chaser | 4.1 | 7.6 | 0.40 (0.38) | 4 (4) | 4.7 (4.6) | 20 (10)% | 2.0 (1.8) | 2 (-30) | 224 (208) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.28 (0.61) | 5 (16) | 4.7 (4.7) | 20 (10)% | 3.0 (1.8) | 3 (-28) | 277 (231) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Barbarians in the middle](mid-barbarians.md)

Wanted: Light troops fly and get chased, but not across the arena.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.5 seen | 41.3 seen | 0.07 (0.08) | 6 (8) | 2.7 (2.7) | 20 (11)% | 5.0 (5.2) | 27 (11) | 434 (453) | 0 (0) |
| Unit chaser | 18.5 | 34.3 | 0.10 (0.12) | 1 (2) | 2.1 (2.1) | 15 (14)% | 6.0 (5.9) | -4 (-6) | 102 (109) | 0 (0) |
| Unit chaser whack | 18.5 | 34.3 | 0.10 (0.12) | 1 (2) | 2.1 (2.1) | 15 (14)% | 6.0 (5.9) | -4 (-6) | 102 (109) | 0 (0) |

She wins / he wins, of 12: Live now 11 / 1, Unit chaser 12 / 0, Unit chaser whack 12 / 0

## Text only

### [Valkyrie dropped up top to defend](top-valkyrie.md)

Wanted: Tough enough to buy time.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.2 seen | 31.7 seen | 0.60 (0.60) | 10 (11) | 3.9 (3.5) | 32 (37)% | 2.0 (1.8) | 9 (12) | 113 (109) | 1206 (1128) |
| Unit chaser | 12.4 | 22.9 | 0.30 (0.32) | 4 (4) | 1.6 (1.9) | 57 (50)% | 1.0 (1.3) | 12 (16) | 102 (102) | 358 (358) |
| Unit chaser whack | 12.4 | 22.9 | 0.53 (0.53) | 22 (22) | 3.0 (3.0) | 26 (26)% | 2.0 (2.0) | 10 (15) | 106 (105) | 358 (358) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Baby Golem dropped on their side as she attacks](def-golem.md)

Wanted: The other direction: she does not carry him to the tower.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 3 seen | 11.8 seen | 0.10 (0.05) | 11 (9) | 4.7 (4.7) | 42 (48)% | 2.0 (1.4) | -102 (-101) | 185 (200) | 0 (0) |
| Unit chaser | 4.1 | 7.6 | 0.00 (0.00) | 0 (0) | 4.6 (4.6) | 42 (42)% | 2.0 (2.0) | 32 (36) | 124 (126) | 0 (0) |
| Unit chaser whack | 4.1 | 7.6 | 0.10 (0.10) | 1 (1) | 4.6 (4.6) | 42 (42)% | 2.0 (2.0) | 32 (36) | 122 (125) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant with a Musketeer behind, she stands in the way](push-giant.md)

Wanted: Barely pushed, the push can build.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 3.6 seen | 12.6 seen | 0.32 (0.30) | 13 (13) | 3.2 (3.1) | 69 (69)% | 6.0 (6.0) | -68 (-67) | 131 (130) | 0 (0) |
| Unit chaser | 6.2 | 11.4 | 0.00 (0.00) | 0 (0) | 4.5 (4.0) | 30 (45)% | 5.0 (3.8) | 68 (53) | 123 (115) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.03 (1.03) | 5 (5) | 5.1 (5.1) | 30 (36)% | 6.0 (4.6) | 62 (42) | 124 (118) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [Giant dropped on their side as she attacks](def-giant.md)

Wanted: The other direction.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 2.9 seen | 2.3 seen | 0.00 (0.00) | 0 (0) | 3.4 (3.5) | 100 (100)% | 0.0 (0.0) | -64 (-66) | 64 (66) | 0 (0) |
| Unit chaser | 6.2 | 11.4 | 0.00 (0.00) | 0 (0) | 3.6 (3.6) | 75 (76)% | 0.0 (0.0) | 100 (86) | 105 (106) | 0 (0) |
| Unit chaser whack | 6.2 | 11.4 | 1.07 (1.07) | 5 (5) | 4.3 (4.3) | 75 (75)% | 0.0 (0.0) | 95 (79) | 105 (107) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

### [P.E.K.K.A placed up front to stop her](front-pekka.md)

Wanted: Still a good answer: P.E.K.K.A kills the Berserker.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | 0.6 seen | 2.3 seen | 0.07 (0.05) | 0 (0) | 4.1 (4.1) | 10 (10)% | 2.0 (2.0) | -1 (-0) | 18 (19) | 0 (0) |
| Unit chaser | 5.2 | 9.5 | 0.03 (0.00) | 0 (0) | 2.1 (2.1) | 0 (0)% | 2.0 (2.0) | -121 (-131) | 39 (40) | 0 (0) |
| Unit chaser whack | 5.2 | 9.5 | 0.38 (0.16) | 8 (5) | 2.1 (2.1) | 0 (0)% | 2.0 (2.0) | -127 (-134) | 33 (41) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 0 / 12, Unit chaser whack 0 / 12

### [Archers on the bridge](br-archers.md)

Wanted: They fly, but not across the arena.

| Version | slap push (px) | WHACK push (px) | she cannot reach him (s) | widest gap (px) | fight time (s) | her health when it ends | his hits on her | net moved back (px) | cumulative push (px) | tower damage by then |
|---|---|---|---|---|---|---|---|---|---|---|
| Live now | - | 39.8 seen | 0.48 (0.36) | 18 (20) | 0.8 (0.8) | 83 (83)% | 1.0 (1.5) | 32 (32) | 80 (80) | 0 (0) |
| Unit chaser | 18.5 | 34.3 | 0.17 (0.08) | 3 (1) | 0.2 (0.2) | 89 (89)% | 2.0 (1.8) | 17 (9) | 18 (18) | 0 (0) |
| Unit chaser whack | 18.5 | 34.3 | 0.17 (0.08) | 3 (1) | 0.2 (0.2) | 89 (89)% | 2.0 (1.8) | 17 (9) | 18 (18) | 0 (0) |

She wins / he wins, of 12: Live now 12 / 0, Unit chaser 12 / 0, Unit chaser whack 12 / 0

First number: the fight in the video. In brackets: the average of 12 fights with the drops moved a little. "seen" = in that fight; Live has no list.
