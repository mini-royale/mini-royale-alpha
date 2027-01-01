// mk_hchk13.js: fresh check of the three best different hunters of hunt13 against R12 on the strong TEST decks, 1,200 games each (600 seeds, both seats).
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),BB=J0("teacher/hunt13/best.json"),T=J0("strong-lib.json").test,sb=437e6,D=R+"teacher/hchk13/",V={R12:J0("r12.json")},J=[],B={};
if(fs.existsSync(D+"jobs.json"))throw new Error("hchk13 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
BB.forEach(b=>B["H13"+b.name]=b);fs.writeFileSync(R+"hunt13-best.json",JSON.stringify(B));
["G1x23","G1x17","G0x20"].forEach((n,q)=>{const k="H13"+n;V[k]=B[k].z;for(let i=0;i<600;i++){const s=sb+i*10+q,d=T[H(s)%T.length],e=T[H(s+7e6)%T.length];J.push({pair:k+">R12",seed:s,a:k,b:"R12",deckP:d,deckE:e},{pair:k+">R12",seed:s,a:"R12",b:k,deckP:e,deckE:d})}});
J.map(j=>[H(j.seed+(j.pair.length<<3)),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,Object.keys(V).filter(k=>!V[k]));
