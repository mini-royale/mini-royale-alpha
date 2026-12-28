# run_rt.sh <dir> [ticks a branch] [options]: TEACHER games (KINDS=T): every defense pick of R11 judged by full play-outs and played (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=T JIT=1 TO=${3:-4} ENGINE=${ENGINE:-/home/user/engines/n37-t.html} BUILD_VER=47
for s in 0 1 2 3; do node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val2-nohand.json 1 ${2:-1200} 2 R11 & done; wait; cat $D/f.? | wc -l
