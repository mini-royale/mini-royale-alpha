#!/bin/bash
# Offense teacher v2: 2400 games of M6 (FIX6 + back-play menu) vs CHL/F6/ga7/ga9/adA; every attack option + hold rolled 780 ticks (13 s);
# train ATKNET (zero-init residual, warm start = current attack net); effect check; 2000-game step test vs FIX6.
cd "$(dirname "$0")/.." || exit 1
while ! grep -q "STEP DONE" runs/bv39/defnet1b.out 2>/dev/null; do sleep 30; done
export EMUL=1 BUILD_VER=39 ENGINE=/home/user/engines/bv39-off.html; mkdir -p runs/teacher/off; rm -f runs/teacher/off/*
for s in 0 1 2 3; do OFFT=runs/teacher/off/rec.jsonl OFFT_H=780 nice -n 5 node pool.js runs/teacher/off-jobs.json runs/teacher/off/g.$s $s 4 runs/teacher/off-v.json & done; wait
python3 -c "import json; v = json.load(open('runs/teacher/off-v.json')); json.dump({'A': v['M6']}, open('runs/teacher/off/src.json', 'w'))"
NIN=114 OFFGLOB="runs/teacher/off/rec.jsonl.*" python3 distill_atk.py runs/teacher/off/src.json runs/teacher/off/out.json 120 16 1e-3 800 > runs/bv39/off1-train.out 2>&1 || { echo "OFF1 TRAIN FAILED" >> runs/bv39/off1-train.out; exit 1; }
python3 -c "import json; a = json.load(open('runs/teacher/off/out.json'))['A']; v = json.load(open('runs/teacher/off-v.json')); json.dump({'A': a, 'B': v['F6']}, open('runs/bv39/off1-variants.json', 'w'))"
fixes/effect.sh runs/bv39/off1-variants.json >> runs/bv39/off1-train.out 2>&1
git add -f runs/bv39/off1-train.out; fixes/step.sh runs/bv39/off1-variants.json off1 44000000
