# BV29 deploy package (gated candidate, parent uploads — NOT uploaded)

Base: BV28 deploy file sha256 8ea8bbfd7d3f67aebe818609baa82f621ae2f45eba01648b3d90b490e585c61f
Candidate: index.html in this dir, BUILD_VER 29,
sha256 90633cc3130a39cc987924ed6b71f29c5797667adfeb3b3115ecbc89c73a7d63.
Build order (asserted patches): bv29-inferno-docs/patch-bv29-inferno-docs.mjs
(base-sha guarded) -> bv29-fix/patch-determinism.mjs ->
bv29-report/patch-bv29-report.mjs -> BUILD_VER 28->29.

## 1. Determinism rollback regression (BV27) — FIXED
Root cause: playCard accepted float x/y (scripted/AI spell targets are unit
positions) but inputLog + lsSchedule record Math.round(x/y). Buffered replay
and rollback re-sim applied rounded coords vs the reference's exact floats,
so hashes diverged (bufOk false, rollback 0/13, winner still matched).
Real PvP already rounds at lsSchedule. Fix: canonicalize x/y to integers at
the playCard boundary (<=0.5px placement change; AI/scripted/report replay
now integer-exact too). Gate on final file: refHash abe7eaf4, ticks 10121,
bufOk true, rollback hashOk 13/13 all net conditions (bv29-fix/gate-det-*.out).
Footprint 5 difficulties violations 0 (bv29-fix/gate-fp-*.out).
Every card (37 x 6 positions deploy/walk + attack + death, BV28 vs det
candidate): no diffs; CARDS/DRAW_R/MASS identical; 5 scripted matches
identical hashes (bv29-fix/probe-everycard.out).

## 2. Inferno beam post-pass (draw-only)
Beam was drawn inline in the unit pass; a later-drawn target (below tower)
painted over it point-blank. Now queued in __infBeamQ, painted post-pass
after xbow beams, before floats. Same strokes/flicker/stage widths 3/6/10.5.
Render-verified headless Chrome point-blank + range, stages 0/1/2, base vs
patched (bv29-inferno-docs/shots/contact-sheet.png, REPORT.md there).
Owner-eye: stage-2 beam paints over target face/HP area point-blank, same
as xbow post-pass.

## 3. Report retained delivery — FIXED, confirm = true delivery
Root cause proven: broker.emqx.io anonymous wss PUBACKs QoS1 retained
publishes but never stores/delivers them (QoS0/1/2, MQTT v4/v5, any topic:
0 hits; live delivery works). BV27/BV28 "sent" on PUBACK was false evidence.
Fix: collector (bv29-report/collect2.mjs) holds a persistent MQTT5 session
subscribed mr-reports-7f3a/# (broker session-expiry cap 21600s = 6h);
offline QoS1 reports queue and deliver on reconnect. While listening it
heartbeats presence and acks each report echoing a per-attempt nonce; the
game confirms ONLY on that ack. No ack => outbox keeps the report, retries
via MQTT ack route (load/online/2-min), FormSubmit/mailto fallback after.
E2E with actual patched game code ALL PASS (bv29-report/test-e2e.out):
listening confirm 2.4s + exact report printed; offline no-confirm, queued,
delivered on reconnect; flush acked + outbox cleared.
OPS: prime/listen the collector at least every ~3h (session lapses at 6h);
production session primed 2026-12-18 08:10 EST. Schedule refresh/listen —
do not let it lapse silently. Collector clientId stays out of the game file.
Residual: public broker, nonce is not authentication; offline immediate
send now ~7.3s before fallback (price of honest confirmation). Same retain
breakage likely affects room presence wills — flagged, out of scope.

## Corrected BV28 record (supersedes deploy-bv28 notes; do not quote them)
1. Sim was NOT unchanged BV27->BV28: center-swarm spawn shift (formation
   straddling x=270 shifted whole, edge pinned 268/272) is a sim change.
   Bot/Elo re-measure technically owed. In-file comment corrected.
2. Xbow shipped DRAW_R 18 upright, aim rotation REMOVED — not 12.5+rotation.
3. bv28-audit/patch-bv28.mjs does NOT reproduce deploy-bv28 (rerun sha
   0b16fa68... != 8ea8bbfd...); deploy file is BV28 source of truth.

## Gates (final merged file)
- Inline scripts parse 3/3. BUILD_VER 29 (layout probe build:29).
- Determinism: bufOk true, rollback 13/13, refHash abe7eaf4.
- Footprint: 0 violations x5 difficulties.
- Every card: no pos/atk/death diffs vs BV28 (det slice); inferno draw-only
  hash-identical; report UI-only.
- Layout Test Challenger 443x960 + shrink 443x766: hand natural 109.7,
  bottom 958/764, MENU right 437/443, arena exact aspect, no green bands
  (bv29-fix/probe-layout.out + shots/layout-443x960.png inspected).

## BV30
Candidate index.html BUILD_VER 30 sha256 0efcdbe669b2f8e649db096a88bb8d6b81ade1b72e80dedf552024e4e5c762e3.
Contents: garbage-coordinate rejection/clamp, Freeze resets Inferno ramp, P.E.K.K.A first-hit cooldown removed, bug sweep, log-line fix, center/pocket placement fix, spawn sounds. Bot candidate NOT seated. Bot/Elo re-measure owed for center sim change; owner ear check spawn sounds.

## BV31
index.html BUILD_VER 31 sha256 6f540a15e1809054b1c80f61d14701d945e5aecc082308139eca82cfdbfa0d67.
Owner-approved ship 2026-12-18: xbow/Laser Bow range/sight 216 -> 246
(+30, exactly one tile), description wording only otherwise. Placement,
DEPLOY_BANK 28, tile snap, damage 80/DPS 320, HP, lifetime, deploy time
unchanged. Restores original offset geometry on current placement:
front row y465 x15..225 (8 tiles/lane) hit Princess; one tile back y495
x75..165 (4, incl. slight side offsets) hit; two back y525 miss.
Princess cannot return fire on hitting spots. Audit/proof:
bv31-xbow-range-audit/README.md, legal-placements.json, shots/contact.jpg.
History: early range 280 cut to 186 (v37 bridge rule) then 216; BV17
deploy bank 2->28 moved forward building row y435->y465 via tile snap,
halving offset spots. 246 restores pre-bank hit map shifted one tile back;
literal 280 would overshoot. Enemy tile-grid asymmetry pre-existing, not
changed (placement must not move). Bot/Elo re-measure owed (real buff vs
BV30); bot candidate NOT seated by this ship.

## BV32
index.html BUILD_VER 32 sha256 0fe2d007eabaf8f8a06e6054279bbec6f8256d031d2f72b3768c5736b4cfb239.
Owner-approved ship 2026-12-18 after thorough real playtest. Corrects BV31:
BV31 range 246 compensated for placement already one tile too far back.
BV32 restores original geometry: DEPLOY_BANK 28->25, xbow range/sight
246->216; front building row y435 barely behind river, one-back y465
offset spots hit Princess, two-back y495 miss, Princess no return fire.
Liked BV25 procedural xbow arc restored in arena, drag ghost,
pending-deploy and death-fade ghosts; beam/recoil kept. Fullscreen/chrome
resize during drag deferred until release; put-back re-drag trap fixed.
Exact CR-clone Freeze animation restored (thin expanding ring, center
snowflake, burst; ellipse + 2 icicle shards + overhead snowflake on units;
ellipse only on towers; no filled disc/shake). Freeze radius 75, duration
5.0s, mechanics unchanged; radius was never buffed (clone 55 scaled to 82,
nerfed to 75). Sleeping King Freeze/stun timers now tick while asleep;
Freeze still does not wake him. Thorough playtest: xbow 29 real-match
scenarios 109/110 asserts (1 test artifact), every-card animation audit
37 cards/366 shots, Freeze real UI casts, two full matches, errors [].
Record: bv32-final-playtest/README.md. Bot/Elo re-measure owed; online
players must reload; do not mix pre-fix BV32 candidate peers.

## BV33
index.html BUILD_VER 33 sha256 df6e7290b6c922ad65f18902e6c8e4e0571d4cca13ad8fc9d1296981fab156ff.
Owner-approved ship 2026-12-18: xbow model fix + Cancel-by-NEXT zone.
Corrects BV32 model regression: three xbow model sources had coexisted
(BV25 thin procedural arc left in file, detailed sprite, hand portrait);
BV32 restored the thin arc and propagated it to ghost/pending/death.
BV33 restores the detailed futuristic sprite in arena, aim ghost,
pending deploy, and death fade (upright BV26/BV31 draw/scale, frame
cycle, recoil, bold beam), deletes the thin-arc block/helper entirely
so it cannot be resurrected, and makes beam draw gate + firing-frame
gate exactly match the sim damage gate (beam/pose no longer show with
no HP movement near range edge; damage exact 320 DPS). No stat/range/
placement/Freeze/sim changes from BV32 geometry (bank 25, range 216).
Record: bv33-xbow-model/README.md, shots/final-compare.jpg.
Card cancel (Nelson brainstorm 2026-12-18): re-tapping the selected
card NEVER deselects; small "✕ Cancel" chip appears above the Next box
only while a card is selected (absolute positioning, no layout/size
change); drag selected card onto chip or Next box and release to
deselect with no deploy/elixir spent, zone lights red on hover; tap
chip/Next while selected also deselects. Preserved: switch cards,
tap/drag deploy, drag back to elixir/hand = put-back selection kept,
unaffordable tap keeps selection, pending ghost re-tap cancels ghost
only, pointercancel/swipe never deploys. UI-only vs BV33 xbow base.
Real playtest headless Chrome real pointer/touch, bot live: 32/32 PASS
at 443x960 and 443x766, exceptions []; determinism 13/13 refHash
7766e2a5 identical to BV33 base. Record: bv33-card-cancel/README.md,
shots/contact.jpg. Flags: Cancel zone feel needs Nelson's thumb;
tap-on-Next is new (formerly display-only, only while selected);
bot/Elo re-measure still owed from BV32; online players must reload
(BUILD_VER 33); do not mix pre-fix BV33 candidate peers.

## BV34 (candidate, ship on owner go)
- Original BV26 fill-screen geometry restored (no navy border), Chrome-bar handling kept.
- Xbow beam origin on model.
- Inferno Tower DRAW_R 30 -> 22 (original size, consistency; draw-only).
- DIMENSION LOCK + geometry-guard.mjs must pass before layout ships.

## BV35 (merged candidate, ship on owner go)
- White-band xbow model restored everywhere; decorative rings/pads removed.
- Test pause Switch decks + seamless restart.
- Red/blue parity: mirrored building tile rows, tower-arrow flight parity.
- Princess range 183 -> 196 (bridge-entrance first shot, front siege immune).
- Inferno v5 model, range 105 -> 115 / sight 125, beam gates = damage gate.
- Bridges unchanged: 72/78x60 since Nov 20, CR-clone x1.5; oldest Live Nov 19 was wider 80x40. No Nelson bridge-width comment found before Dec 18 2026.
- Playtest: geometry 28/28, whiteband 53/53, test 31/31 x2, Inferno 10/10, red/blue 0 mismatches, determinism 13/13.
- Flags: bot/Elo re-measure owed; both online players reload.
