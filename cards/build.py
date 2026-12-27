#!/usr/bin/env python3
"""Builds the new-cards test copy: python3 cards/build.py <base.html> <out.html>
Every change is one named edit against a unique anchor, so it can be re-applied to a newer base.
An anchor that is missing or ambiguous stops the build. index.html itself is never written."""
import sys
src, out = sys.argv[1:3]
CARDS_ONLY = "--cards-only" in sys.argv  # leaves out the pocket change, for comparing against the live game
h = open(src, encoding="utf8").read()
n_edits = 0
def rep(old, new, count=1):
    global h, n_edits
    c = h.count(old)
    if c != count: sys.exit("ANCHOR x%d (want %d): %s" % (c, count, old[:140]))
    h = h.replace(old, new); n_edits += 1
def after(old, add): rep(old, old + add)
def before(old, add): rep(old, add + old)

# ---------------------------------------------------------------- 1. card rows
minions_end = 'desc:"Three flying gargoyles · fast melee, air and ground"}\n};'
rows = r'''desc:"Three flying gargoyles · fast melee, air and ground"},
  /* ==== NEW CARDS (NEW-CARDS.md). unitKey = the card deploys that existing unit. noBot = never dealt to a bot by an automatic deck roll. ==== */
  skelarmy: {name:"Skeleton Army", cost:3, hp:81, dmg:81, range:13, atkSpd:1.0, speed:34, count:15, sight:130, rarity:"epic", unitKey:"skeletons", desc:"15 Skeletons at once · melts to any splash"},
  minionhorde:{name:"Minion Horde", cost:5, hp:230, dmg:102, range:40, atkSpd:1.0, speed:52, count:6, sight:150, rarity:"common", flying:true, canAir:true, unitKey:"minions", desc:"Six flying Minions"},
  threemusk:{name:"Three Musketeers", cost:9, hp:598, dmg:181, range:105, atkSpd:1.1, speed:34, count:3, sight:160, rarity:"rare", canAir:true, ranged:true, unitKey:"musketeer", desc:"Three Musketeers side by side"},
  goblinhut:{name:"Goblin Hut", cost:4, hp:1000, dmg:0, range:0, atkSpd:99, speed:0, sight:150, rarity:"rare", building:true, lifetime:30, bodyR:16, spawnKey:"speargobs", spawnCount:1, spawnCd:2.5, spawnFirst:0.6, spawnSight:185, deathSpawnCount:1, desc:"Building · sends a Spear Goblin every 2.5s, but only while an enemy troop is near · one more pops out when it falls · decays in 30s"},
  barbhut:  {name:"Barbarian Hut", cost:6, hp:1800, dmg:0, range:0, atkSpd:99, speed:0, sight:150, rarity:"rare", building:true, lifetime:30, bodyR:18, spawnKey:"barbarians", spawnCount:2, spawnCd:10, spawnFirst:0.6, spawnSight:185, deathSpawnCount:2, desc:"Building · sends 2 Barbarians every 10s, but only while an enemy ground troop is near · 2 more come out when it falls · decays in 30s"},
  tesla:    {name:"Fat Tesla", cost:4, hp:1150, dmg:230, range:110, atkSpd:1.1, speed:0, sight:150, rarity:"common", building:true, canAir:true, lifetime:30, bodyR:15, hides:true, desc:"Building · hides underground until an enemy comes close, then zaps one target at a time, air or ground · decays in 30s"},
  rocket:   {name:"Rocket", cost:6, spell:true, dmg:1484, towerDmg:495, radius:38, knock:true, rarity:"rare", desc:"Slow, huge hit on a small spot"},
  gobbarrel:{name:"Goblin Barrel", cost:3, spell:true, dmg:0, towerDmg:0, radius:30, rarity:"epic", noBot:true, desc:"Throws 3 Goblins anywhere on the arena"},
  rage:     {name:"Rage", cost:2, spell:true, dmg:0, towerDmg:0, radius:75, zoneT:6.0, rarity:"epic", noBot:true, desc:"For 6s, your side moves and attacks 35% faster inside, and enemies there are 25% slower at both · no damage"},
  mirror:   {name:"Mirror", cost:1, spell:true, dmg:0, towerDmg:0, radius:0, rarity:"epic", noBot:true, desc:"Plays your last card again, for the same elixir"},
  darkprince:{name:"Dark Prince", cost:4, hp:1000, shield:240, dmg:190, range:20, atkSpd:1.3, speed:44, sight:150, rarity:"epic", charge:true, chargeMul:2.0, splash:26, sweepR:44, chargeR:60, desc:"Shield takes the first hits · wide swing hits everything IN FRONT of him, never behind · after a run-up the swing is bigger and hits twice as hard"},
  poison:   {name:"Poison", cost:4, spell:true, dmg:0, towerDmg:0, radius:75, zoneT:8.0, zoneDmg:75, zoneTower:30, rarity:"epic", desc:"75 damage a second for 8s to everything inside · 30 a second to towers · no slow"},
  icewizard:{name:"Ice Wizard", cost:3, hp:688, dmg:90, range:95, atkSpd:1.7, speed:26, sight:160, rarity:"legendary", canAir:true, splash:26, ranged:true, lob:true, slowT:2.0, desc:"Weak splash, but every hit slows walking and attacks by 30% for 2s"},
  princess: {name:"Princess", cost:3, hp:261, dmg:140, range:175, atkSpd:3.0, speed:34, sight:200, rarity:"legendary", canAir:true, splash:36, ranged:true, lob:true, desc:"Very long range splash arrows · dies to almost anything"},
  log:      {name:"The Log", cost:2, spell:true, dmg:200, towerDmg:40, radius:37, roll:178, ownSide:true, rarity:"legendary", noBot:true, desc:"Play it on your side or an open pocket · rolls forward, pushing ground troops back · weak damage"}
};
var NEW_CARDS_2612 = ["skelarmy","minionhorde","threemusk","goblinhut","barbhut","tesla","rocket","gobbarrel","rage","mirror","darkprince","poison","icewizard","princess","log"];
var POISON_COL = ["245,180,40", "150,255,60"]; /* cloud, bubbles */
var HORDE_CIRCLE = 0; /* owner through Muse 12-25: no circling, they bite straight away; was 0.6 */ /* Minion Horde: each Minion circles this long before its first bite on a new target (owner 12-23) */
var GB_LAND = 0.5; /* Goblin Barrel: seconds before the Goblins move */
var RAGE_MUL = 1.35, RAGE_FOE = 0.75, SLOW_MUL = 0.70; /* new cards: Rage and Ice Wizard */
/* MIRROR: the hand card "mirror" stands for the side's last played card at the same elixir. realCard/realKey resolve it; every other key passes straight through. */
function realKey(key, side){ if(key !== "mirror") return key; var l = S && (side === "E" ? S.lastE : S.lastP); return (l && CARDS[l]) ? l : "mirror"; }
function realCard(key, side){ if(key !== "mirror") return CARDS[key]; var l = realKey(key, side); if(l === "mirror") return Object.assign({}, CARDS.mirror, {cost:99}); return Object.assign({}, CARDS[l], {cost:CARDS[l].cost}); }
function paceMul(u){ return (u.rageT > 0 ? RAGE_MUL : 1) * (u.weakT > 0 ? RAGE_FOE : 1); }
function atkPace(u){ return paceMul(u) * (u.slowT > 0 ? SLOW_MUL : 1); } /* a chilled unit also attacks slower */ /* Rage: own side faster, enemies slower */
function mySide(){ return (typeof mode !== "undefined" && mode === "guest") ? "E" : "P"; }
NEW_CARDS_2612.forEach(function(k){ CARDS[k].noBot = true; }); /* until the bots are retrained: automatic bot decks never deal a new card */
function costLabel(key){ var c = realCard(key, mySide()); return c.cost > 10 ? "" : c.cost; }'''
rep(minions_end, rows)
rep('var ALL_SPELLS = ["fireball","arrows","zap","freeze","lightning"];', 'var ALL_SPELLS = ["fireball","arrows","zap","freeze","lightning","rocket","poison","log"];')
rep('if(forBot && k === "berserker") return true;', 'if(forBot && (k === "berserker" || CARDS[k].noBot)) return true;')
rep('return builderTab==="mine" || k !== "berserker"; });', 'return builderTab==="mine" || (k !== "berserker" && !CARDS[k].noBot); });')

# ---------------------------------------------------------------- 2. placeholder art (until Muse's batch)
after('CHAR_MAP.golemite = CHAR_MAP.golem;', ''' /* NEW CARDS placeholder art: borrowed strips; PH_TINT recolours the look-alikes */
[["skelarmy","skeletons"],["minionhorde","minions"],["threemusk","musketeer"]].forEach(function(p){ if(CHAR_MAP[p[1]]) CHAR_MAP[p[0]] = CHAR_MAP[p[1]]; });
var PH_TINT = {};''')
rep('infernotower:{n:3,kind:"inferno"} };', 'infernotower:{n:3,kind:"inferno"}, skelarmy:{n:5,kind:"troop"}, minionhorde:{n:5,kind:"fly"}, threemusk:{n:5,kind:"troop"}, darkprince:{n:6,kind:"troop"}, icewizard:{n:5,kind:"troop"}, princess:{n:13,kind:"troop"}, goblinhut:{n:2,kind:"hut"}, barbhut:{n:2,kind:"hut"}, tesla:{n:3,kind:"tesla"} };')
rep('try{ g2.filter = "contrast(1.07) saturate(1.16) brightness(1.03)"; }catch(e){}', 'try{ g2.filter = "contrast(1.07) saturate(1.16) brightness(1.03)" + (PH_TINT[key] ? " " + PH_TINT[key] : ""); }catch(e){}')
rep('    default: face(); rect(-0.45,0.05,0.9,0.85,"#888");', '''    case "goblinhut": rect(-0.6,-0.05,1.2,0.9,"#8a5a2b"); g.fillStyle="#57c256"; g.beginPath(); g.moveTo(-0.8*s,0); g.lineTo(0,-0.9*s); g.lineTo(0.8*s,0); g.fill(); rect(-0.2,0.3,0.4,0.55,"#2b1c0e"); break;
    case "barbhut": rect(-0.7,-0.05,1.4,0.9,"#6e4a26"); g.fillStyle="#d9a441"; g.beginPath(); g.moveTo(-0.9*s,0); g.lineTo(0,-0.95*s); g.lineTo(0.9*s,0); g.fill(); rect(-0.25,0.25,0.5,0.6,"#2b1c0e"); break;
    case "tesla": rect(-0.55,0.3,1.1,0.55,"#6b7280"); rect(-0.16,-0.5,0.32,0.85,"#b07a3a"); cir(0,-0.65,0.32,"#7fd4ff"); cir(-0.08,-0.73,0.1,"#ffffff"); break;
    case "rocket": rect(-0.24,-0.45,0.48,1.0,"#c8ccd4"); g.fillStyle="#d9534f"; g.beginPath(); g.moveTo(-0.24*s,-0.42*s); g.lineTo(0,-1.0*s); g.lineTo(0.24*s,-0.42*s); g.fill(); rect(-0.45,0.25,0.2,0.35,"#d9534f"); rect(0.25,0.25,0.2,0.35,"#d9534f"); cir(0,0.72,0.18,"#ffb020"); break;
    case "gobbarrel": rect(-0.45,-0.55,0.9,1.25,"#8a5a2b",0.25); rect(-0.48,-0.32,0.96,0.12,"#c8ccd4"); rect(-0.48,0.3,0.96,0.12,"#c8ccd4"); cir(0,0,0.24,"#57c256"); break;
    case "rage": cir(0,0.2,0.55,"#b23ad6"); rect(-0.15,-0.7,0.3,0.45,"#e6c8f5"); cir(-0.15,0.1,0.16,"#f0a8ff"); break;
    case "mirror": g.fillStyle="#d9a441"; g.beginPath(); g.ellipse(0,-0.1*s,0.55*s,0.75*s,0,0,7); g.fill(); g.fillStyle="#cfefff"; g.beginPath(); g.ellipse(0,-0.1*s,0.42*s,0.62*s,0,0,7); g.fill(); rect(-0.1,0.6,0.2,0.4,"#d9a441"); break;
    case "poison": cir(0,0.2,0.55,"#e07a2a"); rect(-0.15,-0.7,0.3,0.45,"#ffd9b0"); cir(0,0.15,0.24,"#fff4e0"); break;
    case "log": rect(-0.95,-0.25,1.9,0.55,"#7a4a21"); cir(-0.85,0.02,0.27,"#c89b62"); rect(-0.4,-0.42,0.12,0.2,"#c8ccd4"); rect(0.1,-0.42,0.12,0.2,"#c8ccd4"); rect(0.5,-0.42,0.12,0.2,"#c8ccd4"); break;
    default: face(); rect(-0.45,0.05,0.9,0.85,"#888");''')

# ---------------------------------------------------------------- 2b. Muse's art (art/*.webp): trimmed to the picture, recompressed, embedded
import os, io, base64, re
from PIL import Image
ART = {"goblinhut":2, "barbhut":2, "tesla":3, "rocket":1, "gobbarrel":1, "log":1, "mirror":1, "rage":1, "poison":1, "darkprince":6, "icewizard":5, "princess":5}  # poses
POSE_SCALE = {("darkprince", 5): 1.28}  # the gallop is drawn smaller than his other poses
def ANIM_TROOP(n): return n >= 5
def line_up(key, cells):
    """troop poses: same ground line, body centred, so nobody jumps sideways between poses"""
    ps = []
    for i, c in enumerate(cells):
        k = POSE_SCALE.get((key, i), 1); c = c.crop(c.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox())
        if k != 1: c = c.resize((round(c.width*k), round(c.height*k)), Image.LANCZOS)
        col = c.getchannel("A").resize((c.width, 1), Image.BOX).tobytes(); ps.append((c, sum(x*v for x, v in enumerate(col)) // max(1, sum(col))))
    half = max(max(m, c.width-m) for c, m in ps) + 6; hh = max(c.height for c, m in ps) + 6; out = []
    for c, m in ps:
        o = Image.new("RGBA", (2*half, hh)); o.paste(c, (half-m, hh-3-c.height)); out.append(o)
    return out
EXTRA = {"princess": ("princess-expressions", 8)}  # more poses, appended after the main strip
def embed(key, n):
    here = os.path.dirname(os.path.abspath(__file__)); keep = os.path.join(here, "art-in-use", key + ".webp")  # the old sheet, used until the owner approves the new one in art/; then delete it
    im = Image.open(keep if os.path.exists(keep) else os.path.join(here, "..", "art", key + ".webp")).convert("RGBA"); cw = im.width / n
    cells = [im.crop((round(i*cw), 0, round((i+1)*cw), im.height)) for i in range(n)]
    if key in EXTRA:
        f, m = EXTRA[key]; im2 = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "art", f + ".webp")).convert("RGBA"); cells += [im2.crop((round(i*im2.width/m), 0, round((i+1)*im2.width/m), im2.height)) for i in range(m)]; n += m
    if ANIM_TROOP(n) and key != "icewizard": cells = line_up(key, cells)
    bb = [c.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox() for c in cells]
    x0, y0, x1, y1 = min(b[0] for b in bb), min(b[1] for b in bb), max(b[2] for b in bb), max(b[3] for b in bb)
    if key == "icewizard": x0, y0, x1, y1 = 4, 4, cells[0].width-4, im.height-4  # painted on the Wizard's own grid, so keep the whole cell: same size as him
    x0, y0, x1, y1 = max(0, x0-4), max(0, y0-4), min(cells[0].width, x1+4), min(im.height, y1+4); w, hh = x1-x0, y1-y0
    out = Image.new("RGBA", (w*n, hh))
    for i, c in enumerate(cells): out.paste(c.crop((x0, y0, x1, y1)), (i*w, 0))
    k = min(1, 420/hh, 420/w); out = out.resize((round(w*k)*n, round(hh*k)), Image.LANCZOS)
    b = io.BytesIO(); out.save(b, "WEBP", quality=80, alpha_quality=90, method=6)
    return '  %s:["data:image/webp;base64,%s", 0],\n' % (key, base64.b64encode(b.getvalue()).decode())
rep('var CHAR_MAP = {\n', 'var CHAR_MAP = {\n' + "".join(embed(k, n) for k, n in ART.items()))
# group cards: their own card picture (card, hand, deck only); on the field they stay the normal Skeletons / Minions / Musketeers
def portrait(key, name):
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "art", name + ".webp")
    if not os.path.exists(fn): print("no card picture yet:", name); return ""
    im = Image.open(fn).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox()); s = round(max(im.size)*1.1); o = Image.new("RGBA", (s, s)); o.paste(im, ((s-im.width)//2, (s-im.height)//2)); o = o.resize((360, 360), Image.LANCZOS)
    b = io.BytesIO(); o.save(b, "WEBP", quality=82, alpha_quality=90, method=6)
    return ' %s:"data:image/webp;base64,%s",' % (key, base64.b64encode(b.getvalue()).decode())
rep('var PORTRAIT_SRC66 = {', 'var PORTRAIT_SRC66 = {' + portrait("skelarmy", "skeletonarmy") + portrait("minionhorde", "minionhorde") + portrait("threemusk", "threemusketeers"))
rep('cover66:key!=="xbow"}', 'cover66:key!=="xbow" && !CARDS[key].unitKey}')
rep('  if(ph>=0) return ph<0.5 ? 3 : 4;\n  var moved', '  if(u.key==="princess"){ var pf = princessFace(u, ph); if(pf >= 0){ try{ _walkCache[u.uid] = u.walk; }catch(e){} return pf; } }\n  if(u.key==="darkprince" || u.key==="icewizard" || u.key==="princess"){ /* Muse: damage lands on the hit pose, wind-up just before it */\n    if(ph>=0) return 4;\n    if(u.cd>0 && u.cd<0.25 && u.targetRef && !(u.frozen>0) && !(u.stun>0) && Math.hypot(u.targetRef.x-u.x, ((typeof mode!=="undefined"&&mode==="guest") ? AH-u.targetRef.y : u.targetRef.y)-u.y) <= CARDS[u.key].range+(u.targetRef.r||13)+2) return 3; }\n  if(ph>=0) return ph<0.5 ? 3 : 4;\n  var moved')
rep('  if(moved) return 1 +', '  if(moved && u.key==="darkprince" && u.chargeReady) return 5; /* gallop */\n  if(moved) return 1 +')
rep('  if(an.kind==="cannon"){', '  if(an.kind==="hut"){ return (u.spawnPulse||0) > 0 ? 1 : 0; } /* doors open while somebody comes out */\n  if(an.kind==="tesla"){ return (u.burrowed || u.deployT>0) ? 0 : 1; } /* hatch / coil; the arc to the target is drawn in code */\n  if(an.kind==="cannon"){')

rep('  var spr = spriteFor(key);\n', '  var spr = spriteFor(key, key==="tesla" ? 1 : 0);\n')
rep('  var sprG = spriteFor(key);', '  var sprG = spriteFor(key, key==="tesla" ? 1 : 0);')

# Princess expressions (Muse, owner approved): looks only, reads the match and never changes it
before('function frameForUnit(u){', """var _prFace = {}, _prCrown = {S:null};
function princessFace(u, ph){ /* 5 wink, 6 aim squint, 7 shout, 8 wince, 9 panic, 10 cheer, 11 happy smile, 12 startled; -1 = normal pose */
  var now = performance.now(), m = _prFace[u.uid]; if(!m || m.S !== S){ m = _prFace[u.uid] = {S:S, hp:u.hp, hurt:-1e9, seen:now}; }
  if(u.hp < m.hp - 1) m.hurt = now; m.hp = u.hp;
  if(_prCrown.S !== S) _prCrown = {S:S, P:S.crownsP, E:S.crownsE, tP:-1e9, tE:-1e9};
  if(S.crownsP > _prCrown.P) _prCrown.tP = now; if(S.crownsE > _prCrown.E) _prCrown.tE = now; _prCrown.P = S.crownsP; _prCrown.E = S.crownsE;
  var own = (typeof mode !== "undefined" && mode === "guest") ? (u.side === "P" ? "E" : "P") : u.side, prevW = _walkCache[u.uid], moving = prevW !== undefined && prevW !== u.walk;
  if(ph >= 0) return 7;
  if(now - m.hurt < 280) return 8;
  if(now - _prCrown["t" + own] < 1600) return 10;
  if(now - m.seen < 800 && !(u.hp < u.max)) return 5;
  if(now - (m.scare||-1e9) > 6000 && now > (m.look||0)){ m.look = now + 120; var me = null, i; for(i = 0; i < S.units.length; i++) if(S.units[i].uid === u.uid){ me = S.units[i]; break; } /* the real unit: the guest's view is flipped */
    if(me){ var boo = (S.projs||[]).some(function(p){ return p.side !== me.side && CARDS[p.key] && CARDS[p.key].spell && Math.hypot(p.x1-me.x, p.y1-me.y) < 90; });
      for(i = 0; i < S.units.length && !boo; i++){ var o = S.units[i]; if(o.side === me.side || o.hp <= 0 || o.burrowed) continue; if(o.targetRef === me && !m.met) { m.met = 1; boo = true; } else if(CARDS[o.key].hp >= 1300 && o.born != null && (S.tick||0) - o.born < 20 && Math.hypot(o.x-me.x, o.y-me.y) < 120) boo = true; }
      if(boo) m.scare = now; } }
  if(!moving && !(u.frozen > 0) && !(u.stun > 0) && u.targetRef && u.cd > 0 && u.cd < 0.45 && Math.hypot(u.targetRef.x-u.x, ((typeof mode!=="undefined"&&mode==="guest") ? AH-u.targetRef.y : u.targetRef.y)-u.y) <= CARDS.princess.range+(u.targetRef.r||13)+2) return 6;
  if(!moving && u.hp < u.max*0.4) return 9;
  if(now - (m.scare||-1e9) < 550) return 12;
  if(!moving && !u.targetRef && !(u.deployT > 0) && (now - m.seen) % 4500 < 1000) return 11;
  return -1;
}
""")

# ---------------------------------------------------------------- 3. match state: hash, snapshot, restore, online
rep('var BUILD_VER = 40;', 'var BUILD_VER = 48;')
before('  (S.handP.join(",") + "|" + S.handE.join(","))', '''  /* NEW CARDS: mixed only when in use, so a match without them hashes exactly as before */
  S.units.forEach(function(u){ if(u.slowT || u.rageT || u.weakT || u.shield || u.hideT){ mix(u.uid); mix(Math.round((u.slowT||0) * 60)); mix(Math.round((u.rageT||0) * 60)); mix(Math.round((u.weakT||0) * 60)); mix(Math.round((u.shield||0) * 4)); mix(Math.round((u.hideT||0) * 60)); } });
  if(S.zones && S.zones.length){ mix(S.zones.length); S.zones.forEach(function(z){ mix(z.key.length); mix(z.side === "P" ? 1 : 2); mix(Math.round(z.x * 8)); mix(Math.round(z.y * 8)); mix(Math.round(z.t * 60)); mix(z.n || 0); }); }
  if((S.handP.concat(S.queueP, S.handE, S.queueE)).indexOf("mirror") >= 0) ((S.lastP||"") + "|" + (S.lastE||"")).split("").forEach(function(ch){ mix(ch.charCodeAt(0)); });
''')
after('    bombs: S.bombs ? JSON.parse(JSON.stringify(S.bombs)) : [],', '\n    zones: S.zones ? JSON.parse(JSON.stringify(S.zones)) : [], lastP: S.lastP || null, lastE: S.lastE || null, /* new cards */')
after('  S.bombs = o.bombs ? JSON.parse(JSON.stringify(o.bombs)) : [];', '\n  S.zones = o.zones ? JSON.parse(JSON.stringify(o.zones)) : []; S.lastP = o.lastP || null; S.lastE = o.lastE || null; /* new cards */')
after('y1:fy(p.y1)}); })', ',\n    zones: (st.zones || []).map(function(z){ return Object.assign({},z,{y:fy(z.y), side:z.side==="P"?"E":"P"}); })')
rep('parts:S.parts.slice(-8), floats:S.floats\n', 'parts:S.parts.slice(-8), floats:S.floats, zones:S.zones || [], lastE:S.lastE || null, lastP:S.lastP || null\n')
after('  S.t=d.t; S.ot=d.ot; S.over=d.over; S.crownsP=d.crownsP; S.crownsE=d.crownsE;', ' S.zones = d.zones || []; S.lastE = d.lastE || null; S.lastP = d.lastP || null;')

# ---------------------------------------------------------------- 4. playing a card (Mirror)
rep('''  var key = hand[handIdx]; if(!key) return false;
  var c = CARDS[key];
  // AUTO-PICK''', '''  var key = hand[handIdx]; if(!key) return false;
  var handKey = key; key = realKey(handKey, side); if(key === "mirror") return false; /* Mirror with nothing to copy yet */
  var c = realCard(handKey, side);
  // AUTO-PICK''')
rep('S.aiMem.plays.push({key:key,', 'S.aiMem.plays.push({key:handKey,')
rep('S.aiMemP.plays.push({key:key,', 'S.aiMemP.plays.push({key:handKey,')
rep('S.aiMem.seen[key] = (S.aiMem.seen[key]||0) + 1;', 'S.aiMem.seen[handKey] = (S.aiMem.seen[handKey]||0) + 1;')
rep('S.aiMemP.seen[key] = (S.aiMemP.seen[key]||0) + 1;', 'S.aiMemP.seen[handKey] = (S.aiMemP.seen[handKey]||0) + 1;')
rep('if(S.aiMem.seenT[key] == null) S.aiMem.seenT[key] = S.elapsed;', 'if(S.aiMem.seenT[handKey] == null) S.aiMem.seenT[handKey] = S.elapsed;')
rep('if(S.aiMemP.seenT[key] == null) S.aiMemP.seenT[key] = S.elapsed;', 'if(S.aiMemP.seenT[handKey] == null) S.aiMemP.seenT[handKey] = S.elapsed;')
rep('hand[handIdx] = queue.shift(); queue.push(key);', 'hand[handIdx] = queue.shift(); queue.push(handKey); if(side === "P") S.lastP = key; else S.lastE = key; /* Mirror memory */')
# hand / aim UI resolves the mirrored card
rep('elix < CARDS[key].cost ? "cant"', 'elix < realCard(key, mySide()).cost ? "cant"')
rep('elix < CARDS[key].cost ? " cant"', 'elix < realCard(key, mySide()).cost ? " cant"')
rep('elix<CARDS[key].cost?" cant"', 'elix<realCard(key, mySide()).cost?" cant"')
rep('if(csB) csB.textContent = CARDS[key].cost;', 'if(csB) csB.textContent = costLabel(key);')
before('    var st = (S.sel===i ? "sel" : "")', '    if(key === "mirror"){ var csM = b.querySelector(".cost"), nmM = b.querySelector(".nm"), rkM = realKey(key, mySide()); if(csM && csM.textContent !== String(costLabel(key))) csM.textContent = costLabel(key); var ntM = rkM === "mirror" ? "Mirror" : "Mirror: " + CARDS[rkM].name; if(nmM && nmM.textContent !== ntM) nmM.textContent = ntM; var cvM = b.querySelector("canvas"); if(cvM && b.getAttribute("data-mir") !== rkM){ b.setAttribute("data-mir", rkM); drawPortrait(cvM, rkM, "P"); } } else if(b.hasAttribute("data-mir")){ b.removeAttribute("data-mir"); drawPortrait(b.querySelector("canvas"), key, "P"); }\n')
rep('''b.innerHTML='<span class="cost">'+CARDS[key].cost+'</span>';
    var cv=''', '''b.innerHTML='<span class="cost">'+costLabel(key)+'</span>';
    var cv=''')
rep('$("nextCost").textContent = CARDS[q].cost;', '$("nextCost").textContent = costLabel(q);')
rep('$("nextCost").textContent = CARDS[qB].cost;', '$("nextCost").textContent = costLabel(qB);')
rep('var hc65 = hk65 ? CARDS[hk65] : null;', 'var hc65 = hk65 ? realCard(hk65, mySide()) : null;')
rep('''  var key = (mode==="guest" && guestHand) ? guestHand.hand[S.sel] : S.handP[S.sel];
  var c = CARDS[key]; if(!c) return;
  var elix''', '''  var key = (mode==="guest" && guestHand) ? guestHand.hand[S.sel] : S.handP[S.sel]; if(!key) return;
  var c = realCard(key, mySide()); if(!c) return; key = realKey(key, mySide()); /* Mirror aims as the card it copies */
  var elix''')
rep('''  var key = (mode==="guest" && guestHand) ? guestHand.hand[S.sel] : S.handP[S.sel];
  var c = CARDS[key]; if(!c) return;
  var myElix''', '''  var handKey = (mode==="guest" && guestHand) ? guestHand.hand[S.sel] : S.handP[S.sel]; if(!handKey) return;
  var c = realCard(handKey, mySide()), key = realKey(handKey, mySide()); if(!c) return;
  var myElix''')
rep('armPendingPlay(S.sel, key, qp.x, qp.y)', 'armPendingPlay(S.sel, handKey, qp.x, qp.y)')
rep('y:Math.round(AH-p.y), key:key});', 'y:Math.round(AH-p.y), key:handKey});')
rep('var c = CARDS[pendingPlay.key]; if(!c || S.elixirP < c.cost) return;', 'var pkey = realKey(pendingPlay.key, "P"), c = realCard(pendingPlay.key, "P"); if(!c || S.elixirP < c.cost) return;')
rep('resolveBuildingSpot("P", pendingPlay.key, qx, qy)', 'resolveBuildingSpot("P", pkey, qx, qy)')
rep('!deployLegalFor("P", pendingPlay.key, qx, qy)', '!deployLegalFor("P", pkey, qx, qy)')
rep('if(ckS && CARDS[ckS]) e.cost = CARDS[ckS].cost;', 'if(ckS && CARDS[ckS]) e.cost = realCard(ckS, side).cost;')

# Mirror has no fixed cost: blank elixir drop outside a battle, and left out of the deck average
rep("""b.innerHTML = '<span class="cost">'+CARDS[key].cost+'</span>' +""", """b.innerHTML = '<span class="cost">'+(key==="mirror" ? "" : CARDS[key].cost)+'</span>' +""")
rep('function avg(deck){ return', 'function avg(deck){ deck = deck.filter(function(k){ return k !== "mirror"; }); if(!deck.length) return "0.0"; return')
rep('if(builderFilt==="cheap" && c.cost > 3) return;', 'if(builderFilt==="cheap" && (c.cost > 3 || key==="mirror")) return;')
# deck builder: a "New" filter that shows only the 15 new cards
rep('<button type="button" data-filt="cheap">Cheap ≤3</button>', '<button type="button" data-filt="cheap">Cheap ≤3</button>\n      <button type="button" data-filt="new">🆕 New</button>')
before('    if(builderFilt==="troop" && c.spell) return;', '    if(builderFilt==="new" && NEW_CARDS_2612.indexOf(key) < 0) return;\n')
# health bar sits above the raised Tesla, not above its closed hatch
rep('var spr = spriteFor(key, 0); if(!spr) return {top:0, bot:1};', 'var spr = spriteFor(key, key==="tesla" ? 1 : 0); if(!spr) return {top:0, bot:1};')
# BOT DECK (owner 12-23): nothing is kept unless the player ticks "Keep this bot deck every match" (aiKeep, saved). A deck edited without the tick plays the next match only (aiOnce), then the bot picks its own again.
# (first version) Random: the seed of the next match is drawn ahead, so the tab shows the very deck the bot plays next. Lock keeps it.
before('function effectiveAiDeck(seed){', '''var aiNextSeed = (Math.random() * 4294967296) >>> 0, aiLastDeck = null, aiKeep = false, aiOnce = null; /* the next match's seed, drawn early; the match itself is as deterministic as before */
try{ var ald = JSON.parse(localStorage.getItem("mrl-lastbot") || "null"); if(validDeck(ald)) aiLastDeck = ald; }catch(e){}
function aiRememberDeck(d){ aiLastDeck = d.slice(); try{ localStorage.setItem("mrl-lastbot", JSON.stringify(aiLastDeck)); }catch(e){} }
function aiShowNext(){ if(aiDeckMode !== "pool" && !challengeCode) return; var e = effectiveAiDeck(aiNextSeed); if(challengeCode && aiDeckMode !== "pool") return; aiDeck = e.manual ? e.deck : e.deck.map(function(k){ return k === "berserker" ? "knight" : k; }); }
function aiUse(d, keep){ aiDeck = d.slice(); aiDeckMode = "custom"; builderPick.ai = "custom"; aiKeep = !!keep; persistDecks(); }
function aiOwn(){ aiDeckMode = "pool"; aiKeep = false; builderPick.ai = "pool"; persistDecks(); }
try{ aiKeep = !!(JSON.parse(localStorage.getItem("mrl-decks") || "null") || {}).keep && aiDeckMode === "custom"; }catch(e){} if(!aiKeep){ aiDeckMode = "pool"; builderPick.ai = "pool"; }
''')
rep('    : (Math.random() * 4294967296) >>> 0;\n  if(mode === "ai"){', '    : mode === "ai" && !TRAINING ? aiNextSeed : (Math.random() * 4294967296) >>> 0;\n  if(mode === "ai"){')
after('if(!botManual && !TRAINING) edeck = edeck.map(function(k){ return k === "berserker" ? "knight" : k; });', '\n    if(!TRAINING && !(typeof window !== "undefined" && (window.__HEADLESS || window.__FORCE_SEED != null))){ aiNextSeed = (Math.random() * 4294967296) >>> 0; aiRememberDeck(edeck); aiOnce = null; if(aiDeckMode === "custom" && !aiKeep && !challengeCode){ aiOnce = edeck.slice(); aiOwn(); } }')
before('  var deck = builderTab==="mine" ? myDeck : aiDeck;\n  var pick = builderPick[builderTab];', '  if(builderTab==="ai") aiShowNext();\n')
before('  var spells = deck.filter(function(k){ return CARDS[k].spell; }).length;', '''  var bw = $("botDeckBox"); if(bw) bw.remove();
  if(builderTab==="ai"){ var own = aiDeckMode==="pool", nm = function(d){ return d.map(function(k){ return CARDS[k].name; }).join(", "); }; bw = document.createElement("div"); bw.id = "botDeckBox"; bw.style.cssText = "margin:0 0 10px;padding:10px;border-radius:14px;text-align:center;border:2px solid " + (aiKeep ? "#ffb020" : "#7f8bb0");
    var bt = document.createElement("div"); bt.style.cssText = "font-weight:900;font-size:1.05rem"; bt.textContent = challengeCode ? "🎯 Challenge code is on: the code picks the bot's deck" : aiKeep ? "The bot plays this deck every match" : own ? "🤖 Bot picks its own deck. Next match:" : "✏️ Your pick, for the next match only"; bw.appendChild(bt);
    var bs = document.createElement("div"); bs.className = "sub"; bs.style.margin = "4px 0 8px"; bs.textContent = challengeCode ? "Clear the code to choose the deck yourself." : aiKeep ? "Untick the box to let the bot pick again. Tap a card to change the deck." : "Tick the box to keep it. Tap a card to change it."; bw.appendChild(bs);
    var add = function(id, txt, fn){ var b = document.createElement("button"); b.type = "button"; b.id = id; b.className = "btn ghost"; b.style.cssText = "width:auto;padding:8px 14px;margin:3px;font-size:.92rem"; b.textContent = txt; b.addEventListener("click", function(){ fn(); renderBuilder(); }); bw.appendChild(b); };
    if(!challengeCode){ var kl = document.createElement("label"); kl.style.cssText = "display:flex;align-items:center;justify-content:center;gap:10px;min-height:44px;font-weight:800;cursor:pointer"; var kc = document.createElement("input"); kc.type = "checkbox"; kc.id = "botKeep"; kc.checked = aiKeep; kc.style.cssText = "width:24px;height:24px;margin:0;accent-color:#ffb020"; kc.addEventListener("change", function(){ if(kc.checked) aiUse(aiDeck, true); else aiOwn(); renderBuilder(); }); kl.appendChild(kc); kl.appendChild(document.createTextNode("Keep this bot deck every match")); bw.appendChild(kl);
      if(own) add("botRoll", "Show another", function(){ aiNextSeed = (Math.random() * 4294967296) >>> 0; }); else if(!aiKeep) add("botOwn", "Let the bot pick", aiOwn);
      if(!aiKeep && aiLastDeck && aiLastDeck.slice().sort().join() !== aiDeck.slice().sort().join()){ add("botLast", "↩️ Use the last bot deck", function(){ aiUse(aiLastDeck, false); }); var bl = document.createElement("div"); bl.className = "sub"; bl.style.cssText = "margin:2px 0 0;font-size:.78rem"; bl.textContent = "Last: " + nm(aiLastDeck); bw.appendChild(bl); } }
    slots.parentNode.insertBefore(bw, slots); }
''')
rep('(aiDeckMode==="pool" && pick==="pool" ? "AI Pool mode: a random pro deck each match" : "plays exactly this deck")', '(aiKeep ? "kept for every match" : aiDeckMode==="pool" ? "the bot picks its own" : "your pick, next match only")')
rep('pick==="pool" ? "🎲 AI Pool"', 'pick==="pool" ? "🎲 Random"')
rep('pb.textContent="🎲 AI Pool";', 'pb.textContent="🎲 Random";')
rep('      aiDeckMode = "pool"; setPick("ai", "pool"); persistDecks(); renderBuilder();', '      aiOwn(); renderBuilder();')
rep('(aiDeckMode==="pool" ? "AI Pool (random pro deck)" : "your custom deck")', '(aiKeep ? "your deck, every match" : aiDeckMode==="pool" ? "picks its own deck" : "your deck, next match")')
# end screen: play the same bot deck again
rep('if(builderTab==="ai") aiDeckMode = "custom";', 'if(builderTab==="ai"){ aiDeckMode = "custom"; if(builderPick.ai === "pool") builderPick.ai = "custom"; }')
# the waiting ghost shows the card Mirror copies
i0 = h.index("    var ppC = CARDS[pendingPlay.key];"); i1 = h.index("((DRAW_R[pendingPlay.k", i0) + 400
blk = h[i0:i1]; h = h[:i0] + blk.replace("CARDS[pendingPlay.key]", 'CARDS[ppK]').replace("pendingPlay.key", "ppK").replace("    var ppC =", '    var ppK = realKey(pendingPlay.key, "P"), ppC =', 1) + h[i1:]; n_edits += 1

# ---------------------------------------------------------------- 5. deploying: big swarms, unitKey, shield
before('  for(var oi=0; oi<n; oi++){ var fo = n===1 ? [0,0]', '''  if(n > 6){ for(var gi = 0; gi < n; gi++){ var inn = gi < 5, ga = inn ? gi*Math.PI*2/5 : (gi-5)*Math.PI*2/(n-5), gr = inn ? 19 : 42; offs.push([Math.round(Math.cos(ga)*gr), ysgn*Math.round(Math.sin(ga)*gr)]); } return offs; } /* Skeleton Army: tight double ring */
  if(n === 6) return [[-15,-24],[15,-24],[-40,0],[40,0],[-65,24],[65,24]].map(function(o){ return [o[0], ysgn*o[1]]; }); /* Minion Horde: wide V, tip forward */
  if(key === "threemusk") return [[-32,0],[32,0],[0,ysgn*28]].slice(0, n);
''')
after('var fsh30 = formationShift(side, key, x, y, n, noPlaceClamp), offsAll = fsh30.offs, gy = fsh30.y, gx26 = fsh30.x;', '\n  var split3 = key === "threemusk" && Math.abs(x - 270) <= 30; /* Three Musketeers in the centre split 1 / 2 */\n  var hordeU = key === "minionhorde", trioU = key === "threemusk"; if(c.unitKey){ key = c.unitKey; c = CARDS[key]; } /* NEW CARDS: Army / Horde / Three Musketeers field the existing unit */')
after('kbx:0, kby:0, spinT:0 };', ' if(trioU) nu21.trio = 1; /* Three Musketeers: normal Musketeers in every way, they just make room for each other */ if(hordeU) nu21.horde = 1; if(split3) nu21._lane = i === 0 ? 0 : 1; if(c.shield) nu21.shield = c.shield; if(c.hides) nu21.hideT = 0;')

# ---------------------------------------------------------------- 6. shield, spells, zones, log
rep('''function damage(u, dmg, bySide){
  u.hp -= dmg; u.hitFlash = 0.15;''', '''function damage(u, dmg, bySide){
  if(u.shield > 0){ u.shield = Math.max(0, u.shield - dmg); u.hitFlash = 0.15; if(!u.shield) S.parts.push({x:u.x, y:u.y, t:0.35, col:"#cfd8e6", ring:(u.r||13)+10}); if(!u.shield && !ROLLING && typeof mrSfxCue === "function") mrSfxCue("shield"); return; } /* Dark Prince: the hit that breaks the shield stops there */
  u.hp -= dmg; u.hitFlash = 0.15;''')
before('  if(key === "lightning"){ applyLightning(side, x, y); return; }', '''  if(key === "rocket" || key === "gobbarrel"){ /* thrown from the King like the Fireball; the Goblin Barrel is the slowest, then the Rocket */
    if(!S.projs) S.projs = [];
    var ktN = (side==="P" ? S.towersP : S.towersE)[2], nx0 = ktN ? ktN.x : 270, ny0 = ktN ? ktN.y : (side==="P" ? 712 : 108), nD = Math.hypot(x-nx0, y-ny0);
    S.projs.push({ key:key, side:side, x0:nx0, y0:ny0, x1:x, y1:y, x:nx0, y:ny0, h:0, t:0, dur:(key === "rocket" ? 0.35 + nD/430 /* owner 12-24: a fixed take-off, then the same speed at every distance; the old 0.9 s minimum made every near shot take equally long */ : Math.max(1.1, Math.min(2.75, nD/220)) /* owner 12-23: slow enough to react to, was 440, then 200; 12-25: ever so slightly faster */) });
    return;
  }
  if(key === "log"){ /* rolls away from its own side; "hit" is a string so snapshots copy it by value */
    if(!S.projs) S.projs = [];
    S.projs.push({ key:"log", side:side, x0:x, y0:y, x1:x, y1:y + (side==="P" ? -1 : 1) * CARDS.log.roll, x:x, y:y, h:0, t:0, dur:CARDS.log.roll/200, hit:"," });
    return;
  }
  if(CARDS[key].zoneT){ if(!S.zones) S.zones = []; S.zones.push({ key:key, side:side, x:x, y:y, r:CARDS[key].radius, t:0, dur:CARDS[key].zoneT, n:0 }); return; }
''')
before('      if(pr.t >= pr.dur){ S.projs.splice(pj, 1);\n', '''      if(pr.key === "log"){ pr.h = 0; var lc = CARDS.log, lf = pr.side === "P" ? -1 : 1;
        S.units.forEach(function(o){ if(o.side === pr.side || o.hp <= 0 || o.burrowed || o.flying || pr.hit.indexOf("," + o.uid + ",") >= 0) return;
          if(Math.abs(o.x - pr.x) > lc.radius + (o.r||13) || Math.abs(o.y - pr.y) > 8 + (o.r||13)) return;
          pr.hit += o.uid + ","; damage(o, lc.dmg, pr.side); spellMark("log", o.x, o.y, lc.dmg);
          if(o.hp > 0 && !CARDS[o.key].building){ var lgk = lf * 182; /* 21 px = 0.7 tile for everybody, as in Clash Royale (owner 12-25: light troops flew 3 tiles); it does not add up with a push already going */ o.kby = lf > 0 ? Math.max(o.kby||0, lgk) : Math.min(o.kby||0, lgk); o.pushedT = S.tick ? 0.3 : 0; if(CARDS[o.key].charge){ o.chargeReady = false; o.chargeDist = 0; } } });
        (pr.side === "P" ? S.towersE : S.towersP).forEach(function(t){ if(!t.alive || pr.hit.indexOf("," + t.id + ",") >= 0 || Math.abs(t.x - pr.x) > lc.radius + t.r || Math.abs(t.y - pr.y) > 8 + t.r) return; pr.hit += t.id + ","; damageTower(t, lc.towerDmg, pr.side); spellMark("log", t.x, t.y - 10, lc.towerDmg); });
        if(pr.t >= pr.dur || pr.y < 0 || pr.y > AH) S.projs.splice(pj, 1);
        continue; }
''')
before('        else if(pr.key === "arrows"){ for(var pa=0;', '''        else if(pr.key === "gobbarrel"){ S.parts.push({x:pr.x1, y:pr.y1, t:0.4, col:"#b08954", ring:26}); var gbU = S.uid; deployUnit(pr.side, "goblins", pr.x1, pr.y1, 3, 2); S.units.forEach(function(o){ if(o.uid >= gbU) o.deployT = GB_LAND; }); /* they climb out before they can stab */ if(!ROLLING && typeof mrSfxImpact === "function"){ try{ mrSfxImpact("gobbarrel", 0, 0); }catch(e){} } }
''')
rep('(key==="fireball" ? 375 : 240)', '(key==="fireball" || key==="rocket" ? 375 : 240)')
rep('key==="fireball"?5:2);\n  if((key==="fireball" || key==="arrows")', 'key==="rocket"?9:key==="fireball"?5:2);\n  if((key==="fireball" || key==="arrows" || key==="rocket")')
before('  if(S.t<=0 && !S.ot){\n', '''  // NEW CARDS: lingering areas. Rage refreshes a short timer on its own side's units; Poison bites once a second.
  if(S.zones && S.zones.length){
    for(var zi = S.zones.length - 1; zi >= 0; zi--){ var zn = S.zones[zi], zc = CARDS[zn.key]; zn.t += dt;
      if(zn.key === "rage") S.units.forEach(function(o){ if(o.side === zn.side && o.hp > 0 && !o.burrowed && Math.hypot(o.x-zn.x, o.y-zn.y) <= zn.r + (o.r||13)) o.rageT = 0.25; else if(RAGE_FOE < 1 && o.side !== zn.side && o.hp > 0 && !o.burrowed && Math.hypot(o.x-zn.x, o.y-zn.y) <= zn.r + (o.r||13)) o.weakT = 0.25; });
      else if(zc.zoneDmg && zn.t >= zn.n + 1 - 1e-6){ zn.n++;
        S.units.forEach(function(o){ if(o.side !== zn.side && o.hp > 0 && !o.burrowed && Math.hypot(o.x-zn.x, o.y-zn.y) <= zn.r + (o.r||13)) damage(o, zc.zoneDmg, zn.side); });
        (zn.side === "P" ? S.towersE : S.towersP).forEach(function(t){ if(t.alive && Math.hypot(t.x-zn.x, t.y-zn.y) <= zn.r + t.r) damageTower(t, zc.zoneTower, zn.side); }); }
      if(zn.t >= zn.dur - 1e-6) S.zones.splice(zi, 1); }
  }
''')

# ---------------------------------------------------------------- 7. unit loop: timers, Tesla, huts, Dark Prince, slow/rage
after("    if((u.dispT||0) > 0) u.dispT -= dt;", " if(u.slowT) u.slowT = Math.max(0, u.slowT - dt); if(u.rageT) u.rageT = Math.max(0, u.rageT - dt); if(u.weakT) u.weakT = Math.max(0, u.weakT - dt); /* new cards */")
before('    if(u.burrowed){ /* MINER TUNNEL (v35)', '''    if(CARDS[u.key].hides){ /* TESLA: goes underground after 1s with nobody near; up again when a foe is close. While down it cannot be hit or targeted, but its life still runs. */
      var tFoe = false; for(var tq = 0; tq < S.units.length; tq++){ var tv = S.units[tq]; if(tv.side !== u.side && tv.hp > 0 && !tv.burrowed && !CARDS[tv.key].building && Math.hypot(tv.x-u.x, tv.y-u.y) <= CARDS[u.key].sight + (tv.r||13)){ tFoe = true; break; } }
      if(tFoe){ u.hideT = 0; if(u.burrowed){ u.burrowed = false; u.deployT = 0.35; S.parts.push({x:u.x, y:u.y, t:0.35, col:"#a9834f", ring:18}); } }
      else if(!u.burrowed && !(u.deployT>0)){ u.hideT = (u.hideT||0) + dt; if(u.hideT >= 1){ u.hideT = 0; u.burrowed = true; u.targetRef = null; u.atkT = 0; } }
      if(u.burrowed){ u.frozen = Math.max(0,(u.frozen||0)-dt); u.stun = Math.max(0,(u.stun||0)-dt); u.lifeT -= dt; u.hp -= (u.max/CARDS[u.key].lifetime)*dt; if(u.hp<=0 || u.lifeT<=0) u.hp = 0; return; }
    }
''')
rep('    u.cd -= dt;\n    if(u.firstT>0)', '    u.cd -= dt * atkPace(u);\n    if(u.firstT>0)')
rep('''      u.spawnT = (u.spawnT == null ? (c.spawnFirst||0) : u.spawnT) - dt;''', '''      var sFoe = true; if(c.spawnSight){ sFoe = false; for(var sq = 0; sq < S.units.length; sq++){ var sv9 = S.units[sq]; if(sv9.side !== u.side && sv9.hp > 0 && !CARDS[sv9.key].building && canTarget({key:c.spawnKey}, sv9) && Math.hypot(sv9.x-u.x, sv9.y-u.y) <= c.spawnSight + (sv9.r||13)){ sFoe = true; break; } } } /* HUTS: only spawn while a troop their own troops can hit is near */
      u.spawnT = (u.spawnT == null ? (c.spawnFirst||0) : u.spawnT) - dt; if(!sFoe && u.spawnT < 0.05) u.spawnT = 0.05;''')
rep('var xd52 = c.dmg / c.atkSpd * dt;', 'var xd52 = c.dmg / c.atkSpd * dt * atkPace(u);')
rep('var idmg62 = istage62 / c.atkSpd * dt;', 'var idmg62 = istage62 / c.atkSpd * dt * atkPace(u);')
rep('tgt.key === "prince" && tgt.chargeReady);', '(tgt.key === "prince" || tgt.key === "darkprince") && tgt.chargeReady);')
rep('var foes2 = S.units.filter(function(o){ return o.side!==u.side && o.hp>0 && (u.key==="berserker" ?', 'var swR = c.sweepR ? (u.chargeReady ? c.chargeR : c.sweepR) : 0; if(swR) u.bigSwing = !!u.chargeReady; /* DARK PRINCE: half-circle in front of him (dot product with the direction he strikes) */\n          var foes2 = S.units.filter(function(o){ return o.side!==u.side && o.hp>0 && (swR ? (o === tgt || (!o.burrowed && Math.hypot(o.x-u.x,o.y-u.y) <= swR+(o.r||13) && (o.x-u.x)*dx + (o.y-u.y)*dy > 0)) : u.key==="berserker" ?')
rep('u.key==="bomber" || u.key==="witch"){ if(!S.projs)', 'u.key==="bomber" || u.key==="witch" || c.lob){ if(!S.projs)')
rep('u.key!=="balloon" && u.key!=="witch") damageTower(', 'u.key!=="balloon" && u.key!=="witch" && !c.lob) damageTower(')
rep('.forEach(function(o){ if(pr.srcUid != null){ o.lastHitBy = pr.srcUid; o.lastHitT = S.tick; } damage(o, pr.dmg, pr.side); }); if(pr.tgt && pr.tgt.isTower && pr.tgt.alive)', '.forEach(function(o){ if(pr.srcUid != null){ o.lastHitBy = pr.srcUid; o.lastHitT = S.tick; } damage(o, pr.dmg, pr.side); if(CARDS[pr.fromKey] && CARDS[pr.fromKey].slowT && !CARDS[o.key].building) o.slowT = CARDS[pr.fromKey].slowT; }); if(pr.tgt && pr.tgt.isTower && pr.tgt.alive)')
rep('(pr.fromKey==="witch" ? "#e93fd8" : "#ff7a29")', '(pr.fromKey==="witch" ? "#e93fd8" : pr.fromKey==="icewizard" ? "#8fdcff" : pr.fromKey==="princess" ? "#ffd34d" : "#ff7a29")')
after('* ((c.charge && u.chargeReady) ? 2.1 : 1);', ' if(u.slowT > 0) sp *= SLOW_MUL; sp *= paceMul(u);')

# PRINCESS parks on the bridge edge to shoot; the old edge rule made melee troops wait at the bridge centre forever. Melee may walk straight to her along the bridge and hit her there.
rep('      else if(c.range <= 40 && ((uBand26 && Math.abs(u.x-118) > 23', '      else if(c.range <= 40 && tgt.key !== "princess" && ((uBand26 && Math.abs(u.x-118) > 23')
rep('    if(inBand26){\n      /* In the water', '    if(inBand26 && inCorr26 && tgtBand26 && tgtCorr26 && u.targetRef && u.targetRef.key === "princess"){ /* straight along the bridge to her */ }\n    else if(inBand26){\n      /* In the water')

# THE LOG is the one spell that starts on your own side or in an open pocket
rep('  if(!c.spell){ // deploy zone enforced', '  if(!c.spell || c.ownSide){ // deploy zone enforced')
rep('  var c = CARDS[key]; if(!c || c.spell) return true;', '  var c = CARDS[key]; if(!c || (c.spell && !c.ownSide)) return true;')
rep('  var c = CARDS[key]; if(!c || c.spell || c.miner) return null;', '  var c = CARDS[key]; if(!c || (c.spell && !c.ownSide) || c.miner) return null;')
rep('  var c = CARDS[key]; if(!c || c.spell) return {x:x, y:y};', '  var c = CARDS[key]; if(!c || (c.spell && !c.ownSide)) return {x:x, y:y};')
rep('  else if(!c.spell && !deployLegalFor("P", pkey', '  else if((!c.spell || c.ownSide) && !deployLegalFor("P", pkey')
rep('if(selKey && !S.over && !CARDS[selKey].spell && !CARDS[selKey].miner){', 'if(selKey) selKey = realKey(selKey, mySide()); if(selKey && !S.over && (!CARDS[selKey].spell || CARDS[selKey].ownSide) && !CARDS[selKey].miner){')
rep('if(u.chargeReady && !clash8){ dmg *= 2.2;', 'if(u.chargeReady && !clash8){ dmg *= (c.chargeMul || 2.2);')

# ---------------------------------------------------------------- 8. mass, sizes, footprints, sounds
rep('golem:18, golemite:6, minions:2 };', 'golem:18, golemite:6, minions:2, darkprince:6, icewizard:5, princess:3 };')
rep('golem:26, golemite:17, minions:13 };', 'golem:26, golemite:17, minions:13, skelarmy:11, minionhorde:13, threemusk:14, darkprince:19, icewizard:14, princess:12, goblinhut:17, barbhut:18, tesla:18 };')
rep('tombstone:16, infernotower:17 }[key]', 'tombstone:16, infernotower:17, goblinhut:16, barbhut:18, tesla:15 }[key]')
rep('golemite:["swing",120,0.36], minions:["bite",120,0.36],', 'golemite:["swing",120,0.36], minions:["bite",120,0.36], darkprince:["lance",100,0.6], icewizard:["magic",100,0.4], princess:["arrow",120,0.5], tesla:["tzap",90,0.6],')
before('  else if(kind === "bite"){', '''  else if(kind === "tzap"){ mrTone({ type:"sawtooth", f0:1100, f1:180, dur:0.1, vol:0.3 * v }); mrNoise({ hp:true, f0:4200, dur:0.06, vol:0.24 * v }); }
''')
rep('tombstone:1, bombtower:1, infernotower:1 };', 'tombstone:1, bombtower:1, infernotower:1, goblinhut:1, barbhut:1, tesla:1 };')
rep('  if(kind !== "witch" && kind !== "tombstone" && kind !== "golemite") return;', '  if(kind === "goblinhut" || kind === "barbhut") kind = "tombstone"; /* huts share the Tombstone rise until they get their own cue */\n  if(kind !== "witch" && kind !== "tombstone" && kind !== "golemite") return;')
before('  else mrSfxCast(false);\n}\nfunction mrSfxImpact', '''  else if(key === "rocket"){ mrNoise({ f0:300, f1:2400, dur:0.7, vol:0.26 }); mrTone({ type:"sawtooth", f0:90, f1:260, dur:0.6, vol:0.12 }); }
  else if(key === "gobbarrel"){ mrTone({ type:"triangle", f0:240, f1:620, dur:0.3, vol:0.2 }); }
  else if(key === "log"){ for(var li = 0; li < 5; li++) mrTone({ type:"sine", f0:110, f1:60, dur:0.12, vol:0.3, at:li * 0.16 }); }
  else if(key === "poison"){ mrNoise({ f0:700, f1:250, dur:0.6, vol:0.18 }); mrTone({ type:"sine", f0:180, f1:90, dur:0.5, vol:0.14 }); }
  else if(key === "rage"){ for(var ri = 0; ri < 3; ri++) mrTone({ type:"sine", f0:130, f1:52, dur:0.2, vol:0.45, at:ri * 0.2 }); mrNoise({ f0:400, f1:1600, dur:0.4, vol:0.12, at:0.4 }); }
''')
before('  if(key === "fireball"){ mrNoise({ f0:1500, f1:200, dur:0.32, vol:0.42 });', '''  if(key === "rocket"){ mrNoise({ f0:1200, f1:90, dur:0.55, vol:0.55 }); mrTone({ type:"sine", f0:110, f1:28, dur:0.5, vol:0.6 }); return; }
  if(key === "gobbarrel"){ mrNoise({ f0:1000, f1:300, dur:0.12, vol:0.3 }); mrTone({ type:"square", f0:200, f1:110, dur:0.08, vol:0.16 }); return; }
''')

# ---------------------------------------------------------------- 9. drawing
before('      ag.fillStyle="#8a6a42"; ag.beginPath(); ag.ellipse(u.x, u.y+ds*0.55', '      if(u.key==="tesla"){ var hsT = spriteFor("tesla", 0); if(hsT){ var hhT = 2.73*ds, hwT = hhT*hsT.im.width/hsT.im.height; if(hwT > 3.6*ds){ hwT = 3.6*ds; hhT = hwT*hsT.im.height/hsT.im.width; } ag.drawImage(hsT.im, u.x-hwT/2, u.y+ds*1.15-hhT + buildingSpriteShift("tesla", ds, hhT), hwT, hhT); return; } }\n')
before('    if(p.key && p.key!=="fireball"){\n      var qx = p.x', '''    if(p.key==="rocket"){ /* owner 12-23: a real take-off. Straight up off the King's tower on a flame, over the top, then nose-down onto the target. Picture only: flight time and hit are the game's own */
      var rkP = Math.max(0, Math.min(1, p.t/p.dur)), rkAt = function(q){ var e = q*q*(3-2*q); return [p.x0 + (p.x1-p.x0)*e, p.y0 - 34*(1-e) + (p.y1-p.y0)*e - 300*Math.sin(Math.PI*Math.pow(q, 1.3))]; };
      var rkC = rkAt(rkP), rkA = rkAt(Math.max(0, rkP-0.01)), rkB = rkAt(Math.min(1, rkP+0.01)), rkR = Math.atan2(rkB[1]-rkA[1], rkB[0]-rkA[0]) + Math.PI/2, rkE = rkP*rkP*(3-2*rkP);
      ag.save(); ag.fillStyle = "rgba(0,0,0,0.25)"; ag.beginPath(); ag.ellipse(p.x0 + (p.x1-p.x0)*rkE, p.y0 + (p.y1-p.y0)*rkE, 16, 6, 0, 0, 7); ag.fill();
      ag.strokeStyle = "rgba(255,90,46," + (0.45 + 0.5*rkP) + ")"; ag.lineWidth = 2.5; ag.beginPath(); ag.arc(p.x1, p.y1, CARDS.rocket.radius, 0, 7); ag.stroke();
      for(var rs = 0; rs < 9; rs++){ var rsa = rs*0.7, rsg = Math.min(1, p.t*2.2); ag.fillStyle = "rgba(235,235,235," + (0.75*Math.max(0, 1 - p.t*1.1)).toFixed(3) + ")"; ag.beginPath(); ag.arc(p.x0 + Math.cos(rsa)*rsg*34, p.y0 - 14 + Math.sin(rsa)*rsg*13, 7 + rsg*9, 0, 7); ag.fill(); }
      for(var rt = 32; rt > 0; rt--){ var rq = rkP - rt*0.011; if(rq <= 0) continue; var rT = rkAt(rq); ag.fillStyle = "rgba(" + (rt < 8 ? "255,190,90," : "225,225,225,") + (0.5*(1 - rt/33)).toFixed(3) + ")"; ag.beginPath(); ag.arc(rT[0], rT[1], 5 + rt*0.35, 0, 7); ag.fill(); }
      ag.translate(rkC[0], rkC[1]); ag.rotate(rkR); var rkF = 20 + 9*Math.abs(Math.sin(p.t*48)); [["#ff5a1f",9,1],["#ffc23d",6,0.7],["#fffbe0",3,0.42]].forEach(function(f){ ag.fillStyle = f[0]; ag.beginPath(); ag.moveTo(-f[1], 30); ag.quadraticCurveTo(0, 30 + rkF*f[2]*2, f[1], 30); ag.fill(); });
      var rkS = spriteFor("rocket"); if(rkS){ var rkH = 74, rkW = rkH*rkS.im.width/rkS.im.height; ag.drawImage(rkS.im, -rkW/2, -rkH/2, rkW, rkH); } ag.restore(); return; }
    if(p.key==="gobbarrel" || p.key==="log"){ var nqx = p.x, nqy = p.y - (p.h||0)*(p.key==="log" ? 0 : 1.6);
      ag.save(); ag.fillStyle = "rgba(0,0,0,0.25)";
      if(p.key==="log"){ ag.beginPath(); ag.ellipse(nqx, nqy+9, 38, 7, 0, 0, 7); ag.fill(); var lgS = spriteFor("log"); if(lgS){ var lgH = 74*lgS.im.height/lgS.im.width; ag.drawImage(lgS.im, nqx-37, nqy-lgH/2-Math.abs(Math.sin(p.t*12))*4, 74, lgH); } }
      else { if(p.key==="gobbarrel"){ /* owner 12-25, like Clash Royale: the shadow runs along the ground under the barrel, bigger and darker as it comes down, so both players can see where it is heading */ var gsK = 1 - Math.min(1, (p.h||0)/90); ag.fillStyle = "rgba(0,0,0," + (0.3 + 0.25*gsK).toFixed(2) + ")"; ag.beginPath(); ag.ellipse(p.x, p.y + 6, 13 + 5*gsK, 6 + 2.5*gsK, 0, 0, 7); ag.fill(); } else { ag.beginPath(); ag.ellipse(p.x1, p.y1, 18, 6, 0, 0, 7); ag.fill(); } if(p.key==="rocket"){ ag.strokeStyle = "rgba(255,90,46,0.8)"; ag.lineWidth = 2; ag.beginPath(); ag.arc(p.x1, p.y1, CARDS.rocket.radius, 0, 7); ag.stroke(); }
        ag.translate(nqx, nqy);
        var nsS = spriteFor(p.key); if(p.key==="rocket"){ ag.rotate(Math.atan2(p.y1-p.y0, p.x1-p.x0) + Math.PI/2); } else ag.rotate(p.t*9);
        if(nsS){ var nsH = p.key==="rocket" ? 66 : 34, nsW = nsH*nsS.im.width/nsS.im.height; ag.drawImage(nsS.im, -nsW/2, -nsH/2, nsW, nsH); } }
      ag.restore(); return; }
''')
rep('        else { var fg2 = ag.createRadialGradient(qx, qy, 1, qx, qy, 11); fg2.addColorStop(0, "rgba(255,240,180,0.95)");', '''        else if(p.fromKey==="icewizard"){ frostSpray(view, p.srcUid, p.x0, p.y0, qx, qy, 1, p.srcUid||0); }
        else if(p.fromKey==="princess"){ ag.translate(qx, qy); ag.rotate(qAng); for(var pv = -1; pv <= 1; pv++){ ag.strokeStyle = "#ffd34d"; ag.lineWidth = 2; ag.beginPath(); ag.moveTo(-9, pv*7); ag.lineTo(7, pv*7); ag.stroke(); ag.fillStyle = "#ff7a29"; ag.beginPath(); ag.arc(8, pv*7, 3, 0, 7); ag.fill(); } }
        else { var fg2 = ag.createRadialGradient(qx, qy, 1, qx, qy, 11); fg2.addColorStop(0, "rgba(255,240,180,0.95)");''')
before('  // towers\n  view.towersE.concat(view.towersP).forEach(function(t){\n    if(!t.alive) {', '''  // NEW CARDS: Poison / Rage ground areas, under everything that stands on them
  (view.zones || []).forEach(function(z){ var zf = Math.min(1, z.t*4, (z.dur - z.t)*2), zcl = z.key==="rage" ? "230,60,50" : POISON_COL[0];
    ag.save(); var zP = z.key==="poison"; ag.fillStyle = zP ? "rgba(92,58,8," + (0.62*Math.max(0,zf)).toFixed(3) + ")" : "rgba(190,30,24," + (0.42*Math.max(0,zf)).toFixed(3) + ")"; ag.beginPath(); ag.arc(z.x, z.y, z.r, 0, 7); ag.fill();
    if(zP){ for(var zc2 = 0; zc2 < 6; zc2++){ var zw = zc2*1.047 + z.t*0.35; ag.fillStyle = "rgba(" + (zc2 % 2 ? "176,112,12" : "58,40,8") + "," + (0.4*Math.max(0,zf)).toFixed(3) + ")"; ag.beginPath(); ag.arc(z.x + Math.cos(zw)*z.r*0.55, z.y + Math.sin(zw)*z.r*0.55, z.r*0.36, 0, 7); ag.fill(); } ag.beginPath(); ag.arc(z.x, z.y, z.r, 0, 7); } /* owner 12-23: darker, solid cloud */
    ag.lineWidth = 4; ag.strokeStyle = "rgba(" + zcl + "," + (Math.max(0,zf)).toFixed(3) + ")"; ag.stroke();
    for(var zb = 0; zb < 7; zb++){ if(z.key==="poison") zcl = zb % 2 ? POISON_COL[1] : POISON_COL[0]; var za = zb*2.4 + z.t*0.7, zr = z.r*(0.25 + 0.1*zb); ag.fillStyle = "rgba(" + zcl + "," + ((z.key==="poison" ? 0.9 : 0.5)*Math.max(0,zf)).toFixed(3) + ")"; ag.beginPath(); ag.arc(z.x + Math.cos(za)*zr, z.y + Math.sin(za)*zr - ((z.t*14 + zb*5) % 12), z.key==="poison" && zb % 2 ? 6 : 4, 0, 7); ag.fill(); }
    ag.restore(); });
''')
after('    hpBar(hpAX, hpAY, 42, /* BV37 flags-C model-anchored bar, both colours/aspects (arena coords) */ u.hp/u.max, uEnr ? "#ff8c1a" : (u.side==="P"?"#3ec6ff":"#ff5b6a"));', '''
    if(u.shield > 0 && c.shield) hpBar(hpAX, hpAY-7, 42, u.shield/c.shield, "#dfe6f2");
    if(u.rageT > 0 || u.weakT > 0){ ag.lineWidth = 2; if(u.rageT > 0 || u.weakT > 0){ ag.fillStyle = u.rageT > 0 ? "rgba(255,70,30,0.22)" : "rgba(70,85,125,0.42)"; ag.beginPath(); ag.ellipse(u.x, u.y+ds*0.95, ds*1.05, ds*0.42, 0, 0, 7); ag.fill(); } ag.strokeStyle = u.rageT > 0 ? "rgba(255,96,48,0.55)" : "rgba(150,170,215,1)"; ag.beginPath(); ag.ellipse(u.x, u.y+ds*0.95, ds*1.05, ds*0.42, 0, 0, 7); ag.stroke(); ag.lineWidth = 1; }
    if(u.slowT > 0){ /* slowed, NOT frozen (owner 12-23): a light chill on the body and a little cold mist drifting at the feet; no ice, no snowflakes */ var chA = Math.min(1, u.slowT*2), chN = performance.now()/1000; ag.save(); for(var cf = 0; cf < 4; cf++){ var cft = (chN*0.55 + cf*0.25) % 1, cfx = u.x + ((cf*0.62) % 1 - 0.45)*ds*2 + Math.sin(chN*1.3 + cf*2)*2, cfy = u.y + ds*0.95 - cft*5, cfr = ds*(0.35 + 0.3*cft); ag.globalAlpha = 0.95*chA*Math.sin(cft*Math.PI); ag.drawImage(mistDot(), cfx - cfr, cfy - cfr*0.6, cfr*2, cfr*1.2); } ag.restore(); }''')
rep('  if(c.spell && c.radius){ /* BV26f', '''  if(key==="log"){ ag.fillStyle = "rgba(255,176,32,0.12)"; ag.strokeStyle = "rgba(255,210,63,0.9)"; ag.lineWidth = 3; ag.beginPath(); ag.rect(gx - c.radius, gy - c.roll, c.radius*2, c.roll); ag.fill(); ag.stroke(); ag.lineWidth = 1; }
  else if(c.spell && c.radius){ /* BV26f''')

before('  view.floats.forEach(function(f){ ag.fillStyle="#fff";', '''  // Poison victims: lime bubbles rising off each one, and the damage number at every bite (picture only, read from the zone)
  (view.zones || []).forEach(function(z){ if(z.key !== "poison") return; var zc = CARDS.poison, ph = z.t - Math.floor(z.t + 1e-6);
    function mark(x, y, hd, dm){ ag.save(); for(var b = 0; b < 4; b++){ var bp = (z.t*0.9 + b*0.27) % 1; ag.globalAlpha = 1 - bp*0.8; ag.fillStyle = "rgb(" + POISON_COL[1] + ")"; ag.strokeStyle = "#2c4a08"; ag.lineWidth = 1.2; ag.beginPath(); ag.arc(x + (b-1.5)*9 + Math.sin(z.t*5 + b)*2, y + 10 - bp*(hd + 6), 4.2 - bp*1.6, 0, 7); ag.fill(); ag.stroke(); }
      ag.restore(); }
    view.units.forEach(function(o){ if(o.side !== z.side && o.hp > 0 && !o.burrowed && Math.hypot(o.x-z.x, o.y-z.y) <= z.r + (o.r||13)) mark(o.x, o.y - (CARDS[o.key].flying ? 14 : 0), (DRAW_R[o.key]||13)*2.4 + 8, zc.zoneDmg); });
    (z.side === "P" ? view.towersE : view.towersP).forEach(function(t){ if(t.alive && Math.hypot(t.x-z.x, t.y-z.y) <= z.r + t.r) mark(t.x + 30, t.y, 34, zc.zoneTower); }); });
''')

# Tesla bolt: one event per shot with both ends stored, so a killing shot still shows its lightning
after('        u.atkT = u.atkDur;\n', '        if(u.key==="tesla") S.parts.push({x:tgt.x, y:tgt.y, t:0.3, zap:1, air:(!tgt.isTower && CARDS[tgt.key].flying) ? 1 : 0, lineFrom:{x:u.x, y:u.y}, col:"#aaebff"});\n')
before('  view.floats.forEach(function(f){ ag.fillStyle="#fff";', '''  view.parts.forEach(function(q){ if(!q.zap || !q.lineFrom) return; var ax = q.lineFrom.x, ay = q.lineFrom.y - 30, bx = q.x, by = q.y - (q.air ? 14 : 4), L = Math.hypot(bx-ax, by-ay) || 1, nx = -(by-ay)/L, ny = (bx-ax)/L, fl = Math.floor(q.t*30), al = Math.min(1, q.t*7);
    function jag(sd, amp){ ag.beginPath(); ag.moveTo(ax, ay); var N = Math.max(4, Math.round(L/16)); for(var i = 1; i < N; i++){ var o = Math.sin((i*12.9 + sd*78.2 + fl*37.7))*43758.5; o = (o - Math.floor(o) - 0.5)*2*amp; ag.lineTo(ax + (bx-ax)*i/N + nx*o, ay + (by-ay)*i/N + ny*o); } ag.lineTo(bx, by); ag.stroke(); }
    ag.save(); ag.globalAlpha = al; ag.lineJoin = "round"; ag.lineCap = "round"; ag.strokeStyle = "rgba(60,150,255,0.45)"; ag.lineWidth = 9; jag(1, 9); ag.strokeStyle = "#8fe3ff"; ag.lineWidth = 4; jag(1, 9); ag.strokeStyle = "#ffffff"; ag.lineWidth = 1.8; jag(1, 9); ag.strokeStyle = "rgba(170,235,255,0.8)"; ag.lineWidth = 1.5; jag(2, 14);
    [[ax,ay,9],[bx,by,14]].forEach(function(e){ var gz = ag.createRadialGradient(e[0], e[1], 1, e[0], e[1], e[2]); gz.addColorStop(0, "rgba(255,255,255,0.95)"); gz.addColorStop(1, "rgba(90,190,255,0)"); ag.fillStyle = gz; ag.beginPath(); ag.arc(e[0], e[1], e[2], 0, 7); ag.fill(); }); ag.restore(); });
''')

# Dark Prince (owner 12-23): rear back, slam forward into the target, a steel arc in front of him and a spark where it lands. Never a spin.
rep('(u.key==="pekka") ? 0.6 :', '(u.key==="pekka") ? 0.6 : (u.key==="darkprince") ? 0.42 :')
before('      if(CARDS[u.key].building && u.atkT>0 && u.atkDur>0){ var recPh', '      if(u.key==="darkprince"){ var dpA = u.faceA||0, dpK = u.atkT>0 && u.atkDur>0 ? Math.pow(u.atkT/u.atkDur, 2)*13 : (u.cd>0 && u.cd<0.25 && u.targetRef && !(u.frozen>0) && !(u.stun>0) ? -7*(1 - u.cd/0.25) : 0); jx += Math.cos(dpA)*dpK; jy += Math.sin(dpA)*dpK; }\n')
before('  view.floats.forEach(function(f){ ag.fillStyle="#fff";', '''  view.units.forEach(function(u){ if(u.key!=="darkprince" || !(u.atkT>0) || !(u.atkDur>0) || u.hp<=0) return; var q = 1 - u.atkT/u.atkDur, big = !!u.bigSwing, R = big ? CARDS.darkprince.chargeR : CARDS.darkprince.sweepR, A = u.faceA||0, sw = Math.min(1, q/0.45), fd = q<0.45 ? 1 : 1 - (q-0.45)/0.55, a0 = A - 1.35, a1 = a0 + 2.7*sw;
    ag.save(); ag.translate(u.x, u.y - 8); ag.globalAlpha = Math.max(0, fd); for(var l = 0; l < 3; l++){ ag.fillStyle = [big ? "rgba(255,190,70,0.45)" : "rgba(150,120,235,0.42)", big ? "rgba(255,228,150,0.75)" : "rgba(214,205,255,0.72)", "rgba(255,255,255,0.95)"][l]; var ro = R*[1.06,1,0.95][l], ri = R*[0.55,0.72,0.86][l]; ag.beginPath(); ag.arc(0, 0, ro, a0 + 0.25*l*sw, a1); ag.arc(Math.cos(A)*(ro-ri)*-0.25, Math.sin(A)*(ro-ri)*-0.25, ri, a1, a0 + 0.25*l*sw, true); ag.closePath(); ag.fill(); }
    var ix = Math.cos(A)*R*0.72, iy = Math.sin(A)*R*0.72 - 6, ir = (big ? 24 : 17)*(0.6 + 0.6*q); ag.strokeStyle = "#fff6cf"; ag.lineWidth = big ? 4 : 3; ag.lineCap = "round"; for(var k = 0; k < 8; k++){ var ka = k*Math.PI/4 + 0.3; ag.beginPath(); ag.moveTo(ix + Math.cos(ka)*ir*0.35, iy + Math.sin(ka)*ir*0.35); ag.lineTo(ix + Math.cos(ka)*ir, iy + Math.sin(ka)*ir); ag.stroke(); } ag.restore(); });
''')

rep('      if(!!sac.flying !== !!sbc.flying) continue;\n', '      if(!!sac.flying !== !!sbc.flying) continue;\n      if(sa.trio && sb.trio && sa.side === sb.side && (trioHolds(sa) || trioHolds(sb))) continue; /* a Musketeer standing to shoot lets her two sisters step up beside her */\n')
before('function effectiveAiDeck(seed){', 'function trioHolds(u){ var t = u.targetRef; return !!t && (t.isTower ? t.alive : t.hp > 0) && Math.hypot(t.x-u.x, t.y-u.y) <= CARDS.musketeer.range + (t.r||13); }\n')
# Minion Horde: circle first, then bite. Plain Minions are untouched.
before('      if(u.cd<=0 && !(u.firstT>0)){ /* v37: no shot', '      if(HORDE_CIRCLE && u.horde){ var hkN = tgt.isTower ? "T" + tgt.id : "U" + tgt.uid; if(u.hordeKey !== hkN){ u.hordeKey = hkN; u.firstT = HORDE_CIRCLE; } }\n')
before('      if(u.key==="darkprince"){ var dpA', '      if(HORDE_CIRCLE && u.horde && u.firstT>0){ var hcA = u.firstT*13 + (u.uid||0)*1.05, hcR = 13*Math.sin(Math.PI*Math.max(0, Math.min(1, u.firstT/(HORDE_CIRCLE||1)))); jx += Math.cos(hcA)*hcR; jy += Math.sin(hcA)*hcR*0.6; }\n')
# Spell hits: one look for all spells, on every unit and tower they really hit: burst in the spell's colour plus the damage number
rep('damage(o, c.dmg, side); o.stun = Math.max(o.stun||0, c.stun); applyReset(o);', 'damage(o, c.dmg, side); spellMark("lightning", o.x, o.y, c.dmg); o.stun = Math.max(o.stun||0, c.stun); applyReset(o);')
rep('t.targetRef = null; damageTower(t, c.towerDmg, side); S.parts.push', 't.targetRef = null; damageTower(t, c.towerDmg, side); spellMark("lightning", t.x, t.y - 10, c.towerDmg); S.parts.push')
rep('      if(c.dmg) damage(o, c.dmg, side);\n', '      if(c.dmg) damage(o, c.dmg, side); spellMark(key, o.x, o.y, c.dmg);\n')
rep('if(c.dmg && c.towerDmg) damageTower(t, c.towerDmg, side, key==="freeze");', 'if(c.dmg && c.towerDmg) damageTower(t, c.towerDmg, side, key==="freeze"); spellMark(key, t.x, t.y - 10, c.towerDmg);')
before('function applyLightning(side, x, y){', '''function spellMark(key, x, y, dmg){ /* owner through Muse 12-25: no burst and no damage numbers, every spell shows its own effect only */ }
var SPELL_COL = { fireball:"#ff9a2e", rocket:"#ff5a2e", arrows:"#ffe08a", zap:"#6fd0ff", lightning:"#8fd8ff", freeze:"#bdeeff", log:"#e0a86a" };
''')
rep('  view.parts.forEach(function(p){\n    if(p.frz){', '  view.parts.forEach(function(p){ if(p.hit || p.zap) return; /* drawn on top, below */\n    if(p.frz){')
rep('parts:S.parts.slice(-8), floats:S.floats, zones', 'parts:S.parts.slice(-24), floats:S.floats, zones')
before('  view.floats.forEach(function(f){ ag.fillStyle="#fff";', '''  view.parts.forEach(function(p){ if(!p.hit) return; var k = 1 - p.t/(p.dur||0.8), col = SPELL_COL[p.hit] || "#ffffff", b = Math.min(1, k/0.4);
    ag.save(); ag.lineCap = "round"; if(b < 1){ ag.globalAlpha = 1 - b*b; ag.fillStyle = col; ag.beginPath(); ag.arc(p.x, p.y - 6, 8 + 12*b, 0, 7); ag.globalAlpha *= 0.45; ag.fill(); ag.globalAlpha = 1 - b*b; for(var i = 0; i < 8; i++){ var a = i*Math.PI/4 + 0.2, r0 = 9 + 11*b, r1 = r0 + 9*(1-b) + 3; ag.strokeStyle = i % 2 ? "#ffffff" : col; ag.lineWidth = 3; ag.beginPath(); ag.moveTo(p.x + Math.cos(a)*r0, p.y - 6 + Math.sin(a)*r0); ag.lineTo(p.x + Math.cos(a)*r1, p.y - 6 + Math.sin(a)*r1); ag.stroke(); } }
    if(p.dmg){ ag.globalAlpha = Math.min(1, (1-k)*3); ag.font = "bold 16px 'Baloo 2',sans-serif"; ag.textAlign = "center"; ag.lineWidth = 4; ag.strokeStyle = "rgba(20,14,30,0.9)"; ag.fillStyle = col; ag.strokeText("-" + p.dmg, p.x, p.y - 26 - 20*k); ag.fillText("-" + p.dmg, p.x, p.y - 26 - 20*k); } ag.restore(); });
  // Rage: own side glows red-orange, enemies go grey-blue, with ONE small set of arrows per group: rising for the raged side, sinking for the weakened one (owner: an arrow on everything is overkill; it buried a whole Skeleton Army)
  (view.zones || []).forEach(function(z){ if(z.key !== "rage") return; [1, 0].forEach(function(up){ var wx = 0, wy = 1e9, wn = 0; view.units.forEach(function(u){ if(!((up ? u.rageT : u.weakT) > 0) || u.hp <= 0 || u.burrowed || (u.side === z.side) !== !!up || Math.hypot(u.x-z.x, u.y-z.y) > z.r + (u.r||13)) return; wx += u.x; wy = Math.min(wy, u.y - (DRAW_R[u.key]||13)*1.9); wn++; }); if(!wn) return; wx /= wn; var nowW = performance.now()/1000;
    ag.save(); ag.lineCap = "round"; ag.lineJoin = "round"; for(var s = -1; s <= 1; s++){ var f = (nowW*(up ? 1.5 : 0.9) + (s+1)*0.33) % 1, d = up ? -4 : 4, cx = wx + s*13, cy = up ? wy - 4 - f*18 : wy - 20 + f*18; ag.globalAlpha = Math.sin(f*Math.PI); ag.strokeStyle = "rgba(25,10,15,0.85)"; ag.lineWidth = 5; ag.beginPath(); ag.moveTo(cx-4, cy-d); ag.lineTo(cx, cy); ag.lineTo(cx+4, cy-d); ag.stroke(); ag.strokeStyle = up ? "#ff8a3a" : "#a9bbdd"; ag.lineWidth = 2.5; ag.stroke(); } ag.restore(); }); });
''')

# Loading in (owner 12-23, first try, MUSE TO REVIEW): the unit fades in, with only a tiny, nearly invisible circle filling at its feet. Picture only.
rep('((u.key==="golem"||u.key==="golemite") ? 0.82 : 0.45); }', '((u.key==="golem"||u.key==="golemite") ? 0.82 : 0.45); if(depTotU>0) ag.globalAlpha = 0.25 + 0.75*Math.max(0, Math.min(1, depKU)); }')
rep('var drR = ds*0.8, drY = u.y + ds*0.7;\n        ag.lineWidth = 3; ag.strokeStyle = "rgba(10,14,28,0.35)";', 'var drR = 6, drY = u.y + ds*1.15 + 9;\n        ag.lineWidth = 1.5; ag.strokeStyle = "rgba(255,255,255,0.14)";')
rep('ag.lineWidth = 3.5; ag.strokeStyle = (u.side === "P") ? "#37b6ff" : "#ff5347";\n        ag.beginPath(); ag.arc(u.x, drY, drR, -Math.PI/2,', 'ag.lineWidth = 1.5; ag.strokeStyle = "rgba(255,255,255,0.38)";\n        ag.beginPath(); ag.arc(u.x, drY, drR, -Math.PI/2,')
# Unit drawing sizes approved by the owner 12-23 (picture only; bodies, reach and stats untouched)
for who, old, new in (("pekka", "21", "17.9"), ("royalgiant", "28", "24.6"), ("giantskel", "30", "26.4"), ("balloon", "26", "22.9"), ("giant", "19", "20.4"), ("golem", "26", "27.8")):
    d0 = h.index("var DRAW_R = {"); d1 = h.index("};", d0); blk = h[d0:d1]; m = re.subn(r"\b%s:%s\b" % (who, old), "%s:%s" % (who, new), blk); assert m[1] == 1, who
    h = h[:d0] + m[0] + h[d1:]; n_edits += 1

# Whole-unit colour while something affects it (owner 12-23, like Clash Royale): Rage orange-red, weakened by enemy Rage dark slate, chilled ice blue, poisoned green. Picture only.
before('function drawAimGhost(){', '''var _tintCache = new Map();
function tintSprite(im, col){ var m = _tintCache.get(im); if(!m){ m = {}; _tintCache.set(im, m); } if(m[col]) return m[col]; var w = im.naturalWidth || im.width, h = im.naturalHeight || im.height, k = Math.min(1, 200/h), c = document.createElement("canvas"); c.width = Math.max(2, Math.round(w*k)); c.height = Math.max(2, Math.round(h*k)); var g = c.getContext("2d"); g.drawImage(im, 0, 0, c.width, c.height); g.globalCompositeOperation = "source-in"; g.fillStyle = col; g.fillRect(0, 0, c.width, c.height); m[col] = c; return c; }
function unitTint(u, view){ var zs = view.zones; if(zs) for(var i = 0; i < zs.length; i++){ var z = zs[i]; if(z.key === "poison" && z.side !== u.side && !u.burrowed && Math.hypot(u.x-z.x, u.y-z.y) <= z.r + (u.r||13)) return ["#58d010", 0.5]; }
  if(u.slowT > 0) return ["#38a8ff", 0.46*Math.min(1, u.slowT*2)]; if(u.rageT > 0) return ["#ff4a18", 0.28 + 0.08*Math.sin(performance.now()/90)]; if(u.weakT > 0) return ["#26345e", 0.55]; return null; }
''')
rep('ag.drawImage(sprU.im, sxU, syU, swU, shU, -wU/2, -hU/2, wU, hU);\n', 'ag.drawImage(sprU.im, sxU, syU, swU, shU, -wU/2, -hU/2, wU, hU); var tnU = u.hp > 0 && !(u.frozen > 0) ? unitTint(u, view) : null; if(tnU && sprU.b[1] === 0 && sprU.b[3] === 1){ var gaU = ag.globalAlpha; ag.globalAlpha = gaU*tnU[1]; ag.drawImage(tintSprite(sprU.im, tnU[0]), -wU/2, -hU/2, wU, hU); ag.globalAlpha = gaU; }\n')
# Backup online mode (state streaming): the other phone also gets slow / Rage / shield / underground / hut door
rep('hy:(u.hitY==null?-1:Math.round(u.hitY))}; }),', 'hy:(u.hitY==null?-1:Math.round(u.hitY)), nf:(u.slowT||u.rageT||u.weakT||u.shield||u.burrowed||u.spawnPulse) ? [Math.round((u.slowT||0)*100)/100, u.rageT>0?1:0, u.weakT>0?1:0, Math.round(u.shield||0), u.burrowed?1:0, u.spawnPulse>0?1:0] : 0}; }),')
after('      u.faT = iu.fa || 0;\n', '      var nfG = iu.nf || [0,0,0,0,0,0]; u.slowT = nfG[0]; u.rageT = nfG[1]; u.weakT = nfG[2]; u.shield = nfG[3]; u.burrowed = !!nfG[4]; u.spawnPulse = nfG[5]; if(u.burrowed){ u.bx = iu.x; u.by = iu.y; }\n')
# ---------------------------------------------------------------- 10. sound cues (audio only: read-only observers, never in rollouts)
CUE = 'if(!ROLLING && typeof mrSfxCue === "function") mrSfxCue(%s);'
before('function mrSfxImpact(key, hit26, knocked26){', """function mrSfxCue(kind){ /* DRAFT cues for the owner's ear check */
  if(!mrSndOn || document.hidden || window.__HEADLESS) return;
  if(mrSfxRate("cue:" + kind, 300)) return;
  if(mrVoiceActive() >= MR_VOICE_CAP) return;
  if(kind === "dig"){ mrNoise({ f0:500, f1:140, dur:0.35, vol:0.24 }); mrTone({ type:"sine", f0:90, f1:55, dur:0.3, vol:0.2 }); }
  else if(kind === "emerge"){ mrNoise({ f0:300, f1:1500, dur:0.16, vol:0.3 }); mrTone({ type:"square", f0:220, f1:440, dur:0.1, vol:0.12, at:0.05 }); }
  else if(kind === "enrage"){ mrTone({ type:"sawtooth", f0:110, f1:420, dur:0.7, vol:0.2 }); mrNoise({ f0:400, f1:1800, dur:0.6, vol:0.14 }); }
  else if(kind === "charge"){ for(var hi = 0; hi < 4; hi++) mrTone({ type:"triangle", f0:170, f1:90, dur:0.05, vol:0.28, at:hi * 0.09 }); }
  else if(kind === "pump"){ mrTone({ type:"sine", f0:520, f1:880, dur:0.12, vol:0.2 }); mrTone({ type:"sine", f0:780, f1:1240, dur:0.12, vol:0.14, at:0.08 }); }
  else if(kind === "king"){ mrTone({ type:"sawtooth", f0:196, dur:0.28, vol:0.2 }); mrTone({ type:"sawtooth", f0:294, dur:0.4, vol:0.2, at:0.2 }); }
  else if(kind === "shield"){ mrTone({ type:"square", f0:900, f1:260, dur:0.12, vol:0.2 }); mrNoise({ hp:true, f0:3500, dur:0.16, vol:0.22 }); }
  else if(kind === "ramp"){ mrTone({ type:"sawtooth", f0:300, f1:760, dur:0.25, vol:0.12 }); }
}
""")
after('S.floats.push({x:kt2.x, y:kt2.y-30, t:0.8, txt:"⛏️"});', " " + CUE % '"dig"')
after('S.floats.push({x:u.x, y:u.y-26, t:0.7, txt:"⛏️"});', " " + CUE % '"emerge"')
after('function triggerEnrage(u){', " " + CUE % '"enrage"')
after('S.floats.push({x:u.x, y:u.y-38, t:1.3, txt:"💧 +1 ELIXIR"});', " " + CUE % '"pump"')
rep('t.active = true; showBanner("👑 King Tower awake!");', 't.active = true; showBanner("👑 King Tower awake!"); ' + CUE % '"king"')
rep('    u.chargeReady = !!c.charge && !u.chargeUsed && u.chargeDist > 82.5;', '    var wasRdy = u.chargeReady; u.chargeReady = !!c.charge && !u.chargeUsed && u.chargeDist > 82.5; if(u.chargeReady && !wasRdy && !ROLLING && typeof mrSfxCue === "function") mrSfxCue("charge");')
after('        u.rampT = (u.rampT || 0) + dt;', ' if(((u.rampT >= 2 && u.rampT - dt < 2) || (u.rampT >= 4 && u.rampT - dt < 4)) && !ROLLING && typeof mrSfxCue === "function") mrSfxCue("ramp");')

# ---------------------------------------------------------------- 10b. walking (owner approved 12-24): steps follow the distance covered. Looks only: reads the match, never changes it
before('function frameForUnit(u){', """var _stride = {};
function strideOf(u){ /* n = steps taken so far, on = walking right now (held 110 ms so the standing pose never flashes between steps) */
  var now = performance.now(), m = _stride[u.uid]; if(!m || m.key !== u.key || Math.hypot(u.x-m.x, u.y-m.y) > 60) m = _stride[u.uid] = {key:u.key, x:u.x, y:u.y, w:u.walk, n:(u.uid||0)*0.37, t:-1e9, now:now, on:false};
  var stp = Math.hypot(u.x-m.x, u.y-m.y); if(u.walk !== m.w && stp > 0.02) m.t = now;
  m.on = now - m.t < 110; if(m.on) m.n += Math.min(stp / ((DRAW_R[u.key]||13) * 0.73 * Math.sqrt((CARDS[u.key].speed||34)/34)), Math.min(60, now - m.now) * 0.009); /* bigger body = longer stride; at most 9 steps a second */
  m.x = u.x; m.y = u.y; m.w = u.walk; if(stp > 0) m.now = now; return m;
}
""")
i0 = h.index('  if(moved) return 1 + (((Math.floor(u.walk/'); i1 = h.index('\n', i0)
rep(h[i0:i1], '  if(moved) return 1 + Math.floor(strideOf(u).n) % 2;')
rep("  var moved = false;\n  try{ var prevW = _walkCache[u.uid]; if(prevW!==undefined && prevW!==u.walk) moved = true; _walkCache[u.uid] = u.walk; }catch(e){}\n", "  var moved = strideOf(u).on;\n")
rep("prevW = _walkCache[u.uid], moving = prevW !== undefined && prevW !== u.walk;", "moving = strideOf(u).on;")
rep("if(pf >= 0){ try{ _walkCache[u.uid] = u.walk; }catch(e){} return pf; }", "if(pf >= 0) return pf;")
rep("Math.abs(Math.sin(u.walk))*2)", "Math.abs(Math.sin(strideOf(u).n*Math.PI))*2)")

# ---------------------------------------------------------------- 10c. sound on iPhones (owner 12-23 "where's the music"): Safari only lets sound start when the finger lifts, and calls a paused sound "interrupted" after a call or app switch
rep('if(mrCtx.state === "suspended"){ try{ mrCtx.resume(); }catch(e){} }', 'if(mrCtx.state !== "running" && mrCtx.state !== "closed"){ try{ var rsP = mrCtx.resume(); if(rsP && rsP.catch) rsP.catch(function(){}); }catch(e){} }')
before('  document.addEventListener("keydown", function(){ mrAudio(); mrMusicEnsure(); }, false);', '  ["pointerup", "touchend", "click"].forEach(function(ev){ document.addEventListener(ev, function(){ if(!mrSndOn || (mrCtx && mrCtx.state === "running" && mrMusTimer)) return; mrAudio(); mrMusicEnsure(); }, true); });\n')

# ---------------------------------------------------------------- 10d. Ice Wizard casts real frost from his hand (owner 12-23: "actual frost", not a little circle). Looks only: same flight time, damage and slow
before('function frameForUnit(u){', """var _mistDot = null; function mistDot(){ if(_mistDot) return _mistDot; var c = document.createElement("canvas"); c.width = c.height = 48; var g = c.getContext("2d"), r = g.createRadialGradient(24, 24, 0, 24, 24, 24); r.addColorStop(0, "rgba(170,226,255,1)"); r.addColorStop(1, "rgba(150,215,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 48, 48); return _mistDot = c; } /* one soft dot, painted once: 40 slowed units stay cheap to draw */
function frostSpray(view, uid, x0, y0, bx, by, al, seed){ /* a widening breath of cold mist with ice shards flying in it */
  var src = null, i; for(i = 0; i < view.units.length; i++) if(view.units[i].uid === uid){ src = view.units[i]; break; }
  var ux = src ? src.x : x0, uy = src ? src.y : y0, ax = ux + 17, ay = uy - 3; by -= 8; /* the tip of his staff in the hit pose; pictures never turn around */
  var L = Math.hypot(bx-ax, by-ay) || 1, dx = (bx-ax)/L, dy = (by-ay)/L, now = performance.now()/1000, rr = function(n){ var v = Math.sin((seed+1)*12.99 + n*78.23)*43758.5; return v - Math.floor(v); };
  ag.save();
  for(i = 0; i < 16; i++){ var f = (i + 0.5)/16, wd = 3 + Math.min(1, L*f/95)*15, off = (rr(i)*2 - 1)*wd, r = 4 + f*7 + rr(i+40)*3, mx = ax + dx*L*f - dy*off, my = ay + dy*L*f + dx*off;
    var g = ag.createRadialGradient(mx, my, 0, mx, my, r); g.addColorStop(0, "rgba(240,252,255," + (0.8*al).toFixed(2) + ")"); g.addColorStop(0.5, "rgba(150,222,255," + (0.5*al).toFixed(2) + ")"); g.addColorStop(1, "rgba(110,200,255,0)"); ag.fillStyle = g; ag.beginPath(); ag.arc(mx, my, r, 0, 7); ag.fill(); }
  for(i = 0; i < 9; i++){ var sf = Math.min(1, 0.15 + 0.9*((i/9 + now*2.4 + rr(i+9)) % 1)), so = (rr(i+20)*2 - 1)*(3 + sf*13), sl = 5 + rr(i+30)*5, sx = ax + dx*L*sf - dy*so, sy = ay + dy*L*sf + dx*so, sa = Math.atan2(dy, dx) + (rr(i+50) - 0.5)*0.5;
    ag.save(); ag.globalAlpha *= al; ag.translate(sx, sy); ag.rotate(sa); ag.beginPath(); ag.moveTo(sl, 0); ag.lineTo(0, 2.3); ag.lineTo(-sl*0.6, 0); ag.lineTo(0, -2.3); ag.closePath(); ag.fillStyle = "#f4fcff"; ag.fill(); ag.lineWidth = 1; ag.strokeStyle = "#3aa7e8"; ag.stroke(); ag.restore(); }
  var hg = ag.createRadialGradient(ax, ay, 0, ax, ay, 9); hg.addColorStop(0, "rgba(255,255,255," + (0.95*al).toFixed(2) + ")"); hg.addColorStop(1, "rgba(120,210,255,0)"); ag.fillStyle = hg; ag.beginPath(); ag.arc(ax, ay, 9, 0, 7); ag.fill();
  ag.restore();
}
""")
before('S.parts.push({x:pr.x1, y:pr.y1, t:0.3, col: pr.fromKey==="bomber"', 'if(pr.fromKey==="icewizard") S.parts.push({x:pr.x1, y:pr.y1, t:0.3, frost:1, src:pr.srcUid, lineFrom:{x:pr.x0, y:pr.y0}, col:"#8fdcff"}); ')
rep('view.parts.forEach(function(p){ if(p.hit || p.zap) return;', 'view.parts.forEach(function(p){ if(p.hit || p.zap || p.frost) return;')
before('  view.parts.forEach(function(q){ if(!q.zap || !q.lineFrom) return;', '  view.parts.forEach(function(q){ if(q.frost && q.lineFrom) frostSpray(view, q.src, q.lineFrom.x, q.lineFrom.y, q.x, q.y, Math.min(1, q.t*4), q.src||0); }); /* the cold hangs in the air a moment */\n')

# ---------------------------------------------------------------- 10e. Test Mode deck switch (owner 12-23: "it gave me previous cards"): this button returns to the old match with the old cards, so it now says so
rep('window.__mrTestDeckSwitch ? "← Pause" : "Done"', 'window.__mrTestDeckSwitch ? "← Keep old match" : "Done"')

# ---------------------------------------------------------------- 10f. Skeleton Army splits (owner 12-23): dropped near the centre behind the Princess Towers, its left half takes the left lane and its right half the right. Other groups keep the one-lane rule
before('  var hordeU = key === "minionhorde"', '  var splitA = key === "skelarmy" && Math.abs(x - 270) <= 30 && (side === "P" ? y : AH - y) >= 600;\n')
after('if(split3) nu21._lane = i === 0 ? 0 : 1;', ' if(splitA) nu21._lane = off[0] < 0 ? 0 : off[0] > 0 ? 1 : i % 2;')

# ---------------------------------------------------------------- 10g. Barbarian Hut (owner 12-23): the Barbarians it sends stay together, in the lane of the nearest enemy, else the hut's own lane
rep('if(n > 1 && !c.building && !c.spell && spawnOriginY == null){ lane27 = x < 270 ? 0 : x > 270 ? 1 : null;', 'var hutB = key === "barbarians" && spawnOriginY != null; if((n > 1 && !c.building && !c.spell && spawnOriginY == null) || hutB){ lane27 = hutB ? null : x < 270 ? 0 : x > 270 ? 1 : null;')
before('      if(lane27 === null && foeT27 && foeT27[0]', '      if(lane27 === null && hutB && x !== 270) lane27 = x < 270 ? 0 : 1;\n')

# The pair goes for the enemy that set the hut off (nearest ground troop), even one that already got past the hut
before('deployUnit(u.side, c.spawnKey, u.x, u.y, c.spawnCount, 2, u.y) /* BV39 flags-E spawn origin */', 'var hutU = S.uid; ')
after('deployUnit(u.side, c.spawnKey, u.x, u.y, c.spawnCount, 2, u.y) /* BV39 flags-E spawn origin */ /* BV30: spawns centered on spawner, edge clamp only */;', ' if(u.key === "barbhut"){ var hutF = null, hutD = 1e9; S.units.forEach(function(o){ if(o.side === u.side || o.hp <= 0 || o.burrowed || CARDS[o.key].building || !canTarget({key:c.spawnKey}, o)) return; var hd = Math.hypot(o.x-u.x, o.y-u.y) - (o.r||13); if(hd > c.spawnSight + 30) return; if((u.side === "P" ? o.y > RIVER : o.y < RIVER)) hd -= 1000; /* an enemy already on this side of the river comes first (owner 12-24: they ran to two Skeletons across the river while a Mini P.E.K.K.A walked past) */ if(hd < hutD){ hutD = hd; hutF = o; } }); if(hutF) S.units.forEach(function(o){ if(o.uid >= hutU){ o.targetRef = hutF; o._lane = hutF.x < 270 ? 0 : 1; } }); }')

rep('m:myDeck, a:aiDeck, mode:aiDeckMode,', 'm:myDeck, a:aiDeck, mode:aiDeckMode, keep:aiKeep,')
rep('pick==="pool" ? "🎲 Random" :', 'pick==="pool" ? "Bot\'s own" :'); rep('pb.textContent="🎲 Random";', 'pb.textContent="🤖 Bot\'s own";')
# restarting a running match replays the bot deck picked for it
rep('  try{ endMatch("E", "left"); }catch(e){}\n  var eo = $("endOverlay"); if(eo) eo.classList.remove("on");\n  newMatch(null);', '  var onceR = aiOnce; try{ endMatch("E", "left"); }catch(e){}\n  var eo = $("endOverlay"); if(eo) eo.classList.remove("on");\n  if(onceR && aiDeckMode === "pool") aiUse(onceR, false);\n  newMatch(null);')

# ---------------------------------------------------------------- 12. shooters (owner 12-23 / 12-24 "fix everything"): walking after something out of range, a shooter now shoots the nearest enemy troop already in range, also over the river. CHANGES OLD CARDS
if not CARDS_ONLY:
    after("  var cur = (c.building && !c.siege && c.dmg > 0) ? null : u.targetRef; /* BV36 audit generic hold bypass */", """
  if(c.ranged && !c.building && cur && (cur.isTower ? cur.alive : cur.hp > 0 && !cur.burrowed)){
    var curShot = tDist(u, cur) - (cur.r || 13) <= c.range;
    if(curShot && !cur.isTower && acrossRiverBlocked(u, cur) && validTargetFor(u, cur)){ var engS = nearestEngager(u); if(!engS || engS === cur) return cur; } /* keep shooting over the water */
    if(!curShot){ var inS = null, inD = Infinity; for(var si9 = 0; si9 < S.units.length; si9++){ var sv = S.units[si9]; if(sv === cur || sv.side === u.side || sv.hp <= 0 || sv.burrowed || CARDS[sv.key].building || !canTarget(u, sv) || backwardSpawnerLure27(u, sv)) continue; var sd9 = tDist(u, sv) - (sv.r || 13); if(sd9 <= c.range && sd9 < inD){ inD = sd9; inS = sv; } }
      if(inS){ u.targetRef = inS; return inS; } }
  }""")

# ---------------------------------------------------------------- 13. bridge jam (owner "fix everything"): two enemy units that are not after each other and have both stood blocked for 2 s slide past each other. CHANGES OLD CARDS, only in a jam
if not CARDS_ONLY:
    before("  for(var sepI=0; sepI<S.units.length; sepI++){", """  S.units.forEach(function(u){ if(u.passT) u.passT = Math.max(0, u.passT - dt); if(u.hp <= 0 || u.flying || CARDS[u.key].building) return; if(u._jx === undefined || Math.hypot(u.x-u._jx, u.y-u._jy) > 8 || u.atkT > 0 || u.deployT > 0 || u.frozen > 0 || u.stun > 0 || u.burrowed){ u._jx = u.x; u._jy = u.y; u._jt = 0; } else u._jt += dt; }); /* bridge jam watch */
""")
    after("      if(sdd <= 0.01){ sdx = 1; sdy = 0; sdd = 1; }\n      var sMin = Math.max(8, Math.min((sa.r||13) + (sb.r||13) - 3, Math.min((sac.range||15) + (sb.r||13), (sbc.range||15) + (sa.r||13)) - 1));", """
      if(sa.side !== sb.side && !sa.flying && sdd < sMin + 6 && sa.targetRef !== sb && sb.targetRef !== sa && (sa.sideT > 0 && sb.sideT > 0 || (sa._jt||0) >= 0.6 && (sb._jt||0) >= 0.6)) sideStep(sa, sb, sMin);
      if(sa.side !== sb.side && sdd < sMin && sa.targetRef !== sb && sb.targetRef !== sa){ if((sa._jt||0) >= 2 && (sb._jt||0) >= 2){ sa.passT = sb.passT = 0.5; } if(sa.passT > 0 && sb.passT > 0){ sa.passT = Math.max(sa.passT, 0.2); sb.passT = Math.max(sb.passT, 0.2); continue; } }""")

    rep('tgtBand26 && tgtCorr26 && u.targetRef && u.targetRef.key === "princess"){', 'tgtBand26 && tgtCorr26 && u.targetRef && (u.targetRef.key === "princess" || (u._jt||0) >= 2 || u.jamGo > 0)){ if((u._jt||0) >= 2) u.jamGo = 0.6; else u.jamGo = Math.max(0, (u.jamGo||0) - dt);')

    # two melee units in reach of each other on the bridge's edge strip were not allowed to swing and stood still; after 1.5 s stuck they fight
    rep('else if(c.range <= 40 && tgt.key !== "princess" && ((uBand26 && Math.abs(u.x-118) > 23', 'else if(c.range <= 40 && tgt.key !== "princess" && !((u._jt||0) >= 1.5 && uCorr26 && tCorr26 && d <= rng) && ((uBand26 && Math.abs(u.x-118) > 23')
    # owner 12-24: units stuck against each other walk around each other instead of standing or going through (the 2 s slip-through above is only the last resort)
    before("function moveToward(u, tx, ty, dt){", """function sideStep(a, b, need){ /* two enemies stuck head-on, neither fighting the other: they step apart to opposite shoulders of the lane and walk past. sideX = where this unit wants to be across the lane; it lasts while they are close */
  if(Math.abs(a.x - b.x) >= need && !(a.sideT > 0)) return; /* already beside each other */
  var half = (need + 1)/2, mid = (a.x + b.x)/2, s = a.sideT > 0 && b.sideT > 0 ? (a.sideX <= b.sideX ? 1 : -1) : Math.abs(a.x - b.x) > 0.5 ? (a.x < b.x ? 1 : -1) : (a.side === "P" ? 1 : -1);
  if(Math.min(a.y, b.y) < RIVER + 48 && Math.max(a.y, b.y) > RIVER - 48){ var lo = mid < 270 ? 84 : 388, hi = lo + 68; mid = lo + half > hi - half ? (lo + hi)/2 : Math.max(lo + half, Math.min(hi - half, mid)); }
  a.sideX = mid - s*half; b.sideX = mid + s*half; a.sideT = b.sideT = 0.7;
}
""")
    before("  var px27 = u.x, py27 = u.y; /* BV39 flags-E pre-move position", """  if(u.sideT > 0 && !u.flying){ u.sideT = Math.max(0, u.sideT - dt); if(Math.abs(u.x - u.sideX) > 2){ gx = u.sideX; gy = u.y + (gy > u.y ? 1 : -1)*Math.abs(u.x - u.sideX)*0.25; } else { gx = u.sideX; gy = u.y + (gy > u.y ? 40 : -40); } }
""")
# owner 12-24: Baby Dragon looked as if he jumped forward. His hover swung the picture 5 px up and down once a second (drawn speed 0.62x to 1.44x of his real, constant speed). Now 2 px and slower. Picture only
rep('Math.sin(performance.now()/1000*6 + (u.uid||u.x)*1.7)*5)', '(u.key === "babydrag" ? Math.sin(performance.now()/1000*2.6 + (u.uid||u.x)*1.7)*2 : Math.sin(performance.now()/1000*6 + (u.uid||u.x)*1.7)*5))')

# ---------------------------------------------------------------- 15. bot decks (owner: Champion plays a pool of its strongest decks, Challenger its best deck, sometimes a near-equal one, Master leans to the strong ones; Berserker only for Challenger). Win shares from the deck cup, 290 games each
if not CARDS_ONLY:
    before("function effectiveAiDeck(seed){", """var TOP_DECKS = [["hog","rage","minions","minipekka","skelarmy","valkyrie","speargobs","tombstone"],["barbarians","minipekka","wizard","skelarmy","log","lightning","knight","minions"],["hog","log","minions","minipekka","skeletons","darkprince","speargobs","tombstone"],["balloon","giantskel","witch","barbarians","babydrag","tombstone","poison","zap"],["golem","witch","minions","barbarians","musketeer","tombstone","poison","zap"]], TOP_DECK_W = [25,22,21,18,14]; /* .87 .85 .84 .83 .80 */
function topDeck(r){ r *= 100; for(var i = 0; i < TOP_DECKS.length - 1; i++){ r -= TOP_DECK_W[i]; if(r < 0) break; } return TOP_DECKS[i].slice(); }
""")
    before("  var pick = seed != null ? Math.floor(mulberry((seed ^ 0x5eeddec) >>> 0)()", """  if(difficulty === "champ" || difficulty === "master"){ var tdR = seed != null ? mulberry((seed ^ 0x70bdec) >>> 0) : Math.random, tdA = tdR(), tdB = tdR(); if(difficulty === "champ" || tdA < 0.5) return { deck: topDeck(tdB), manual:false }; }
""")
    h, nc = re.subn(r'var CHLG_DECKS *= *\[.*?\]\];?', lambda m: 'var CHLG_DECKS = [["berserker","log","minions","minipekka","skeletons","darkprince","speargobs","tombstone"],["berserker","rage","minions","minipekka","skelarmy","valkyrie","speargobs","tombstone"]];', h, count=1, flags=re.S); assert nc == 1; n_edits += 1
    h, nc = re.subn(r'CHLG_DECK_W *= *\[[^\]]*\]', 'CHLG_DECK_W = [75,25]', h, count=1); assert nc == 1; n_edits += 1

# ---------------------------------------------------------------- 14. spawn impact (owner keeps the shove): one played card moves an enemy 30 px at most in total, as the rule always said; before, every body of a group card added its own shove. CHANGES OLD GROUP CARDS
if not CARDS_ONLY:
    before("        sv.dispT = Math.max(sv.dispT || 0, 0.35);", "        var sh0 = shove0[sv.uid], shD = Math.hypot(sv.x - sh0[0], sv.y - sh0[1]); if(shD > 30){ sv.x = sh0[0] + (sv.x - sh0[0])*30/shD; sv.y = sh0[1] + (sv.y - sh0[1])*30/shD; }\n")
    before("        sv.x = Math.max(14, Math.min(AW - 14, sv.x + Math.cos(sang) * sPush));", "        if(!shove0[sv.uid]) shove0[sv.uid] = [sv.x, sv.y];\n")
    before('  var splitA = key === "skelarmy"', "  var shove0 = {}; /* where each shoved enemy stood before this card */\n")
# the shove (and any online correction) is drawn as a short slide instead of a hop. Picture only
before("function draw(){\n  if(!S){ return; }", """var _slide = {};
function slideView(view){ /* a unit that jumped further than it can walk since the last picture glides there in 0.17 s; positions in the match are untouched */
  var now = performance.now(), any = false, i, u, m, d; for(i = 0; i < view.units.length; i++){ u = view.units[i]; m = _slide[u.uid]; var c = CARDS[u.key];
    if(!m || m.seed !== S.seed || m.key !== u.key || m.mode !== mode || now - m.t > 250){ _slide[u.uid] = {seed:S.seed, key:u.key, mode:mode, x:u.x, y:u.y, t:now, bur:u.burrowed, ox:0, oy:0, t0:-1e9}; continue; }
    d = Math.hypot(u.x - m.x, u.y - m.y); if(d > 3 + (now - m.t)*0.0015*(c.speed||0)*(u.key === "berserker" ? 4.5 : u.chargeReady ? 2.2 : 1)*1.6 && d < 70 && !u.burrowed && !m.bur && Math.abs(u.kbx||0) + Math.abs(u.kby||0) < 1 && !c.building){ var k0 = Math.max(0, 1 - (now - m.t0)/170); m.ox = m.ox*k0*k0 + m.x - u.x; m.oy = m.oy*k0*k0 + m.y - u.y; m.t0 = now; }
    m.x = u.x; m.y = u.y; m.t = now; m.bur = u.burrowed; if(now - m.t0 < 170) any = true; }
  if(!any) return view;
  return Object.assign({}, view, {units: view.units.map(function(u){ var m = _slide[u.uid], k = 1 - (now - m.t0)/170; return k > 0 ? Object.assign({}, u, {x:u.x + m.ox*k*k, y:u.y + m.oy*k*k}) : u; })});
}
""")
before("function draw(){\n  if(!S){ return; }", '''function bankY(key, y){ /* the front building row stands 1 px off the water, so its picture hung over the river and the bridge ends (owner: never on them). Drawn against the bank instead. Picture only: spot, reach and hits are the live ones */
  if(!CARDS[key] || !CARDS[key].building) return y; return y > RIVER && y < RIVER + 40 ? RIVER + 40 : y < RIVER && y > RIVER - 54 ? RIVER - 54 : y;
}
function bankView(view){
  var near = function(u){ return bankY(u.key, u.y) !== u.y; };
  return view.units.some(near) ? Object.assign({}, view, {units: view.units.map(function(u){ return near(u) ? Object.assign({}, u, {y:bankY(u.key, u.y), realY:u.y}) : u; })}) : view;
}
''')
# beams, firing pictures and the tower highlight measure from the real spot, not from the picture
rep('-u.y) <= (CARDS.xbow.range||216)+(u.targetRef.r||13)', '-(u.realY == null ? u.y : u.realY)) <= (CARDS.xbow.range||216)+(u.targetRef.r||13)')
rep('- u.y) <= (CARDS.xbow.range||216) + (xt52.r||13)', '- (u.realY == null ? u.y : u.realY)) <= (CARDS.xbow.range||216) + (xt52.r||13)')
rep('-u.y); if(idist35 >', '-(u.realY == null ? u.y : u.realY)); if(idist35 >')
rep('if(Math.hypot(twx - gx, twy - gy) - (tw2.r || 34) <= c.range)', 'if(Math.hypot(twx - gx, twy - gp.y) - (tw2.r || 34) <= c.range)')
rep('var gp = clampDeploy(aim.x, aim.y, key), gx = gp.x, gy = gp.y;', 'var gp = clampDeploy(aim.x, aim.y, key), gx = gp.x, gy = bankY(key, gp.y);')
rep('  var view = (mode==="guest") ? flipState(S) : S;', '  var view = bankView(slideView((mode==="guest") ? flipState(S) : S));')
# P.E.K.K.A walks (owner 12-24 "why can't you fix pekka's walk"): 7 poses made by the bot chat from her own sheet: stand, step, other step, wind-up, hit, pass, pass
pk7 = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-in-use", "pekka7.webp"), "rb").read()).decode()
h, npk = re.subn(r'(?<![a-z])pekka:\["data:image/webp;base64,[A-Za-z0-9+/=]+"', lambda m: 'pekka:["data:image/webp;base64,' + pk7 + '"', h); assert npk == 1; n_edits += 1
h, npk = re.subn(r'(?<![a-z])pekka:\{n:5,kind:"troop"\}', 'pekka:{n:7,kind:"troop"}', h); assert npk == 1; n_edits += 1
before('  if(moved) return 1 + Math.floor(strideOf(u).n) % 2;', '  if(moved && u.key==="pekka") return [1,5,2,6][Math.floor(strideOf(u).n*2) % 4]; /* step, pass, other step, pass */\n')

# ---------------------------------------------------------------- 15. building rows: exactly the live ones, 435 / 385 against the river, a full tile back (465 / 355) still hits (owner through Muse 12-25). Versions 20 to 26 had moved them; only the picture is kept off the water and the bridge, see bankView
# Laser Bow one tile in from the left and right edge (owner through Muse, 12-25: it stood half outside the arena, with a building in front as a shield it was too strong). Laser Bow only; same for both sides and every way of placing it. CHANGES AN OLD CARD
if not CARDS_ONLY:
    rep('for(var i = 0; i < 18; i++){ var cx = TILE/2 + i * TILE, cy = rows[j];', 'for(var i = (key === "xbow" ? 1 : 0); i < (key === "xbow" ? 17 : 18); i++){ var cx = TILE/2 + i * TILE, cy = rows[j];')
    rep('return { x:tileCenter(x, 17), y:tileRowCenter(y) }; }', 'return { x:key === "xbow" ? Math.max(45, Math.min(495, tileCenter(x, 17))) : tileCenter(x, 17), y:tileRowCenter(y) }; }')
    rep('return { x:tileCenter(best.x, 17), y:tileRowCenter(best.y) }; }', 'return { x:key === "xbow" ? Math.max(45, Math.min(495, tileCenter(best.x, 17))) : tileCenter(best.x, 17), y:tileRowCenter(best.y) }; }')

# Princess Towers start shooting when a troop leaves the bridge on their side (owner 12-24: "it hits it after the bridge", like Clash Royale), and still cover lures in the middle: forward reach 190 (middle of the river) to 166 (their own bank), sideways reach 214 unchanged. CHANGES EVERY MATCH
if not CARDS_ONLY:
    rep('(t.side==="P" ? t.y-tt.y : tt.y-t.y) + 24)) > t.range', '(t.side==="P" ? t.y-tt.y : tt.y-t.y) + 48)) > t.range')
    rep('(t.side==="P" ? t.y-o.y : o.y-t.y) <= 190); /* BV40-princess forward cap */', '(t.side==="P" ? t.y-o.y : o.y-t.y) <= 166); /* forward cap: her own river bank */')
    # Owner 12-25: a Witch at the end of the bridge was not shot, and a Hog lured to the middle drew only one Princess. Forward 166 to 178 (first hit just off the bridge, not on it), sideways reach 214 to 245 (232 still left one front spot with one tower; 7.5 tiles plus the troop, as in Clash Royale). CHANGES EVERY MATCH
    rep('o.y-t.y) <= 166); /* forward cap: her own river bank */', 'o.y-t.y) <= 178); /* forward cap: the end of the bridge */')
    rep('(t.side==="P" ? t.y-tt.y : tt.y-t.y) + 48)) > t.range', '(t.side==="P" ? t.y-tt.y : tt.y-t.y) + 67)) > t.range')
    for _l in ("L", "R"): rep('id:side+"%s", side:side, isTower:true, x:%d, y:yP, hp:2534, max:2534, r:34, king:false, dmg:109, range:214' % (_l, 118 if _l == "L" else 422), 'id:side+"%s", side:side, isTower:true, x:%d, y:yP, hp:2534, max:2534, r:34, king:false, dmg:109, range:245' % (_l, 118 if _l == "L" else 422))

    rep('ag.rect(0, rt.side==="P" ? 410 : 0, 540, 410);', 'ag.rect(0, rt.side==="P" ? 422 : 0, 540, 398);')
# Giant Skeleton (owner 12-24: "should not be fast"): walks like Musketeer, 27, was 34, quicker than the Knight
    gsk = re.search(r'\n  giantskel:\{name:[^\n]*', h).group(0); rep(gsk, gsk.replace("speed:34", "speed:27"))
# He whacks people on the head with the bomb (owner 12-24). Bomb goes up before the hit, comes down over the front as the damage lands, then he straightens up. Picture only
before('  if(u.key==="giantskel" && ph>=0) return ph<0.5 ? 3 : 4;', '  if(u.key==="giantskel"){ var gw = whackOf(u); if(gw) return gw.frame; }\n')
before('function frameForUnit(u){', """var _whk = {};
function whackOf(u){ /* null = not hitting; k = how far the bomb has come over: 0 upright, below 0 leaning back, 1 on the head */
  if(u.key !== "giantskel" || u.deployT > 0 || u.frozen > 0 || u.stun > 0) return null; var t = u.targetRef, left = !!t && t.x < u.x - 4, ty = t ? ((typeof mode !== "undefined" && mode === "guest") ? AH - t.y : t.y) : u.y, hx = t ? t.x : u.x + 26, hy = t ? ty - (t.isTower ? 34 : (DRAW_R[t.key]||13)*1.25) : u.y - 10;
  var now = performance.now(), wm = _whk[u.uid] || (_whk[u.uid] = {up:-1e9, hit:-1e9, fast:false}), T0 = 0.5;
  if(u.atkT > 0 && u.atkDur > 0){ var q = 1 - u.atkT/u.atkDur, kk; if(now - wm.hit > 60) wm.fast = now - wm.up > 200; wm.hit = now; /* a new hit: was the bomb already up? */
    if(wm.fast && q < 0.4){ kk = q < 0.18 ? -0.22*(q/0.18) : -0.22 + 1.22*Math.pow((q - 0.18)/0.22, 2); return {frame:4, k:kk, left:left, hit:-1, hx:hx, hy:hy}; } /* somebody dropped right on him: a very quick lift and smack */
    var q0 = wm.fast ? 0.7 : 0.45; return {frame:4, k:q < q0 ? 1 - 0.12*Math.sin(q/q0*Math.PI) : 1 - (q - q0)/(1 - q0), left:left, hit:wm.fast ? (q - 0.4)*1.2 : q, hx:hx, hy:hy}; }
  if(!t || (t.isTower ? !t.alive : !(t.hp > 0)) || t.burrowed) return null;
  var gap = Math.hypot(t.x - u.x, ty - u.y) - CARDS.giantskel.range - (t.r||13), near = Math.max(0, gap)/(CARDS.giantskel.speed*1.5 + (!t.isTower && t.targetRef && t.targetRef.uid === u.uid && Math.hypot(t._pvx||0, t._pvy||0) > 0.05 ? (CARDS[t.key].speed||0)*1.5 : 0)), left9 = Math.max(u.cd||0, near); /* seconds until the hit: his timer or his last steps, whichever is longer */
  if(left9 >= T0) return null; if(gap <= 0 && !(u.cd > 0) && now - wm.up > 200) return null; /* already in reach with no swing coming, or somebody dropped on him: the quick version shows with the hit */
  var w = 1 - left9/T0; if(w > 0.35 && left9 > 0) wm.up = now; return {frame:4, k:w < 0.7 ? -0.28*Math.sin(w/0.7*Math.PI/2) : -0.28 + 1.28*Math.pow((w - 0.7)/0.3, 2), left:left, hit:-1, hx:hx, hy:hy};
}
""")
after('ag.translate(drawXU, cyU+jy+ly+recY);', ' var whk = u.key==="giantskel" ? whackOf(u) : null; if(whk){ if(whk.left) ag.scale(-1, 1); var whA = 0.85, whG = Math.max(0, whk.k), whX = hU*0.9*(0.12*Math.cos(whA) + 0.74*Math.sin(whA)), whY = hU*0.9*(0.12*Math.sin(whA) - 0.74*Math.cos(whA)), whDx = Math.max(-34, Math.min(20, Math.abs(whk.hx - drawXU) - whX)), whDy = Math.max(-26, Math.min(26, whk.hy - (cyU + hU*0.5) - whY)); /* the bomb ends on the head of the target */ ag.translate(whDx*whG, hU*0.5 + whDy*whG); ag.rotate(whk.k*whA); ag.translate(0, -hU*0.5); } if(u.key==="giantskel"){ var gsS = [0.92, 1.08, 1.06, 0.87, 0.90][frameForUnit(u)] || 1; ag.translate(0, hU*0.5); ag.scale(gsS, gsS); ag.translate(0, -hU*0.5); } /* his sheet draws the walk smaller than the other poses (hat 130 wide against 155 to 165): same size in every pose now */')
before('  view.floats.forEach(function(f){ ag.fillStyle="#fff";', """  view.units.forEach(function(u){ var w = whackOf(u); if(!w || w.hit < 0 || w.hit > 0.7) return; var sx = w.hx, sy = w.hy - 6, a = 1 - w.hit/0.7, r = 9 + w.hit*20; /* BONK star where the bomb lands */
    ag.save(); ag.globalAlpha = a; ag.translate(sx, sy); ag.beginPath(); for(var i = 0; i < 16; i++){ var q = i*Math.PI/8, R = i % 2 ? r*0.5 : r; ag[i ? "lineTo" : "moveTo"](Math.cos(q)*R, Math.sin(q)*R); } ag.closePath(); ag.fillStyle = "#ffe14d"; ag.fill(); ag.lineWidth = 2; ag.strokeStyle = "#c8640a"; ag.stroke(); ag.restore(); });
""")
# Giant Skeleton drops his bomb when he dies (owner 12-24): it slips out of his hands, thuds and bounces while he topples over backwards. Picture only: the bomb, its 3 s fuse and its spot are the game's own
before('function frameForUnit(u){', """var _skNoBomb = null;
function skelNoBomb(){ /* his arms-up picture with the bomb taken out of his hands: the dark ball and the spark go, the bones and gloves stay */
  if(_skNoBomb) return _skNoBomb; var sp = spriteFor("giantskel", 4); if(!sp || sp.b[1] !== 0) return null; var im = sp.im, w = im.naturalWidth || im.width, h = im.naturalHeight || im.height, c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d"); g.drawImage(im, 0, 0);
  try{ var d = g.getImageData(0, 0, w, h), p = d.data; for(var y = 0; y < h*0.40; y++) for(var x = Math.floor(w*0.25); x < w; x++){ var i = (y*w + x)*4, r = p[i], gr = p[i+1], b = p[i+2], dx = x/w - 0.685, dy = y/h - 0.21, mxc = Math.max(r, gr, b), dark = (mxc < 160 || p[i+3] < 200) && mxc - Math.min(r, gr, b) < 40; if((dark && Math.hypot(dx*w, dy*h) < h*0.185) || (y < h*0.125 && x < w*0.72)) p[i+3] = 0; } g.putImageData(d, 0, 0); }catch(e){ return null; }
  return _skNoBomb = c; }
function skelBombLift(t){ /* how the dropped bomb moves, by its own fuse clock: [sideways, height above its spot, turn] */
  if(t < 0.28) return [9 + Math.sin(t*55)*2.5, 58, Math.sin(t*50)*0.2]; if(t < 0.52){ var f = (t - 0.28)/0.24; return [9 - 9*f, 58*(1 - f*f), f*1.6]; }
  if(t < 0.76){ var b1 = (t - 0.52)/0.24; return [Math.sin(b1*Math.PI)*4, 15*Math.sin(b1*Math.PI), 1.6 + b1*0.8]; } if(t < 0.92){ var b2 = (t - 0.76)/0.16; return [0, 5*Math.sin(b2*Math.PI), 2.4]; } return [0, 0, 0]; }
function drawSkelDeath(g, ms){ var im = skelNoBomb(); if(!im) return false; var ds = DRAW_R.giantskel*1.5, h = 2.73*ds, w = h*im.width/im.height; if(w > 3.6*ds){ w = 3.6*ds; h = w*im.height/im.width; } h *= 0.9; w *= 0.9;
  var t = ms/1000, fall = Math.max(0, (t - 0.5)/0.55); fall = fall*fall; ag.save(); ag.globalAlpha = 1 - Math.max(0, Math.min(1, (t - 0.95)/0.3)); ag.translate(g.x - 2 + (t < 0.5 ? Math.sin(t*50)*2 : 0), g.y + ds*0.72 - 14); ag.rotate(-0.10 - Math.min(1, fall)*1.35); ag.drawImage(im, -w/2, -h, w, h); ag.restore(); return true; }
""")
rep('return nowGh - g.t0 < 450; });', 'return nowGh - g.t0 < (g.key === "giantskel" ? 1250 : 450); });')
after('    _ghostState.ghosts.forEach(function(g){\n      try{', ' if(g.key === "giantskel" && drawSkelDeath(g, nowGh - g.t0)) return; if(nowGh - g.t0 >= 450) return;')
rep('      var dbR = 13*dbPulse;\n      ag.save();', """      var dbR = 13*dbPulse;
      var dbL = db.dmg === CARDS.giantskel.deathBomb && db.t < 0.92 ? skelBombLift(db.t) : null; ag.save();
      if(dbL){ var dbG = Math.max(0.4, 1 - dbL[1]/90); if(db.t > 0.52 && db.t < 0.8){ var dst = (db.t - 0.52)/0.28; ag.fillStyle = "rgba(214,200,165," + (0.6*(1 - dst)).toFixed(2) + ")"; for(var dq = 0; dq < 7; dq++){ var dqa = dq*0.9; ag.beginPath(); ag.arc(db.x + Math.cos(dqa)*(10 + 22*dst), db.y + 9 + Math.sin(dqa)*(4 + 8*dst), 5 + 5*dst, 0, 7); ag.fill(); } }
        ag.fillStyle = "rgba(0,0,0,0.22)"; ag.beginPath(); ag.ellipse(db.x + dbL[0], db.y + 8, 14*dbG, 6*dbG, 0, 0, 7); ag.fill(); ag.strokeStyle = "rgba(255,90,46,0.95)"; ag.lineWidth = 3; ag.beginPath(); ag.arc(db.x, db.y, 19, -Math.PI/2, -Math.PI/2 + dbRem*Math.PI*2); ag.stroke(); /* the countdown shows from the first moment, where it will blow */ ag.translate(db.x + dbL[0], db.y - dbL[1]); ag.rotate(dbL[2]);
        ag.fillStyle = "#14161a"; ag.beginPath(); ag.arc(0, 0, 13, 0, 7); ag.fill(); ag.fillStyle = "rgba(255,255,255,0.4)"; ag.beginPath(); ag.arc(-4, -4, 3, 0, 7); ag.fill(); ag.strokeStyle = "#ffb020"; ag.lineWidth = 2; ag.beginPath(); ag.moveTo(3, -11); ag.lineTo(6, -16); ag.stroke(); ag.fillStyle = "#fff3b0"; ag.beginPath(); ag.arc(6.5, -17, 3 + Math.random()*1.5, 0, 7); ag.fill(); ag.restore(); return; }""")
# Copy this match (owner 12-24): next to the report that goes to Muse, in the pause menu and on the end screen. The text replays the match exactly (cards/tests/replay-copied.js)
before("function mrReportSend(reportBtnEl, opts){", """function mrMatchText(){ if(!S || !S.inputLog || !S.inputLog.length) return null; return JSON.stringify({ v:(window.MR_BUILD_TAG || "BV" + BUILD_VER), seed:S.seed, tick:S.tick, over:!!S.over, hash:stateHash(), mode:mode, diff:difficulty, level:botLevel, deckP:S.handP.concat(S.queueP).sort(), my:myDeck, bot:S.enemyDeck, man:!!S.botManual, in:S.inputLog.map(function(i){ return [i.tick, i.side, i.hand, i.x, i.y]; }) }); }
function mrCopyMatch(b){
  var t = mrMatchText(), name = "📋 Copy match"; if(!t){ b.textContent = "Nothing to copy yet: play a card first"; return; }
  var ok = function(){ b.textContent = "✅ Copied. Paste it in a chat"; setTimeout(function(){ b.textContent = name; }, 4000); };
  var box = function(){ var a = $(b.id + "T"); if(!a){ a = document.createElement("textarea"); a.id = b.id + "T"; a.readOnly = true; a.style.cssText = "width:100%;height:70px;margin-top:6px;font-size:11px;box-sizing:border-box"; b.after(a); } a.value = t; a.focus(); a.select(); a.setSelectionRange(0, t.length); var y = false; try{ y = document.execCommand("copy"); }catch(e){} if(y) ok(); else b.textContent = "Press and hold the box, then Copy"; };
  if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, box); else box();
}
[["pauseReportBtn", "copyMatchP"], ["reportBtn", "copyMatchE"]].forEach(function(p){ var o = $(p[0]); if(!o || $(p[1])) return; var b = document.createElement("button"); b.type = "button"; b.id = p[1]; b.className = o.className; b.style.cssText = o.style.cssText; b.textContent = "📋 Copy match"; o.after(b); b.addEventListener("click", function(){ mrCopyMatch(b); }); });
""")

# ---------------------------------------------------------------- 11. pocket (owner 12-23: slightly too close to the King)
# The far edge is 270 (mirror 550): just outside the King's reach (King y 108, reach 140 + troop radius 13 = 261). Was 225, or 260 with both Princesses down.
if not CARDS_ONLY:
    # Valkyrie (owner 12-23): spin easier to see and reaches all the way round; slightly less health and damage
    rep('valkyrie: {name:"Valkyrie", cost:4, hp:1571, dmg:221, range:15, atkSpd:1.5, speed:34, sight:130, rarity:"rare", splash:30, desc:"Spinning splash"}', 'valkyrie: {name:"Valkyrie", cost:4, hp:1540, dmg:213, range:15, atkSpd:1.5, speed:34, sight:130, rarity:"rare", splash:36, desc:"Spins in a full circle, hitting everything around her"}')
    # Speeds (owner 12-23): Skeletons quicker (Skeleton Army, Tombstone and Witch raise the same Skeletons), Knight slightly slower, Musketeer slower still (his second look, same evening)
    for k, sp in (("knight", 31), ("musketeer", 27), ("threemusk", 27), ("skeletons", 40), ("skelarmy", 40)):
        row = re.search(r'\n  ' + k + r': *\{name:[^\n]*', h).group(0); rep(row, row.replace("speed:34", "speed:%d" % sp))
    rep(' ? 260 : 225', ' ? 270 : 270', 6)
    rep(' ? 560 : 595', ' ? 550 : 550', 5)

# Barbarian Hut: the pair keeps the enemy that set the hut off a little further than normal sight, or the far one of the two turned round into the other lane (owner's match 12-24). New card only
rep("dc - (cur.r || 13) <= c.sight + 46)", 'dc - (cur.r || 13) <= c.sight + (u.key === "barbarians" && u._spawnY != null && (u.side === "P" ? cur.y > RIVER : cur.y < RIVER) ? 90 : 46))')

# Group cards dropped in the middle (owner 12-25): "if you have a bunch of units on one side, why would they shift and go on another side?" They all took ONE lane: that of the nearest enemy, else left. Now everybody takes the side he lands on; one standing on the exact centre line evens the two groups out. Spawned troops (Witch, huts, Tombstone) keep their own rules. CHANGES OLD GROUP CARDS
if not CARDS_ONLY:
    after('resolveFootprintOverlap(nu21); sx2 = nu21.x; sy2 = nu21.y;', """
    if(n > 1 && !c.building && !c.spell && spawnOriginY == null){ if(i === 0) var ownG = []; ownG.push(nu21); if(i === n - 1){ var ownL = 0, ownR = 0, ownC = [];
      ownG.forEach(function(q){ if(q.x < 267){ q._lane = 0; ownL++; } else if(q.x > 273){ q._lane = 1; ownR++; } else ownC.push(q); });
      ownC.forEach(function(q){ q._lane = ownL < ownR ? 0 : ownR < ownL ? 1 : lane27; if(q._lane === 0) ownL++; else ownR++; }); } }""")

# Berserker before she rages: 8% slower, 90.6 px a second, was 98.7 (first 88.8, then "the smallest tiny bump") (owner through Muse 12-25: "it runs too fast when it's not in enraged mode ... doesn't feel like enough to react to"; the 10% is Muse's suggestion). Enraged speed, dash, health and damage unchanged. CHANGES AN OLD CARD
if not CARDS_ONLY:
    rep('(u.enraged ? 1.2381 : 0.94)', '(u.enraged ? 1.2381 : 0.863)')

# Berserker: every slap pushes (owner through Muse 12-25: "it hits it but it doesn't actually knock it back"). A victim still spinning from the last launch got damage and no push; heavy troops moved 0.6 px. Now a spinning one is pushed too, never faster than 35 px/s, the speed above which a troop cannot swing, and nobody less than 1.3 px a slap. CHANGES AN OLD CARD
if not CARDS_ONLY:
    rep('else if(o.hp>0 && !CARDS[o.key].building && (o.spinT||0) <= 0.15){', 'else if(o.hp>0 && !CARDS[o.key].building){')
    rep('skv40=100*mf85(MASS[o.key]||3);', 'skv40=Math.max(18, 100*mf85(MASS[o.key]||3)); if((o.spinT||0) > 0.15) skv40 = Math.min(skv40*0.6, Math.max(0, 34 - Math.hypot(o.kbx||0, o.kby||0))/1.2);')

# Pushing from behind (owner 12-25: "put a prince behind a P.E.K.K.A ... it's stuck behind it, and it's a push like Clash Royale"). Worked until BV25. BV27 let the stay-behind rule hold a friend back by 1.2 px a tick at most; a charging Prince walks 2.3, so he slid through her. Now it holds back as much as he walks, never more. And the one in front gains visibly: up to 0.375 x rear mass / front mass, 25% at most (Prince behind P.E.K.K.A 12.5%, was 4%). Good placement matters (owner 12-25): within 13 px of the line he falls in line; further out he runs past (first 15; owner later: "a little bit too easy now"). CHANGES EVERY PUSH
if not CARDS_ONLY:
    rep('var back26=along26 + sMin*0.85;', 'var back26=Math.max(0, along26 + sMin*0.85);')
    rep('var backStep26=Math.min(back26,1.2);', 'var backStep26=Math.min(back26, Math.max(1.2, pvR26));')
    rep('if(along26 > -sMin*0.85 && along26 < sMin*0.5 && lat26 <= (front26.r||13)){', 'if(along26 > -sMin*(lat26 > 6 ? 1.05 : 0.85) && along26 < sMin*0.5 && lat26 <= Math.min(front26.r||13, 13)){ if(lat26 > 0.05){ var sd26 = relx26*mdy26 - rely26*mdx26, in26 = Math.min(lat26, 1)*(sd26 > 0 ? -1 : 1); rear26.x += mdy26*in26; rear26.y -= mdx26*in26; } /* roughly behind counts as behind: he falls in line */')
    rep('var boost26=Math.min(back26, Math.max(0, pvF26*pushCapFrac26(MASS[rear26.key]||3,MASS[front26.key]||3) + 0.001 - front26._fbAmt));', 'var boost26=Math.min(back26, Math.max(0, pvF26*Math.min(0.25, 0.375*(MASS[rear26.key]||3)/(MASS[front26.key]||3)) + 0.001 - front26._fbAmt));')

# Goblin Hut: its Spear Goblins go for the enemy that set the hut off, one on the hut's side of the river first, like the Barbarian Hut (owner's match 12-25: a Mini P.E.K.K.A stood in range in the right lane for 8 s while three Spear Goblins walked off to the left tower). New card only
rep('if(u.key === "barbhut"){ var hutF = null', 'if(u.key === "barbhut" || u.key === "goblinhut"){ var hutF = null')
rep('c.sight + (u.key === "barbarians" && u._spawnY != null', 'c.sight + ((u.key === "barbarians" || u.key === "speargobs") && u._spawnY != null')

# Knocked troops still fight (owner 12-25: "unless it knocks it out of range, units still can hit ... knocks Pekka back, Pekka swings its sword"). A launched or sliding troop had its attack clock stopped and its swing cancelled: his Prince lost 0.8 s that way with the Berserker in reach all the time. Now the clock runs on, and a swing that is due lands if somebody is still in reach; it cannot walk or choose while flying. The Berserker herself keeps the old rule (she used to land 2 or 3 hits while being thrown). CHANGES EVERY KNOCKBACK
if not CARDS_ONLY:
    rep('if((u.spinT||0) > 0 || Math.hypot(u.kbx||0, u.kby||0) > 35){ u.atkT = 0; return; }', 'var airK = false; if((u.spinT||0) > 0 || Math.hypot(u.kbx||0, u.kby||0) > 35){ if(u.key === "berserker" || CARDS[u.key].building){ u.atkT = 0; return; } u.cd -= dt * atkPace(u); if(u.cd > 0) return; airK = true; }')
    rep('    u.cd -= dt * atkPace(u);\n    if(u.firstT>0) u.firstT -= dt;', '    if(!airK) u.cd -= dt * atkPace(u);\n    if(u.firstT>0) u.firstT -= dt;')
    after('if(Math.abs(u.x - 118) > 40 && Math.abs(u.x - 422) > 40) riverBlock = true;\n    }', '\n    if(airK && (riverBlock || d > rng)){ return; } /* knocked out of reach: nothing to hit */')
    rep('v.targetRef = null; v.pushedT = 0.45; v.pendingHit = null;', 'v.targetRef = null; v.pushedT = 0.45; if(v.key === "berserker") v.pendingHit = null;')
    rep('if(pt2 && !(u.spinT>0) && Math.hypot(u.kbx||0,u.kby||0) <= 35 && !(u.stun>0) && !(u.frozen>0) && Math.hypot(pt2.x-u.x, pt2.y-u.y) <= CARDS[u.key].range + (pt2.r || 13) + 52){', 'var airP = (u.spinT||0) > 0 || Math.hypot(u.kbx||0,u.kby||0) > 35; if(pt2 && (!(u.stun>0) || u.pushedT > 0) && !(u.frozen>0) && Math.hypot(pt2.x-u.x, pt2.y-u.y) <= CARDS[u.key].range + (pt2.r || 13) + (airP ? 12 : 52)){')

# Berserker's big knock (owner through Muse 12-25: usually it should "push it back", "every three times twirl in a circle", and neither "should make it invulnerable to getting hit unless it gets knocked out of range"). Every big knock is now a straight push away from her, without the random sideways hop and without stun; every third one on the same victim also twirls, picture only. Same rhythm (0.7 s small, 1.4 s big troops). Troops of mass 4 to 6 fly 1.5 times as far. CHANGES AN OLD CARD
if not CARDS_ONLY:
    rep('var p = power * 3.6 * mfF;', 'v.bonkN = (v.bonkN||0) + 1; var p = power * 3.6 * mfF * ((MASS[v.key]||3) >= 4 && (MASS[v.key]||3) <= 6 ? 1.5 : 1);')
    rep('kx:(dx/dd)*p + (sRand()*54 - 27),', 'kx:(dx/dd)*p, twirl:v.bonkN % 3 === 0,')
    rep('  v.spinT = 0.55;\n  v.stun = Math.max(v.stun||0, fq.stun);\n', '  if(fq.twirl) v.spinT = 0.55; /* picture only */\n')
    rep('var airK = false; if((u.spinT||0) > 0 || Math.hypot(u.kbx||0, u.kby||0) > 35){', 'var airK = false; if(Math.hypot(u.kbx||0, u.kby||0) > 35){')
    rep('var airP = (u.spinT||0) > 0 || Math.hypot(u.kbx||0,u.kby||0) > 35;', 'var airP = Math.hypot(u.kbx||0,u.kby||0) > 35;')
    rep('  if((v.spinT||0) > 0.15) return false;\n', '')
    rep(' if((o.spinT||0) > 0.15) skv40 = Math.min(skv40*0.6, Math.max(0, 34 - Math.hypot(o.kbx||0, o.kby||0))/1.2);', ' if(Math.hypot(o.kbx||0, o.kby||0) > 20) skv40 = Math.min(skv40, Math.max(0, 34 - Math.hypot(o.kbx||0, o.kby||0))/1.2);')

# ---------------------------------------------------------------- Menu that fits every screen (owner 12-25: "kind of annoying and not fit for screens"). It covers the whole screen instead of only the arena, buttons sit two to a row, and the report opens as its own small page. Layout only
before('#endOverlay{position:absolute;inset:0;display:none;', """#pauseOverlay,#restartOverlay,#dcOverlay{position:fixed;z-index:45;overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y;padding:10px}
#restartOverlay{z-index:46}
body.battling #menuBtn{position:relative;z-index:46}
#pauseOverlay .box{display:flex;flex-wrap:wrap;gap:8px;max-width:360px;padding:14px;max-height:none}
#pauseOverlay h2,#pauseOverlay #pauseSub{flex:1 1 100%;margin:0}
#pauseOverlay #pauseSub:empty{display:none}
#pauseOverlay .box > .btn{flex:1 1 40%;width:auto;min-width:0;margin:0;padding:10px 6px;font-size:.92rem;order:2}
#pauseOverlay #pauseResumeBtn,#pauseOverlay #pauseDeckBtn{flex-basis:100%;order:1}
#pauseOverlay #pauseReportBtn,#pauseOverlay #copyMatchP{order:3}
#pauseOverlay .box > textarea{flex:1 1 100%;order:3}
#pauseReportPanel{flex:1 1 100%;order:4;margin:0!important}
#pauseOverlay .mrAud{flex:1 1 100%;order:5;margin:0;padding-top:6px}
#pauseOverlay .mrAudRow{margin:4px 0}
#pauseReportPanel h3{margin:0;font-size:1.2rem}
#pauseReportPanel .two{display:flex;gap:8px;margin-top:8px}
#pauseReportPanel .two .btn{flex:1 1 0;width:auto!important;min-width:0;margin:0;padding:10px 4px!important;white-space:nowrap}
#pauseReportNote,#reportNote{font-size:16px!important} /* under 16px an iPhone zooms the page in when the box is tapped */
#pauseOverlay .box.rep{align-self:start;margin-top:46px}
#pauseOverlay .box.rep > *:not(#pauseReportPanel){display:none!important}
@media(max-height:520px){
#pauseOverlay .box{max-width:600px;gap:6px;padding:10px 14px}
#pauseOverlay h2{font-size:1.1rem;flex:0 0 auto} #pauseOverlay #pauseSub{flex:1 1 0;text-align:left;align-self:center;font-size:.8rem}
#pauseOverlay .box > .btn{flex-basis:22%;padding:8px 4px}
#pauseOverlay .mrAud{display:flex;gap:12px;align-items:center} #pauseOverlay .mrAudRow{flex:1 1 0;min-width:0} #pauseOverlay .mrAudRow input{min-width:0} #pauseOverlay .mrAudRow span{flex:0 0 auto} #pauseOverlay .mrAudMute{flex:0 0 130px;width:auto;margin:0;padding:8px 4px}
#pauseOverlay .box.rep{margin-top:0}
body #endOverlay{position:fixed;z-index:45;padding:8px} body #endOverlay .box{display:flex;flex-wrap:wrap;gap:6px;max-width:600px;padding:10px 14px} body #endOverlay h2,body #endOverlay p,body #mrEndBlock,body #endOverlay .box > .btn,body #reportPanel{flex:1 1 100%;margin:0} body #endOverlay h2{font-size:1.2rem} body #endOverlay .box > .row{flex:1 1 30%;margin:0} body #endOverlay .btn{padding:8px 6px}
}
""")
rep('🐞 Share replay / bug report</button><div id="pauseReportPanel" style="display:none;margin-top:6px"><p ', '🐞 Report a bug</button><div id="pauseReportPanel" style="display:none;margin-top:6px"><h3>🐞 Send a report</h3><p ')
rep('opacity:.85"></p><div style="display:flex;gap:8px;justify-content:center"><button class="btn ghost" id="pauseReportBugBtn"', 'opacity:.85"></p><div class="two"><button class="btn ghost" id="pauseReportBugBtn"')
rep('<button class="btn gold" id="pauseReportContinueBtn" type="button">Send &amp; continue</button><button class="btn" id="pauseReportQuitBtn" type="button">Send &amp; quit</button><button class="btn ghost" id="pauseReportCancelBtn" type="button">Cancel</button>', '<div class="two"><button class="btn gold" id="pauseReportContinueBtn" type="button">Send &amp; play on</button><button class="btn" id="pauseReportQuitBtn" type="button">Send &amp; quit</button></div><div class="two"><button class="btn ghost" id="pauseReportCancelBtn" type="button">← Back</button></div>')
before('function mrMidReportOpen(){', 'function mrMidRepShow(on){ var p = $("pauseReportPanel"); if(!p) return; p.style.display = on ? "block" : "none"; p.parentNode.classList.toggle("rep", !!on); var o = $("pauseOverlay"); if(o) o.scrollTop = 0; }\n')
rep('  var p = $("pauseReportPanel"); if(p) p.style.display = "block";\n', '  mrMidRepShow(true);\n')
rep('"Shares replay up to now (tick " + S.tick + ", " + window.__midReportSlot.inputs.length + " inputs)."', '"The match so far is sent along with your note."')
rep('if(n) n.value = ""; if(n) setTimeout(function(){ try{ n.focus(); n.scrollIntoView({block:"center"}); }catch(e){} }, 50);', 'if(n) n.value = ""; /* the keyboard opens when the player taps the box, not by itself */')
rep('  window.__midReportSlot = null;\n  var p = $("pauseReportPanel"); if(p) p.style.display = "none";\n', '  window.__midReportSlot = null;\n  mrMidRepShow(false);\n')
rep('var p = $("pauseReportPanel"); if(p && p.style.display === "block") p.style.display = "none"; else mrMidReportOpen();', 'mrMidReportOpen();')
rep('prxb.addEventListener("click", function(){ var p = $("pauseReportPanel"); if(p) p.style.display = "none"; });', 'prxb.addEventListener("click", function(){ mrMidRepShow(false); });')
rep('  if(!S || S.over || mrPause.on) return;\n  window.__mrMenuOpen = true;\n', '  if(!S || S.over || mrPause.on) return;\n  window.__mrMenuOpen = true; mrMidRepShow(false);\n')

# A report sent during a match finishes in the background: it must not lock the Send button, close the page the player has open by then, or throw him into his mail app while he plays. It stays saved on the device and is sent again by itself
rep('  function finish(sentLabel){\n', '  function finish(sentLabel){\n    if(opts.slot){ if(reportBtnEl){ reportBtnEl.textContent = sentLabel === "Reported" ? "🐞 Saved, sends later" : "✅ Report sent"; setTimeout(function(){ reportBtnEl.textContent = "🐞 Report a bug"; }, 6000); } return; }\n')
rep('  if(sdBtn){ sdBtn.disabled = true; sdBtn.textContent = "Sending…"; }\n', '  if(sdBtn && !opts.slot){ sdBtn.disabled = true; sdBtn.textContent = "Sending…"; }\n')
rep('      else mailtoFallback();\n', '      else if(opts.slot) finish("Reported"); else mailtoFallback();\n')

# Two ways to stand still for good, found by the 12-25 audit. (1) A raging Berserker may cross water anywhere, but the "no hitting across the river off a bridge" rule still held her: she stood at the water beside a building and never hit it. (2) A troop between the arena wall, the river and a building had no way out: after two failed side steps it now walks back first. CHANGES EVERY TROOP, only in that corner
if not CARDS_ONLY:
    rep('if(!u.flying && !c.jump && c.range <= 40 && (u.y < RIVER) !== (tgt.y < RIVER)){', 'if(!u.flying && !c.jump && !(u.key === "berserker" && u.enraged) && c.range <= 40 && (u.y < RIVER) !== (tgt.y < RIVER)){')
    rep('        u.detourT = 0.55;\n      }\n', '        u.detourT = 0.55;\n        if(u._unstickN > 2 && !u.flying && (u.x < 60 || u.x > AW - 60) && Math.abs(u.y - RIVER) < 60){ u.detourX = u.x; u.detourY = u.y + (u.y > RIVER ? 58 : -58); u.detourT = Math.min(2.5, 58/Math.max(20, c.speed*1.3)); }\n      }\n')

# Hut troops: first target is somebody in the hut's range, after that they use their own eyesight. A version that kept them on anybody in the hut's range was built and taken out again (owner 12-25: "you shouldn't have it run after something if it's not in the eyesight")

# The "Fullscreen on" hint lay over the top buttons for 4 s and swallowed the taps. Taps go through it now, and any tap or swipe still makes it go away
rep('opacity:0;transition:opacity .45s ease;max-width:92vw;text-align:center;touch-action:none;";', 'opacity:0;transition:opacity .45s ease;max-width:92vw;text-align:center;pointer-events:none;";')
rep('  t.addEventListener("pointerup", function(){ if(sxT !== null) dismiss(); });\n', '  setTimeout(function(){ document.addEventListener("pointerdown", dismiss, { once:true, capture:true }); }, 700);\n')

# Owner 12-25: "slightly reduce giant skeleton health", "slightly reduce tombstone skeleton spawn rate", and the P.E.K.K.A "had to walk too closely ... its sword is bigger than that": her body (21) was bigger than her reach (16), so she only hit once the bodies overlapped. Reach 24, the same gap as the Knight's (26 made her beat a calm Berserker 8 of 8 instead of 0 of 8)
if not CARDS_ONLY:
    rep('hp:3193, dmg:276, range:16', 'hp:3000, dmg:276, range:16')
    rep('spawnCount:2, spawnCd:3.5, spawnFirst:0.05', 'spawnCount:2, spawnCd:3.8, spawnFirst:0.05')
    rep('rises 2 Skeletons every 3.5s', 'rises 2 Skeletons every 3.8s')
    rep('hp:3529, dmg:790, range:16', 'hp:3529, dmg:790, range:24')

# Full elixir is easy to see (owner 12-25: "flash or something ... more clear when it's filled up"): the bar and the number flash from normal to a gold glow and back, about once a second (his wish: back to normal in between). Picture only
before('#elixirBar.nox{', """#elixirRow.full #elixirBar{animation:elixFull .9s ease-in-out infinite}
#elixirRow.full #elixirFill{animation:elixFill .9s ease-in-out infinite}
#elixirRow.full #elixirNum{animation:elixNum .9s ease-in-out infinite}
@keyframes elixFull{0%,100%{box-shadow:0 0 0 0 rgba(255,226,122,0);border-color:var(--line)}50%{box-shadow:0 0 0 4px rgba(255,226,122,.95),0 0 26px 4px rgba(255,120,243,1);border-color:#ffe27a}}
@keyframes elixFill{0%,100%{filter:none}50%{filter:brightness(1.7) saturate(.75)}}
@keyframes elixNum{0%,100%{transform:scale(1);color:inherit;text-shadow:none}50%{transform:scale(1.3);color:#ffd34d;text-shadow:0 0 10px rgba(255,211,77,.9)}}
""")
after('  $("elixirNum").textContent = Math.floor(elix);', ' $("elixirRow").classList.toggle("full", elix >= 9.99 && !S.over);')

# Princess Towers hit where they hit in Clash Royale (owner 12-26: "you shouldn't really be shot on the bridge", "top of middle ... doesn't hit in Clash Royale, I'd be fine with that in this game too"). The reach is round in front: it ends where the bridge ends in her own lane (166) and falls back towards the middle in one smooth curve; in the exact middle both start at 458, 24 px behind the river bank. Sideways 245 as before. The ring shows the same shape. CHANGES EVERY MATCH
if not CARDS_ONLY:
    before('function pickTarget(u){', """function princessReach(t, o){ var f = t.side === "P" ? t.y - o.y : o.y - t.y, a = Math.abs(o.x - t.x)/t.range, b = f/166; if(f <= 0) return Math.hypot(o.x - t.x, o.y - t.y) <= t.range; return a*a*Math.sqrt(a) + b*b*Math.sqrt(b) <= 1; } /* one smooth curve: 166 ahead, t.range to the side; only sqrt, so every browser agrees */
""")
    rep('(t.king ? Math.hypot(tt.x-t.x, tt.y-t.y) - (tt.r||13) : Math.max(Math.hypot(tt.x-t.x, tt.y-t.y), (t.side==="P" ? t.y-tt.y : tt.y-t.y) + 67)) > t.range', '(t.king ? Math.hypot(tt.x-t.x, tt.y-t.y) - (tt.r||13) > t.range : !princessReach(t, tt))')
    rep('(dc26 <= t.range && (t.side==="P" ? t.y-o.y : o.y-t.y) <= 178)', 'princessReach(t, o)')
    # Owner 12-26: Tombstone 4.0 s ("4.0 sounds good"; 3.5 at first, 3.8 in 47), Barbarians 598 so a Mini P.E.K.K.A (598) needs one hit; 4 Skeletons on death and the Barbarian Hut stay
    rep('spawnCd:3.8, spawnFirst:0.05, deathSpawnCount:4', 'spawnCd:4.0, spawnFirst:0.05, deathSpawnCount:4')
    rep('rises 2 Skeletons every 3.8s', 'rises 2 Skeletons every 4s')
    rep('barbarians:{name:"Barbarians", cost:5, hp:636', 'barbarians:{name:"Barbarians", cost:5, hp:598')
    # Owner 12-26: "the tower should be interactive ... consistent": a troop knocked into a tower glances off and slides round it instead of sticking to the wall. No random: off to the side he is on, dead centre towards the middle of the arena (King: each side its own right hand), so both players get the same
    # owner 12-27: a troop knocked into the river waded along the water to the bridge, and one with his target ON the bridge slid along the edge of the bank straight at her ("walking towards a berserker instead of walking around it"; troops are drawn with their feet about twice their size below their spot, so that looks like walking in the river).
    # Now: out onto the nearest bank, clear of the water, along the grass to the bridge entrance, then onto the planks. Same for both sides
    rep('    if(inBand26 && inCorr26 && tgtBand26 && tgtCorr26 && u.targetRef', '    var go26 = 0, clr26 = 24 + Math.min(42, (u.r||13)*2.2); if(inBand26 && !inCorr26) u.wetAt = S.tick;\n    if(inBand26 && inCorr26 && tgtBand26 && tgtCorr26 && u.targetRef')
    rep('else { gx = bx26; gy = (inCorr26 && !tgtBand26)', 'else if(!inCorr26 && Math.abs(u.x - bx26) - 36 > 24 - Math.abs(u.y - RIVER)){ gx = u.x; gy = (u.y > RIVER || (u.y === RIVER && u.side === "P")) ? RIVER+clr26 : RIVER-clr26; }\n      else { gx = bx26; gy = (inCorr26 && !tgtBand26)')
    rep('gx = bxT26; gy = corr26(crossC26) ?', 'if(S.tick - (u.wetAt||-999) < 180) go26 = bxT26; gx = bxT26; gy = corr26(crossC26) ?')
    rep('    } else if(!inBand26 && !tgtBand26 && (u.y > RIVER) !== (ty > RIVER)){', '    } else if(!inBand26 && tgtBand26 && tgtCorr26 && (S.tick - (u.goT||-999) < 45 || (!inCorr26 && (S.tick - (u.wetAt||-999) < 180 || Math.abs(u.x - (tx < 270 ? 118 : 422)) > 60)))){ /* a crowd right at the bridge end keeps its old way */ go26 = tx < 270 ? 118 : 422; if(Math.hypot(tx-u.x, ty-u.y) <= c.range + 40 && c.range > 40) go26 = 0;\n    } else if(!inBand26 && !tgtBand26 && (u.y > RIVER) !== (ty > RIVER)){')
    rep('  if(u.sideT > 0 && !u.flying){ u.sideT', '  if(go26 && inCorr26){ if(Math.abs(u.x - go26) > 16){ gx = go26; gy = u.y; } }\n  else if(go26){ u.goT = S.tick; var ay26 = Math.abs(u.y - RIVER), sy26 = u.y > RIVER ? 1 : -1, sx26 = u.x < go26 ? 1 : -1; if(ay26 < 90){ if(ay26 < clr26 - 1){ gx = u.x + sx26*(clr26 - ay26)*0.5; gy = RIVER + sy26*(clr26 + 4); } else { gx = go26 - sx26*26; gy = RIVER + sy26*Math.max(clr26, Math.min(ay26, 66)); } } }\n  if(u.sideT > 0 && !u.flying){ u.sideT')
    rep('u.x += (u.kbx||0)*dt; u.y += (u.kby||0)*dt;\n', 'towerGlance(u); u.x += (u.kbx||0)*dt; u.y += (u.kby||0)*dt;\n')
    before('function pickTarget(u){', """function towerGlance(u){ if(u.flying || u.burrowed) return; var kx = u.kbx||0, ky = u.kby||0, sp = Math.hypot(kx, ky); if(sp < 25) return;
  for(var i = 0; i < 6; i++){ var t = i < 3 ? S.towersP[i] : S.towersE[i-3]; if(!t || !t.alive) continue; var dx = u.x - t.x, dy = u.y - t.y, d = Math.hypot(dx, dy) || 1; if(d > t.r + (u.r||13) + 5 || kx*dx + ky*dy >= 0) continue;
    var side = Math.abs(dx) > 1 ? (dx > 0 ? 1 : -1) : t.x < 269 ? 1 : t.x > 271 ? -1 : u.side === "P" ? 1 : -1, tx = -dy/d, ty = dx/d, s = tx*side >= 0 ? 1 : -1;
    u.kbx = (tx*s + dx/d*0.25)*sp*0.8; u.kby = (ty*s + dy/d*0.25)*sp*0.8; return; } }
""")
    # Owner 12-27: the invisible wall at the sides "causes more jank than not" (a pushed troop stuck to it for up to 3 s): a pushed troop flies out and walks back in; the back edge already worked like that
    rep('u.x = Math.max(24, Math.min(AW-24, u.x)); u.y = Math.max(10, Math.min(AH-10, u.y)); // BV26: body stays inside side walls','u.x = Math.max(Math.min(24, px27), Math.min(Math.max(AW-24, px27), u.x)); u.y = Math.max(Math.min(10, py27), Math.min(Math.max(AH-10, py27), u.y)); // no side wall for a pushed troop: he walks back in')
    rep('u26.x = Math.max(24, Math.min(AW-24, u26.x)); }); // BV26 post-separation wall clamp','{ var wx26 = u26.x; if(Math.hypot(u26.kbx||0,u26.kby||0) > 1 || S.tick - (u26.lastHitT||-99) < 30) u26.outT = S.tick; if(S.tick - (u26.outT||-999) > 90 || !u26.outT) u26.x = wx26 < 24 ? Math.min(24, wx26 + 1) : wx26 > AW-24 ? Math.max(AW-24, wx26 - 1) : wx26; } }); // BV26 post-separation wall clamp, now a gentle 1 px a tick')
    rep('var drawXU = Math.max(wU/2 + 1, Math.min(AW - wU/2 - 1, u.x + jx + lx + recX));','var drawXU = u.x < 24 || u.x > AW-24 ? u.x + jx + lx + recX : Math.max(wU/2 + 1, Math.min(AW - wU/2 - 1, u.x + jx + lx + recX));')
    rep('ag.save(); if(!rt.king){ ag.beginPath(); ag.rect(0, rt.side==="P" ? 422 : 0, 540, 398); ag.clip(); } ag.beginPath(); ag.arc(rt.x, rt.y, rt.range + (rt.king ? 13 : 0), 0, 7);', 'ag.save(); ag.beginPath(); if(rt.king) ag.arc(rt.x, rt.y, rt.range + 13, 0, 7); else { var rsg = rt.side==="P" ? -1 : 1, rq; for(rq = -40; rq <= 40; rq++){ var rcs = Math.sin(rq/40*Math.PI/2); ag.lineTo(rt.x + rt.range*rcs, rt.y + rsg*166*Math.pow(Math.max(0, 1 - Math.pow(Math.abs(rcs), 2.5)), 0.4)); } for(rq = 40; rq >= -40; rq--) ag.lineTo(rt.x + rt.range*Math.sin(rq/40*Math.PI/2), rt.y - rsg*rt.range*Math.cos(rq/40*Math.PI/2)); ag.closePath(); }')

# A charging Dark Prince ran past enemies on the way to a tower (owner 12-25: "completely ignored an enemy wizard"). The Prince was let off this in an earlier build; the Dark Prince now follows the same rule
rep('(!u.chargeReady || u.key === "prince") && tDist(u, cur)', '(!u.chargeReady || c.charge) && tDist(u, cur)')

# Freeze (owner through Muse 12-25): blue circle while aiming, and the cast ring reaches its full size quickly and stays visible instead of fading while it grows. Picture only
rep('ag.fillStyle = key==="lightning" ? "rgba(55,182,255,0.13)"', 'ag.fillStyle = (key==="lightning" || key==="freeze") ? "rgba(55,182,255,0.13)"')
rep('ag.strokeStyle = key==="lightning" ? "rgba(120,220,255,0.95)"', 'ag.strokeStyle = (key==="lightning" || key==="freeze") ? "rgba(120,220,255,0.95)"')
rep('ag.strokeStyle = "#aee6ff"; ag.globalAlpha = 1 - fk5;', 'ag.strokeStyle = "#aee6ff"; ag.globalAlpha = Math.min(1, (1 - fk5)*1.6);')
rep('ag.arc(p.x, p.y, p.ring * (0.4 + 0.6 * fk5), 0, 7)', 'ag.arc(p.x, p.y, p.ring * Math.min(1, 0.4 + 1.2*fk5), 0, 7)')

# Third choice beside Bug and Suggestion (owner 12-25): a match the bots should learn from. It goes to Muse the same way
rep('id="reportSugBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Suggestion</button>', 'id="reportSugBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Suggestion</button><button class="btn ghost" id="reportTrnBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Training game</button>')
rep('id="pauseReportSugBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Suggestion</button>', 'id="pauseReportSugBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Suggestion</button><button class="btn ghost" id="pauseReportTrnBtn" type="button" style="width:auto;padding:4px 14px;font-size:.85rem">Training game</button>')
after('if(sb){ sb.style.opacity = t === "Suggestion" ? "1" : ".55"; sb.style.borderColor = t === "Suggestion" ? "var(--gold)" : ""; }', ' var tb = $("reportTrnBtn"); if(tb){ tb.style.opacity = t === "Training game" ? "1" : ".55"; tb.style.borderColor = t === "Training game" ? "var(--gold)" : ""; }')
after('if(g){ g.style.opacity = __midReportType === "Suggestion" ? "1" : ".55"; g.style.borderColor = __midReportType === "Suggestion" ? "var(--gold)" : ""; }', ' var tr = $("pauseReportTrnBtn"); if(tr){ tr.style.opacity = __midReportType === "Training game" ? "1" : ".55"; tr.style.borderColor = __midReportType === "Training game" ? "var(--gold)" : ""; }')
after('var sb = $("reportSugBtn"); if(sb) sb.addEventListener("click", function(){ reportSetType("Suggestion"); });', ' var tb = $("reportTrnBtn"); if(tb) tb.addEventListener("click", function(){ reportSetType("Training game"); });')
after('if(prsb) prsb.addEventListener("click", function(){ __midReportType = "Suggestion"; mrMidReportPaint(); });', ' var prtb = $("pauseReportTrnBtn"); if(prtb) prtb.addEventListener("click", function(){ __midReportType = "Training game"; mrMidReportPaint(); });')

# ---------------------------------------------------------------- 16. Champion and Challenger learn which decks beat THIS player (owner 12-24). Remembered on the player's device only; deck choice only, the brains are untouched. Real matches only: never training, tests, codes, Test Mode or a deck the player set
if not CARDS_ONLY:
    before("function effectiveAiDeck(seed){", """var AI_LEARN_KEY = "mrl-botlearn-v1", aiLearnNow = null, aiDeckList = null, AI_LEARN_K = 6; /* K = how many matches a deck's starting guess is worth */
function aiLearnLoad(){ var o = null; try{ o = JSON.parse(localStorage.getItem(AI_LEARN_KEY) || "null"); }catch(e){} if(!o || typeof o !== "object" || Array.isArray(o)) o = {}; ["champ","chlg"].forEach(function(t){ var a = o[t]; if(!a || !Array.isArray(a.m)) a = { run:0, m:[] }; a.run = +a.run || 0; a.m = a.m.filter(function(e){ return e && validDeck(e.d) && e.n >= 0 && e.w >= 0 && e.w <= e.n + 0.001 && e.p > 0 && e.p < 1 && (t === "chlg" || e.d.indexOf("berserker") < 0); }); o[t] = a; }); return o; }
function aiDeckId(d){ return d.slice().sort().join(); }
function aiLearnDecks(t, mem){ /* the strong decks first, in order of strength, then the changed ones remembered for this player */
  var L = aiDeckList || {}, top = L.champ || TOP_DECKS, own = L.chlg || CHLG_DECKS, seen = {}, out = [];
  function add(d, p, x){ var id = aiDeckId(d); if(seen[id]) return; var e = null; mem.m.forEach(function(q){ if(aiDeckId(q.d) === id) e = q; }); seen[id] = 1; out.push({ d:d.slice(), p:p, w:e ? e.w : 0, n:e ? e.n : 0, x:x }); }
  if(t === "chlg") own.forEach(function(d, i){ add(d, Math.max(0.47, 0.55 - 0.04*i), 0); });
  top.forEach(function(d, i){ add(d, t === "chlg" ? 0.44 - 0.01*i : 0.53 - 0.015*i, 0); });
  mem.m.forEach(function(q){ if(q.x) add(q.d, q.p, 1); });
  out.forEach(function(c){ c.e = (c.w + c.p*AI_LEARN_K)/(c.n + AI_LEARN_K); }); return out;
}
function aiCardKind(k){ var c = CARDS[k]; return c.spell ? "s" : c.building ? "b" : c.buildingsOnly ? "t" : "u"; }
function aiSwapCard(d, pool, r){ /* one card out, one of the same kind and about the same cost in; only cards from the strong decks, which the bots know how to play */
  var opts = []; d.forEach(function(k, i){ if(k === "berserker") return; pool.forEach(function(q){ if(q !== "berserker" && d.indexOf(q) < 0 && aiCardKind(q) === aiCardKind(k) && Math.abs(CARDS[q].cost - CARDS[k].cost) <= 1) opts.push([i, q]); }); });
  if(!opts.length) return d; var o = opts[Math.floor(r()*opts.length)], n = d.slice(); n[o[0]] = o[1]; return n;
}
function aiLearnPick(t, seed, o){ /* no side effects: the same memory and seed always give the same deck, so the deck shown is the deck played */
  var mem = (o || aiLearnLoad())[t], cs = aiLearnDecks(t, mem), r = mulberry((seed ^ 0x1ea12) >>> 0), any = cs.some(function(c){ return c.n > 0; }); if(!any) return null;
  var best = cs.slice().sort(function(a, b){ return b.e - a.e; })[0];
  if(r() < (mem.run >= 2 ? 0.5 : 0.1)){ /* winning: try something else against this player */
    if(r() < 0.5){ var pool = []; cs.forEach(function(c){ if(!c.x) c.d.forEach(function(k){ if(pool.indexOf(k) < 0) pool.push(k); }); }); var v = aiSwapCard(best.d, pool, r); if(r() < 0.3) v = aiSwapCard(v, pool, r); return { d:v, p:Math.max(0.3, Math.min(0.55, best.e) - 0.02), x:1 }; }
    var lo = cs.filter(function(c){ return c !== best && c.e > 0.35; }).sort(function(a, b){ return a.n - b.n || b.e - a.e; }); if(lo.length) return lo[0];
  }
  if(t === "chlg") return best;
  var win = null, wv = -9; cs.forEach(function(c){ var z = (r() + r() + r() + r() - 2)*1.73, v = c.e + z*Math.sqrt(c.e*(1 - c.e)/(c.n + AI_LEARN_K + 1)); if(v > wv){ wv = v; win = c; } }); return win;
}
function aiLearnAdd(o, t, pick, res){ /* res: 1 = the bot won, 0.5 = draw, 0 = the player won. Old matches slowly count less, so it keeps up when the player changes */
  var mem = o[t], id = aiDeckId(pick.d), e = null; mem.m.forEach(function(q){ q.w *= 0.97; q.n *= 0.97; if(aiDeckId(q.d) === id) e = q; });
  if(!e){ e = { d:pick.d.slice(), p:pick.p, x:pick.x ? 1 : 0, w:0, n:0 }; mem.m.push(e); } e.w += res; e.n += 1; mem.run = res === 1 ? mem.run + 1 : res === 0 ? 0 : mem.run;
  var ch = mem.m.filter(function(q){ return q.x; }); if(ch.length > 8){ ch.sort(function(a, b){ return (a.w + a.p*AI_LEARN_K)/(a.n + AI_LEARN_K) - (b.w + b.p*AI_LEARN_K)/(b.n + AI_LEARN_K); }); var out = ch[0] === e ? ch[1] : ch[0]; mem.m = mem.m.filter(function(q){ return q !== out; }); }
  return o;
}
function aiLearnEnd(winnerSide){ var a = aiLearnNow; aiLearnNow = null; if(!a || !S || (S.tick || 0) < 1800) return; /* under 30 s: a restart, not a match */ try{ localStorage.setItem(AI_LEARN_KEY, JSON.stringify(aiLearnAdd(aiLearnLoad(), a.t, a.pick, winnerSide === "E" ? 1 : winnerSide === "P" ? 0 : 0.5))); }catch(e){} }
/* the strong decks can also come from a small file beside the game, so they can change without a new game version; no file or a bad one = the decks built in */
try{ if(!window.__HEADLESS && typeof fetch === "function" && /^http/.test(location.protocol || "")) fetch("bot-decks.json", { cache:"no-cache" }).then(function(q){ return q.ok ? q.json() : null; }).then(function(j){ if(!j) return; var o = {}; ["champ","chlg"].forEach(function(t){ var l = (Array.isArray(j[t]) ? j[t] : []).filter(function(d){ return validDeck(d) && (t === "chlg" || d.indexOf("berserker") < 0); }).slice(0, 8); if(l.length) o[t] = l; }); aiDeckList = o; }).catch(function(){}); }catch(e){}
""")
    before('  if(difficulty === "chlg"){ // Challenger: weighted draw', """  if((difficulty === "chlg" || difficulty === "champ") && seed != null && !TRAINING && !window.__HEADLESS && window.__FORCE_SEED == null){ var lp = aiLearnPick(difficulty, seed); if(lp) return { deck:lp.d.slice(), manual:difficulty === "chlg", pick:lp }; }
""")
    before("aiNextSeed = (Math.random() * 4294967296) >>> 0; aiRememberDeck(edeck);", 'aiLearnNow = aiDeckMode === "pool" && !challengeCode && !mrTestMode && (difficulty === "champ" || difficulty === "chlg") ? { t:difficulty, pick:eff.pick || { d:edeck.slice(), p:0.5, x:0 } } : null; ')
    before("  if(!testM){ try{ mrRecMatchEnd(winnerSide, isDraw, iWon); }catch(e){} }", '  if(mode === "ai" && !testM) aiLearnEnd(winnerSide);\n')
# Walks and frost approved by the owner 12-24, picture only
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import walk_art; h = walk_art.apply(h); n_edits += 1

open(out, "w", encoding="utf8").write(h)
print("ok:", n_edits, "edits,", len(h.encode()), "bytes ->", out)
