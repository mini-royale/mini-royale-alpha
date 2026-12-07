// Fixed bot-legal deck library for deck-identity draws: the game's 10 AI_DECKS + 10 seeded rolls of
// each archetype from the game's own genArchetypeDeck(name, forBot=true) (no Berserker, Hog lock kept).
"use strict";
const fs = require("fs"), path = require("path");
const { setup } = require("./pool.js");
const env = setup(), g = env.g, realRandom = g.Math.random;
let a = 20261207; g.Math = Object.create(g.Math); g.Math.random = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const lib = env.run("AI_DECKS").map(d => d.slice()), seen = new Set(lib.map(d => d.slice().sort().join()));
["beatdown", "hogcycle", "control", "cycle", "siege"].forEach(n => { let got = 0, tries = 0;
  while(got < 10 && tries++ < 200){ const d = env.run(`genArchetypeDeck("${n}", true)`); if(!d) continue; const k = d.slice().sort().join(); if(seen.has(k)) continue; seen.add(k); lib.push(d.slice()); got++; } });
const ok = lib.every(d => env.run(`validDeck(${JSON.stringify(d)})`) && d.indexOf("berserker") < 0);
fs.writeFileSync(path.join(__dirname, "runs", "decklib.json"), JSON.stringify(lib));
const cards = new Set(); lib.forEach(d => d.forEach(k => cards.add(k)));
console.log("decks", lib.length, "valid+no-berserker", ok, "distinct cards", cards.size, "of POOL", env.run("POOL.length"));
