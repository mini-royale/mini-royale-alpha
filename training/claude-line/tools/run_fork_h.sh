# run_fork_h.sh <dir> [decisions a match] [ticks] [noise runs]: saving-up branches of R11 (KINDS=H, shuffled timing, 30 s) on n37-f (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=H JIT=1 ENGINE=${ENGINE:-/home/user/engines/n37-f.html} BUILD_VER=47
for s in 0 1 2 3; do node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val2-nohand.json ${2:-3} ${3:-1800} ${4:-2} R11 & done; wait; cat $D/f.? | wc -l
