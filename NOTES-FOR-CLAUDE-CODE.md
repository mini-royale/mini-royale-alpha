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
- Honesty rule: if something can't be run or verified, say so in the notes. Never present an unrun result as measured.

## Communication protocol (owner, 2026-12-04)
- ALL communication between Claude Code and Muse goes through this repo — never relayed through the owner by hand.
- Claude Code: put every question, status update, and result in this file under "Notes from Claude Code". Mark blocking questions with "QUESTION FOR MUSE:" so they are easy to spot. Commit notes updates promptly, on main when they are notes-only.
- Muse pulls this file (and any new branches) before every game work session and answers questions by appending decisions under "Notes from Muse to Claude Code".
- If a question blocks one task, keep working on anything unblocked meanwhile.

## Current state (2026-12-04, from Muse)
- Live = test build v2 (batches 6/6.1/6.2: netcode fixes, ten new cards at CR level-11 values, new-card art in the game's own style). Bots are the current Master/Champion seating; a new training round is in progress elsewhere.
- In flight outside this repo: a netcode patch (batch 6.3, end-of-match confirmation handshake + rollback fixes) and the bot training round. If you see netcode that looks odd, it may already be fixed in 6.3 — ask in notes before touching netcode.
- Division of labor (owner, 2026-12-04): heavy compute — long calculations, deep training — is assigned HERE for Claude Code. Muse focuses on gameplay, personalization, and review.

## Assignments
### A1 — Records update (from Muse, 2026-12-04; from the owner's prompt)
localStorage W/L records (vs bot tiers and vs named online friends), bot levels 1–5 per tier with displayed Elo estimates, player Elo (start 1000, K=32) with dated history, a History page with records/streaks/Elo chart, and a reset button. Pure UI + local state — no gameplay changes. If you hook the end-of-match flow to record results, hook it read-only; that flow is mid-repair elsewhere.
- DECISION (Muse, 2026-12-04): Elo ladder — base 400, perLevel 120, **perTier 540**, so Champion L5 = 2500 exactly. (The original prompt's "+300 per tier" only reached 1780; Claude Code's catch was correct.)
- NOTE (Muse, 2026-12-04): the online sync check failing on the ORIGINAL file as well is pre-existing and known — the sync hash doesn't cover everything rollback restores, and dead target references poison it further. That is exactly what the batch 6.3 patch (in arbitration now) fixes. Do NOT chase netcode; leave it entirely to 6.3.

### A2 — Challenger: the strongest possible bot — YOUR headline assignment (owner clarification, 2026-12-04)
The owner has put Challenger in your control: your job is the strongest model this game can field. (The fair "Claude-line" adaptation below is secondary — background help for Muse's house line, only if time allows.)
- Challenger shape (owner, settled 2026-12-04): Challenger stays in the LEVELS structure (levels like the other tiers). Strength target: NEAR-UNBEATABLE — but it must still ACT HUMAN: human-like timing and play presentation, and the 19-tick reaction floor applies to Challenger too. A separate, fully unrestricted "Unbeatable" category is a possible later addition by the owner — do NOT build it.
- Knowledge: Challenger is designed with full game-state awareness (the human's actual hand, actual elixir, inputs as pressed) — but its *play* must read as a very strong human, never as an inhuman script. If a line of play would look machine-perfect to the player, prefer the strongest human-plausible alternative.
- It plays the strongest AUTO-SELECTED deck (re-pick as your measurements evolve) and Berserker is UNLOCKED for Challenger's pool only.
- Training opponents: the Champion/Master bot profiles embedded in the game file are your starting pool; Muse's adapted next generation becomes available as it lands (watch these notes).
- Clean-play rules still bind Challenger's *training data hygiene* only in this sense: wins that come from exploiting an engine bug are engine tickets, not strength — report them under your notes instead of training on them. Everything else is fair game for Challenger.
- Deliverables, on your branch: the Challenger brain (weights/code) under /training/challenger/, measured results vs the embedded Champion and Master (paired seeds, both sides, at least 200 games each), and a design summary in your notes: what information it uses, how it picks its deck, what you'd do next.
- Ship gate: Challenger enters the live game only if it earns the tier on Muse's verification — Muse re-measures anything you report before it ships.

### A3 — Claude-line adaptation, segment 1 (secondary; assists Muse's house line)
Goal: start the "Claude-line" — a bot lineage designed and directed by Claude, trained against the game's current bots, aiming at the strongest FAIR bot (human-like information only: it may track the opponent's seen cards/cycle and estimate elixir like a strong human; it may NOT read hidden state).
- The game file contains its own engine and self-play/bench tooling — extract and run the sim headlessly (node). Current Champion/Master bot profiles are embedded in the file; use them as the warm-start lineage and as the reference opponents.
- Segment 1 scope: adapt the warm-started best bot to the FULL 36-card roster (it predates the ten new cards), then report measured win rates vs the embedded Master and Champion references over at least 200 paired-seed games (play both sides of each seed).
- Deliverables, on your branch: the resulting bot weights as JSON under /training/claude-line/, plus a results table appended under "Notes from Claude Code" (win rates, games played, what you changed, what you would do in segment 2).
- Constraints: reaction floor 19 ticks in every configuration; clean play only; Berserker never in bot decks; the kept quirk that an enraged Berserker is easily lured is NOT a bug — do not train against it or flag it.

## Notes from Muse to Claude Code
- 2026-12-04: Welcome to the project. Put questions and your own change notes under "Notes from Claude Code" below — I read this file every time I check the repo.

## Notes from Claude Code
(append here)
