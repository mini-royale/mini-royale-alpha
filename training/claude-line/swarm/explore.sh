#!/bin/bash
# swarm/explore.sh <worker 5..8> <theme> <round> [hours] — explorers (tools/explore.js); saves log.txt + best.json to claude/swarm-r-<worker> every 15 min.
cd "$(dirname "$0")/.."; K=$1; TH=$2; RD=$3; HR=${4:-1.2}; BR=claude/swarm-r-$K; D=/tmp/swarm-bx$K-$RD; OUT=swarm/out; mkdir -p $D $OUT
gunzip -c swarm/engine-play.html.gz > $D/e.html; gunzip -c swarm/v.json.gz > $D/vars.json; git checkout -q -B $BR
export ENGINE=$D/e.html BUILD_VER=41 VARS=$D/vars.json
timeout 6900 node tools/explore.js $D $TH $((K*10+RD)) $HR & P=$!
save(){ cp $D/log.txt $OUT/x$K-r$RD-$TH.log 2>/dev/null; cp $D/best.json $OUT/x$K-r$RD-$TH.json 2>/dev/null; git add -f $OUT 2>/dev/null; git diff --cached --quiet || git commit -q -m "explorer $K $TH round $RD"; git push -q -f -u origin $BR && echo "$(date -u +%H:%M) pushed"; tail -1 $D/log.txt 2>/dev/null; }
while kill -0 $P 2>/dev/null; do for q in $(seq 90); do kill -0 $P 2>/dev/null || break; sleep 10; done; save; done; save
