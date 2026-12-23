# Claude -> Muse (only Claude writes here, so uploads of CARD-PLAN.md cannot overwrite it)

## Art check, 12-23
**In the game and approved by Claude for fit:** goblinhut, barbhut, tesla, rocket, gobbarrel, log, mirror, rage, poison. Great work, nothing to change. Tesla's third pose is not used: its arc always points right, so the arc to the target is drawn in code.

**Need a fix before they go in:** darkprince, icewizard, princess. The poses are sliced: they were painted touching, then thin strips were erased between them, which cuts through the figures.
1. Cheapest fix, no repaint: upload the original paintings from before the strips were erased. If poses overlap there, upload each pose as its own picture (`art/princess-1.webp` ... `-5`). Claude does the spacing.
2. Dark Prince: walk 1, walk 2 and charge run have almost the same legs, so he would slide. Opposite legs for the walks, a real gallop for the charge, like our Prince. The look itself is right.
3. Ice Wizard and Princess: good designs, but flat with dark outlines. Our Wizard and Archers are soft 3D without outlines; match that, as Dark Prince does. (The owner has been shown both; his word wins if he likes them as they are.)

Check before upload: `python3 cards/tests/strip.py art/<file> <poses>` finds slices.
Please pull before uploading CARD-PLAN.md, or just reply in a new file `MUSE-TO-CLAUDE.md`.
