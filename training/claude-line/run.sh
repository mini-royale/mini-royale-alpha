#!/bin/bash
# run.sh <tag> : runs runs/<tag>-jobs.json (+ runs/<tag>-variants.json if present) on 4 shards -> runs/<tag>.jsonl
tag=$1; v=""; [ -f runs/$tag-variants.json ] && v=runs/$tag-variants.json
rm -f runs/$tag.jsonl runs/$tag.jsonl.part; t=$(date +%s)
for s in 0 1 2 3; do node pool.js runs/$tag-jobs.json runs/$tag.jsonl.part $s 4 $v 2>>runs/$tag-err.txt & done; wait; mv runs/$tag.jsonl.part runs/$tag.jsonl
echo "$tag: $(wc -l < runs/$tag.jsonl) games in $(( $(date +%s)-t ))s, stderr lines: $(wc -l < runs/$tag-err.txt)"; [ -s runs/$tag-err.txt ] || rm -f runs/$tag-err.txt
