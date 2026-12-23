# run_old.sh: after run_big: Fireball / Lightning / Hog options (SPX.old) vs R2, decks that hold them, same deck both sides, 400 games each
C=/home/user/mini-royale-alpha/training/claude-line; D=$C/runs/teacher/old1; while pgrep -f tools/run_big.sh > /dev/null; do sleep 5; done
export ENGINE=/home/user/engines/n8-m.html BUILD_VER=41; for s in 0 1 2 3; do node $C/pool.js $D/jobs.json $D/d.$s $s 4 $D/v.json & done; wait; python3 $C/tools/pair_score.py $D
