#!/bin/bash
# keepalive.sh — one watchdog for all training (owner 12-08: must keep running; visible as one tracked task).
# Starts and re-starts: overnight.sh (Loop + Champion checks) and es.js (BV18 brain trainer, recording decisions).
# Every 20 min: commits + pushes training state (no human needed to save progress).
cd "$(dirname "$0")"
ENG=/home/user/engines/bv19-def.html  # CURRENT = BV19 (main 0dd5599) since 12-09 03:40; engines rebuilt by engines/mk19.sh
eng(){ [ "$(sha256sum $ENG 2>/dev/null | cut -c1-8)" = f27d3a62 ] && [ "$(sha256sum /home/user/engines/bv19-ship.html 2>/dev/null | cut -c1-8)" = 13502177 ] && return 0
  ./engines/mk19.sh >/dev/null 2>&1; echo "$(date -u +%H:%M) engines rebuilt $(sha256sum $ENG | cut -c1-8)"; }
N=0
save(){ for i in 1 2 3 4 5 6; do [ -e ../../.git/index.lock ] && { sleep 5; continue; }
    git add -u runs >/dev/null 2>&1; git add runs/es18/state.json runs/es18/es.log runs/es18/es-best.json runs/esdef/state.json runs/esdef/es.log runs/esdef/es-best.json runs/loop3/state.json runs/loop3/loop.log runs/loop9/state.json runs/loop9/loop.log >/dev/null 2>&1
    git diff --cached --quiet || git commit -q -m "Auto-save: training state $(date -u +%H:%M)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT" >/dev/null 2>&1
    git push -q origin claude/a3-claude-line >/dev/null 2>&1 && echo "$(date -u +%H:%M) saved+pushed" || echo "$(date -u +%H:%M) push failed"; return; done; }
while :; do
  [ -e runs/PAUSE_LOOP ] || pgrep -f overnight.sh >/dev/null || { setsid nohup ./overnight.sh >/dev/null 2>&1 < /dev/null & echo "$(date -u +%H:%M) started supervisor"; }
  if [ ! -e runs/PAUSE_ESDEF ] && ! pgrep -f "es.js 400 8 6 def" >/dev/null; then eng
    ENGINE=$ENG ES_KEY=DEFNET DEFNET_INIT=runs/es18/defnet-m120.json ES_DIR=esdef setsid nohup node es.js 400 8 6 def >> runs/esdef.out 2>&1 < /dev/null &
    echo "$(date -u +%H:%M) started defense-head trainer"; fi
  if [ ! -e runs/PAUSE_FULL ] && ! pgrep -f "es.js 400 8 6 full" >/dev/null; then eng; mkdir -p runs/es18/rec
    ENGINE=$ENG REC=runs/es18/rec/dec.bin ES_DIR=es18 WIDEN=1 setsid nohup node es.js 400 8 6 full >> runs/es18.out 2>&1 < /dev/null &
    echo "$(date -u +%H:%M) started full-brain trainer"; fi
  if [ ! -e runs/PAUSE_GA3 ] && ! pgrep -f "node loop.js 40 ga3" >/dev/null; then
    eng
    LOOP_DIR=loop3 TAGP=ga3 ENGINE=/home/user/engines/bv19-ship.html ENGINE_SHA=13502177 BUILD_VER=19 setsid nohup node loop.js 40 ga3 >> runs/loop3.out 2>&1 < /dev/null &
    echo "$(date -u +%H:%M) started Loop ga3 (BV19)"; fi
  if [ ! -e runs/PAUSE_GA9 ] && ! pgrep -f "node loop.js 40 ga9" >/dev/null; then
    eng
    D2=1 LOOP_DIR=loop9 TAGP=ga9 SEED_OFF=90000000 ENGINE=/home/user/engines/bv19-ship.html ENGINE_SHA=13502177 BUILD_VER=19 setsid nohup node loop.js 40 ga9 >> runs/loop9.out 2>&1 < /dev/null &
    echo "$(date -u +%H:%M) started Loop ga9 (E2: +hidden bias genes, from ga7-14c4)"; fi
  N=$((N+1)); [ $((N % 20)) -eq 0 ] && save
  sleep 60
done
