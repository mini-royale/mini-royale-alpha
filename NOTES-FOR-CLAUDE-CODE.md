# BV28 deploy package (gated, parent uploads)

Base: BV27 live commit 2068228, sha256 10244fa9133a2ce66cbb540aece4134d9bd29110f6fa991ffdc4fbe1a59eda5d
Candidate: index.html in this dir, BUILD_VER 28.
Patch: ~/workspace/hosting/tower-footprint-fix/bv28-audit/patch-bv28.mjs (asserted anchors, rerun from BV27 deploy file)
Sim: UNCHANGED from BV27 (layout + draw scale only) — no bot re-measure needed for this slice.

## Owner screenshot regressions undone
Screenshot 2026-12-18 05:19 (945x2048, Chrome bars showing, Test Challenger Lv5):
1. Hand clipped to card names. Root: BV27 fitArena pinned stage to
   visualViewport.height at fit time, never refit when Chrome bars shrank the
   visual viewport (no vv listener; wrap ResizeObserver cannot fire because
   fitArena fixes wrap height), and reserved only 124px for a hand it had
   stretched tall. Arena stayed sized for 960 while ~766 was visible.
   Fix: stage = visible height below column top (min of vv bottom and
   innerHeight), recomputed each fit; visualViewport resize/scroll refit;
   100svh CSS cap; reserve true natural hand height.
2. Card selection size enlarged (BV27 surplus height stretched hand cards
   tall). Undone: hand back to natural size, surplus split navy above/below arena, merging into HUD/elixir navy (no band seam), arena exact 540:820, no green letterbox band.
3. Xbow huge. Root: BV27 aim rotation turned the wide sprite's long axis
   vertical at DRAW_R 18 (draw box 97x74 arena px, rotated bbox ~104 vs
   Princess tower 68). Fix: DRAW_R xbow 18 -> 12.5 (draw box ~68x42),
   aim rotation + beam kept, portrait/preview card art untouched.

## Gates
- Inline scripts parse: 3/3 (node --check).
- Determinism/footprint: gate-node.mjs (Node VM, same suite as gate.mjs) — see
  bv28-audit/gate.out. Visual 443x960 Test + 443x766 chrome-visible +
  shrink-mid-battle: probe-layout.mjs — see bv28-audit/probe-after.out + shots/.
  Headless Chrome repeatedly starved under parallel heavy load (load avg
  60-107); do not deploy on a gate that has not actually run.
