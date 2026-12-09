// tools/mkvar.js <id> — print the loop variant for a standing-best id (same toVariant as loop.js)
const fs = require("fs"), path = require("path"); const SCAL = ["spellBar", "saveFor", "holdBias", "tieEps"];
const st = JSON.parse(fs.readFileSync(process.env.STATE || path.join(__dirname, "..", "runs", "loop3", "state.json")));
const all = [...st.standing, ...(st.exploiters || [])]; const x = all.filter(e => e.id === process.argv[2]).pop(); if(!x) throw new Error("no " + process.argv[2]);
const g = x.g, NET = b => JSON.parse(fs.readFileSync(path.join(__dirname, "..", "..", "house-pool", b + ".json")));
const v = { base: g.base, FAIR: true, W: Object.assign({}, g.W, { win: 100000 }), F: Object.assign({ lookahead: true }, g.F) }; SCAL.forEach(k => v[k] = g.s[k]);
if(g.d3){ const M = NET(g.base); M.w3 = M.w3.map((w, i) => w + g.d3.w3[i]); M.b3 += g.d3.b3; v.MLP = M; }
process.stdout.write(JSON.stringify(v));
