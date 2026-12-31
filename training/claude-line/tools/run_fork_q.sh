# run_fork_q.sh <dir> (env QF=6 FAIRT=1 SIMFOE=R12: also the phone-sized view) [decisions a match] [ticks] [noise runs]: quiet-moment branches of R12 (KINDS=Q, 30 s, new judge) on n43-m, 1 h 55 slices, resumes
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=Q JIT=1 ENGINE=${ENGINE:-/home/user/engines/n43-m.html} BUILD_VER=47
for s in 0 1 2 3; do timeout 6900 node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val3-nohand.json ${2:-4} ${3:-1800} ${4:-2} R12 & done; wait; cat $D/f.? | wc -l
