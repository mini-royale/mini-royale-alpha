# run_big.sh: after the confirm: owner's Three Musketeers / Rocket ideas, same decks, 240 games per card and bot
while pgrep -f "teacher/cf_[mx]/jobs.json" > /dev/null; do sleep 5; done; sleep 8; while pgrep -f "teacher/cf_[mx]/jobs.json" > /dev/null; do sleep 5; done
export ENGINE=/home/user/engines/n6-m.html BUILD_VER=41 ONLYNEW=1
for s in 0 1 2 3; do (for b in R1hx BG0 BG5; do node /home/user/mini-royale-alpha/training/claude-line/tools/card_lab.js /home/user/mini-royale-alpha/training/claude-line/runs/teacher/cards/v.json $b /home/user/mini-royale-alpha/training/claude-line/runs/teacher/cards/b_$b.$s $s 4 120 threemusk,rocket R1hx; done) & done; wait
for b in BG0 BG5; do echo "== $b vs R1hx"; python3 /home/user/mini-royale-alpha/training/claude-line/tools/arm_score.py /home/user/mini-royale-alpha/training/claude-line/runs/teacher/cards/b_$b /home/user/mini-royale-alpha/training/claude-line/runs/teacher/cards/b_R1hx; done
