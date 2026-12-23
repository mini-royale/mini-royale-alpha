# run_cup3.sh: finish cup2 (resumes), then the same 16 decks on fresh seeds with the newest card numbers (n1c-m)
C=/home/user/mini-royale-alpha/training/claude-line; T=$C/runs/teacher; export BUILD_VER=41
go(){ for s in 0 1 2 3; do node $C/pool.js $T/$1/jobs.json $T/$1/d.$s $s 4 $T/$1/v.json & done; wait; }
export ENGINE=/home/user/engines/n7-m.html; go cup2; echo "== cup2, old numbers"; python3 $C/tools/deck_cup.py score cup2
[ -f $T/cup3/jobs.json ] || python3 -c "
import sys,json; sys.path.insert(0,'$C/tools'); sys.argv=['x']; import deck_cup as d
d.jobs('cup3',223000000,130,json.load(open('$T/cup2/decks.json')))"
export ENGINE=/home/user/engines/n1c-m.html; go cup3; echo "== cup3, newest numbers, fresh seeds"; python3 $C/tools/deck_cup.py score cup3
