"""Fill clips-page.html, make the posters and one long video per section. python3 make-clips-page.py <clips folder> <out folder>"""
import json, os, shutil, subprocess, sys
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); R = json.load(open(src + "/res.json")); LN = ["Live now", "New", "Neither"]
def line(i, names):
    o = []
    for n, r in zip(names, R[i]):
        end = "she lost" if r["done"] == "She lost" else ("won in " + r["done"][3:] if r["done"] else "no winner")
        o.append(f"{n}: {end}, pushed {r['drive']}, she took {r['hits']} hit{'s' if r['hits'] != 1 else ''}, {r['hp']}% health left")
    return "\n".join(o)
def z(i, title, look, names=("Live", "New"), opts=LN, res=None, wide=0): return dict(id=i, title=title, look=look, res=res if res is not None else line(i, names), opts=opts, wide=wide)
sl, pu = ["4 a second", "5 a second", "6 a second", "8 a second"], ["Small", "Medium", "Big"]; ld = lambda *a: list(a)
D = [
 dict(id="berserker", name="Berserker: live against new", intro="New means every slap pushes a little, and the big twirl comes now and then. \"Pushed\" is how far she drove them: 30 is about one tile. Health left is when the video ends, unless the line says otherwise.", clips=[
  z("b14", "Four versions against a Knight", "The whole choice in one video. Milder and Muse's numbers push him so well that he gets fewer swings at her.", ("Live", "Milder", "Muse's numbers", "New"), ["Live now", "Milder", "Muse's numbers", "New"], wide=1),
  z("b1", "Knight, going down", "Watch how far he slides before he falls."), z("b2", "Knight, going up", "The same fight for the other player. It should look the same, only flipped."),
  z("b3", "Valkyrie", "She still gets her spins in."), z("b4", "Prince", "His charge against constant pushing."), z("b19", "Dark Prince", "His shield breaks first."), z("b5", "Mini P.E.K.K.A", "In the new version he gets one hit in, not two."),
  z("b6", "Giant Skeleton", "He slides much further, but he also hits her twice as often in this one."), z("b7", "P.E.K.K.A", "She loses this one in both versions."), z("b8", "Giant", "Heavy, so each push is small. It adds up."), z("b25", "Golem", "The heaviest one."),
  z("b24", "Hog Rider", "He ignores her and runs for the tower."), z("b20", "Musketeer", "She falls sooner in the new version."), z("b21", "Wizard", "The same story as the Musketeer."),
  z("b9", "Barbarians", "Five at once.", res="The first Barbarian fell after %s live and %s new. Her health left: %d%% live, %d%% new." % (R["b9"][0]["done"][3:], R["b9"][1]["done"][3:], R["b9"][0]["hp"], R["b9"][1]["hp"])),
  z("b23", "Goblins", "A light group.", res="They barely touch her in either version."), z("b22", "Skeletons", "One slap each.", res="No real difference."), z("b10", "Berserker against Berserker", "Both have the same numbers. The numbers follow the red one."),
  z("b11", "Long push, Knight with endless health", "Nobody can fall here, so you only see the pushing.", res=f"Pushed {R['b11'][0]['drive']} live and {R['b11'][1]['drive']} new, where the tower stops him."), z("b12", "The same long push while she is raging", "Faster slaps, same idea.", res=f"Pushed {R['b12'][0]['drive']} live and {R['b12'][1]['drive']} new, where the tower stops him."),
  z("b13", "Knight, then the tower", "Towers shoot here, like in a match.", res="She beats the Knight and takes the tower in both, almost dead at the end."), z("b27", "Knight with a Musketeer behind", "A normal defence, with the tower helping.", res="She beats both and takes the tower in both versions, then falls." if R["b27"][0]["tower"] == 0 == R["b27"][1]["tower"] else "See the video."),
  z("b26", "Pulled to the middle by a Knight", "Pulling her away from the tower.", res="Live she came back to the left tower and took it. New she pushed the Knight across and took the right tower instead. So a pull can send her to your other lane. This is one try.")]),
 dict(id="slaps", name="Berserker: slap speed", intro="Same damage a second and same total push, only how often she slaps. Live is about 7 a second.", clips=[
  z("b15", "Slap speed on a Knight", "Endless health, so watch the rhythm.", sl, sl, "All four push about equally fast. Only the look changes.", 1), z("b16", "Slap speed on a Giant", "The slower ones make each slap easier to see.", sl, sl, wide=1)]),
 dict(id="push", name="Berserker: push strength", intro="Same slaps and damage, only how hard each slap pushes.", clips=[z("b17", "Push strength on a Knight", "Where does he fall?", pu, pu), z("b18", "Push strength on a Giant", "Big push carries a Giant a long way.", pu, pu)]),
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
            i = c["id"]; shutil.copy(f"{src}/{i}.mp4", out); run("-ss", "1.2", "-i", f"{src}/{i}.mp4", "-frames:v", "1", "-q:v", "5", f"{out}/{i}.jpg")
    h = open(os.path.dirname(os.path.abspath(__file__)) + "/clips-page.html", encoding="utf8").read(); assert h.count("/*DATA*/[]") == 1
    open(out + "/index.html", "w", encoding="utf8").write(h.replace("/*DATA*/[]", json.dumps(D, ensure_ascii=False, indent=1).replace("</", "<\\/"))); print(sum(len(s["clips"]) for s in D), "clips")
    for s in D: print("\n".join(c["id"] + " " + c["res"] for c in s["clips"]))
