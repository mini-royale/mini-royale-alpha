// film.js <file> <name> <setup js> <cx> <cy> <size> <frames> <everyTicks> <startTicks> : steps the game itself and draws every Nth step
const {chromium}=require('playwright');const [,,file,name,setup,cx,cy,size,frames,every,start]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:560,height:1200},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
await p.goto('file://'+file);await p.waitForTimeout(3500);await p.evaluate(()=>{difficulty="easy";mode="ai";newMatch()});await p.waitForTimeout(4600);
const r=await p.evaluate(async a=>{const raf=()=>new Promise(requestAnimationFrame);const st=step;let go=false;step=function(d){if(go)return st.apply(this,arguments)};aiBrain=function(){};await raf();
 S.units.length=0;S.elixirE=0;(0,eval)("(function(){"+a.setup+"})()");const n=k=>{go=true;for(let i=0;i<k;i++){S.elixirE=0;step(1/60)}go=false};n(+a.start);
 const N=+a.frames,z=+a.size,o=document.createElement('canvas'),c=10,px=190;o.width=c*px;o.height=Math.ceil(N/c)*(px+14);const g=o.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,o.width,o.height);const log=[];
 for(let i=0;i<N;i++){n(+a.every);await raf();await raf();const f=arena.width/540;const X=(i%c)*px,Y=Math.floor(i/c)*(px+14);g.drawImage(arena,(a.cx-z/2)*f,(a.cy-z/2)*f,z*f,z*f,X,Y,px-2,px-2);g.fillStyle='#000';g.font='11px sans-serif';const t=S.units.find(u=>u.key==='tesla');g.fillText('t'+S.tick+(t?' atk'+(+t.atkT||0).toFixed(2)+' '+(t.targetRef?(t.targetRef.key||'tower')+(t.targetRef.hp>0?'':' DEAD'):'no tgt')+(t.burrowed?' hid':''):''),X+3,Y+px+9)}
 return o.toDataURL('image/png')},{setup,cx:+cx,cy:+cy,size,frames,every,start});
require('fs').writeFileSync(__dirname+'/film-'+name+'.png',Buffer.from(r.split(',')[1],'base64'));await b.close()})()
