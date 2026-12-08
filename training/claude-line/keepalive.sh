#!/bin/bash
# keepalive.sh — one watchdog for all training (owner 12-08: must keep running; visible as one tracked task).
# Starts and re-starts: overnight.sh (Loop + Champion checks) and es.js (BV18 brain trainer, recording decisions).
cd "$(dirname "$0")"
ENG=/home/user/engines/bv18-rec.html
eng(){ [ "$(sha256sum $ENG 2>/dev/null | cut -c1-8)" = d9a5be04 ] && return 0; mkdir -p /home/user/engines
  git -C /home/user/mr-build show claude/bv18-brain:index.html > $ENG.tmp 2>/dev/null || git show origin/claude/bv18-brain:index.html > $ENG.tmp
  mv $ENG.tmp $ENG; echo "$(date -u +%H:%M) engine restored $(sha256sum $ENG | cut -c1-8)"; }
while :; do
  pgrep -f overnight.sh >/dev/null || { setsid nohup ./overnight.sh >/dev/null 2>&1 < /dev/null & echo "$(date -u +%H:%M) started supervisor"; }
  if ! pgrep -f "node es.js" >/dev/null; then eng; mkdir -p runs/es18/rec
    ENGINE=$ENG REC=runs/es18/rec/dec.bin ES_DIR=es18 WIDEN=1 setsid nohup node es.js 400 >> runs/es18.out 2>&1 < /dev/null &
    echo "$(date -u +%H:%M) started brain trainer"; fi
  sleep 60
done
