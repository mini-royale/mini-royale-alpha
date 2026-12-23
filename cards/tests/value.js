// value of every troop/building: (A) tower damage when nobody defends, (B) defending against 10 threats. node value.js <file> A|B <shard> <shards>
const run=require("./lib.js")(process.argv[2]),part=process.argv[3],[i,n]=[+process.argv[4],+process.argv[5]];
const ks=run("Object.keys(CARDS).filter(function(k){return !CARDS[k].internal&&k!=='mirror'&&k!=='rage'&&(!CARDS[k].spell||k==='gobbarrel')})");
ks.forEach((k,q)=>{if(q%n!==i)return;
 if(part==="A"){const r=run(`(function(){var o=[];["P","E"].forEach(function(s){var f=s==="P"?"E":"P";fresh(11);put(s,"${k}",118,"${k}"==="gobbarrel"?my(s,220):my(s,440));ticks(2400);o.push(S["towers"+f].reduce(function(a,t){return a+t.max-t.hp},0))});return o.join("/")})()`);const c=run(`CARDS["${k}"].cost`);console.log("A",k,c,r);return;}
 const T=["knight","minipekka","prince","hog","giant","barbarians","musketeer","goblins","minions","balloon"];
 const r=run(`(function(){return ${JSON.stringify(T)}.map(function(t){fresh(11);put("P","${k}",150,500);if("${k}"==="gobbarrel")ticks(60);ticks(60);var h0=S.towersP.reduce(function(a,t){return a+t.hp},0),n0=S.units.filter(function(u){return u.side==="P"}).reduce(function(a,u){return a+u.hp+(u.shield||0)},0);put("E",t,118,330);var e0=S.units.filter(function(u){return u.side==="E"}).reduce(function(a,u){return a+u.hp},0);
  ticks(1500);var e=S.units.filter(function(u){return u.side==="E"&&u.key===t}).reduce(function(a,u){return a+u.hp},0),me=CARDS["${k}"].building?0:S.units.filter(function(u){return u.side==="P"}).reduce(function(a,u){return a+u.hp},0);
  return Math.round(h0-S.towersP.reduce(function(a,t){return a+t.hp},0))})})()`);
 console.log("B",k,run(`CARDS["${k}"].cost`),Math.round(r.reduce((a,b)=>a+b)/T.length),r.join(","));});
if(part==="B"&&i===0)console.log("B none 0",JSON.stringify(run(`["knight","minipekka","prince","hog","giant","barbarians","musketeer","goblins","minions","balloon"].map(function(t){fresh(11);ticks(60);put("E",t,118,330);ticks(1500);return Math.round(S.towersP.reduce(function(a,t){return a+t.max-t.hp},0))})`)));
