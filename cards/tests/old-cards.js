// every existing card row must equal the live game, except owner-approved ones. node old-cards.js <live> <test>
const OK=["valkyrie"],SPEED={knight:31,musketeer:27,skeletons:40,giantskel:27},{load}=require("./engine.js"),vm=require("vm");
const [a,b]=process.argv.slice(2,4).map(f=>JSON.parse(vm.runInContext("JSON.stringify({C:CARDS,M:MASS,D:DRAW_R,A:AI_DECKS,H:CHLG_DECKS})",load(f))));
let bad=0;for(const k in a.C)for(const p of new Set([...Object.keys(a.C[k]),...Object.keys(b.C[k])]))if(JSON.stringify(a.C[k][p])!==JSON.stringify(b.C[k][p])){const ok=OK.includes(k)||p==="speed"&&SPEED[k]===b.C[k][p];if(!ok)bad++;console.log(ok?"approved":"NOT APPROVED",k,p,a.C[k][p],"->",b.C[k][p]);}
const SIZE=["pekka","royalgiant","giantskel","balloon","giant","golem"]; // drawing sizes the owner approved 12-23
for(const t of ["M","D"])for(const k in a[t])if(a[t][k]!==b[t][k]){if(t==="D"&&SIZE.includes(k)){console.log("approved size",k,a[t][k],"->",b[t][k]);continue}bad++;console.log("NOT APPROVED",t,k)}
const CH=[["berserker","log","minions","minipekka","skeletons","darkprince","speargobs","tombstone"],["berserker","rage","minions","minipekka","skelarmy","valkyrie","speargobs","tombstone"]]; // Challenger decks by the owner's rule, picked by the bot chat 12-24
if(JSON.stringify(a.A)!==JSON.stringify(b.A)||JSON.stringify(b.H)!==JSON.stringify(CH)){bad++;console.log("NOT APPROVED bot decks")}
console.log(Object.keys(a.C).length,"existing cards, unapproved changes:",bad);
