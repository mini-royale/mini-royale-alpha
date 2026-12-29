# run_lite.sh <dir> <ticks> <options> <runs>: LIGHT teacher (LITE=3, imagines R11 on both sides, fair hand) on the rt5 jobs (resumes)
cd "$(dirname "$0")/.."; D=runs/teacher/$1; mkdir -p $D; [ -f $D/jobs.json ] || cp runs/teacher/rt5x/{jobs,v}.json $D/; export LITE=3 FAIRT=1 SIMFOE=R11 R1=$4 TM=${TM:-.01}
timeout ${T:-3300} bash tools/run_rt.sh $1 $2 $3; pkill -f "teacher/$1/jobs.json"; cat $D/f.? | wc -l
