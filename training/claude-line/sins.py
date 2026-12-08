# sins.py — loss-review statistics per bot (owner doctrine v3): python3 sins.py <rows.jsonl>...
# per game per bot: leak (elixir wasted at full), kw (woke the foe's sleeping King), pd (panic-dump episodes), dwa (died with answer, share of King-kill losses)
import json,sys,collections
A=collections.defaultdict(lambda:collections.Counter())
for f in sys.argv[1:]:
  for l in open(f):
    r=json.loads(l)
    for seat,b in (("P",r["a"]),("E",r["b"])):
      c=A[b]; c["g"]+=1; c["w"]+=r["winner"]==seat
      if r.get("leak"): c["leak"]+=r["leak"][seat]
      if r.get("sins"): c["kw"]+=r["sins"]["kw"][seat]; c["pd"]+=r["sins"]["pd"][seat]; c["gs"]+=1
      if r.get("dwa") and r["dwa"]["side"]==seat: c["kl"]+=1; c["dwa"]+=r["dwa"]["hit"]
print("bot | games | win | leak/g | kingWake/g | panicDump/g | dwa/KingLoss")
for b,c in sorted(A.items(),key=lambda x:-x[1]["g"]):
  gs=max(1,c["gs"]); print(f'{b} | {c["g"]} | {c["w"]/c["g"]:.3f} | {c["leak"]/c["g"]:.2f} | {c["kw"]/gs:.2f} | {c["pd"]/gs:.2f} | {c["dwa"]}/{c["kl"]}')
