#!/usr/bin/env python3
"""review.py <loopdir> - hourly analysis of the running experiment (PLAN v5).
Prints a short status plus a SUGGESTED decision; the reviewer decides and logs one line to runs/DECISIONS.md.
Rules (owner 12-12: analyse before restarting; accelerate, change, stop or start as the data says):
  NEW_BEST  -> run Challenger SPRT, then exploiter panel
  HUNG      -> no log progress for >75 min while jobs run: inspect, then restart that job
  KILL_EARLY-> >=3 gens, every candidate <= standing - 0.02 (no near-miss): idea is not producing, end it early
  KILL      -> noImprove >= 6 (doctrine plateau)
  ACCEL     -> CPU underused (load < 0.6 x cores): more parallel games are free
  KEEP      -> otherwise (near-misses or too few gens to judge)
"""
import os, re, sys, time, subprocess
d = sys.argv[1] if len(sys.argv) > 1 else "runs/loop9"
log = os.path.join(d, "loop.log")
if not os.path.exists(log):
    print("no log yet:", log); sys.exit(0)
L = open(log).read().splitlines()
G = {}
for l in L:
    m = re.search(r"(ga\d+-\d+): (\d+)\+(\d+) games, (\d+) min \| top \S+ train [\d.]+ \| val cand ([\d.]+).*?vs standing ([\d.]+) \| ([^|]+)\|.*noImprove (\d+)", l)
    if m: G[m.group(1)] = dict(t=l[:16], mins=int(m.group(4)), games=int(m.group(2)) + int(m.group(3)), c=float(m.group(5)), s=float(m.group(6)), v=m.group(7).strip(), ni=int(m.group(8)))
gens = list(G.values())
age = (time.time() - os.path.getmtime(log)) / 60
cores = os.cpu_count() or 1
load = os.getloadavg()[1]
running = subprocess.run(["pgrep", "-f", "node loop.js"], capture_output=True).returncode == 0
print(f"{d}: {len(gens)} gens, last log {age:.0f} min ago, loop running={running}, load5 {load:.1f}/{cores} cores")
for k, g in list(G.items())[-4:]:
    print(f"  {k}: cand {g['c']:.3f} vs standing {g['s']:.3f} (gap {g['c'] - g['s']:+.3f}) | {g['v']} | noImprove {g['ni']} | {g['mins']} min")
if gens:
    gaps = [g["c"] - g["s"] for g in gens]
    print(f"  gaps mean {sum(gaps) / len(gaps):+.3f}, best {max(gaps):+.3f}; games {sum(g['games'] for g in gens)}")
s = "KEEP"
if gens and "NEW STANDING BEST" in gens[-1]["v"]: s = "NEW_BEST"
elif gens and gens[-1]["ni"] >= 6: s = "KILL"
elif running and age > 75: s = "HUNG"
elif len(gens) >= 3 and max(g["c"] - g["s"] for g in gens) <= -0.02: s = "KILL_EARLY"
elif load < 0.6 * cores: s = "ACCEL"
print("SUGGESTED:", s)
