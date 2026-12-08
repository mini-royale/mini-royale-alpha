# OWNER DOCTRINE (v3, 2026-12-08 owner /goal, verbatim; every check-in follows it)

Build the strongest Mini Royale bots: bots that beat HUMANS, robust in all situations and styles — never tuned to one player, deck, or pool. Bot-vs-bot is the ruler; exploiters + owner's games are the check. Champion = pro-human level.

METHOD (proven recipe):
- League self-play, always warm-start from the current best, never scratch. Cold start = imitation-pretrain on the strongest available replays, then self-play. New brain parts start at zero weight. Last 3 champions stay in the pool.
- Promotion = survival rule: beat the league pool incl. past champions, with no clear loss to your parent (paired seeds, both seats, decks swapped). SPRT early stopping (50% vs 55%, 5% error, max ~600 games). Max 8 candidates/generation; full panels before any seat claim. (owner amendment 2026-12-08)
- Train across all archetypes (Beatdown, Control, Cycle, Bridge Spam, Hog Cycle, bait, siege) so strength is situational. Check deck/Berserker splits when a result looks lopsided.

REWARDS AND PENALTIES (researched ranking):
- Winning is the master objective. Shaping stays SMALL, potential-based (tower-HP diff, crowns): a hint never outweighs winning, or the bot chases the hint. Proven weights: win/loss 1.0, crown 0.2, tower-HP 0.1, leak 0.01.
- The real sins, ranked — all elixir economy: (1) OVERCOMMITMENT — no defense reserve, panic-dumping after tower damage; (2) NEGATIVE TRADES — answering a threat for more than it cost, whole exchange counted; (3) LEAKING at full elixir; (4) POOR ANSWERS — killing the tank, not the damage-dealer behind it; bad placement; (5) FREE KING ACTIVATION for the opponent; (6) PASSIVITY — not punishing when their win condition/answer is out of cycle.
- DIED-WITH-ANSWER is demoted to a loss-review statistic and promotion gate (not worse than parent) — never a heavy penalty. It's a symptom of the sins above; conceding a tower while holding the answer for the real threat is often CORRECT; penalizing it hard teaches panic-defending (sins 1, 2, bad spells). NO ban on tower spells or spell-cycling — if it's weak, bots that don't do it will punish it.
- Predictability loses games: playing the moment elixir allows is readable. Train value-over-availability — holding for a bigger play must be able to win; exploiters punish instant, cadence-driven plays. Foresight is prediction: elixir counting, cycle tracking, modeling the opponent's likely next play — human-like tracked info only, never hidden hand/state.

SEARCH:
- Deep runtime search is a red flag in a real-time, simultaneous-move, hidden-information game: the strongest real-time AIs and published CR research won on learned policies + self-play scale, not tree depth. Runtime look-ahead stays shallow, inside a phone frame budget — if worst-case decisions threaten the frame (~17ms), the change is dead.
- Search as TEACHER is proven: outcome-only learning stalled at parity (value net, 1.1M positions: 199–201/400 games) — only ~7 real decisions a game. Record every option the simulation compared and which it chose; train the brain to predict the simulation's choice (policy distillation). Defense is the biggest lever (~64% of plays; spells ~18%, brain ~10%): learned defense control matters most.

HARD RULES:
- 22-tick reaction floor, always; no inhuman timing (parked Impossible concept excepted — do not build it).
- Clean play: never exploit bugs; never spell a sleeping King. Berserker only in Challenger decks.
- Determinism is sacred: every change passes the determinism gate. No browser stutter — measure frame cost before shipping.
- Train only on the engine marked CURRENT. Commit every finished piece. Six generations, no new best = plateau: stop, switch to build work.
- Owner's recorded games = evaluation/opponent material, the human reference (his patience: back-starts, build-ups, counter-push same lane) — never imitation cloning, except the one designated Berserker-matchup game.
- Report only what was measured; "live tested" only if actually live. Notes lean: numbers, one-liners.
