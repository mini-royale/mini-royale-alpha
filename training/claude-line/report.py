# Summarize a duel jsonl: per pairing W-L-D from the first-named bot's view, score (draw=0.5), Wilson 95% CI; per-bot pooled score; seat + end-reason mix.
import json, sys, math, collections
rows=[json.loads(l) for l in open(sys.argv[1])]
def wilson(p,n,z=1.96):
    if n==0: return (0,0)
    d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return (c-h,c+h)
pair=collections.defaultdict(lambda:[0,0,0]); bot=collections.defaultdict(lambda:[0.0,0]); seatP=[0,0]; reasons=collections.Counter()
for r in rows:
    A,B=r["pair"].split("|"); aSeat="P" if r["a"]==A else "E"
    w=r["winner"]; res = 0.5 if w not in ("P","E") else (1.0 if w==aSeat else 0.0)
    pair[r["pair"]][0 if res==1 else 1 if res==0 else 2]+=1
    bot[A][0]+=res; bot[A][1]+=1; bot[B][0]+=1-res; bot[B][1]+=1
    if w in ("P","E"): seatP[0]+= w=="P"; seatP[1]+=1
    reasons[r["reason"].split(" (")[0]]+=1
print("| Pairing (A vs B) | Games | A W–L–D | A score | 95% CI |"); print("|---|---|---|---|---|")
for k,(w,l,d) in pair.items():
    n=w+l+d; p=(w+0.5*d)/n; lo,hi=wilson(p,n); print(f"| {k.replace('|',' vs ')} | {n} | {w}–{l}–{d} | {p:.3f} | {lo:.2f}–{hi:.2f} |")
print("\n| Bot | Games | Pooled score |"); print("|---|---|---|")
for k,(s,n) in sorted(bot.items(), key=lambda x:-x[1][0]/x[1][1]): print(f"| {k} | {n} | {s/n:.3f} |")
print(f"\nGames {len(rows)} · P-seat win share (decisive) {seatP[0]}/{seatP[1]} · draws {sum(v[2] for v in pair.values())} · end reasons: " + ", ".join(f"{k} {v}" for k,v in reasons.most_common()))
print("avg ticks", round(sum(r['ticks'] for r in rows)/len(rows)), "| berserker games", sum(1 for r in rows if r.get('zerk')))
