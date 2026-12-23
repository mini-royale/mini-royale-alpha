// real page in a phone browser: errors, frame times and pictures for each screen
const {chromium,devices}=require('playwright');(async()=>{const f=process.argv[2],tag=process.argv[3],b=await chromium.launch(),errs=[];
const p=await(await b.newContext({...devices['iPhone 13']})).newPage();p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_|Failed to load/.test(m.text()))errs.push('c:'+m.text().slice(0,160))});
await p.goto('file://'+f);await p.waitForTimeout(2500);await p.screenshot({path:tag+'-home.png'});
await p.evaluate(()=>{openBuilder('ai',0)});await p.waitForTimeout(500);await p.screenshot({path:tag+'-botdeck.png'});
const over=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,box:!!document.querySelector('#botDeckBox input[type=checkbox]'),checked:(document.querySelector('#botDeckBox input')||{}).checked,foot:($("footBuild")||{}).textContent}));
await p.evaluate(()=>{openBuilder('mine',0)});await p.waitForTimeout(300);await p.evaluate(()=>{const x=document.querySelector('[data-filt="new"]');if(x)x.click()});await p.waitForTimeout(400);await p.screenshot({path:tag+'-new.png',fullPage:true});
const cards=await p.evaluate(()=>[...document.querySelectorAll('#poolGrid .poolcard, #poolGrid button')].map(e=>e.textContent.trim().replace(/\s+/g,' ')).slice(0,20));
// play: strong bots on both sides, every deck of new cards, in the live loop
const res=[];const D=[["skelarmy","mirror","log","tesla","darkprince","poison","icewizard","princess"],["goblinhut","barbhut","rocket","gobbarrel","rage","mirror","minionhorde","knight"],["threemusk","pump","mirror","rage","poison","darkprince","log","gobbarrel"]];
for(let i=0;i<D.length;i++){await p.evaluate(d=>{closeBuilder();myDeck=d.slice();mode="ai";difficulty="chlg";botLevel=5;aiUse(d,true);newMatch(null);
 window.__F=[];let l=performance.now();window.__run=1;(function g(){const t=performance.now();__F.push(t-l);l=t;if(window.__run)requestAnimationFrame(g)})();
 window.__iv=setInterval(()=>{if(!S||S.over)return;const h=S.handP,a=h.map((k,j)=>j).filter(j=>{const c=realCard(h[j],"P");return c&&c.cost<=S.elixirP});if(a.length){const j=a[Math.floor(Math.random()*a.length)],c=realCard(h[j],"P");playCard("P",j,60+Math.random()*420,(c.spell&&!c.ownSide)?100+Math.random()*350:460+Math.random()*280)}},900)},D[i]);
 await p.waitForTimeout(22000);await p.screenshot({path:tag+'-play'+i+'.png'});res.push(await p.evaluate(()=>{window.__run=0;clearInterval(__iv);const q=__F.slice(5).sort((a,b)=>a-b);return{t:Math.round(S.t),units:S.units.length,nan:S.units.some(u=>!isFinite(u.x+u.y+u.hp)),p50:+q[q.length>>1].toFixed(1),p95:+q[Math.floor(q.length*.95)].toFixed(1),p99:+q[Math.floor(q.length*.99)].toFixed(1),max:Math.round(q[q.length-1])}}))}
console.log(tag,JSON.stringify({over,cards,res,errs:[...new Set(errs)]},null,1));await b.close()})();
