// fks_check.js <dir> <net.json>: the game's fkRowS / fkScore must give fork_net.py's own numbers (net.json.check = first 4 decisions)
const fs=require("fs"),[d,nf]=process.argv.slice(2),h=fs.readFileSync(process.env.ENGINE,"utf8"),cut=n=>{const i=h.indexOf("function "+n+"(");let j=h.indexOf("{",i),k=1;while(k){j++;if(h[j]=="{")k++;if(h[j]=="}")k--}return h.slice(i,j+1)},HYP=Math.hypot;
eval(cut("fkRowS")+cut("fkScore")+";globalThis.R=fkRowS;globalThis.F=fkScore");const N=JSON.parse(fs.readFileSync(nf)),C=JSON.parse(fs.readFileSync(nf+".check")),D=[];
for(const l of fs.readFileSync(__dirname+"/../runs/teacher/"+d+"/f.0","utf8").split("\n").slice(0,20)){if(l)D.push(...JSON.parse(l).d)}let mr=0,mp=0,c=0;
for(let i=0;i<4;i++){const x=D[i],ref=[0,...x.xy.find(v=>v)],s=[];x.opt.slice(0,3).forEach((_,q)=>{const r=R(N.keys,x.b,x.t,x.el,x.est,x.xy[q]?[x.k[q],...x.xy[q]]:null,ref);C.x[i][q].forEach((v,j)=>{mr=Math.max(mr,Math.abs(v-r[j]));});s.push(F(N,r,(x.val[q]-x.val[0])/500)+(q?N.o:0));c++});s.forEach((v,q)=>mp=Math.max(mp,Math.abs(v-s[0]-C.p[i][q])))}
console.log(c,"options, biggest input gap",mr,"biggest score gap",mp);
