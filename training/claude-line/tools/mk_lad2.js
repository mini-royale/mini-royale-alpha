// mk_lad2.js — writes runs/bv39/lad2-v.json: seat candidates of both families, with and without the spot look-ahead (d) and patience (p). All at elixir 1.0.
const fs = require("fs"), R = __dirname + "/../runs/bv39/", rd = f => JSON.parse(fs.readFileSync(R + f, "utf8")), o = rd("o1-v.json"), d = rd("dly-v.json"), p = rd("p1-v.json");
const dl = { dLive:p.P440b7.dLive }, pt = { defY:p.P440b7.defY, bank:p.P440b7.bank }, mk = (...a) => Object.assign({}, ...a, { eMul:1 });
const V = { P2:p.P440b7, P3:p.P410b7, P1:p.P1, MUSE7:mk(p.MUSEp, pt), MUSEp:p.MUSEp, MUSEd:mk(p.MUSE, dl), MUSE:p.MUSE, CHLp:mk(o.CHL, dl, pt), CHLd:mk(o.CHL, dl), F6p:mk(o.F6, dl, pt), ga7p:mk(o.BEST, dl, pt), ga9p:mk(o.ga9, dl, pt), O1p:mk(o.O1, pt), D240:d.D240, D195:d["D195x3"], O1:o.O1, CHL:o.CHL };
Object.keys(V).forEach(k => { V[k] = mk(V[k]); }); fs.writeFileSync(R + "lad2-v.json", JSON.stringify(V)); console.log(Object.keys(V).length, "variants");
