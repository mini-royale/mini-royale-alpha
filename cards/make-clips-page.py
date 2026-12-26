"""Berserker page from the current builds, numbers and clips; stops if a clip is missing or was filmed with something else. python3 make-clips-page.py <clips folder> <out folder>"""
import json, os, shutil, subprocess, sys
src, out = sys.argv[1:3]; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
VS = {"": [("Original clone", "O"), ("Oldest live (v17)", "N"), ("First on website", "W"), ("Live now", "LIVE"), ("Muse's numbers", "A"), ("Muse, can hit back", "D")], "H": [("Live now", "LIVE"), ("No big slap", "H1"), ("Muse: 1.9 times", "A"), ("3 times", "H3")]}
INTRO = {"Giants": "Giant Skeleton, Giant and P.E.K.K.A in the situations where they matter.", "One against one": "Straight fights, then the tower.", "Pulled and lured": "They distract her, she chases.", "Buildings and busy fights": "She is not alone.", "The big slap": "Muse makes every 4th slap (every 6th while raging) push 1.9 times as far, with no extra damage. Here is that number at three strengths."}
BACK = [("giantskel", "Giant Skeleton"), ("pekka", "P.E.K.K.A"), ("knight", "Knight"), ("valkyrie", "Valkyrie"), ("minipekka", "Mini P.E.K.K.A"), ("prince", "Prince")]; BV = VS[""]
def tables():
    """hits landed on her (hits-back.js, head on), pushed tiles (push.js) and the average tower damage of all situations"""
    hb = {k: {l[:10].strip(): l.split("hits ")[1].split(" ")[0] for l in open(f"{src}/../hb{k}.txt") if "head on" in l} for _, k in BV}; sc = {k: json.load(open(f"{src}/../sc{k}.json")) for _, k in BV}; pu = {k: dict((w.split(" ")[0], w.split(" ")[1].split("px")[0]) for w in open(f"{src}/../pu{k}.txt").read().strip().split(", ")) for _, k in BV}
    row = lambda c: "<tr>" + "".join(f"<td>{x}</td>" for x in c) + "</tr>"; til = lambda x: "stands or walks on" if float(x) < 8 else "%.1f" % (float(x) / 30); ids = [i for i in sc["LIVE"] if i[0] != "b"]
    A = "<div class='scroll'><table><thead><tr><th>Hits landed on her</th>" + "".join(f"<th>{n}</th>" for n, _ in BV) + "</tr></thead><tbody>" + "".join(row([n] + [str(round(float(hb[k][c]), 1)).replace(".0", "") for _, k in BV]) for c, n in BACK) + "</tbody></table></div>"
    B = "<div class='scroll'><table><thead><tr><th>Strength</th>" + "".join(f"<th>{n}</th>" for n, _ in BV) + "</tr></thead><tbody>" + row(["Tiles a Knight is pushed in 3 s"] + [til(pu[k]["knight"]) for _, k in BV]) + row(["Tiles a Giant Skeleton is pushed in 3 s"] + [til(pu[k]["giantskel"]) for _, k in BV]) + row(["Average tower damage"] + [round(sum(sc[k][i][2] for i in ids) / len(ids) / 10) * 10 for _, k in BV]) + "</tbody></table></div>"
    return A, B, len(ids)
def zerk():
    global FILES; q = subprocess.run(["node", os.path.dirname(os.path.abspath(__file__)) + "/tests/zerk-film.js", src + "/..", "--list"], capture_output=True, text=True, check=True).stdout; assert "MISSING" not in q, "film first:\n" + q; FILES = dict(l.split("=") for l in q.split())
    J = json.loads(subprocess.run(["node", "-e", "console.log(JSON.stringify(require('./tests/zerk-scenes.js')))"], cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True, check=True).stdout); T = {k: json.load(open(f"{src}/../sc{k}.json")) for k in ("O", "N", "LIVE", "A", "D", "W", "H1", "H3")}; g = {}
    for q in J:
        v = VS[q.get("set", "")]; g.setdefault(q["group"], []).append(dict(id=FILES[q["id"]][:-4], title=q["title"], look=q["look"], opts=[n for n, _ in v], four=len(v), rows=[[n, "20+ s" if T[k][q["id"]][1] >= 99 else "%.0f s" % T[k][q["id"]][0], round(T[k][q["id"]][2] / 10) * 10] for n, k in v]))
    return [dict(id="z" + str(i), name=n, intro=INTRO[n], clips=c) for i, (n, c) in enumerate(g.items())]
D = zerk()
def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
if __name__ == "__main__":
    for s in D:
        for c in s["clips"]:
            i = c["id"]; shutil.copy(f"{src}/../zclips/{i}.mp4" if c.get("four") else f"{src}/{i}.mp4", f"{out}/{i}.mp4")
    h = open(os.path.dirname(os.path.abspath(__file__)) + "/clips-page.html", encoding="utf8").read(); assert h.count("/*DATA*/[]") == 1
    open(out + "/index.html", "w", encoding="utf8").write((lambda t: h.replace("<!--BACK-->", t[0]).replace("<!--STRENGTH-->", t[1]).replace("<!--N-->", str(t[2])))(tables()).replace("/*DATA*/[]", json.dumps(D, ensure_ascii=False, indent=1).replace("</", "<\\/"))); print(sum(len(s["clips"]) for s in D), "clips")
    for s in D: print("\n".join(c["id"] + " " + c.get("res", "") for c in s["clips"]))
