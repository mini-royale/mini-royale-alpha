// where each card may land, towers up: aims in enemy land, beside and on top of the King. node placement.js <file>
const run=require("./lib.js")(process.argv[2]);
const A=[[270,60],[270,150],[118,150],[500,30],[270,300]];
for(const k of ["miner","gobbarrel","log","fireball","knight","MirrorMiner"]){ if(k!=="knight"&&!run(`!!CARDS["${k==="MirrorMiner"?"mirror":k}"]`))continue;
 console.log(k.padEnd(12),["P","E"].map(s=>s+": "+A.map(a=>run(`(function(){fresh(3);var s="${s}",y=my(s,${a[1]}),k="${k}";if(k==="MirrorMiner"){S["last"+s]="miner";k="mirror"}var n=S.units.length,p=(S.projs||[]).length,ok=put(s,k,${a[0]},y);if(ok===false)return "refused";if(S.units.length===n){var q=S.projs[S.projs.length-1];return q.x1+","+my(s,q.y1)}var u=S.units[n];return u.burrowed?u.bx.toFixed(0)+","+my(s,u.by).toFixed(0):u.x.toFixed(0)+","+my(s,u.y).toFixed(0)})()`)).join("  ")).join("   "));}
console.log("finger aim   ",A.map(a=>run(`(function(){fresh(3);mode="ai";var c=clampDeploy(${a[0]},${a[1]},"miner");return c.x+","+c.y})()`)).join("  "));
