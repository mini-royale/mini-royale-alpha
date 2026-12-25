# Hand-off to the bot chat (rewritten 12-25; old version: `git show c0dd8a5:BOT-HANDOFF.md`)

**Base to train on:** `candidates/new-cards-test.html` on `claude/new-cards`, md5 fcf542b36ea159de3e2778e006ff8403, BUILD_VER 44, rules f06f1b7a83c59bec. These are the live rules. Live = this + R8 (5fba3be), see MASTER-PLAN.md.

- Differences from BV40: MASTER-PLAN.md, "Numbers in the live game".
- `noBot` keeps the 15 new cards out of automatic decks except in the strong lists; say when one can come off.
- `realKey(key, side)` / `realCard(key, side)` give what Mirror stands for and its cost. `S.zones` = Poison and Rage. Units carry `slowT`, `rageT`, `weakT`, `shield`, `burrowed`.
- Better deck lists: send the content of `bot-decks.json`; the owner decides when it goes live.
- The owner's games are in `cards/training-games/`. He wants the bot to defend like that.
- Hand over: commit, bot file, label, expected md5, what was measured and the margin.
