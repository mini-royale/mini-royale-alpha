#!/bin/bash
# run.sh <tag> : runs runs/<tag>-jobs.json (+ runs/<tag>-variants.json if present) on 4 shards -> runs/<tag>.jsonl
tag=$1; v=""; [ -f runs/$tag-variants.json ] && v=runs/$tag-variants.json
rm -f runs/$tag.jsonl; t=$(date +%s)
# resume: keep finished games from a run cut by a container restart (drop a torn last line); same jobs + seeds => same games
[ -f runs/$tag.jsonl.part ] && python3 -c "import json,sys;f=sys.argv[1];L=[l for l in open(f) if l.strip()];ok=[]
for l in L:
  try: json.loads(l); ok.append(l if l.endswith(chr(10)) else l+chr(10))
  except Exception: pass
open(f,'w').writelines(ok)" runs/$tag.jsonl.part
for s in 0 1 2 3; do node pool.js runs/$tag-jobs.json runs/$tag.jsonl.part $s 4 $v 2>>runs/$tag-err.txt & done; wait; mv runs/$tag.jsonl.part runs/$tag.jsonl
echo "$tag: $(wc -l < runs/$tag.jsonl) games in $(( $(date +%s)-t ))s, stderr lines: $(wc -l < runs/$tag-err.txt)"; [ -s runs/$tag-err.txt ] || rm -f runs/$tag-err.txt
