// determinism: same games twice in fresh envs, plus old-vs-new engine change count
const fs=require("fs"),C="/home/user/mini-royale-alpha/training/claude-line/",{setup,duel,addVariants}=require(C+"pool.js");const V=JSON.parse(fs.readFileSync(C+"runs/bv39/lad2-v.json")),L=JSON.parse(fs.readFileSync(C+"runs/decklib.json"));
const run=()=>{const env=setup();addVariants(env,V);return [["P2","MUSE7"],["MUSE","CHLp"],["D240","P2"],["ga7p","MUSEd"]].map(([a,b],i)=>{const r=duel(env,777+i,a,b,L[i*3],L[i*5+1]);return [r.winner,r.hpP,r.hpE,r.ticks].join()})};
const a=run(),b=run();console.log(a.join(" | "));console.log("repeat identical",a.join()===b.join());
