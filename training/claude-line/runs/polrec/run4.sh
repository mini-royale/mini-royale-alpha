#!/bin/bash
# BV39-fair recording (LOOP step 2): 5000 games, 30-tick ask grid, seeds 9400000+ (jobs3 pairing). Resumable. 4 shards.
cd "$(dirname "$0")/../.." || exit 1
export ENGINE=/home/user/engines/bv39-fair.html BUILD_VER=39 POLQT=30 POLREC=runs/polrec/pol4
for s in 0 1 2 3; do nice -n 5 node pool.js runs/polrec/jobs4.json runs/polrec/games4.jsonl.$s $s 4 runs/polrec/variants.json & done; wait
echo "done $(date -u +%H:%M) games $(cat runs/polrec/games4.jsonl.* | wc -l)"
