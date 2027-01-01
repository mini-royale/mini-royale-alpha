// mk_bases16.js: parents of hunt16 (ordinary decks): R12, the strong-deck weights of R14 (even with R12 there: dt1), the average of both, A17, G1x15, G2x8
const fs=require("fs"),R=__dirname+"/../runs/",J0=f=>JSON.parse(fs.readFileSync(R+f)),V=J0("teacher/dt1/v.json"),a=V.H14G2x4,b=V.R12,m=JSON.parse(JSON.stringify(b));
const mix=(x,y)=>typeof x==="number"&&typeof y==="number"?+((x+y)/2).toFixed(4):x&&y&&typeof x==="object"?Object.fromEntries(Object.keys(x).map(k=>[k,k in y?mix(x[k],y[k]):x[k]])):x;
["PAT","dth","bank","defY","holdBias","punishAdv","punishMin","saveFor","spellBar","W"].forEach(k=>{if(a[k]!=null&&b[k]!=null)m[k]=mix(b[k],a[k])});["SPX","PROP"].forEach(k=>m[k].m=mix(b[k].m,a[k].m));
const O={R12:b,G2x4:a,MIX:m,A17:V.A17,G1x15:V.G1x15,G2x8:V.G2x8};fs.writeFileSync(R+"hunt16-bases.json",JSON.stringify(O));console.log(Object.keys(O),JSON.stringify(m.W),m.SPX.m);
