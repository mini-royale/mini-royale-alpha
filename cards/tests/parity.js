// parity: matches without new cards, BV40 vs test build, same seeds
const {load}=require("./engine.js"),vm=require("vm"),fs=require("fs");
const files=process.argv.slice(2,4),N=+process.argv[4]||8;
const res=files.map(f=>{const g=load(f);return JSON.parse(vm.runInContext(`(function(){var out=[],P=[champProf(5),profForTier("medium")];var ks=Object.keys(CHAMP_GENS);
 for(var i=0;i<${N};i++){var a=AI_DECKS[i%AI_DECKS.length],b=CHLG_DECKS[i%CHLG_DECKS.length];var r=runDuel(1000+i*77,P[i%2],P[(i+1)%2],a,b);out.push([r.winner,S.tick,stateHash()]);}return JSON.stringify(out)})()`,g))});
let bad=0;res[0].forEach((x,i)=>{if(JSON.stringify(x)!==JSON.stringify(res[1][i])){bad++;console.log(i,x,res[1][i])}});console.log("matches",N,"different",bad,res[0].slice(0,3));
