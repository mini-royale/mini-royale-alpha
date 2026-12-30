"""The comparison page: ten videos from the test room's engine with their numbers, and the old four-version videos as an archive. Stops if a clip is missing or belongs to another build.
python3 make-clips-page.py <engine build> <work folder> <out folder>   (after comparison.js and film-comparison.js)"""
import html, json, os, shutil, subprocess, sys
eng, S, out = sys.argv[1:4]; here = os.path.dirname(os.path.abspath(__file__)); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
node = lambda *a: subprocess.run(["node", *a], cwd=here, capture_output=True, text=True, check=True).stdout
lst = lambda *a: (lambda q: (_ for _ in ()).throw(SystemExit("film first:\n" + q)) if "MISSING" in q else dict(l.split("=") for l in q.split()))(node(*a))
F = lst("film-comparison.js", eng, S, "--list"); N = json.load(open(here + "/comparison/numbers.json", encoding="utf8")); V = json.loads(node("-e", "console.log(JSON.stringify(require('./berserker-versions.js').versions))")); e = html.escape
pick = [(1, "Push, plain slap"), (2, "Push, WHACK"), (3, "She cannot reach him (s)"), (4, "Widest gap"), (5, "Fight time (s)"), (6, "Her health at the end"), (7, "His hits on her"), (8, "Moved back in the end"), (9, "All pushes together"), (10, "Tower damage by then")]
num = lambda c: str(c).replace(" seen", "*"); one = lambda c: num(c).split(" (")[0] + ("%" if str(c).endswith("%") and "(" in str(c) else "")
D = []
for g in ["On the bridge", "In a match"]:
    c = []
    for z in N["scenes"]:
        if z["group"] != g: continue
        shutil.copy(f"{S}/cclips/{F[z['id']]}", out)
        c.append(dict(id=F[z["id"]][:-4], title=z["title"], look="Wanted: " + z["see"], four=1, cols=3, rows=1, w=360, h=640, rows2=[["", "Live", "Chaser", "Whack"]] + [[t] + [one(r[k]) for r in z["rows"]] for k, t in pick]))
    D.append(dict(id="s%d" % len(D), name=g, intro="The numbers belong to exactly the fight in the video. Push in pixels; * = seen in this fight, the live game has no list.", clips=c))
A = lst("tests/zerk-film.js", S, "--list"); c = []
for z in json.loads(node("-e", "console.log(JSON.stringify(require('./tests/zerk-scenes.js')))")):
    shutil.copy(f"{S}/zclips/{A[z['id']]}", out); c.append(dict(id=A[z["id"]][:-4], title=z["title"], look="", four=1, cols=2, rows=2, w=540, h=746))
D.append(dict(id="archive", name="Archive", note=1, intro="Archive, for reference only. First Live and Perfect are historical copies: her old numbers put into today's game, not original footage. All four can be played and changed in the test room (Numbers, Originals). Muse's idea is the state of December 26: rocking instead of the spin, no wait after a WHACK. Do not judge the current test versions by these videos.", clips=c))
h = open(here + "/clips-page.html", encoding="utf8").read(); assert h.count("/*DATA*/[]") == 1
h = h.replace("<!--VERSIONS-->", "".join(f'<div><h3 style="color:{q}">{e(v["name"])}</h3><p>{e(v["what"])}</p></div>' for v, q in zip(V, ["#ffffff", "#8fd3ff", "#7dffb0"])))
h = h.replace("<!--PUSH-->", "<tr><th>Troop</th><th>Wanted</th><th>Slap</th><th>WHACK</th></tr>" + "".join(f"<tr><td>{e(r[0])}</td><td>{r[1]}</td><td>{r[4]}</td><td>{r[5]}</td></tr>" for r in N["push"]))
open(out + "/index.html", "w", encoding="utf8").write(h.replace("/*DATA*/[]", json.dumps(D, ensure_ascii=False, indent=1).replace("</", "<\\/"))); print(len(F), "new clips,", len(A), "in the archive")
