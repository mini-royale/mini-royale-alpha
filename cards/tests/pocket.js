const run=require("./lib.js")(process.argv[2]);
console.log(run(`(function(){var out=[];[[1,0],[1,1]].forEach(function(dn){["P","E"].forEach(function(s){fresh(3);var f=S["towers"+(s==="P"?"E":"P")];if(dn[0]){f[0].alive=false;f[0].hp=0}if(dn[1]){f[1].alive=false;f[1].hp=0}
 [[118,200],[264,200]].forEach(function(a){var n=S.units.length;put(s,"knight",a[0],my(s,a[1]));var u=S.units[n];out.push((dn[1]?"both":"one")+s+" aim"+a+" -> "+(u?u.x+","+my(s,u.y)+" kingDist "+Math.round(Math.hypot(u.x-270,my(s,u.y)-108)):"refused"))})})});return out.join("\\n")})()`));
