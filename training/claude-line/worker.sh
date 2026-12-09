#!/bin/bash
# worker.sh <mode> <branch> — overnight training worker for a separate cloud session (owner 12-09: accelerate with all compute).
#   mode esdef : defense-head ES on BV19 (runs/esdef), the job moved off the main box
#   mode loopN : extra Loop line gaN warm-started from runs/loop3/state.json, own seeds (SEED_OFF), own dir runs/loopN
# Keeps its job alive, commits+pushes only its own run dir to <branch> every 20 min. Start detached: setsid nohup ./worker.sh <mode> <branch> >> runs/worker-<mode>.out 2>&1 < /dev/null &
cd "$(dirname "$0")"; MODE=$1; BR=$2; R=/home/user/mini-royale-alpha
./engines/mk19.sh >/dev/null 2>&1 || { git -C $R fetch -q origin main && ./engines/mk19.sh; }
case $MODE in
  esdef) DIR=runs/esdef; PAT="es.js 400 8 6 def"
    run(){ ENGINE=/home/user/engines/bv19-def.html ES_KEY=DEFNET DEFNET_INIT=runs/es18/defnet-m120.json ES_DIR=esdef setsid nohup node es.js 400 8 6 def >> runs/esdef.out 2>&1 < /dev/null & } ;;
  loop*) N=${MODE#loop}; DIR=runs/loop$N; PAT="node loop.js 40 ga$N"
    [ -e $DIR/state.json ] || { mkdir -p $DIR; cp runs/loop3/state.json $DIR/state.json; }
    run(){ LOOP_DIR=loop$N TAGP=ga$N SEED_OFF=$((N * 10000000)) ENGINE=/home/user/engines/bv19-ship.html ENGINE_SHA=13502177 BUILD_VER=19 setsid nohup node loop.js 40 ga$N >> runs/loop$N.out 2>&1 < /dev/null & } ;;
  *) echo "unknown mode"; exit 1;;
esac
git -C $R checkout -q -B $BR 2>/dev/null
K=0
while :; do
  pgrep -f "$PAT" >/dev/null || { run; echo "$(date -u +%H:%M) started $MODE"; }
  K=$((K+1)); if [ $((K % 20)) -eq 0 ]; then
    git -C $R add -A training/claude-line/$DIR training/claude-line/runs/*.out >/dev/null 2>&1
    git -C $R diff --cached --quiet || git -C $R commit -q -m "worker $MODE: auto-save $(date -u +%H:%M)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT" >/dev/null 2>&1
    git -C $R push -q -u origin $BR >/dev/null 2>&1 && echo "$(date -u +%H:%M) pushed" || echo "$(date -u +%H:%M) push failed"; fi
  sleep 60
done
