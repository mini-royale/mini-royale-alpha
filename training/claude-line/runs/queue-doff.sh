#!/bin/bash
cd /home/user/mini-royale-alpha/training/claude-line
while pgrep -f "sprt.js runs/sprt/slice30-variants.json" >/dev/null; do sleep 60; done
ENGINE=/home/user/engines/bv18-om.html node sprt.js runs/sprt/doff-variants.json doff 15 7600000 > runs/sprt/doff.log 2>&1
