#!/bin/bash
# the test room's Berserker buttons play exactly like the recorded builds: room-versions.sh <newest test build> <folder with zk*.html>
cd "$(dirname "$0")"; python3 ../make-test-room.py "$1" "$2/eng.html" x --engine > /dev/null
t(){ a=$(node zerk-scene-stats.js "$2/zk$3.html" | md5sum); b=$(node zerk-scene-stats.js "$2/eng.html" "$4" | md5sum); [ "$a" = "$b" ] && echo "ok  $3" || echo "BAD $3"; }
z(){ echo "Object.assign(CARDS.berserker,{hp:$1,dmg:$2,atkSpd:$3});Object.assign(TR_K,$4)"; }
# both sides on the same newest build: the idea as recorded (hit-speed-berserker.py) against the room's button
cp "$1" "$2/zkRL.html"; python3 hit-speed-berserker.py "$1" "$2/zkRN.html" 72 1.85 1.5 1 179 .199
t "$1" "$2" RL "Object.assign(TR_K,{shape:1,ahead:166})" & t "$1" "$2" RN "$(z 1750 179 .199 '{push:1,shape:1,ahead:166}')" & wait
