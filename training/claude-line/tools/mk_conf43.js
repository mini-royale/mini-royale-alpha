// mk_conf43.js: full fresh check of SA (R12 + play-it-out on spells and attacks) on TEST decks: SA and R12 on the same games against 8 rivals (4 unseen), SA against five hunted attackers, and straight against R12. Both seats per seed.
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),P=J0("teacher/ply43/v.json"),N=J0("hunt12-best.json"),Q=J0("teacher/conf26/v.json"),T=J0("decklib3.json").test,sb=418e6,D=R+"teacher/conf43/",V={R12:P.R12,SA:P.SA},J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error("conf43 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
const add=(me,o,s)=>{const d=T[H(s)%T.length],e=T[H(s+7e6)%T.length];J.push({pair:me+">"+o,seed:s,a:me,b:o,deckP:d,deckE:e},{pair:me+">"+o,seed:s,a:o,b:me,deckP:e,deckE:d})};
const pool=["CHLb","ga9hx","R1h","MUSEqx","P2","F6h","CHLp","MUSE7t"],hun=["G2x18","G1x18","G2x7","G2x8","G1x15"];[...pool,...hun].forEach(o=>V[o]=Q[o]||N[o].z);
for(let i=0;i<200;i++)pool.forEach((o,k)=>{const s=sb+i*10+k;add("R12",o,s);add("SA",o,s)});
for(let i=0;i<200;i++)hun.forEach((o,k)=>add("SA",o,sb+1e5+i*10+k));
for(let i=0;i<1000;i++)add("SA","R12",sb+2e5+i);
// mix the order so any stopping point is a fair sample
J.map(j=>[H(j.seed+(j.pair.length<<3)),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,Object.keys(V).filter(k=>!V[k]));
