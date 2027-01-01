# dt_read.py: arm scores against R12 on ordinary mirror decks; then "arm X if feature >= / <= t, else R12" (or arm X everywhere) chosen on half the decks, scored on the other half, both ways, 200 random splits. Error = by deck of the averaged held-out gain.
import json,glob,collections as c,numpy as np
Q=c.defaultdict(list);n=bad=0
for f in glob.glob('runs/teacher/dt1/d.?'):
    for l in open(f):
        r=json.loads(l);X=r['pair'].split('>')[0];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[X,(r['seed']-445000000)//10].append(1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5)
F=json.load(open('runs/teacher/dt1/feat.json'));N=len(F);A=sorted({k[0] for k in Q});print('games',n,'faults',bad)
G=np.array([[np.mean(Q[a,i])-.5 if Q.get((a,i)) else 0. for i in range(N)] for a in A])
M=[(('all','',0),np.ones(N,bool))]
for k in F[0]:
    v=np.array([f[k] for f in F])
    for t in sorted(set(np.quantile(v,[.25,.33,.5,.67,.75]))):
        for s,m in(('>=',v>=t),('<=',v<=t)):
            if .2<=m.mean()<=.8:M.append(((k,s,round(float(t),2)),m))
for a,g in zip(A,G):print('%-8s over even %+.3f +-%.3f'%(a,g.mean(),1.96*g.std(ddof=1)/N**.5),' corr:',' '.join('%s %+.2f'%(k,np.corrcoef(g,[f[k] for f in F])[0,1]) for k in F[0]))
W=np.array([m for _,m in M],float);rng=np.random.default_rng(1);held=np.zeros(N);pk=c.Counter()
for _ in range(200):
    h=rng.permutation(N)<N//2
    for s in(h,~h):
        T=(G[:,None,:]*W[None])[:,:,s].mean(2);a,m=np.unravel_index(T.argmax(),T.shape);use=T[a,m]>0;held[~s]+=(G[a]*W[m])[~s]*use;pk[A[a],M[m][0]]+=1
held/=200;print('held-out gain of the best switch %+.4f +-%.4f'%(held.mean(),1.96*held.std(ddof=1)/N**.5));print(pk.most_common(8))
T=(G[:,None,:]*W[None]).mean(2);o=np.dstack(np.unravel_index(np.argsort(-T.ravel())[:8],T.shape))[0];print([(A[a],M[m][0],round(float(T[a,m]),3)) for a,m in o])
