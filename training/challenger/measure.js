// node run.js <shard> <nShards> <out>  — Challenger L5 vs Master L5 and Champion L5 on BV17, paired seeds, both seats
const path='/home/user/mini-royale-alpha/training/claude-line/'; const { load } = require(path+'engine.js'); const vm=require('vm'), fs=require('fs');
const [shard,nS,out]=process.argv.slice(2); const g=load('/home/user/mr-build/index.html'); const run=c=>vm.runInContext(c,g);
for(let i=0;i<200;i++){ if(i%+nS!==+shard) continue;
  const seed=1500000+i, opp = i<100 ? 'master' : 'champ';
  for(const seat of ['P','E']){
    const r=JSON.parse(run(`(function(){ var sd=difficulty; difficulty="chlg"; var dc=effectiveAiDeck(${seed}); difficulty=sd; dc=(dc.deck||dc).slice();
      var dO=AI_DECKS[${seed}%AI_DECKS.length].slice(); var c=BOT_LEVELS.chlg[4](), o=BOT_LEVELS.${opp}[4]();
      var r = "${seat}"==="P" ? runDuel(${seed},c,o,dc,dO) : runDuel(${seed},o,c,dO,dc);
      var d=null; if(/King/.test(r.reason||"")&&(r.winner==="P"||r.winner==="E")){ var L=r.winner==="P"?"E":"P", el=S["elixir"+L], h=S["hand"+L]||[]; var mc=Math.min.apply(null,h.map(function(k){return CARDS[k]?CARDS[k].cost:99;})); d={side:L,hit:el>=mc}; }
      return JSON.stringify({winner:r.winner,cP:r.crownsP,cE:r.crownsE,ticks:r.ticks,dwa:d,deckC:dc.join(",")}); })()`));
    fs.appendFileSync(out, JSON.stringify(Object.assign({seed,opp,seat},r))+'\n'); } }
