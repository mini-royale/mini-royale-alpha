# run_ply.sh <dir>: one 1 h 55 slice of a job folder on n38-m (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export ENGINE=/home/user/engines/${2:-n38-m}.html BUILD_VER=47
for s in 0 1 2 3; do timeout 6900 node $C/pool.js $D/jobs.json $D/d.$s $s 4 $D/v.json & done; wait; cat $D/d.? | wc -l
