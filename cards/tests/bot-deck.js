const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const p=await(await b.newContext({...devices['iPhone 13']})).newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(3000);let bad=0;
const shown=()=>p.evaluate(()=>[...builderSlots.children].map(x=>x.querySelector('.nm')?x.querySelector('.nm').textContent:x.innerText.split('\n').pop()).join());
const pl=()=>p.evaluate(()=>S.enemyDeck.map(k=>CARDS[k].name).join());
const open=async()=>{await p.evaluate(()=>{if(S)S.over=true;document.body.classList.remove('battling','matchOver');endOverlay.classList.remove('on');battleCol.classList.remove('on');openBuilder("ai",0);tabAi.click()});await p.waitForTimeout(350)};
const go=async l=>{const s=await shown();await p.click('#builderBattleBtn');await p.waitForTimeout(350);const q=await pl();if(s!==q)bad++;console.log(l,s===q?'OK same as shown':'WRONG '+s+' / '+q);return q};
await open();await p.screenshot({path:__dirname+'/ai.png',scale:'css'});const a=await go('random 1');await open();const c=await go('random 2');console.log('changed between matches',a!==c);
for(const d of ['easy','chlg']){await p.evaluate(d=>{difficulty=d},d);await open();await go('random on '+d)}
await p.evaluate(()=>{difficulty='champ'});await open();for(let i=0;i<9&&!(await p.$('#botLast'));i++)await p.click('#botRoll');await p.click('#botLast');const l=await go('lock last');await open();const l2=await go('locked again');console.log('stays locked',l===l2);await open();await p.screenshot({path:__dirname+'/ai2.png',scale:'css'});
await p.click('#botRandom');await go('back to random');await open();await p.click('#botRoll',{timeout:4000});const r=await go('another random');
await p.evaluate(()=>{S.over=false;S.crownsP=3;S.winner='P';endMatch('P')});await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/ai3.png',scale:'css'});await p.click('#sameBotBtn');await p.waitForTimeout(500);console.log('end screen same deck',await pl()===r);
await open();await p.evaluate(()=>poolGrid.children[6].click());await go('swap a card');await p.reload();await p.waitForTimeout(2500);console.log('after reload',await p.evaluate(()=>aiDeckMode));console.log('bad',bad);await b.close()})()
