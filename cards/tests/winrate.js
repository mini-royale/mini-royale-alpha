// How much does a card help a deck? Same bot on both sides; one side swaps its closest-cost troop/building for the card. Both seats, same seeds.
// node winrate.js <file> <shard> <shards> <seedsPerCard> <out> [only,these,cards]
const ONLY=process.argv[7]&&process.argv[7].split(",");
const run=require("./lib.js")(process.argv[2]),fs=require("fs");const [i,n,N]=[+process.argv[3],+process.argv[4],+process.argv[5]],out=process.argv[6];
const NEW=["skelarmy","minionhorde","threemusk","goblinhut","barbhut","tesla","darkprince","icewizard","princess","rocket","poison"],OLD=["knight","valkyrie","prince","musketeer","wizard","minipekka","infernotower","tombstone","fireball","minions","barbarians"];
run(`var __u={};var __pp=playCard;playCard=function(s,h){var k=S["hand"+s][h],r=__pp.apply(this,arguments);if(r!==false&&ROLLING<=0)__u[s+k]=(__u[s+k]||0)+1;return r}`);
let q=0;for(let s=0;s<N;s++)for(const c of ONLY||[...NEW,...OLD])for(const seat of ["P","E"]){if(q++%n!==i)continue;
 const r=JSON.parse(run(`(function(){var d=AI_DECKS[${s}%AI_DECKS.length].slice(),c="${c}",C=CARDS[c];if(d.indexOf(c)>=0){d=AI_DECKS.filter(function(x){return x.indexOf(c)<0})[${s}%AI_DECKS.filter(function(x){return x.indexOf(c)<0}).length].slice()}
  var b=-1,bd=99;d.forEach(function(k,i){var K=CARDS[k];if(!!K.spell!==!!C.spell)return;if(K.buildingsOnly&&!C.buildingsOnly)return;var x=Math.abs(K.cost-C.cost);if(x<bd){bd=x;b=i}});var e=d.slice(),rep=d[b];e[b]=c;__u={};
  var p=champProf(3);runDuel(${70000+s*31},p,p,"${seat}"==="P"?e:d,"${seat}"==="P"?d:e);return JSON.stringify({w:S.winner==="${seat}"?1:S.winner==="D"?0.5:0,u:__u["${seat}"+c]||0,rep:rep,t:S.tick})})()`));
 fs.appendFileSync(out,JSON.stringify({c,s,seat,...r})+"\n");}
