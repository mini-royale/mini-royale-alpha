// every new card played by a real finger drag at phone size: normal, short of elixir (waits), cancelled. node drag.js <file>
const {chromium}=require("playwright");(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true});const errs=[];p.on("pageerror",e=>errs.push(e.message));await p.goto("file://"+require("path").resolve(process.argv[2]));await p.waitForTimeout(2500);
await p.evaluate(()=>{difficulty="easy";mode="ai";newMatch();aiThink=function(){}});await p.waitForTimeout(1500);let bad=0,n=0;
const K=["skelarmy","minionhorde","threemusk","goblinhut","barbhut","tesla","rocket","gobbarrel","rage","mirror","darkprince","poison","icewizard","princess","log"];
const drag=async(tx,ty)=>{const q=await p.evaluate(()=>{const r=document.getElementById("handCards").children[1].getBoundingClientRect(),a=arena.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2,ax:a.x,ay:a.y,aw:a.width,ah:a.height}});await p.mouse.move(q.x,q.y);await p.mouse.down();await p.mouse.move(q.x,q.y-50,{steps:3});const X=q.ax+tx*q.aw,Y=ty>1?q.y:q.ay+ty*q.ah;await p.mouse.move(X,Y,{steps:4});await p.mouse.up();await p.waitForTimeout(60)};
const prep=(k,e)=>p.evaluate(([k,e])=>{clearPendingPlay();S.units.length=0;S.projs=[];S.zones=[];S.lastP="knight";S.handP=["archers",k,"giant","zap"];S.queueP=["hog","cannon","bomber","wizard"];S.elixirP=e;S.t=170;S.towersE.forEach(t=>{t.hp=t.max;t.alive=true});S.sel=-1;renderHand();paintHand();return realCard(k,"P").cost},[k,e]);
const st=()=>p.evaluate(()=>({u:S.units.filter(u=>u.side==="P").length,p:(S.projs||[]).filter(x=>x.side==="P").length,z:(S.zones||[]).length,e:S.elixirP,h:S.handP[1],pend:!!pendingPlay}));
for(const k of K){n++;const c=await prep(k,10);await drag(0.4,0.75);let r=await st();const ok1=(r.u||r.p||r.z)&&r.h!==k&&r.e<10-c+0.5;
 await prep(k,c-0.6);await drag(0.4,0.75);r=await st();const w=r.pend&&r.h===k;await p.waitForTimeout(2300);r=await st();const ok2=w&&r.h!==k&&!r.pend;
 await prep(k,10);await drag(0.4,2);r=await st();const ok3=r.h===k&&!r.u&&!r.p&&!r.z;
 if(!(ok1&&ok2&&ok3)){bad++;console.log("BAD",k,{play:!!ok1,wait:!!ok2,cancel:!!ok3},JSON.stringify(r))}}
console.log("drag checks",n,"cards, bad",bad,"errors",errs);await b.close()})();
