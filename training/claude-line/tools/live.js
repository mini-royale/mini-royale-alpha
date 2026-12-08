// live game loop frame times (rAF deltas) at CPU throttle; both sides bots (P = Champion L5 brain injected into the live step), E = Challenger L5. args: engine rate seconds
const { chromium } = require('playwright');
(async () => { const [eng, rate, secs] = [process.argv[2], +process.argv[3] || 4, +process.argv[4] || 60];
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 420, height: 860 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + eng + '?seed=' + (process.argv[5] || 1960001)); await p.waitForTimeout(2000);
  await p.evaluate(() => { window.__FORCE_SEED = +(new URLSearchParams(location.search).get("seed") || 1960001); mode = "ai"; difficulty = "chlg"; botLevel = 5; newMatch(null); window.__FORCE_SEED = null;
    var prof = BOT_LEVELS.champ[4](), os = step; step = function(dt){ if(!ROLLING && S && !S.over) aiBrain(dt, "P", prof); return os.apply(this, arguments); };
    window.__F = []; var last = performance.now(); (function f(){ var t = performance.now(); window.__F.push(t - last); last = t; requestAnimationFrame(f); })(); });
  const cdp = await p.context().newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate });
  await p.waitForTimeout(secs * 1000); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
  const r = await p.evaluate(() => { var F = __F.slice(5).sort(function(a, b){ return a - b; }), q = function(x){ return +F[Math.floor(F.length * x)].toFixed(1); };
    return { frames: F.length, p50: q(.5), p95: q(.95), p99: q(.99), max: +F[F.length - 1].toFixed(0), over34: F.filter(x => x > 34).length, over50: F.filter(x => x > 50).length, over100: F.filter(x => x > 100).length, tick: S.tick, over: S.over }; });
  console.log(JSON.stringify({ eng: eng.split('/').pop(), rate, ...r, pageerrors: errs.length })); await b.close(); })();
