// mk_hchk12.js: fresh check of the three best different hunters of hunt12 against R12 on TEST decks, 600 games each (300 seeds, both seats).
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),B=J0("hunt12-best.json"),T=J0("decklib3.json").test,sb=413e6,D=R+"teacher/hchk12/",V={R12:J0("r12.json")},J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error("hchk12 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
["G2x8","G1x15","G2x10"].forEach((k,q)=>{V[k]=B[k].z;for(let i=0;i<300;i++){const s=sb+i*10+q,d=T[H(s)%T.length],e=T[H(s+7e6)%T.length];J.push({pair:k+">R12",seed:s,a:k,b:"R12",deckP:d,deckE:e},{pair:k+">R12",seed:s,a:"R12",b:k,deckP:e,deckE:d})}});
J.map(j=>[H(j.seed+(j.pair.length<<3)),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,Object.keys(V).filter(k=>!V[k]));
