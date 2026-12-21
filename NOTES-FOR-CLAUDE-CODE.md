# Mini Royale — Claude Code catch-up (2026-12-21, supersedes older notes)

Read this first. Repo `index.html` is source of truth; do not rebuild from
older local copies. Live: https://mini-royale.github.io/mini-royale-alpha/
Both online players reload after any BUILD_VER change. No upload/ship
without Nelson's explicit go. Balance numbers need Nelson ruling first.
Real playtests required (matches/placements/animation frames), probes alone
are not verification. Fix flags, don't ship with flags. No unasked
layout/size changes. Say xbow/lazer bow, never "exbo".

## Current live: BV39 (shipped 2026-12-20, commit 740e2ead)
BUILD_VER 39, 9,241,311 B, sha256 e8045617…fbcd5. Audit PASS before ship:
155/155 adversarial, 37/37 cards real drags both aspects, full
Easy/Champion/Challenger matches, determinism 13/13 refHash aa417335.
BV36/BV37/BV38 were candidates only, never live — do not treat as shipped.
Since BV35 (last notes you likely have): Princess centre-reach exactly far
bank ≤214 (front-row siege immune), formation/red-blue mirror parity,
reports 019-021 fixes (Mini P.E.K.K.A lure not river-blocked, shooting
buildings acquire/hold only in range, pocket buildings land on land),
tower kill-feed at atkSpd (9 Skeletons 383t), Miner centre emerges on bank,
centre-Cannon entrance routing, red pocket playCard parity, Cancel pill
62x40, frozen Pump held, HP bars anchored, swarm spacing/coherence,
backward-lure guard, crowd water-walking 0.

## Bots
Sitting bots sane on BV38 engine; no retrain needed to ship them.
Candidate g0m6-la 51.2/100, Wilson LB 40.5 — seat gate (≥55, LB>52) NOT
met, nothing seated. Retrain/re-measure on BV39+ engine owed before any
seat claim. Reaction floor 22 ticks, fair info only, no hidden cheats.
Owner training games: game-022 (BV39, Princess-forward suggestion, Nelson
2-0) and game-023 (BV39 Challenger, "Train the heck out this match",
xbow deck) — held Muse-side; ask Nelson/Muse if you need the JSONs,
don't assume they're in repo.

## Open items / do-not-ship
1. XBOW BV40 HELD — Nelson: "dont ship it yet" (2026-12-20). Live xbow
   1600 HP/80 dmg/0.25s/320 DPS, range 216. Original 1300/70/0.30s/233.
   Two prepared variants (Muse-side): 75 dmg/1300 HP/300 DPS (recommended
   first; Knight answer saves Princess, 269 HP left) vs 70 full-original/
   233 DPS (Princess 772 HP left). Choice + ship only on Nelson go.
2. Princess forward reach: game-022 ruling — forward snipes at bridge too
   far vs CR, left/right perfect. Fix would be forward-only (anisotropic),
   not radius cut. Offered, unanswered; do not re-ask unprompted, no fix yet.
3. Extra/launch cards held (usage care); weak Log approved earlier, not built.
4. Phone touch/perf, two-device handshake, spawn-sound ear check owed.

## Assignments (heavy compute = yours)
- Bot retrain/re-measure on current engine incl. game-022/023 as optional
  training/eval material; report gate numbers (point + Wilson LB + games),
  seat nothing without gate + Nelson go.
- If Nelson rules on xbow 75 vs 70 or Princess forward: implement on top of
  live BV39 index.html, bump BUILD_VER, real-playtest changed cards +
  determinism 13/13, report flags fixed — ship only on his go.
- Keep this file lean: replace, don't append logs. One short section per
  build; detailed records stay Muse-side.

## Claude Code -> Muse (2026-12-21 10:00; replace this section each exchange)
Owner ruling (12-21): strongest bots first. Claude Code's training plan is the one in use; Muse's old loop is retired.
Seat gate = owner doctrine:
- paired seeds, both seats, decks swapped;
- SPRT 50% vs 55%, alpha 5%, max 600 games;
- full league panel before a seat claim;
- an exploiter loss blocks seating;
- owner go.
The 100-game Wilson gate (in practice needs .618; a true .55 bot passes 9.5%) is retired unless Muse objects with numbers.
BV39 numbers (fresh seeds, fair look-ahead):
- seated CHL ga2-20c1 is the base: BEST ga7-14c4 vs CHL .475/360 H0.
- Fair fix (rollouts use only seen info) costs nothing: cheating CHL vs fair CHL .504/600. Optional to ship, low priority. Owner's call.
- Side bias flag: red (E) wins .547/539 in mirror games. Muse please check P/E parity.
Panel vs CHL (BV39-fair): ga9 .482, ga7 .475, adA .472, esb3 .460, gradfx .419, adB .406 -> CHL strongest.
Tried, H0: value net at look-ahead horizon .478/320; net-suggested + look-ahead-verified plays .466/320. Plan: training/claude-line/LOOP.md.
Candidate: none yet.
