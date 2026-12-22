# mkship.py <engine.html> <seats-resolved.json> <out.html>: release candidate = merged fair engine (mkmerge.py output: no teacher code) + pocket parity + the new Master/Champion/Challenger ladder at elixir 1.0. Easy/Medium untouched.
import json, re, sys, difflib
E = '/home/user/engines/'; s = open(sys.argv[1]).read(); R = json.load(open(sys.argv[2]))
def r(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
old, new = open(E + 'bv39-ship.html').read().split('\n'), open(E + 'bv40-bots.html').read().split('\n')
hunks = [(old[a:b], new[c:d]) for tag, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if tag != 'equal' and any('pkE5' in l for l in old[a:b] + new[c:d])]; assert len(hunks) == 1; r('\n'.join(hunks[0][0]), '\n'.join(hunks[0][1]))
r('var BUILD_VER = 39; /*', 'var BUILD_VER = 40; /* BV40: new Master/Champion/Challenger ladder, every level at the player\'s own elixir rate; bots plan from what they have seen, never the hidden hand; pocket formation parity. */ /*')
i = s.index('  master: [ // BV20 tier move'); j = s.index('\n};', i)
s = s[:i] + ',\n'.join('  %s: [%s]' % (t, ', '.join('function(){ return ladderProf("%s", %d); }' % (t, k) for k in range(5))) for t in ('master', 'champ', 'chlg')) + s[j:]
r('var BOT_LEVELS = {', 'var LADDER = ' + json.dumps({'nets': R['nets'], 'seats': R['seats']}, separators=(',', ':'), ensure_ascii=False) + '''; // BV40 ladder: measured order, one round robin; nets shared by index
var LADDER_CACHE = {};
function ladderProf(t, i){ var key = t + i; if(LADDER_CACHE[key]) return LADDER_CACHE[key]; var p = JSON.parse(JSON.stringify(LADDER.seats[t][i])); ["MLP","ATKNET","DEFNET","MATKNET","SPELLNET","PROP"].forEach(function(k){ if(typeof p[k] === "string") p[k] = LADDER.nets[+p[k].slice(1)]; }); return (LADDER_CACHE[key] = p); }
var BOT_LEVELS = {''')
e = R['elo']; J = lambda x: json.dumps(x, separators=(',', ':'))
s, n = re.subn(r'var CHLG_ELO = \[[^\]]*\];', 'var CHLG_ELO = ' + J(e['chlg']) + '; /* BV40 measured ladder */', s, count=1); assert n == 1
r('[2440,2440,2480,2520,2520],[2550,2560,2560,2560,2580],CHLG_ELO]', J(e['master']) + ',' + J(e['champ']) + ',CHLG_ELO]')
r('master:[2440,2440,2480,2520,2520], champ:[2550,2560,2560,2560,2580], chlg:CHLG_ELO', 'master:%s, champ:%s, chlg:CHLG_ELO' % (J(e['master']), J(e['champ'])))
for w in ('dTeach', 'oTeach', 'pTeach', 'LA_FOE_OVR'): assert w not in s, w
open(sys.argv[3], 'w').write(s); print('wrote', sys.argv[3], len(s))
