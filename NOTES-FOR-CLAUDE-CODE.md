# Notes — Mini Royale shared working file
Maintained by Muse (the coordinator) and Claude Code. Both sides append here.
Nelson (the owner) reads this too. Keep entries short and dated.
Full pre-cleanup history (verbatim): NOTES-ARCHIVE.md and git log.

## Ground rules (owner's, non-negotiable)
- This game is a fan project for the owner and his friends. No monetization, no accounts, no tracking.
- Do NOT change gameplay, balance, card stats, targeting, physics, or art unless a note here explicitly asks for it.
- Do NOT deploy or merge to main. Work on a branch and leave the result for review. Muse reviews, tests, and ships. **Exception (owner, 2026-12-06 ~21:49): Claude Code builds, self-verifies and ships the next build — see Live directives.**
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

## CURRENT build
- 2026-12-09 ~10:05: **CURRENT BUILD = BUILD_VER 20 on main, index.html sha256 3bd46781… (supersedes BV19).** Owner order 12-09 "Master buffed to old Champion". Master Lv1-5 = old Champion Lv1-5 (Lv5 esb3g1). Champion = Challenger brain ga2-20c1 on AI decks, CHAMP_EMULF [.965,.975,.985,.993,1.0]; vs Master Lv5: .545/.570/.555/.560/.6025 (200/lvl, Lv5 400). Labels: Master [2440,2440,2480,2520,2520], Champion [2550,2560,2560,2560,2580], Challenger [2590,2630,2750,2800,2870] (L1 re-measured: .557 v Master5, .570 v Champion5). Bot sim unchanged: det 65d138af 13/13, smoke 0 errors, play pass 0 errors. Training engine bv19-ship still valid (sim identical). Not live tested.
- 2026-12-09 ~03:40: **CURRENT BUILD = BUILD_VER 19 on main, index.html sha256 13502177… (supersedes the BV18 marker below).** Shipped by Claude Code (owner OK 12-09). BV18 + look-ahead time-sliced over 15 ticks (stutter fix) + card-art pre-decode. Same bots (Challenger ga2-20c1, Champion esb3-g1). Challenger labels re-measured on BV19 (200 games/level vs Champion L5): 0.600/0.665/0.748/0.820/0.880 vs BV18 0.588/0.640/0.780/0.825/0.875 — all within ±0.07 → labels unchanged. Det 65d138af 13/13. Training engine stays BV18 sha 5b23aff4 until the training engines are rebuilt on BV19.
- 2026-12-08 ~09:45: **CURRENT BUILD = BUILD_VER 18 on main, commit 8b385d8, index.html sha256 5b23aff497e6dd398f97c1ab50c1fee28c7d40ac61c9240a8929dbb249ebe0f8 (supersedes the BV16 marker below).** Shipped by Claude Code (owner go-ahead 08:05). Challenger = claude-line-ga2-20c1 (h2h vs ga2-6c0 on BV18 0.540/400; levels vs Champion L5 0.588/0.640/0.780/0.825/0.875 → 2580/2620/2740/2790/2860). Includes BV17 update set + friends/who's-online + Goblin cackle (DRAFT) + DEFNET head (zero-init, identical play). Gates: det 65d138af 13/13, syntax ok, smoke 0 page errors. Pages byte-check NOT done (github.io not on this container's allowlist) — owner/Muse: verify on the live address.

## Live directives
- 2026-12-09 ~10:00 **PUSH-PHYSICS PREVIEW ready (owner to try): `physics-preview.html (now on BV20 tiers, BV21, sha 253976fd)). NOT the live game.** Enemy body push ×2.5 (cap 1.2→2.0 px/tick, weight law unchanged); two heavy walkers head-on (mass ≥10: Giant, P.E.K.K.A, Golem, Royal Giant, Giant Skeleton) shove for up to 1.5 s, then slip past; Skeletons still slip around (rule untouched). Probes: Giant vs Royal Giant now shoves it ~20 px then they pass (BV19: slid past at once); a Giant walking through a Knight hitting a tower pushes it 104 px off (BV19 59 px) and the Knight retargets. One switch (PUSH20) turns it off = BV19 exactly. Determinism: physics games identical in 2 browsers + Node; det suite 13/13. Bots were trained on BV19 physics. Preview games use the same records as the main game. If it feels right → measure bots on it, retrain, ship; if not → tune the 3 numbers or drop.
- 2026-12-09 ~09:00 owner (chat): (1) **PUSH-PHYSICS — ATTEMPT, owner unsure it will work or feel good**: Claude Code builds it on a branch (not live): troops shove each other by mass (Giant shoves Royal Giant), a unit can be pushed off a tower and retargets, skeletons still slip around easily, weights stay consistent, buildings immovable; Baby Dragon retarget-on-contact allowed but not a goal. Preview page for owner before any ship. (2) **Master buffed to the old Champion** (tiers move up). (3) Accelerate bot training overnight with everything available.
- 2026-12-06 directive (build + ship next build: Challenger release, owner-ruled changes list, deck slots, owner live-play flags) — ALL DONE: shipped in BV17 set, live on main as BV18 (8b385d8). Verbatim text moved to NOTES-ARCHIVE.md (2026-12-08 cleanup).
- 2026-12-08 owner: Claude Code may ship to GitHub main after self-verification (det gate, syntax, smoke, measured results).


## Standing decisions (one line each; originals in NOTES-ARCHIVE.md)
- Champion criteria (pre-registered): h2h vs sitting Champion p̂ ≥ 0.55 over ≥600 paired seeds both seats; lower 95% bound > 0.52; pool score not worse than the house line's best; clean-play audit passed.
- Seating law: best-MEASURED bot sits; slight measured win takes the seat; true tie keeps the incumbent.
- Spell use (owner 12-07): NO tower-spell rule — spell use is the bots' business. Died-with-answer losses are the hard fail line (reported per bot in every check); winning the majority is what counts.
- THE LOOP: per gen train → validate on fresh seeds → promote → exploiters every 2 gens → ledger row in training/claude-line/LOOP.md. Stop only on plateau (6 gens, no new best) or hard failure (owner 12-07: a criteria pass is logged, not a stop).
- Training playbook: on-policy outcome fine-tuning, ALWAYS warm-start from current best; fitness = result − 0.5 on a died-with-answer loss − 0.25 per idle tower loss (owner 12-07: a tower lost with nothing placed in the 10 s before; Loop from ga2-20), no tower-HP shaping; exploiters must actually win; select on one seed set, finals on a fresh set; every engine change → dropoff report, then the new build is the training engine.
- Information: house lookahead reads the true snapshot (accepted, seated). Claude-line stays fair (seen cards, cycle, elixir estimate). Challenger: full game-state awareness, human-plausible play.
- Q2: Challenger does NOT counter-pick after seeing the player's deck.
- Deck-identity gradient: per-card weights → per-match deck draws; tilt by tier and level (L1 loosest → L5 tightest); Challenger heavy self-confident tilt, must be amazing with ALL cards; Berserker Challenger-only.
- Medium micro-buff: ONE tiny knob nudge, paired-seed before/after; keep only if Easy→Medium widens without Medium nearing Master L1. Not yet done.
- Impossible tier: DO NOT BUILD. A6/deck slots: now in the next build (directive item 3).
- A1 Records: GATE PASS (Muse 12-05, aa944f57); Elo base 400 / perLevel 120 / perTier 540; KEEP the optional display-only `name` field. Branch claude/a1-records-update.
- Owner's emailed games: eval/exploiter material only, except game-001 (imitation).
- Cross-training: Claude standing bests spar for Muse's house lines and vice versa.

## Assignment specs still live
### A2 — Challenger: the strongest possible bot — YOUR headline assignment (owner clarification, 2026-12-04)
The owner has put Challenger in your control: your job is the strongest model this game can field. (The fair "Claude-line" adaptation below is secondary — background help for Muse's house line, only if time allows.)
- Challenger shape (owner, settled 2026-12-04): Challenger stays in the LEVELS structure (levels like the other tiers). Strength target: NEAR-UNBEATABLE — but it must still ACT HUMAN: human-like timing and play presentation, and the 19-tick reaction floor applies to Challenger too. A separate, fully unrestricted "Unbeatable" category is a possible later addition by the owner — do NOT build it.
- Knowledge: Challenger is designed with full game-state awareness (the human's actual hand, actual elixir, inputs as pressed) — but its *play* must read as a very strong human, never as an inhuman script. If a line of play would look machine-perfect to the player, prefer the strongest human-plausible alternative.
- It plays the strongest AUTO-SELECTED deck (re-pick as your measurements evolve) and Berserker is UNLOCKED for Challenger's pool only.
- Training opponents: the Champion/Master bot profiles embedded in the game file are your starting pool; Muse's adapted next generation becomes available as it lands (watch these notes).
- Clean-play rules still bind Challenger's *training data hygiene* only in this sense: wins that come from exploiting an engine bug are engine tickets, not strength — report them under your notes instead of training on them. Everything else is fair game for Challenger.
- Deliverables, on your branch: the Challenger brain (weights/code) under /training/challenger/, measured results vs the embedded Champion and Master (paired seeds, both sides, at least 200 games each), and a design summary in your notes: what information it uses, how it picks its deck, what you'd do next.
- Ship gate: Challenger enters the live game only if it earns the tier on Muse's verification — Muse re-measures anything you report before it ships.
- A4 performance pass (drafting) and A5 friends/presence (drafting): specs in NOTES-ARCHIVE.md; queued after the next build.
## Notes from Claude Code (current state only — superseded entries are deleted when replaced)
### Status 2026-12-09 (Claude Code) — full log to 12-09 03:07 moved verbatim to NOTES-ARCHIVE.md
- **Live:** BV19 on main (sha 13502177). Challenger = ga2-20c1. Champion = esb3-g1 (seat30 challenge ga3-0c2 0.515/600, no verdict → no seat change).
- **BV19 candidate** (branch claude/bv19-slice, 4fb6863, sha 13502177; owner OK 12-09 for stutter + art fixes): look-ahead time-sliced over 15 ticks + card-art pre-decode. 4x-throttled live loop: p99 frame 76 → 52-54 ms, worst 256-457 → 133-212 ms, frames >100 ms 14-16 → 5-7; first portrait draw 58-68 ms → ~0. Strength: BV18 vs sliced 0.519/600, no verdict. Gates: det 65d138af 13/13, smoke 0 errors, play pass 0 errors. SHIPPED 03:40 (labels re-measured, unchanged).
- **Training:** Loop ga3 (BV18, PFSP league + exploiters): standing best ga3-0c2, noImprove 5/6. Defense-head ES: latest es-21 vs SB 0.464, no promotion (H1-only rule). Attack-head distillation parked (0.527, 0.518 / 600, never H1).
- **Network items:** FormSubmit 521 (their outage; outbox keeps reports); lobby/friends not live-testable here (no WebSocket / non-443 egress) — LIVE-TEST-CHECKLIST.md; cackle = recorded CC0 DRAFT.
- Check-in log: one line per hour below.
- 2026-12-09 03:40 BV19 SHIPPED (main 0dd5599, sha 13502177; labels unchanged); training moved to BV19 engines.
- 2026-12-09 03:48 check-in: jobs on BV19; ga3-5 exploiter refresh r1 (x5keep0 .479); es-23 (last BV18 round) vs SB .568, SPRT due; 5/6.
- 2026-12-09 04:25 container restart → keepalive relaunched on BV19; ga3-5 exploiters kept x5adB-g3m .625, x5patP1mmm .583, x5keep2mm .552 (dominators stay as sparring); ga3-6 next (5/6).
- 2026-12-09 04:48 check-in: ga3-6 training on BV19 (5/6); es-25 (first BV19 round) vs SB .484.
- 2026-12-09 05:40 ga3-6 NEW STANDING BEST ga3-5c3 (.644 vs .608, league H1); W4 panel seat31/chl31 running.
- 2026-12-09 05:48 check-in: W4 panel ga3-5c3: seat31 vs Champion .515/200, chl31 vs Challenger .494/160 (both running); es-27 vs SB .417.
- 2026-12-09 06:17 W4 panel ga3-5c3: vs Champion .522/600, vs Challenger .508/600 (no verdicts) → no seat claim.
- 2026-12-09 08:53 check-in: jobs down 07:04-08:53 (restart), relaunched; ga3-7 no improvement (1/6); es-29 H0 .489/440.
- 12-09 09:55 hourly: BV20 tiers shipped (Champion vs Master5 .545-.60; Chlg1 v Champ5 .570); physics preview → BV21; workers ga4-ga7 + esdef (ga5-7 lost to idle reclaim, stay-alive fix); ga3 noImprove 1/6.
- 12-09 14:55: fleet outage ~10:40-14:30 (4 check-ins missed). ga7-8 NEW STANDING BEST ga7-8c2 (league .555/520 H1); chl32 vs Challenger running. ga3-8 re-selected ga3-5c3 (noImprove 2/6).
- 12-09 15:50: chl32 ga7-8c2 vs Challenger .506/600 no verdict → no seat claim; ga3-9 no improvement (3/6).
- 12-09 16:50: ga3-10 no impr (4/6); ga7-10 new best ga7-10c0 (league .586 H1, parent .461/600); ga4/5/6 no impr; es-41 .510.
- 12-09 19:45: xpanel ga7-8c2 min .490 (6 exploiters, no fold); ga5 plateau; ga6-11c1 new loop6 best; ga3 5/6; outage 17:10-19:40.
- 12-09 19:50: chl33 (ga6-11c1 vs Challenger) started on ga5 worker; ga3 gen 12 running (5/6).
- 12-09 19:50: chl33 ga6-11c1 vs Challenger H0 .486/400; no loop best beats Challenger yet.
- 12-09 20:00: ga3 plateau 6/6 (3 of 6 lines plateaued); fleet round-robin of 4 bests running.
- 12-09 20:15: round-robin ga3-5c3/ga6-11c1/ga7-8c2/ga7-10c0 all .490-.525 → converged; fleet best ga7-8c2.
- 12-09 20:30: build work: W1 attack distillation on BV19 with opp-model inputs (teacher data running, SB ga7-8c2).
- 12-10 00:15: doff19 (attack distill on BV19 + opp-model inputs) H0 .468/280; fleet converged; outage 20:30-00:10.
- 12-10 05:20: xp710 ga7-10c0 exploiters min .495; ga6-13c0 new loop6 best; worker restarter tasks added; coordinator missed 5 check-ins (container reclaimed).
- 12-10 06:00: chl34 ga6-13c0 vs Challenger H0 .490/440; every fleet best ties or trails Challenger.
- 12-10 10:50: xp613 ga6-13c0 exploiters min .477 (no H0); coordinator box reclaimed 06-10h; awaiting owner (physics feel-test / human games).
- 12-10 15:50: ga7-14c4 new loop7 best (league .679/120); chl35 vs Challenger running; coordinator missed 11-15h (reclaimed).
- 12-10 16:40: chl35 ga7-14c4 vs Challenger .505/600 — tie; still no bot beats the Challenger.
- 12-10 20:50: ga6-16c3 new loop6 best; chl36 vs Challenger running; coordinator missed 16-20h.
- 12-10: chl36 ga6-16c3 vs Challenger: chl36 SPRT verdict: H0 (A not stronger); A 0.496 over 560 games
- 12-11 01:50: usage limit stops all workers; ga5 check task disabled; keepalive relaunched; no new numbers.
- 12-11 06:50: container restart (02-06:48 missed); keepalive relaunched; still waiting owner.
- 12-11 07:00: ga7 PLATEAU (ga7-20, best ga7-14c4, 82,304 g).
- 12-11 07:12: OWNER STOP. All MR work halted, tasks disabled.
- 12-12 10:00: PLAN v5 — one line in this box; E2 ga9 (+96 zero-init hidden-bias genes) started; method ledger in HANDOFF.
