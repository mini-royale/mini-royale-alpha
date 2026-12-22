// Headless engine loader (A3 setup, Claude Code). Runs the game's own inline
// scripts from index.html inside a Node vm with inert DOM stubs — no browser,
// no network. The sim, bots and duel harness are the file's own code, untouched.
"use strict";
const fs = require("fs"), vm = require("vm"), crypto = require("crypto");
function stub(){ // universal inert object: any property, any call, any assignment
  const f = function(){ return P; };
  const P = new Proxy(f, {
    get(t, k){
      if(k === Symbol.toPrimitive) return () => 0;
      if(k === "then") return undefined;
      if(k === Symbol.iterator) return function*(){};
      if(k === "length") return 0;
      if(k === "style" || k === "classList" || k === "dataset") return P;
      if(k === "contains") return () => false;
      if(k === "querySelectorAll" || k === "getElementsByTagName") return () => [];
      if(k === "value" || k === "textContent" || k === "innerHTML") return "";
      return P;
    },
    set(){ return true; }, apply(){ return P; }, construct(){ return P; }
  });
  return P;
}
function load(file){
  const html = fs.readFileSync(file, "utf8");
  const sha = crypto.createHash("sha256").update(html).digest("hex");
  const scripts = []; const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g; let m;
  while((m = re.exec(html))) scripts.push(m[1]);
  const S = stub(), store = new Map();
  const ctx = {
    console, Math, JSON, Date, Array, Object, String, Number, Boolean, RegExp, Error, TypeError, Map, Set, WeakMap, Promise, Symbol, Proxy, Reflect, Uint8Array, Float32Array, Float64Array, Int32Array, Uint32Array, ArrayBuffer, DataView, Infinity, NaN, isFinite, isNaN, parseInt, parseFloat, encodeURIComponent, decodeURIComponent, URLSearchParams, TextEncoder, TextDecoder,
    setTimeout: () => 0, clearTimeout: () => {}, setInterval: () => 0, clearInterval: () => {},
    requestAnimationFrame: () => 0, cancelAnimationFrame: () => {},
    document: S, navigator: { userAgent: "node", clipboard: S, share: undefined }, location: { search: "", hash: "", href: "file:///index.html", origin: "null", pathname: "/index.html" },
    localStorage: { getItem: k => store.has(k) ? store.get(k) : null, setItem: (k, v) => store.set(k, String(v)), removeItem: k => store.delete(k) },
    sessionStorage: { getItem: () => null, setItem: () => {}, removeItem: () => {} },
    Image: function(){ return S; }, Audio: function(){ return S; }, performance: { now: () => Date.now() },
    matchMedia: () => ({ matches: false, addEventListener(){}, addListener(){} }), getComputedStyle: () => S,
    addEventListener(){}, removeEventListener(){}, devicePixelRatio: 1, innerWidth: 400, innerHeight: 800, screen: S, visualViewport: null,
    history: { pushState(){}, replaceState(){}, state: null }, fetch: () => Promise.reject(new Error("no network")),
    Peer: undefined, mqtt: undefined, AudioContext: undefined, webkitAudioContext: undefined
  };
  ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx;
  // Plain global object (Node 22 DONT_CONTEXTIFY): no C++ interceptor on every global lookup, as in a browser. SLOWVM=1 = the old sandbox.
  if(process.env.SLOWVM || !(vm.constants && vm.constants.DONT_CONTEXTIFY)){ vm.createContext(ctx); scripts.forEach((src, i) => vm.runInContext(src, ctx, { filename: "index.html#script" + i })); ctx.__sha256 = sha; return ctx; }
  const g = vm.createContext(vm.constants.DONT_CONTEXTIFY);
  Object.keys(ctx).forEach(k => { if(["window", "self", "globalThis"].includes(k)) return; if(k in g && k !== "console" && k !== "performance") return; g[k] = ctx[k]; }); // natives stay the context's own
  g.window = g; g.self = g;
  scripts.forEach((src, i) => vm.runInContext(src, g, { filename: "index.html#script" + i }));
  g.__sha256 = sha;
  return g;
}
module.exports = { load };
