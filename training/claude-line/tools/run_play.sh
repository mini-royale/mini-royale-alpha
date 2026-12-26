# run_play.sh <dir> [engine] [ver]: record boards, hands and plays with rec_play.js (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export ENGINE=${2:-/home/user/engines/n19-m.html} BUILD_VER=${3:-47}
for s in 0 1 2 3; do node $C/tools/rec_play.js $D/jobs.json $D/g.$s $s 4 $D/v.json & done; wait; cat $D/g.? | wc -l
