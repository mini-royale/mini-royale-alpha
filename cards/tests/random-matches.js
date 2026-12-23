// random legal-ish player on both sides using decks full of new cards (spells + Mirror included). Snapshot/restore mid-match must reproduce the final hash.
const run=require("./lib.js")(process.argv[2]),[i,n,N]=[+process.argv[3],+process.argv[4],+process.argv[5]];
const all=run("Object.keys(CARDS).filter(function(k){return !CARDS[k].internal})"),nk=run("NEWK");
let sd=99;const rnd=()=>{sd=(sd*1103515245+12345)&0x7fffffff;return sd/0x7fffffff};
const deck=()=>{const d=[];while(d.length<6){const k=nk[Math.floor(rnd()*nk.length)];if(!d.includes(k))d.push(k)}while(d.length<8){const k=all[Math.floor(rnd()*all.length)];if(!d.includes(k))d.push(k)}return d};
let t=0,bad=0,plays={},mx=0;
for(let m=0;m<N;m++){const a=deck(),b=deck();if(m%n!==i)continue;t++;
 try{const r=JSON.parse(run(`(function(){window.__HEADLESS=true;TRAINING=true;mode="host";netMode="rollback";window.__FORCE_SEED=${m+1};myDeck=${JSON.stringify(a)};newMatch(${JSON.stringify(b)});
 var q=${m*7+3},R=function(){q=(q*1103515245+12345)&0x7fffffff;return q/0x7fffffff},pl={},inv="",mxu=0,snap=null,sq=0,log=[],nzS=false;
 function play(tick){["P","E"].forEach(function(s){ if(tick%40===(s==="P"?0:20)){var h=Math.floor(R()*4),k=S["hand"+s][h],sp=CARDS[k].spell,x=20+R()*500,y=sp?R()*820:(s==="P"?200+R()*600:20+R()*600); if(playCard(s,h,x,y)!==false) pl[k]=(pl[k]||0)+1; }});}
 var T=0; while(!S.over&&T<14500){ if(T===3000&&!S.over){snap=JSON.stringify(snapState());sq=q;} play(T); step(H); T++; mxu=Math.max(mxu,S.units.length); if(T%10===0) S.units.forEach(function(u){if(!isFinite(u.x)||!isFinite(u.y)||!isFinite(u.hp)||u.x<-80||u.x>AW+80||u.y<-80||u.y>AH+80)inv=u.key}); }
 var h1=stateHash(),T1=T,w=S.winner,h2=h1; if(snap){restoreState(JSON.parse(snap));q=sq;T=3000;while(!S.over&&T<14500){play(T);step(H);T++} h2=stateHash();}
 return JSON.stringify({ok:h1===h2&&T===T1,snap:!!snap,inv:inv,w:w,pl:pl,mxu:mxu,T:T1})})()`));
 mx=Math.max(mx,r.mxu);for(const k in r.pl)plays[k]=(plays[k]||0)+r.pl[k];if(!r.ok||r.inv){bad++;console.log("BAD",m,JSON.stringify(r).slice(0,300))}}catch(e){bad++;console.log("CRASH",m,e.stack.split("\n").slice(0,3).join("|").slice(0,400))}}
console.log("random matches",t,"bad",bad,"most units",mx,nk.map(k=>k+":"+(plays[k]||0)).join(" "));
