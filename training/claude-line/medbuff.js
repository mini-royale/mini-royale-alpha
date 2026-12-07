// node run.js <shard> <nShards> <out> — Medium micro-buff: eMul +0.02 on every Medium level, before/after, paired seeds, both seats
const path='/home/user/mini-royale-alpha/training/claude-line/'; const { load } = require(path+'engine.js'); const vm=require('vm'), fs=require('fs');
const [shard,nS,out]=process.argv.slice(2); const g=load('/home/user/mr-build/index.html'); const run=c=>vm.runInContext(c,g);
const pairs=[['medium',4,'easy',4],['medium',0,'easy',4],['medium',4,'master',0],['medium',2,'easy',2]];
let k=0;
for(const [ta,la,tb,lb] of pairs) for(let i=0;i<100;i++) for(const buff of [0,1]){ if((k++)%+nS!==+shard) continue;
  const seed=1600000+i;
  for(const seat of ['P','E']){
    const r=JSON.parse(run(`(function(){ var a=JSON.parse(JSON.stringify(BOT_LEVELS.${ta}[${la}]())); if(${buff}) a.eMul=Math.round((a.eMul+0.02)*1000)/1000; var b=BOT_LEVELS.${tb}[${lb}]();
      var dA=AI_DECKS[${seed}%AI_DECKS.length].slice(), dB=AI_DECKS[(${seed}+7)%AI_DECKS.length].slice();
      var r = "${seat}"==="P" ? runDuel(${seed},a,b,dA,dB) : runDuel(${seed},b,a,dB,dA); return JSON.stringify({winner:r.winner,ticks:r.ticks}); })()`));
    const s = r.winner===seat?1:((r.winner==='P'||r.winner==='E')?0:0.5);
    fs.appendFileSync(out, JSON.stringify({pair:`${ta}${la+1}|${tb}${lb+1}`,buff,seed,seat,s,ticks:r.ticks})+'\n'); } }
