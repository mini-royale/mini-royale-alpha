// writes brain/cards.json: numeric properties of every card (order fixed) for the brain inputs. usage: ENGINE=.. BUILD_VER=39 node brain/cards.js
const fs = require("fs"), { setup } = require("../pool.js"), env = setup();
const C = JSON.parse(env.run("JSON.stringify(CARDS)")), out = {};
Object.keys(C).sort().forEach(k => { const c = C[k], b = v => v ? 1 : 0; out[k] = [(c.cost||0)/10, (c.hp||0)/3000, (c.dmg||0)/600, (c.range||0)/200, Math.min(3, c.atkSpd||0)/3, (c.speed||0)/60, (c.count||1)/5, b(c.splash), b(c.canAir), b(c.flying), b(c.building), b(c.buildingsOnly), b(c.charge), b(c.spell), (c.radius||0)/100, b(c.siege || c.pump)].map(v => Math.round(v * 1e4) / 1e4); });
fs.writeFileSync(__dirname + "/cards.json", JSON.stringify(out)); console.log(Object.keys(out).length, "cards");
