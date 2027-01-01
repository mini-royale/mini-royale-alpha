# conf44_read.py [dir]: arms minus R12 on the same seeds per deck library, straight scores; errors by seed (both seats together). Two arms: 97.5% bounds = 1.15 x printed.
import json,glob,sys,collections as c,numpy as np
D=sys.argv[1] if len(sys.argv)>1 else 'conf44';Q=c.defaultdict(lambda:c.defaultdict(list));n=bad=0
for f in glob.glob('runs/teacher/'+D+'/d.?'):
    for l in open(f):
        r=json.loads(l);X,o=r['pair'].split('>');o,lib=o.split('@');me='P' if r['a']==X else 'E';n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[X,lib][o,r['seed']].append(1 if r['winner']==me else 0 if r['winner'] in('P','E') else .5)
print('games',n,'faults',bad);P=('CHLb','ga9hx','R1h','MUSEqx','P2','F6h','CHLp','MUSE7t')
def s(v):v=np.array(v);return '%+.4f +-%.4f (%d seeds)'%(v.mean(),1.96*v.std(ddof=1)/len(v)**.5,len(v))
ok=lambda v:len(v)==2
for A in sorted({k[0] for k in Q}-{'R12'}):
    for lib in('bal','str'):
        a,b=Q[A,lib],Q['R12',lib]
        for nm,S in(('all 8',P),('usual',P[:4]),('unseen',P[4:])):
            K=[k for k in a if k[0] in S and ok(a[k]) and ok(b.get(k,[]))];print(A,lib,nm,'%.3f vs R12 %.3f'%(np.mean([np.mean(a[k]) for k in K]),np.mean([np.mean(b[k]) for k in K])),s([np.mean(a[k])-np.mean(b[k]) for k in K]))
        for o in sorted({k[0] for k in a}-set(P)):print(A,lib,'straight vs',o,'over even',s([np.mean(v)-.5 for k,v in a.items() if k[0]==o and ok(v)]))
