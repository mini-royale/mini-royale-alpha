// node run.js <shard> <nShards> <out> [file] — Challenger L1-L4 (elixir-factor spread) vs Champion L5, own deck draw, seeds paired with the L5 run (1500100..1500199), both seats
const path='/home/user/mini-royale-alpha/training/claude-line/'; const { load } = require(path+'engine.js'); const vm=require('vm'), fs=require('fs');
const [shard,nS,out,file]=process.argv.slice(2); const g=load(file||'/home/user/mr-build/index.html'); const run=c=>vm.runInContext(c,g);
let k=0;
for(const lv of [1,2,3,4]) for(let i=0;i<100;i++){ if((k++)%+nS!==+shard) continue; const seed=1500100+i;
  for(const seat of ['P','E']){
    const r=JSON.parse(run(`(function(){ var sd=difficulty; difficulty="chlg"; var dc=effectiveAiDeck(${seed}); difficulty=sd; dc=(dc.deck||dc).slice();
      var dO=AI_DECKS[${seed}%AI_DECKS.length].slice(); var c=BOT_LEVELS.chlg[${lv-1}](), o=BOT_LEVELS.champ[4]();
      var r = "${seat}"==="P" ? runDuel(${seed},c,o,dc,dO) : runDuel(${seed},o,c,dO,dc); return JSON.stringify({winner:r.winner,ticks:r.ticks}); })()`));
    const s = r.winner===seat?1:((r.winner==='P'||r.winner==='E')?0:0.5);
    fs.appendFileSync(out, JSON.stringify({lv,seed,seat,s,ticks:r.ticks})+'\n'); } }
