# sins.py — loss-review statistics per bot (owner doctrine v3): python3 sins.py <rows.jsonl>...
# per game per bot: negTrade% (exchanges answered for >= push cost + 2), passive% (rich-vs-broke openings not punished within 5 s), leak (elixir wasted at full), kw (woke the foe's sleeping King), pd (panic-dump episodes), dwa (died with answer, share of King-kill losses)
import json,sys,collections
A=collections.defaultdict(lambda:collections.Counter())
for f in sys.argv[1:]:
  for l in open(f):
    r=json.loads(l)
    for seat,b in (("P",r["a"]),("E",r["b"])):
      c=A[b]; c["g"]+=1; c["w"]+=r["winner"]==seat
      if r.get("leak"): c["leak"]+=r["leak"][seat]
      if r.get("sins"): c["kw"]+=r["sins"]["kw"][seat]; c["pd"]+=r["sins"]["pd"][seat]; c["gs"]+=1
      if r.get("sins") and "nt" in r["sins"]:
        for k in ("nt","ex","ps","po","pa","sa","tp","ta"): c[k]+=(r["sins"].get(k) or {}).get(seat,0)
      if r.get("dwa") and r["dwa"]["side"]==seat: c["kl"]+=1; c["dwa"]+=r["dwa"]["hit"]
print("bot | games | win | negTrade% | poorSpell% | poorTroop% | passive% | leak/g | kingWake/g | panicDump/g | dwa/KingLoss")
for b,c in sorted(A.items(),key=lambda x:-x[1]["g"]):
  gs=max(1,c["gs"]); pc=lambda a,b:f'{100*a/b:.0f}% ({b})' if b else '-'
  print(f'{b} | {c["g"]} | {c["w"]/c["g"]:.3f} | {pc(c["nt"],c["ex"])} | {pc(c["pa"],c["sa"])} | {pc(c["tp"],c["ta"])} | {pc(c["ps"],c["po"])} | {c["leak"]/c["g"]:.2f} | {c["kw"]/gs:.2f} | {c["pd"]/gs:.2f} | {c["dwa"]}/{c["kl"]}')
