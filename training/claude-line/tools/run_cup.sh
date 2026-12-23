# run_cup.sh: two-stage deck cup for the live brain on the current card build (owner: Champion = pool of its strongest decks, Challenger = its best deck)
C=/home/user/mini-royale-alpha/training/claude-line; T=$C/runs/teacher; export ENGINE=/home/user/engines/n7-m.html BUILD_VER=41
go(){ for s in 0 1 2 3; do node $C/pool.js $T/$1/jobs.json $T/$1/d.$s $s 4 $T/$1/v.json & done; wait; }
go cup1; python3 $C/tools/deck_cup.py score cup1; python3 $C/tools/deck_cup.py make2 cup2 218000000 160 12 cup1; go cup2; echo "== stage 2"; python3 $C/tools/deck_cup.py score cup2
