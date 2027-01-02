// mk_conf47.js: does dial1's FULL step (runs/r15c.json) hold against other styles, not only against R14? Both in the same hands (own ORDINARY test deck) against conf46's 16 rivals; rival deck ordinary TEST (100 seeds a rival) or strong (50), one seat each.
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),c46=J0("teacher/conf46/v.json"),N=J0("strong-test2.json"),T=J0("decklib3.json").test,D=R+"teacher/conf47/",V={R14:J0("r14.json"),R15:J0("r15c.json")},J=[],sb=449e6;
if(fs.existsSync(D+"jobs.json"))throw new Error("conf47 exists");
const get=k=>c46[k],H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
["CHLb","ga9hx","R1h","MUSEqx","P2","F6h","CHLp","MUSE7t","G2x18","G1x18","G2x7","G2x8","G1x15","A17","OW1","OW5n"].forEach((o,q)=>{V[o]=get(o);if(!V[o]||!V[o].W)throw new Error("no "+o);for(let i=0;i<150;i++){const st=i>=100,s=sb+q*1000+i,d=T[H(s)%T.length],L=st?N:T,e=L[H(s+7e6)%L.length];for(const a of["R14","R15"])J.push({pair:a+">"+o+"@"+(st?"str":"bal"),seed:s,...(i%2?{a:o,b:a,deckP:e,deckE:d}:{a,b:o,deckP:d,deckE:e})})}});
J.map((j,n)=>[H(j.seed*3+n),j]).sort((a,b)=>a[0]-b[0]).forEach((x,i)=>J[i]=x[1]);
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length);
