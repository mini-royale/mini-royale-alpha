// an enemy walks past a Barbarian Hut to the Princess Tower: do the Barbarians and he fight? With or without two Skeletons in the other lane (owner's match 12-24). node hut-passer.js <file>
const run=require("./lib.js")(process.argv[2]);const tot={};
for(const sk of [0,1])for(const s of ["P","E"])for(const en of ["minipekka","knight","prince"])for(const hx of [180,225,255,270,285,315,360])for(const hy of [510,525,555])for(const ex of [118,422])for(const d of [0,40,80]){
 const r=run(`(function(){fresh(7);var s="${s}",f=s==="P"?"E":"P";if(put(s,"barbhut",${hx},my(s,${hy}))===false)return "x";S.elixirP=S.elixirE=0;ticks(75);deployUnit(f,"${en}",${ex},my(s,${385}+${d}),1,1);var K=S.units[S.units.length-1];K.deployT=0;if(${sk}){deployUnit(f,"skeletons",${540-ex},my(s,375),1,1);var a=S.units[S.units.length-1];a.deployT=0;deployUnit(f,"skeletons",${540-ex}+20,my(s,365),1,1);S.units[S.units.length-1].deployT=0}
 for(var i=0;i<420&&!S.over&&K.hp>0;i++){S.elixirP=S.elixirE=0;ticks(1);if(S.units.some(function(u){return u.side===s&&u.key==="barbarians"&&u.targetRef===K&&Math.hypot(u.x-K.x,u.y-K.y)<45}))return "met"}return "missed"})()`);
 if(r==="x")continue;const k=(sk?"with Skeletons other lane ":"alone ")+en;tot[k]=tot[k]||{met:0,missed:0};tot[k][r]++}
console.log(JSON.stringify(tot,null,0));
