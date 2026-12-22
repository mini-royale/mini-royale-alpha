// mk_styles.js — exploiter check: P2's own brain (it knows how P2 thinks) bent into styles that attack the waiting game, vs P2. Also P2 on the Challenger decks. Writes runs/bv39/styles-v.json and runs/teacher/<dir>/jobs.json
// usage: node tools/mk_styles.js <dir> <pairs>
const fs = require("fs"), vm = require("vm"), R = __dirname + "/../runs/", V = JSON.parse(fs.readFileSync(R + "bv39/rc1-v.json")), L = JSON.parse(fs.readFileSync(R + "decklib.json")), [dir, n] = process.argv.slice(2), S = (g, b) => Object.assign({}, V[b || "P2"], g);
const X = { RUSH:S({ bank:null, punishAdv:0, punishMin:3, splitEl:4, splitP:1 }), PUNISH:S({ punishAdv:1.5, punishMin:4 }), HOARD:S({ bank:{ el:9.3, adv:9, near:300, sup:1 }, defY:{ y:440, el:9.5 } }), RACE:S({ defY:{ y:250, el:9.8 }, bank:{ el:5, adv:3, near:200, sup:1 } }),
  LATE:S({ defY:{ y:340, el:9.5 } }), EARLY:S({ defY:{ y:620, el:5 } }), SPLIT:S({ splitEl:6, splitP:1, splitY:392 }), NOSUP:S({ bank:{ el:7, adv:2, near:300 } }) };
Object.keys(X).forEach(k => { for(const g in X[k]) if(X[k][g] === null) delete X[k][g]; }); Object.assign(V, X); fs.writeFileSync(R + "bv39/styles-v.json", JSON.stringify(V));
const m = /var CHLG_DECKS = (\[[\s\S]*?\]);\s*(?:\/\/|\n|var)/.exec(fs.readFileSync("/home/user/engines/bv39-ship.html", "utf8")), Q = vm.runInNewContext(m[1]), h = s => { s = Math.imul(s ^ (s >>> 15), 2246822519); s = Math.imul(s ^ (s >>> 13), 3266489917); return (s ^ (s >>> 16)) >>> 0; };
const J = [], add = (pair, a, b, seed, d, e) => J.push({ pair, seed, a, b, deckP:d, deckE:e }, { pair, seed, a:b, b:a, deckP:e, deckE:d });
for(let i = 0; i < +n; i++){ const s = 131000000 + i, d = L[h(s) % L.length], e = L[h(s + 7e6) % L.length]; Object.keys(X).forEach(k => add(k + ">P2", k, "P2", s, d, e));
  add("P2 chlg-deck>CHL", "P2", "CHL", s, Q[i % Q.length], e); add("P2>CHL chlg-deck", "P2", "CHL", s, d, Q[i % Q.length]); add("P2 chlg-deck>MUSE7t chlg-deck", "P2", "MUSE7t", s, Q[i % Q.length], Q[h(s + 3) % Q.length]); }
fs.mkdirSync(R + "teacher/" + dir, { recursive:true }); fs.writeFileSync(R + "teacher/" + dir + "/jobs.json", JSON.stringify(J)); console.log(J.length, "games", Q.length, "chlg decks");
