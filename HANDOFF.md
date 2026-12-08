# HANDOFF — Claude Code working state (read first, update last)
Updated: 2026-12-08 09:45 UTC. Keep this file under ~80 lines: numbers, paths, next steps. Long history lives in NOTES-FOR-CLAUDE-CODE.md.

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

## STRENGTH PLAN (owner 10:30: "best path to the strongest bots, rock solid") — do in order
Evidence: brain decides ~10% of plays, heuristics 82% (defense 64%); full-net ES 10 rounds 0 promos; rollout-distilled DEFNET v1-v3 0 proven. → Biggest lever = SEARCH quality, then learned control of the defense rule.
GATE for every change (no exceptions): SPRT p0 .50/p1 .55, paired seeds, decks swap seats, ≤600 games → H1 or a measured win under seating law; no regression vs ancestors (ga2-6c0, esb3-g1); died-with-answer rate not worse; deck/Berserker split if lopsided (G2); det 65d138af 13/13; browser frame cost OK.
S1 NOW Search depth: SPRT ga2-20c1 laDef 420 vs 210 (runs/sprt/search1.log, engine bv18-search.html). H1 → try 630 (find the curve) + push horizon LA_HORIZON 132→264 (needs D.la hook). Then browser frame-cost probe (ms per defense decision on a phone-class CPU budget; target no frame > 50 ms), then ship as Challenger-only profile key.
   Frame-cost probe (scratchpad fc/fc.js, node, machine loaded ~3x): ms of rollouts per AI decision, both bots: laDef 210 p50 26 / p95 71 / max 129; laDef 420 p50 34 / p95 99 / max 200 → +40% p95. Live game already hitches at max; if S1 passes, measure in browser idle before shipping.
S2 G3 Champion: ga2-6c0 vs esb3-g1 (runs/sprt/champ6.log). Pass → seat in CHAMP_GENS, re-measure Challenger labels (chlv20 harness incl. L5), ship.
S3 DEFNET ES (outcome objective, running): SPRT at rounds 5/10 built in; promote only on H1. Flat after 15 → stop, spend CPU on S4.
S4 Loop back ON on BV18 with the winning search settings, warm-start ga2-20c1 (rm runs/PAUSE_LOOP after pointing overnight.sh ENGINE/ENGINE_SHA at the ship engine). Eval weights W matter more with deeper search.
S5 Before every Challenger ship: exploiter check + human-likeness (reaction floor 22, no inhuman timing) + G2 splits.
Paused (resumable): full-net ES (runs/PAUSE_FULL), BV16 Loop + cp6 (runs/PAUSE_LOOP).

## History (done)
- Teacher 400 games (LA_DEF 480) → DEFNET v3 held-out 0.704 vs 0.484; SPRT 0.507/400 no verdict. v1 0.485, v2 0.522.
- G3 ga2-15c1 vs esb3-g1 on BV18 = 0.518/600 → rejected.
