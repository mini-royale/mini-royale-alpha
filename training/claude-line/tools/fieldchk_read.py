# fieldchk_read.py <dir>: NEW minus OLD on the same matches against held-out rivals; NEW straight against OLD.
import json,glob,sys,collections as c,numpy as np
Q=c.defaultdict(dict);Z=c.defaultdict(list);n=bad=0
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/d.?'):
    for l in open(f):
        r=json.loads(l);X,o=r['pair'].split('>');n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));w=1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5
        if o.startswith('OLD'):Z[r['seed']].append(w)
        else:Q[tuple(o.split('@'))+(r['seed'],)][X]=w
print('games',n,'faults',bad);A=('G2x7','G1x18','A17')
def p(nm,f):
    v=[x for k,x in Q.items() if f(k) and len(x)==2];a=np.array([x['NEW']-x['OLD'] for x in v]);print('%-14s OLD %.3f NEW %.3f  %+.4f +-%.4f (%d)'%(nm,np.mean([x['OLD'] for x in v]),np.mean([x['NEW'] for x in v]),a.mean(),1.96*a.std(ddof=1)/len(a)**.5,len(a)))
p('all held out',lambda k:1);p('strong decks',lambda k:k[1]=='str');p('ordinary',lambda k:k[1]=='bal');p('attackers',lambda k:k[0] in A);p('the others',lambda k:k[0] not in A)
for o in sorted({k[0] for k in Q}):p(o,lambda k:k[0]==o)
v=np.array([np.mean(w) for w in Z.values() if len(w)==2]);print('straight %.4f +-%.4f (%d)'%(v.mean(),1.96*v.std(ddof=1)/len(v)**.5,len(v)))
