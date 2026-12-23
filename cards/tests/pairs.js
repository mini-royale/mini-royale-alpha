// each new card vs every existing card, both sides, with snapshot/restore replay check. shard i/n
const run=require("./lib.js")(process.argv[2]),[i,n]=[+process.argv[3],+process.argv[4]];
const keys=run("Object.keys(CARDS).filter(function(k){return !CARDS[k].internal})");
const nk=run("NEWK"); let c=0,bad=0,stuck={},done=0;
for(const a of nk) for(const b of keys) for(const sd of ["P","E"]){ if(c++%n!==i) continue; done++;
 try{ const r=JSON.parse(run(`(function(){ var sd="${sd}",fo=sd==="P"?"E":"P";
 fresh(${100+c}); if("${a}"==="mirror") put(sd,"giant",118,my(sd,600)); if("${b}"==="mirror") put(fo,"giant",118,my(fo,600));
 var sp=function(k){return CARDS[k].spell&&k!=="mirror"};
 put(sd,"${a}",130,sp("${a}")?my(sd,330):my(sd,470)); put(fo,"${b}",130,sp("${b}")?my(fo,330):my(fo,470));
 var bad=""; function chk(){S.units.forEach(function(u){if(!isFinite(u.x)||!isFinite(u.y)||!isFinite(u.hp)||u.x<-80||u.x>AW+80||u.y<-80||u.y>AH+80)bad="pos "+u.key})}
 for(var i=0;i<150;i++){step(H)} var sn=JSON.stringify(snapState()); for(var i=0;i<450&&!S.over;i++){step(H);if(i%15==0)chk()} var h1=stateHash();
 restoreState(JSON.parse(sn)); for(var i=0;i<450&&!S.over;i++)step(H); var h2=stateHash();
 var pos={};S.units.forEach(function(u){pos[u.uid]=[u.x,u.y,u.atkT,u.hp]}); var seen={};
 for(var i=0;i<600&&!S.over;i++){step(H);S.units.forEach(function(u){var p=pos[u.uid];if(p&&(u.atkT>0||Math.hypot(u.x-p[0],u.y-p[1])>12))seen[u.uid]=1})}
 var st=S.over?[]:S.units.filter(function(u){return pos[u.uid]&&!seen[u.uid]&&!CARDS[u.key].building}).map(function(u){return u.key+"@"+Math.round(u.x)+","+Math.round(u.y)});
 return JSON.stringify({bad:bad,same:h1===h2,st:st}) })()`));
 if(r.bad||!r.same){bad++;console.log("BAD",a,b,sd,JSON.stringify(r))} if(r.st.length){console.log("STUCK",a,b,sd,r.st.join(" "))}
 }catch(e){bad++;console.log("CRASH",a,b,sd,e.stack.split("\n").slice(0,2).join("|").slice(0,300))} }
console.log("shard",i,"pairs",done,"bad",bad);
