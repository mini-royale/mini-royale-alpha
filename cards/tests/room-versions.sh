#!/bin/bash
# the test room's Live plays exactly like the build it is made from: room-versions.sh <newest test build> <folder with zk*.html>. (Muse's idea of 12-26, tests/hit-speed-berserker.py, is archived; the room's own versions are held against text and video by comparison.js and film-comparison.js --check)
cd "$(dirname "$0")"; python3 ../make-test-room.py "$1" "$2/eng.html" x --engine > /dev/null
t(){ a=$(node zerk-scene-stats.js "$2/zk$3.html" | md5sum); b=$(node zerk-scene-stats.js "$2/eng.html" "$4" | md5sum); [ "$a" = "$b" ] && echo "ok  $3" || echo "BAD $3"; }
# the same newest build on both sides
cp "$1" "$2/zkRL.html"
t "$1" "$2" RL "Object.assign(TR_K,{shape:1,ahead:166})"
