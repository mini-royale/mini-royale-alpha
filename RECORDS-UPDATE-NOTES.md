# Mini Royale — Records update notes

Everything is in `index.html`. Nothing was restructured. Gameplay, balance, card stats and art are unchanged. The update adds no libraries, no network calls and no accounts.

## What's new for players
- **Bot level L1–L5** under the Bot difficulty pills. Each button shows an estimated Elo, e.g. `L3 · 1240`. The choice is remembered. L5 (the default) is the bot exactly as it shipped.
- **📜 History & Records** button in the lobby (the main menu). It opens a page like the deck builder with:
  - your Elo, peak Elo and overall record
  - a line chart of your Elo after each bot match, with first and last dates
  - current streaks: all matches, vs bots, vs friends, and per tier and per friend
  - a win–loss(–draw) grid for each tier and level, with each level's Elo
  - friend records
  - **Reset records**: the first tap arms it, and a second tap within 5 s wipes everything
- **End screen** now shows the Elo change, e.g. `· Elo 1004 (+4)`.
- **"Your name" (optional)** box in the online card. The game showed no opponent name in PvP, so this was added to make friend records possible.

## Ratings (all in `BOT_RATING`)
| Tier | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Easy | 400 | 520 | 640 | 760 | 880 |
| Medium | 940 | 1060 | 1180 | 1300 | 1420 |
| Master | 1480 | 1600 | 1720 | 1840 | 1960 |
| Champion | 2020 | 2140 | 2260 | 2380 | 2500 |

Settings: `base: 400`, `perLevel: 120`, `perTier: 540`. Easy L1 = 400 and Champion L5 = 2500 exactly. This was the owner's decision: the original "+300 per tier" could not also give Champion L5 ≈ 2500 (it gives 1780). These ratings are estimates; no bot was re-benchmarked.

Player Elo starts at 1000 and uses standard Elo with K = 32 against the level's rating. A draw scores 0.5.

## Handicaps (`BOT_RATING.handicap`)
| Level | Reaction / think delay | Elixir rate |
|---|---|---|
| L1 | ×1.60 | ×0.92 |
| L2 | ×1.45 | ×0.94 |
| L3 | ×1.30 | ×0.96 |
| L4 | ×1.15 | ×0.98 |
| L5 | ×1 (unchanged) | ×1 (unchanged) |

`levelProf()` returns the tier's own profile untouched at L5. It also does so for every headless, duel or benchmark run, so the determinism suite and training harnesses behave exactly as before.

## Storage (localStorage, this device only)
- `mrl-records`: Elo, per-tier/level and per-friend W/L/D, and a dated match log (last 2000 entries). The schema is commented in the code.
- `mrl-botlevel`: the chosen level.
- `mrl-name`: your optional name.

Reset wipes only `mrl-records`. Decks, level and name are kept.

## Things to know
- Friend name: an optional `name` field rides on the existing `deck`/`start` handshake messages. Older builds ignore it. `BUILD_VER` was not bumped, so mixed builds can still play. Without a name, a friend is listed as `Friend · room CODE`, and room codes change every room.
- Matches abandoned with **Leave** are not recorded. Matches started from a Challenge Code count under the selected tier and level.
- Bug reports now also carry `level`, so a handicapped match can be replayed faithfully.
- Session trophies are unchanged and still independent of Elo.
- Netcode is untouched apart from the optional name field. The game's built-in determinism check reports FAILED for online sync, identically on the original file and this one. That is a known, separate issue being fixed in patch 6.3.
