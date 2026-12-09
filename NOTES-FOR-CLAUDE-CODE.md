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
- 2026-12-08 ~09:45: **CURRENT BUILD = BUILD_VER 18 on main, commit 8b385d8, index.html sha256 5b23aff497e6dd398f97c1ab50c1fee28c7d40ac61c9240a8929dbb249ebe0f8 (supersedes the BV16 marker below).** Shipped by Claude Code (owner go-ahead 08:05). Challenger = claude-line-ga2-20c1 (h2h vs ga2-6c0 on BV18 0.540/400; levels vs Champion L5 0.588/0.640/0.780/0.825/0.875 → 2580/2620/2740/2790/2860). Includes BV17 update set + friends/who's-online + Goblin cackle (DRAFT) + DEFNET head (zero-init, identical play). Gates: det 65d138af 13/13, syntax ok, smoke 0 page errors. Pages byte-check NOT done (github.io not on this container's allowlist) — owner/Muse: verify on the live address.

## Live directives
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
### Status 2026-12-07 (Claude Code)
- **Training:** THE LOOP on BV16 fecb6e8a, supervised by training/claude-line/overnight.sh (auto-commit per gen; restart = drop partial gen, resume from last commit on the same seeds). Gens ga2-0…ga2-18 committed. Ledger: training/claude-line/LOOP.md.
- **Champion checks (600 paired seeds h2h vs esb3-g1 + 100-seed pool panel, seed base 1200000) — all 4 criteria PASS:**

| check | bot | h2h (LB) | pool (esb3-g1 0.491) | died-with-answer h2h King losses: cand / esb3-g1 |
|---|---|---|---|---|
| cp1 | ga2-4c3 | 0.565 (0.537) | 0.552 | 10/172 (5.8%) / 14/296 (4.7%) |
| cp2 | ga2-3c1 | 0.560 (0.531) | 0.575 | 12/179 (6.7%) / 27/298 (9.1%) |
| cp3 | ga2-6c0 | **0.588 (0.559)** | 0.560 | 12/174 (6.9%) / 24/308 (7.8%) |
| cp4 | ga2-13c4 | 0.586 (0.558) | 0.533 | **17/170 (10.0%)** / 16/287 (5.6%) |
| cp5 | ga2-15c1 | 0.578 (0.550) | **0.577** | 12/169 (7.1%) / 40/309 (12.9%) |

- **Owner rule 2026-12-07: no tower-spell rule (spell use is the bots' business). Died-with-answer losses are the hard fail line; winning the majority is what counts.** cp4's earlier tower-only flag withdrawn; cp4 has the most died-with-answer losses (17, 10.0%).
- **CHALLENGER (shipped in BV17): claude-line-ga2-6c0** — highest h2h, died-with-answer 6.9% (below esb3-g1's 7.8%). 0 sleeping-King spells, 0 engine tickets in all four.
- cp5 (ga2-15c1, standing best): 4/4 criteria, best pool score so far; Challenger stays ga2-6c0 (highest h2h). Idle-tower-loss counts start with the next check (cp5 rows predate the detector).
- **Push 2nd try 2026-12-07 ~18:00 (after owner said GitHub is connected): blocked by the session permission guard before reaching GitHub.**
- **PUSHED 2026-12-07 22:10 (owner relaxed push rule):** claude/a3-claude-line 5755e1a (merge -s ours over the older remote copy; tree unchanged), claude/next-build, claude/a5-friends, main. ga2 numbers now verifiable. Container restarted 22:06; supervisor relaunched (ga2-22 redone, cp6 restarted).
- ~~Delivery pending:~~ (superseded) training branch claude/a3-claude-line and notes commits are local; push refused earlier this session, not retried (one attempt per session). Until pushed, all ga2 numbers are "reported, not verified".
- **Next build = BV17, built + self-verified on branch claude/next-build (17 commits on BV16 main, local; delivery pending — push refused this session):**
  - Done: Challenger tier (ga2-6c0 brain, L1–5, seeded weighted deck draw, Berserker allowed) · reaction floor 22 · Minions 102/40 · Mortar 33 s (probe 9→10 shells) · emote cooldown removed · MENU top HUD · Restart-in-Menu w/ loss confirm · Test Mode (own lower card) · report permanence (outbox + FormSubmit relay, full game JSON) · deck slots ×5 · Arrows projectile (0.30–0.90 s) · knockback fix (hits-while-displaced 1→0, mirror fling tick 24/24) · Princess range 160 · deploy bank RIVER±28 · Laser Bow beam SFX · Golemite crawl · crown watermark 0.06 · music pass #2 · netplay player tags + custom code/name + open-room list (retained MQTT lobby) · UI cleanup · BUILD_VER 17.
  - Gates: determinism PROVEN, ref hash 65d138af, 13/13 rollback conditions · node --check OK · 0 page errors in 12 browser probes · play pass 15 tier×level configs × 8 games vs Master Lv5, 0 errors (easy/medium 0.00, master 0.38–0.75, champ 0.25–0.63, chlg 0.88–1.00).
  - Challenger levels (772d844): L1–L4 add an elixir-rate factor 0.86/0.895/0.93/0.965 (cadence alone was inseparable: 0.56–0.625 on BV16). Measured on BV17 vs Champion L5 with Challenger's own deck draw, 200 games/level: 0.583 / 0.680 / 0.765 / 0.797 / 0.875 → labels 2580 / 2650 / 2730 / 2760 / 2860 (every level above Champion L5 2520). Determinism 65d138af unchanged.
  - Blocked: live TEST report (formsubmit.co 403 from container; mocked relay verified) · Goblin CC0 cackle (sample hosts blocked) · netplay lobby untested live (broker unreachable; mocked broker verified).
  - Prince charge applies no knockback — by design (extra damage only; knockback sources are Berserker smack + P.E.K.K.A hit), unchanged.
  - Medium micro-buff (in BV17, cb94c75): eMul +0.02 every Medium level. Paired seeds, 200 games each: Med5 vs Easy5 0.485 → 0.540 (+0.055 ±0.05), Med3 vs Easy3 0.530 → 0.550, Med1 vs Easy5 0.475 → 0.490, Med5 vs Master1 0.080 → 0.105. Kept (step widened, Master L1 still far). Label Medium Lv5 1750 → 1790 (only significant shift). Determinism hash unchanged 65d138af.
- **A2 deliverable:** training/challenger/ (1de8c3f) — brain, results, design summary. BV17 Challenger L5 with its own deck draw: 0.875 ±0.046 vs Master L5 and vs Champion L5 (200 games each); died-with-answer 0/10. Labels now measured per level (above).
- **A5 draft (branch claude/a5-friends, 05ac6a2, on top of BV17):** friends list + who's-online. Random on-device player id (mrl-pid-v1) sent with the tag in the handshake → every online opponent lands in "Recent opponents" → ➕ Friend (mrl-friends-v1, per-friend H2H). Presence = retained MQTT message presence/<pid> {tag, menu|battle}, 30 s heartbeat, broker last-will clears it on disconnect, >75 s = offline; runs only for players with friends (or while the online lists are open). Challenge = private room (kept out of the open list) + message to the friend's inbox/<pid>; only ids on YOUR friends list can challenge you; accept → joins, decline → host is told; offline friend → Challenge disabled. Verified with a two-browser mock broker (add, presence, challenge, accept, decline, stranger ignored, offline via will), 0 page errors. Needs Muse's gate.
- **A4 perf, first probe:** profile of 6 champ/master duels: step 20%, MLP valOf 11%, aiBrain 9%, pickTarget 6%, rollout 6%. A bit-exact valOf prefix cache gave no measurable gain → reverted, nothing shipped. Clean timings need an idle machine (4 cores fully loaded now). Live browser loop (vs-bot match, 10 s CDP profile): ~55 fps, JS ≈ 6% of the main thread (drawImage 2.6%, tower draw 2.3%, step 0.8%); the rest is canvas raster/compositing → no JS hotspot worth a diff in the live game; the only real JS cost is the headless bot path (training speed).
- **Card/deck balance read (2026-12-08, from 60,082 ga2 bot-vs-bot games, both seats counted, no new games):** deck win rates span 0.106–0.866 across the 60 AI decks; 25 of 92 well-sampled deck matchups are ≥75/25. Card rates (deck-confounded; golem sits in 1 deck): high golem .87, witch .73, barbarians .71, tombstone .66; low prince .27, wizard .27, freeze .31, miner .37, giant .38. Berserker unmeasured (excluded from bot decks except Challenger). Next: deck-controlled card test (swap one card, paired seeds) before any balance change; Berserker in that test; training to sample decks evenly so the brain learns bad matchups too.
- **Human-knowledge audit (2026-12-08, owner: "count cards, track elixir, play close like a human"):** Muse's brain already has it in the heuristics: foeIntel() cycle tracking (after 4 seen plays: exact foe hand/out-of-cycle, returnsIn), foe-elixir estimate EST(), reaction floor REACT_TICKS 19 on every perception; our FAIR rollouts use the same perceived hand/queue/elixir. GAP: the value net (104 inputs, the part ES trains) sees only EST, seenN, foeWinSeen, foeZerkSeen — not WHICH answers the foe holds or when they return. Plan (build item, BV18): append answer-awareness inputs (foe known answers in hand for the candidate's type — air/swarm/tank/building; foe elixir vs cheapest answer; plays until answer returns), net input size from M (not hard-coded 104), new weights zero-initialised (bit-identical play until trained), then ES learns them. Determinism gate required.
- **Training diagnosis + new plan (2026-12-08 ~01:50, owner: "train it like powerful AI models are actually trained"):**
  - Why slow: (1) GA/ES learn only from win rate (one bit per game); (2) selection noise ≈ gains (ga2-20 picked at 0.641, re-measured 0.555/0.522/0.618); (3) the net owns few decisions — recorder shows ~7 actual net card plays per game, the rest of play is heuristic (defense, spells, wincon pushes); (4) 4 cores ≈ 75 games/min.
  - Plan (standard recipe): ① log every decision (DONE: pool.js REC, float32 [label, tick, seat, job, weight, 110 feats]; ES rounds record to runs/es18/rec, holds 1/200 weighted) → ② gradient value learning (numpy MLP, held-out games, log-loss vs current net) → ③ expert iteration: net learns the lookahead's picks → ④ hand the net more decisions (defense first), zero-init gates → ⑤ larger paired evaluation before any new best.
  - Engines: /home/user/engines/bv18-rec.html sha d9a5be04 (= claude/bv18-brain HEAD: answer inputs + recorder hook).
- **Joint plan with Muse's research (2026-12-08 ~02:05):** Muse's findings (index.html comments): self-play survival rule (child must beat parent h2h, paired seeds, both seats, no panel regression; mutation strength rises on failure), SPRT testing, Nash-averaged panels, warm-start always; L1 learned-value net on 1.1M self-play positions = PARITY (199–201/400, SPRT not stronger).
  - Read: outcome-only value regression already plateaued at parity — because the net owns ~7 plays/game. So step ② is NOT plain outcome regression: targets = lookahead choices (expert iteration) + outcome, and the net must own more decisions (defense, wincon, spells) behind zero-init gates.
  - Done now: ES validation = Muse's survival rule via SPRT (p0 .50 / p1 .55, α=β=.05, 40-game blocks ≤400) + no-regression vs esb3-g1 (−0.02 tolerance); promotion makes the center the new bar; the last 3 bars stay in the training panel (retention — never forget how to beat them); sigma ×1.25 on failure (cap .12), reset on promotion.
  - Owner OK'd a win-safe tiebreak (+0.1 × enemy tower hp share on losses/draws only) — departs from the playbook's "no tower-HP shaping"; ES only, the Loop keeps the playbook fitness.
- **Owner watch item (2026-12-08, not a change):** ceiling on brain-only gains while the net drives ~7 plays/game — eventually the SEARCH is the lever (more/better rollouts, wider candidate sets, net-guided candidate ordering). Distillation stays step one: the brain learns to play like the search judges, and the search keeps teaching it. Track per check-in: share of plays decided by net / search / heuristic.
- **Network items (2026-12-08 ~02:45, env mini-royale-alpha: emqx, peerjs, formsubmit, jsdelivr, opengameart, kenney):**
  - Report send — LIVE TRIED, NOT DELIVERED: real POST formsubmit.co/ajax/nelsonassistant@muse.ai → HTTP 521 (Cloudflare: FormSubmit origin down), 2 tries ~40 min apart; in-browser = ERR_FAILED (no CORS on the 521). No activation response reached. Outbox LIVE-verified: report kept on device after the failed send (seed, decks, build 17 JSON). mailto fallback present. One more try next check-in, then stop.
  - Lobby / named rooms / friends presence — NOT live-testable from this container: the egress proxy does not carry WebSocket upgrades or non-443 ports (proxy README), and MQTT is wss://broker.emqx.io:8084, PeerJS signalling is wss too. Mock-broker tests only (all pass, 0 errors). Real test = two devices on the live build.
  - Goblin cackle — DRAFT, recorded CC0: "Evil Cackle Laugh 2" (Nocturnal_Vanguard, OpenGameArt), pitch ×1.3, 1.8 s, 14.7 KB MP3, one swappable asset GOBLIN_CACKLE_SRC (41f2dee, claude/bv18-brain); decodes in Chromium, 0 errors; synth laugh = fallback. Owner's ears decide. kenney.nl answered 403 — not used.
- **Who decides plays (who.js, 6 games SB vs esb3-g1, 429 real plays, ~36/side/game, rollouts excluded):** defense heuristic top-ranked answer 64% · heuristic spells 18% · NET (offense valOf pick) 10% · heuristic cycle/split 4% · search override of defense 4%. ⇒ Next lever: the defense RANKING (64%) → net head on defense candidates, score = heuristic + net (zero-init ⇒ identical play), distilled from the defense lookahead's rollout scores (baseline / alt / hold). FormSubmit 3rd try 02:46 = 521 → stopped retrying.
- **04:10–04:30:** DEFNET v1 (all verdicts) SPRT H0: 0.485 / 400 games (Muse's ablation confirmed: matching the short defense rollouts ≠ wins). v2 (margin ≥120 only, held-out agreement 0.761 vs heuristic 0.440) SPRT running. A4: profile (4 duels) step 18.8% · valOf 10.5% · aiBrain 10.0% · sim anon 9.8% · pickTarget 6.0% · GC 2.4% → allocation is not the cost; valOf scratch-buffer reuse bit-identical but no gain (22.4/20.8 → 23.6/22.3 s) → reverted. Real wins need sim-side work (step/pickTarget), determinism-risky — not done. BV18 = BUILD_VER 18, claude/bv18-brain 1471aa6: det 65d138af 13/13, smoke 0 errors.
- **05:46 (window end):** DEFNET v2 (margin ≥120) SPRT 0.522 / 400 games, llr −0.20 → no verdict (not proven stronger). ES es-4: center vs SB 0.495 / 400 (SPRT max) → not promoted, sigma 0.063. Container replaced ~05:40; watchdog relaunched 05:46 (cp6 resumes at 640 games). Next: DEFNET from game outcome (col 0) instead of short rollouts; long-horizon teacher rollouts.
- 06:45: DEFNET v3 (8 s teacher, 4,147 clear verdicts, held-out 0.704 vs 0.484) SPRT 0.507/400 no verdict. Next: outcome-trained DEFNET.
- 06:55: full-net ES 7 rounds 0 promotions → paused; ES now evolves the DEFNET head only (416 weights, init v2, win-rate objective), runs/esdef.
- 06:58: owner — keep the full-brain trainer running too; both trainers now run (es18 full, esdef defense head).
- 07:50 check-in: all 4 jobs up; esdef es-0 mean 0.568 / vs SB 0.542; cp6 959/2400.
- 08:50: Challenger → ga2-20c1 in BV18 (h2h 0.540/400 vs ga2-6c0), gates pass; level re-measure running; then ship main.
- 09:50 check-in: BV18 shipped; G3 SPRT ga2-15c1 vs esb3-g1 running; trainers up.
- 10:40 opp-model step 1: next foe card from tracked hand+elixir: learned 0.853 top-1 / 0.964 top-2 vs uniform 0.25 (bot foes; humans unmeasured).
- 10:50 check-in: doctrine v3 applied (reward win+small shaping, dwa gate only, SPRT vs parent), decklib v2 archetype-balanced, sin stats live; ga3+esdef restarted.
- 11:50 check-in: look-ahead on vs off 0.580/320 H1 (lighter/no look-ahead costs strength) → pricing 30-tick time-slice (lag30 SPRT); attack teacher 2,655 decisions; ga3 gen0 339/1704.
- 12:26 keepalive task hit its 2 h limit and its stop killed ga3/esdef/offteach; relaunched detached (ga3 resumed 1004/1704 via new same-batch resume); hourly check-in restarts keepalive.
- 12:52 check-in: time-sliced look-ahead built (4x: over-17ms 68→3), SPRT slice30 running; attack distill held-out regret 648→600, SPRT queued; esdef es-5 vs SB 0.516; ga3 gen0 1373/1704.
- 13:52 check-in: slice30 costs strength (ship 0.559/440 H1); doff distilled attack rejected 0.476/360; SPRT slice15 started; ga3 gen0 validating.
- 15:55 check-in: worker restart killed jobs, relaunched with batch reuse; ga3-0 league H1 0.559/520, parent test running; slice15 0.522/600 (no verdict), doff2 rejected 0.487/400.
- 16:52 check-in: ga3-0c2 NEW STANDING BEST (league H1 .559/520, parent .531/360); seat panel SPRT vs esb3-g1 started; esdef es-8 vs SB .469.
- 17:52 check-in: seat30 ga3-0c2 vs Champion .515/600 (no seat); ES promotion now H1-only, es-9 voided; keepalive detached.
- ~18:00: BV19 slice candidate on claude/bv19-slice (det proven, live 4x spikes >100ms ~halved); strength re-test slice15b running.
- 2026-12-08 18:48 check-in: slice15c .519/160, atk1 .528/360 (both undecided); exploiter x1esb3-g1m .688 vs ga3-0c2 (kept as sparring); es-10 vs SB .502.
- 2026-12-08 19:12 atk1 max .527/600 (no promo); offteach2 batch launched; slice15c .516/400.
- 2026-12-08 19:30 slice15c max .519/600 undecided; BV19 ship decision sent to owner.
- 2026-12-08 19:45 atk2 trained (agree .558) + SPRT launched.
- 2026-12-08 20:50 atk2 max .518/600 → attack head parked; worker restart, keepalive relaunched; es-11 vs SB .510; BV19 awaits owner.
- 2026-12-08 21:36 ga3-2 no improvement (2/6); exploiter keep-rule bug fixed, x1esb3-g1m restored.
- 2026-12-08 21:48 check-in: ga3-3 running (2/6), es-13 vs SB .500; jobs healthy.
- 2026-12-08 22:48 check-in: ga3-3 validating (2/6), x1esb3-g1m back in PFSP pool; es-15 vs SB .500.
- 2026-12-08 23:06 ga3-3 no new best (standing re-selected), noImprove 3/6.
- 2026-12-08 23:48 check-in: ga3 exploiter refresh (x3patP1 .563 r0), es-16 vs SB .521; 3/6.
- 2026-12-09 01:48 restart → jobs relaunched; x1esb3-g1m now .37/192 (caught up, dropped by rule); es-18 .495; 3/6.
- 2026-12-09 02:19 ga3-4 no improvement (4/6); es-19 H0 .492/480.
- 2026-12-09 02:48 check-in: ga3-5 running (4/6), es-20 vs SB .542; jobs healthy.
- 2026-12-09 03:07 ga3-5 no improvement (5/6).
