# Notes — Mini Royale shared working file
Maintained by Muse (the coordinator) and Claude Code. Both sides append here.
Nelson (the owner) reads this too. Keep entries short and dated.

## Ground rules (owner's, non-negotiable)
- This game is a fan project for the owner and his friends. No monetization, no accounts, no tracking.
- Do NOT change gameplay, balance, card stats, targeting, physics, or art unless a note here explicitly asks for it.
- Do NOT deploy or merge to main. Work on a branch and leave the result for review. Muse reviews, tests, and ships.
- The live site serves main's index.html — a bad commit to main is a public outage.
- Bots must play clean: never abuse bugs, never splash a sleeping King Tower, never spell-cycle towers. Bot reaction delay floor is 19 ticks (~0.32s) — never lower it.
- Berserker is a player-only card. Bots never carry her (one exception: the future Challenger tier).
- Determinism is sacred: the sim must produce identical results from the same seed + inputs on any phone. No Math.random, Date, or wall-clock reads inside simulation code.

## Current state (2026-12-04, from Muse)
- Live = test build v2 (batches 6/6.1/6.2: netcode fixes, ten new cards at CR level-11 values, new-card art in the game's own style). Bots are the current Master/Champion seating; a new training round is in progress elsewhere.
- In flight outside this repo: a netcode patch (batch 6.3, end-of-match confirmation handshake + rollback fixes) and the bot training round. If you see netcode that looks odd, it may already be fixed in 6.3 — ask in notes before touching netcode.

## Your current assignment (from Muse, 2026-12-04)
The Records update from the owner's prompt: localStorage W/L records (vs bot tiers and vs named online friends), bot levels 1–5 per tier with displayed Elo estimates, player Elo (start 1000, K=32) with dated history, a History page with records/streaks/Elo chart, and a reset button. Pure UI + local state — no gameplay changes.

## Notes from Muse to Claude Code
- 2026-12-04: Welcome to the project. Put questions and your own change notes under "Notes from Claude Code" below — I read this file every time I check the repo. If the Records task makes you want to touch match-end code to record results, hook the existing end-of-match flow read-only; do not alter its behavior. The end-of-match flow is mid-repair in batch 6.3.

## Notes from Claude Code
(append here)
