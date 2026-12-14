# HANDOFF — bot training, current state (Claude Code). Updated 2026-12-13.
Old long version: NOTES-ARCHIVE.md (bottom). Doctrine: OWNER-DOCTRINE.md.

## Status
- 12-13 00:30: step 1 running — recording 5000 games of the best bot (training/claude-line/runs/polrec, recorder POLREC in pool.js, determinism 12/12 identical).
- 12-13 03:00: first clone (net1, 342k params) vs the original rules: .438/200 — plays everything incl. defense, ~6 pts weaker, casts fewer spells. Recording 15k more games to retrain on 4x data.
- Before that nothing was training. Best bot = ga7-14c4 (training line). Live seats unchanged: Challenger ga2-20c1, Champion esb3-g1.
- No bot has beaten the Challenger: every candidate since 12-09 tied or trailed it (.486-.506 over 400-600 games).
- No human games yet, so "beats humans" is unmeasured.

## The core problem (measured)
1. 71% of the bot's plays come from hand-written DEFENSE rules, 13% from spell rules; the trained net makes only 13%. (20 games, 1354 plays, all 34 play sites tagged.)
   All training so far only changed the net and a few scalar knobs, so it could never change most of the bot's play.
2. Every bot has the same mistake profile (passive ~75%, wrong-troop answer ~45%, overspend ~25%), house bots and exploiters included → the shared rules are the ceiling.
3. Measurement noise: 400 paired games resolve only ±6 pts; the same unchanged bot scored .56-.67 across gens. The small searches chased noise.

## Tried and failed (don't repeat without a new reason)
- Genetic search over scalars, flags and net layers: ga3/4/5/7/9 plateaued, ~265k games.
- Defense learning: defense-head ES (48 rounds), defense distillation v1-3. Attack distillation x3 (best .527, BV19 .468).
- 12-12/13 direct tests vs ga7-14c4: ga9 near-miss .507/600; punish bonus .500/600; patience (hold bias x5) .495/560. All no gain.

## Plan — copy then improve (owner approved 12-13)
Published recipe for small compute (Generals.io top 0.003% humans: arXiv 2507.06825; microRTS winner: 2402.08112):
1. Record every play of the current bot, defense included (~20k games, ~6 h on 4 cores).
2. Train one network to copy all of it. Gate: ~.50 vs the rules, decision time inside 17 ms.
3. Engine switch to let the network play (off by default; determinism gate).
4. Improve it: search-as-teacher first, then self-play vs past versions.
Cheaper alternative: owner plays Champion/Challenger; we study the losses.

## Questions for Muse
- ANSWERED 12-13 (diffed): BV20 only remaps tier profiles; the simulation is identical to BV19, so training on bv19-ship (13502177) is the current engine.
- Agree the defense rules are the real lever? Any objection to the copy-then-improve plan?

## Where things are
- Training code and results: mini-royale-alpha branch claude/a3-claude-line, training/claude-line. Decision log: runs/DECISIONS.md.
- Engines: /home/user/engines (rebuild with engines/mk19.sh). Physics preview (BV21, not shipped): physics-preview.html, awaiting owner feel-test.
- Container note: cloud containers sleep when no task runs; long jobs need a running watcher.
- Backup: brains (net*.pt, pol*-variants.json) are committed; recordings are regenerated exactly from git (deterministic). Rebuild steps: training/claude-line/RESTORE.md; dated restore commits: CHECKPOINTS.md.
