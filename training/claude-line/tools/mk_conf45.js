// mk_conf45.js: bot that picks its weights by its OWN deck (fair: it knows its own cards). Strong own deck -> A17 / A23, else R12 (so nothing changes there). Only the strong-own-deck half needs games: straight against R12, both with strong TEST decks (600 seeds, both seats); and own strong TEST deck against R12 with a balanced TEST deck (400 seeds, one seat each, R12 in the same hands).
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),P=J0("teacher/conf44/v.json"),S=J0("strong-lib.json").test,T=J0("decklib3.json").test,sb=439e6,D=R+"teacher/conf45/",V={R12:P.R12,A17:P.A17,A23:P.A23},J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error("conf45 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
for(let i=0;i<600;i++)for(const a of["A17","A23"]){const s=sb+i,d=S[H(s)%S.length],e=S[H(s+7e6)%S.length],p=a+">R12@str";J.push({pair:p,seed:s,a,b:"R12",deckP:d,deckE:e},{pair:p,seed:s,a:"R12",b:a,deckP:e,deckE:d})}
for(let i=0;i<400;i++)for(const a of["R12","A17","A23"]){const s=sb+1e5+i,d=S[H(s)%S.length],e=T[H(s+7e6)%T.length],w=i%2,c=w?{a:"R12B",b:a,deckP:e,deckE:d}:{a,b:"R12B",deckP:d,deckE:e};J.push({pair:a+">R12B@mix",seed:s,...c})}
V.R12B=V.R12;J.map((j,n)=>[H(j.seed*3+j.pair.length*7+n),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length);
