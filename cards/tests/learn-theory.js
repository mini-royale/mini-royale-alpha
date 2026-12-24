// how fast does the learning pay off if this player really is weaker against some decks? True win chances are drawn at random (spread sd), changed decks differ a little from their parent. node learn-theory.js <file>
const run=require("./lib.js")(process.argv[2]);
for(const t of ["champ","chlg"])for(const sd of [0,0.1,0.2])console.log(t,"spread",sd,run(`(function(){var T="${t}",sd=${sd},rn=mulberry(7),g=function(){return (rn()+rn()+rn()+rn()+rn()+rn()-3)/0.707},R=120,N=100,a=[0,0,0,0],b=[0,0,0,0];
for(var r=0;r<R;r++){var P={},o={champ:{run:0,m:[]},chlg:{run:0,m:[]}},base=aiLearnDecks(T,{m:[]}).map(function(c){P[aiDeckId(c.d)]=Math.max(.03,Math.min(.97,.5+sd*g()));return c});
 var cl=function(d){var best=0,bv=-1;base.forEach(function(c){var k=c.d.filter(function(x){return d.indexOf(x)>=0}).length;if(k>bv){bv=k;best=c}});return P[aiDeckId(best.d)]};
 for(var k=0;k<N;k++){difficulty=T;window.__HEADLESS=true;var seed=r*1000+k,old=effectiveAiDeck(seed).deck,pk=aiLearnPick(T,seed,o)||{d:old,p:.5,x:0},id=aiDeckId(pk.d);if(P[id]==null)P[id]=Math.max(.03,Math.min(.97,cl(pk.d)+sd*.5*g()-.02));var i=k<10?0:k<25?1:k<50?2:3;a[i]+=P[aiDeckId(old)];b[i]+=P[id];aiLearnAdd(o,T,pk,rn()<P[id]?1:0)}}
 var n=[10,15,25,50];return n.map(function(x,i){return ["match 1-10","11-25","26-50","51-100"][i]+": old "+(a[i]/R/x).toFixed(3)+" learn "+(b[i]/R/x).toFixed(3)}).join(" | ")})()`));
