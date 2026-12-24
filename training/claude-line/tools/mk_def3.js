// mk_def3.js <dir> <seed> <games> — R3p (R3 with prop3-net) against R3; half the games same deck, half different decks. NET=<file>
"use strict"; const fs = require("fs"), R = __dirname + "/../runs/", [dir, sd, n] = process.argv.slice(2), X = JSON.parse(fs.readFileSync(R + "decklib2.json")), R3 = JSON.parse(fs.readFileSync(R + "teacher/exp1/v.json")).C6c;
const N = JSON.parse(fs.readFileSync(R + (process.env.NET || "prop3-net.json"))), P = JSON.parse(JSON.stringify(R3)); P.PROP.net = N; const V = { R3, R3p:P };
const H = s => { s = Math.imul(s ^ (s >>> 15), 2246822519); s = Math.imul(s ^ (s >>> 13), 3266489917); return (s ^ (s >>> 16)) >>> 0; }, J = [];
for(let i = 0; i < n / 2; i++) for(const s of [0, 1]){ const q = +sd + i; J.push({ pair:(i % 2 ? "R3p>R3x" : "R3p>R3"), seed:q, a:s ? "R3" : "R3p", b:s ? "R3p" : "R3", deckP:X[H(q) % X.length], deckE:X[H(i % 2 ? q + 7e6 : q) % X.length] }); }
const D = R + "teacher/" + dir + "/"; fs.mkdirSync(D, { recursive:true }); fs.writeFileSync(D + "jobs.json", JSON.stringify(J)); fs.writeFileSync(D + "v.json", JSON.stringify(V));
const o = R3.PROP; console.log(J.length, "games; old net keys", o.net.k.length, "new", N.k.length, "same keys", JSON.stringify(o.net.k) === JSON.stringify(N.k), "fields", Object.keys(o).join(","), Object.keys(o.net).join() === Object.keys(N).join());
