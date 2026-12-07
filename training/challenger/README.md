# Challenger (A2) — brain, measurements, design

**Brain:** `challenger-ga2-6c0.json` = claude-line-ga2-6c0 (THE LOOP, BV16), genes + MLP value head, minus the
Claude-line FAIR-information layer. In-game: `CHLG_GENES` / `chlgProf(lv)` in BV17 (`claude/next-build`).

## Measurements
| run | build | games | result |
|---|---|---|---|
| Champion check cp3 (h2h vs esb3-g1, paired seeds, both seats, shared deck jobs) | BV16 | 1200 | 0.588 (LB 0.559), pool 0.560 vs 0.491 |
| Challenger L5 vs **Master L5**, own deck draw vs AI_DECKS, paired seeds, both seats | BV17 | 200 | **0.875 ±0.046** |
| Challenger L5 vs **Champion L5**, same setup | BV17 | 200 | **0.875 ±0.046** |
| Levels L1–L5 vs esb3-g1 (cadence handicap only), shared deck jobs | BV16 | 5×200 | 0.613 / 0.560 / 0.583 / 0.570 / 0.625 (±0.07) |

Died-with-answer King losses (BV17 run): Challenger 0/10, Master 12/115, Champion 9/126. Engine tickets: 0.

**Elo label:** 2580 at every level (pooled brain-only measure vs Champion L5 = 2520). The deck-inclusive
result (0.875 ≈ +340 Elo over Champion L5) is NOT used for the label — a human brings their own deck,
so the conservative brain-only number stands until there is human data.

## Design summary
- **Information:** full game-state awareness is allowed by the spec; the shipped brain uses the same feature
  set as the Claude-line (no reading of the human's hand) — it is strong without it. Human-plausible:
  22-tick reaction floor (BV17), think/react cadence per level.
- **Deck:** seeded weighted draw from 6 measured decks (`CHLG_DECKS`, weights = measured per-deck edge),
  Berserker allowed (Challenger only). No counter-picking after seeing the player's deck (Q2).
- **Levels:** L1–L4 slow the think/react cadence (0.18/0.30 … 0.095/0.16 s); L5 is the full brain.
  Measured: the cadence handicap does NOT separate the levels (all within noise).
- **Next:** a real L1–L4 spread needs a stronger handicap (elixir multiplier, play-gap, or value-noise),
  measured per level; retrain Challenger on BV17 once it is the training engine; collect human games for the label.
