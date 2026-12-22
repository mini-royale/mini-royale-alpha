// matchup_lab.js — measured counters (owner idea 12-22). E sends an attack over the left bridge, P answers with ONE card once the attack has crossed the river.
// Per (attack, defender, spot): tower damage taken, seconds to clear, survivors' HP share, then tower damage the survivors deal back alone (cb) and with a Musketeer behind them (cbS). No bots play.
// usage: ENGINE=.. BUILD_VER=39 node tools/matchup_lab.js <out.jsonl> <shard> <n>
const fs = require("fs"), { setup } = require("../pool.js"); const [out, sh, n] = process.argv.slice(2), env = setup();
env.run(`window.__lab = function(atk, def, spot, sup, seed){
  var pt = TRAINING; TRAINING = true; var F = ["knight","archers","giant","minipekka","zap","arrows","goblins","cannon"], restore = setupDuel(seed, "c1", "c1", F, F), H = SIM_H, lane = 135;
  function put(side, key, x, y){ S["hand" + side][0] = key; S["elixir" + side] = 10; return playCard(side, 0, x, y); }
  function hp(T){ return T.reduce(function(a, t){ return a + Math.max(0, t.hp); }, 0); }
  function of(s){ return S.units.filter(function(u){ return u.side === s && u.hp > 0; }); }
  function run(k, stop){ for(var i = 0; i < k && !S.over; i++){ if(stop && stop()) return true; step(H); } return false; }
  try{
    run(30); var ok = put("E", atk[0], lane, 340); if(atk[1]) ok = put("E", atk[1], lane, 260) && ok; if(!ok) return { bad:"atk" };
    var p0 = hp(S.towersP), e0 = hp(S.towersE);
    run(900, function(){ return of("E").some(function(u){ return u.y > 420; }); }); run(24); // the attack crosses, then a human-like reaction
    var L = of("E").sort(function(a, b){ return b.y - a.y; })[0], placed = false, t0 = S.tick;
    if(def && L){ var c = CARDS[def], xy = c.spell ? [L.x, L.y + 14] : spot === "front" ? [lane, 520] : spot === "mid" ? [270, 530] : spot === "tower" ? [lane, 620] : [lane + 55, 560]; placed = put("P", def, xy[0], xy[1]); if(!placed) return { bad:"def" }; }
    var clear = run(1500, function(){ return !of("E").length; }), t1 = S.tick, taken = p0 - hp(S.towersP), alive = of("P"), sv = alive.reduce(function(a, u){ return a + Math.min(1, u.hp / ((CARDS[u.key] || CARDS[u.card] || {}).hp || u.maxHp || u.max || u.hp)); }, 0), svN = alive.length;
    var b0 = hp(S.towersE); if(sup && svN && clear){ var bk = alive.reduce(function(a, u){ return Math.max(a, u.y); }, 0); put("P", "musketeer", Math.max(20, Math.min(520, alive[0].x)), Math.max(440, Math.min(760, bk + 45))); }
    if(clear && svN) run(2100, function(){ return !of("P").length; });
    return { clear:!!clear, t:Math.round((t1 - t0) / 6) / 10, taken:Math.round(taken), sv:Math.round(sv * 100) / 100, svN:svN, cb:Math.round(b0 - hp(S.towersE)), foeDone:Math.round(p0 - hp(S.towersP)) };
  } finally { restore(); TRAINING = pt; }
};`);
const C = JSON.parse(env.run("JSON.stringify(Object.keys(CARDS).filter(function(k){ return k !== 'golemite'; }).map(function(k){ return { k:k, c:CARDS[k].cost, s:!!CARDS[k].spell, b:!!CARDS[k].building }; }))"));
const atk = C.filter(c => !c.s && !c.b).map(c => [c.k]).concat([["giant", "musketeer"], ["giant", "witch"], ["golem", "babydrag"], ["pekka", "wizard"], ["royalgiant", "archers"], ["hog", "goblins"], ["balloon", "minions"], ["prince", "speargobs"], ["knight", "musketeer"], ["valkyrie", "hog"], ["giantskel", "bomber"], ["minipekka", "speargobs"]]);
const done = new Set(); if(fs.existsSync(out + "." + sh)) fs.readFileSync(out + "." + sh, "utf8").split("\n").forEach(l => { try{ done.add(JSON.parse(l).i); }catch(e){} });
let i = 0; const go = (a, d, sp, su) => { const id = i++; if(id % n != sh || done.has(id)) return; const r = env.g.__lab(a, d, sp, su, 7000 + id); fs.appendFileSync(out + "." + sh, JSON.stringify(Object.assign({ i:id, a:a.join("+"), d, sp, su }, r)) + "\n"); };
for(const a of atk){ go(a, null, "-", false); for(const c of C){ if(c.k === "pump") continue; for(const sp of c.s ? ["on"] : ["front", "mid", "tower", "side"]) for(const su of c.s || c.b ? [false] : [false, true]) go(a, c.k, sp, su); } }
console.log("jobs", i);
