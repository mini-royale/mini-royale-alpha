"""Berserker page: every situation in tests/zerk-scenes.js by troop, clips by tests/zerk-film.js. Stops if a clip is missing or was filmed with another build. python3 make-clips-page.py <work folder> <out folder>"""
import json, os, shutil, subprocess, sys
S, out = sys.argv[1:3]; here = os.path.dirname(os.path.abspath(__file__)); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
node = lambda *a: subprocess.run(["node", *a], cwd=here, capture_output=True, text=True, check=True).stdout
q = node("tests/zerk-film.js", S, "--list"); assert "MISSING" not in q, "film first:\n" + q
F = dict(l.split("=") for l in q.split()); g = {}
for z in json.loads(node("-e", "console.log(JSON.stringify(require('./tests/zerk-scenes.js')))")): g.setdefault(z["group"], []).append(dict(id=F[z["id"]][:-4], title=z["title"], look=z["look"], four=4)); shutil.copy(f"{S}/zclips/{F[z['id']]}", out)
D = [dict(id="t%d" % i, name=n, intro="", clips=c) for i, (n, c) in enumerate(g.items())]
h = open(here + "/clips-page.html", encoding="utf8").read(); assert h.count("/*DATA*/[]") == 1
open(out + "/index.html", "w", encoding="utf8").write(h.replace("/*DATA*/[]", json.dumps(D, ensure_ascii=False, indent=1).replace("</", "<\\/"))); print(len(F), "clips")
