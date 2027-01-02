# conf_read.py <dir>: style check, NEW minus OLD on the same seeds
import sys,json,glob,collections as c,numpy as np
Q=c.defaultdict(dict);n=bad=0
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/d.?'):
    for l in open(f):
        r=json.loads(l);X,o=r['pair'].split('>');n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[tuple(o.split('@'))+(r['seed'],)][X]=1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5
print('games',n,'faults',bad);A=('G2x18','G1x18','G2x7','G2x8','G1x15');O=('OW1','OW5n')
def p(nm,f):
    v=[x for k,x in Q.items() if f(k) and len(x)==2];a=np.array([x['NEW']-x['OLD'] for x in v]);print('%-18s OLD %.3f NEW %.3f  %+.4f +-%.4f (%d)'%(nm,np.mean([x['OLD'] for x in v]),np.mean([x['NEW'] for x in v]),a.mean(),1.96*a.std(ddof=1)/len(a)**.5,len(a)))
p('all',lambda k:1);p('strong',lambda k:k[1]=='str');p('balanced',lambda k:k[1]=='bal');p('attackers+A17',lambda k:k[0] in A+('A17',));p('owner-style',lambda k:k[0] in O);p('usual/unseen',lambda k:k[0] not in A+O+('A17',))
for o in sorted({k[0] for k in Q}):p(o,lambda k:k[0]==o)
