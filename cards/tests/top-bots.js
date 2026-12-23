// top-tier bots facing new cards, and holding them (custom bot deck). node top-bots.js <file> <shard> <shards> [matches]
const run=require("./lib.js")(process.argv[2]),[i,n,N]=[+process.argv[3],+process.argv[4],+(process.argv[5]||12)];
const nk=run("NEWK");let t=0,bad=0,errs={};
run(`var __n=0,__plays={};var __q=playCard;playCard=function(s,h){var k=S["hand"+s][h],r=__q.apply(this,arguments);if(r!==false&&ROLLING<=0)__plays[s+":"+k]=1;return r};var __b=aiBrain;var __err={};aiBrain=function(){try{return __b.apply(this,arguments)}catch(e){var m=(e.stack||"").split("\\n").slice(0,2).join("|").slice(0,220);__err[m]=(__err[m]||0)+1}};`);
for(let m=0;m<N;m++){if(m%n!==i)continue;t++;const d=[];for(let q=0;q<5;q++)d.push(nk[(m*4+q*2+(q>2?1:0))%15]);const nd=[...new Set(d)];["knight","musketeer","giant","hog","zap","valkyrie","cannon"].forEach(k=>{if(nd.length<8)nd.push(k)});
 const hold=m%2===1; const prof=["champProf(5)","chlgProf(5)","profForTier('master')"][m%3];
 try{run(`runDuel(${900+m},${hold?prof:'profForTier("medium")'},${prof},${JSON.stringify(nd)},${hold?JSON.stringify(nd):"AI_DECKS[2]"})`)}catch(e){bad++;console.log("CRASH",m,String(e.stack).slice(0,300))}}
const e=JSON.parse(run("JSON.stringify(__err)"));console.log("matches",t,"crashed",bad,"brain errors",JSON.stringify(e),"new cards played by the bot seat:",run(`Object.keys(__plays).filter(function(k){return k.charAt(0)==="E"&&NEWK.indexOf(k.slice(2))>=0}).map(function(k){return k.slice(2)}).join()`));
