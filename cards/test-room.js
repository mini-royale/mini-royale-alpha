/* TEST ROOM: sandbox around the real game. Loaded after the game script; TR and TR_K are defined before it (see make-test-room.py). Never part of the live game. */
(function(){
const $$ = id => document.getElementById(id), D0 = JSON.parse(JSON.stringify(CARDS)), M0 = JSON.parse(JSON.stringify(MASS)), K0 = Object.assign({}, TR_K);
const el = (t, a, h) => { const e = document.createElement(t); Object.assign(e, a || {}); if(h != null) e.innerHTML = h; return e; };
const cards = Object.keys(CARDS).filter(k => !CARDS[k].internal && k !== "mirror").sort((a, b) => CARDS[a].name < CARDS[b].name ? -1 : 1);
const SPECIAL = { zerk:{ name:"Berserker knocks", rows:[
  ["gapL", "Seconds between big knocks: normal and big troops", .15, 3, .05], ["gapS", "Seconds between big knocks: small troops", .15, 2, .05], ["dist", "How far a big knock pushes (1 = now)", 0, 3, .05], ["shove", "Small push on every other hit (1 = now)", 0, 3, .05], ["twirl", "Spin on every ... big knock", 1, 12, 1]] },
  tower:{ name:"Princess Towers", rows:[["ahead", "Reach straight ahead (166 = where the bridge ends)", 80, 260, 2], ["side", "Reach to the side", 120, 320, 5], ["tdmg", "Damage of one arrow", 0, 400, 1], ["tcd", "Seconds between arrows", .2, 3, .05], ["thp", "Health", 200, 6000, 50]] } };
const QUICK = [["zerk", "gapL", "Berserker: "], ["zerk", "gapS", "Berserker: "], ["tombstone", "spawnCd", "Tombstone: "], ["goblinhut", "spawnCd", "Goblin Hut: "], ["barbhut", "spawnCd", "Barbarian Hut: "], ["witch", "spawnCd", "Witch: "]];
const ROWS = [["hp", "Health"], ["shield", "Shield"], ["dmg", "Damage of one hit"], ["towerDmg", "Damage on towers"], ["atkSpd", "Seconds between hits"], ["speed", "Walking speed"], ["range", "Reach"], ["sight", "How far it sees"], ["count", "How many come out"], ["splash", "Splash size"], ["radius", "Spell size"], ["spawnCd", "Seconds between waves"], ["spawnCount", "Troops in a wave"], ["deathSpawnCount", "Troops when it falls"], ["spawnSight", "How close an enemy must be"], ["lifetime", "Seconds it lasts"], ["deathBomb", "Bomb damage"], ["mass", "Weight (heavy = hard to push)"]];
const INT = { count:1, spawnCount:1, deathSpawnCount:1, hp:1, shield:1, dmg:1, towerDmg:1, deathBomb:1, twirl:1, tdmg:1, thp:1, ahead:1, side:1 };
let mine = {}, scene = [], playing = null, seed = 7, moved = {}, meter = { t:0, dP:0, dE:0, kn:0, far:0, who:"" }, lastSp = 1; window.__fsToastShown = true; __fsTried = true;
Object.assign(TR, { room:true, sp:1, side:"E", pick:"knight", use:true, shoot:false, live:false, range:false, bot:false, grp:"quick", tab:"place" });
const KEY = "mr-testroom-v1"; try{ const s = JSON.parse(localStorage.getItem(KEY) || "null"); if(s && s.mine) mine = s.mine; }catch(e){}
const save = () => { try{ localStorage.setItem(KEY, JSON.stringify({ mine })); }catch(e){} };
const base = (g, f) => SPECIAL[g] ? K0[f] : f === "mass" ? (M0[g] || 3) : D0[g][f];
const val = (g, f) => mine[g] && mine[g][f] != null ? mine[g][f] : base(g, f);
function apply(){ for(const k in D0) for(const [f] of ROWS){ if(f === "mass"){ if(M0[k] != null || (mine[k] && mine[k].mass != null)) MASS[k] = TR.use ? val(k, f) : (M0[k] || 3); } else if(D0[k][f] != null) CARDS[k][f] = TR.use ? val(k, f) : D0[k][f]; }
  TR_K.shape = TR.use ? val("tower", "shape") : 0; for(const g in SPECIAL) for(const [f] of SPECIAL[g].rows) TR_K[f] = TR.use ? val(g, f) : K0[f];
  if(S && S.towersP) S.towersP.concat(S.towersE).forEach(t => { if(t.king) return; t.range = TR_K.side; t.dmg = TR_K.tdmg; t.atkSpd = TR_K.tcd; if(t.max !== TR_K.thp && t.alive){ t.hp = Math.max(1, Math.round(t.hp / t.max * TR_K.thp)); t.max = TR_K.thp; } }); }
const zero = () => { moved = {}; meter = { t:0, dP:0, dE:0, kn:0, far:0, who:"" }; };
function fresh(){ window.__FORCE_SEED = seed; challengeCode = ""; difficulty = "easy"; mode = "ai"; mrTestMode = true; window.__mrMenuOpen = false; if(typeof mrPause !== "undefined" && mrPause.on) mrSetPaused(false); newMatch(); window.__FORCE_SEED = null; S.botManual = true; S.units.length = 0; zero(); apply(); document.body.classList.toggle("troom", TR.room); setTimeout(fitArena, 30); }
function put(q){ const c = CARDS[q.k]; if(!c) return; if(c.spell) castSpell(q.s, q.k, q.x, q.y); else if(c.building) deployUnit(q.s, q.k, tileCenter(q.x, 17), q.y, 1, 1); else deployUnit(q.s, q.k, q.x, q.y, 0, 1); }
/* the game's own step and bot, wrapped */
const step0 = step, think0 = aiThink;
aiThink = function(dt){ if(TR.room && !TR.bot) return; return think0(dt); };
step = function(dt){
  if(!TR.room || !S || ROLLING > 0) return step0(dt);
  S.t = 180; S.ot = false; S.elixirP = 10; if(!TR.bot) S.elixirE = 5;
  const T = S.towersP.concat(S.towersE); T.forEach(t => { if(!TR.shoot) t.cd = Math.max(t.cd, .5); });
  if(playing){ while(playing.length && playing[0].at <= S.tick) put(playing.shift()); if(!playing.length) playing = null; }
  const U = S.units.slice(), h = U.map(u => [u.hp + (u.shield || 0), u.lastFlingT]), th = T.map(t => t.hp);
  const r = step0(dt);
  U.forEach((u, i) => { const lost = h[i][0] - Math.max(0, u.hp) - (u.shield || 0); if(lost > 0){ meter[u.side === "P" ? "dE" : "dP"] += lost; if(TR.live) u.hp = u.max; }
    if(u.lastFlingT !== h[i][1]){ meter.kn++; if(!moved[u.uid]) moved[u.uid] = [u.x, u.y]; }
    const m = moved[u.uid]; if(m){ const d = Math.hypot(u.x - m[0], u.y - m[1]); if(d > meter.far){ meter.far = d; meter.who = CARDS[u.key].name; } } });
  T.forEach((t, i) => { if(t.hp < th[i]){ meter[t.side === "P" ? "dE" : "dP"] += th[i] - t.hp; if(TR.live && t.alive) t.hp = t.max; } });
  if(TR.range) rangeShow = { id:"PL", until:performance.now() + 500 };
  meter.t += dt; return r; };
/* screen */
document.head.append(el("style", {}, `
body.troom .topbar,body.troom footer,body.troom #handRow,body.troom #elixirRow,body.troom .hud,body.troom #logLine,body.troom #emoteBtn,body.troom #emotePanel,body.troom #mrBtnCol{display:none!important}
#trP{display:none;position:fixed;z-index:44;left:0;right:0;bottom:0;background:var(--panel);border-top:2px solid var(--gold);color:var(--ink);padding:8px 10px max(8px,env(safe-area-inset-bottom));font:600 15px/1.35 Nunito,system-ui,sans-serif;touch-action:manipulation}
body.troom #trP{display:block} body.troom.battling #battleCol.on{padding-bottom:var(--trh,230px)!important;box-sizing:border-box}
#trP button,#trP select{font:800 15px/1.1 "Baloo 2",Nunito,sans-serif;min-height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--panel2);color:var(--ink);padding:0 12px;cursor:pointer}
#trP button.on{border-color:var(--gold);background:#3a3410;color:#ffe9a8} #trP button.go{background:linear-gradient(180deg,#ffd34d,#f5a623);color:#4a2c00;border:0}
#trP button:focus-visible,#trP select:focus-visible,#trP input:focus-visible{outline:3px solid #8fd3ff;outline-offset:1px}
#trP .trr:first-child button{padding:0 6px} .trr{display:flex;gap:6px;align-items:center;margin-top:7px} .trr>*{flex:1 1 0;min-width:0} .trr>.fix{flex:0 0 auto}
.trs{display:flex;gap:6px;overflow-x:auto;margin-top:7px;padding-bottom:3px;touch-action:pan-x;overscroll-behavior:contain} .trs button{flex:0 0 74px;padding:4px 2px!important;min-height:78px!important;font-size:12px!important;display:grid;justify-items:center;align-content:center;gap:2px} .trs canvas{width:46px;height:46px;pointer-events:none}
#trB{max-height:min(34dvh,300px);overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y}
.trn{padding:7px 0;border-top:1px solid var(--line)} .trn label{display:flex;justify-content:space-between;gap:10px} .trn b{color:#ffd34d;white-space:nowrap} .trn .ch{color:#7dffb0}
.trn div{display:grid;grid-template-columns:48px minmax(0,1fr) 48px;gap:8px;align-items:center;margin-top:4px} .trn input{width:100%;height:36px;accent-color:#ffd34d;touch-action:pan-y}
#trM{color:var(--muted);font-size:14px;min-height:1.4em;margin-top:6px} #trT{width:100%;height:90px;font:14px/1.4 ui-monospace,monospace;background:#0a1020;color:var(--ink);border:1px solid var(--line);border-radius:10px;margin-top:7px}
#trBack{position:fixed;z-index:49;left:8px;top:52px;min-height:44px;border-radius:12px;border:2px solid var(--gold);background:rgba(10,16,32,.92);color:#ffe9a8;font:800 14px "Baloo 2",sans-serif;padding:0 12px;cursor:pointer} body.troom #trBack{display:none}
@media(min-width:820px){#trP{left:auto;top:0;width:380px;border-top:0;border-left:2px solid var(--gold);overflow-y:auto} body.troom.battling #battleCol.on{padding-bottom:0!important;padding-right:380px!important} #trB{max-height:none}}`));
const P = el("section", { id:"trP" }), back = el("button", { id:"trBack", type:"button", textContent:"← Test room" }); P.setAttribute("aria-label", "Test room controls"); document.body.append(P, back);
P.innerHTML = `<div class="trr" style="margin-top:0"><button id="trPlay" class="go" type="button">Pause</button><button id="trSt" type="button">Step</button><button id="trSp" type="button">1×</button><button id="trAg" type="button">Again</button><button id="trCl" type="button">Clear</button></div>
<div id="trM" role="status"></div><div class="trr"><button id="tabplace" type="button">Place cards</button><button id="tabnums" type="button">Numbers</button><button id="tabmore" type="button">More</button></div><div id="trB"></div>`;
const fmt = v => v == null ? "–" : String(Math.round(v * 100) / 100);
function meterText(){ $$("trM").textContent = `${meter.t.toFixed(1)} s · blue dealt ${Math.round(meter.dP)} · red dealt ${Math.round(meter.dE)}` + (meter.kn ? ` · big knocks ${meter.kn} · ${meter.who} driven ${Math.round(meter.far)}` : ""); }
function height(){ const w = innerWidth >= 820; document.documentElement.style.setProperty("--trh", (w ? 0 : P.offsetHeight) + "px"); fitArena(); }
function bar(){ $$("trPlay").textContent = TR.sp ? "Pause" : "Play"; $$("trSp").textContent = (TR.sp || lastSp) + "×"; for(const t of ["place", "nums", "more"]) $$("tab" + t).classList.toggle("on", TR.tab === t); }
const unset = (g, f) => { if(!mine[g]) return; const o = {}; for(const q in mine[g]) if(q !== f) o[q] = mine[g][q]; const m = {}; for(const q in mine) if(q !== g) m[q] = mine[q]; if(Object.keys(o).length) m[g] = o; mine = m; };
function row(g, r, pre){ const f = r[0], b = base(g, f), v = val(g, f), sp = !!SPECIAL[g], i = INT[f];
  const lo = sp ? r[2] : f === "count" || f === "deathSpawnCount" || f === "spawnCount" ? 0 : i ? Math.round(b * .2) : Math.round(b * 20) / 100, hi = sp ? r[3] : f === "count" || f === "deathSpawnCount" || f === "spawnCount" ? Math.max(12, b * 2) : Math.max(1, Math.round(b * 2.5 * 100) / 100), st = sp ? r[4] : i ? (b > 400 ? 10 : 1) : b >= 10 ? 1 : .05;
  const d = el("div", { className:"trn" }, `<label for="r-${pre ? g + "-" : ""}${f}"><span>${(pre || "") + r[1]}</span><b class="${v !== b ? "ch" : ""}"></b></label><div><button type="button" aria-label="Less">−</button><input type="range" id="r-${pre ? g + "-" : ""}${f}" min="${lo}" max="${hi}" step="any"><button type="button" aria-label="More">+</button></div>`);
  const inp = d.querySelector("input"), out = d.querySelector("b"), show = x => { out.textContent = fmt(x) + (x !== b ? "  (was " + fmt(b) + ")" : ""); out.className = x !== b ? "ch" : ""; };
  const set = (x, keep) => { x = Math.min(hi, Math.max(lo, x)); x = i ? Math.round(x) : Math.round(x * 100) / 100; if(Math.abs(x - b) < st * .4) x = b; mine[g] = mine[g] || {}; if(x === b) delete mine[g][f]; else mine[g][f] = x; if(!Object.keys(mine[g]).length) delete mine[g]; TR.use = true; apply(); save(); show(x); if(!keep) inp.value = x; };
  inp.value = v; show(v); inp.oninput = () => set(+inp.value, true); const bt = d.querySelectorAll("button"); bt[0].onclick = () => set(val(g, f) - st); bt[1].onclick = () => set(val(g, f) + st); return d; }
const btn = (t, f, on) => { const b = el("button", { type:"button", textContent:t, onclick:f }); if(on) b.className = "on"; return b; }, line = (...a) => { const d = el("div", { className:"trr" }); d.append(...a); return d; };
const report = () => { const o = []; for(const g in mine) for(const f in mine[g]){ if(f === "shape"){ o.push("Princess Towers: range shape live -> new (48)"); continue; } const n = SPECIAL[g] ? SPECIAL[g].name : D0[g].name, r = (SPECIAL[g] ? SPECIAL[g].rows : ROWS).find(q => q[0] === f); o.push(`${n}: ${r[1]} ${fmt(base(g, f))} -> ${fmt(mine[g][f])}`); } return o.length ? "MY CHANGES (" + TR.ver + ", live -> mine)\n" + o.join("\n") : ""; };
function body(){ const B = $$("trB"); B.textContent = "";
  if(TR.tab === "place"){
    B.append(line(btn("Blue (you)", () => { TR.side = "P"; body(); }, TR.side === "P"), btn("Red (enemy)", () => { TR.side = "E"; body(); }, TR.side === "E"), btn("Undo", () => { scene.pop(); again(); })));
    const s = el("div", { className:"trs" }); cards.forEach(k => { const b = btn("", () => { TR.pick = k; s.querySelectorAll("button").forEach(q => q.classList.toggle("on", q === b)); }, TR.pick === k), c = el("canvas", { width:92, height:92 }); b.append(c, el("span", { textContent:CARDS[k].name })); s.append(b); try{ drawPortrait(c, k, "P"); }catch(e){} }); B.append(s);
    const on = s.querySelector(".on"); if(on) setTimeout(() => s.scrollLeft = on.offsetLeft - 90, 0);
  } else if(TR.tab === "nums"){
    const sel = el("select", { id:"trG" }); sel.setAttribute("aria-label", "What to change"); sel.append(new Option("The ones you are tuning", "quick")); for(const g in SPECIAL) sel.append(new Option(SPECIAL[g].name, g)); cards.forEach(k => sel.append(new Option(CARDS[k].name, k))); sel.value = TR.grp; sel.onchange = () => { TR.grp = sel.value; body(); };
    B.append(line(sel, btn(TR.use ? "Using: my numbers" : "Using: live game", () => { TR.use = !TR.use; apply(); body(); }, TR.use)));
    const g = TR.grp; if(g === "tower") B.append(line(btn("Range shape: " + (val("tower", "shape") ? "new (48)" : "live game"), () => { if(val("tower", "shape")){ unset("tower", "shape"); unset("tower", "ahead"); } else mine.tower = Object.assign({}, mine.tower, { shape:1, ahead:166 }); TR.use = true; apply(); save(); body(); }, !!val("tower", "shape"))));
    if(g === "quick") QUICK.forEach(q => { if(SPECIAL[q[0]] || D0[q[0]] && D0[q[0]][q[1]] != null) B.append(row(q[0], (SPECIAL[q[0]] ? SPECIAL[q[0]].rows : ROWS).find(r => r[0] === q[1]), q[2])); }); else (SPECIAL[g] ? SPECIAL[g].rows : ROWS.filter(r => r[0] === "mass" ? !D0[g].spell && !D0[g].building : D0[g][r[0]] > 0 && !(r[0] === "atkSpd" && D0[g][r[0]] > 50) && !(r[0] === "sight" && D0[g][r[0]] > 900))).forEach(r => B.append(row(g, r)));
    B.append(line(btn(g === "quick" ? "Reset these" : "Reset this card", () => { if(g === "quick") QUICK.forEach(q => unset(q[0], q[1])); else for(const f in mine[g] || {}) unset(g, f); apply(); save(); body(); }), btn("Reset all to live", () => { mine = {}; apply(); save(); body(); })));
  } else {
    const tg = (n, k, f) => btn(n + ": " + (TR[k] ? "on" : "off"), () => { TR[k] = !TR[k]; if(f) f(); body(); }, TR[k]);
    B.append(line(tg("Towers shoot", "shoot"), tg("Nobody dies", "live", zero)), line(tg("Show tower reach", "range", () => { if(!TR.range) rangeShow = null; }), tg("Red bot plays", "bot")));
    B.append(line(btn("Try: Berserker 1.8× knocks", () => { mine.zerk = { gapL:.75, gapS:.6 }; TR.use = true; apply(); save(); TR.tab = "nums"; TR.grp = "zerk"; body(); }), btn("Show me an example", example)), line(btn("Heal towers", () => S.towersP.concat(S.towersE).forEach(q => { if(q.alive) q.hp = q.max; })), btn("See my changes: " + Object.keys(mine).reduce((q, g) => q + Object.keys(mine[g]).length, 0), () => $$("trT").scrollIntoView({ block:"nearest" }))));
    B.append(line(btn("Real match with my numbers", () => { TR.room = false; TR.sp = 1; TR.use = true; difficulty = TR.lvl || "chlg"; mode = "ai"; mrTestMode = true; document.body.classList.remove("troom"); rangeShow = null; newMatch(); apply(); setTimeout(fitArena, 30); })));
    const t = el("textarea", { id:"trT", readOnly:true }); t.value = report() || "No changes yet. Everything is as in the live game."; const c = btn("Copy my list for Claude", () => { t.focus(); t.select(); const ok = () => { c.textContent = "Copied. Paste it in the chat"; setTimeout(() => c.textContent = "Copy my list for Claude", 3500); }; try{ navigator.clipboard.writeText(t.value).then(ok, () => { if(document.execCommand("copy")) ok(); else c.textContent = "Hold the text to copy it"; }); }catch(e){ c.textContent = "Hold the text to copy it"; } }); B.append(line(c), t);
  } bar(); height(); }
function again(){ fresh(); playing = scene.map(q => Object.assign({}, q)); if(!TR.sp){ TR.sp = lastSp; } bar(); }
function example(){ scene = [{ at:5, k:"knight", s:"P", x:118, y:470 }, { at:5, k:"berserker", s:"E", x:118, y:330 }]; TR.live = true; TR.shoot = false; again(); body(); }
$$("trPlay").onclick = () => { if(TR.sp){ lastSp = TR.sp; TR.sp = 0; } else TR.sp = lastSp; bar(); };
$$("trSp").onclick = () => { const L = [1, .5, .25, 2], c = TR.sp || lastSp; lastSp = L[(L.indexOf(c) + 1) % L.length]; TR.sp = lastSp; bar(); };
$$("trSt").onclick = () => { if(TR.sp){ lastSp = TR.sp; TR.sp = 0; bar(); } for(let i = 0; i < 6; i++) step(1/60); }; $$("trAg").onclick = again; $$("trCl").onclick = () => { scene = []; playing = null; fresh(); };
for(const t of ["place", "nums", "more"]) $$("tab" + t).onclick = () => { TR.tab = t; body(); };
back.onclick = () => { TR.room = true; const o = $$("endOverlay"); if(o) o.classList.remove("on"); again(); body(); };
/* a tap on the arena places the chosen card */
const wrap = $$("arenaWrap"), stop = e => { if(TR.room){ e.stopPropagation(); e.preventDefault(); } };
wrap.addEventListener("pointerdown", e => { if(!TR.room) return; stop(e); if(e.target !== arena) return; const p = arenaPos(e), q = { at:S.tick, k:TR.pick, s:TR.side, x:Math.round(Math.max(8, Math.min(AW - 8, p.x))), y:Math.round(Math.max(8, Math.min(AH - 8, p.y))) }; scene.push(q); put(q); }, true);
["pointermove", "pointerup", "pointercancel", "touchstart", "touchend", "click"].forEach(n => wrap.addEventListener(n, stop, { capture:true, passive:false }));
addEventListener("resize", () => TR.room && height()); setInterval(() => { if(TR.room) meterText(); }, 150);
TR.api = { again, example, apply, body, get scene(){ return scene; }, get meter(){ return meter; }, set mine(v){ mine = v; apply(); } };
apply(); setTimeout(() => { example(); body(); }, 400);
})();
