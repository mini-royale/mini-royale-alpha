#!/bin/bash
# copy-then-improve step 1: record 15000 more games (resumable: pool.js skips finished jobs). 4 shards.
cd "$(dirname "$0")/../.." || exit 1
export ENGINE=/home/user/engines/bv19-ship.html BUILD_VER=19 POLREC=runs/polrec/pol2
for s in 0 1 2 3; do nice -n 5 node pool.js runs/polrec/jobs2.json runs/polrec/games2.jsonl.$s $s 4 runs/polrec/variants.json & done; wait
echo "done $(date -u +%H:%M) games $(cat runs/polrec/games2.jsonl.* | wc -l)"
