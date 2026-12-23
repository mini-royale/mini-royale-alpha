const {load}=require("./cards/tests/engine.js"),vm=require("vm");const [i,n,N]=process.argv.slice(2).map(Number);
const gl=load("live.html"),gn=load("norm.html");const live=JSON.parse(vm.runInContext("JSON.stringify(CARDS)",gl));gn.__L=live;
vm.runInContext('Object.keys(__L).forEach(function(k){Object.keys(__L[k]).forEach(function(q){if(q!=="desc")CARDS[k][q]=__L[k][q]})})',gn);
const f=k=>`(function(){var P=[["chlg",5],["champ",5],["master",5],["medium",3],["champ",1],["easy",3]],lib=AI_DECKS.concat(CHLG_DECKS),all=Object.keys(CARDS).filter(function(q){return !CARDS[q].internal&&(typeof NEW_CARDS_2612==="undefined"||NEW_CARDS_2612.indexOf(q)<0)}).sort();
 var s=31000+${k}*13,r=mulberry(s);function rnd(){var a=all.slice(),d=[];while(d.length<8)d.push(a.splice(Math.floor(r()*a.length),1)[0]);return d}
 var a=${k}%3?rnd():lib[${k}%lib.length],b=${k}%3?rnd():lib[(${k}*7+3)%lib.length],pa=P[${k}%6],pb=P[(${k}*5+1)%6];var x=runDuel(s,BOT_LEVELS[pa[0]][pa[1]-1](),BOT_LEVELS[pb[0]][pb[1]-1](),a,b);return JSON.stringify([x.winner,S.tick,stateHash(),S.towersP.concat(S.towersE).map(function(t){return Math.round(t.hp)})])})()`;
let bad=0,c=0;for(let k=i;k<N;k+=n){const x=vm.runInContext(f(k),gl),y=vm.runInContext(f(k),gn);c++;if(c%10===0)console.log("ok so far",c-bad,"of",c);if(x!==y){bad++;console.log("DIFF",k,x,y)}}console.log("shard",i,"matches",c,"different",bad);
