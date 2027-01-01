// mk_alt.js <bots.json> <name> <out.json>: champion R13 with ALT.set replaced by the genes in which that bot differs from R12 (a gene the bot lacks is set to null); then the identity test: whole matches of the new bot against R13 equal those of the bot itself (strong own deck) and of R12 (ordinary deck).
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),[bf,n,out]=process.argv.slice(2),z=J0(bf)[n].z,r12=J0("r12.json"),N=J0("r13.json"),set={};
for(const k of new Set([...Object.keys(z),...Object.keys(r12)]))if(k!=="ALT"&&JSON.stringify(z[k])!==JSON.stringify(r12[k]))set[k]=k in z?z[k]:null;
N.ALT.set=set;fs.writeFileSync(R+out,JSON.stringify(N));console.log(Object.keys(set).join(" "));
const S=J0("strong-test2.json"),T=J0("decklib3.json").test,D=R+"teacher/"+out.replace(".json","")+"id/",J=[];fs.mkdirSync(D,{recursive:true});
for(let i=0;i<16;i++){const st=i<8,d=st?S[i]:T[i*3%T.length],e=i%2?S[(i+9)%S.length]:T[(i*7+5)%T.length],q=i%4>1;for(const a of["NEW",st?"BOT":"R12"])J.push({pair:a+">X"+i,i,seed:442e6+i,...(q?{a:"X",b:a,deckP:e,deckE:d}:{a,b:"X",deckP:d,deckE:e})})}
fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify({NEW:N,BOT:z,R12:r12,X:J0("r13.json")}));
