#!/bin/bash
# swarm/run.sh <worker 1..6> <round 1..3> [minutes] — records defense decisions (every option scored as the average of 4 tries) on the new-card build; pushes finished chunks to claude/swarm-r-<worker>. Resumable: same arguments continue the same round.
cd "$(dirname "$0")/.."; K=$1; RD=$2; MIN=${3:-108}; BR=claude/swarm-r-$K; D=/tmp/swarm-b-$K-$RD; OUT=swarm/out; mkdir -p $D $OUT
[ -s $D/e.html ] || gunzip -c swarm/engine.html.gz > $D/e.html; gunzip -c swarm/v.json.gz > $D/v.json
git checkout -q -B $BR
node -e '
const fs=require("fs"),X=JSON.parse(fs.readFileSync("runs/decklib2.json")),[K,RD,D]=process.argv.slice(1),J=[],H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
const P=[["T_R1hx","T_R1hx"],["T_R1hx","CHLb"],["T_R1hx","T_ga9hx"],["T_R1hx","T_MUSEqx"],["T_R1hx","T_F6hx"],["T_R1hx","T_ga7hx"]];
for(let i=0;i<6000;i++){const s=300000000+(+K)*1000000+(+RD)*100000+i,p=P[i%6],w=((i/6)|0)&1;J.push({pair:p.join(">"),seed:s,a:p[w],b:p[1-w],deckP:X[H(s)%X.length],deckE:X[H(s+7e6)%X.length]})}fs.writeFileSync(D+"/jobs.json",JSON.stringify(J));' $K $RD $D
export ENGINE=$D/e.html BUILD_VER=41
for s in 0 1 2 3; do timeout $((MIN*60)) node tools/rec_def.js $D/jobs.json $D/g.$s $s 4 $D/v.json & done
save(){ for s in 0 1 2 3; do gzip -9 -c $D/g.$s > $OUT/w$K-r$RD.g$s.gz 2>/dev/null; done; git add -f $OUT; A=; [ -e $D/first ] && A=--amend; git commit -q $A -m "swarm worker $K round $RD: $(cat $D/g.? | wc -l) games" && touch $D/first; git push -q -f -u origin $BR && echo pushed; echo "$(date -u +%H:%M) $(cat $D/g.? 2>/dev/null | wc -l) games saved"; }
for t in $(seq $((MIN/15+1))); do for q in $(seq 90); do pgrep -f "$D/jobs.json" >/dev/null || break; sleep 10; done; save; pgrep -f "$D/jobs.json" >/dev/null || break; done; wait; save
