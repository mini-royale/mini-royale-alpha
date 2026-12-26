# fork_pull.sh: fetch what the 8 recorders saved into runs/teacher/sw2 (one file per worker and core)
cd "$(dirname "$0")/.."; mkdir -p runs/teacher/sw2
for w in 1 2 3 4 5 6 7 8; do git fetch -q --depth 1 origin claude/fork-r-$w || continue; for s in 0 1 2 3; do git show FETCH_HEAD:data/f.$s.gz | gunzip > runs/teacher/sw2/f.$w$s; done; done
cat runs/teacher/sw2/f.* | wc -l
