# run_val.sh: wait for val1, train VAL1, check JS parity, step-test it
C=/home/user/mini-royale-alpha/training/claude-line; R=$C/runs/teacher; export BUILD_VER=41
while pgrep -f "tools/rec_state.js $R/val1" > /dev/null; do sleep 5; done
python3 $C/val_train.py $R/val1 $C/runs/val1-net.json $R/nc1/keys.json 10 || exit 1
ENGINE=/home/user/engines/n5-m.html node $C/tools/val_check.js $R/val1 $C/runs/val1-net.json || exit 1
node $C/tools/mk_nc_duel.js val1_d 206000000 $C/runs/prop2-net.json V100:R1hx:200 V50:R1hx:200 V25:R1hx:200 V100m:R1hx:200 > /dev/null
node -e '
const fs=require("fs"),D="'$R'/val1_d/v.json",V=JSON.parse(fs.readFileSync(D)),B=V.R1hx,N=JSON.parse(fs.readFileSync("'$C'/runs/val1-net.json")),vs=N.vs,o={R1hx:B};
const m=(n,vm,x)=>o[n]=Object.assign({},B,{W:Object.assign({},B.W,{VN:N,vm,vs})},x);m("V100",1);m("V50",.5);m("V25",.25);m("V100m",1,{PROP:Object.assign({},B.PROP,{m:100}),SPX:Object.assign({},B.SPX,{m:400})});fs.writeFileSync(D,JSON.stringify(o));'
for s in 0 1 2 3; do ENGINE=/home/user/engines/n5-m.html node $C/pool.js $R/val1_d/jobs.json $R/val1_d/d.$s $s 4 $R/val1_d/v.json & done; wait; python3 $C/tools/pair_score.py $R/val1_d
