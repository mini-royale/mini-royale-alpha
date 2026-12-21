# OWNER DOCTRINE (v4, 2026-12-08 11:25 owner /goal; v3 + below; every check-in follows it)
v4 deltas: exploiter bots ARE the goal check ("a bot that only beats its own family is inbred"); cold start = distillation from current champions' games; PFSP pool sampling (weight opponents that beat you); a candidate that folds to exploiters never promotes, whatever its pool score; policy distillation for defense AND attack.


Build the strongest Mini Royale bots: bots that beat HUMANS, robust in all situations and styles — never tuned to one player, deck, or pool. Bot-vs-bot is the ruler; exploiters + owner's games are the check. Champion = pro-human level.

METHOD (proven recipe):
- League self-play, always warm-start from the current best, never scratch. Cold start = imitation-pretrain on the strongest available replays, then self-play. New brain parts start at zero weight. Last 3 champions stay in the pool.
- Promotion = survival rule: beat the league pool incl. past champions, with no clear loss to your parent (paired seeds, both seats, decks swapped). Test size (owner OK 12-21, replaces SPRT 50/55 max 600, which misses gains under ~5 pts): each small step = ~2000 fresh games vs its parent, keep if z >= 1.64 on seed pairs, drop if <= 50%, in between extend once to ~4000; stacked bot = final ~4000+ fresh games vs the current Champion plus the pool panel before any seat claim. Self-play: tens of thousands of games with 1000+ game checks. Max 8 candidates/generation; full panels before any seat claim. (owner amendment 2026-12-08)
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

## STANDING ORDERS (owner 2026-12-08 11:20) — full permission, all workstreams in parallel; route up only seat claims (full panel first), balance changes, player-visible changes beyond a gated bot update
- W1 TRAINING: league self-play per goal; attack-choice distillation; opponent-prediction inputs; loss-review stats (neg trades, poor answers, passivity, leak, overcommit; DWA stat only).
- W2 EXPLOITERS: persist+evolve with fresh ones; a DOMINATING exploiter STAYS as primary sparring partner until the line catches up — never retire for strength; remove only for bug/degenerate exploit. Build anti-instant-play exploiters.
- W3 STUTTER: (1) phone-class throttled measure; (2) price lighter look-ahead via strength gates; (3) else time-slice (~5 ms/frame, fixed-tick decisions, reaction floor); (4) Web Worker last resort with determinism proof. Report throttled cost + strength cost before shipping.
- W4 CHAMPION: ga3 best → full gate panel (pool, past champs, exploiters, owner games when available) → ship + re-measure labels.
- W5 LIVE: FormSubmit end-to-end over HTTPS (send + outbox); lobby/friends/rooms complete + stand-in tested + 2-device checklist ("live test pending"); Goblin cackle = one swappable DRAFT asset.
- Owner's games: NOT a dependency (owner 11:40). If any arrive via the repo = optional extra evaluation material; nothing waits on them, no design assumes them.
- W5 FormSubmit: first use sends an activation email to nelsonassistant@muse.ai; activation-required = expected, flag it, don't retry around it; receipt confirmed on Muse's side. Cackle: real recorded CC0 (OpenGameArt/Kenney) first, generate only if none.

## Token rule (owner 12-21, permanent)
Read only what the task needs: grep/headings first, then the relevant section or lines. Read deeper or search wider only when uncertain. Never load whole large files, raw logs, profiles or replays into context; summarize with scripts.
