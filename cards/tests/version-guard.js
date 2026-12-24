// The room handshake compares only BUILD_VER, so different rules must never share a number.
// node version-guard.js <build.html>            fails if the rules changed but the number did not
// node version-guard.js <build.html> --accept   records this build's rules for its number (only before that number has been released)
// node version-guard.js <build.html> --release  records and locks the number
const fs=require("fs"),path=require("path"),crypto=require("crypto"),F=path.join(__dirname,"..","rules-by-version.json"),run=require("./lib.js")(process.argv[2]),mode=process.argv[3];
const ver=run("BUILD_VER"),parts=[run("JSON.stringify([CARDS,MASS,AW,AH,RIVER,typeof RAGE_MUL===\"undefined\"?0:[RAGE_MUL,RAGE_FOE,SLOW_MUL]])")];
// the rule code itself: everything step() and playCard() can reach, without bot thinking, drawing, sound and menus; comments and spacing ignored
const code=JSON.parse(run(`(function(){var skip=/^(ai|mr|draw|render|show|log|update|paint|persist|set[A-Z]|clear[A-Z]|open|close|spell(Mark|Col)|emote|haptic|crown|shake|fit|cam)/i,seen={},todo=["step","playCard","snapState","restoreState","stateHash","makeTowers","shuffledDeck","lsTick"];while(todo.length){var n=todo.pop();if(seen[n]||typeof window[n]!=="function"&&typeof globalThis[n]!=="function")continue;var src=String(globalThis[n]||window[n]);if(src.indexOf("[native code]")>=0)continue;seen[n]=src;(src.match(/[A-Za-z_$][\\w$]*(?=\\s*\\()/g)||[]).forEach(function(k){if(!seen[k]&&!skip.test(k))todo.push(k)})}return JSON.stringify(seen)})()`));
const names=Object.keys(code).sort();parts.push(names.map(n=>n+code[n].replace(/\/\*[\s\S]*?\*\//g,"").replace(/(^|\s)\/\/[^\n]*/g,"").replace(/\s+/g,"")).join("|"));if(process.argv.includes("--list"))console.log(names.length,"rule functions:",names.join(" "));
// eight scripted matches with every card: any rule change that matters shows up in the end state
const keys=JSON.parse(run("JSON.stringify(Object.keys(CARDS).filter(function(k){return !CARDS[k].internal}))"));
for(let m=0;m<8;m++){const d=s=>[0,1,2,3,4,5,6,7].map(i=>keys[(m*8+i*(s?5:1)+(s?3:0))%keys.length]).filter((k,i,a)=>a.indexOf(k)===i);const a=d(0),b=d(1);for(const x of [a,b])for(const k of keys)if(x.length<8&&!x.includes(k))x.push(k);
 parts.push(run(`(function(){fresh(${300+m});S.handP=${JSON.stringify(a.slice(0,4))};S.queueP=${JSON.stringify(a.slice(4))};S.handE=${JSON.stringify(b.slice(0,4))};S.queueE=${JSON.stringify(b.slice(4))};var r=${m}*977+5,o=[];while(S.tick<6000&&!S.over){if(S.tick%70===0)["P","E"].forEach(function(s){r=(r*1103515245+12345)&0x7fffffff;playCard(s,(r>>4)%4,30+(r>>7)%480,my(s,440+(r>>12)%330))});step(SIM_H);if(S.tick%1000===0)o.push(stateHash())}return o.join()})()`))}
const h=crypto.createHash("sha256").update(parts.join("|")).digest("hex").slice(0,16),db=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{},old=db[ver];
const save=l=>{db[ver]={rules:h,released:l};fs.writeFileSync(F,JSON.stringify(db,null,1)+"\n");console.log("BUILD_VER",ver,"rules",h,l?"recorded and LOCKED":"recorded")};
if(old&&old.rules===h){if(mode==="--release")save(true);else console.log("ok: BUILD_VER",ver,"matches its recorded rules",h)}
else if(old&&old.released){console.log("FAIL: BUILD_VER",ver,"was released with other rules. Give this build a new number.");process.exit(1)}
else if(mode==="--accept"||mode==="--release")save(mode==="--release");
else{console.log("FAIL: rules",h,"are not recorded for BUILD_VER",ver,old?"(recorded "+old.rules+")":"");process.exit(1)}
