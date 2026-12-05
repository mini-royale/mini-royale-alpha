# mkjobs.py <tag> <seed0> <nSeeds> <A1,A2,..> <B1,B2,..>  -> paired-seed jobs (both seats, mirror decks, deck = k mod 10)
import json, sys
tag, s0, n, As, Bs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(","), sys.argv[5].split(",")
jobs = []
for a in As:
    for b in Bs:
        if a == b: continue
        for k in range(n):
            for (x, y) in ((a, b), (b, a)): jobs.append({"pair": a + "|" + b, "seed": s0 + k, "deck": k % 10, "a": x, "b": y})
json.dump(jobs, open(f"runs/{tag}-jobs.json", "w")); print(tag, len(jobs), "jobs")
