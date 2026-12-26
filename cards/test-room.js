/* TEST ROOM: sandbox around the real game. Loaded after the game script; TR and TR_K are defined before it (see make-test-room.py). Never part of the live game. */
(function(){
const $$ = id => document.getElementById(id), D0 = JSON.parse(JSON.stringify(CARDS)), M0 = JSON.parse(JSON.stringify(MASS)), K0 = Object.assign({}, TR_K);
const el = (t, a, h) => { const e = document.createElement(t); Object.assign(e, a || {}); if(h != null) e.innerHTML = h; return e; };
const cards = Object.keys(CARDS).filter(k => !CARDS[k].internal && k !== "mirror").sort((a, b) => CARDS[a].name < CARDS[b].name ? -1 : 1);
const ZVER = { live:["Live now", null, null], muse:["Muse's", { hp:1850, dmg:170, atkSpd:.199 }, { ver:1, push:1, reach:0 }], soft:["Softer, can hit back", { hp:1850, dmg:170, atkSpd:.199 }, { ver:1, push:.45, reach:38 }] };
const SPECIAL = { zv:{ name:"Berserker push", rows:[["push", "Push on every slap (1 = Muse's)", 0, 2, .05], ["big", "Big slap: times as far", 1, 4, .1], ["every", "Every ... slap is a big one", 1, 12, 1], ["reach", "Pushed troops can still hit her from this far (30 = one tile, 0 = off)", 0, 80, 1]] }, zerk:{ name:"Berserker knocks", rows:[
  ["gapL", "Seconds between big knocks: normal and big troops", .15, 3, .05], ["gapS", "Seconds between big knocks: small troops", .15, 2, .05], ["dist", "How far a big knock pushes (1 = now)", 0, 3, .05], ["shove", "Small push on every other hit (1 = now)", 0, 3, .05], ["twirl", "Spin on every ... big knock", 1, 12, 1]] },
  tower:{ name:"Princess Towers", rows:[["ahead", "Reach straight ahead (166 = where the bridge ends)", 80, 260, 2], ["side", "Reach to the side", 120, 320, 5], ["tdmg", "Damage of one arrow", 0, 400, 1], ["tcd", "Seconds between arrows", .2, 3, .05], ["thp", "Health", 200, 6000, 50]] },
  king:{ name:"King Tower", rows:[["krange", "Reach", 60, 320, 5], ["kdmg", "Damage of one shot", 0, 400, 1], ["kcd", "Seconds between shots", .2, 3, .05], ["khp", "Health", 200, 9000, 50]] } };
{ const kt = makeTowers("P").find(q => q.king); Object.assign(K0, { krange:kt.range, kdmg:kt.dmg, kcd:kt.atkSpd, khp:kt.max }); }
const ROWS = [["cost", "Elixir cost"], ["hp", "Health"], ["shield", "Shield"], ["dmg", "Damage of one hit"], ["towerDmg", "Damage on towers"], ["atkSpd", "Seconds between hits"], ["speed", "Walking speed"], ["range", "Reach"], ["sight", "How far it sees"], ["count", "How many come out"], ["splash", "Splash size"], ["radius", "Spell size"], ["spawnCd", "Seconds between waves"], ["spawnCount", "Troops in a wave"], ["deathSpawnCount", "Troops when it falls"], ["spawnSight", "How close an enemy must be"], ["lifetime", "Seconds it lasts"], ["deathBomb", "Bomb damage"], ["mass", "Weight (heavy = hard to push)"]];
const INT = { cost:1, khp:1, kdmg:1, krange:1, count:1, spawnCount:1, deathSpawnCount:1, hp:1, shield:1, dmg:1, towerDmg:1, deathBomb:1, twirl:1, tdmg:1, thp:1, ahead:1, side:1 };
let mine = {}, seed = 7, scene = [], moved = {}, meter = { t:0, dP:0, dE:0, kn:0, far:0, who:"", wall:"" }; window.__fsToastShown = true; __fsTried = true;
Object.assign(TR, { room:true, play:false, sp:0, side:"E", pick:null, use:true, shoot:true, towers:false, range:false, bot:false, grp:"list", kind:"All", slide:false, tab:"place" });
const KEY = "mr-testroom-v1"; try{ TR.saved = JSON.parse(localStorage.getItem(KEY) || "null"); if(TR.saved && TR.saved.mine) mine = TR.saved.mine; }catch(e){}
if(!(TR.saved && TR.saved.sure)) mine.tower = Object.assign({ shape:1, ahead:166 }, mine.tower); // changes he already said yes to are on from the start and stay in his list
const save = () => { try{ localStorage.setItem(KEY, JSON.stringify({ mine, scene, slots, sure:1 })); }catch(e){} };
const base = (g, f) => SPECIAL[g] ? K0[f] : f === "mass" ? (M0[g] || 3) : D0[g][f];
const val = (g, f) => mine[g] && mine[g][f] != null ? mine[g][f] : base(g, f);
function apply(){ for(const k in D0) for(const [f] of ROWS){ if(f === "mass"){ if(M0[k] != null || (mine[k] && mine[k].mass != null)) MASS[k] = TR.use ? val(k, f) : (M0[k] || 3); } else if(D0[k][f] != null) CARDS[k][f] = TR.use ? val(k, f) : D0[k][f]; }
  TR_K.shape = TR.use ? val("tower", "shape") : 0; TR_K.ver = TR.use ? val("zv", "ver") : 0; for(const g in SPECIAL) for(const [f] of SPECIAL[g].rows) TR_K[f] = TR.use ? val(g, f) : K0[f];
  if(S && S.towersP) S.towersP.concat(S.towersE).forEach(t => { if(t.king){ t.range = TR_K.krange; t.dmg = TR_K.kdmg; t.atkSpd = TR_K.kcd; if(t.max !== TR_K.khp && t.alive){ t.hp = Math.max(1, Math.round(t.hp / t.max * TR_K.khp)); t.max = TR_K.khp; } return; } t.range = TR_K.side; t.dmg = TR_K.tdmg; t.atkSpd = TR_K.tcd; if(t.max !== TR_K.thp && t.alive){ t.hp = Math.max(1, Math.round(t.hp / t.max * TR_K.thp)); t.max = TR_K.thp; } }); }
const zero = () => { moved = {}; meter = { t:0, dP:0, dE:0, kn:0, far:0, who:"", wall:"" }; };
/* ---- the scene: SET UP (time stands still, everything can be moved) and PLAY ---- */
const HP = ["Full health", "Half health", "Endless health"], own = new Map(), INF = new Set();
let slots = {}, drag0 = null, undo = [], drops = [], sel = null, drag = null, tray = null, spd = 1, newHp = 0, timer = 0;
if(TR.saved){ if(Array.isArray(TR.saved.scene)) scene = TR.saved.scene.filter(e => e && CARDS[e.k]); if(TR.saved.slots) slots = TR.saved.slots; }
const alive = e => S.units.filter(u => u.hp > 0 && own.get(u.uid) === e);
function fresh(){ window.__FORCE_SEED = seed; challengeCode = ""; difficulty = "easy"; mode = "ai"; mrTestMode = true; window.__mrMenuOpen = false; if(typeof mrPause !== "undefined" && mrPause.on) mrSetPaused(false); newMatch(); window.__FORCE_SEED = null; S.botManual = true; S.units.length = 0; own.clear(); INF.clear(); zero(); apply(); document.body.classList.toggle("troom", TR.room); }
function put(e, still){ const c = CARDS[e.k]; if(!c) return; if(c.spell){ if(!still) castSpell(e.s, e.k, e.x, e.y); return; }
  const n0 = S.uid; deployUnit(e.s, e.k, c.building ? tileCenter(e.x, 17) : e.x, e.y, c.building ? 1 : 0, 1);
  S.units.forEach(u => { if(u.uid < n0) return; own.set(u.uid, e); if(still) u.deployT = 0; health(u, e.hp); }); }
function health(u, m){ if(m === 2) INF.add(u.uid); else INF.delete(u.uid); u.hp = m === 1 ? Math.round(u.max / 2) : u.max; }
function build(){ save(); fresh(); scene.forEach(e => put(e, true)); }
function setUp(){ rew = []; secs = []; TR.play = false; TR.sp = 0; sel = null; build(); body(); }
function play(){ sel = null; rew = []; secs = []; build(); scene.forEach(e => { if(CARDS[e.k].spell) put(e); }); TR.play = true; TR.sp = spd; queue = drops.slice(); body(); }
const remember = () => { undo.push(JSON.stringify([scene, drops])); if(undo.length > 40) undo.shift(); };
function place(k, x, y){ const e = { k, s:TR.side, x:clampX(x), y:clampY(y), hp:newHp }; recent = [k].concat(recent.filter(q => q !== k)).slice(0, 8); if(TR.play) mark(); else remember(); if(TR.play){ e.at = S.tick; drops.push(e); put(e); } else { scene.push(e); put(e, true); } }
const clampX = x => Math.round(Math.max(8, Math.min(AW - 8, x))), clampY = y => Math.round(Math.max(8, Math.min(AH - 8, y)));
let queue = [], rew = [], secs = [], recent = [];
const moment = () => ({ s:snapState(), own:new Map(own), inf:new Set(INF), m:Object.assign({}, meter), mv:JSON.stringify(moved), d:drops.slice(), q:queue.slice() });
const mark = () => { rew.push(moment()); if(rew.length > 25) rew.shift(); };
function goTo(o){ restoreState(o.s); own.clear(); o.own.forEach((e, u) => own.set(u, e)); INF.clear(); o.inf.forEach(u => INF.add(u)); meter = Object.assign({}, o.m); moved = JSON.parse(o.mv); drops = o.d.slice(); queue = o.q.slice(); sel = null; drag = null; TR.sp = 0; apply(); body(); }
function undoFight(){ if(!rew.length) return say("Nothing to undo in this fight yet."); const o = rew.pop(); secs = secs.filter(q => q.s.tick <= o.s.tick); goTo(o); say("Undone. The fight is paused, tap Go on."); }
function rewind(){ const want = S.tick - 120; let o = null; while(secs.length){ o = secs.pop(); if(o.s.tick <= want) break; } if(!o) return say("This is the start of the fight."); rew = rew.filter(q => q.s.tick <= o.s.tick); if(!secs.length) secs.push(o); goTo(o); say("Two seconds back. The fight is paused, tap Go on."); }
/* the game's own step and bot, wrapped */
const step0 = step, think0 = aiThink;
aiThink = function(dt){ if(TR.room && !TR.bot) return; return think0(dt); };
step = function(dt){
  if(!TR.room || !S || ROLLING > 0) return step0(dt);
  S.t = 180; S.ot = false; S.elixirP = 10; if(!TR.bot) S.elixirE = 5;
  const T = S.towersP.concat(S.towersE); T.forEach(t => { if(!TR.shoot) t.cd = Math.max(t.cd, .5); });
  if(TR.play && S.tick % 30 === 0 && (!secs.length || secs[secs.length - 1].s.tick < S.tick)){ secs.push(moment()); if(secs.length > 90) secs.shift(); }
  while(queue.length && queue[0].at <= S.tick) put(queue.shift());
  const U = S.units.slice(), h = U.map(u => [u.hp + (u.shield || 0), u.lastFlingT]), th = T.map(t => t.hp), r = step0(dt);
  U.forEach((u, i) => { const lost = h[i][0] - Math.max(0, u.hp) - (u.shield || 0); if(lost > 0) meter[u.side === "P" ? "dE" : "dP"] += lost;
    if(INF.has(u.uid)){ u.hp = u.max; if(CARDS[u.key].shield) u.shield = CARDS[u.key].shield; if(!S.units.includes(u)) S.units.push(u); }
    if(u.lastFlingT !== h[i][1]){ meter.kn++; if(!moved[u.uid]) moved[u.uid] = [u.x, u.y]; const w = T.find(t => t.side === u.side && Math.hypot(t.x - u.x, t.y - u.y) < t.r + u.r + 6); meter.wall = w ? CARDS[u.key].name : ""; }
    const m = moved[u.uid]; if(m){ const d = Math.hypot(u.x - m[0], u.y - m[1]); if(d > meter.far){ meter.far = d; meter.who = CARDS[u.key].name; } } });
  T.forEach((t, i) => { if(t.hp < th[i]){ meter[t.side === "P" ? "dE" : "dP"] += th[i] - t.hp; if(TR.towers && t.alive) t.hp = t.max; } });
  if(TR.slide) S.units.forEach(u => { const kx = u.kbx || 0, ky = u.kby || 0, sp = Math.hypot(kx, ky); if(sp < 25 || u.flying || CARDS[u.key].building) return; T.forEach(t => { const dx = u.x - t.x, dy = u.y - t.y, d = Math.hypot(dx, dy) || 1; if(!t.alive || d > t.r + u.r + 5 || kx * dx + ky * dy >= 0) return; const side = Math.abs(dx) > 1 ? Math.sign(dx) : u.uid % 2 ? 1 : -1, tx = -dy / d, ty = dx / d, s = tx * side >= 0 ? 1 : -1; u.kbx = (tx * s + dx / d * .25) * sp * .8; u.kby = (ty * s + dy / d * .25) * sp * .8; }); });
  meter.t += dt; return r; };
/* ---- screen ---- */
document.head.append(el("style", {}, `
body.troom .topbar,body.troom footer,body.troom #handRow,body.troom #elixirRow,body.troom .hud,body.troom #logLine,body.troom #emoteBtn,body.troom #emotePanel,body.troom #mrBtnCol{display:none!important}
#trP{display:none;position:fixed;z-index:44;left:0;right:0;bottom:0;background:var(--panel);border-top:2px solid var(--gold);color:var(--ink);padding:8px 10px max(8px,env(safe-area-inset-bottom));font:600 15px/1.35 Nunito,system-ui,sans-serif;touch-action:manipulation;user-select:none;-webkit-user-select:none}
:root{--trb:clamp(150px,29dvh,232px)} body.troom #trP{display:block} #trM,#trTool{display:none} body.troom #trM{display:block} body.troom.battling #battleCol.on{padding-bottom:var(--trh,230px)!important;box-sizing:border-box}
#trP button,#trP select{font:800 15px/1.1 "Baloo 2",Nunito,sans-serif;min-height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--panel2);color:var(--ink);padding:0 8px;cursor:pointer}
#trP button.on{border-color:var(--gold);background:#3a3410;color:#ffe9a8} #trP button.go{background:linear-gradient(180deg,#ffd34d,#f5a623);color:#4a2c00;border:0} #trP button.red{background:#7a2030;border-color:#d4566a;color:#fff} #trP button.blue{background:#1d4fa8;border-color:#7fb0ff;color:#fff}
#trP button:focus-visible,#trP select:focus-visible,#trP input:focus-visible{outline:3px solid #8fd3ff;outline-offset:1px}
.trr{display:flex;gap:6px;align-items:center;margin-top:7px} .trr>*{flex:1 1 0;min-width:0} #trTop{margin-top:0} #trTop button{padding:0 5px}
.trs{display:grid;grid-auto-flow:column;grid-template-rows:repeat(2,1fr);grid-auto-columns:70px;gap:5px;overflow-x:auto;margin-top:7px;padding-bottom:3px;touch-action:pan-x;overscroll-behavior:contain} .trs button{padding:3px 2px!important;min-height:62px!important;font-size:12px!important;display:grid;justify-items:center;align-content:center;gap:2px} .trs canvas{width:34px;height:34px;pointer-events:none}
#trB{height:var(--trb);overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y}
.trn{padding:5px 0;border-top:1px solid var(--line)} .trn label{display:flex;justify-content:space-between;gap:10px} .trn b{color:#ffd34d;white-space:nowrap} .trn .ch{color:#7dffb0}
.trn div{display:grid;grid-template-columns:48px minmax(0,1fr) 48px;gap:8px;align-items:center;margin-top:4px} .trn input{width:100%;height:36px;accent-color:#ffd34d;touch-action:pan-y}
#trM{position:fixed;z-index:43;left:8px;right:8px;top:6px;margin:0 auto;width:fit-content;max-width:min(560px,calc(100vw - 16px));padding:4px 12px;border-radius:14px;background:rgba(10,16,32,.8);color:#fff;font:700 14px/1.3 Nunito,system-ui,sans-serif;text-align:center;pointer-events:none}
#trTool{position:fixed;z-index:45;gap:4px;padding:5px;border-radius:14px;background:rgba(10,16,32,.94);border:1.5px solid #ffe14d;box-shadow:0 8px 22px rgba(0,0,0,.5);touch-action:manipulation;user-select:none;-webkit-user-select:none} #trTool button{font:800 13px/1.1 "Baloo 2",Nunito,sans-serif;min-height:44px;width:62px;border-radius:10px;border:1.5px solid var(--line);background:var(--panel2);color:#fff;padding:0 3px;cursor:pointer} #trTool .red{background:#8a2436;border-color:#d4566a} #trTool .blue{background:#1d4fa8;border-color:#7fb0ff} #trTool .on{background:#3a3410;border-color:var(--gold);color:#ffe9a8}
#trTop.six button{font-size:14px;padding:0 2px} #trT{width:100%;height:90px;font:14px/1.4 ui-monospace,monospace;background:#0a1020;color:var(--ink);border:1px solid var(--line);border-radius:10px;margin-top:7px}
#trL{position:fixed;inset:0;z-index:43;pointer-events:none;display:none;overflow:hidden} body.troom #trL{display:block}
#trL i{position:absolute;border-radius:50%;transform:translate(-50%,-50%);box-sizing:border-box} #trR{border:4px solid #ffe14d;box-shadow:0 0 0 3px rgba(0,0,0,.55),0 0 22px 6px rgba(255,225,77,.85),inset 0 0 14px rgba(255,225,77,.6);animation:trp 1s ease-in-out infinite alternate}
#trL .sp{border:3px dashed #fff;background:rgba(255,150,40,.28);display:grid;place-items:center;font:800 13px "Baloo 2",sans-serif;font-style:normal;color:#fff;text-shadow:0 1px 3px #000;text-align:center} #trG0{position:fixed;z-index:60;width:64px;height:64px;transform:translate(-50%,-90%);pointer-events:none;display:none;filter:drop-shadow(0 6px 8px rgba(0,0,0,.6))}
@keyframes trp{to{transform:translate(-50%,-50%) scale(1.14)}} @media(prefers-reduced-motion:reduce){#trR{animation:none}}
#trBack{position:fixed;z-index:49;left:8px;top:52px;min-height:44px;border-radius:12px;border:2px solid var(--gold);background:rgba(10,16,32,.92);color:#ffe9a8;font:800 14px "Baloo 2",sans-serif;padding:0 12px;cursor:pointer} body.troom #trBack{display:none}
@media(min-width:820px){#trP{left:auto;top:0;width:380px;border-top:0;border-left:2px solid var(--gold);overflow-y:auto} body.troom.battling #battleCol.on{padding-bottom:0!important;padding-right:380px!important} #trB{height:auto} .trs{grid-auto-flow:row;grid-template-rows:none;grid-template-columns:repeat(4,1fr);max-height:56vh;overflow-y:auto;touch-action:pan-y} #trM{right:388px}} @media(max-height:700px) and (max-width:819px){.trs{grid-template-rows:1fr}}`));
const P = el("section", { id:"trP" }), back = el("button", { id:"trBack", type:"button", textContent:"← Test room" }), L = el("div", { id:"trL" }), ghost = el("canvas", { id:"trG0", width:128, height:128 }); P.setAttribute("aria-label", "Test room controls"); const M = el("div", { id:"trM" }), tool = el("div", { id:"trTool" }); M.setAttribute("role", "status"); tool.setAttribute("aria-label", "Tools for the chosen troop"); document.body.append(L, M, tool, P, back, ghost);
P.innerHTML = `<div id="trTop" class="trr"></div><div id="trTabs" class="trr"><button id="tabplace" type="button">Cards</button><button id="tabnums" type="button">Numbers</button><button id="tabmore" type="button">More</button></div><div id="trB"></div>`;
const fmt = v => v == null ? "–" : String(Math.round(v * 100) / 100);
const btn = (t, f, on, id) => { const b = el("button", { type:"button", textContent:t, onclick:f }); if(on) b.className = on === true ? "on" : on; if(id) b.id = id; return b; }, line = (...a) => { const d = el("div", { className:"trr" }); d.append(...a.filter(Boolean)); return d; };
const say = t => { $$("trM").textContent = t; };
function status(){ if(!TR.play) return say(sel ? "Drag it to move it, or use its buttons. Tap an empty spot when you are done." : TR.pick ? `Tap the arena to put a ${TR.side === "P" ? "blue" : "red"} ${CARDS[TR.pick].name} there, or tap a troop to change it.` : "Set up: pick a card below, or tap a troop to change it.");
  say(`${meter.t.toFixed(1)} s · blue dealt ${Math.round(meter.dP)} · red dealt ${Math.round(meter.dE)}` + (meter.kn ? ` · big knocks ${meter.kn} · ${meter.who} driven ${Math.round(meter.far)}` : "") + (meter.wall ? ` · ${meter.wall} is against his own tower and cannot be pushed further` : "")); }
function height(){ const w = innerWidth >= 820; document.documentElement.style.setProperty("--trh", (w ? 0 : P.offsetHeight) + "px"); fitArena(); }
function bar(){ const T = $$("trTop"); T.textContent = "";
  if(TR.play) T.append(btn(TR.sp ? "Pause" : "Go on", () => { TR.sp = TR.sp ? 0 : spd; bar(); }, "go", "trPause"), btn("Undo", undoFight, false, "trUn"), btn("−2 s", rewind, false, "trRw"), TR.sp ? btn(spd + "×", speed, false, "trSp") : btn("Step", () => { for(let i = 0; i < 6; i++) step(1 / 60); status(); }, false, "trSt"), btn("Again", play, false, "trAg"), btn("Set up", setUp, false, "trSet"));
  else T.append(btn("▶ Play", play, "go", "trPlay"), btn("Undo", back1, false, "trUn"), btn(spd + "×", speed, false, "trSp"), btn("Clear", () => { remember(); scene = []; drops = []; setUp(); }, false, "trCl"));
  T.classList.toggle("six", TR.play);   for(const t of ["place", "nums", "more"]) $$("tab" + t).classList.toggle("on", TR.tab === t); status(); }
const speed = () => { const q = [1, .5, .25, 2]; spd = q[(q.indexOf(spd) + 1) % 4]; if(TR.play && TR.sp) TR.sp = spd; bar(); };
function back1(){ if(!undo.length) return say("Nothing to undo."); [scene, drops] = JSON.parse(undo.pop()); setUp(); }
const unset = (g, f) => { if(!mine[g]) return; const o = {}; for(const q in mine[g]) if(q !== f) o[q] = mine[g][q]; const m = {}; for(const q in mine) if(q !== g) m[q] = mine[q]; if(Object.keys(o).length) m[g] = o; mine = m; };
const changed = () => { TR.use = true; apply(); save(); if(!TR.play){ clearTimeout(timer); timer = setTimeout(() => { if(!TR.play && !drag) build(); }, 250); } };
function row(g, r, pre){ const f = r[0], b = base(g, f), v = val(g, f), sp = !!SPECIAL[g], i = INT[f], few = f === "cost" || f === "count" || f === "deathSpawnCount" || f === "spawnCount", id = "r-" + (pre ? g + "-" : "") + f;
  const lo = sp ? r[2] : few ? 0 : i ? Math.round(b * .2) : Math.round(b * 20) / 100, hi = sp ? r[3] : few ? Math.max(12, b * 2) : Math.max(1, Math.round(b * 2.5 * 100) / 100), st = sp ? r[4] : i ? (b > 400 ? 10 : 1) : b >= 10 ? 1 : .05;
  const d = el("div", { className:"trn" }, `<label for="${id}"><span>${(pre || "") + r[1]}</span><b></b></label><div><button type="button" aria-label="Less">−</button><input type="range" id="${id}" min="${lo}" max="${hi}" step="any"><button type="button" aria-label="More">+</button></div>`);
  const inp = d.querySelector("input"), out = d.querySelector("b"), show = x => { out.textContent = fmt(x) + (x !== b ? (g === "zv" ? "  (Muse's " : "  (live ") + fmt(b) + ")" : ""); out.className = x !== b ? "ch" : ""; };
  const set = (x, keep) => { x = Math.min(hi, Math.max(lo, x)); x = i ? Math.round(x) : Math.round(x * 100) / 100; if(Math.abs(x - b) < st * .4) x = b; if(x === b) unset(g, f); else { mine[g] = mine[g] || {}; mine[g][f] = x; } changed(); show(x); if(!keep) inp.value = x; };
  inp.value = v; show(v); inp.oninput = () => set(+inp.value, true); const bt = d.querySelectorAll("button"); bt[0].onclick = () => set(val(g, f) - st); bt[1].onclick = () => set(val(g, f) + st); return d; }
const report = () => { const o = []; for(const g in mine) for(const f in mine[g]){ if(f === "shape"){ if(mine[g][f]) o.push("Princess Towers: range shape live -> new (48)"); continue; } if(f === "ver"){ if(mine[g][f]) o.push("Berserker: a push on every slap instead of a knock now and then"); continue; } const n = SPECIAL[g] ? SPECIAL[g].name : D0[g].name, r = (SPECIAL[g] ? SPECIAL[g].rows : ROWS).find(q => q[0] === f); o.push(`${n}: ${r[1]} ${fmt(base(g, f))} -> ${fmt(mine[g][f])}`); } return o.length ? "MY CHANGES (" + TR.ver + ", live -> mine)\n" + o.join("\n") : ""; };
/* the chosen troop: its tools float beside it */
function tools(){ const t = $$("trTool"); t.textContent = ""; if(!sel) return; const e = sel.e, u = sel.u, k = e ? e.k : u.key, m = e ? e.hp : INF.has(u.uid) ? 2 : 0;
  const edit = f => { remember(); f(e); const keep = scene.includes(e); build(); if(!keep) sel = null; tools(); status(); };
  t.append(btn("Remove", () => { if(TR.play){ mark(); const gone = e ? alive(e) : [u]; S.units = S.units.filter(q => !gone.includes(q)); if(e && e.at != null) drops = drops.filter(q => q !== e); sel = null; tools(); status(); } else edit(() => { scene = scene.filter(z => z !== e); }); }, "red", "trDel"));
  if(!CARDS[k].spell) t.append(btn(["Full", "Half", "Endless"][m] + " health", () => { if(TR.play) mark(); else remember(); const n = (m + 1) % 3; if(e) e.hp = n; (e ? alive(e) : [u]).forEach(q => health(q, n)); if(!e && n !== 2) INF.delete(u.uid); tools(); }, m > 0, "trHp1"));
  if(!TR.play) t.append(btn("Copy", () => edit(() => { const c = Object.assign({}, e, { x:clampX(e.x + (e.x > 440 ? -44 : 44)) }); scene.push(c); setTimeout(() => { sel = { e:c }; tools(); }, 0); }), false, "trCopy"), btn(e.s === "P" ? "Make red" : "Make blue", () => edit(() => { e.s = e.s === "P" ? "E" : "P"; }), e.s === "P" ? "red" : "blue", "trFlip"));
  t.append(btn("Numbers", () => { sel = null; TR.tab = "nums"; TR.grp = k; body(); }, false, "trNum")); }
function body(){ const B = $$("trB"); B.textContent = ""; B.scrollTop = 0;
  tools(); P.dataset.tab = TR.tab;
  if(TR.tab === "place"){
    B.append(line(btn("Blue", () => { TR.side = "P"; body(); }, TR.side === "P" && "blue", "trBlue"), btn("Red", () => { TR.side = "E"; body(); }, TR.side === "E" && "red", "trRed"), btn(HP[newHp], () => { newHp = (newHp + 1) % 3; body(); }, newHp > 0, "trHp"), btn(TR.kind === "All" ? "All cards" : TR.kind, () => { const q = ["All", "Troops", "Buildings", "Spells"]; TR.kind = q[(q.indexOf(TR.kind) + 1) % 4]; body(); }, TR.kind !== "All", "trKind")));
    if(drops.length && !TR.play) B.append(line(btn(`Forget the ${drops.length} dropped during the fight`, () => { remember(); drops = []; body(); })));
    const s = el("div", { className:"trs" }); const kind = k => CARDS[k].spell ? "Spells" : CARDS[k].building ? "Buildings" : "Troops", show = recent.concat(cards.filter(k => !recent.includes(k))).filter(k => TR.kind === "All" || kind(k) === TR.kind); show.forEach(k => { const b = btn("", null, TR.pick === k), c = el("canvas", { width:92, height:92 }); b.dataset.k = k; b.append(c, el("span", { textContent:CARDS[k].name })); s.append(b); try{ drawPortrait(c, k, "P"); }catch(e){}
      b.onclick = () => { if(tray && tray.used){ tray = null; return; } TR.pick = TR.pick === k ? null : k; s.querySelectorAll("button").forEach(q => q.classList.toggle("on", q.dataset.k === TR.pick)); status(); };
      b.onpointerdown = ev => { tray = { k, x:ev.clientX, y:ev.clientY, id:ev.pointerId }; }; }); B.append(s);
    const on = s.querySelector(".on"); if(on) setTimeout(() => s.scrollLeft = on.offsetLeft - 90, 0);
  } else if(TR.tab === "nums"){
    const pick = el("select", { id:"trG" }); pick.setAttribute("aria-label", "What to change"); pick.append(new Option("Everything I changed", "list")); cards.forEach(k => pick.append(new Option(CARDS[k].name, k))); ["tower", "king"].forEach(g => pick.append(new Option(SPECIAL[g].name, g))); pick.value = TR.grp; pick.onchange = () => { TR.grp = pick.value; body(); };
    B.append(line(pick, btn(TR.use ? "Using: my numbers" : "Using: live game", () => { TR.use = !TR.use; apply(); if(!TR.play) build(); body(); }, TR.use)));
    const g = TR.grp; if(g === "list" || g === "berserker"){ const cur = Object.keys(ZVER).find(k => { const [, a, z] = ZVER[k]; return ["hp", "dmg", "atkSpd"].every(f => val("berserker", f) === (a ? a[f] : base("berserker", f))) && val("zv", "ver") === (z ? 1 : 0) && (!z || (val("zv", "push") === z.push && val("zv", "reach") === z.reach && val("zv", "big") === K0.big && val("zv", "every") === K0.every)); }); B.append(el("p", { textContent:"Berserker" }), line(...Object.keys(ZVER).map(k => btn(ZVER[k][0], () => { delete mine.berserker; delete mine.zv; delete mine.zerk; const [, a, z] = ZVER[k]; if(a){ mine.berserker = Object.assign({}, a); mine.zv = { ver:1 }; for(const f in z) if(f !== "ver" && z[f] !== K0[f]) mine.zv[f] = z[f]; } changed(); body(); }, cur === k, "trV" + k)))); }
    if(g === "tower") B.append(line(btn("Range shape: " + (val("tower", "shape") ? "new (48)" : "live game"), () => { if(val("tower", "shape")){ unset("tower", "shape"); unset("tower", "ahead"); } else mine.tower = Object.assign({}, mine.tower, { shape:1, ahead:166 }); changed(); body(); }, !!val("tower", "shape"))));
    if(g === "list"){ const n = B.childNodes.length; for(const q in mine) for(const f in mine[q]) if(f !== "shape" && f !== "ver") B.append(row(q, (SPECIAL[q] ? SPECIAL[q].rows : ROWS).find(z => z[0] === f), (SPECIAL[q] ? SPECIAL[q].name : D0[q].name) + ": ")); if(n === B.childNodes.length) B.append(el("p", { textContent:"Nothing changed yet. Pick any card or tower above to change its numbers. Everything you change is collected here." })); }
    else (SPECIAL[g] ? SPECIAL[g].rows : ROWS.filter(r => r[0] === "mass" ? !D0[g].spell && !D0[g].building : D0[g][r[0]] > 0 && !(r[0] === "atkSpd" && D0[g][r[0]] > 50) && !(r[0] === "sight" && D0[g][r[0]] > 900))).forEach(r => B.append(row(g, r)));
    if(g === "berserker"){ const q = val("zv", "ver") ? "zv" : "zerk"; SPECIAL[q].rows.forEach(r => B.append(row(q, r))); }
    B.append(line(g !== "list" && btn("Reset this one", () => { [g].concat(g === "berserker" ? ["zerk", "zv"] : []).forEach(q => { for(const f in mine[q] || {}) unset(q, f); }); changed(); body(); }), btn("Reset all to live", () => { mine = {}; changed(); body(); })));
  } else {
    const tg = (n, k, f) => btn(n + ": " + (TR[k] ? "on" : "off"), () => { TR[k] = !TR[k]; if(f) f(); body(); }, TR[k]);
    B.append(line(tg("Towers shoot", "shoot"), tg("Endless tower health", "towers")), line(tg("Show tower reach", "range", () => { if(!TR.range) rangeShow = null; }), tg("Red bot plays", "bot")));
    B.append(line(tg("Slide off towers when pushed", "slide")));
    B.append(el("p", { textContent:"My scenes: tap a lit number to load it" , id:"trSc" }), line(...[1, 2, 3, 4, 5].map(n => btn(String(n), () => { if(!slots[n]) return say("Slot " + n + " is empty. Use Save to fill it."); remember(); scene = JSON.parse(slots[n]); drops = []; setUp(); }, !!slots[n], "trSlot" + n))), line(btn("Save this scene", () => { const n = [1, 2, 3, 4, 5].find(q => !slots[q]) || 5; slots[n] = JSON.stringify(scene); save(); body(); say("Saved in slot " + n + "."); }, false, "trSave"), btn("Empty the slots", () => { slots = {}; save(); body(); })));
    B.append(line(btn("Real match with my numbers", () => { TR.room = false; TR.sp = 1; TR.use = true; difficulty = "chlg"; mode = "ai"; mrTestMode = true; document.body.classList.remove("troom"); rangeShow = null; newMatch(); apply(); setTimeout(fitArena, 30); })));
    const t = el("textarea", { id:"trT", readOnly:true }), name = "Copy my list for Claude"; t.value = report() || "No changes yet. Everything is as in the live game."; const c = btn(name, () => { t.focus(); t.select(); const ok = () => { c.textContent = "Copied. Paste it in the chat"; setTimeout(() => c.textContent = name, 3500); }; try{ navigator.clipboard.writeText(t.value).then(ok, () => { if(document.execCommand("copy")) ok(); else c.textContent = "Hold the text to copy it"; }); }catch(e){ c.textContent = "Hold the text to copy it"; } }); B.append(line(c), t);
  } bar(); height(); }
for(const t of ["place", "nums", "more"]) $$("tab" + t).onclick = () => { TR.tab = t; body(); };
back.onclick = () => { TR.room = true; const o = $$("endOverlay"); if(o) o.classList.remove("on"); setUp(); };
/* ---- fingers: tap a troop to choose it, drag it to move it, tap an empty spot to place the chosen card ---- */
function toScreen(x, y){ const a = arenaPos({ clientX:0, clientY:0 }), b = arenaPos({ clientX:100, clientY:100 }); return [(x - a.x) / (b.x - a.x) * 100, (y - a.y) / (b.y - a.y) * 100, 100 / (b.x - a.x)]; }
function find(ev){ let best = null, bd = 1e9; const near = (x, y, r, o) => { const [cx, cy, z] = toScreen(x, y), d = Math.hypot(ev.clientX - cx, ev.clientY - cy); if(d < Math.max(28, r * z + 8) && d < bd){ bd = d; best = o; } };
  S.units.forEach(u => { if(u.hp > 0) near(u.x, u.y - 8, u.r, own.has(u.uid) ? { e:own.get(u.uid) } : { u }); }); if(!TR.play) scene.forEach(e => { if(CARDS[e.k].spell) near(e.x, e.y, 14, { e }); }); return best; }
const wrap = $$("arenaWrap"), stop = ev => { if(TR.room){ ev.stopPropagation(); ev.preventDefault(); } };
wrap.addEventListener("pointerdown", ev => { if(!TR.room) return; stop(ev); if(ev.target !== arena || drag) return; const hit = find(ev), p = arenaPos(ev);
  if(hit){ const same = sel && (sel.e ? sel.e === hit.e : sel.u === hit.u); sel = hit; if(TR.play) drag0 = moment(); drag = { id:ev.pointerId, x:ev.clientX, y:ev.clientY, w:p, on:false, before:JSON.stringify([scene, drops]) }; if(!same){ tools(); status(); } return; }
  if(sel){ sel = null; tools(); status(); return; }
  if(TR.pick) place(TR.pick, p.x, p.y); else say("Pick a card below first, then tap here."); }, true);
addEventListener("pointermove", ev => {
  if(drag && ev.pointerId === drag.id && sel){ if(!drag.on && Math.hypot(ev.clientX - drag.x, ev.clientY - drag.y) < 7) return; drag.on = true; const p = arenaPos(ev), dx = p.x - drag.w.x, dy = p.y - drag.w.y; drag.w = p; (sel.e ? alive(sel.e) : [sel.u]).forEach(u => { u.x = Math.max(8, Math.min(AW - 8, u.x + dx)); u.y = Math.max(8, Math.min(AH - 8, u.y + dy)); u.kbx = u.kby = 0; }); if(sel.e && !TR.play){ sel.e.x += dx; sel.e.y += dy; } }
  if(tray && ev.pointerId === tray.id){ const dx = ev.clientX - tray.x, dy = ev.clientY - tray.y; if(!tray.used && (innerWidth >= 820 ? Math.hypot(dx, dy) > 14 : dy < -14 && -dy > Math.abs(dx))){ tray.used = true; const g = ghost.getContext("2d"); g.clearRect(0, 0, 128, 128); try{ drawPortrait(ghost, tray.k, TR.side); }catch(e){} ghost.style.display = "block"; } if(tray.used){ ghost.style.left = ev.clientX + "px"; ghost.style.top = ev.clientY + "px"; } } });
function lift(ev, ok){
  if(drag && ev.pointerId === drag.id){ const d = drag; drag = null; if(d.on && sel && sel.e && !TR.play){ undo.push(d.before); sel.e.x = clampX(sel.e.x); sel.e.y = clampY(sel.e.y); build(); } else if(d.on && TR.play && drag0){ rew.push(drag0); if(rew.length > 25) rew.shift(); } drag0 = null; status(); }
  if(tray && ev.pointerId === tray.id && tray.used){ ghost.style.display = "none"; const r = wrap.getBoundingClientRect(); if(ok && ev.clientX > r.left && ev.clientX < r.right && ev.clientY > r.top && ev.clientY < r.bottom){ const p = arenaPos(ev); place(tray.k, p.x, p.y); } setTimeout(() => { tray = null; }, 60); } else if(tray && ev.pointerId === tray.id) tray = null; }
addEventListener("pointerup", ev => lift(ev, true)); addEventListener("pointercancel", ev => lift(ev, false));
["touchstart", "touchend", "click"].forEach(n => wrap.addEventListener(n, stop, { capture:true, passive:false }));
/* the ring around the chosen troop, and spells that wait for Play */
const ring = el("i", { id:"trR" }); L.append(ring);
(function paint(){ requestAnimationFrame(paint); if(!TR.room || !S) return; if(TR.range) rangeShow = { id:"PL", until:performance.now() + 500 };
  L.querySelectorAll(".sp").forEach(q => q.remove()); if(!TR.play) scene.forEach(e => { const c = CARDS[e.k]; if(!c.spell) return; const [x, y, z] = toScreen(e.x, e.y), d = Math.max(56, (c.radius || 30) * 2 * z), q = el("i", { className:"sp", textContent:c.name }); q.style.cssText = `left:${x}px;top:${y}px;width:${d}px;height:${d}px;` + (e.s === "P" ? "border-color:#7fb0ff" : "border-color:#ff8a98"); L.append(q); });
  let us = []; if(sel){ us = sel.e ? alive(sel.e) : S.units.includes(sel.u) ? [sel.u] : []; if(!us.length && !(sel.e && CARDS[sel.e.k].spell && !TR.play)){ sel = null; tools(); status(); } }
  const tl = $$("trTool"); if(!sel){ ring.style.display = tl.style.display = "none"; return; } let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; const add = (x, y, r) => { x0 = Math.min(x0, x - r); x1 = Math.max(x1, x + r); y0 = Math.min(y0, y - r); y1 = Math.max(y1, y + r); };
  if(us.length) us.forEach(u => add(u.x, u.y - 6, u.r + 12)); else add(sel.e.x, sel.e.y, (CARDS[sel.e.k].radius || 30) + 6);
  const [cx, cy, z] = toScreen((x0 + x1) / 2, (y0 + y1) / 2), d = Math.max(x1 - x0, y1 - y0) * z; ring.style.display = "block"; ring.style.left = cx + "px"; ring.style.top = cy + "px"; ring.style.width = ring.style.height = Math.max(52, d) + "px";
  tl.style.display = drag && drag.on ? "none" : "flex"; const W = wrap.getBoundingClientRect(), w = tl.offsetWidth, h = tl.offsetHeight, half = Math.max(52, d) / 2 + 8, up = cy - half - h; tl.style.left = Math.max(W.left + 4, Math.min(W.right - w - 4, cx - w / 2)) + "px"; tl.style.top = (up > W.top + 40 ? up : cy + half) + "px"; })();
addEventListener("resize", () => TR.room && height()); setInterval(() => { if(TR.room && TR.play) status(); }, 150);
TR.api = { play, setUp, apply, body, toScreen, get scene(){ return scene; }, get sel(){ return sel; }, get meter(){ return meter; }, get drops(){ return drops; } };
apply(); setTimeout(setUp, 400);
})();
