# scout_read.py <dir>: per kind of option: gain over the own pick on the imagined rivals (chosen there, so flattered) and on the REAL match; "taken" = only where the imagined rivals liked it by more than .02 / .05. Errors by match.
import json,glob,sys,math,collections
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
M=lambda v:sum(v)/len(v);G=collections.defaultdict(lambda:[[] for _ in R]);nd=0
for q,r in enumerate(R):
    for d in r['d']:
        if d['kind']!='N' or None in d['real']['0']:continue
        nd+=1;P0=M(d['v'][0]);r0=M(d['real']['0']);A=[]
        for k,i in d['best'].items():
            w=d['real'][str(i)]
            if None in w:continue
            g=M(d['v'][i])-P0;x=M(w)-r0;A.append((g,x,k));G[k,'0 imagined, best'][q].append(g);G[k,'1 real, best'][q].append(x)
            for m in(.02,.05):G[k,'2 real, taken if > %.2f (else 0)'%m][q].append(x if g>m else 0)
            if g>.02:G[k,'3 real, taken ones only (> .02)'][q].append(x)
        u0=None
        for nm,S in(('ALL usual',('usual',)),('ALL usual+free',('usual','free')),('ALL usual+two',('usual','two')),('ALL usual+counter',('usual','counter')),('ALL everything',('usual','free','two','counter'))):
            B=[a for a in A if a[2] in S];g=max(B) if B else (0,0,0);e=g[1] if g[0]>.02 else 0;G[nm,'chooser, margin .02'][q].append(e);u0=e if u0 is None else u0;G[nm,'chooser minus usual options only'][q].append(e-u0)
print(len(R),'matches, faults',sum(r['bad']>0 for r in R),'|',nd,'decisions')
for k in sorted(G):
    L=G[k];n=sum(map(len,L));m=sum(map(sum,L))/n;print('%-18s %-38s %+.4f +- %.4f (%d)'%(k+(m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in L))/n,n)))
