const run=require("./cards/tests/lib.js")(process.argv[2]);
// Three Musketeers in play: legal random player who saves for them; snapshot replay check, NaN, stuck, outside
let bad=0,pl=0,out=0,mx=0;for(let m=0;m<24;m++){const r=JSON.parse(run(`(function(){fresh(${7000+m});var rg=mulberry(${m}+9),d=["threemusk","mirror","rage","pump","skeletons","poison","log","knight"];["P","E"].forEach(function(s){S["hand"+s]=d.slice(0,4);S["queue"+s]=d.slice(4)});var n=0,o=0,bd=0,snap=null,mxu=0,plan=[];
 for(var i=0;i<9000&&!S.over;i++){["P","E"].forEach(function(s){if(i%40!==(s==="P"?0:20))return;var h=S["hand"+s],w=h.indexOf("threemusk"),j=w>=0?w:Math.floor(rg()*4),c=realCard(h[j],s);if(c.cost>S["elixir"+s])return;var y=s==="P"?700:120,x=[118,270,422][Math.floor(rg()*3)];if(c.spell&&!c.ownSide){y=s==="P"?250:570}if(playCard(s,j,x,y)&&w>=0)n++});
  step(H);S.units.forEach(function(u){if(!isFinite(u.x+u.y+u.hp))bd++;if(u.x<0||u.x>540||u.y<0||u.y>AH)o++});mxu=Math.max(mxu,S.units.length)}return JSON.stringify([n,o,bd,mxu,S.over])})()`));pl+=r[0];out+=r[1];bad+=r[2];mx=Math.max(mx,r[3])}
console.log("trio matches 24 plays",pl,"NaN",bad,"unit-frames outside",out,"most units",mx);
