// Does the deck learning help? A bot plays the player's seat with one fixed deck; the Champion/Challenger bot picks decks the old way or by learning. node learn-sim.js <file> <shard> <shards> <players> <matches> <tier> <out>
const run=require("./lib.js")(process.argv[2]),fs=require("fs");const [i,n,P,M]=process.argv.slice(3,7).map(Number),tier=process.argv[7],out=process.argv[8];
for(let p=0;p<P;p++)for(const how of ["old","learn"]){if((p*2+(how==="learn"))%n!==i)continue;
 run(`var __o={champ:{run:0,m:[]},chlg:{run:0,m:[]}}`);
 for(let k=0;k<M;k++){const r=JSON.parse(run(`(function(){var seed=${500000+p*1000+k},T="${tier}",me=TOP_DECKS[${p}%TOP_DECKS.length],pk=${how==="learn"}?aiLearnPick(T,seed,__o):null;
  if(!pk){difficulty=T;window.__HEADLESS=true;pk={d:effectiveAiDeck(seed).deck,p:0.5,x:0}} var q=champProf(5);var w=runDuel(seed,q,q,me,pk.d).winner,res=w==="E"?1:w==="P"?0:0.5;if(${how==="learn"})aiLearnAdd(__o,T,pk,res);return JSON.stringify({res:res,x:pk.x||0,d:pk.d.join()})})()`));
  fs.appendFileSync(out,JSON.stringify({p,how,k,tier,...r})+"\n");}}
