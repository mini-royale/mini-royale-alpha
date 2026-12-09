#!/bin/bash
# mk19.sh — rebuild the BV19 training engines from git: bv19-ship = main 0dd5599 index.html (sha 13502177);
# bv19-def = bv19-ship + def-from-ship.patch (older embedded Challenger profile used by the defense-head ES, same as bv18-def vs bv18-ship; BUILD_VER hunk skipped) (sha f27d3a62)
set -e; cd "$(dirname "$0")"; E=/home/user/engines; mkdir -p $E
git -C /home/user/mini-royale-alpha show 0dd5599:index.html > $E/bv19-ship.html
cp $E/bv19-ship.html $E/bv19-def.html; patch -s -p1 $E/bv19-def.html < def-from-ship.patch || true; rm -f $E/bv19-def.html.rej $E/bv19-def.html.orig
sha256sum $E/bv19-ship.html $E/bv19-def.html | cut -c1-8
