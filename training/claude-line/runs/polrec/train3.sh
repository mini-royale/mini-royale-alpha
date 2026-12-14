#!/bin/bash
cd "$(dirname "$0")/../.." || exit 1
python3 policy/featurize.py runs/polrec/pol3.? runs/polrec/data3.npz && python3 policy/train.py runs/polrec/data3.npz runs/polrec/net3.pt 6 BEST
echo "train3 done $(date -u +%H:%M)"
