# deck_fit.py <out.json> <dirs..>: from all matches on file (live-47 engines) learn what makes a deck strong: cards + pairs in one deck + card against card + the two bots; ridge strengths by held-out matches (split by seed). Writes the fitted tables for deck_make.py.
import json,glob,sys,numpy as np,torch
torch.manual_seed(1);torch.set_num_threads(4);R=[]
for d in sys.argv[2:]:
    J=json.load(open('runs/teacher/%s/jobs.json'%d))
    for f in glob.glob('runs/teacher/%s/[dgf].?'%d):
        for l in open(f):
            try:g=json.loads(l)
            except ValueError:continue
            j=J[g['i']];w=(g['winner'] or 'D') if 'winner' in g else (g['r'].split(',')[0] or 'D') if 'r' in g else None
            y=(1. if w=='P' else 0. if w=='E' else .5) if w else float(g['w'])
            R.append((j['deckP'],j['deckE'],j['a'],j['b'],y,d+str(j['seed'])))
K=sorted({k for r in R for k in r[0]+r[1]});B=sorted({b for r in R for b in r[2:4]});kx={k:i for i,k in enumerate(K)};bx={b:i for i,b in enumerate(B)};n=len(K);N=len(R)
P=np.zeros((N,n),'f');E=np.zeros((N,n),'f');BT=np.zeros((N,len(B)),'f')
for i,r in enumerate(R):
    P[i,[kx[k] for k in r[0]]]=1;E[i,[kx[k] for k in r[1]]]=1;BT[i,bx[r[2]]]+=1;BT[i,bx[r[3]]]-=1
Y=np.array([r[4] for r in R],'f');S=np.unique([r[5] for r in R],return_inverse=True)[1];te=S%5==0
P,E,BT,Y=map(torch.tensor,(P,E,BT,Y));te=torch.tensor(te);tr=~te;print(N,'matches',n,'cards',len(B),'bots, mean',float(Y.mean()))
def fit(lp,lm,idx,it=300):
    c=torch.zeros(n,requires_grad=True);p=torch.zeros(n,n,requires_grad=True);m=torch.zeros(n,n,requires_grad=True);b=torch.zeros(len(B),requires_grad=True);s=torch.zeros(1,requires_grad=True);o=torch.optim.LBFGS([c,p,m,b,s],max_iter=it,history_size=20,line_search_fn='strong_wolfe')
    def lg(i):
        q=torch.triu(p,1);k=m-m.T;return s+(P[i]-E[i])@c+((P[i]@q)*P[i]).sum(1)-((E[i]@q)*E[i]).sum(1)+((P[i]@k)*E[i]).sum(1)+BT[i]@b
    def cl():
        o.zero_grad();L=torch.nn.functional.binary_cross_entropy_with_logits(lg(idx),Y[idx],reduction='sum')+2*(c**2).sum()+lp*(p**2).sum()+lm*(m**2).sum()+.5*(b**2).sum();L.backward();return L
    o.step(cl)
    with torch.no_grad():return lg,(c.detach(),torch.triu(p,1).detach(),(m-m.T).detach(),b.detach())
best=None
for lp in(1e6,100,40,15):
    for lm in(1e6,100,40,15):
        lg,_=fit(lp,lm,tr)
        with torch.no_grad():v=lg(te);L=float(torch.nn.functional.binary_cross_entropy_with_logits(v,Y[te]));a=float(((v>0)==(Y[te]>.5)).float().mean())
        print('pairs %g against %g: held-out log-loss %.4f, right %.3f'%(lp,lm,L,a),flush=True)
        if best is None or L<best[0]:best=(L,lp,lm)
lg,(c,p,m,b)=fit(best[1],best[2],torch.ones(N,dtype=torch.bool))
json.dump(dict(keys=K,c=c.tolist(),p=p.tolist(),m=m.tolist(),n=N,pick=best),open(sys.argv[1],'w'))
o=c.argsort(descending=True);print('best',[(K[i],round(float(c[i]),2)) for i in o[:10]]);print('worst',[(K[i],round(float(c[i]),2)) for i in o[-8:]])
for nm,t in(('pairs',p),('against',m)):
    q=t.flatten().argsort(descending=True)[:8];print(nm,[(K[int(i)//n],K[int(i)%n],round(float(t.flatten()[i]),2)) for i in q])
