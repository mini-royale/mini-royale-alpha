# fork_pull.sh [branch prefix] [folder]: fetch what the 8 recorders saved, one file per worker and core. Round 1 = claude/fork-r sw2 (default), round 2 = claude/fork2-r sw3
P=${1:-claude/fork-r}; O=${2:-sw2}
cd "$(dirname "$0")/.."; mkdir -p runs/teacher/$O
for w in 1 2 3 4 5 6 7 8; do git fetch -q --depth 1 origin $P-$w || continue; for s in 0 1 2 3; do git show FETCH_HEAD:data/f.$s.gz | gunzip > runs/teacher/$O/f.$w$s; done; done
cat runs/teacher/$O/f.* | wc -l
