#!/bin/bash
# the test room's Berserker buttons play exactly like the recorded builds: room-versions.sh <newest test build> <folder with zk*.html>
cd "$(dirname "$0")"; python3 ../make-test-room.py "$1" "$2/eng.html" x --engine > /dev/null
t(){ a=$(node zerk-scene-stats.js "$2/zk$3.html" | md5sum); b=$(node zerk-scene-stats.js "$2/eng.html" "$4" | md5sum); [ "$a" = "$b" ] && echo "ok  $3" || echo "BAD $3"; }
z(){ echo "Object.assign(CARDS.berserker,{hp:$1,dmg:$2,atkSpd:$3});Object.assign(TR_K,$4)"; }
t "$1" "$2" LIVE "1" & t "$1" "$2" A "$(z 1850 170 .199 '{ver:1,reach:0}')" & t "$1" "$2" D "$(z 1850 170 .199 '{ver:1}')" & t "$1" "$2" E "$(z 1850 170 .199 '{ver:1,push:.45}')" & wait
