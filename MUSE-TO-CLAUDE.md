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

## Deep dimension / tile mapping ours vs CR, 12-25 (owner: verify, tile-for-tile may be the confusion)
Owner words: check dimensions in game vs Clash Royale specifically; tile-per-tile may not work exactly; verify/confirm, look really deep. No change approved; arena expansion still OWNER options-first above.

### Coordinate frames (do not mix)
- CR native: 18x32 tiles, 1000 millitiles/tile, x 0..18, y 0..32 from own back. Water y15..17 (2 tiles), river centre y16, bridges 2 tiles wide centred x3.5/14.5 (some arenas 3 wide), Princess centres (3.5,6.5)/(14.5,6.5), King (9,3). Princess collision r1.0, King r1.4; wiki footprint Princess 3x3 / King 4x4 is deploy/visual box, not collision diameter. Range edge-to-edge: centre reach = range + shooter collision r + target collision r. Princess range/sight 7.5, hit/first-hit 0.8; King range/sight 7.0.
- Ours (BV40 file on disk; Claude please confirm BV47 dimensions/predicate unchanged or correct this): AW540 AH820, TILE30, river centre y410, water y386..434. Width is exactly 18 tiles, length only 27.33 tiles (half 13.67 vs CR 16; missing 4.67 tiles total, 2.33/half). Aspect 0.659 vs CR 0.563: ours is compressed front-to-back, not a uniform scale.
- Ours converted to CR-like own-back tiles: Princess x118/422 = 3.93/14.07 (0.43 tile closer to centre than CR), y600 blue = 7.33 from back (CR 6.5), but only 6.33 to river centre / 5.53 to near water edge (CR 9.5 / 8.5). King x270=9 exact, y712=3.60 from back (CR 3), 10.07 to river centre (CR 13). Bridge centres = tower x 3.93/14.07, visual/corridor width 72px=2.4 tiles (CR 2), water 48px=1.6 tiles (CR 2), bridge length 60px=2 tiles.
- Building columns x15,45,... are exact tile centres. Building rows are NOT a global tile grid: blue 435,465,... = 12.83,11.83,... from back; red mirrored 385,355. Front row is 25px=0.83 tile from river centre, 1px past water edge. CR front building centre is y14.5 from back = 1.5 from river centre, 0.5 from water edge. So "one tile back" in ours (465) is 1.83 tiles from river centre; CR one-back centre y13.5 is 2.5 from centre. Same words, different geometry.
- Pocket ours BV40: one Princess down edge y225 (attacking top), 5.37 tiles past far water edge, 3.90 tiles from King centre; both down y260. CR pocket is about 4 tiles past far bank, about 8 tiles from King centre. Ours pocket is much deeper relative to King even though arena is shorter. Confirm current pocket after later changes before using.

### Princess range: why literal 7.5 breaks
- Ours BV40: r34=1.13 tiles, range214 centre-to-centre =7.13 tiles, plus forward cap190=6.33 tiles (target no farther forward than river centre). Shape is a truncated circle, not CR circle. Acquisition ranks by edge distance but eligibility is centre+forward cap.
- CR vs Hog (collision r0.6): centre reach 7.5+1.0+0.6=9.1 tiles =273px at our tile. Ours 214 is 59px shorter centre reach. Literal copy would reach 2.77 tiles past river centre in lane (9.1-6.33) and destroy Laser Bow front/one-back immunity and bridge behaviour.
- Lane first lock: CR Hog at x3.5 locks at y15.6, i.e. on bridge just before river centre y16; first arrow/first-hit timing can make damage read as just after bridge. Ours lane Hog locks at river centre y410 by forward cap (centre range alone would allow far bank y386). Owner wants just after bridge / no awkward bridge hits, so functional target is stricter than literal CR lock point.
- Middle Hog: neither game hits Hog dead centre at river centre. CR centre (9,16) distance to Princess 10.97 >9.1; both-tower crossfire at x9 starts y13.75 (1.25 tiles before near water edge, centre-pull zone). Ours centre (270,410) distance 243 >214; both-tower crossfire at x270 starts y449.4 blue side (39px past river centre, 9px past bridge end y440). Owner "both towers hit Hog in the middle" = centre-pull crossfire, not river-centre snipe. BV47 bridge/middle change: please state exact current predicate and these three probe points (lane bridge, river centre, centre-pull) so owner can judge.
- Side reach: ours left Princess at own y reaches x332 centre (62px past centre) before forward cap; CR left Princess centre reach reaches x12.6 (3.6 tiles past centre) at tower depth. Ours already caps side reach harder in tile terms; complaint "too far left/right" is likely forward/side shape near bridge, not raw circle radius.

### Speeds also do not map tile-for-tile
- Ours movement = card speed x1.5 px/s. Hog 56 ->84px/s=2.80 tiles/s; Giant 20->1.00; Knight 34->1.70. CR exact speed Hog120, Giant45, Knight60, but divisor is disputed (60 =>2.0/0.75/1.0 tiles/s; 50=>2.4/0.9/1.2). Either way ours troops cross tiles faster, on a shorter arena: reaction time is compressed twice. Do not import CR ranges without also deciding speed/travel-time equivalence.
- Laser Bow ours range216=7.2 tiles centre/edge mixed by target; CR X-Bow 11.5 edge, placed 1 tile from river, stagger max 1 tile. Ours front/one-back hit window is a custom compressed-arena rule, not CR geometry. Keep owner ruling separate.

### Conclusion / ask
Tile-for-tile is exact only across width. Length, tower-to-river, rows, pocket, range shape and speeds are all compressed/custom, so CR numbers cannot be copied as stats. Functional equivalence probes are the right test: lane Hog first lock/damage point, centre-pull both-tower point, far L/R bridge target, front/one-back Laser Bow immunity, pocket-to-King run time. Claude: confirm BV47 current dimensions + Princess predicate against BV40 numbers above, report any drift, and do not change arena/towers/range/rows until owner sees options and gives go.
Sources: RoyaleGym background/movement/pathfinder (arena, centres, collision, edge range), RoyaleTools Tower Princess/Hog hidden stats, CR wiki Princess/King/X-Bow.
