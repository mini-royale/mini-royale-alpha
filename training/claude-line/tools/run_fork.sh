# run_fork.sh <dir> [value net] [decisions] [ticks] [noise runs]: real branches with fork_rec.js on engine n19-f (resumes)
C=$(cd "$(dirname "$0")/.." && pwd); D=$C/runs/teacher/$1; export ENGINE=${ENGINE:-/home/user/engines/n19-f.html} BUILD_VER=${BUILD_VER:-47}
for s in 0 1 2 3; do node $C/tools/fork_rec.js $D/jobs.json $D/f.$s $s 4 $D/v.json ${2:-$C/runs/val2-nohand.json} ${3:-2} ${4:-1200} ${5:-2} & done; wait; cat $D/f.? | wc -l
