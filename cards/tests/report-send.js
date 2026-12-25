// test page: sending a report from the end screen and the pause menu, with storage, without it, and when it refuses. node report-send.js <page> [picture]
const {chromium,devices}=require("playwright");(async()=>{const b=await chromium.launch();let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log(v?"ok ":"BAD",n,x||"")};
for(const how of ["works","missing","refuses"]){const p=await(await b.newContext({...devices["iPhone 13"],permissions:[]})).newPage();p.on("pageerror",e=>{bad++;console.log("ERR",e.message)});
await p.addInitScript(how=>{window.__saved=[];if(how!=="missing")window.claude={use:async n=>({doc:path=>({set:async d=>{if(how==="refuses")throw new Error("no");window.__saved.push([path,JSON.parse(JSON.stringify(d))])}})})}},how);
await p.goto("file://"+process.argv[2]);await p.waitForTimeout(2500);
await p.evaluate(()=>{difficulty="chlg";mode="ai";newMatch();S.elixirP=10;for(let i=0;i<120;i++)step(1/60);S.elixirP=10;for(let h=0;h<4;h++)if(playCard("P",h,118,500)!==false)break;for(let i=0;i<60;i++)step(1/60)});
await p.evaluate(()=>{mrMidReportOpen();document.getElementById("pauseReportTrnBtn").click();document.getElementById("pauseReportNote").value="mid";mrMidReportSend(false)});await p.waitForTimeout(400);
await p.evaluate(()=>{S.over=true;S.winner="P";finalizeEnd()});await p.waitForTimeout(300);await p.click("#reportBtn");await p.click("#reportTrnBtn");await p.fill("#reportNote","I defended well, teach the bot <b>this</b>");await p.waitForTimeout(300);if(process.argv[3]&&how==="works")await p.screenshot({path:process.argv[3]});await p.click("#reportSendBtn");await p.waitForTimeout(500);
const s=await p.evaluate(()=>window.__saved),l=await p.textContent("#reportBtn");
if(how==="works"){ok("two reports saved",s.length===2);ok("type, note and match kept",s[1]&&s[1][1].type==="Training game"&&/teach the bot/.test(s[1][1].note)&&JSON.parse(s[1][1].match).over===true&&s[0][1].note==="mid"&&s[0][1].type==="Training game",s[1]&&JSON.stringify(s[1][1]).length+" characters");ok("button says sent",/Sent/.test(l),l);await p.click("#reportBtn");await p.click("#reportBugBtn");await p.click("#reportSendBtn");await p.waitForTimeout(300);ok("Bug still works",(await p.evaluate(()=>window.__saved[2][1].type))==="Bug")}
else{ok(how+": says so and falls back to copy",/Could not send/.test(l),l)}await p.close()}
console.log("bad",bad);await b.close()})();
