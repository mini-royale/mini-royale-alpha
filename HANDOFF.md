# HANDOFF — Claude Code working state (read first, update last)
Updated: 2026-12-08 18:08 UTC. Keep this file under ~80 lines.

## Owner's standing orders (short)
- Priority: make the bots much stronger. The final top bot = the Challenger tier (owner 07:55): it must challenge humans. Build work in parallel. Never idle.
- Train like real AI: learn from every decision, distill the search, SPRT before promoting, keep what's learned (ancestor panel), warm-start from best.
- New brain parts start at ZERO weight (identical play until trained). Determinism is sacred: det gate hash 65d138af, 13/13.
- Death-with-answer losses = hard fail line; −0.25 per idle tower loss; win-safe tiebreak OK (ES only). Berserker only in Challenger decks.
- Push allowed after finished pieces. Notes lean (numbers, one-liners). Honest reporting: "live tested" only if actually live.
- Token-lean check-ins. Owner email never sent to external services.

## Owner goals (standing — every check-in works toward these; owner adds via chat)
- G1 DONE 09:45: BV18 shipped to main 8b385d8 (sha 5b23aff4), Challenger ga2-20c1. Lv4 ≈80% vs Champion L5 — owner: excellent.
- G2 Measurement caution, NOT a balance task (owner: do not rebalance Berserker): Berserker vs non-Berserker decks and certain decks/matchups can skew results → paired seeds with decks swapping seats, decks sampled evenly, report deck/Berserker splits when a result looks lopsided.
- G3 Upgrade CHAMPION (owner permission 2026-12-08): the strongest bot that stays clearly below Challenger Lv5; prove it by SPRT vs esb3-g1; then re-measure Challenger level labels (labels are vs Champion L5). Candidates: ga2-15c1 (4/4 cp5), ga2-20c1 (now Challenger, so not eligible).
- G4 Keep training the brain (defense head + full brain) after the ship; promote only on SPRT wins.
- PRIORITY ORDER: G1, G3, G2, G4.

## Repos / branches (all pushed)
- /home/user/mini-royale-alpha — branch claude/a3-claude-line: training (training/claude-line).
- /home/user/mr-build — worktree, branch claude/bv18-brain (BV18 build, HEAD 1471aa6). Also claude/next-build (BV17), claude/a5-friends (merged into BV18).
- /home/user/mr-notes — worktree on main: NOTES-FOR-CLAUDE-CODE.md, NOTES-ARCHIVE.md, this file.
- If a fresh container lacks them: clone mini-royale/mini-royale-alpha; `git worktree add` the branches; engines restore from git (below).

## What runs (training/claude-line)
- 09:21 ACCELERATE (owner): BV16 Loop + cp6 PAUSED via runs/PAUSE_LOOP (keepalive skips overnight.sh). After ship: point Loop at BV18 engine, then rm PAUSE_LOOP. keepalive task id b452gc9tq.
- 10:20 BEST OPTION (owner asked): full-net ES PAUSED (runs/PAUSE_FULL; 10 rounds flat). Search lever SPRT running: ga2-20c1 with defense lookahead 420 vs 210 ticks (engine /home/user/engines/bv18-search.html = ship + per-profile D.laDef; runs/sprt/search1.log). If H1: measure frame cost in browser, then ship laDef for Challenger. keepalive task b2bvtsbj5.
- keepalive.sh = watchdog (start as a background Bash task, timeout 7200000): keeps overnight.sh (Loop + Champion checks) and es.js (BV18 brain trainer) alive; auto-commit+push every 20 min.
- Loop (loop.js via overnight.sh): GA on BV16 engine; standing best claude-line-ga2-20c1; noImprove 3/6 after ga2-23; plateau at 6 → switch to build/next-step work.
- Champion check cp6 (ga2-20c1): run.sh resumes from runs/cp6.jsonl.part (959/2400 at 07:50).
- ES now = DEFENSE HEAD ONLY (06:55): es.js ES_KEY=DEFNET DEFNET_INIT=runs/es18/defnet-m120.json ES_DIR=esdef on /home/user/engines/bv18-def.html (sha 06a67e2f = git c08870f). 416 weights, win-rate objective, SPRT survival + ancestors. Full-net ES ALSO running (owner 06:58: never pause improvement work): es.js 400 8 6 full, ES_DIR=es18 WIDEN=1 REC=runs/es18/rec; defense head = es.js 400 8 6 def. Both kept alive by keepalive.sh.
- Hourly scheduled task "Bot training hourly check-in" (trig_01VxSN2P6hGNBiNbqQ4mmPbw, :48 UTC) bound to session_01HkqEc3D3PMtvc9uBTXvJBT. No end time until owner says.

## Key findings (numbers)
- Who decides plays (who.js, 429 real plays): defense rule 64% · spell rules 18% · NET 10% · cycle/split 4% · search override 4%.
- DEFNET v1 (distill 3.5 s defense rollouts): SPRT H0 0.485/400. v2 (margin ≥120): 0.522/400 no verdict. Muse's ablation confirmed: short defense rollouts favour delay.
- A4 profile: step 18.8%, valOf 10.5%, aiBrain 10%, pickTarget 6%, GC 2.4% → no safe gain; valOf scratch reverted.
- Net path live-checked: report relay FormSubmit 521 (3 tries, stopped); lobby/friends not live-testable (proxy: no WebSocket/non-443). Goblin cackle = DRAFT CC0 asset GOBLIN_CACKLE_SRC.

## OWNER DOCTRINE v4 + STANDING ORDERS W1-W5 (11:25) → OWNER-DOCTRINE.md (governs all). 11:28 ga3 restarted with PFSP (games/opp ∝ (1-wr)^2, 0.5-2x) + incumbent exploiters compete unmutated, dominators ≥0.55 stay + 2 patient anti-instant-play seeds (holdBias .15, saveFor 9, counterPush).
W3 STUTTER 11:24 (Chromium, training frozen, 3 games Chlg L5 vs Champ L5, whole aiBrain call when it rolls out): 1x p50 18 / p95 35 / max 51 ms; 4x throttle (phone-class) p50 69 / p95 141 / max 173; 4x laDef 105 p50 54 / p95 140 / max 233 → shorter horizon does NOT fix frame. Running SPRT runs/sprt/nola.log: look-ahead ON (A) vs OFF (B); H0 = look-ahead worth <~5% → cut it; H1 → time-slice (step 3). Decision = 4 def rollouts ×210 ticks, offense veto 2 ×252.
W1 11:30: sins v2 in pool.js — nt/ex negative trades (defense spend under threat ≥ push cost+2), ps/po passivity (we broke ≤3, foe ≥6, unpunished 5 s); sins.py shows %; outcomes identical on 8 games. Poor answers: spell case added 11:37 (pa/sa: tank hit, all nearby damage-dealers missed); troop case added 18:08 (tp/ta: first target = tank while a damage-dealer is within 200 px). All six sins measured in sins.py.
W1 opp-model 11:32: /home/user/engines/bv18-om.html (706e7b54, mkom.py) = ship + 6 foresight features on every attack row (foe affordable count, predicted next size/spell/wincon by priciest-affordable at EST, foe time-to-afford, foe wincon returnsIn); identical play for nIn≤110 nets (8/8). Distill with nIn 116 to use them.
W1 attack distillation 11:32: teacher engine /home/user/engines/bv18-teachoff.html (f0deb464 on bv18-om, mkteachoff.py) rolls every attack candidate + hold 420 ticks; offteach.js running (300 games, nice 10) → runs/offteach/rec.jsonl.*; smoke: net agrees with teacher 8/37. Then distill_off.py runs/sprt/nola-variants.json runs/sprt/doff-variants.json 60 1e-3 400 116 (ENGINE bv18-om for SPRT) → SPRT doff (A distilled vs B parent) → if H1, candidate for ga3 elites / pool panel.
W5 11:25: FormSubmit live POST = 521 again (not retried). Outbox stand-in test (Chromium): kept after 521 + reload, cleared on 200. LIVE-TEST-CHECKLIST.md written (live test pending). Cackle stays DRAFT.
W3 12:45: lag30 pricing = ship vs decide-at-T/act-at-T+30: 0.535/600 (no verdict, <5% cost) vs look-ahead OFF 0.580/320 H1. REAL slicing built: /home/user/engines/bv18-slice.html (952e7d81, mkslice.py; profile laSlice ticks; rollouts advance remaining/remaining-ticks steps per tick on the T snapshot; 0 = identical 8/8). Chromium 4x, Challenger brain calls, 3 games: unsliced over-17ms 68, p99 0.9, p99.9 70, max 183 | slice30 over-17ms 3 (1 = first-call warm-up 145 ms, not look-ahead), p99 5.6, p99.9 10.8. SPRT slice30 (A ship vs B laSlice 30) running runs/sprt/slice30.log. Then: det gate on a build with laSlice, owner report, ship decision.
W3 11:48 RESULT: look-ahead ON vs OFF = 0.580/320, SPRT H1 → cutting it costs real strength (step 2 fails) → step 3 time-slice priced next.
W3 11:35: lag engine /home/user/engines/bv18-lag.html (5fd8700f, mklag.py): per-profile laLag ticks = decide at T, act at T+laLag (prices deterministic time-slicing; 30 ticks ≈ 4.7 ms/frame at 4x p95). runs/queue-lag.sh starts SPRT lag30 (A ship vs B laLag 30) after nola ends.
NEXT (21:48): jobs = keepalive (detached) → es def + ga3 (BV18). On ga3 new best → W4 full panel → owner. BV19 ship = owner decision pending.
(a) W3 ~18:00: BV19 candidate on branch claude/bv19-slice (mr-build, NOT shipped): LA_SLICE_DEFAULT 15, slicing by state-pointer swap (snap+restore per tick cost 1.0/2.7 ms at 4x → removed). Gates: in-game det suite PROVEN (65d138af, 13/13); sliced duels identical browser x2 vs node. Brain calls 4x: over-17ms 68 → 10. LIVE loop 4x, both sides bots, 2 runs: >100ms frames 16/14 → 9/8, max 457/256 → 238/212, p50 ~20-22 both (headless software raster dominates). Strength: deep-copy slice15 0.522/600 no verdict; pointer-swap slice15b 0.568/360 H1 was a BUG (0/67 verdicts applied) — fixed 18:25 (65/65), re-test slice15c running; FIXED build live loop 4x (2 runs): p50 17, p99 54/52 (BV18 76/76), max 133/212 (BV18 457/256), >50ms 36/34 (BV18 56/67), >100ms 5/7 (BV18 16/14); brain calls >17ms 68 → 13. Then owner report + ship decision (player-visible).
(02:19) ga3-4 no improvement (val .560 vs .603) → noImprove 4/6; es-19 SPRT H0 (.492/480), not promoted. (01:48) container restart killed jobs ~00:4x → keepalive relaunched. ga3-3 refresh kept x3keep2mmm .542, x3gradFXfullmmm .521, x1patP2mmm .432; x1esb3-g1m dropped by rule (pooled 71/192 = .37: line caught up). es-17 .474, es-18 .495 vs SB. (23:06) ga3-3: top was standing best itself (re-selected), noImprove 3/6. (22:48) es-15 vs SB .500; ga3-3 validated, pool now includes EX:x1esb3-g1m (PFSP 0.56x9). (21:36) ga3-2 no improvement (val .605 vs .618; noImprove 2/6). BUG FIXED: keep rule ranked exploiters on one 48-game round → x1esb3-g1m (.688 then .479; pooled .583/96) was dropped, against doctrine; now pooled over rounds, any pooled ≥.55 stays; x1esb3-g1m restored to the league (genome verified exact). Loop auto-commit path fixed.
(20:55) Exploiter review (48 g, x1esb3-g1m 0.688 vs SBX=ga3-0c2): SBX negTrade .27 vs .18, panic-dump/g 1.73 vs 1.04, passive/leak equal → main line loses on sins 1-2 (overcommit, negative trades); PFSP keeps it as sparring.
(19:12) atk1 FINAL max 0.527/600 undecided → no promotion; atk2 (2 teacher batches, agree .558) FINAL max 0.518/600 undecided → attack head PARKED (atk1 .527, atk2 .518: positive lean, never H1). 20:48 worker restart killed all jobs → keepalive relaunched detached (es def + ga3 resumed). slice15c FINAL max: BV18 0.519/600 vs sliced, undecided (95% CI 0.48-0.56) → no proven strength cost; BV19 ship = OWNER DECISION (reported 19:30). Exploiter x1esb3-g1m 0.688 vs ga3-0c2 stays as sparring.
(z) W4 17:50: seat30 ga3-0c2 vs Champion esb3-g1 = 0.515/600 no verdict (ga2-20c1: .540/400) → NO seat claim; ga3-0c2 stays standing best in training. ga3-1 no improvement (noImprove 1/6); exploiter refresh running (x1patP1 .417 round 0).
(y) 17:50 ES rule fixed to doctrine v4: promote on SPRT H1 only (≤15 blocks = 600 games); es-9 undecided promotion (.512/400) VOIDED (runs/esdef/es-it10-voided.json, base reverted).
BUILD ~18:45 (owner "anything else from the build, go ahead"): BV19 branch adds CARD-ART PRE-DECODE: first draw of a card portrait cost 58-68 ms desktop (lazy decode + downscale cache) when a new card entered the hand mid-match (= the 'tick-71' 128 ms spike); background decode + off-screen portrait warm-up after load, paused during matches → first draws ~0 ms; done 5-6 s (1x) / 10 s (4x) after load. Profile: live loop JS ≈12%, native raster ≈80% (adaptive SS 2→1.25 already exists). Gates pass (det 65d138af, sliced identity, smoke 0 errors). bv19 sha fcf73ffa.
## (v3 notes) Applied 10:45:
- Reward (loop.js + es.js `shape`): win 1.0 + 0.2·crown diff/3 + 0.1·tower-HP diff share − 0.01·leaked elixir (pool.js records leak). Died-with-answer: NO penalty; promotion gate (≤ parent +0.02) + statistic. No idle-tower penalty.
- Loop promotion (owner amendment 10:55): panel screen + exploiter (≥0.45, ≥ parent −0.05) + dwa gate, then SPRT vs LEAGUE pool incl. past champions (.50/.55, ≤600) must be H1, then parent h2h SPRT (.50/.45, ≤600) must NOT accept "worse".
- G3: ga2-6c0 vs esb3-g1 0.525/600 not proven → Champion seat must come from ga3.
TODO (doctrine, in order): (1) PARTLY DONE 10:50: pool.js records leak, kingWake, panic-dump episodes; sins.py summarizes per bot. Still missing: negative trades, poor answers, passivity; (2) cadence-punishing exploiters (value-over-availability); (3) DONE 10:48 decklib v2: was siege 20/60, bridge 1, bait 0 → siege 10, +8 Bridge Spam, +8 spell-bait (card pool has no Barrel/Princess/Dart) = 66 decks; (4) policy distillation of OFFENSE look-ahead choices (defense v1-v3: 0 SPRT wins); (5) opp-model step 2 (predicted next foe card → zero-init inputs); (6) MEASURED 11:12 frame cost of SHIPPED look-ahead, idle CPU (training frozen with SIGSTOP 2 min, node = same V8 as Chrome desktop): per AI decision p50 19 ms · p95 36 ms · max 60 ms (289 decisions, Challenger L5 vs Champion L5) — already over the 17 ms frame on desktop; phones slower. Pre-existing since the look-ahead shipped (Muse design). OWNER DECISION needed before next ship: accept, or cut runtime look-ahead (fewer/shorter rollouts → measure strength loss) or move AI off the main thread.

## STRENGTH PLAN v2 (owner /goal 10:45, research-reordered) — main levers in PARALLEL
Goal: bots that beat HUMANS. Ruler = bot-vs-bot gates (beat parent + pool, no regression vs past champions, died-with-answer not worse); transfer check = exploiter panel + owner's recorded games. Warm-start always. Determinism sacred. Report only measured.
MAIN (parallel, running):
- S3 DEFNET ES (outcome objective) — runs/esdef/es.log, SPRT every 5 rounds.
- S4 Loop ga3 on BV18 ship engine (keepalive, LOOP_DIR=loop3 TAGP=ga3) — warm start ga2-20c1 + ga2 elites/exploiters; promotion now also needs exploiter score ≥0.45 and ≥ standing −0.05, and died-with-answer ≤ standing +0.02. Ledger LOOP.md, log runs/loop3/loop.log.
RESEARCH (alongside S3): opponent modeling — elixir count, cycle tracking, predict foe next play; human-like tracked info only. Step 1: measure foeIntel accuracy (predicted vs actual next foe card) on BV18 games; step 2: zero-init inputs to DEFNET/answer features; gate as usual.
  Step 1 DONE 10:40 (scratchpad om/, 60 Challenger-vs-Champion L5 games on BV18, 2,929 plays after the 4th): next-card prediction from tracked hand + elixir: uniform 0.250, uniform-affordable 0.725, priciest-affordable 0.796, learned softmax 0.853 (top-2 0.964), held-out games 45-59. CAVEAT: bot opponents (play-when-affordable) — human predictability unmeasured until owner games found. Next: step 2 = predicted-next-foe-card distribution as zero-init inputs to DEFNET/answer features (uses estimated elixir, not true), train via S3 ES, gate.
SIDE (capped): S1 runtime depth — KILLED by kill-line: laDef 420 worst case 200 ms/decision (node, loaded) ≫ phone frame budget; self-play SPRT stopped 0.487/80. Search as TEACHER stays (teach.js LA_DEF, uncapped). Observation: shipped default 210 already peaks 129 ms (node, loaded) — existing hitch, measure in browser idle before any claim.
S2 Champion = measurement only: ga2-6c0 vs esb3-g1 (runs/sprt/champ6.log); ga2-15c1 rejected 0.518/600.
S5 pre-ship gate: SPRT, no-regression, dwa, exploiters, owner games, G2 splits, det 65d138af, frame cost.
Owner's games: not a dependency (owner 11:40); optional eval material if they ever land.
If runs/PAUSE_GA3 appears (ga3 plateau): check-in switches CPU to the next lever (offense policy distillation, cadence exploiters, opp-model step 2), then resumes ga3 from its best with the new part (rm PAUSE_GA3).
Paused (resumable): full-net ES (runs/PAUSE_FULL), BV16 Loop ga2 + cp6 (runs/PAUSE_LOOP). keepalive task bwe29li2l.

## History (done)
- Teacher 400 games (LA_DEF 480) → DEFNET v3 held-out 0.704 vs 0.484; SPRT 0.507/400 no verdict. v1 0.485, v2 0.522.
- G3 ga2-15c1 vs esb3-g1 on BV18 = 0.518/600 → rejected.
