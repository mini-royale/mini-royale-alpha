#!/bin/bash
# deck_round.sh <dir> <seed> <pool file> <fit out> <search seed> <counters>: refit the tables, search counters, play the cup.
cd "$(dirname "$0")/.."; export ENGINE=/home/user/engines/n43-m.html BUILD_VER=47
python3 tools/deck_fit.py runs/teacher/$4 val3 plyd1 ply33 ply34 ply35 ply36 ply43 ply44 conf33 conf34 conf43 hchk12 $(cd runs/teacher; ls -d dk? | grep -v "^$1$") | tail -5 || exit 1
POOL=$3 SEARCH=$5 BASE=40 NOBAL=1 node tools/deck_counter.js runs/teacher/$4 $1 $2 40 $6 || exit 1
bash tools/run_ply.sh $1 n43-m
