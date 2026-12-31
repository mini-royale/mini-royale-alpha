# quiet_net.py <dir,dir>: can a small net learn from quiet moments which play beats waiting? 5 folds by match, 3 nets averaged; pick best predicted option if above a margin. Gain a moment on held-out matches (both runs), errors by match.
import json,glob,sys,math,collections as c,numpy as np,torch,torch.nn as nn
torch.manual_seed(0);torch.set_num_threads(4);K={};SP={'wait':0,'back':1,'mid':2,'bridge':3};X=[];U=[];UK=[];C=[];Y=[];MO=[];Q=[];mo=0;q=0
kid=lambda k:K.setdefault(k,len(K)+1)
for dr in sys.argv[1].split(','):
  for f in sorted(glob.glob('runs/teacher/'+dr+'/f.*')):
    for l in open(f):
        try:r=json.loads(l)
        except ValueError:continue
        q+=1
        for d in r['d']:
            b=d['b'];hd=[kid(k) for k in b['h']][:4];hd+=[0]*(4-len(hd));w=sum(d['v'][0])/2
            for o,v in zip(d['o'][1:],d['v'][1:]):
                if not v:continue
                fl=o[3]>270;m=lambda x:(540-x if fl else x)/540 # mirrored: the play is always on the left
                tm=b['tm'];tf=b['tf'];tm=[tm[1],tm[0],tm[2]] if fl else tm;tf=[tf[1],tf[0],tf[2]] if fl else tf
                X.append([d['el']/10,d['est']/10,d['t']/10800]+[t/4000 for t in tm+tf]+[SP[o[0]]==i for i in(1,2,3)]);C.append([kid(o[1])]+hd)
                us=b['u'][:24];UK.append([kid(u[0]) for u in us]+[0]*(24-len(us)));U.append([[u[1],m(u[2]),u[3]/820,u[4]/1000] for u in us]+[[0]*4]*(24-len(us)));Y.append(sum(v)/2-w);MO.append(mo);Q.append(q)
            mo+=1
T=torch.tensor;X=T(np.array(X,'f'));U=T(np.array(U,'f'));UK=T(np.array(UK));C=T(np.array(C));Y=T(np.array(Y,'f'));MO=np.array(MO);Q=np.array(Q);print(q,'matches',mo,'moments',len(Y),'plays, mean',float(Y.mean()))
class N(nn.Module):
    def __init__(s,e=8,h=24):super().__init__();s.e=nn.Embedding(70,e,padding_idx=0);s.u=nn.Linear(2*e+7,h);s.o=nn.Sequential(nn.Linear(X.shape[1]+2*e+h,32),nn.ReLU(),nn.Dropout(.2),nn.Linear(32,1))
    def forward(s,i):
        c=s.e(C[i,0]);k=UK[i];w=(k>0).float()[...,None];z=(torch.relu(s.u(torch.cat([s.e(k),c[:,None].expand(-1,24,-1),U[i],X[i,-3:][:,None].expand(-1,24,-1)],-1)))*w).sum(1)/4
        return s.o(torch.cat([X[i],c,s.e(C[i,1:]).mean(1),z],-1))[:,0]
P=np.zeros(len(Y));ne=len(Y)
for f in range(5):
    tr=np.where(Q%5!=f)[0];te=np.where(Q%5==f)[0]
    for s in range(3):
        n=N();op=torch.optim.AdamW(n.parameters(),2e-3,weight_decay=.1)
        for ep in range(6):
            n.train()
            for i in np.array_split(np.random.permutation(tr),len(tr)//256):i=T(i);l=((n(i)-Y[i])**2).mean();op.zero_grad();l.backward();op.step()
        n.eval()
        with torch.no_grad():P[te]+=n(T(te)).numpy()/3
y=Y.numpy();print('corr held-out %.3f'%np.corrcoef(P,y)[0,1]);J=c.defaultdict(list)
for i,m in enumerate(MO):J[m].append(i)
for mg in(-.01,0,.01,.02,.03,.05):
    D=c.defaultdict(list);n=0
    for m,L in J.items():
        k=max(L,key=lambda i:P[i]);g=y[k] if P[k]>mg else 0;n+=P[k]>mg;D[Q[L[0]]].append(g)
    N_=sum(map(len,D.values()));mu=sum(map(sum,D.values()))/N_;print('margin %.2f gain a moment %+.4f +- %.4f | plays in %.2f'%(mg,mu,1.96*math.sqrt(sum((sum(x)-mu*len(x))**2 for x in D.values()))/N_,n/N_))
