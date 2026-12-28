# run_fork_s.sh <dir> [decisions a match] [ticks] [noise runs]: spell branches of R11 (KINDS=S, shuffled timing) on n36-f (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=S JIT=1 ENGINE=${ENGINE:-/home/user/engines/n36-f.html} BUILD_VER=47
for s in 0 1 2 3; do node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val2-nohand.json ${2:-5} ${3:-1200} ${4:-2} R11 & done; wait; cat $D/f.? | wc -l
