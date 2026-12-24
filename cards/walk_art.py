# walk_art.py: the owner-approved walks (12-24) for Goblins, Spear Goblins and Ice Wizard and the soft frost shot. Picture only. Sheets are made by training/claude-line/art-walk (branch claude/a3-claude-line).
# Poses in a sheet: 0 stand, 3 wind-up, 4 hit, walk = 1, 2, 5 and up.
import re, os, base64, json
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art-in-use', 'walks', '')
def apply(h):
    N={'goblins':11,'speargobs':11,'icewizard':15}
    for k in ('goblins','speargobs','icewizard'):
        b=base64.b64encode(open(D+k+'.webp','rb').read()).decode()
        h,n=re.subn(r'(?<![a-zA-Z])'+k+r':\["data:image/webp;base64,[A-Za-z0-9+/=]+"',lambda m:k+':["data:image/webp;base64,'+b+'"',h);assert n==1,(k,n)
        h,n=re.subn(r'(?<![a-zA-Z])'+k+r':\{n:5,kind:"troop"\}',k+':{n:%d,kind'%N[k]+':"troop"}',h);assert n==1,(k,n)
    a='  if(moved && u.key==="pekka") return';assert h.count(a)==1
    h=h.replace(a,'  if(moved && _walkN[u.key]){ var wn = _walkN[u.key], wi = Math.floor(strideOf(u).n*wn*0.375) % wn; return wi < 2 ? wi + 1 : wi + 3; } /* one full turn = two steps; a calm step for his speed */\n'+a)
    h=h.replace('function frameForUnit(u){','var _walkN = {goblins:8, speargobs:8, icewizard:12};\nfunction frameForUnit(u){',1)
    import json;Z=json.load(open(D+'scale.json'))
    c='var hU = 2.73*ds, wU = hU*(swU/shU);';assert h.count(c)==1
    h=h.replace(c,'var zU = '+json.dumps(Z).replace('"','').replace(' ','')+'[u.key] || 1, hU = 2.73*ds*zU, wU = hU*(swU/shU);') # taller sheets (raised staff, hop room): the body itself stays the same size
    c='if(wU > 3.6*ds){ wU = 3.6*ds;';assert h.count(c)==1;h=h.replace(c,'if(wU > 3.6*ds*zU){ wU = 3.6*ds*zU;')
    x=h.index('function frostSpray(');y=h.index('\n}\n',x)+2 # only this function
    h=h[:x]+open(D+'frost.js',encoding='utf8').read().rstrip()+h[y:]
    b='Math.abs(Math.sin(strideOf(u).n*Math.PI))*2)';assert h.count(b)==1,h.count(b)
    h=h.replace(b,'(_walkN[u.key] ? 0 : Math.abs(Math.sin(strideOf(u).n*Math.PI))*2))') # the bounce is in the drawing, so the planted foot stays down
    return h
