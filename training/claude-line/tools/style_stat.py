# style_stat.py <dir>: elixir in hand before each play, per bot, all / won / lost
import json,glob,sys,collections as c
q=c.defaultdict(lambda:[0]*5)
for f in glob.glob(sys.argv[1]+'/d.?'):
    for l in open(f):
        if not l.strip(): continue
        r=json.loads(l)
        if not r.get('eb'): continue
        for s,b in(('P',r['a']),('E',r['b'])):
            for t in(b,b+(' WON' if r['winner']==s else ' LOST')):
                for i in range(4): q[t][i]+=r['eb'][s][i]
                q[t][4]+=1
for b,v in sorted(q.items()): print(f'{b:12s} games {v[4]:4d} plays {v[0]/v[4]:.1f} elixir before play {v[1]/v[0]:.2f} at<=4.5 {v[2]/v[0]:.2f} at>=7 {v[3]/v[0]:.2f}')
