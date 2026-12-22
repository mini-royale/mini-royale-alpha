// mk_prop.js <dir> <games> — recording jobs for PROP1: P2 plays itself (noPlay teacher labels every defense option, 7 s, one try) against mixed opponents.
const fs = require("fs"), R = __dirname + "/../runs/", V = JSON.parse(fs.readFileSync(R + "bv39/rc1-v.json")), L = JSON.parse(fs.readFileSync(R + "decklib.json")), [dir, n] = process.argv.slice(2);
const o = {}; for(const k of ["P2", "P3", "ga7p", "F6p", "D240", "CHL"]) o[k] = V[k]; o.REC = Object.assign({}, V.P2, { dTeach:{ h0:420, h:0, keep:5, m:40, jit:1, noPlay:1 } });
const H = s => { s = Math.imul(s ^ (s >>> 15), 2246822519); s = Math.imul(s ^ (s >>> 13), 3266489917); return (s ^ (s >>> 16)) >>> 0; }, F = ["REC", "REC", "ga7p", "F6p", "D240", "CHL", "REC", "P3"], J = [];
for(let i = 0; i < +n; i++){ const s = 151000000 + i, f = F[i % 8], sw = (i >> 3) & 1; J.push({ pair:"REC>" + f, seed:s, a:sw ? f : "REC", b:sw ? "REC" : f, deckP:L[H(s) % L.length], deckE:L[H(s + 7e6) % L.length] }); }
fs.mkdirSync(R + "teacher/" + dir, { recursive:true }); fs.writeFileSync(R + "teacher/" + dir + "/jobs.json", JSON.stringify(J)); fs.writeFileSync(R + "teacher/" + dir + "/v.json", JSON.stringify(o)); console.log(J.length);
