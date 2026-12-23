// can every melee ground troop reach and kill a Princess parked at the bridge? both sides, several spots
const run=require("./lib.js")(process.argv[2]);let bad=0,n=0;
for(const s of ["P","E"])for(const x of [84,100,118,140,152,395,449])for(const k of ["knight","valkyrie","darkprince","minipekka","barbarians","goblins","skelarmy","prince","pekka"]){n++;
 const r=run(`(function(){var s="${s}",o=s==="P"?"E":"P";fresh(6);S.towersP.concat(S.towersE).forEach(function(t){t.dmg=0});put(s,"princess",${x},my(s,440));ticks(200);var p=S.units[0];p.max=p.hp=400;put(o,"${k}",${x}<270?118:422,my(s,300));var t=0;while(p.hp>0&&t<1500){ticks(1);t++;if(S.units.every(function(u){return u.side===s}))return "attackers died"}return p.hp>0?"NOT REACHED at "+Math.round(p.x)+","+Math.round(p.y):"ok"})()`);if(/NOT/.test(r)){bad++;if(bad<8)console.log("BAD",s,x,k,r)}}
console.log("princess reach checks",n,"bad",bad);
