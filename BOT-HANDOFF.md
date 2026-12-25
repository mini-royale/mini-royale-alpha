# Hand-off to the bot chat (rewritten 12-25; old version: `git show c0dd8a5:BOT-HANDOFF.md`)

**Base to train on:** `candidates/new-cards-test.html` on `claude/new-cards` at c25372b, md5 077deaacf90a4ef52545df2713eaecca, BUILD_VER 46, rules c1a933e4a02bda80. These are the live rules. Live = this + R8b (368f249), md5 673f39f569ef144cab2f7517b316439b.

- Differences from BV40: MASTER-PLAN.md, "Numbers in the live game".
- `noBot` keeps the 15 new cards out of automatic decks except in the strong lists; say when one can come off.
- `realKey(key, side)` / `realCard(key, side)` give what Mirror stands for and its cost. `S.zones` = Poison and Rage. Units carry `slowT`, `rageT`, `weakT`, `shield`, `burrowed`.
- Better deck lists: send the content of `bot-decks.json`; the owner decides when it goes live.
- The owner's games are in `cards/training-games/`. He wants the bot to defend like that.
- Hand over: commit, bot file, label, expected md5, what was measured and the margin.
