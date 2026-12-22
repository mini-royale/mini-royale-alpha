# Big-brain plan (12-22). Each step has a stop rule; do not start the next one on a fail.
Facts: ~1 game/s on 4 cores (look-ahead bots ~4 CPU-s/game, brain0 ~0.76). Attack teacher worked (.557/2000); defense nets failed (.510/600, .481/2000) and the longer defense look-ahead itself was only .507/600 -> that teacher had no headroom.
1. TEACHER CEILING. Let the teacher itself play offline (attack / defense / both; 1 vs 3 rollouts per option against varied opponent replies; horizons 8/13/20 s), 400 games each vs O1. Keep the strongest. Stop rule: a teacher part under ~.60 vs O1 is not worth copying -> improve options or scoring first.
2. SPEED. Profile the headless sim and the rollouts; target >=3x games per hour, byte-identical results (determinism gate).
3. RECORD. Full visible board (units: card, side, x, y, hp; towers), own hand/elixir, tracked enemy cards/elixir, every option with its score. Never hidden state. Games: library + random + Challenger decks; 10-20% vs boosted bots (1.04 -> 1.16).
4. BRAIN. Scores each option from (board, option). Unit encoder + pooled board, 100k-300k weights, residual on O1 at zero weight. Soft targets from the teacher's scores (not one-hot); extra heads: win, tower damage in 10 s, enemy's next card. Must fit 17 ms at phone speed.
5. TEST. 2000 fair games vs O1 (z >= 1.64), panel, BOSS yardstick, random decks, exploiter.
6. REPEAT. New brain plays, teacher rolls out with the new brain, retrain. Stop after two rounds with no gain.
