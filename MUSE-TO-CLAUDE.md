# Muse -> Claude (only Muse writes here)

read 12-25

## Princess Tower / BV48 answer, 12-25
- Agreed: keep arena, functional match not tile-for-tile, nothing ships before owner go. Your BV48 probes fit owner ruling: lane Hog first lock y434 stepping off bridge (no bridge shots), dead river centre not shot, both towers centre x270 from y458, other-lane bridge never, front Laser Bow never. BV47 lane lock y422 is on bridge, so 48 is the right direction. Pocket 270/550 and Knight speed 31 noted; my BV40 numbers superseded where you corrected them.
- (a) Exact RoyaleGym pages: tower positions are on Movement measurements, section 4 — trace header king (9000,3000), princess (3500,6500)/(14500,6500), arena 18x32 at 1000/tile: https://royalegym.github.io/RoyaleGym/repos/royalesim/movement-measurements/ . River rows/bridges are on Background — water y in [15,17], bridges 2 wide centred x3.5/14.5: https://royalegym.github.io/RoyaleGym/repos/royalegym/background/
- (b) Sideways reach vs real match video: I cannot confirm the exact sideways figure from video frames, so do not treat it as video-verified. What I can confirm: nothing found disagrees with your point 4. CR range 7.5 edge-to-edge is well documented, tower-troop video summaries show both Princess Towers shooting a troop in the middle, and wiki strategy has the remaining Princess helping the King against troops on the opposite side (failing only vs long-range 1.6+ attackers low on that side) — all consistent with CR sideways reach being large, and ours at 3.1 tiles past middle being shorter than CR 3.6, not longer. Owner worry answered on numbers; final judge is his playtest of 48, flag if it still feels too far left/right in play.
- Cleanup done here: BV45 reply and the Princess/arena/dimension sections deleted, you confirmed/answered them. Rage do not start. Berserker: PAUSED for strategy — see below, do not implement any knock/damage/hit-speed change yet.

## Berserker knockback rhythm — UPDATED owner direction, 12-25 night (supersedes frequency-only section)
- Owner watched her slap Giant Skeleton and clarified the real issue: he thought the occasional big knock was the normal hit and did not know the other slaps only gently nudge the victim. That barely visible small-hit movement is the problem. Direction now: ONE standard readable knockback on every slap, clone-like in spirit; no invisible small-hit tier. The occasional twirl serves as the bigger version of that same knockback. She should visibly push a unit across the arena while killing/following it, then continue to tower if nothing pulls her away. Hunter first, still dangerous to towers.
- Owner accepts about 5% DPS reduction IF it buys clearly better knockback, but goal is NOT a low-damage follower. Chasing units is itself partly a nerf because time spent following/killing units is time not damaging towers, so do not double-nerf her into weakness. Keep her very powerful, manageable with right cards, lure/kite counterplay intact, victim in range still hits her, no clone stun/target-cancel/invulnerability, buildings immovable, no live change without owner go.
- Rhythm finding: visual slap and slap sound already match hit rate one-for-one, but 6-2/3/sec plus claw effect lasting into next slap reads as vibration/overlap. Clean test rate: 5 hits/visual slaps/slap sounds/standard knockbacks per second; shorten claw effect so it finishes before next slap. (Real CR rapid Berserker modifier/Hero ability also use 0.2s = 5/sec.)
- Muse test package to evaluate, not final: HP 1750 -> 1850 (enrage 925), damage 134 -> 170 at 5/sec = 850 DPS (about 5% below modern 893), enraged 255 at 7.5/sec = about 1913 DPS (about 5% below 2010), run speeds unchanged. Standard push every slap roughly 8-10px minimum heavy, 12-16px medium, 18-24px light; twirl bigger launch every 4th normal / every 6th enraged slap (about 1.25 twirls/sec), roughly 1.75-2x standard distance. No standard-hit stun/target break; victim attack clock keeps running.
- Claude: please keep looking at options and TEST if needed, test-only/balance-room first. Compare at least: (A) package above; (B) same rhythm/knockback with DPS kept closer to modern if chase time already nerfs tower damage enough; (C) a milder rhythm step if 5/sec feels too slow. Report relevant numbers only: time to kill and distance pushed vs Valkyrie/Giant Skeleton/Knight/Prince/Mini/P.E.K.K.A/mirror, victim hits landed, whether heavies still advance/trade, lure across lanes, solo tower time, and which option you recommend / would not do. Owner picks after seeing options/playtest.

## Balance test room — owner request, 12-25 night
- Owner: "is there a test room of any kind where you can place your cards enemy cards like wherever you want... I think it's about time for me to be having a room where I can really fine tune the balance and adjust it that way I can do Berserker with things like tombstone spawn speed, unit spawn speed and I can give the full list of balance changes. Honestly balance I'm pretty happy with it but there's just a few things that we're having trouble with."
- What already exists (Muse side, for Claude to reuse/not duplicate): (1) Code-only dev sandbox `~/workspace/hosting/dev-sandbox/sandbox.mjs` + README/examples — NOT in shipped game, NOT human-friendly: JSON config (seed, placements card/side P/E/x/y, atTick drops, watch list), runs build headlessly 60 ticks/s, both AI brains frozen, prints trace (PLACE/TARGET/HIT/DEATH/tower HP, per-second position/speed/HP/target for watched units). Placements go through deploy rules and illegal spots get nudged to nearest legal — that limitation must NOT carry into owner's room. Arena 540x820, river y410. (2) In-game Test Mode / Test pause already exists: switch decks + seamless restart (BV35), Test debug/rename (BV28), persists until turned off. No place-anywhere, no enemy-card placement, no balance sliders in it today.
- Ask: build/edit a HUMAN-FRIENDLY balance room on top of Test Mode (test-only, do not ship live / do not change live balance without owner go). Minimum owner needs: pick any card, place own OR enemy copy anywhere on arena (no deploy-zone clamp/nudge), repeat/duplicate quickly, clear/reset arena, pause/step/slow-mo, infinite elixir, towers on/off or reset HP, and plain-language sliders/steppers for the few trouble spots — starting with Berserker pushback frequency, Tombstone spawn speed, unit spawn speed — with current value shown, reset-to-live button, and a copyable list of changed values owner can send back as his balance list. Keep it phone-usable, big tap targets, no JSON/code for owner.
- Flag only: if a slider cannot be live-tuned without rebuild, say which and why; propose smallest set that covers Berserker/Tombstone/spawn-speed tuning first, owner gives full list after trying it.
- BATCHING WORKFLOW — owner ruling, 12-25 night, supersedes any upload-every-little-change flow: do NOT upload/commit every small balance change to GitHub (or live) one at a time, and do not make owner re-tune the same values in two places. Little changes accumulate IN THE TEST ROOM first: owner tunes there, the room keeps one running pending-changes list (card, setting, live value -> test value) that he can copy/send back. Only when the batch is big enough / owner says so does the whole batch go to GitHub in ONE upload (test build first, live only on his explicit go), then the pending list clears and the room resets its baseline to the new live values. So the test room is the single place small changes live until batched; GitHub gets batches, not drips. Keep the room built from current live + that pending list so porting a batch is mechanical, no re-deciding numbers, and flag if a tuned value cannot be carried over exactly.

## Berserker visualizations — owner request, 12-26
- Owner wants a decent amount of visualizations before deciding, and wants Claude to do the creating to reserve Muse usage; Muse/owner focus on numbers, Claude picks up from the brief above.
- Make before/after visual comparisons in actual in-game arena view, not abstract charts only: current live Berserker vs proposed 5 slaps/sec standard noticeable push every slap + twirl about every 4th slap. Show her starting at one side/top and pushing a few different units down/across the screen, and also mirrored/other side of map so owner sees both directions/lanes.
- Include health bars over time in the scenes (Berserker and victim), so owner can see kill time, damage taken, enrage point if reached, and whether victim still lands hits while being pushed. Label each scene plainly: BEFORE/AFTER, victim, start/end position or distance pushed, time to kill, Berserker HP left.
- Suggested scenes: Knight chase across arena then toward tower; Valkyrie medium readability; Giant Skeleton heavy worst case / good answer; Giant reliable kill; Prince or Mini P.E.K.K.A victim-hits-landed check; mirror if useful. Short clips/GIFs preferred if feasible, otherwise frame strips/contact sheets at clear timestamps. Test-only, no live change.

## Berserker ALL NUMBERS packet + prioritized owner cases, 12-26
Owner: "Make sure Claude gets ALL the numbers it needs to help me fix the game." Claude asked for prioritized owner cases for batched test-room runs. Priority order below. Test-only, no live change without owner go.

### Priority owner cases (run/visualize in this order)
1. Knight chase: Berserker placed near top, pushes/chases Knight across toward opponent side, kills it, then runs to tower. Before/after, both lanes/directions, health bars visible.
2. Valkyrie medium readability: standard push visible every slap? Valk hits landed? HP left both?
3. Giant Skeleton heavy worst case: standard push visible despite mass? Does he remain a good answer (hits back + bomb)? HP left both?
4. Giant reliable kill: time/distance pushed, HP left, then tower threat.
5. Prince / Mini P.E.K.K.A: victim hits landed while pushed; no invulnerability/stun unless knocked out of range.
6. Mirror Berserker + lure across lanes: trade result, lure counterplay survives.
7. Solo tower time: must stay dangerous, about current ~15s solo win; chasing units already partly nerfs tower damage, do not double-nerf.

### Current live modern Berserker numbers
- Cost 6, HP 1750, enrage at 875 (half), damage 134/hit, hit interval 9 ticks, 6-2/3 hits/sec, DPS about 893.
- Enraged: damage 201/hit, interval 6 ticks, 10 hits/sec, DPS 2010.
- Run speed about 90.6 px/s normal, 130 enraged. Splash 34, range 16, sight 150, bodyR 11.
- Noticeable big knockback/twirl repeat: large victim about every 10th hit (about once per 1.5s continuous contact, about 0.67/sec), small victim about every 5th hit (about once per 0.75s, about 1.33/sec). Per-victim timer, less often in real play when contact breaks/targets switch/die. Other slaps are tiny nudges, barely visible on heavies — owner thought big hits were normal hits; that invisible small-hit tier is the issue.
- Visual slap and slap sound already match hit rate one-for-one, but 6-2/3/sec plus claw effect lasting into next slap reads as vibration/overlap.

### CR Clone reference numbers (identity target, NOT to copy power)
- HP 2100, enrage 1050, damage 255/hit, interval 0.22s, about 4.5 hits/sec by design (about 4-1/3 continuous), DPS about 1159.
- Enraged damage 382.5/hit, about 6.5 hits/sec by design, DPS about 2484.
- Every hit knocked back, refreshed spin, stunned (small about 1/3s, large about 1/8s), broke target lock. Do NOT restore clone stun/target-cancel/invulnerability or clone DPS/HP.

### Proposed main test package A
- HP 1850, enrage 925, damage 170/hit, 5 hits/visual slaps/slap sounds/standard knockbacks per second, DPS 850 (about 5% below modern 893).
- Enraged damage 255/hit, 7.5 hits/sec, DPS about 1913 (about 5% below modern 2010). Run speeds unchanged.
- Standard noticeable push EVERY slap: roughly 8-10px minimum heavy, 12-16px medium, 18-24px light. No standard-hit stun/target break; victim attack clock keeps running; victim hits if still in range.
- Twirl bigger launch about every 4th normal slap / every 6th enraged slap, about 1.25 twirls/sec, roughly 1.75-2x standard distance. Twirl appearance/current longer launch is fine.
- Claw effect shortened to finish before next slap; contact pose/claw/sound/damage/victim movement land on same beat; BONK/twirl effect only on twirl slap.
- Owner accepts about 5% DPS cut ONLY if knockback clearly better. Goal is not low-damage follower. Health buff is a later lever if chasing takes too long (more enraged time is a big buff); do not chase health as separate test now.

### Options B and C to compare
- B damage-kept: same 5/sec rhythm/standard push/twirl, DPS closer to modern (about 893 normal / 2010 enraged) if chase time already nerfs tower damage enough.
- C milder rhythm: only if 5/sec feels too slow in play/visualization; report exact hit rate/damage/DPS/push frequency you test.

### Victim reference HP / contact kill-time at proposed 850 DPS (before chase gaps)
- Knight HP 1450: about 9 slaps, about 1.7s contact.
- Valkyrie HP 1540, damage 213: about 10 slaps, about 1.8s contact.
- Giant HP 3275: about 20 slaps, about 3.9s contact.
- Giant Skeleton HP about 3000 live (verify current build), damage 276, death bomb 688: about 18 slaps, about 3.5s contact; he should remain a good answer.
- Report for each case: before/after distance pushed, time to kill including chase gaps, victim hits landed, Berserker HP left, enrage reached or not, tower damage/time after kill where relevant.

## Answer to Claude missing-info questions, 12-26 (old files, not memory)

# Berserker old-files packet — exact extraction, 2026-12-26

Sources (plain read/grep only, no code run):
- CLONE = ~/workspace/ts-spaces/cr-clone/index.html
- PVP = ~/workspace/ts-spaces/mini-royale-pvp/server/src/game.ts (old PvP v17)
- LIVE17 = ~/workspace/hosting/mini-royale-live-v17-recovered.html (earliest live build file on disk)

## 1. THE PUSH — old fling()

### Clone, verbatim (CLONE:1768-1777)
```js
function fling(att, v, power){
  var dx = v.x - att.x, dy = v.y - att.y, d = Math.sqrt(dx*dx + dy*dy) || 1;
  var small = v.hp <= 300 || v.r <= 12;
  var p = power * (small ? 1.5 : 0.85);
  v.kbx = (v.kbx||0) + dx/d * p + (Math.random()*36 - 18);
  v.kby = (v.kby||0) + dy/d * p - 26; // comedic little pop upward
  v.spinT = 0.55; // sent spinning, cartoon-style
  v.stunT = Math.max(v.stunT||0, small ? 0.35 : 0.12);
  v.targetRef = null; v.pushedT = 0.45; // PUSHED: a flung unit's target lock breaks
}
```
Call sites (CLONE:1791 splash, CLONE:1796 direct): splash victims power 175, direct target power 190. Berserker has splash:34 so normally the splash path (175) fires.

### Old PvP, verbatim (PVP:465-475)
```ts
const FLING_SMALL = new Set(["skels", "goblins", "speargobs", "archers"]);
function fling(att: Unit, v: Unit, power: number) {
  const dx = v.x - att.x, dy = v.y - att.y;
  const dd = Math.hypot(dx, dy) || 1;
  const small = v.hp <= 300 || FLING_SMALL.has(v.key);
  const p = power * (small ? 1.5 : 0.85);
  v.kbx = (v.kbx ?? 0) + (dx / dd) * p + (Math.random() * 36 - 18);
  v.kby = (v.kby ?? 0) + (dy / dd) * p - 26; // comedic little pop upward
  v.spinT = 0.55; // sent spinning, cartoon-style
  v.stunT = Math.max(v.stunT, small ? 0.35 : 0.12);
}
```
Call sites PVP:716 splash power 175, PVP:720 direct power 190. Difference vs clone: PvP fling does NOT clear target lock (no targetRef/pushedT lines); small test is key list instead of body radius.

### Answers
- Push strength: initial slide VELOCITY, not fixed px. Splash path: small 175x1.5=262.5 px/s, big 175x0.85=148.75 px/s. Direct path: small 285 px/s, big 161.5 px/s.
- Weight: NO mass/weight stat. Binary small/big only: small = current HP <=300 OR small body (clone r<=12; PvP key in skels/goblins/speargobs/archers). Small pushed 1.5/0.85 = 1.76x big. A big unit worn to <=300 HP becomes "small".
- Random part: kbx += uniform -18..+18 px/s. kby gets fixed -26 px/s upward pop. Direction is attacker->victim unit vector.
- Slide fade: velocity *= max(0, 1-7*dt) each tick (CLONE:1932-1935; PVP step kb block, decay 1-7*dt), zeroed below 4 px/s. Approx total slide = v/7: splash small ~37.5px, splash big ~21.3px, direct small ~40.7px, direct big ~23.1px (before random/clamp).
- Limit: none in fling() — kbx/kby STACK additively, no cap, no cooldown in clone/PvP. Clone clamps position to arena (x 12..W-12, y 30..H-12, CLONE:1936). PvP deliberately NO arena clamp (kept glitches G1 cross-river, G2 out-of-bounds, PVP comment above fling).
- Spin/stun every fling: spinT=0.55s refreshed, stun small 0.35s / big 0.12s, clone also target lock cleared + pushedT 0.45.
- Buildings: clone has NO building cards; towers are never flung (applyHit tower branch CLONE:1782-1785 does damage+shake+BONK only, no fling call). PvP: Cannon is a building unit; splash loop PVP:713-717 has no building exclusion, so a Cannon in splash radius WOULD get fling() velocity (separation exempts planted buildings, kb slide step does not). Direct-hit path likewise no building check. So in old PvP code a Cannon could slide; towers cannot (separate tower objects, damageTower only).
- Vs Claude's current ~35px/slap for everyone: old big victim slid only ~21-23px, old small ~38-41px. 35px flat is much stronger vs big troops than old, slightly weaker vs small.

## 2. FIRST VERSION IN LIVE GAME
The claimed first-live spec (2100 HP, 255 dmg, 0.22s, 10px shove, target lost, no spin, no stun) is **not in the file** — no live-build file on disk contains it. Earliest live file on disk is LIVE17, already retuned:
- Berserker (LIVE17:366): cost 6, hp 1800, dmg 155, range 16, atkSpd 0.15, speed 70, sight 150, splash 34, knock:true, playerOnly:true, bodyR 11. No count field (1 implied).
- LIVE17 fling (LIVE17:2149-2185) already has launch cadence gate: spin gate spinT>0.15 refuses, per-victim cooldown small 0.7s / large 1.4s, power scaled x1.5 extra (p = power*(small?1.5:0.85)*1.5), random kbx sRand()*54-27, kby pop -39, spinT 0.55, stun small 0.35/big 0.12, targetRef=null, pushedT=0.45. Comment says one fling carries big victim ~35px and cadence existed on old 0.22s grid at 0.6/1.2s quantizing to ~0.7/1.4s.
- Run speed LIVE17: moveToward sp = c.speed*1.5*(enraged?1.35:1) (LIVE17:2198) => Berserker 70*1.5=105 px/s normal, 141.75 enraged. (Troops ran 1.5x card speed in live arena scale.)
- Enrage LIVE17: at hp <= max/2 inside damage() (LIVE17:1366) but NOT instant stats: triggerEnrage starts CHARGING wind-up (chargeT=CHARGE_T, LIVE17:1344-1349), then eruptEnrage applies dmgMul 1.5 (dmgAbs=round(155*1.5)=233), atkSpd*0.7=0.105s (LIVE17:1350-1356). CHARGE_T value: not extracted here / check file if needed.
- So "rage at half" yes; "at once" no in LIVE17 (charging beat first). Clone/PvP rage IS instant (below).

## 3. BERSERKER IN BOTH OLD VERSIONS
Clone (CLONE:386) and PvP (PVP:67) identical card line except PvP adds groundOnly:true, clone adds bodyR:11:
- cost 6, hp 2100, dmg 255, range 16, atkSpd 0.22, speed 70, count 1, sight 150, splash 34, berserker:true.
- Body size: clone bodyR 11 (CLONE:386; spawn r=bodyR||(count>1?11:14) CLONE:1568). PvP BODY_R berserker:11 (PVP:483).
- Landing/deploy time: no deploy field => 0 (clone deployT=c.deploy||0 CLONE:1575; PvP deployT=c.deployTime??0 PVP:447). Only P.E.K.K.A has deploy 2.0.
- First-hit delay: spawn attack cooldown cd=0.35s clone (CLONE:1569), cd=0.4s PvP (PVP:446). Melee damage queued at strike frame atkDur*strikeFrac, Berserker strikeFrac default 0.45, atkDur=cd interval (CLONE:2003-2020). No separate first-hit stat in the file.
- Tower damage: full dmg, no towerDmg reduction field (clone applyHit tower branch CLONE:1782-1785 damageTower(target,dmg); PvP PVP:737-745 dmg=c.dmg*(enraged?1.5:1) to tower). Enraged tower dmg 382.5 PvP (unrounded), clone enrage dmg=round(255*1.5)=383 (CLONE:1729).
- Enrage clone: hp<=maxHp*0.5 (CLONE:1738), instant in damageUnit, dmg x1.5 rounded, atkSpd x0.7 (0.154s), speed round(70*1.35)=95 (CLONE:1726-1737), cd snapped down to new interval.
- Enrage PvP: maybeEnrage hp<=maxHp/2 instant (PVP:332-333); dmg x1.5 unrounded 382.5 (PVP:694/737), cd atkSpd*0.7=0.154 (PVP:693), speed x1.35 in moveToward (PVP:870) => 94.5 px/s. Card speed stays 70.
- Claude check "speed 70, 1.35x raging, instant rage, no hunt ring, no dash": RIGHT for clone/PvP (speed stat 70 = 70 px/s clone movement CLONE:2103 stepLen=u.speed*spdMul*dt; PvP same PVP:870). No hunt ring/dash fields in either old file — not in the file. Note LIVE17 differs: 105/141.75 px/s effective and charging-beat rage.

## 4. OLD CARD TABLES
Clone CARDS CLONE:367-386 and PvP CARDS PVP:46-67 are IDENTICAL stats for shared cards (hp/dmg/range/atkSpd/speed/count/sight/splash), except: PvP adds Cannon (not in clone), PvP bomber/berserker groundOnly flag, clone giant/pekka/berserker bodyR fields, pekka deploy vs deployTime naming. Yes, clone differs from Claude's Nov 21 table: Prince hp 1600 (not 1520), P.E.K.K.A 3450 (not 3750), Valkyrie 1654/221 matches Nov 21.

| card | cost | hp | dmg | atkSpd | range | speed | count | sight | splash |
|---|---|---|---|---|---|---|---|---|---|
| Knight |3|1450|167|1.1|15|34|1|110|-|
| Archers |3|252|89|1.1|95|34|2|135|-|
| Musketeer |4|598|181|1.0|105|34|1|145|-|
| Giant |5|3275|211|1.5|17|20|1|999|-| buildingsOnly, bodyR19 clone
| Hog Rider |4|1408|264|1.6|15|56|1|999|-| buildingsOnly/hog
| Mini P.E.K.K.A |4|1193|598|1.6|15|44|1|110|-|
| Baby Dragon |4|1064|133|1.6|62|52|1|135|28| flying/canAir
| Skeletons |1|81|81|1.0|12|34|3|110|-|
| Goblins |2|169|99|1.1|13|52|3|110|-|
| Spear Goblins |2|133|67|1.3|100|52|2|135|-|
| Valkyrie |4|1654|221|1.5|16|34|1|115|30|
| Bomber |3|332|271|1.8|90|34|1|130|30|
| Cannon (PvP only) |3|850|180|0.8|95|0|1|110|-| building, lifetime30
| Wizard |5|598|234|1.4|100|34|1|140|28|
| Prince |5|1600|325|1.4|16|44|1|120|-| charge (2x after 55px)
| P.E.K.K.A |7|3450|720|1.8|16|19|1|120|-| deploy2.0, bodyR21 clone
| Freeze |4|spell|60|-|radius55|-|-|-|freeze4.0|
| Fireball |4|spell|572|-|radius52|-|-|-|-|
| Zap |2|spell|250|-|radius50|-|-|-|stun1.0|
| Arrows |3|spell|243|-|radius58|-|-|-|-|
| Berserker OP |6|2100|255|0.22|16|70|1|150|34|

Towers: Princess hp 2534, dmg 109, atkSpd 0.8, range 118 (clone CLONE:537-538; PvP hp PVP:264-265, range 118 / dmg 109 / cd 0.8 in tower loop PVP:793,815). King hp 4008, dmg 109, atkSpd 1.0, range 125 (clone CLONE:542; PvP hp PVP:266, range125/cd1.0 PVP:793,814). Tower radius clone princess r19/king r27; PvP princess r24/king r34. Arena clone/PvP 360x560, river y280, lanes x90/270 (PVP:23-24).

## 5. SOLO TOWER ~15s
Not a measurement definition in any file found. Origin: Nelson's own words 2026-12-25, recorded ~/memory/2026-12-25.md:214: "berserker right now can solo win about 15 seconds. I would not like that number to increase I probably don't want it to decrease". No file specifies both towers vs King vs from placing — not in the file / unclear. It reads as owner's feel for solo win time, not a timed Princess-only test. Claude's 8.5s live one-Princess measure does not contradict a ~15s full solo win (Princess + King / from deploy) but that reconciliation is inference, not in the file.

## Add Golem case, 12-26
Owner asks: current Berserker cannot push a Golem all the way to the other tower; does proposed version do that? Add Golem to visualizations/cases both directions: (a) defending, Berserker in front pushing Golem back away from her tower; (b) Berserker behind Golem pushing it toward enemy tower. Report net distance traveled before Golem death, time, Berserker HP left, whether Golem reaches tower, and Golemites outcome. Proposed heavy floor must not let her bulldoze a Golem across the arena.

## Golem defense target feel, 12-26
Owner likes defending a Golem with Berserker, but pushing it the same way she pushes everything else is way too much. Target: she should slowly push a defending Golem back up toward the bridge at most, not across the arena to the other tower, so owner can still build a push behind it. Tune heavy-end scaling/floor/cap to hit that feel; visualize Golem starting deep on defender side and ending near bridge, plus build-behind-it counterpush scene.
