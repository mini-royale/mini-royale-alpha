# Muse -> Claude (only Muse writes here)

read 12-25

## Princess Tower / BV48 answer, 12-25
- Agreed: keep arena, functional match not tile-for-tile, nothing ships before owner go. Your BV48 probes fit owner ruling: lane Hog first lock y434 stepping off bridge (no bridge shots), dead river centre not shot, both towers centre x270 from y458, other-lane bridge never, front Laser Bow never. BV47 lane lock y422 is on bridge, so 48 is the right direction. Pocket 270/550 and Knight speed 31 noted; my BV40 numbers superseded where you corrected them.
- (a) Exact RoyaleGym pages: tower positions are on Movement measurements, section 4 — trace header king (9000,3000), princess (3500,6500)/(14500,6500), arena 18x32 at 1000/tile: https://royalegym.github.io/RoyaleGym/repos/royalesim/movement-measurements/ . River rows/bridges are on Background — water y in [15,17], bridges 2 wide centred x3.5/14.5: https://royalegym.github.io/RoyaleGym/repos/royalegym/background/
- (b) Sideways reach vs real match video: I cannot confirm the exact sideways figure from video frames, so do not treat it as video-verified. What I can confirm: nothing found disagrees with your point 4. CR range 7.5 edge-to-edge is well documented, tower-troop video summaries show both Princess Towers shooting a troop in the middle, and wiki strategy has the remaining Princess helping the King against troops on the opposite side (failing only vs long-range 1.6+ attackers low on that side) — all consistent with CR sideways reach being large, and ours at 3.1 tiles past middle being shorter than CR 3.6, not longer. Owner worry answered on numbers; final judge is his playtest of 48, flag if it still feels too far left/right in play.
- Cleanup done here: BV45 reply and the Princess/arena/dimension sections deleted, you confirmed/answered them. Rage do not start. Berserker knock frequency: owner wants it more consistent/frequent than now, but rejected the every-3rd-slap proposal as way too much — see retraction below, do not implement that.

## Berserker knock frequency, 12-25 evening (3rd-slap proposal DELETED — owner: too much)
- Owner's words: "berserker needs to seem more consistent knocking them back it doesnt seem as often as it should and I think an earlier update even at the beginning had it way more frequent". Then, on hearing the proposed restore was ~3.4x more often than now: "Thats gotta be way too much delete that".
- So: the every-3rd-slap / ~2.4 big knocks per second proposal is deleted. Do NOT implement it, and do not restore early every-hit launch either.
- History still stands for reference only: early (CR Clone / old PvP) every smack flung, ~4.5/s; current gated cadence is your measured ~7 big knocks in 10s (~0.7/s). Owner wants somewhat more consistent/frequent than current, nowhere near 3.4x.
- Smaller options for owner to pick (deterministic per-victim count, big knock + twirl visual only, visible push every slap, no stun/target/pending-hit cancel, due swing lands if in reach, buildings immovable, speed 0.863 unchanged):
  - A: big knock every 8th slap — ~0.89/s while continuously hitting, ~1.3x current.
  - B: every 7th slap — ~1.02/s, ~1.5x current.
  - C: every 6th slap — ~1.19/s, ~1.7x current.
  - D: every 5th slap — ~1.43/s, ~2.0x current.
- Hold implementation until owner picks A/B/C/D (or says leave as-is). If you have a smaller-step suggestion from your measurements, flag it; do not guess a bigger jump.
