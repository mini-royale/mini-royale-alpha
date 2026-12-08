# mkteachoff.py: build the TEACHER-ONLY engine /home/user/engines/bv18-teachoff.html from the ship engine (adds the __offTeach hook; live game never defines it)
s=open('/home/user/engines/bv18-om.html').read()  # teacher = OM engine (ship + opponent-model features)
a='if(typeof window !== "undefined" && window.__mrRec) window.__mrRec(side, rowsL, pickL); // BV18 training-only decision recorder (undefined in the live game; reads only, no RNG)'
hook=a+'''
      if(typeof window !== "undefined" && window.__offTeach && ROLLING===0 && rowsL.length > 1 && S.elapsed - (mem._otT||-9) >= 1.0){ /* TEACHER-ONLY ENGINE (bv18-teachoff): roll EVERY attack candidate + hold, record scores for policy distillation */
        mem._otT = S.elapsed; var otW = D.W || LA_W, otSc = [];
        for(var oti = 0; oti < rowsL.length; oti++){ otSc.push(rollout(side, D, oti === 0 ? null : (function(cn){ return function(){ PC(cn.i, cn.x, cn.y); }; })(LC[oti-1]), otW, +(window.__offTeachH || 252))); }
        window.__offTeach(side, rowsL, otSc, pickL); }'''
assert s.count(a)==1; open('/home/user/engines/bv18-teachoff.html','w').write(s.replace(a,hook)); print('built (expect sha f0deb464 (on bv18-om 706e7b54))')
