// mk_val3.js <dir> <seed> <games>: matches of near-equal strong fast bots (R11, three hunted attackers) on balanced TRAIN decks of decklib3, to teach the win-chance judge; every 5th match is held out by the trainer.
const fs=require("fs"),R=__dirname+"/../runs/",[dir,sb,n]=process.argv.slice(2),J0=f=>JSON.parse(fs.readFileSync(R+f)),Q=J0("teacher/conf43/v.json"),X=J0("decklib3.json").train,V={R11:J0("r11.json"),G2x18:Q.G2x18,G1x18:Q.G1x18,G2x7:Q.G2x7},N=["R11","R11","R11","G2x18","G1x18","G2x7"],D=R+"teacher/"+dir+"/",J=[];
if(fs.existsSync(D+"jobs.json"))throw new Error(dir+" exists");const H=s=>{s=Math.imul(s^(s>>>15),2246822519);s=Math.imul(s^(s>>>13),3266489917);return(s^(s>>>16))>>>0};
for(let i=0;i<+n;i++){const s=+sb+i;J.push({seed:s,a:N[H(s+1)%6],b:N[H(s+2)%6],deckP:X[H(s)%X.length],deckE:X[H(s+7e6)%X.length]})}
fs.mkdirSync(D,{recursive:true});fs.writeFileSync(D+"jobs.json",JSON.stringify(J));fs.writeFileSync(D+"v.json",JSON.stringify(V));console.log(J.length,"games");
