# mkom.py: build /home/user/engines/bv18-om.html = ship + 6 OPPONENT-MODEL features appended to every attack row (tracked info only: foeIntel hand after 4 plays, EST elixir).
# Nets read only their first nIn inputs, so every existing net (nIn 104/110) plays identically; nets with nIn 116 can use them (trained by distill_off.py, zero-init).
# Hold and candidate rows are both 110 wide on BV18, so the 6 OM features land at 110..115 on every row (nIn 116).
import sys
src = sys.argv[1] if len(sys.argv) > 1 else '/home/user/engines/bv18-ship.html'; dst = sys.argv[2] if len(sys.argv) > 2 else '/home/user/engines/bv18-om.html'
s = open(src).read()
a = 'var rowsL = [stF.concat(holdF)];\n    LC.forEach(function(cn){ rowsL.push(stF.concat(cn.f)); });'
assert s.count(a) == 1, 'rows anchor'
om = '''var omF = (function(){ /* OPPONENT MODEL (owner goal: foresight = elixir counting + cycle tracking, tracked info only) */
      var fi = foeIntel(); if(!fi.exact) return [0, 0, 0, 0, 0, 0];
      var e = EST(), affN = 0, best = null, minC = 99, wq = 0;
      fi.inHand.forEach(function(k){ var c = CARDS[k]; if(!c) return; minC = Math.min(minC, c.cost); if(c.cost <= e + 1e-6){ affN++; if(!best || c.cost > CARDS[best].cost) best = k; } });
      fi.queue.forEach(function(k){ if(CARDS[k] && CARDS[k].buildingsOnly){ var r = fi.returnsIn(k); if(!wq || r < wq) wq = r; } });
      var tAff = minC < 99 ? Math.max(0, minC - e) / Math.max(0.05, elixirRate()) : 0;
      return [affN/4, best ? CARDS[best].cost/10 : 0, best && CARDS[best].spell ? 1 : 0, best && CARDS[best].buildingsOnly ? 1 : 0, Math.min(10, tAff)/5, wq/4]; })();
    var holdPad = []; for(var hp0 = (LC.length ? LC[0].f.length : holdF.length) - holdF.length; hp0 > 0; hp0--) holdPad.push(0); /* hold row padded to the candidate width if they ever differ (BV18: equal, pad 0) */
    var rowsL = [stF.concat(holdF, holdPad, omF)];
    LC.forEach(function(cn){ rowsL.push(stF.concat(cn.f, omF)); });'''
s = s.replace(a, om)
# ATTACK HEAD (zero-init residual on the attack choice, distilled from the attack teacher): v(row) = MLP(row) + ATKNET(row); absent = identical play
b = '      var valsL = rowsL.map(valOf);'
assert s.count(b) == 1, 'valsL anchor'
s = s.replace(b, b + """
      if(D.ATKNET){ var AN = D.ATKNET; valsL = valsL.map(function(v0, ri){ var r0 = rowsL[ri], hs = AN.b2; for(var ha = 0; ha < AN.h; ha++){ var z = AN.b1[ha]; for(var hb = 0; hb < AN.n; hb++) z += AN.w1[ha*AN.n+hb] * (((r0[hb] || 0) - AN.mu[hb]) / AN.sd[hb]); hs += AN.w2[ha] * Math.tanh(z); } return v0 + hs; }); }""")
open(dst, 'w').write(s); print('built', dst)
