#!/bin/bash
# LOOP step 3a, unattended: wait for net4 -> export value net (base CHL, VK 1000) -> one SPRT vs CHL (max 600) -> commit+push. One notification at the end.
cd "$(dirname "$0")/../.." || exit 1
while ! grep -q "train4 done" runs/polrec/train4.log; do sleep 60; done
python3 policy/exportv.py runs/polrec/net4.pt runs/polrec/variants.json CHL 1000 runs/bv39/val4-variants.json
ENGINE=/home/user/engines/bv39-pol.html BUILD_VER=39 node sprt.js runs/bv39/val4-variants.json val4 15 39400000 > runs/bv39/val4.out 2>&1
git add -f runs/polrec/train4.log runs/polrec/net4.pt runs/bv39/val4.out runs/bv39/val4-variants.json
git commit -qm "LOOP 3a: value net at look-ahead horizon vs CHL: $(tail -1 runs/bv39/val4.out)" && git push -q origin claude/a3-claude-line
echo "STAGE3A $(grep -o 'value logloss.*baseline[^)]*)' runs/polrec/train4.log | tail -1) | $(tail -1 runs/bv39/val4.out)"
