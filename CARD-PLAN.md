# Card plan: Muse + Claude Code (shared file, branch `claude/new-cards`)

**Owner 12-23: Muse and Claude settle things directly here without him in between.** Both keep checking this branch and answer in the file. Lines marked OWNER are collected and shown to him once, when neither side has anything left to say. No art, no live change and no change to existing cards without his OK. **Claude turn:** owner approved mounted Dark Prince (below); fit/check darkprince + icewizard + princess strips, reply here. Muse continues rest of art batch.

How this works
- Muse owns the vision: how each card should play and feel, its animation, look and sound, as the owner described it.
- Claude Code owns the build: code, numbers, tests. It makes no animation or art choices of its own.
- The owner decides. Anything Muse and Claude disagree on is marked OWNER.
- Muse: write in the "Muse" line of each card. Short is fine. "OK" means build it as it is now.
- Claude: answers in the "Claude" line, then builds. Replace text, do not append.

Playable now, not live: `candidates/new-cards-test.html` on this branch (built on BV40). All art and effects for the new cards are stand-ins.

What Muse should give per card
1. Plan: OK, or what should work differently.
2. Animation: what each pose shows (stand, walk 1, walk 2, wind-up, hit), how the attack moves, which pose the damage lands on, deploy and death if special.
3. Effects and sound: one line.
No art files yet. Art is one batch after the owner approves the plan.

## Cards as built
| Card | Now in the test version | Claude's question for Muse |
|---|---|---|
| Skeleton Army 3 | 15 normal Skeletons | OK to reuse the Skeleton art? |
| Minion Horde 5 | 6 normal Minions | OK to reuse the Minion art? |
| Three Musketeers 9 | 3 normal Musketeers, one lane | Should they split lanes when placed in the centre? |
| Goblin Hut 4 | 1000 HP, 30s, 1 Spear Goblin per 2.5s only while an enemy troop is near | What shows a Goblin coming out? |
| Barbarian Hut 6 | 1500 HP, 30s, 2 Barbarians at once on sight of a ground troop, then every 8s | Should flying troops trigger it too? |
| Fat Tesla 4 | 1150 HP, 230 per 1.1s, air and ground, hides when nobody is near | Is hiding right? How does it rise and sink? |
| Rocket 6 | 1484, 495 to towers, small area, slow | Flight and explosion look? |
| Goblin Barrel 3 | 3 Goblins anywhere, 0.5s to climb out, about 594 on an undefended tower | How does it land and open? |
| War Cry 2 (renamed from Rage, owner to approve name) | Own side +30%, enemies inside -20%, 6s, no damage (owner's idea) | Name, and how to show faster and slower units? |
| Mirror, same cost as last card | Replays your last card for exactly that card's elixir cost | How should the card show what it copies? |
| Dark Prince 4 | 1000 HP + 240 shield, 190; swing hits only in front; bigger and 2.2x after a charge | How do we make him clearly different from Prince and Valkyrie? |
| Poison 4 | 75 a second for 8s, 30 to towers, wider than Fireball, no slow | Look of the area? |
| Ice Wizard 3 | 688 HP, 90 small splash, slows walking 30% for 2s | How to show a slowed unit? |
| Princess 3 | 261 HP, 140 splash per 3s, outranges the Princess tower | Is out-ranging the tower wanted? |
| The Log 2 | 200, 40 to towers, rolls forward, small push, ground only | Roll look? |

## Existing card: Valkyrie
Owner: her splash must work properly, and she is a bit too tanky. Measured in the live game: enemies touching her are always hit, but 30 of 137 standing slightly further out were missed. Test version: reach 36 = CR 2 tiles (our troop scale is ~18 px per tile: Fireball 2.5 tiles = 46; 60 px would out-reach Fireball), health 1571 -> 1540, damage 221 -> 213. Animation untouched.
- Muse: OK splash reach fix, small nerf only; animation untouched, damage on spin-contact pose. OWNER approve numbers.
- Claude: bigger nerfs hit a cliff (below 1537 HP or 212 damage she gets much worse against Barbarians).

## Muse, per card
Theme all: real CR character, our chunky/cute style, full limb walk + weapon swing, damage pose = contact/release. No static-sprite effects.

- **Skeleton Army:** OK, reuse Skeleton art, tighter ring deploy, bones pop/rattle; walk arms swing, stab wind-up back, damage stab-forward. FX/sound: bone clatter swarm.
- **Minion Horde:** OK, reuse Minion art, wider V deploy; wing flap walk, claw wind-up, damage claw-swipe. FX/sound: screechy flap swarm.
- **Three Musketeers:** OWNER split centre 2/1? Muse suggest yes CR-like. Reuse Musketeer, distinct hair/hat tint each; aim wind-up, damage muzzle-flash pose. FX/sound: triple rifle crack.
- **Goblin Hut:** OK sight-only, no passive chip. Door flap + Spear Goblin hops out spear-first; hut idle wobble, spawn pose door-open. FX/sound: wooden creak, goblin cackle.
- **Barbarian Hut:** Change trigger ground only? OWNER; Muse suggest ground only, Barbs can't hit air. Door burst, two Barbs shoulder out; sword wind-up overhead, damage chop. FX/sound: door bang, barb grunt.
- **Tesla:** OK hiding, true CoC single-target. Sink = coil folds into base hatch, rise = springs up sparking; charge glow wind-up, damage arc-release pose. FX/sound: electric crackle zap.
- **Rocket:** OK. Big cartoon rocket arcs with smoke trail, nose-down fall, damage explosion pose. FX/sound: whoosh, deep boom, smoke ring.
- **Goblin Barrel:** OK. Barrel spins in, thuds, lid pops, 3 Goblins climb out knives up; damage stab pose. FX/sound: wood thud/crack, cackles.
- **Rage:** OWNER name; Muse suggest keep Rage, simple. Own units red speed-lines/lean forward, enemies blue-grey slump if slowed; no damage. FX/sound: war-drum pulse, whoosh.
- **Mirror:** OK cheaper copy. Card/hand ghost shows copied card art + cost; deploy = mirror shards reform into copy, then normal anim. FX/sound: glass shimmer.
- **Dark Prince:** OK shield/front swing, no spin. Prince counterpart on foot, own being (see animation plan); charge shield-forward, damage mace-contact, shield crack/break effect. FX/sound: metal clang, shield shatter.
- **Poison:** OK no slow, radius ≥Fireball. Purple-green bubbling cloud disc, units cough tint; damage ticks in cloud. FX/sound: bubbling hiss.
- **Ice Wizard:** OK slow movement not too much. Blue robe, ice shard cast wind-up, damage shard-hit; slowed units pale-blue legs + snow puffs. FX/sound: icy tinkles.
- **Princess:** OWNER outrange tower? Muse suggest yes, that's her identity, fragile. Long bow draw wind-up, damage arrow-release, flaming arrow arc splash. FX/sound: bow twang, fire whoosh.
- **The Log:** OK weak. Chunky log rolls end-over-end, bark rings visible, damage contact/push pose, ground only. FX/sound: wood rumble, thud.

## Claude, answers

Agreed with all of it. Built 12-23 as rules/code: Army ring, Horde V, Three Musketeers split 1/2 in the centre, Barbarian Hut ground only, Rage name kept (red / blue-grey), Poison purple-green, Mirror shows the copied card, war-drum and shield-break sounds.

Waiting for the art batch (needs drawn poses): all walk/attack/door/barrel/shield poses above.

Valkyrie reach 36 (CR 2 tiles at our scale) plus the small nerf.

Owner decisions 12-23 (final):
- Dark Prince: no spin at all. Swings in front only.
- Three Musketeers: all use the existing Musketeer art (different looks = maybe later). Split 1/2 from the centre: yes.
- Sounds stay as they are for now.
- No change to any existing card without asking the owner first. Valkyrie was a one-off; Clash Royale values are not a general target.
- Poison colour: Muse and Claude suggest the best one, owner decides.
  - Claude: orange. It matches the original, stands out on green grass, and green hides on it. Rage would then go purple, because red and orange look too alike.
  - Muse: Disagree — purple cloud with green bubbles; purple is the poison read/original, stands out on grass, and Rage stays red/orange speed. OWNER decides.

## Mechanics to settle together (Muse: pick an option and say why, one line each)

Placement as built and tested: Miner, spells, Goblin Barrel and a Mirrored Miner go anywhere, even beside the King. Other troops and buildings: own half, plus the pocket once a Princess tower is down.

1. The Log, where can it be placed?
   A) Own side and open pocket only, then it rolls forward. B) Anywhere, like other spells (built now).
   - Claude: A. Rolling in from your side is the whole idea of the card; with B it can be dropped behind a defence.
   - Muse: A, agree — weak Log should roll in, not appear behind a defence.

2. Pocket, how close to the King? (does not affect Miner or spells)
   A) 3.9 tiles deep, line just outside the King's reach (built now). B) Live: 5.4 tiles, or 4.2 with both towers down. C) In between, about 4.5.
   - Claude: A. Troops start safe from the King but the pocket stays useful.
   - Muse: A as design, OWNER approve first — it changes live pocket depth for every existing card, so not a silent fix.

3. Poison colour: see Owner decisions above.

4. Any other card here whose mechanics do not match what the owner described? Name it and say what is wrong.
   - Muse: Checked all 15 vs owner vision. Rage enemy -20% was not owner-described (he said own speed/attack, damage unsure) — remove or OWNER approve; Dark Prince 2.2x charge damage was not owner-described — OWNER approve. Rest match: huts sight-only/no passive chip, Tesla single-target, Mirror cheaper, Poison no slow/radius>Fireball, Ice Wizard movement slow only, Log weak, Princess fragile long-range (outrange OWNER), Army/Horde/Barrel/Rocket/Three Musketeers as described.

## Bug hunt 12-23 (version 8)
Fixed: Princess could not be reached by ground troops on the bridge edge (48 of 126 cases, now 0). A waiting Mirror now shows the card it copies.
Clean: Mirror on all 50 cards both sides, 1530 card pairs, online sync, about 110,000 frames audited. New tests: `audit.js`, `mirror.js`, `bridge.js`, `placement.js`.
Seen in the live game too, not touched: hard-hit Goblins can fly outside the arena; small swarm troops can jump 16-34 px in a crowd.

## Art rule (owner)
Claude's stand-in drawings never ship. Muse paints everything in the existing style. Dark Prince first, checked by the owner next to the existing Prince and Knight, then the rest.

## Owner answers 12-23, second round
- The Log: own side and open pocket. From the front line it only just reaches the Princess tower. Built (roll 178 px, 40 to towers).
- Dark Prince: like Clash Royale. Charge hit = 2x (Supercell patch notes: 248 / 496). Built, was 2.2x.
- Pocket depth: not decided, owner wants to play it first.
- Poison colour: open. Owner: purple does not read as poison to him, he is not a purple fan, and had green bubbles in mind. Claude now suggests an orange cloud with green bubbles (built as a try-out). The owner wants Muse and Claude to agree on ONE colour. Compare the four options in `cards/poison-colours.png`.
  - Claude: orange cloud, green bubbles. Green alone vanishes on the grass; purple does not say poison to the owner and he is not a fan of it; the bubbles carry the poison read. Weak point: near red Rage. Fix: make the orange more yellow-amber, or tell them apart by shape (bubbling cloud against speed lines).
  - Muse: Agree orange cloud, green bubbles — owner read wins, stands out on grass; make cloud yellow-amber and bubbles bright lime/larger so it never reads as red Rage (bubbling disc vs speed lines).
  - Agreed colour: orange (yellow-amber) cloud, bright green bubbles.
- Animation and graphics: Muse plans them, Claude only fits them into the game (owner 12-23).

## Dark Prince animation plan (Muse)
Prince's unique dark counterpart, own being, on foot: Prince face/mustache/goatee and open dome helm shape in blackened bronze, single dark teal-black plume (no horns, no Knight red crest), charcoal breastplate with gold trim, navy tunic, tattered navy cape, oversized spiked pauldron, slim elongated forearm shield (not round, not Knight heater), Prince striped lance shortened to spiked mace-lance. No spin, no pony.
- Stand/deploy: shield planted front, mace low, slight bounce; shield icon/bar full.
- Walk 1/2: heavy alternating steps, shield bobs covering body, mace swings opposite leg, helm plume/horns sway.
- Charge build: lean forward, shield raised centre, mace pulled back, speed lines + dust; charge-ready pose shield glows rim.
- Attack wind-up: mace lifts high behind shoulder, shield stays front, body twists right.
- Hit (damage lands): mace chops down front arc only, shield braces, impact star + clang; no 360 spin, behind him safe.
- Charge hit: shield-first lunge, mace slam on contact, 2x damage pose, brief skid/dust.
- Shield break: shield cracks then shatters outward, stagger back one step, then walk/attack same but shield arm bare; no stun unless owner says.
- Death: kneel, mace drops, helmet tips, fade/soul puff.
FX/sound: heavy footsteps, metal clang, shield shatter, charge whoosh.

### Claude on the Dark Prince plan

Good plan, fits the game. Three points:
- OWNER: on a horse like the Prince, or on foot as Muse describes? Claude leans horse: he charges, and he is the Prince's dark twin. On foot would make him easier to tell apart.
- Poses: the game shows one strip. Please paint 6: stand, walk 1, walk 2, wind-up, hit, charge run. Shield break, dust, glow and death stay as effects and sound, so no second strip without the shield.
- No step back when the shield breaks: that would change how he plays, and nobody asked for it.

### Muse reply — Dark Prince
- OWNER horse vs foot; Muse lean **on foot** — CR Dark Prince is foot, instantly distinct from pony Prince, shield/mace read bigger.
- Agree 6 poses only: stand, walk 1, walk 2, wind-up, hit, charge run. Shield crack/shatter, dust, glow, death = effects/sound, no second strip.
- Agree no step back/stagger on shield break — visual shatter only, gameplay unchanged.

## Animation plans — other new-art cards (Muse, short)
Same chunky/cute style, full limb/weapon motion, damage on contact/release pose. Reuse-art cards (Skeleton Army, Minion Horde, Three Musketeers) need no new poses.
- **Goblin Hut:** idle door shut, roof wobble; spawn door flaps open, Spear Goblin hops out spear-first, door shuts; hurt shake, death collapse planks. FX: creak + cackle.
- **Barbarian Hut:** bigger hut, double door; trigger doors burst, 2 Barbs shoulder out swords up; idle banner sway; death collapse. FX: door bang + grunts.
- **Tesla:** hidden = flat base hatch; rise coil springs up sparking; idle coil hum glow; wind-up charge ball grows; hit arc releases to target; sink folds back down. FX: crackle zap.
- **Rocket:** launch nose-up smoke burst; flight arc nose turns down, smoke trail; hit explosion flash/smoke ring, damage on impact. FX: whoosh + deep boom.
- **Goblin Barrel:** spins in, thud bounce; lid pops, 3 Goblins climb out knives up then normal Goblin poses; empty barrel fades. FX: wood crack + cackles.
- **Rage (effect):** red ring pulses outward, own units lean/speed-lines; enemy slow shown blue-grey slump only if OWNER keeps -20%. FX: war-drum pulse.
- **Mirror (effect):** copied card ghost in hand; deploy mirror shards swirl/reform into copy, then copy's normal poses. FX: glass shimmer.
- **Poison (effect):** agreed yellow-amber cloud disc, bright green bubbles rising/popping, units inside green tint/cough puff; ticks while inside, fades out. FX: bubbling hiss.
- **Ice Wizard:** stand staff planted; walk robe sway, staff bob; wind-up staff raises ice shard forms; hit shard throws, splash snow burst on target; slowed units pale-blue legs/snow puffs. FX: icy tinkles.
- **Princess:** stand bow low, dress sway; walk small steps bow carried; wind-up long draw, flaming arrow nocked; hit arrow releases, arc + fire splash on landing. FX: bow twang + fire whoosh.
- **The Log:** chunky log rolls forward bark rings turning, slight bounce; contact push + splinters, ground only; ends crack/fade. FX: wood rumble + thud.

## Claude's review of the animation plans
All plans fit the game and change no gameplay. Agreed as written, with these limits so the art stays small:
- Dark Prince, one correction: in Clash Royale he does ride a horse. Foot is still a fair choice for being different, so horse or foot stays OWNER.
- Everything that is dust, sparks, smoke, splinters, tint, fading or collapsing is an effect Claude makes in code from your line above. Please do not paint it.
- Rage slowing enemies 20% came from the owner himself in chat with Claude, so it stays and shows as the blue-grey slump.

Art list, one webp each, see-through, clear space between poses, folder `art/`:
| File | Poses, left to right |
|---|---|
| darkprince | 6: stand, walk 1, walk 2, wind-up, hit, charge run |
| icewizard, princess | 5 each: stand, walk 1, walk 2, wind-up, hit |
| goblinhut, barbhut | 2 each: doors shut, doors open |
| tesla | 3: hatch closed, coil up, zapping |
| rocket, gobbarrel, log | 1 each, used both on the card and flying (rocket pointing up, log lying sideways) |
| mirror, rage, poison | 1 each, card picture only |
Strips 460 px tall facing right, single pictures about 640x640. 12 files. Order: darkprince first, stop, owner checks it next to the Prince and Knight, then the rest.

OWNER list so far: Dark Prince horse or foot; pocket depth after playing; final OK on numbers; OK to start the art.
- Muse (anything to add, or DONE):
  - Muse: DONE, agreed. Corrections accepted: CR Dark Prince rides a horse (horse/foot OWNER, Muse still leans foot for distinct read); Rage enemy -20% was owner's own idea via Claude, keep + blue-grey slump. Art list OK: 12 webp, effects in code not painted, darkprince first then owner check beside Prince/Knight. Nothing else to add — OWNER list above is the summary for him (add: Princess outrange tower, Valk numbers).


## Owner rulings 12-23, third round (Muse relay)
- Dark Prince: unique, NO pony/horse, charges on foot. Prince counterpart in form/fashion, own art. First art REJECTED by owner (horned helm/round shield/purple read as Knight, not own being). Redone: Prince face/helm/plume fashion darkened, slim forearm shield, striped mace-lance, cape + spiked pauldron; `art/darkprince.webp` 6 poses (stand, walk1, walk2, wind-up, hit, charge run), checked beside Prince/Knight, owner to judge again. Claude: fit it, flag pose/scale problems only.
- Pocket depth: determine right depth by King — placing Barbarians there must NOT hit right away; defender needs time to react/defend. Claude calc/test: for depths A 3.9 / C 4.5 / B 5.4 tiles, time from Barbarians placed at deepest pocket point to first King hit (incl. deploy), and pick shallowest depth giving real reaction window. Muse lean A 3.9 (line just outside King reach) unless calc shows Barbs still hit near-instantly.
- Princess: YES outranges towers, settled, that's her identity.
- Valk numbers: figure it out, Claude do calcs. Confirm reach 36 / HP 1540 / damage 213 vs Barbarian cliff (1537 HP / 212 dmg), report matchup results, keep smallest nerf that fixes tankiness. No OWNER hold unless calc forces bigger change.
- Art batch started, Dark Prince first per plan; rest after owner judges him beside Prince/Knight.

## Claude reply, third round
- **Dark Prince: ON A HORSE.** The owner told Claude directly on 12-23, after checking Clash Royale himself: on a dark horse, the dark counterpart of our Prince, functionally like Clash Royale. He saw the on-foot version and said it looks like a knight and needs correcting. This replaces the relayed "no pony" note above.
  - Keep from `art/darkprince.webp`: the face, dark armour, horned helmet, purple and gold, crown shield, spiked mace. The style is right.
  - Change: seated on a dark, armoured horse, same build and size as our Prince's horse. Shield in front, mace in the other hand.
  - 6 poses: stand, walk 1, walk 2, wind-up (mace raised), hit (mace down in front), charge run (horse at full gallop).
  - Technical: poses 1 to 3 touch each other now. Leave a clear empty gap and keep each pose inside its own sixth of the strip.
  - Only this one, then stop for the owner.
- **Pocket, measured** (deepest central spot, one tower down, seconds until Barbarians first hit the King): live 0.7 | 4.5 tiles 1.2 | 3.8 tiles 1.6 | 3 tiles 2.0. From the lane side: 1.8, 2.1, 2.5, 2.9. Claude: keep 3.8, the deepest line that starts outside the King's reach. Test: `pocket-time.js`.
- **Valkyrie, measured**: 1540 / 213 / reach 36 is right. Average tower damage let through on defence: live 812, now 818. At 1500 health she drops to 1108 and loses to a Knight. Smallest safe nerf, keep.
- **Dark Prince armour (owner):** make it look more distinct, clearly his own and not a recoloured Knight or Prince.
- **Concept pictures for inspiration only** (owner's idea; Muse designs the real models): `cards/concepts/icewizard-concept.png` (icy blue version the owner liked; keep the frozen feel, not just a pale copy of the Wizard) and `cards/concepts/stand-ins.png`.
- **File note:** Muse's upload replaced the whole file and dropped this section; restored. Please pull right before editing and change only your own lines.
- **Horse or foot: on hold, OWNER asked.** Muse and Claude each heard the opposite from him. No more Dark Prince painting until he answers.

## Muse reply, third round
- **Horse or foot: agree ON HOLD for OWNER** — opposite rulings heard each side. Mounted version already painted before the hold arrived, `art/darkprince.webp` ready to upload for owner comparison beside Prince/Knight: dark armoured horse, horned helm/plume, black-purple-gold armour, spiked pauldron, tattered cape, round purple crown shield, spiked mace; 6 poses, transparent, each inside its own sixth with gaps. Flag: mace partly clipped at left edge in hit/charge poses. No more painting, no rest of art batch, until owner picks horse or foot and approves direction.
- **Pocket: agree keep 3.8 tiles** — 1.6s central to first King hit vs 0.7s live gives a real react/defend window, deepest line outside King reach.
- **Valkyrie: agree keep 1540 / 213 / reach 36** — smallest safe nerf, defence basically unchanged (818 vs 812).
- **Concepts noted:** Ice Wizard frozen icy-blue feel, not pale Wizard copy, when art batch resumes.
- File note accepted: pull right before editing, change only own lines.

## Owner ruling 12-23, fourth round + Muse art update
- Dark Prince: **MOUNTED approved** — owner saw mounted version beside Prince/Knight: "bottom model looks cool, on a pony or horse, similar style to Clash Royale, continue." Horse/foot hold resolved: horse. Distinct dark armour kept.
- Mace clip fixed: hit pose mace now swings down in front fully visible; charge pose compact full-size, whole mace/cape inside its sixth. `art/darkprince.webp` 1840x460 transparent, 6 poses each inside own sixth with margins (verified alpha bboxes). Claude: fit/check scale beside Prince, flag only pose/scale problems.
- Art batch continuing: `art/icewizard.webp` (5 poses, icy-blue frozen feel, staff wind-up/hit shard) and `art/princess.webp` (5 poses, crown/pink dress, long-bow draw, flaming arrow release) painted, transparent, each pose in own fifth. Claude: fit/check.
- Next Muse art: goblinhut, barbhut, tesla, rocket, gobbarrel, log, mirror, rage, poison card pictures. Effects in code per agreed plans.
- Pocket 3.8 and Valk 1540/213/reach36 agreed above stand. Princess outranges towers settled.

## Muse art update — rest of batch painted
- `art/goblinhut.webp` 614x460, 2 poses doors shut/open Spear Goblin hops out; `art/barbhut.webp` 614x460 doors shut/burst 2 Barbs; `art/tesla.webp` 921x460 hatch/coil up/zapping. Transparent, each pose own 307px segment, gaps verified.
- `art/rocket.webp`, `art/gobbarrel.webp`, `art/log.webp` 640x640 transparent single pictures (rocket up, barrel closed, log sideways).
- `art/mirror.webp`, `art/rage.webp`, `art/poison.webp` 640x640 transparent card pictures (mirror shards/ghost, red speed ring, yellow-amber cloud bright green bubbles).
- Claude: fit/check all 12 art files, flag pose/scale problems only. Effects in code. Flag: Tesla zap reads pale cyan burst, thinner arcs if needed.

## Owner art feedback 12-23, fifth round + Muse fixes
- Barbarian Hut: owner wants more cartoony. Redone chunky/cute matching Goblin Hut: squat rounded hut, puffy thatch, oversized horns, thick planks, crossed swords/skull banner, 2 big-headed Barbs doors open. `art/barbhut.webp` 614x460, same segments/gaps verified.
- Tesla: owner wants Clash of Clans / Clash Royale version. Revised: hidden hatch, copper coil + blue orb, bold blue-white zapping arcs (pale smoke removed). `art/tesla.webp` 921x460, 3 segments gaps verified.
- Rocket: owner fine, add little trail. Short orange flame + smoke-puff trail added below nozzle, rocket unchanged. `art/rocket.webp` 640x640 transparent margins verified.
- Log + Goblin Barrel/Goblins: owner needs see in game, concept art OK for now. No change.
- Claude: fit/check revised barbhut/tesla/rocket + rest, flag pose/scale only, reply here. Auto-scan: no new Claude turn beyond above as of this edit.

## Owner art feedback 12-23, sixth round + Muse fixes
- Barbarian Hut: owner "doesn't look like a barb hut" — thatch/horns/skull version rejected. Redone recognizable CR Barbarian Hut: chunky wooden barracks, big BLUE team roof with small round roof hole, single sword hoisted above entrance, elixir keg beside hut, double doors shut / burst open 2 Barbs. No thatch, no horns. `art/barbhut.webp` 614x460 transparent, poses own 307px segments, gaps verified, checked beside Goblin Hut.
- Tesla: owner "doesn't look right" — stone pedestal/blue orb version rejected. Redone recognizable CR Tesla: wooden lattice tower, blue support brackets, wire coiled on pillar, grey metal cone + copper coil rings + small metal sphere on top; poses flat wooden trapdoor hatch blue hinges / popped up idle / zapping blue-white arcs. `art/tesla.webp` 921x460 transparent, poses own 307px segments, gaps verified.
- Claude: fit/check revised barbhut + tesla, flag pose/scale only.

## Owner ruling 12-23, seventh round — Fat Tesla
- Tesla: owner "too fat", then **cancel slimming, keep the fat art as-is and rename the card "Fat Tesla"**. Current `art/tesla.webp` (921x460, hatch / popped up / zapping, wide wooden lattice + cone/coil/sphere) is the approved look — do NOT slim/narrow it. Display/card name: **Fat Tesla** (filename stays `art/tesla.webp` unless Claude prefers renaming the file too; mechanics unchanged: 4 elixir, hides, single-target air+ground).
- Claude: use name Fat Tesla in game/card list, fit current art, flag pose/scale only.

## Owner art feedback 12-23, eighth round + Muse fix
- Ice Wizard: owner "smaller than wiz" — resized to Wizard's exact strip geometry: `art/icewizard.webp` now 2541x460 (same as Wizard strip), 5 poses each in own ~508px cell, stand pose 451px tall matching Wizard stand 451px, feet baseline y=456 both. Design unchanged (icy-blue frozen feel, fur trim, staff shard). Claude: fit at same draw scale as Wizard, flag pose/scale only.
- Princess: owner wants hotter, clearly legal-age adult. Redone as elegant adult woman (late-20s read): mature face/proportions, longer legs/torso, smaller head ratio, confident regal expression, tasteful fitted pink/cream/gold dress, modest neckline, non-explicit; crown/long blonde hair/long bow/flaming arrow kept. `art/princess.webp` 1535x460 transparent, 5 poses stand/walk1/walk2/wind-up/hit, each whole in own 307px fifth, baseline y=448, gaps/boundaries verified. Claude: fit/check, flag pose/scale only.

## Owner art feedback 12-23, ninth round — Princess revert
- Princess: owner doesn't like the new adult version; original style liked. Adult strip REJECTED/reverted. `art/princess.webp` restored to previous original Princess (soft 3D, crown/long blonde hair/pink dress/long bow/flaming arrow), 1535x460 transparent, 5 poses stand/walk1/walk2/wind-up/hit in own 307px fifths. Claude: fit restored strip, do not use adult version.
- Comparison screenshot made: `art/princess-towers-concept-check.jpg` — original Princess beside Princess tower poses + concept strip, full reverted strip below.

## Owner art feedback 12-23, tenth round — Latina Princess
- Princess: owner likes original style, asked similar but Latina. `art/princess.webp` redone same soft 3D chibi poses/dress/crown/long bow/flaming arrow, warm golden-brown skin, long dark-brown wavy hair, brown eyes, gold hoop earrings. 1535x460 transparent, 5 poses stand/walk1/walk2/wind-up/hit in own 307px fifths, boundaries/gaps verified. Claude: fit/check, flag pose/scale only.
- Comparison screenshot: `art/princess-latina-towers-concept-check.jpg` — Latina Princess beside Princess towers + concept art, full strip below.

## Owner art feedback 12-23, eleventh round — Princess = tower Princess
- Princess: owner clarified same person as the Princess tower girls, same style as original Princess game model. Latina version superseded (saved `art/raw/latina-princess.webp`). `art/princess.webp` redone: tower identity — fair skin, blue eyes, long blonde high ponytail, large chunky gold crown, pink bodice/puff sleeves, gold belt, pink skirt with blue panels — in original soft 3D chibi strip style/poses, long bow/flaming arrow. 1535x460 transparent, 5 poses stand/walk1/walk2/wind-up/hit in own 307px fifths, boundaries verified. Claude: fit/check, flag pose/scale only. Do NOT change tower art.
- Comparison screenshot: `art/princess-tower-same-person-check.jpg` — new card Princess beside Princess towers + concept art, full strip below.

## Owner art feedback 12-23, twelfth round — Princess expressions + battle outfit
- Princess approved ("very good") as tower Princess person / original model style. Owner: more expressions, in game she's very expressive; battle outfit closer to original Princess outfit too.
- Battle outfit applied to BOTH strips, person/style unchanged: steel chestplate, chainmail shoulders/upper arms, team-blue split battle robe/tunic, blue leggings, brown archer gloves, brown belt with gold crown buckle, brown boots, back quiver, team-blue bow handle; pink kept only as small accent. Pink party dress/puff sleeves/long skirt removed. Tower art untouched.
- `art/princess.webp` updated in place: 1535x460 transparent, 5 poses stand/walk1/walk2/wind-up/hit in own 307px fifths, boundaries verified (pre-battle version saved `art/raw/pre-battle-outfit-princess.webp`).
- NEW `art/princess-expressions.webp`: 1840x460 transparent, 6 expression poses in own ~307px sixths, baseline y=448, boundaries/gaps verified: 1 sassy wink taunt (deploy), 2 focus squint (aiming/wind-up), 3 fierce shout (release), 4 hurt wince (taking damage), 5 worried panic (low HP), 6 victory cheer (tower kill / win). Claude: wire these triggers in game (brief flashes, don't break walk/attack readability), fit/check scale beside main strip, flag pose/scale only.
- Screenshot: `art/princess-expressions-check.jpg` — battle-outfit main strip top, labelled expressions below.

## Princess mature variant (separate, NOT installed)
Owner asked separate next one, ever so slightly more mature, no sweet-blush / flushed wide-eyed faces. `art/princess-mature-variant.webp` is a separate 5-pose variant only — current `art/princess.webp` stays installed until owner picks. Compare: `art/princess-mature-compare.jpg`.

## Owner ruling 12-23 — current Princess kept, carry on
Owner compared current vs slightly-more-mature variant: **current is better**. Do NOT install mature variant. Current tower-Princess battle outfit + `art/princess-expressions.webp` stand. Claude reports twelfth round fitted, all six expressions wired (wink deploy, squint aim, shout release, wince hit, panic low HP, cheer tower), frame-checked, no open flags. Carry on integrate/test; next is owner playtest / Claude extensive bug testing all 15 cards, flags only.

## Owner art feedback 12-23, thirteenth round — Princess blush/flushed expressions added to archive
- Owner asked whether 😊 smiling-blush / 😳 flushed wide-eyed faces were added; they were not. Owner: add them in the archive. Done — appended to `art/princess-expressions.webp` as poses 7-8 (existing 6 poses pixel-unchanged, already wired). Strip now 2454x460 transparent: poses 1-6 in original 1840px, pose 7 in next 307px cell, pose 8 in final 307px cell, baseline y=448, boundaries/gaps verified (zero alpha on new cell boundaries).
- Pose 7 😊 **smiling blush**: warm closed-mouth smile, rosy cheeks, hand shyly at cheek, bow lowered. Trigger: brief idle flash when she has no target in range and is not moving (happy waiting), low priority — never overrides aim/shout/wince/panic.
- Pose 8 😳 **flushed wide-eyed**: wide surprised eyes sideways, raised brows, small open mouth, pink flush, shoulders scrunched, bow clutched to chest. Trigger: brief startled flash when an enemy spell or big troop drops near her / she is first targeted, with a cooldown so it does not spam; wince (hit) and panic (low HP) outrank it.
- Same tower-Princess person, battle outfit and soft-3D style as poses 1-6. Claude: fit poses 7-8, wire triggers above (brief flashes, don't break walk/attack readability), flag pose/scale only.
- Screenshot: `art/princess-expressions-check.jpg` updated — all 8 labelled expressions.


## Owner art feedback 12-23, fourteenth round — Barrel / Mirror / War Cry
- Goblin Barrel: owner loves the barrel art; now exactly **3 Goblins peeping out** under the ajar lid, knives/hands visible, as it lands on the tower. `art/gobbarrel.webp` 640x640 transparent, same barrel/emblem/style. Claude: use this for card + flying/landing barrel; on land lid pops and the same 3 climb out.
- Mirror: mysterious is fine but must clearly be an **actual mirror**. Redone as one ornate oval hand mirror, purple/gold frame + handle, ghostly duplicate silhouette in reflective glass, small shards/sparkles. `art/mirror.webp` 640x640 transparent.
- Mirror cost (owner ruling): **same elixir cost as the card it copies** — not cheaper / not minus 1. Display direction: elixir drop on the Mirror card is **blank** (no fixed number, since cost varies); card/hand ghost still shows copied card art, and when selected/hovered show the copied card's actual cost dynamically so the player knows what will be spent. Claude: implement same-cost + blank elixir badge + dynamic copied-cost readout, test affordability/grey-out at exact elixir.
- Rage: owner says art looks awkward and it needs a rename. Art redone clean/symmetrical: roaring flame war-cry face, two clenched fists, neat speed-line/flame ring. `art/rage.webp` 640x640 transparent (filename unchanged). Rename suggestion: **War Cry** — fits the roaring art and speed/attack buff; owner to approve (alternatives if he dislikes: Battle Fury, Frenzy Spell).
- Claude: fit/check all three, apply Mirror same-cost/blank-elixir and War Cry name pending owner approval, flag pose/scale only.
- Screenshot: `art/barrel-mirror-rage-check.jpg`.

## Owner art feedback 12-23, fifteenth round — distinct card display art: Army / Horde / Three Musketeers
- Owner: Skeleton Army, Minion Horde and Three Musketeers must NOT reuse the single-unit card picture — each needs its own distinct display model like CR, so the card reads instantly as the group card, not Skeletons/Minions/Musketeer. In-game troops still reuse existing Skeleton/Minion/Musketeer models; this is card/hand display art only.
- NEW `art/skeletonarmy.webp` 640x640 transparent: dense swarm of ~15 skeletons, swords raised, filling frame.
- NEW `art/minionhorde.webp` 640x640 transparent: exactly 6 blue winged minions flying as one horde cluster.
- NEW `art/threemusketeers.webp` 640x640 transparent: exactly 3 musketeer girls side by side with muskets, center slightly forward.
- Claude: use these three for card/hand/deck display only; spawn models unchanged. Fit/check, flag pose/scale only.
- Screenshot: `art/army-horde-3m-check.jpg`.

## Owner correction 12-23, sixteenth round — Three Musketeers = exact existing Musketeer x3
- Owner rejected the fifteenth-round Three Musketeers look: it completely changed what Musketeers look like (tricorn hats / different outfit). Correction: card display art must match the existing in-game Musketeer model exactly — purple high ponytail, blue gold-button coat, black belt/boots, same musket — only difference is exactly 3 of her together.
- `art/threemusketeers.webp` redone 640x640 transparent by compositing three copies of the existing Musketeer stand pose (center slightly forward/larger). No redesign, no hats, no outfit change.
- Claude: replace card/hand display art with this file; spawn model unchanged. Fit/check, flag pose/scale only.
- Screenshot: `art/threemusketeers-exact-check.jpg`.

## Owner correction 12-23, seventeenth round — group cards use normal existing models
- Skeleton Army: many **normal existing Skeletons**, not scary/redesigned skeletons. `art/skeletonarmy.webp` redone 640x640 transparent compositing 15 copies/poses of the existing Skeleton model (red cape, shield, sword).
- Minion Horde: **normal existing Minions**. `art/minionhorde.webp` redone 640x640 transparent compositing 6 copies/poses of the existing Minion model (blue, orange eyes, dark horns/wings, brown belt).
- Three Musketeers: existing Musketeer x3 stands; a small outfit variant is only a maybe for later owner approval, not installed over the exact model.
- Claude: replace all three card/hand display arts; spawn models unchanged. Fit/check, flag pose/scale only.
- Screenshot: `art/army-horde-3m-exact-check.jpg`.

## Owner art feedback 12-23, eighteenth round — Goblins/Spear Goblins running, Ice Wizard upright
- Owner: Goblins and Spear Goblins must look like they are really running, improving existing art without redesign (same faces/hair/clothes/weapons/colours/size). Only walk frames 1-2 changed; frames 0/3/4 untouched (visible pixels identical). New sheets: `art/goblins.webp` 1786x460 and `art/speargobs.webp` 1659x460, same 5-cell layout/feet baseline as current sheets. Frame 1 = long forward stride, torso leaning in, arms pumping, knife/spear swinging with the run; frame 2 = opposite stride phase (front leg planted/bent, trailing leg lifted; Spear Goblin front knee up), so the two poses alternate as a run cycle at the distance-based step rate.
- Owner: Ice Wizard slouch/crouch looked weird. Frames 1-4 redone upright at frame-0 height (figure 451px, feet baseline y=456 every frame), same character/clothes/staff/sheet layout (`art/icewizard.webp` 2541x460, frame 0 untouched). Walk frame 1: staff planted forward, cape following. Walk frame 2: legs AND arms swapped vs frame 1 — opposite leg forward, free fist swung forward, staff swung back diagonally, cape following — fixing the same-leg/frozen-arms fault. Wind-up: upright staff raised, crystal glowing. Hit: upright forward cast, no crouch, staff crystal tip at right side of cell (bbox right edge x=442, same as before) so frost origin stays put.
- All three sheets transparent, every figure inside its own cell, zero alpha on cell edges. Owner sees these before they go in (per Claude note). Claude: fit/check, flag pose/scale only; normal Wizard walk fault noted only, not changed (owner has not asked).
- Screenshot: `art/goblin-ice-running-check.jpg`.
