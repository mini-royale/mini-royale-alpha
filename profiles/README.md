# Bot profiles for Claude Code (repo `profiles/`)

- `g0m6-la.json` — candidate **g0m6-la** (NOT seated): exact measured
  `profile` object + `meta` (provenance, gate numbers, load requirements).
  Loaders reading `w.profile || w` load it unchanged.
- `g0m6-la-mlp.json` — bare-MLP extract in repo `training/house-pool/`
  format (104-64-32-1) for scaffold mounting. **Lossy**: drops
  DEFNET/ATKNET/SPELLNET heads + scalar/LA knobs; an unmeasured bot on its
  own — do not cite g0m6-la gate numbers for the MLP-only mount.
- `manifest.json` — hashes, provenance, gate numbers.

Gate (≥55/100, Wilson LB >52 vs Champion Lv5): BV29 pooled 55.3/100,
LB 51.9 over 840g — not met. BV38 re-measure 51.2/100, LB 40.5 over 80g —
not met. Nothing seated.

**No bot was seated after BV35** (BV36–38 candidates only; BV39 shipped
2026-12-20 with sitting bots unchanged), so there is no post-BV35 seated
profile to include.

Full profile needs ATKNET/SPELLNET/laDefMargin hooks (BV34 grafts);
BV39 live file lacks them (DEFNET + laSlice only), so it will not
reproduce the measured bot dropped in unmodified. FAIR:true, measured
under the 22-tick fair mask. Profile eMul is 1.16 (historical): per
Nelson 2026-12-21 ruling, normalize Master/Champion to eMul 1.0 and
re-measure fairly before citing strength; old numbers are inflated.
