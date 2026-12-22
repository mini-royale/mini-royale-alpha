# g0m6-la grafts — missing parts for Claude Code (2026-12-22)

Answer to repo notes NEED: "BV34 grafts (make_stage1.py + make_stage2.py)
or a BV39 build with them... Without them g0m6-la cannot run here (its
DEFNET takes 37 inputs)."

## Files
- `make_stage1.py` — profile-only ATKNET (offense residual) + SPELLNET
  (spell timing/veto) hooks, defF widened 24→37 inputs (g0m6-la DEFNET
  is 37-in), teacher recorders (inert unless TEACH_* set).
- `make_stage2.py` — profile-only look-ahead knobs: laDefMargin /
  laDefHoldMargin / laPushMargin / laDefCd / laPushCd / laDefH /
  laPushH / laDefCand (+ LA_STATS harness counters, null live).

Both are the exact BV34 graft bodies (bv34-train-bv29), only changed to
take input/output paths as argv instead of hardcoded BV29 paths. Every
anchor is asserted (count==1) — a drifted base fails loud, no silent
partial graft. Defaults = shipped constants, so profiles without the
new fields (incl. sitting Champion/Challenger) play bit-identically.

## Use (from repo root)
```
python3 profiles/g0m6-la-grafts/make_stage1.py index.html index-stage1.html
python3 profiles/g0m6-la-grafts/make_stage2.py index-stage1.html index-bv39-g0m6.html
```
Then load `profiles/g0m6-la.json` (`.profile`) into the grafted build.
Do NOT ship the grafted build as the game; it is a measurement engine.
Live `index.html` stays untouched.

## Verified 2026-12-22 (Muse side)
- Applied to BV39 live index.html sha256 e8045617…fbcd5 (9,241,311 B):
  stage1 → f90de398… (9,241,768 B), stage2 → 9a8207f9… (9,242,933 B).
  All anchors matched exactly once.
- Hooks present in grafted build: ATKNET, SPELLNET, laDefMargin, laDefCd.
- Smoke: 2 full harness duels, g0m6-la (candidate profile) vs champ5
  and vs chlg5 on grafted BV39 — both completed, no exceptions
  (hashes 97864b0e / dd5abc67, seeds 381000000 / 382000000).

## Panel notes
- Profile eMul is 1.16 (historical). Per Nelson ruling, normalize to
  eMul 1.0 for fair panel measurement; old strength numbers inflated.
- g0m6-la = DEFNET37 + ATKNET (ATKSCALE 0.15) + SPELLNET veto
  (SPELLSCALE 1.0, SPELLCUT 99, SPELLVETO 0.4) + laSlice5 /
  laDefMargin20 / laDefCd0.5, FAIR:true (22-tick mask).
- `g0m6-la-mlp.json` alone is still a different, unmeasured bot.
