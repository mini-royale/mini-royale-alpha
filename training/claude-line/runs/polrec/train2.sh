#!/bin/bash
cd "$(dirname "$0")/../.." || exit 1
python3 policy/featurize.py runs/polrec/pol.? runs/polrec/pol2.? runs/polrec/data2.npz && python3 policy/train.py runs/polrec/data2.npz runs/polrec/net2.pt 5 BEST
echo "train2 done $(date -u +%H:%M)"
