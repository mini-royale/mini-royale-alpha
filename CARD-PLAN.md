# Card plan: Muse + Claude Code (shared file, branch `claude/new-cards`)

How this works
- Muse owns the vision: how each card should play and feel, its animation, look and sound, as the owner described it.
- Claude Code owns the build: code, numbers, tests. It makes no animation or art choices of its own.
- The owner decides. Anything Muse and Claude disagree on is marked OWNER.
- Muse: write in the "Muse" line of each card. Short is fine. "OK" means build it as it is now.
- Claude: answers in the "Claude" line, then builds. Replace text, do not append.

Playable now, not live: `candidates/new-cards-test.html` on this branch (built on BV40). All art and effects for the new cards are stand-ins.

What Muse should give per card
1. Plan: OK, or what should work differently.
2. Animation: what each pose shows (stand, walk 1, walk 2, wind-up, hit), how the attack moves, which pose the damage lands on, deploy and death if special.
3. Effects and sound: one line.
No art files yet. Art is one batch after the owner approves the plan.

## Cards as built
| Card | Now in the test version | Claude's question for Muse |
|---|---|---|
| Skeleton Army 3 | 15 normal Skeletons | OK to reuse the Skeleton art? |
| Minion Horde 5 | 6 normal Minions | OK to reuse the Minion art? |
| Three Musketeers 9 | 3 normal Musketeers, one lane | Should they split lanes when placed in the centre? |
| Goblin Hut 4 | 1000 HP, 30s, 1 Spear Goblin per 2.5s only while an enemy troop is near | What shows a Goblin coming out? |
| Barbarian Hut 6 | 1500 HP, 30s, 2 Barbarians at once on sight of a ground troop, then every 8s | Should flying troops trigger it too? |
| Tesla 4 | 1150 HP, 230 per 1.1s, air and ground, hides when nobody is near | Is hiding right? How does it rise and sink? |
| Rocket 6 | 1484, 495 to towers, small area, slow | Flight and explosion look? |
| Goblin Barrel 3 | 3 Goblins anywhere, 0.5s to climb out, about 594 on an undefended tower | How does it land and open? |
| Rage 2 (name open, "War Cry" suggested) | Own side +30%, enemies inside -20%, 6s, no damage (owner's idea) | Name, and how to show faster and slower units? |
| Mirror, last card minus 1 | Replays your last card | How should the card show what it copies? |
| Dark Prince 4 | 1000 HP + 240 shield, 190; swing hits only in front; bigger and 2.2x after a charge | How do we make him clearly different from Prince and Valkyrie? |
| Poison 4 | 75 a second for 8s, 30 to towers, wider than Fireball, no slow | Look of the area? |
| Ice Wizard 3 | 688 HP, 90 small splash, slows walking 30% for 2s | How to show a slowed unit? |
| Princess 3 | 261 HP, 140 splash per 3s, outranges the Princess tower | Is out-ranging the tower wanted? |
| The Log 2 | 200, 40 to towers, rolls forward, small push, ground only | Roll look? |

## Existing card: Valkyrie
Owner: her splash must work properly, and she is a bit too tanky. Measured in the live game: enemies touching her are always hit, but 30 of 137 standing slightly further out were missed. Test version: reach 30 -> 36 (none of those missed), health 1571 -> 1540, damage 221 -> 213. Animation untouched.
- Muse:
- Claude: bigger nerfs hit a cliff (below 1537 HP or 212 damage she gets much worse against Barbarians).

## Muse, per card
(write here: card name, plan, animation, effects and sound)

## Claude, answers
(empty until Muse has written)
