# Claude-line improvement loop (BV39+, 2026-12-21) — bounded, every step has a stop rule

Engine: live index.html + engines/mkfair.py (fair look-ahead). Determinism replay check after every engine edit.
Measure: sprt.js (paired seeds, both seats, 66-deck lib, fresh seed range per test, never reused for training).

## Budget and stop rules (apply to every step)
- One idea = one SPRT (.50/.55, α=β=.05, max 600 games). H0 -> idea dropped. No re-runs with tweaks unless a bug is diagnosed and logged.
- Global stop: 3 ideas in a row end H0, or 24 h of compute with no H1 -> STOP, write results to notes, wait for owner. No scheduled self-wakeups.
- Every job has a fixed size. Nothing runs open-ended.

## Owner ruling 12-21
Strongest bots first. Fairness is the target but low priority (fix measured free). Old bots are the league pool.
Gate = doctrine SPRT (see main notes).

## Steps (in order; skip forward only on the stated result)
0. League panel: old bots vs CHL on BV39 (worker, 200 games each). Best ones = PFSP opponents and gate panel.
1. Baseline on BV39-fair: BEST (ga7-14c4) vs seated CHL (ga2-20c1). Result picks the base bot.
2. Record 5000 base-bot games on BV39-fair (~2 h); train policy+value net (~1 h).
   Pass: value held-out log-loss beats the "tower-HP only" baseline. Fail -> drop learned value, go to 4.
3. Search ideas, one SPRT each vs base bot:
   a. value net replaces evalFor at the look-ahead horizon;
   b. net's top-3 plays added to the look-ahead candidates.
4. Distill: retrain net on the winning searcher's choices (warm-start from the previous net, not scratch), games vs the league pool picked by PFSP; at most 3 rounds; stop at the first round that ends H0.
5. Candidate -> full gate (NOTES-FOR-CLAUDE-CODE.md) -> notes for Muse/owner. Seat only on owner go.
