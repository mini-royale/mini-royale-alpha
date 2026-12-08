const { chromium } = require('playwright'); const vm = require('vm');
const ENG = '/home/user/mr-build/index.html', N = 3;
const body = `(function(){ var out = []; for(var s = 0; s < ${N}; s++){ var c = BOT_LEVELS.chlg[4](), o = BOT_LEVELS.champ[4]();
  var r = runDuel(1950000 + s, c, o, AI_DECKS[s % AI_DECKS.length].slice(), AI_DECKS[(s + 5) % AI_DECKS.length].slice());
  out.push([r.winner, r.ticks, r.hpP, r.hpE, r.crownsP, r.crownsE, typeof stateHash === 'function' ? stateHash() : 0].join(':')); } return out.join(' | '); })()`;
(async () => { const b = await chromium.launch(), res = [];
  for(let k = 0; k < 2; k++){ const p = await b.newPage(); await p.goto('file://' + ENG); await p.waitForTimeout(1500); res.push(await p.evaluate(body)); await p.close(); }
  await b.close();
  const { load } = require('/home/user/mini-royale-alpha/training/claude-line/engine.js'); const g = load(ENG); res.push(vm.runInContext(body, g));
  res.forEach((r, i) => console.log(['browser#1', 'browser#2', 'node'][i], r)); console.log('IDENTICAL', res.every(r => r === res[0]));
  console.log('slice default', vm.runInContext('LA_SLICE_DEFAULT', g)); })();
