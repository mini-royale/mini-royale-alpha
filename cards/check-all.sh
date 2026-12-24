#!/bin/bash
# every check, in parallel (about 4 minutes). check-all.sh <build.html> <empty work folder>
F=$(realpath "$1"); S=$(realpath "$2"); cd "$(dirname "$0")/tests"; rm -rf $S/gate; mkdir $S/gate; G=$S/gate
node version-guard.js $F || exit 1   # card rules changed but BUILD_VER did not: stop here
python3 ../build.py ../../index.html $S/gco.html --cards-only | tail -1
(node old-cards.js ../../index.html $F > $G/old.txt 2>&1; node mirror.js $F > $G/mirror.txt 2>&1; node bridge.js $F > $G/bridge.txt 2>&1; node trio.js $F threemusk > $G/trio.txt 2>&1; for i in 0 1; do node pairs.js $F $i 6 > $G/pairs$i.txt 2>&1; done)&
(node parity.js ../../index.html $S/gco.html 12 > $G/parity.txt 2>&1; for i in 2 3; do node pairs.js $F $i 6 > $G/pairs$i.txt 2>&1; done)&
(for d in 0 1 2 3; do node online-sync.js $F $d 4; done > $G/online.txt 2>&1; for i in 4 5; do node pairs.js $F $i 6 > $G/pairs$i.txt 2>&1; done)&
(node random-matches.js $F 0 1 40 > $G/random.txt 2>&1; node audit.js $F 0 1 24 > $G/audit.txt 2>&1; node top-bots.js $F 0 1 6 > $G/top.txt 2>&1; node rage-debuff.js $F > $G/rage.txt 2>&1; node air.js $F > $G/air.txt 2>&1; node shove.js $F > $G/shove.txt 2>&1; node giant-jam.js $F > $G/jam.txt 2>&1)&
wait; for f in $G/*.txt; do echo "== $(basename $f)"; tail -n 4 $f | cut -c1-220; done
