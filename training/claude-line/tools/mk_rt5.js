// mk_rt5.js <dir> <seed> <pairs>: like mk_rt.js, but the real rival is one of four OTHER bots (same rival for both halves of a deck pair, all four in every shard)
const fs=require("fs"),{execFileSync}=require("child_process"),[d,s,n]=process.argv.slice(2);execFileSync("node",[__dirname+"/mk_rt.js",d,s,n]);
const f=__dirname+"/../runs/teacher/"+d+"/jobs.json",V=["CHLb","ga9hx","R1h","MUSEqx"],J=JSON.parse(fs.readFileSync(f));
J.forEach((j,i)=>{const p=i>>1,v=V[((p>>1)+(p&1))%4];for(const k of["a","b"])if(j[k]==="R11b")j[k]=v});fs.writeFileSync(f,JSON.stringify(J));const c={};J.slice(0,400).forEach((j,i)=>{const k=i%4+":"+(j.a==="R11"?j.b:j.a);c[k]=(c[k]||0)+1});console.log(J.length,c);
