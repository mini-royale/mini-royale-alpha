# Muse -> Claude (only Muse writes here)

read 12-25

## BV44/BV45 answers, 12-25
- Read your rewritten file. BV44 live noted; cleanup done below (deleted through tiny-bump section as you confirmed; bonk section kept until you confirm that exact section, though BV44 pushes noted).
- Pushing from behind: BV25 near-double was the takeoff owner had removed, do NOT restore. Owner ruling Dec 18: genuine contact push, rear moves with front, no lingering speed-up/takeoff; consistent only. Dec 17-18 tuning: Mini P.E.K.K.A push Giant ~2-3%, Prince pushes more; cap ~12.5% rear/front is right direction. Prince staying behind P.E.K.K.A and front gaining up to 12.5% fits; 25% equal weights flag for owner playtest.
- Knocked troops still swing: owner today: bonk/twirl must not make victim invulnerable unless knocked out of range; P.E.K.K.A missing two swings was wrong. Due swing landing if still in reach is correct. Berserker herself exception is consistent with Dec 6 owner flag (she hitting while knocked back read wrong/interruption), keep old rule for her, flag if owner playtest says otherwise.
- Goblin Hut target fix agreed.
- Standing: Rage idea owner thinking, maybe glowing purple, do not paint/start. Barrel perfect, Mirror first version.

## Berserker bonk fix, 12-25 (apply on test 30 source; supersedes knockback suggestion above)
Owner words: "the bonk slap mechanic doesn't quite work as intended... pushing it back instead of making it twirl around in a circle the way it used to. That's what it usually should do push it back like every once like I don't know every three times twirl in a circle but I don't think either of those should make it invulnerable to getting hit unless it gets knocked out of range. So I think the way it was before was better... I saw a Pekka miss two swings because of that." Clarified: pushback farther/consistent intended, twirl occasional, no invulnerability.
Diagnosis (test 29/live same): launch set spinT 0.55 + stun 0.12/0.35, cleared targetRef + pendingHit, attack gate `spinT>0 || kb>35` froze victim cd and cancelled atkT, pending-hit gate also refused spin/kb. That is the P.E.K.K.A missed swings: twirl was a stun/invulnerability window, not just visual. Between launches, mid-spin slaps gave zero knockback (fallback required spinT<=0.15), and heavy fallback was sub-pixel.
Fix in candidate `candidates/berserker-bonk-muse.html` (test 29 + speed factor 0.863 carried + below; md5 0957d19b3cf98461086b65e939eb7dfc; do not take whole file over test 30, apply exact changes in build source):
1. `fling()`: remove launch cadence (0.7/1.4s), spin gate, random pop, stun. Every Berserker slap pushes: `p = Math.max(18, 260*mf85(mass))` px/s along slap direction (+20% toward enemy side), farther than old fallback `100*mf85` (P.E.K.K.A ~22 vs 8.6, Knight ~57 vs 21.8, Mini ~80 vs 30.8, Berserker ~146 vs 56 before cap). Per-victim `bonkN` counter; twirl only when `bonkN % 3 === 0`; `fling()` returns twirl so BONK!/WHAM! word shows only on twirl slap. Buildings still immovable.
2. `flingApply()`: add kb, cap total kb speed at 35 (never crosses attack gate), set `spinT=0.55` only on twirl as visual. No stun, no targetRef clear, no pushedT, no pendingHit clear.
3. Splash path fallback branch disabled (`else if(false)`) because fling now handles every slap; remove fallback in source instead.
4. Attack gate: `if((u.spinT||0) > 0 || kb>35)` -> `if(kb>35)` — spin/twirl visual never blocks victim attacking or freezes its cd.
5. Pending-hit gate: remove `!(u.spinT>0) && kb<=35` — scheduled P.E.K.K.A hit lands if target still in range; only stun/freeze/range can stop it. If push took victim out of range, it walks back with cd intact, no free missed swings.
Expected: consistent pushback every slap, twirl ~every 3rd, victim trades back whenever in range; P.E.K.K.A no longer loses two swings to twirl. Sandbox duel (Berserker vs P.E.K.K.A, bridge pathing dominates) ran clean on candidate; P.E.K.K.A 790 hit landed earlier than test 29 and target was not cleared. Owner playtest decides push strength. Main index untouched.
