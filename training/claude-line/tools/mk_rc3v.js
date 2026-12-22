// mk_rc3v.js — writes runs/bv39/rc3-v.json = rc1-v.json + R1 (P2 + PROP) and the same PROP on four siblings. Not committed (11 MB): rebuild with node tools/mk_rc3v.js
const fs = require("fs"), R = __dirname + "/../runs/", V = JSON.parse(fs.readFileSync(R + "bv39/rc1-v.json")), PROP = { net:JSON.parse(fs.readFileSync(R + "prop1-net.json")), k:2, h:420, m:40 };
for(const [n, b] of [["R1", "P2"], ["ga7r", "ga7p"], ["F6r", "F6p"], ["ga9r", "ga9p"], ["MUSEr", "MUSE7t"]]) V[n] = Object.assign({}, V[b], { PROP, eMul:1 });
fs.writeFileSync(process.argv[2] || R + "bv39/rc3-v.json", JSON.stringify(V));
