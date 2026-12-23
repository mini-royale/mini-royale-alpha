// frame-by-frame audit: random matches, every tick checked. node audit.js <file> <shard> <shards> <matches> [old]
const run=require("./lib.js")(process.argv[2]),[i,n,N]=[+process.argv[3],+process.argv[4],+process.argv[5]],old=process.argv[6]==="old";
const all=run("Object.keys(CARDS).filter(function(k){return !CARDS[k].internal})"),nk=old?[]:run("NEWK.filter(function(k){return CARDS[k]})"),base=all.filter(k=>!nk.includes(k)&&!["skelarmy","mirror"].includes(k));
let sd=4242;const rnd=()=>{sd=(sd*1103515245+12345)&0x7fffffff;return sd/0x7fffffff};
const deck=()=>{const d=[];while(d.length<(old?0:6)){const k=nk[Math.floor(rnd()*nk.length)];if(!d.includes(k))d.push(k)}while(d.length<8){const k=base[Math.floor(rnd()*base.length)];if(!d.includes(k))d.push(k)}return d};
run(`function audit(a,b,seed,rich){ window.__HEADLESS=true;TRAINING=true;mode="host";netMode="rollback";window.__FORCE_SEED=seed;myDeck=a;newMatch(b);
 var F={},ex={};function flag(k,d){F[k]=(F[k]||0)+1;if(!ex[k])ex[k]="t"+S.tick+" "+d}
 var q=seed*7+3,R=function(){q=(q*1103515245+12345)&0x7fffffff;return q/0x7fffffff},pv={},want={P:a.slice().sort().join(),E:b.slice().sort().join()},T=0;
 while(!S.over&&T<9000){ if(rich){S.elixirP=Math.max(S.elixirP,6);S.elixirE=Math.max(S.elixirE,6)}
  ["P","E"].forEach(function(s){ if(T%50===(s==="P"?0:25)){var h=Math.floor(R()*4),k=S["hand"+s][h],rc=typeof realCard==="function"?realCard(k,s):CARDS[k],sp=rc.spell||rc.miner,x=20+R()*500,y=sp?R()*820:(s==="P"?200+R()*600:20+R()*600),e0=S["elixir"+s],u0=S.units.length,ok=playCard(s,h,x,y);
   if(ok!==false&&Math.abs(e0-S["elixir"+s]-rc.cost)>1e-6)flag("wrong cost",k); if(ok===false&&S["elixir"+s]!==e0)flag("paid but refused",k);
   if(S["hand"+s].concat(S["queue"+s]).slice().sort().join()!==want[s])flag("deck cycle broken",k); }});
  var th={};allTowers().forEach(function(t){th[t.id]=t.hp}); var z0=(S.zones||[]).length; step(H);T++;
  allTowers().forEach(function(t){if(t.hp>th[t.id]+1e-6)flag("tower healed",t.id)});
  var ids={};S.units.forEach(function(u){var c=CARDS[u.key],p=pv[u.uid]; if(ids[u.uid])flag("duplicate unit",u.key);ids[u.uid]=1; if(!c){flag("unknown unit",u.key);return}
   if(c.unitKey)flag("card row on the field",u.key);
   if(!isFinite(u.x+u.y+u.hp))flag("bad number",u.key); if(u.x<0||u.x>AW||u.y<0||u.y>AH)flag("outside arena",u.key+" "+Math.round(u.x)+","+Math.round(u.y));
   var wet=!u.flying&&!c.jump&&!c.building&&!u.burrowed&&u.y>RIVER-22&&u.y<RIVER+22&&!((u.x>=80&&u.x<=156)||(u.x>=384&&u.x<=460));
   u.__w=0; var W=pv["w"+u.uid]||0; W=wet?W+1:0; pv["w"+u.uid]=W; if(W===180)flag("standing in river 3s",u.key+" "+Math.round(u.x)+","+Math.round(u.y));
   if(p){var d=Math.hypot(u.x-p[0],u.y-p[1]); if(d>16&&!u.burrowed&&!p[3]&&Math.hypot(u.kbx||0,u.kby||0)<200&&!(u.spinT>0)&&u.key!=="berserker")flag("jumped",u.key+" "+Math.round(d)+"px");
    if(u.hp>p[2]+1e-6)flag("unit healed",u.key); if((u.shield||0)>p[4])flag("shield grew",u.key);
    if(c.building&&!u.burrowed&&d>0.01)flag("building moved",u.key);
    if(u.atkT>p[5]+0.02&&u.key!=="berserker"&&u.key!=="mortar"){var gap=S.tick-(p[6]||-999),mn=c.atkSpd*60/(typeof RAGE_MUL==="number"?RAGE_MUL:1)-3;if(gap<mn&&p[6])flag("attacks too fast",u.key+" gap "+gap);p[6]=S.tick}
    var idle=(d<0.02&&!(u.atkT>0)&&!u.frozen&&!u.stun&&!(u.deployT>0)&&!c.building&&!u.burrowed)?(p[7]||0)+1:0; if(idle===420)flag("idle 7s",u.key+" "+Math.round(u.x)+","+Math.round(u.y)); p[7]=idle;
    pv[u.uid]=[u.x,u.y,u.hp,u.burrowed,u.shield||0,u.atkT,p[6],p[7]]; } else pv[u.uid]=[u.x,u.y,u.hp,u.burrowed,u.shield||0,u.atkT,0,0];
   delete u.__w; });
  (S.projs||[]).forEach(function(p){if(p.t>p.dur+0.1)flag("stuck projectile",p.key);if(!isFinite(p.x+p.y))flag("bad projectile",p.key)});
  (S.zones||[]).forEach(function(z){if(z.t>z.dur+0.05)flag("stuck area",z.key)});
 } return JSON.stringify({F:F,ex:ex,T:T}); }`);
let t=0,ticks=0;const F={},E={};for(let m=0;m<N;m++){const a=deck(),b=deck();if(m%n!==i)continue;t++;try{const r=JSON.parse(run(`audit(${JSON.stringify(a)},${JSON.stringify(b)},${m+11},${m%2})`));ticks+=r.T;for(const k in r.F){F[k]=(F[k]||0)+r.F[k];(E[k]=E[k]||[]).push("m"+m+" "+r.ex[k])}}catch(e){F.CRASH=(F.CRASH||0)+1;(E.CRASH=E.CRASH||[]).push(e.stack.slice(0,250))}}
console.log((old?"OLD":"NEW"),"matches",t,"frames",ticks,JSON.stringify(F));for(const k in E)console.log("  ",k,"|",E[k].slice(0,4).join(" ; ").slice(0,260));
