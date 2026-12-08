// per-tick cost of the Challenger's brain (side P) in Chromium, CPU throttled. args: engine rate games laSlice
const { chromium } = require('playwright');
(async () => { const [eng, rate, games, sl] = [process.argv[2], +process.argv[3] || 1, +process.argv[4] || 2, +process.argv[5] || 0];
  const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + eng); await p.waitForTimeout(1500);
  const cdp = await p.context().newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate });
  const out = await p.evaluate(([games, sl]) => { var T = [], ab = window.aiBrain;
    window.aiBrain = function(dt, side){ if(side !== 'P' || ROLLING) return ab.apply(this, arguments); var t = performance.now(); var r = ab.apply(this, arguments); T.push(performance.now() - t); return r; };
    for(var s = 0; s < games; s++){ var c = JSON.parse(JSON.stringify(BOT_LEVELS.chlg[4]())); if(sl) c.laSlice = sl; var o = BOT_LEVELS.champ[4]();
      runDuel(1700000 + s, c, o, AI_DECKS[s % AI_DECKS.length].slice(), AI_DECKS[(s + 3) % AI_DECKS.length].slice()); }
    T.sort(function(a, b){ return a - b; }); var q = function(f){ return +T[Math.min(T.length - 1, Math.floor(T.length * f))].toFixed(2); };
    return { calls: T.length, p99: q(.99), p999: q(.999), max: +T[T.length - 1].toFixed(1), over5: T.filter(x => x > 5).length, over8: T.filter(x => x > 8).length, over17: T.filter(x => x > 16.7).length }; }, [games, sl]);
  console.log(JSON.stringify({ rate, laSlice: sl, ...out })); await b.close(); })().catch(e => { console.error(e.message.slice(0, 300)); process.exit(1); });
