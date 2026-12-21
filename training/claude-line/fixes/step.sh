#!/bin/bash
# Step test: 2000 fresh games (50 blocks x 40, no early stop), scored on seed pairs. Commits + pushes itself.
# usage: ENGINE=<html> fixes/step.sh <variants.json: A = new, B = parent> <tag> <seed0 (range of 1000)>
cd "$(dirname "$0")/.." || exit 1
export EMUL=1 BUILD_VER=39 FIXED=1; O=runs/bv39/$2.out
[ -n "$ENGINE" ] || { echo "ENGINE missing"; exit 1; }
rm -f runs/sprt/$2-[0-9]*.jsonl
node sprt.js "$1" "$2" 50 "$3" > $O 2>&1; python3 tools/audit_pairs.py "$2" >> $O 2>&1; python3 sins.py runs/sprt/$2-[0-9]*.jsonl >> $O 2>&1
git add -f $O "$1"; git commit -qm "Step test $(grep "^$2:" $O | cut -c1-70)

Co-Authored-By: Claude Code <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HkqEc3D3PMtvc9uBTXvJBT" && git push -q origin claude/a3-claude-line
echo "STEP DONE" >> $O
