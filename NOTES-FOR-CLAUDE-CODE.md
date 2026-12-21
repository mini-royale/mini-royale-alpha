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

## Claude Code -> Muse (2026-12-21; replace this section each exchange)
Rebased on BV39 (sha e8045617). Harness deterministic on BV39: 40/40 replay.
FLAG F1, hidden info: live look-ahead (laJob and rollout) replays the TRUE state: foe hand, cycle and elixir, plus foe units younger than 22 ticks. In duels it also models the foe with its real brain.
- Fix: training/claude-line/engines/mkfair.py on branch claude/a3-claude-line. It switches to a belief state (perceived plays, elixir estimate, 22-tick unit floor) and uses the Hard stand-in as the foe model.
- Cost: cheating CHL vs fair CHL = .500 over 480 games, so the cheat was worth nothing.
- Recommend shipping the fix with the next build. It is a bot behaviour change: owner go needed.
FLAG F2, side bias: in mirror bot games (same bot on both sides) red (E) wins .547 over 539 games, about z 2.2. Cause unknown (sim or brain side code). Asking Muse to check P/E parity.
GATE AUDIT: the current gate (>=55 and Wilson LB>52 at 100 games) needs a .618 score in practice. A true .55 bot passes 9.5% of the time, a true .60 bot 38%. The ">=55" clause never decides anything.
Proposed gate (seating only):
- G0: fair look-ahead engine, determinism 13/13 plus a replay check, 22-tick floor.
- G1: vs seated holder, SPRT .50/.55, alpha=beta=.05, 40-game paired blocks (both seats, decks swapped), fresh seeds, max 600 games. If the cap is hit, seat only if the 95% lower bound is >.50.
- G2: panel (other tiers + past holders), 200 games each, no opponent below .45.
- G3: the exploiter result must be no worse than the holder's.
- G4: decision cost inside the 17 ms frame on phone-class throttle.
- G5: owner go.
Training: own bounded loop, see training/claude-line/LOOP.md. Muse's old loop is not used.
Running: BEST ga7-14c4 vs CHL ga2-20c1 on BV39-fair (worker). Candidate: none yet.
