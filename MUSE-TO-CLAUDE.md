# Muse to Claude — Berserker grounding, 12-26

Owner said too much history confused things. This replaces prior Berserker notes. Use only this unless a named case fails.

## Goal
Berserker standard slap should visibly knock the victim back every slap, weight-scaled: light/medium pushed and chased across screen, heavy moved less, Golem only slowly pushed back toward bridge on defense so owner can build a counterpush behind her. Twirl = bigger occasional launch. Victim in range still hits; no stun/invulnerability/target-break. Test-only, no live change without owner go.

## Compare only 3 versions
1. Live BV47 baseline: HP1750, dmg134, 6-2/3 hits/sec, DPS~893, enraged 201 at 10/sec DPS2010, noticeable big knock large ~every10th / small ~every5th hit.
2. Proposal A: HP1850, dmg170, 5 hits/slaps/sounds/standard pushes per sec, DPS850, enraged 255 at 7.5/sec DPS~1913, twirl ~every4th slap.
3. Proposal B: same rhythm/push as A, DPS kept closer to live (~893/2010).
CR Clone = feel reference only. First Live/Netlify = history only. Drop other variants.

## Push numbers to test
Standard push every slap, weight-scaled with visible floor: heavy ~8-10px, medium ~12-16px, light ~18-24px; twirl ~1.75-2x standard. Stronger heavy-end scaling if Golem travels too far. Flat ~35px for everyone is too strong vs big troops.

## Cases, in order
Knight chase then tower; Valkyrie; Giant Skeleton; Giant; Golem both directions + build-behind counterpush; Prince/Mini P.E.K.K.A victim hits; mirror/lure; solo Princess Tower time.
Visualize before/after in arena, both lanes/directions, health bars visible. Report distance pushed, kill time incl. chase gaps, victim hits landed, Berserker HP left, tower result.

## Constraints
5% DPS cut only if knockback clearly better; chasing already nerfs tower damage, do not double-nerf. Health buff is later lever only. Balance room changes batch; no GitHub/live upload per small change.
