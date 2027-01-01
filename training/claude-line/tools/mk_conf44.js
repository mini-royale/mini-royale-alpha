// mk_conf44.js: full fresh check of the two hunt13 winners (A17 = H13G1x17, A23 = H13G1x23) against R12: same games against 8 rivals on balanced TEST decks (100 seeds each) and on strong TEST decks (50), straight against R12 on balanced TEST decks (500), four hunted attackers on strong TEST decks (50). Both seats per seed. pair = arm>rival@lib
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),Q=J0("teacher/conf43/v.json"),B=J0("hunt13-best.json"),L={bal:J0("decklib3.json").test,str:J0("strong-lib.json").test},sb=438e6,D=R+"teacher/conf44/",V={R12:J0("r12.json"),A17:B.H13G1x17.z,A23:B.H13G1x23.z},J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error("conf44 exists");
const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
const add=(me,o,s,l)=>{const T=L[l],d=T[H(s)%T.length],e=T[H(s+7e6)%T.length],p=me+">"+o+"@"+l;J.push({pair:p,seed:s,a:me,b:o,deckP:d,deckE:e},{pair:p,seed:s,a:o,b:me,deckP:e,deckE:d})};
const pool=["CHLb","ga9hx","R1h","MUSEqx","P2","F6h","CHLp","MUSE7t"],hun=["G2x18","G2x7","G2x8","G1x15"];[...pool,...hun].forEach(o=>V[o]=Q[o]);
for(let i=0;i<100;i++)pool.forEach((o,k)=>["R12","A17","A23"].forEach(a=>{add(a,o,sb+i*10+k,"bal");if(i<50)add(a,o,sb+1e5+i*10+k,"str")}));
for(let i=0;i<50;i++)hun.forEach((o,k)=>["A17","A23"].forEach(a=>add(a,o,sb+2e5+i*10+k,"str")));
for(let i=0;i<500;i++)["A17","A23"].forEach(a=>add(a,"R12",sb+3e5+i,"bal"));
J.map((j,n)=>[H(j.seed*3+j.pair.length*7+n),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,Object.keys(V).filter(k=>!V[k]));
