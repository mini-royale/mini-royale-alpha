# dials_read.py <dir> [out prefix]: effect of every dial (score of + over -, in points), error by seed (both seats together); chi2 test whether there is any signal; split-half check; writes the moved bots <prefix>-h / -1 / -2 (half, full, double step).
import json,glob,sys,collections as c,numpy as np,math
D='runs/teacher/'+sys.argv[1]+'/';I=json.load(open(D+'dials.json'));S=np.array(I['S'],float);G=I['G'];Q=c.defaultdict(list);K={};n=bad=0
for f in glob.glob(D+'d.?'):
    for l in open(f):
        r=json.loads(l);X=r['pair'].split('>')[0];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[r['seed']].append(1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5);K[r['seed']]=int(X[1:])
s=sorted(k for k in Q if len(Q[k])==2);y=np.array([np.mean(Q[k])-.5 for k in s]);X=S[[K[k] for k in s]]
def fit(X,y):
    A=np.linalg.inv(X.T@X);b=A@X.T@y;e=y-X@b;v=e@e/(len(y)-X.shape[1]);return b,np.sqrt(np.diag(A)*v)
b,se=fit(X,y);z=b/se;p=len(b);chi=float(z@z);print('games',n,'faults',bad,'seeds',len(y),'| chi2 %.1f for %d dials (z of the sum %+.2f; signal if > +1.65)'%(chi,p,(chi-p)/math.sqrt(2*p)))
for i in np.argsort(-abs(z)):print('%-10s centre %-9.4g %+.3f +-%.3f z %+.1f'%(G[i][0],I['C0'][i],b[i],1.96*se[i],z[i]))
rng=np.random.default_rng(1);h=[]
for _ in range(200):
    m=rng.permutation(len(y))<len(y)//2;u,w=fit(X[m],y[m]),fit(X[~m],y[~m]);h.append(np.corrcoef(u[0],w[0])[0,1])
print('split-half correlation of the effects %+.2f'%np.mean(h))
x=np.clip(z/2,-1.5,1.5);print('step',[round(float(v),2) for v in x]);json.dump({'x':x.tolist(),'z':z.tolist(),'chi':chi},open(D+'step.json','w'))
