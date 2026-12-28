# run_fork_w.sh <dir> [decisions a match] [ticks] [noise runs]: waiting branches at any play of R11 (KINDS=W, shuffled timing, 25 s) on n37-f (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=W JIT=1 ENGINE=${ENGINE:-/home/user/engines/n37-f.html} BUILD_VER=47
for s in 0 1 2 3; do node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val2-nohand.json ${2:-4} ${3:-1500} ${4:-2} R11 & done; wait; cat $D/f.? | wc -l
