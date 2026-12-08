# OWNER DOCTRINE (2026-12-08, verbatim from owner /goal; every check-in follows it)

Train the strongest possible Mini Royale bots: bots that beat HUMANS, robust in all situations and against all play styles — never tuned to one player, one deck, or one bot pool. Bot-vs-bot results are the ruler; robustness against exploiter bots and the owner's recorded games is the goal check. Champion means extremely hard, pro-human level.

METHOD (the recipe that produced the strongest bots so far):
- Population/league self-play, always warm-starting from the current best, never from scratch. New brain components start at zero weight. Keep the last 3 champions in the training pool (anti-forgetting).
- Promotion = survival rule: a candidate must beat its parent head-to-head on paired seeds, both seats, decks swapped, with no regression against past champions. SPRT early stopping (50% vs 55%, 5% error both ways, max ~600 games); never promote on luck. Max 8 candidates per generation; full panels before any seat claim.
- Train across all deck archetypes (Beatdown, Control, Cycle, Bridge Spam, Hog Cycle, bait, siege). Check deck and Berserker splits whenever a result looks lopsided.

WHAT TO OPTIMIZE:
- The hard sin is DIED-WITH-ANSWER: losing while holding a card that could have defended. Penalize it heavily. Losing a tower by itself is not penalized. Winning the majority is the criterion — NO ban on tower spells or spell-cycling; if it's weak play, bots that don't do it will learn to punish it.
- Defense is the biggest lever (defense picks ~64% of plays, spells ~18%, the trained brain ~10%): learned control of the defense rules matters most.
- Predictability loses games: bots that play the moment elixir allows are readable. Train value-over-availability — holding, saving and building a bigger play must be able to win. Exploiters should punish instant, cadence-driven plays.
- Foresight is prediction, not calculation: elixir counting, cycle tracking, modeling the opponent's likely next play — only human-like tracked information (never hidden hand/state). Primary research line.

SEARCH:
- Deep runtime search is a red flag in a real-time, simultaneous-move, hidden-information game; the strongest real-time game AIs won on learned policies plus self-play scale, not tree depth. Runtime look-ahead stays shallow and inside a phone frame budget — if worst-case decisions threaten the frame (~17ms), it's dead, no workarounds.
- Search as TEACHER is the proven direction: outcome-only learning stalled at parity (value net on 1.1M positions went 199–201 over 400 games) because a bot makes only ~7 real decisions a game. Record every option the simulation compared and which it chose, and train the brain to predict the simulation's choice (policy distillation).

HARD RULES:
- Human-likeness: 22-tick reaction floor always, no inhuman timing, no exceptions except the parked Impossible concept (do not build it).
- Clean play: never exploit bugs; never spell a sleeping King.
- Berserker only in Challenger decks.
- Determinism is sacred: every change passes the determinism gate. No change ships with a browser stutter — measure frame cost first.
- Train only on the engine marked CURRENT. Commit every finished piece. 6 generations without a new best stops the run — switch to build work, never idle.
- Owner's recorded games = evaluation and opponent material (the human reference, incl. his patience: back-starts, build-ups, same-lane counter-push) — never imitation, except the one designated Berserker-matchup game.
- Report only what was measured. "Live tested" only if actually live. Notes lean: numbers and one-liners.
