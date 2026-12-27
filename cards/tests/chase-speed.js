// the three bridge fights in the test room: she follows a push at 1.5x (Muse's idea) or 1x her run speed (unit chaser). node chase-speed.js <room.html>
const { chromium } = require("playwright"); (async () => { const b = await chromium.launch(), p = await b.newPage({ viewport:{ width:390, height:844 } }); await p.goto("file://" + process.argv[2]); await p.waitForTimeout(3000);
console.log(await p.evaluate(() => { const out = []; Object.assign(CARDS.berserker, { dmg:179, atkSpd:.199 }); TR_K.push = 1;
for(const k of ["giantskel", "golem", "knight"]) for(const ch of [1.5, 1]){ const A = [0, 0, 0, 0, 0, 0], N = 12; let died = 0, px = {};
  for(let q = 0; q < N; q++){ const a = TR.api.scene; a.length = 0; a.push({ k, s:"E", x:422 + (q % 5 - 2), y:390 - q % 4, hp:0 }, { k:"berserker", s:"P", x:422, y:456 + q % 3, hp:0 }); TR.api.play(); TR.sp = 0; TR_K.chase = ch;
    const v = S.units.find(u => u.key === k), z = S.units.find(u => u.key === "berserker"); let t0 = null, y0 = 0, hp0 = z.hp, gap = 0, n = 0, last = 0, normal = [], back = 0, prev = v.hp, pz = z.hp;
    for(let i = 0; i < 1500 && v.hp > 0 && z.hp > 0; i++){ step(1 / 60); if(v.slapN && t0 === null){ t0 = i; y0 = v.y; } if(t0 !== null){ n++; if(tDist(z, v) > Math.max(CARDS.berserker.range, (v.r || 13) - 3) + (v.r || 13)) gap++; } if(z.hp < pz && z.lastHitBy === v.uid) back++; pz = z.hp; }
    if(v.hp <= 0) died++; A[0] += n / 60; A[1] += gap / 60; A[2] += v.slapN || 0; A[3] += y0 - v.y; A[4] += Math.max(0, z.hp); A[5] += (v.max - Math.max(0, v.hp)) / (n / 60); }
  out.push(k.padEnd(10) + " follows x" + ch + ": he dies " + died + "/" + N + ", " + (A[0] / N).toFixed(2) + " s after her first slap, out of her reach " + (A[1] / N).toFixed(2) + " s, slaps " + (A[2] / N).toFixed(1) + ", moved back " + Math.round(A[3] / N) + " px, her health left " + Math.round(A[4] / N) + ", real damage a second " + Math.round(A[5] / N)); }
return out.join("\n"); })); await b.close(); })();
