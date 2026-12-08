#!/bin/bash
cd /home/user/mini-royale-alpha/training/claude-line
while pgrep -f "sprt.js runs/sprt/nola-variants.json" >/dev/null; do sleep 60; done
ENGINE=/home/user/engines/bv18-lag.html node sprt.js runs/sprt/lag30-variants.json lag30 15 7400000 > runs/sprt/lag30.log 2>&1
