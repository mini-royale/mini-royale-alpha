# Mini Royale master plan

Live game: `index.html` on main (BV39). Card work: branch `claude/new-cards`, in a separate test copy.
Nothing ships without the owner's explicit go for that exact version.

## Who does what
- Owner: picks cards, approves stats, gives the go to ship.
- Projects chat (this branch): stats, abilities, targeting, effects, sounds, menus, tests.
- Bot chat: bot brains, bot decks, tier rankings, retraining after the cards are settled.
- Muse: artwork only, as separate image files. Kept to a minimum.

## Projects
| # | Project | Status |
|---|---|---|
| 1 | About 10 new cards | Waiting for the owner to pick cards |
| - | Other projects | To be added by the owner |

## Project 1 steps
1. [x] Map how cards are wired (checklist below, read from BV39).
2. [ ] Owner picks cards; stats confirmed one batch at a time.
3. [ ] Build batch 1 (2-3 cards that reuse existing abilities) with placeholder art. Test.
4. [ ] Owner looks at screenshots or a test version. Repeat for the next batches.
5. [ ] One single art request to Muse for all approved cards.
6. [ ] Rebase onto the bot chat's BV40 if it has shipped; agree the build number with the bot chat.
7. [ ] Send the bot chat the final stats, abilities and commit so it retrains once.
8. [ ] Owner go, then ship.

## Tests every batch must pass
- Matches without new cards: identical to BV39 on the same seeds.
- Each new card against every existing card, from both sides: no crash, no stuck unit.
- Many full matches; same seed replays to the same result; snapshot/restore mid-match gives the same result.
- Real browser at phone size, screenshots checked.

## Checklist: every place a card touches
Line numbers are BV39 and will move. Search for the name instead.

Every card
- [ ] `CARDS` (568): stats, flags, description. This also puts it in `POOL` (607), so it appears in the
      deck builder, Shuffle and the archetype deck buttons. `internal:true` hides spawn-only units.
- [ ] `CHAR_MAP` (1038): art strip. With no art, the drawn fallback `switch(key)` (about 1229) needs a case.
- [ ] `BUILD_VER` (1544): new number at ship time, so old and new versions cannot join the same online match.
- [ ] Fixed deck lists (`AI_DECKS` 694, `CHLG_DECKS` 931): leave alone, the bot chat owns them.

Troops
- [ ] `ANIM` (1076): frame count and kind (`troop` or `fly`); `frameForUnit` (1080) if the frame order differs.
- [ ] `MASS` (3638): weight for pushing. Missing = 3. Prefer a mass already in `MF85` (3640).
- [ ] `DRAW_R` (4502): drawn size. `bodyR` in `CARDS` is the real collision size.
- [ ] `MR_ATK` (8208) attack sound; `MR_DEATH` / `MR_DEATH_SMALL` (8244) death sound.
- [ ] `formationOffsets` (2475): only 5 distinct spots, so a 6th unit lands on top of the 1st.
- [ ] `FLING_SMALL` (3480) for tiny swarm units.

Splash troops (easy to miss: these go by card name, not by a flag)
- [ ] Ranged splash: name list that creates the `tsplash` shot (3971).
- [ ] Same card in the "tower damage lands on arrival" list (3981), or towers are hit twice.
- [ ] Self-centred splash: Valkyrie/Berserker name checks (3968).
- [ ] Shot drawing by `fromKey` (5050).

Ranged, no splash: `ranged:true` fires an arrow; other shot types are chosen by name (3982-3983).

Buildings
- [ ] `building:true`, `lifetime`; `buildingFootR` (2592); `ANIM` kind; `MR_DEATH_BLDG` (8246).

Spells
- [ ] `ALL_SPELLS` (630); `castSpell` (2312): instant by default, travelling spells need their own branch.
- [ ] `applySpellHit` (2357): damage, stun, freeze, reset and knock work from flags. Colour is by name.
- [ ] `mrSfxSpell` (8296); aim circle colour (5478).

Spawners and death effects (all from flags)
- [ ] `spawnKey` + `spawnCd` (repeat), `deathSpawnCount`, `splitKey`, `deathBomb`, `deathDmg`.
- [ ] `mrSfxSpawn` (8274) is silent unless the card name is listed.

Brand-new abilities
- [ ] New timers live on the unit as plain numbers: `serUnit` (6683) then copies them by itself, but they
      must be set in `deployUnit` (2533) and added to `stateHash` (1574).
- [ ] New lists on the match `S` must be added to `snapState` AND `restoreState`, and to `stateHash` (1574).
- [ ] Random only through `sRand`. Mirror any up/down offset for the red side.
- [ ] Check the effect on towers, buildings, flyers and burrowed Miners.
