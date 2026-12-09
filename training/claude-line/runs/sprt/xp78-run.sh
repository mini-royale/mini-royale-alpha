#!/bin/bash
# xp78: ga7-8c2 (A) vs each exploiter (B), SPRT <=5 blocks (200 games), engine bv19-ship
cd "$(dirname "$0")/../.."; export ENGINE=/home/user/engines/bv19-ship.html
S=runs/sprt/xp78-summary.txt; : > $S
for id in x9esb3-g1m x9keep0mmm x7patP2mmm-l3 x7keep2m x7keep0mm x7patP2mmm-l7; do
  node sprt.js runs/sprt/xp78-$id-variants.json xp78-$id 5 7400000 > runs/sprt/xp78-$id.log 2>&1
  v=$(grep "SPRT verdict" runs/sprt/xp78-$id.log | sed -E 's/.*verdict: (.*); A ([0-9.]+) over ([0-9]+) games/\2 \3 \1/')
  set -- $v; echo "$id A=$1 games=$2 verdict=${*:3}" >> $S
done
echo DONE >> runs/sprt/xp78-done.flag
