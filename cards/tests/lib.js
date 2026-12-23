const {load}=require("./engine.js"),vm=require("vm");
module.exports=f=>{const g=load(f);const run=c=>vm.runInContext(c,g);
run(`var H=1/60; var NEWK=["skelarmy","minionhorde","threemusk","goblinhut","barbhut","tesla","rocket","gobbarrel","rage","mirror","darkprince","poison","icewizard","princess","log"];
function fresh(seed){ window.__HEADLESS=true; TRAINING=true; window.__FORCE_SEED=seed; mode="host"; netMode="rollback"; newMatch(AI_DECKS[0].slice()); S.elixirP=10;S.elixirE=10; }
function put(side,key,x,y){ S["elixir"+side]=10; var h=S["hand"+side]; h[0]=key; return playCard(side,0,x,y); }
function my(side,y){ return side==="P"?y:AH-y; }
function ticks(n){ for(var i=0;i<n&&!S.over;i++) step(H); }`);
return run;};
