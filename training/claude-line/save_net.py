# save_net.py <dir[,dir]> [H|W]: can a model tell WHEN to save (kind H = before attacks, W = before any play)? Per hold length one ridge regression on (win chance of the hold - playing now); compact state or whole board. 5 folds by match, shrinkage picked inside the training folds; the number that counts = held-out gain of doing what the model says.
import json,glob,sys,math,numpy as np
KEYS=json.load(open('runs/teacher/nc1/keys.json'));KI={k:i for i,k in enumerate(KEYS)};NK=len(KEYS);KD=['back','bldg','conv','cycle','pump','siege','split','support','tank','wincon']

def sit(b,xy,fl): # kind W: how near the threat is, what stands against it, where the card goes (own frame)
    foe=[u for u in b['u'] if not u[1]];ln=[u for u in foe if (u[2]>=270)==fl];n=min([u[3] for u in foe],default=820);nl=min([u[3] for u in ln],default=820)
    th=sum(u[4] for u in foe if u[3]<470)/1000;ow=sum(u[4] for u in b['u'] if u[1] and u[3]<430)/1000;d=min([math.hypot(u[2]-xy[0],u[3]-xy[1]) for u in foe],default=500)
    return [n/820,nl/820,float(n<330),float(n<470),th,ow,min(ow/(th+.1),3),min(d,500)/500,xy[1]/820,float(xy[1]>380)]
KW=sys.argv[2] if len(sys.argv)>2 else 'H';C=[];B=[];Y=[];G=[];gi=0
for d in sys.argv[1].split(','):
    for f in glob.glob('runs/teacher/'+d+'/f.*'):
        for l in open(f):
            try:g=json.loads(l)
            except ValueError:continue
            gi+=1
            for x in g['d']:
                if x['kind']!=KW:continue
                b=x['b'];xy=x['xy'][0] if isinstance(x['xy'][0],list) else x['xy'];fl=xy[0]>=270;key,kd=(x['k'][0].split(':')+[''])[:2];tm,tf=b['tm'],b['tf']
                if fl:tm=[tm[1],tm[0],tm[2]];tf=[tf[1],tf[0],tf[2]]
                m=[0.]*4;a=[0.]*4;g4=[0.]*(4*NK);hk=[0.]*NK;cd=[0.]*NK
                for u in b['u']:
                    w=(0 if u[1] else 2)+(0 if (u[2]>=270)==fl else 1);m[w]+=u[4]/1000;a[w]=max(a[w],(u[3] if u[1] else 820-u[3])/820)
                    if u[0] in KI:g4[w*NK+KI[u[0]]]+=u[4]/1000
                for h in b['h']:
                    if h in KI:hk[KI[h]]=1.
                if key in KI:cd[KI[key]]=1.
                t=x['t']/10800;lead=(sum(tm)-sum(tf))/5000
                C.append([x['el']/10,x['est']/10,(x['el']-x['est'])/10,float(x['est']<3),t,float(t>.66),lead,abs(lead),x['val'][0]-x['val'][1] if 'val' in x else 0.]+[v/2534 for v in tm+tf]+[float(v<=0) for v in tm[:2]+tf[:2]]+m+a+[float(kd==k) for k in KD]+(sit(b,xy,fl) if KW=='W' else []));B.append(C[-1]+(x['x'][0] if 'x' in x else [])+g4+hk+cd)
                P=[sum(v)/len(v) for v in x['v']];Y.append([p-P[0] for p in P[1:]]);G.append(gi)
Y=np.array(Y);G=np.array(G);n=len(Y);print(gi,'matches',n,'moments')
def rid(X,Y,l):mu,sd=X.mean(0),X.std(0)+1e-3;Z=((X-mu)/sd).clip(-5,5);ym=Y.mean(0);K=Z@Z.T if Z.shape[1]>len(Z) else None;W=np.linalg.solve(Z.T@Z+l*np.eye(Z.shape[1]),Z.T@(Y-ym));return lambda Q:((Q-mu)/sd).clip(-5,5)@W+ym
def gain(P,Y,G,mar):
    q=P.argmax(1);g=np.where(P.max(1)>mar,Y[np.arange(len(q)),q],0);u,i=np.unique(G,return_inverse=True);r=np.bincount(i,g-g.mean());return g.mean(),1.96*math.sqrt((r**2).sum())/len(g),(P.max(1)>mar).mean()
def cvp(X,Y,G,l,k=5):
    P=np.zeros_like(Y)
    for f in range(k):tr=G%k!=f;P[~tr]=rid(X[tr],Y[tr],l)(X[~tr])
    return P
LS=[100,300,1000,3000,10000,30000,100000]
for nm,X in(('compact',np.array(C,float)),('board',np.array(B,float))):
    P=np.zeros_like(Y);L=[]
    for f in range(5):
        tr=G%5!=f;l=min(LS,key=lambda l:((cvp(X[tr],Y[tr],G[tr]//5,l,4)-Y[tr])**2).mean());L.append(l);P[~tr]=rid(X[tr],Y[tr],l)(X[~tr])
    print(nm,X.shape[1],'inputs, shrink',L,'squared error against no model %.5f / %.5f'%(((P-Y)**2).mean(),(Y**2).mean()))
    for mar in(0,.005,.01,.02):print('  margin %.3f: held-out gain %+.4f +- %.4f, waits %.0f%%'%((mar,)+gain(P,Y,G,mar)[:2]+(100*gain(P,Y,G,mar)[2],)))
