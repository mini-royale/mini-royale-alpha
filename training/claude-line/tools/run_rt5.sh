# run_rt5.sh <x|t>: real rival = CHLb/ga9hx/R1h/MUSEqx, fair hand; x = imagines R11 | t = imagines the true rival (one 2 h slice, resumes)
cd "$(dirname "$0")/.."; export R1=2 TM=.01 FAIRT=1; [ $1 = x ] && export SIMFOE=R11; timeout ${T:-6900} bash tools/run_rt.sh rt5$1; pkill -f "teacher/rt5$1/jobs.json"; wc -l runs/teacher/rt5$1/f.? | tail -1
