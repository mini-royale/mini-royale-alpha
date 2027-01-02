# dialf_read.py <dir>: dials against a field: y = (score of + minus score of -)/2 on the same match; effects, signal test, split-half, and how far attackers and the rest agree; writes step.json.
import json,glob,sys,collections as c,numpy as np,math
D='runs/teacher/'+sys.argv[1]+'/';I=json.load(open(D+'dials.json'));S=np.array(I['S'],float);G=I['G'];Q=c.defaultdict(dict);n=bad=0
for f in glob.glob(D+'d.?'):
    for l in open(f):
        r=json.loads(l);X,o=r['pair'].split('>');n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[r['seed'],int(X[1:]),o][X[0]]=1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5
k=[q for q in sorted(Q) if len(Q[q])==2];y=np.array([(Q[q]['A']-Q[q]['B'])/2 for q in k]);X=S[[q[1] for q in k]];o=np.array([q[2] for q in k])
def fit(X,y):
    A=np.linalg.inv(X.T@X);b=A@X.T@y;e=y-X@b;return b,np.sqrt(np.diag(A)*(e@e)/(len(y)-X.shape[1]))
b,se=fit(X,y);z=b/se;p=len(b);chi=float(z@z);print('games',n,'faults',bad,'matches',len(y),'sd %.3f level %.3f'%(y.std(),np.mean([v for q in k for v in Q[q].values()])),'| chi2 %.1f for %d (z of the sum %+.2f; signal if > +1.65)'%(chi,p,(chi-p)/math.sqrt(2*p)))
at=np.isin(o,['G2x18','G2x8','G1x15','OW5n']);u,_=fit(X[at],y[at]);w,_=fit(X[~at],y[~at])
for i in np.argsort(-abs(z))[:16]:print('%-10s centre %-9.4g %+.4f z %+.1f  attackers %+.3f rest %+.3f'%(G[i][0],I['C0'][i],b[i],z[i],u[i],w[i]))
rng=np.random.default_rng(1);h=[]
for _ in range(200):
    m=rng.permutation(len(y))<len(y)//2;h.append(np.corrcoef(fit(X[m],y[m])[0],fit(X[~m],y[~m])[0])[0,1])
print('split-half %+.2f'%np.mean(h),'attackers against rest %+.2f'%np.corrcoef(u,w)[0,1]);json.dump({'x':np.clip(z/2,-1.5,1.5).tolist(),'z':z.tolist(),'chi':chi},open(D+'step.json','w'))
