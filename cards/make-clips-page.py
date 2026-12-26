"""Fill clips-page.html. python3 make-clips-page.py <clips folder> <out folder>"""
import json, os, shutil, subprocess, sys
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); R = json.load(open(src + "/res.json"))
LN = ["Live now", "New", "Neither"]
VS = {"": [("Original clone", "O"), ("First in game", "N"), ("Live now", "LIVE"), ("Muse's numbers", "A")], "H": [("Live now", "LIVE"), ("No big slap", "H1"), ("Muse: 1.9 times", "A"), ("3 times", "H3")], "F": [("Live now", "LIVE"), ("Muse's numbers", "A"), ("Muse, can hit back", "D"), ("First in game", "N")]}
INTRO = {"Pulled to the middle": "She heads up the lane and a troop in the middle drags her sideways.", "Distracted again and again": "One bait after another, so she keeps turning and chasing.", "Lured to the top": "Baits placed high, so both towers and the King can shoot her.", "Hitting objects": "Buildings can't be pushed, so here you see her stand and slap.", "In a big push": "She isn't alone.", "On your own side": "She defends first.", "Berserker against Berserker": "Both sides use the same version. Health below is yours.",
 "The big slap": "Muse makes every 4th slap (every 6th while raging) push 1.9 times as far. It does no extra damage. Here is that one number at three strengths.", "Can they hit her back?": "With Muse's push many troops are knocked out of reach before they can swing. \"Can hit back\" is the same Muse version, but a troop she is pushing may still finish its swing."}
def zerk():
    J = json.loads(subprocess.run(["node", "-e", "console.log(JSON.stringify(require('./tests/zerk-scenes.js')))"], cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True, check=True).stdout); T = {k: json.load(open(f"{src}/../sc{k}.json")) for k in ("O", "N", "LIVE", "A", "D", "H1", "H3")}; g = {}
    for q in J:
        v = VS[q.get("set", "")]; g.setdefault(q["group"], []).append(dict(id="z" + q["id"], title=q["title"], look=q["look"], opts=[n for n, _ in v], four=1, rows=[[n, "20+ s" if T[k][q["id"]][1] >= 99 else "%.0f s" % T[k][q["id"]][0], round(T[k][q["id"]][2] / 10) * 10] for n, k in v]))
    return [dict(id="z" + str(i), name=n, intro=INTRO[n], clips=c) for i, (n, c) in enumerate(g.items())]
def line(i, names):
    o = []
    for n, r in zip(names, R[i]):
        end = "she lost" if r["done"] == "She lost" else ("won in " + r["done"][3:] if r["done"] else "no winner")
        o.append(f"{n}: {end}, pushed {r['drive']}, she took {r['hits']} hit{'s' if r['hits'] != 1 else ''}, {r['hp']}% health left")
    return "\n".join(o)
def z(i, title, look, names=("Live", "New"), opts=LN, res=None, wide=0): return dict(id=i, title=title, look=look, res=res if res is not None else line(i, names), opts=opts, wide=wide)
sl, pu = ["4 a second", "5 a second", "6 a second", "8 a second"], ["Small", "Medium", "Big"]; ld = lambda *a: list(a)
D = [
 *zerk(),
 dict(id="spawns", name="How fast buildings spawn", intro="Yellow is what the live game does now.", clips=[
  z("s7", "Tombstone against a Hog, tiny changes", "The small changes we talked about.", opts=ld("Live: 3.8", "4.0", "4.3"), res="Skeletons out by the end: %d, %d, %d." % tuple(r["waves"] for r in R["s7"])),
  z("s1", "Tombstone, bigger changes", "Nobody attacks it.", opts=ld("3.0", "Live: 3.8", "4.5"), res="Skeletons out in 16 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s1"])), z("s2", "Tombstone against a Giant", "Does it hold him?", opts=ld("3.0", "Live: 3.8", "4.5"), res="Skeletons out in 14 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s2"])),
  z("s3", "Goblin Hut", "The Giant stands still so the Hut keeps working.", opts=ld("2.0", "Live: 2.5", "3.0"), res="Goblins out in 15 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s3"])), z("s4", "Barbarian Hut", "The Giant stands still so the Hut keeps working.", opts=ld("8", "Live: 10", "12"), res="Barbarians out in 25 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s4"])),
  z("s6", "Barbarian Hut against Giant and Musketeer", "A real attack on it.", opts=ld("8", "Live: 10", "12"), res="Barbarians out in 20 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s6"])), z("s5", "Witch", "How often she calls Skeletons.", opts=ld("25% faster", "Live", "25% slower"), res="Skeletons out in 14 seconds: %d, %d, %d." % tuple(r["waves"] for r in R["s5"]))]),
 dict(id="walking", name="How fast they walk and hit", intro="The first three use live numbers only. The rest compare slower and faster.", clips=[
  z("w1", "Walking race, slow to fast", "Left to right: P.E.K.K.A, Giant, Musketeer, Knight, Valkyrie, Skeleton, Hog Rider.", opts=ld("Looks right", "Something is off"), res="", wide=1), z("w2", "Walking race, the fast ones", "Left to right: Mini P.E.K.K.A, Prince, Dark Prince, Baby Dragon, Goblin, Minion, Berserker.", opts=ld("Looks right", "Something is off"), res="", wide=1), z("w4", "How fast they hit", "Left to right: P.E.K.K.A, Mini P.E.K.K.A, Wizard, Prince, Knight, Berserker. The Golems can't fall.", opts=ld("Looks right", "Something is off"), res="", wide=1),
  z("w3", "Prince walking speed", "He starts charging on the way.", opts=ld("40", "Live: 44", "50"), res=""), *[z(i, n + " walking speed", "Same start, same lane.", opts=ld("15% slower", "Live", "15% faster"), res="") for i, n in (("w5", "Hog Rider"), ("w6", "Giant"), ("w7", "Berserker"), ("w8", "Knight"))]]),
 dict(id="towers", name="Towers", intro="New (48) is the smooth Princess Tower reach. It is only in the test copy.", clips=[
  z("t1", "Witch stepping off the bridge", "Look for the first arrow.", opts=ld("Old", "Live", "New"), res="Live shoots first. New waits until she is off the bridge, like the old one."), z("t2", "Hog pulled to a Cannon in the middle", "How early do the towers help?", opts=ld("Old", "Live", "New"), res="New helps a little less than live and more than the old one."), z("t3", "Knight slapped into his own tower", "Live he gets stuck on it. With the change he slips round the side.", opts=ld("Live now", "Slides off"), res="")])]
def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
if __name__ == "__main__":
    for s in D:
        for c in s["clips"]:
            i = c["id"]; shutil.copy(f"{src}/../zclips/{i[1:]}.mp4" if c.get("four") else f"{src}/{i}.mp4", f"{out}/{i}.mp4")
    h = open(os.path.dirname(os.path.abspath(__file__)) + "/clips-page.html", encoding="utf8").read(); assert h.count("/*DATA*/[]") == 1
    open(out + "/index.html", "w", encoding="utf8").write(h.replace("/*DATA*/[]", json.dumps(D, ensure_ascii=False, indent=1).replace("</", "<\\/"))); print(sum(len(s["clips"]) for s in D), "clips")
    for s in D: print("\n".join(c["id"] + " " + c.get("res", "") for c in s["clips"]))
