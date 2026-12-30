# phone_set.sh <out.txt> <page prefix> <name...>: phone_warm on 8 seeds (or SEEDS="..") (4x slower CPU, cold, 40 s) for each page, taken in turns; name:1500 = first a hidden 1,500-tick match on another seed. Run on an idle machine.
C=$(cd "$(dirname "$0")/.." && pwd); O=$1; P=$2; shift 2; export NODE_PATH=$(npm root -g); : > $O
for s in ${SEEDS:-11 12 13 14 15 16 17 18}; do for f in "$@"; do echo "$f $s 4 $(node $C/tools/phone_warm.js $P${f%%:*}.html 4 2400 $([[ $f == *:* ]] && echo ${f##*:} || echo 0) $s)" >> $O; done; done
python3 - $O <<'E2'
import json,collections as c,sys
Q=c.defaultdict(list)
for l in open(sys.argv[1]):
  f,s,r,j=l.split(' ',3);Q[f].append(json.loads(j.strip().split('\n')[-1]))
for k,v in Q.items():print(k,len(v),'worst',max(x['max'][0] for x in v),'median worst',sorted(x['max'][0] for x in v)[len(v)//2],'>17',sum(x['n17'] for x in v),'>33',sum(x['n33'] for x in v),'avg',round(sum(x['avg'] for x in v)/len(v),2))
E2
