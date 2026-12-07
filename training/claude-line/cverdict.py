# Pre-registered Champion criteria on a cpanel run: (1) h2h vs esb3-g1 >= 0.55 over >=600 paired seeds, (2) lower 95% > 0.52,
# (3) candidate's pool score (vs adA/adB/grad) not worse than esb3-g1's on the same seeds+decks, (4) clean-play audit.
import json, sys, math, collections
rows = [json.loads(l) for l in open(sys.argv[1])]
def sc(r, A): seat = "P" if r["a"] == A else "E"; w = r["winner"]; return 1.0 if w == seat else (0.0 if w in ("P", "E") else 0.5)
def wil(p, n, z=1.96): d = 1 + z*z/n; c = (p + z*z/(2*n))/d; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d; return c-h, c+h
agg = collections.defaultdict(lambda: [0.0, 0]); au = collections.defaultdict(collections.Counter); dwa = collections.Counter(); inv = 0
for r in rows:
    A, B = r["pair"].split("|"); s = sc(r, A); agg[r["pair"]][0] += s; agg[r["pair"]][1] += 1
    for lab, c in (r.get("audit") or {}).items(): au[lab].update(c)
    if r.get("dwa"): dwa["n"] += 1; dwa["hit"] += r["dwa"]["hit"]
    if r.get("inv", {}).get("bad"): inv += 1
for k, (s, n) in agg.items(): lo, hi = wil(s/n, n); print(f"| {k.replace('|',' vs ')} | {n} | {s/n:.3f} | {lo:.3f}–{hi:.3f} |")
s, n = agg["CAND|esb3-g1"]; p = s/n; lo, _ = wil(p, n)
cp = sum(agg[f"CAND|{o}"][0] for o in ("adA-g3","adB-g3","gradFXfull")) / sum(agg[f"CAND|{o}"][1] for o in ("adA-g3","adB-g3","gradFXfull"))
ep = sum(agg[f"esb3-g1|{o}"][0] for o in ("adA-g3","adB-g3","gradFXfull")) / sum(agg[f"esb3-g1|{o}"][1] for o in ("adA-g3","adB-g3","gradFXfull"))
print(f"(1) h2h {p:.3f} over {n//2} paired seeds -> {'PASS' if p >= 0.55 and n >= 1200 else 'FAIL'}")
print(f"(2) lower 95% {lo:.3f} -> {'PASS' if lo > 0.52 else 'FAIL'}")
print(f"(3) pool vs adA/adB/grad: candidate {cp:.3f} vs esb3-g1 {ep:.3f} -> {'PASS' if cp >= ep else 'FAIL'}")
for lab, c in au.items(): print(f"    audit {lab}: spells {c['spells']}, sleeping-King {c['sleepingKing']}, tower-only {c['towerOnly']} ({c['towerOnly']/max(1,c['spells']):.3f})")
print(f"(4) audit: sleeping-King spells by candidate = {au['CAND']['sleepingKing']} -> {'PASS' if au['CAND']['sleepingKing'] == 0 else 'FAIL'}; engine tickets (invariant trips) {inv}/{len(rows)}; died-with-answer {dwa['hit']}/{dwa['n']}")
# Owner 2026-12-07: no tower-spell rule. Died-with-answer losses (King fell while the loser held elixir >= its cheapest card) are the hard fail line — reported per bot.
dd = collections.defaultdict(lambda: [0, 0])
for r in rows:
    d = r.get("dwa")
    if r["pair"] != "CAND|esb3-g1" or not d: continue
    who = r["a"] if d["side"] == "P" else r["b"]; dd[who][0] += d["hit"]; dd[who][1] += 1
print(f"(dwa) h2h King losses with an answer in hand: CAND {dd['CAND'][0]}/{dd['CAND'][1]}, esb3-g1 {dd['esb3-g1'][0]}/{dd['esb3-g1'][1]}")
# Owner 2026-12-07: idle tower loss = a tower fell while its side placed nothing in the 10 s before (penalised in training fitness).
it = collections.Counter(); itn = collections.Counter()
for r in rows:
    if r["pair"] != "CAND|esb3-g1" or not r.get("idle"): continue
    for sd, who in (("P", r["a"]), ("E", r["b"])): it[who] += r["idle"][sd]; itn[who] += 1
print(f"(idle) h2h towers lost with nothing placed in the 10 s before: CAND {it['CAND']} in {itn['CAND']} games, esb3-g1 {it['esb3-g1']} in {itn['esb3-g1']} games" if itn else "(idle) not recorded in this run (pre-2026-12-07 rows)")
