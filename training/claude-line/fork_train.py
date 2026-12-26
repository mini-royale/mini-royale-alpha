# fork_train.py <A|D> <out.json> <dir[,dir..]>: learn from real branches (fork_rec.js). Target = win chance of an option minus that of the bot's own pick; input = only what the bot knows. 5 folds by match; the number that counts is the held-out gain of switching to the option the model likes, with errors by match.
import json,glob,sys,math,numpy as np,torch,torch.nn as nn
KIND,out,DS=sys.argv[1],sys.argv[2],sys.argv[3].split(',');torch.manual_seed(1);np.random.seed(1);torch.set_num_threads(2)
KEYS=json.load(open('runs/teacher/nc1/keys.json'));KI={k:i for i,k in enumerate(KEYS)};NK=len(KEYS);X=[];Y=[];DI=[];GI=[];VAL=[];SPL=[];gi=di=0
SW='A' # attack rows are already features; defense rows are built here
for d in DS:
    for f in sorted(glob.glob('runs/teacher/'+d+'/f.*')):
        for l in open(f):
            try:g=json.loads(l)
            except ValueError:continue
            gi+=1
            for x in g['d']:
                if x['kind']!=KIND or len(x['v'])<2:continue
                p=[sum(v)/len(v) for v in x['v']]
                for q in range(len(p)):
                    if KIND=='A':r=x['x'][q]
                    else:
                        o=x['o'][q];fl=x['ax']>=270;xo=(540-o[1] if fl else o[1])/540;hk=[0.]*NK
                        if o[0]:hk[KI[o[0]]]=1.
                        tm,tf=x['tm'],x['tf']
                        if fl:tm=[tm[1],tm[0],tm[2]];tf=[tf[1],tf[0],tf[2]]
                        us=[u for u in x['u']];foe=[u for u in us if not u[1]];own=[u for u in us if u[1]]
                        near=lambda L:sum(u[4] for u in L if math.hypot(u[2]-o[1],u[3]-o[2])<110)/2000 if o[0] else 0
                        ld=[0.]*NK;ck=min(foe,key=lambda u:math.hypot(u[2]-x['lx'],u[3]-x['ly']),default=None)
                        if ck and ck[0] in KI:ld[KI[ck[0]]]=1.
                        r=[x['el']/10,x['est']/10,x['t']/10800,min(x['dg'],2000)/1000,x['ly']/820]+[v/2534 for v in tm+tf]+[xo if o[0] else 0,o[2]/820,o[3]=='hold',o[3]=='race',o[3]=='ans',near(foe),near(own),sum(u[4] for u in foe)/4000,sum(u[4] for u in own)/4000,(o[2]-x['ly'])/820 if o[0] else 0]+hk+ld
                    X.append([float(v) for v in r]);Y.append(p[q]-p[0]);DI.append(di);GI.append(gi);VAL.append((x['val'][q]-x['val'][0])/(1 if KIND=='A' else 500));SPL.append([v-w for v,w in zip(x['v'][q],x['v'][0])])
                di+=1
X=np.array(X,'f');Y=np.array(Y,'f');DI=np.array(DI);GI=np.array(GI);VAL=np.clip(np.array(VAL,'f'),-6,6);first=np.r_[True,DI[1:]!=DI[:-1]];FI=np.where(first)[0][DI];mu=X.mean(0);sd=X.std(0)+1e-3;Z=torch.tensor((X-mu)/sd).clamp(-5,5);YT=torch.tensor(Y);VT=torch.tensor(VAL);FT=torch.tensor(FI);print(gi,'matches',di,'decisions',len(Y),'options',X.shape[1],'inputs')
class Net(nn.Module):
    def __init__(s,h=24):super().__init__();s.a=nn.Linear(X.shape[1],h);s.b=nn.Linear(h,1);nn.init.zeros_(s.b.weight);s.k=nn.Parameter(torch.zeros(1))
    def forward(s,i):f=lambda j:s.b(torch.tanh(s.a(nn.functional.dropout(Z[j],.1,s.training))))[:,0];return f(i)-f(FT[i])+s.k*VT[i]
def fit(tr,ep):
    n=Net();o=torch.optim.AdamW(n.parameters(),2e-3,weight_decay=.3)
    for e in range(ep):
        for b in np.array_split(np.random.permutation(tr),len(tr)//256+1):
            b=torch.tensor(b);l=nn.functional.mse_loss(n(b),YT[b]);o.zero_grad();l.backward();o.step()
    return n.eval()
EP=int(sys.argv[4]) if len(sys.argv)>4 else 12;P=np.zeros(len(Y),'f');no=np.where(~first)[0]
for k in range(5):
    n=fit(no[GI[no]%5!=k],EP);te=np.where(GI%5==k)[0]
    with torch.no_grad():P[te]=n(torch.tensor(te)).numpy()
s=no;print('held-out error: zero %.5f model %.5f  corr %.3f'%((Y[s]**2).mean(),((Y[s]-P[s])**2).mean(),np.corrcoef(Y[s],P[s])[0,1]))
def pol(sc,mar):
    g=[];G=[];ch=0
    for a in np.where(first)[0]:
        b=a
        while b<len(DI) and DI[b]==DI[a]:b+=1
        q=a+int(np.argmax(np.where(np.arange(b-a)==0,mar,sc[a:b])));g.append(Y[q]);G.append(GI[a]);ch+=q!=a
    g=np.array(g);u,ix=np.unique(G,return_inverse=True);m=g.mean();r=np.bincount(ix,g-m);return '%+.4f +- %.4f, switches %.0f%%'%(m,1.96*np.sqrt((r**2).sum())/len(g),100*ch/len(g))
for m in(0,.01,.02,.04):print('switch when model gain >',m,pol(P,m))
print('ceiling, choosing with hindsight',pol(Y,0))
n=fit(no,EP);R=lambda t:[float('%.5g'%v) for v in t.detach().flatten().tolist()]
json.dump({'kind':KIND,'nIn':X.shape[1],'h':24,'mu':R(torch.tensor(mu)),'sd':R(torch.tensor(sd)),'w1':R(n.a.weight),'b1':R(n.a.bias),'w2':R(n.b.weight),'b2':R(n.b.bias)[0],'k':float(n.k)},open(out,'w'))
