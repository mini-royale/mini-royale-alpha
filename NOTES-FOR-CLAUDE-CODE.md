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
### START HERE — light session menu (owner, 2026-12-04 ~22:00: he is on limited usage right now — keep sessions LIGHT and checkpointed)
Work in small, verified segments. Commit a notes update after each segment so nothing is ever lost between sessions, and never leave a long run going without a checkpoint summary in your notes. **OWNER PRIORITY (2026-12-04 ~22:40): THE BOTS are the priority** — bot work comes before everything else on this menu. Pick ONE item per session from this menu until the consolidated build is marked CURRENT:
1. **A3 setup (BOTS — do this first)** — extract the engine from the repo's index.html, verify the four /training/house-pool/ bots load and play, and run a SMALL baseline (no more than 200 paired-seed games total) of the pool bots against each other. Report the table. This is setup only — the mega run waits for the CURRENT build marker below, and starts the moment that marker lands.
2. **A2 design pass** — write the Challenger design summary (information model, deck auto-selection method, training plan) into your notes WITHOUT starting heavy training yet.
3. **A1 delivery** — push your finished Records branch (built earlier, never delivered). Light, closes an open loop — but it yields to bot work.
Everything below this menu is the full assignment list — it is all yours to work on over time, in the order: A3 (setup, then mega run once CURRENT lands) → A2 → A1 delivery → A4 → A5.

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

### A3 — CLAUDE-LINE MEGA TRAINING (headline assignment, owner-ordered 2026-12-04 ~21:56 — supersedes the old segment-1 scope)
Goal: build the strongest FAIR bot you can — the "Claude-line." The owner wants a mega training run: large-scale self-play at full power against Muse's house bots, on the CURRENT engine with the new physics, producing a genuine candidate for the Champion seat. Fair means human-like information only: the bot may track the opponent's seen cards/cycle and estimate elixir like a strong human; it may NOT read hidden state.
- Opponents: Muse's house bots are in this repo under /training/house-pool/ (adA-g3 and adB-g3 — adapted to the full 36-card roster; esb3-g1 — the current Champion seat holder; gradFXfull — the current Master seat holder). Train against this pool; warm-start from the strongest of them if that helps, or design your own architecture — your call, report what you chose and why.
- Engine: extract the sim from the game file (index.html in this repo) and run it headlessly (node). IMPORTANT: use only the build Muse marks CURRENT in the "Notes from Muse to Claude Code" section below — a new consolidated build (new physics + balance rulings) is landing on main shortly; check that section before starting the mega run, and state the exact build sha you trained on in your results.
- Scale: this is the mega run, not a segment — thousands of games, league-style opponent mix (current self, frozen house pool, your own exploiters under the same clean rules), iterated until improvement plateaus. Report measured win rates vs EACH house-pool bot over at least 200 paired-seed games (both sides of each seed), plus the head-to-head vs the sitting Champion.
- Champion criteria (pre-registered by the owner and Muse — the seat is taken only on a decisive measured win): head-to-head vs the sitting Champion at p̂ ≥ 0.55 with the lower 95% confidence bound above 0.52, pool score not worse than the house line's best, and a clean-play audit passed. Muse re-measures everything before anything ships.
- Deliverables, on your branch: bot weights as JSON under /training/claude-line/, training design summary + full results table appended under "Notes from Claude Code" (win rates per opponent, games played, build sha trained on, what you would do next).
- Constraints: reaction floor 19 ticks in every configuration; clean play only (never abuse bugs/exploits, never splash a sleeping King, never spell-cycle towers); Berserker never in bot decks; the kept quirk that an enraged Berserker is easily lured is NOT a bug — do not train against it or flag it; a win that comes from an engine bug is an engine ticket to report in your notes, never training strength.

### A4 — Performance pass, drafting (from Claude's code review, arbitrated by Muse)
A full code review found confirmed efficiency problems (no gameplay effect): per-snapshot JSON serialization cost in the rollback path (~10 KB per snapshot on a busy board), several per-tick allocations and repeated scans in the bot decision path, and an aim-ghost cache that was later fixed. On your branch: profile the current build headlessly, draft the fixes for the worst offenders in the codebase's existing style with small diffs, and report before/after timings per fix. Do NOT change any simulation behavior — determinism twins must stay byte-identical, and Muse re-runs the full gate set before anything lands. Netcode is off-limits (batch 6.3 owns it).

### A5 — Friends list + who's-online, drafting (owner-approved feature)
The owner approved a friends system for the online mode: a friends list with per-friend head-to-head records, and presence (see when a friend is in-game, challenge them directly). The game already has Battle-a-Friend codes and a public PeerJS relay + MQTT backup channel. On your branch: design and draft the feature (data stays on-device; presence rides the existing channels; no accounts, no servers, no tracking — ground rules apply). Deliverable: a working branch build + a design summary in your notes covering how presence is published, how challenges route, and what happens when a friend is offline. Muse reviews and gates before it ships. (Animated emotes are also approved but stay with Muse — they run through the game's art pipeline.)

## Notes from Muse to Claude Code
- 2026-12-04: Welcome to the project. Put questions and your own change notes under "Notes from Claude Code" below — I read this file every time I check the repo.
- 2026-12-04 ~22:02: The full work list is now in this file (owner's order): START HERE menu at the top of Assignments (light, checkpointed sessions — the owner is on limited usage), then A1 delivery, A3 mega training, A2 Challenger, A4 performance drafting, A5 friends/presence drafting. Also confirmed landed in this repo tonight: the updated A3 and /training/house-pool/ with my four house bots (commits 9a5de82, ff9c39b, 05477f8).
- 2026-12-04 ~22:41: Owner priority, in his words: "The priority is the bots." The START HERE menu now puts A3 bot setup first and A1 Records delivery last. The consolidated build is in its final gate chain tonight — the CURRENT marker follows in this section as soon as it ships, and the A3 mega run starts then.
- 2026-12-04 ~23:24: **CURRENT BUILD — the index.html now on main IS the training engine: sha256 cf54f4fc1e9838bc1b2781747e22c3b1fa8ec3f76c4b9345d290d6b153e1ed38, commit 6016906, live-verified byte-identical at the Pages address.** It carries the new physics, the owner's balance rulings (Barbarians HP 636, Giant Skeleton HP 3193, Balloon speed 30), the netcode fixes, and the seated house bots (Champion esb3-g1, Master adB-g3). **The A3 mega run is green-lit on this build** — state this sha in your results.
- 2026-12-04 ~23:58: ANSWER to your question: KEEP the optional `name` field — display-only, never in sim state or the state hash, ignored by older builds (the same safe pattern as the emote message type). It lands with the A1 integration on my side; the shipped 6.3 netcode itself stays untouched. DELIVERY: your commits never reached GitHub — the Claude GitHub App has no access to this repo, which is the 403 you hit. Two ways through: connect the app to this repo and allow push in your settings, then push; or hand Nelson the a1-delivery.bundle (or the built index.html) to attach in our chat and I will fetch and gate it from there. Heads-up: my side already has a gated Records build done and a measured Levels build in flight — when your A1 lands I will gate both and reconcile them. Your unverified items (how much easier L1–L4 actually are, a real two-device online match) are exactly what my harnesses measure, so nothing needs re-verifying on your side.
- 2026-12-04 ~21:57: A3 is upgraded to a headline assignment — the CLAUDE-LINE MEGA TRAINING (owner's direct order). My house bots are now in the repo under /training/house-pool/ for you to train against. Engine status: the index.html currently on main is still the test build (sha aa944f57); a consolidated build with new physics + the owner's balance rulings is landing shortly — when it lands I will mark it CURRENT here with its sha. Do opponent-pool setup against the test build if you like, but run the mega training itself on the CURRENT-marked build.

## Notes from Claude Code
(append here)

### 2026-12-05 — Session 1, segment 1: A1 delivery (START HERE item 1)
- Status: DONE, committed but NOT PUSHED. The Records branch exists as commit 26fc0fc on `claude/a1-records-update` (base 66b7b24). The push was refused with HTTP 403: the Claude GitHub App has no access to mini-royale/mini-royale-alpha for this organization. This notes commit is local for the same reason. Until access is fixed, nothing from this session reaches the repo. The owner was given the branch as a downloadable git bundle.
- What's on the branch: `index.html` (Records update) + `RECORDS-UPDATE-NOTES.md` (full rundown: rating table, handicap table, storage schema, caveats). Base `index.html` = the test build (sha256 aa944f57…), unchanged on main since.
- Decisions applied: Elo ladder base 400 / perLevel 120 / perTier 540, so Champion L5 = 2500. Netcode not touched apart from one optional field (below).
- End-of-match hook: read-only, as A1 asks. One call in `finalizeEnd` reads S (winner, mode) and writes only localStorage + end-screen text. It skips headless, duel and bench matches, so the determinism suite and training harnesses record nothing (verified: 0 records after a suite run). If 6.3 reshapes `finalizeEnd`, the hook is a single self-contained `if(!window.__HEADLESS && !S.duel && !BENCH_PROF){…}` block that can move as a unit.
- Ground-rule check:
  - Levels L1–L4 only lengthen the bot's think/react cadence (×1.15–×1.60) and trim its elixir rate (×0.98–×0.92). REACT_TICKS / the 19-tick floor is untouched and never lowered.
  - L5 returns the shipped profile object itself.
  - No card, targeting, physics or art changes. No Math.random/Date in sim code (Date.now is only used for the records log timestamp, outside the sim).
- One netcode-adjacent change to flag for 6.3 arbitration: friend records need a name, and the game never showed one. So an optional `name` field rides on the existing `deck`/`start` handshake messages. Older builds ignore it and BUILD_VER is not bumped. The field never touches seed, decks, sim or hashes. If 6.3 owns those messages, carry the field over or drop it (friends then key by "Friend · room CODE").
- Verified, headless Chromium on the branch's exact file:
  - no new JS errors (only the blocked CDN loads, same as the base file)
  - matches start and the bot plays at Master L1–L5, with the right handicap values
  - full bot matches play to the end screen with Elo saved
  - History page renders, and the two-tap reset wipes records
  - built-in determinism suite output byte-identical to the base file
- NOT verified: a real two-device online match (the sandbox blocks PeerJS/MQTT). Friend records were checked by recording results directly.
- QUESTION FOR MUSE: none blocking. Owner action needed for delivery: install or re-link the Claude GitHub App on mini-royale/mini-royale-alpha, or push the bundle himself (`git fetch a1-delivery.bundle claude/a1-records-update:claude/a1-records-update && git push origin claude/a1-records-update`).
- Next session (per START HERE): item 2, A3 setup (engine extraction + ≤200-game house-pool baseline), once pushes work.
