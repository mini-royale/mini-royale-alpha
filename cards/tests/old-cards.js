// every existing card row must equal the live game, except owner-approved ones. node old-cards.js <live> <test>
const OK=["valkyrie"],{load}=require("./engine.js"),vm=require("vm");
const [a,b]=process.argv.slice(2,4).map(f=>JSON.parse(vm.runInContext("JSON.stringify({C:CARDS,M:MASS,D:DRAW_R,A:AI_DECKS,H:CHLG_DECKS})",load(f))));
let bad=0;for(const k in a.C)for(const p of new Set([...Object.keys(a.C[k]),...Object.keys(b.C[k])]))if(JSON.stringify(a.C[k][p])!==JSON.stringify(b.C[k][p])){const ok=OK.includes(k);if(!ok)bad++;console.log(ok?"approved":"NOT APPROVED",k,p,a.C[k][p],"->",b.C[k][p]);}
for(const t of ["M","D"])for(const k in a[t])if(a[t][k]!==b[t][k]){bad++;console.log("NOT APPROVED",t,k)}
if(JSON.stringify([a.A,a.H])!==JSON.stringify([b.A,b.H])){bad++;console.log("NOT APPROVED bot decks")}
console.log(Object.keys(a.C).length,"existing cards, unapproved changes:",bad);
