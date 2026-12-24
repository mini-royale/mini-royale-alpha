# run_exp.sh <dir>: play a job folder on the newest engine (resumes), paired score
C=/home/user/mini-royale-alpha/training/claude-line; D=$C/runs/teacher/$1; export ENGINE=${2:-/home/user/engines/n9-m.html} BUILD_VER=${3:-41}
for s in 0 1 2 3; do node $C/pool.js $D/jobs.json $D/d.$s $s 4 $D/v.json & done; wait; python3 $C/tools/pair_score.py $D
