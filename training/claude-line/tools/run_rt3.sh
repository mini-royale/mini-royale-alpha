# run_rt3.sh: robust fair teacher games (rt3), one 2 h slice (resumes)
cd "$(dirname "$0")/.."; export FAIRT=1 SIMFOE=CHLb,ga9hx,R1h,MUSEqx R1=4 TM=.02; timeout 6900 bash tools/run_rt.sh rt3; pkill -f 'teacher/rt3/jobs.json'; python3 tools/rt_read.py rt3
