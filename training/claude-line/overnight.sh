#!/bin/bash
# overnight.sh — supervisor for THE LOOP (owner's overnight rules, 2026-12-07).
# Idempotent: re-run after a container restart; it discards the half-finished generation and relaunches.
# Stops on: PLATEAU, a Champion check passing all 4 criteria, or a hard failure. Then writes the summary and exits.
cd "$(dirname "$0")"
ENGINE_SHA=fecb6e8a; START_GEN=19; SEED0=1200000
ST=runs/overnight-state.txt LOG=runs/overnight.log Q=runs/cpqueue.txt SUM=runs/overnight-summary.md
AUTH=(-m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT")
ts(){ date -u +%H:%M; }
say(){ echo "$(ts) $*" >> $LOG; }
gen(){ python3 -c "import json;print(json.load(open('runs/loop/state.json'))['gen'])"; }
best(){ python3 -c "import json;print(json.load(open('standing-best.json'))['name'])"; }
noimp(){ python3 -c "import json;print(json.load(open('runs/loop/state.json')).get('noImprove','?'))"; }
gc(){ for i in 1 2 3 4 5 6; do [ -e ../../.git/index.lock ] && { sleep 5; continue; }; git add -A "$@" >/dev/null 2>&1; git commit -q -m "$MSG" "${AUTH[@]}" >/dev/null 2>&1; return 0; done; say "commit skipped (index lock): $MSG"; }
loop_pids(){ ps -eo pid,args | awk '/^ *[0-9]+ node .*(loop\.js|pool\.js .*runs\/loop\/)/{print $1}'; }
recover(){ # discard half-finished generation, back to last commit
  p=$(loop_pids); [ -n "$p" ] && kill $p 2>/dev/null; sleep 3; p=$(loop_pids); [ -n "$p" ] && kill -9 $p 2>/dev/null
  git checkout -q -- LOOP.md standing-best.json runs/loop 2>/dev/null; g=$(gen); rm -f runs/loop/ga2-$g.* runs/loop/ga2-$g-*; echo $g; }
launch(){ nohup node loop.js 40 >> runs/loop.out 2>&1 & }
[ -f $ST ] && . $ST
: ${LASTG:=13} ${RESTARTS:=0} ${STOP:=} ${NEXTCP:=5}
save(){ cat > $ST <<EOF
LASTG=$LASTG
RESTARTS=$RESTARTS
STOP="$STOP"
NEXTCP=$NEXTCP
# gen=$(gen) best=$(best) noImprove=$(noimp) push=refused-earlier-this-session(not-retried) updated=$(ts)
EOF
}
[ -f $Q ] || echo "cp4 claude-line-ga2-13c4" > $Q
sha=$(sha256sum ../../index.html | cut -c1-8); [ "$sha" = "$ENGINE_SHA" ] || { STOP="hard failure: engine sha $sha != $ENGINE_SHA"; save; say "$STOP"; }
if [ -z "$STOP" ] && [ -z "$(pgrep -f 'node loop.js')" ]; then g=$(recover); say "startup recovery: discarded half-finished ga2-$g, relaunch on same seeds"; launch; fi
PENDING=""
while :; do
  # 1) new generation lines
  while read -r line; do
    n=$(echo "$line" | sed -nE "s/.*ga2-([0-9]+):.*/\1/p"); [ -z "$n" ] || [ "$n" -le "$LASTG" ] && continue
    v=$(echo "$line" | grep -oE "val cand [0-9.]+ \(esb [0-9.]+\) vs standing [0-9.]+ \| [^|]+" | sed 's/ *$//')
    say "ga2-$n: $v | noImprove $(echo "$line" | grep -oE 'noImprove [0-9]+' | cut -d' ' -f2)"
    echo "$line" | grep -q "NEW STANDING BEST" && PENDING="claude-line-$(echo "$line" | grep -oE 'top ga2-[0-9]+c[0-9]+' | cut -d' ' -f2)"
    LASTG=$n
  done < <(grep -E "ga2-[0-9]+:" runs/loop/loop.log)
  # 2) snapshot a Champion check for a new best (once standing-best.json shows it)
  if [ -n "$PENDING" ] && [ -z "$STOP" ] && [ "$(best)" = "$PENDING" ]; then
    t=cp$NEXTCP; node cpanel.js $t $SEED0 >/dev/null 2>&1 && { echo "$t $PENDING" >> $Q; say "queued Champion check $t for $PENDING"; NEXTCP=$((NEXTCP+1)); PENDING=""; }
  fi
  # 3) make sure every completed generation is committed
  g=$(gen); pg=$((g-1)); if [ $pg -ge $START_GEN ] && ! git log --oneline -40 | grep -q "Loop ga2-$pg:"; then
    sleep 20; git log --oneline -40 | grep -q "Loop ga2-$pg:" || { MSG="Loop ga2-$pg: checkpoint (supervisor)"; gc LOOP.md standing-best.json runs/loop; }; fi
  # 4) Champion checks: finished -> verdict; idle -> start next (one at a time)
  running=""
  while read -r t name; do
    [ -f runs/$t-verdict.txt ] && continue
    if [ -f runs/$t.jsonl ] && ! pgrep -f "run.sh $t\$" >/dev/null; then
      python3 cverdict.py runs/$t.jsonl > runs/$t-verdict.txt 2>&1; np=$(grep -c "\-> PASS" runs/$t-verdict.txt)
      h=$(grep -oE "^\(1\) h2h [0-9.]+" runs/$t-verdict.txt | cut -d' ' -f3); lb=$(grep -oE "lower 95% [0-9.]+" runs/$t-verdict.txt | cut -d' ' -f3)
      pl=$(grep -oE "candidate [0-9.]+ vs esb3-g1 [0-9.]+" runs/$t-verdict.txt)
      to=$(grep -oE "audit CAND: spells [0-9]+, sleeping-King [0-9]+, tower-only [0-9]+ \([0-9.]+\)" runs/$t-verdict.txt | grep -oE "tower-only.*")
      re=$(grep -oE "audit esb3-g1: .*tower-only [0-9]+ \(([0-9.]+)\)" runs/$t-verdict.txt | grep -oE "\([0-9.]+\)" | tr -d '()'); rc=$(echo "$to" | grep -oE "\([0-9.]+\)" | tr -d '()')
      fl=$(python3 -c "print('FLAG tower-spells above esb3-g1' if $rc>1.5*$re else 'tower-spells ok')" 2>/dev/null)
      say "$t $name: h2h $h (LB $lb), pool $pl, criteria passed $np/4, $to vs esb3-g1 $re, $fl"
      MSG="$t: Champion check $name — $np/4 criteria"; gc runs/$t.jsonl runs/$t-verdict.txt
      [ "$np" = 4 ] && say "CRITERIA PASS logged: $name ($t) — run continues (owner standing order)"
    elif pgrep -f "run.sh $t\$" >/dev/null; then running=$t
    elif [ -z "$running" ] && [ -z "$STOP" ]; then (AUDIT=1 nohup nice -n 10 bash run.sh $t > runs/$t.out 2> runs/$t-err.txt &); running=$t; say "started Champion check $t"
    fi
  done < $Q
  # 5) Loop stop / failure
  if [ -z "$STOP" ]; then
    if grep -q "PLATEAU" runs/loop/loop.log && [ -z "$(pgrep -f 'node loop.js')" ]; then STOP="plateau (6 generations without a new best)"; say "STOP: $STOP"
    elif tail -3 runs/loop/loop.log | grep -q "FAILED"; then STOP="hard failure: $(grep FAILED runs/loop/loop.log | tail -1 | cut -c1-160)"; say "STOP: $STOP"
    elif [ -z "$(pgrep -f 'node loop.js')" ]; then
      if tail -2 runs/loop/loop.log | grep -q "STOP after"; then STOP="Loop reached its generation cap"; say "STOP: $STOP"
      elif [ "$RESTARTS" -lt 1 ]; then RESTARTS=$((RESTARTS+1)); g=$(recover); say "Loop died; recovered once: discarded half-finished ga2-$g, relaunched"; launch
      else STOP="hard failure: Loop died twice"; say "STOP: $STOP"; fi
    fi
  fi
  save
  # 6) on stop: let an in-flight check finish, then summarise and exit (no new work)
  if [ -n "$STOP" ] && [ -z "$running" ]; then
    { echo "# Overnight Loop summary — $(date -u +%F' '%H:%M) UTC"
      echo "- Engine: BUILD_VER 16, sha $ENGINE_SHA. Stop: $STOP"
      echo "- Generations run this session: ga2-$START_GEN … ga2-$LASTG ($((LASTG-START_GEN+1)))"
      echo "- Standing best: $(best); noImprove $(noimp)"
      echo "- Champion checks:"; while read -r t name; do [ -f runs/$t-verdict.txt ] && echo "  - $t $name: $(grep "$t .*criteria passed" $LOG | tail -1 | cut -d" " -f3-)" || echo "  - $t $name: not run (stopped)"; done < $Q
      echo "- Push: refused earlier this session; not retried (delivery pending)."; } > $SUM
    MSG="Overnight Loop: stopped — $STOP"; gc $SUM $LOG $ST $Q LOOP.md standing-best.json runs/loop; say "summary written; supervisor exit"; exit 0
  fi
  sleep 30
done
