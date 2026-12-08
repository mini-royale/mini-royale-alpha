# mkom.py: build /home/user/engines/bv18-om.html = ship + 6 OPPONENT-MODEL features appended to every attack row (tracked info only: foeIntel hand after 4 plays, EST elixir).
# Nets read only their first nIn inputs, so every existing net (nIn 104/110) plays identically; nets with nIn 116 can use them (trained by distill_off.py, zero-init).
# Also pads the HOLD row to the candidate width (6 zeros where candidates carry ansF) so 116-input nets see aligned features.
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
    var rowsL = [stF.concat(holdF, [0, 0, 0, 0, 0, 0], omF)];
    LC.forEach(function(cn){ rowsL.push(stF.concat(cn.f, omF)); });'''
s = s.replace(a, om); open(dst, 'w').write(s); print('built', dst)
