#!/bin/bash
cd /home/user/mini-royale-alpha/training/claude-line
sleep 120; while pgrep -f "queue-doff.sh|sprt.js runs/sprt/doff-variants.json|sprt.js runs/sprt/slice30" >/dev/null; do sleep 60; done
ENGINE=/home/user/engines/bv18-om.html node sprt.js runs/sprt/doff2-variants.json doff2 15 7700000 > runs/sprt/doff2.log 2>&1
