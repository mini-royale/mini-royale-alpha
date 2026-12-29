# run_scout.sh <dir> [decisions a match]: scout new kinds of defense (KINDS=N in fork_rec.js), 2 h slices, resumes
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export KINDS=N JIT=1 FAIRT=1 SIMFOE=CHLb,ga9hx,R1h,MUSEqx ENGINE=/home/user/engines/n37-t.html BUILD_VER=47
for s in 0 1 2 3; do timeout ${T:-6900} node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json $C/runs/val2-nohand.json ${2:-2} 1200 2 R11 & done; wait; python3 $C/tools/${READ:-scout_read.py} $1
