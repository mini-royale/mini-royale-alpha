// mk_conf34.js: conf33 again at twice the size on fresh seeds, full check of PA (play it out, 2 + 2 rivals) on TEST decks: PA and R11 on the same games against 8 rivals (4 unseen), PA against the three hunted attackers, and straight against R11. Both seats per seed.
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),P=J0("teacher/ply33/v.json"),Q=J0("teacher/conf26/v.json"),T=J0("decklib3.json").test,sb=411e6,D=R+"teacher/conf34/",V={R11:P.R11,PA:P.PA},J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error("conf34 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
const add=(me,o,s)=>{const d=T[H(s)%T.length],e=T[H(s+7e6)%T.length];J.push({pair:me+">"+o,seed:s,a:me,b:o,deckP:d,deckE:e},{pair:me+">"+o,seed:s,a:o,b:me,deckP:e,deckE:d})};
const pool=["CHLb","ga9hx","R1h","MUSEqx","P2","F6h","CHLp","MUSE7t"],hun=["G2x18","G1x18","G2x7"];[...pool,...hun].forEach(o=>V[o]=Q[o]);
for(let i=0;i<200;i++)pool.forEach((o,k)=>{const s=sb+i*10+k;add("R11",o,s);add("PA",o,s)});
for(let i=0;i<400;i++)hun.forEach((o,k)=>add("PA",o,sb+1e5+i*10+k));
for(let i=0;i<800;i++)add("PA","R11",sb+2e5+i);
// mix the order so any stopping point is a fair sample
J.map(j=>[H(j.seed+(j.pair.length<<3)),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,Object.keys(V).filter(k=>!V[k]));
