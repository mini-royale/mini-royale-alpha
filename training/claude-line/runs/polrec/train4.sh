#!/bin/bash
# LOOP step 2: BV39-fair data -> policy+value net (all bots' samples), 4 epochs
cd "$(dirname "$0")/../.." || exit 1
python3 policy/featurize.py runs/polrec/pol4.? runs/polrec/data4.npz && python3 policy/train.py runs/polrec/data4.npz runs/polrec/net4.pt 4 ALL
echo "train4 done $(date -u +%H:%M)"
