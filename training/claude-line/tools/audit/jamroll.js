const run=require("./cards/tests/lib.js")("./v0e.html");
console.log(run(`(function(){var o=[],bad=0,n=0,jam=0,mir=0;var T=["giant","golem","pekka","royalgiant","giantskel","knight","prince"];
T.forEach(function(a){T.forEach(function(b){[0,12].forEach(function(dx){
 function setup(){fresh(9);[["P",550],["E",AH-550],["P",640],["E",AH-640]].forEach(function(q,i){deployUnit(q[0],q[0]==="P"?a:b,118+(q[0]==="P"?dx:0),q[1])});S.units.forEach(function(u){u.deployT=0;u.hp=u.max=CARDS[u.key].hp*3})}
 function go(k){for(var i=0;i<k&&!S.over;i++){S.elixirP=S.elixirE=0;step(SIM_H)}}
 setup();var snaps=[],h=[];for(var t=0;t<20;t++){go(75);if(S.units.some(function(u){return (u._jt||0)>=1.9||u.passT>0||u.jamGo>0}))jam++;h.push(stateHash());snaps.push(snapState())}
 for(var t=0;t<19;t++){restoreState(snaps[t]);go(75);n++;var hh=stateHash();if(hh!==h[t+1]){bad++;if(o.length<6)o.push(a+" v "+b+" dx"+dx+" from "+t)}}
})})});return "rewinds "+n+" different "+bad+" samples with a jam "+jam+" "+o.join(" | ")})()`));
