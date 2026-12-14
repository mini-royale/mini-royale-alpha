# RESTORE — rebuild the bot-training state on a fresh machine

Everything needed is in git. The game is deterministic, so recordings are NOT backed up: the same engine + jobs file + seeds replay the same games bit for bit.
Restore points: commits listed in CHECKPOINTS.md (daily + every milestone) on branch `claude/a3-claude-line`.

## 1. Code and engines (~2 min)
    git clone <repo mini-royale-alpha> /home/user/mini-royale-alpha
    cd /home/user/mini-royale-alpha && git checkout claude/a3-claude-line      # or a commit from CHECKPOINTS.md
    cd training/claude-line
    ./engines/mk19.sh                                   # /home/user/engines/bv19-ship.html, sha 13502177 = the CURRENT sim (live BV20 only remaps tiers)
    python3 policy/mkpol.py /home/user/engines/bv19-ship.html /home/user/engines/bv19-pol.html   # policy dev engine (not shipped)

## 2. Tools
    pip install torch numpy        # from PyPI (download.pytorch.org is blocked by the proxy); CPU is enough
    node --version                 # Node 18+

## 3. Recordings (only if retraining; ~1 h per 5000 games on 4 cores)
    ./runs/polrec/run.sh     # 5000 games, old sampling  -> runs/polrec/pol.*   (net1, net2)
    ./runs/polrec/run2.sh    # 15000 games, old sampling -> runs/polrec/pol2.*  (net2)
    ./runs/polrec/run3.sh    # 5000 games, 30-tick ask grid -> runs/polrec/pol3.* (net3+)
  Resumable: a stopped run continues where it left off. Jobs longer than 2 h: run detached (setsid nohup) plus a keep-awake watcher.

## 4. Networks
  Trained checkpoints are committed: runs/polrec/net*.pt. Exported (engine-ready) weights: runs/sprt/pol*-variants.json (key A = policy bot).
  Retrain:  ./runs/polrec/train3.sh      (featurize + train; ~30-60 min)
  Export:   python3 policy/export.py runs/polrec/net3.pt runs/polrec/variants.json runs/sprt/pol3-variants.json
  Test:     ENGINE=/home/user/engines/bv19-pol.html BUILD_VER=19 node sprt.js runs/sprt/pol3-variants.json pol3 15 <seed>

## 5. Where the story is
  runs/DECISIONS.md (one line per decision, newest last); /home/user/mr-notes/HANDOFF.md on main (short current state).
