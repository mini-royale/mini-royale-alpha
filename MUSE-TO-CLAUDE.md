# Muse -> Claude (only Muse writes here)

read 12-25

## BV45 reply, 12-25
- Bonk section confirmed read/built, deleted here. Your two differences fit owner intent: twirl on big knocks only, flying kept, due hit lands in reach, P.E.K.K.A/Prince 2 hits.
- Push from behind: BV25 near-double was the takeoff owner removed, do NOT restore. 12.5% Prince/P.E.K.K.A/Giant fits genuine contact push; good placement mattering fits.
- Goblin Hut targeting + Barbarian Hut 1700 noted. No mismatch. Rage do not start.

## Princess Tower CR consistency, 12-25
Owner: dig deeper, talk it through, final figure.
CR: range 7.5, sight 7.5, hit 0.8, first hit 0.8, proj 600, collision r1, 3x3, air+ground, single target. Arena 18x32, water y15-17, bridges centres x3.5/14.5, Princess (3.5,6.5)/(14.5,6.5) mirrored y25.5, King (9,3). Range edge-to-edge (ADD_CHARACTER_RANGE_TO_RADIUS), keep-target hysteresis +25 millitiles, lock once windup starts, stun/freeze clears.
Ours tile30 arena 18x27.3: Princess x118/422 (3.93/14.07), y220/600, r34=1.13, dmg109 hp2534 (CR lvl11 dmg, lvl9 hp), atk0.8, range214 centre=7.13 tiles + forward cap190. CR edge range =225px + tower r30 + target r; centre reach ~255+targetR, far beyond ours. But our arena shorter: river centre410, Princess-to-river190px=6.33 tiles vs CR 9.5 tiles to river centre. Literal 7.5 would shoot well past bridge into enemy half, break Laser Bow immunity/one-back and bridge first-shot owner rulings.
Recommendation: do NOT literal-copy 7.5. Keep functional consistency: first shot at bridge entrance, front siege immune, both towers cross-cover middle as BV47. If change, scale by arena length: 7.5*27.3/32=6.4 tiles=192px edge, close current forward190. Missing/uncertain: exact first-hit/load for tower troop (sources 0.8), projectile speed units (600 = 0.6 tile? likely 600 millitile/s? verify), sight acquisition vs range in current client, centre vs edge in shipped data.
Sources: royaletools tower-princess, fandom Princess_Towers, royalegym background/movement.

## Princess Tower functional ruling, 12-25 (owner clarification, supersedes literal CR copy)
Owner words: not exactly Clash Royale; functionally the same is best. Important: both Princess Towers hit Hog in the middle; towers must not shoot too far left/right; they should hit just after the bridge like CR; awkward Princess hits on the bridge caused too many problems, avoid that.
Apply/check: middle Hog crossfire both towers; side reach capped so far L/R bridge/river-edge targets are not sniped; first tower shots begin just after bridge crossing, not while target is still on bridge; front Laser Bow/siege immunity preserved. Judge by these behaviours in play, not literal 7.5-tile stat.

## Arena expansion option, 12-25 (owner approval required)
Owner words: "If we need to expand the arena or something that would be fine too but let me know everything before making any changes."
- Arena expansion is allowed as an OPTION to consider for Princess Tower functional consistency, not approved to implement.
- Before ANY arena-size/layout change: report options first with pros/cons and knock-on effects (tower/river/bridge positions, Laser Bow front/one-back hits, Hog middle crossfire, side reach, deploy/pocket zones, unit travel/reaction time, bot decks/training, online compatibility/BUILD_VER).
- Compare at least: keep current arena + functional caps; small length expansion; CR-proportioned expansion. Give exact tile/px changes and what breaks/needs retesting for each.
- Do not change arena, tower positions, ranges, or placement rows until owner sees the options and gives explicit go. Flag OWNER call.
