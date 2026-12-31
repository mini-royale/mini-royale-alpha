# env TR=<dir,..>: train only on these folders. ON=<dir,..>: score held-out only on these folders (train on all); OLD=<net>; BRD=1.
# fork_net.py <A|D> <out.json> <dir[,dir..]>: learn from real branches (fork_rec.js). Target = win chance of an option minus that of the bot's own pick; input = only what the bot knows. 5 folds by match; the number that counts is the held-out gain of switching to the option the model likes, with errors by match.
import os;HID=int(os.environ.get("HID",48));EP=int(os.environ.get("EP",20));BRD=int(os.environ.get("BRD",0))
import json,glob,sys,math,numpy as np,torch,torch.nn as nn
KIND,out,DS=sys.argv[1],sys.argv[2],sys.argv[3].split(',');torch.manual_seed(1);np.random.seed(1);torch.set_num_threads(4)
KEYS=json.load(open('runs/teacher/nc1/keys.json'));KI={k:i for i,k in enumerate(KEYS)};NK=len(KEYS);X=[];Y=[];DI=[];GI=[];SRC=[];ZK=[];VAL=[];HOLD=[];gi=di=0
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
                    if KIND=='A':
                        r=x['x'][q]
                        if BRD: # board seen from the option: units in its lane / the other lane, hand, card and spot (hold: lane of the bot's own best play)
                            b=x['b'];s=next((v for v in [x['xy'][q]]+x['xy'] if v),[270,0]);fl=s[0]>=270;g4=[0.]*(4*NK);hk=[0.]*NK;cd=[0.]*NK;a=[0.]*4
                            for u in b['u']:
                                w=(0 if u[1] else 2)+(0 if (u[2]>=270)==fl else 1)
                                if u[0] in KI:g4[w*NK+KI[u[0]]]+=u[4]/1000
                                a[w]=max(a[w],(u[3] if u[1] else 820-u[3])/820)
                            for h in b['h']:
                                if h in KI:hk[KI[h]]=1.
                            c=x['k'][q].split(':')[0]
                            if c in KI:cd[KI[c]]=1.
                            tm,tf=b['tm'],b['tf']
                            if fl:tm=[tm[1],tm[0],tm[2]];tf=[tf[1],tf[0],tf[2]]
                            r=r+[x['t']/10800,x['el']/10,x['est']/10,(540-s[0] if fl else s[0])/540,s[1]/820]+a+[v/2534 for v in tm+tf]+g4+hk+cd
                    elif KIND=='S': # spell planner: board seen from the aimed lane, card, spot, what stands there; no cast = lane of the best cast
                        b=x['b'];hold=x['xy'][q]==0;s=next(v for v in [x['xy'][q]]+x['xy'] if v);fl=s[0]>=270;g4=[0.]*(4*NK);cd=[0.]*NK;hk=[0.]*NK;a=[0.]*4;n=[0.]*6
                        for u in b['u']:
                            w=(0 if u[1] else 2)+(0 if (u[2]>=270)==fl else 1);a[w]=max(a[w],(u[3] if u[1] else 820-u[3])/820)
                            if u[0] in KI:g4[w*NK+KI[u[0]]]+=u[4]/1000
                            if not hold:
                                ds=math.hypot(u[2]-s[0],u[3]-s[1]);z=0 if u[1] else 3
                                if ds<60:n[z]+=u[4]/1000;n[z+1]+=.2
                                if ds<120:n[z+2]+=u[4]/1000
                        for h in b['h']:
                            if h in KI:hk[KI[h]]=1.
                        if not hold and x['k'][q] in KI:cd[KI[x['k'][q]]]=1.
                        tm,tf=b['tm'],b['tf']
                        if fl:tm=[tm[1],tm[0],tm[2]];tf=[tf[1],tf[0],tf[2]]
                        r=[x['t']/10800,x['el']/10,x['est']/10,float(hold),0 if hold else (540-s[0] if fl else s[0])/540,0 if hold else s[1]/820]+n+a+[v/2534 for v in tm+tf]+g4+hk+cd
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
                        if BRD: # whole board seen from the attacked lane, plus hand
                            g4=[0.]*(4*NK);hh=[0.]*NK;a=[0.]*4
                            for u in us:
                                w=(0 if u[1] else 2)+(0 if (u[2]>=270)==fl else 1)
                                if u[0] in KI:g4[w*NK+KI[u[0]]]+=u[4]/1000
                                a[w]=max(a[w],(u[3] if u[1] else 820-u[3])/820)
                            for h in x['h']:
                                if h in KI:hh[KI[h]]=1.
                            r=r+a+g4+hh
                    X.append(np.array(r,'f'));Y.append(p[q]-p[0]);DI.append(di);GI.append(gi);VAL.append((x['val'][q]-x['val'][0])/(1 if KIND=='A' else 500));HOLD.append(x['k'][q].startswith('hold'))
                SRC.append(DS.index(d));ZK.append(any(u[0]=='berserker' and not u[1] for u in (x['b']['u'] if KIND!='D' else x['u'])) if (KIND=='D' or 'b' in x) else False)
                di+=1
X=np.stack(X);Y=np.array(Y,'f');DI=np.array(DI);GI=np.array(GI);VAL=np.clip(np.array(VAL,'f'),-6,6)
first=np.r_[True,DI[1:]!=DI[:-1]];st=np.where(first)[0];ND=len(st);ln=np.diff(np.r_[st,len(DI)]);M=ln.max();ix=np.full((ND,M),-1)
for d in range(ND):ix[d,:ln[d]]=np.arange(st[d],st[d]+ln[d])
m=torch.tensor(ix>=0);J=np.maximum(ix,0);mu,sd=X.mean(0),X.std(0)+1e-3;Z=torch.tensor(((X-mu)/sd).clip(-5,5))[J];V=torch.tensor(VAL)[J];T=torch.tensor(Y)[J];T=T-T[:,:1];HD=torch.tensor(np.array(HOLD))[J]&m;G=GI[st];print(gi,'matches',ND,'decisions',len(Y),'options',X.shape[1],'inputs')
class Net(nn.Module):
    def __init__(s):super().__init__();s.l=nn.Linear(X.shape[1],1);s.a=nn.Linear(X.shape[1],HID);s.b=nn.Linear(HID,1);s.d=nn.Dropout(.3);nn.init.zeros_(s.b.weight);nn.init.zeros_(s.l.weight);s.k=nn.Parameter(torch.zeros(1));s.o=nn.Parameter(torch.zeros(1))
    def forward(s,i):x=s.d(Z[i]);v=s.l(x)[...,0]*.1+s.k*V[i]+s.b(torch.relu(s.a(x)))[...,0];v=v-v[:,:1];w=torch.ones(v.shape[1]);w[0]=0;return v+s.o*w
def fit(tr):
    torch.manual_seed(1);np.random.seed(1);n=Net();o=torch.optim.AdamW(n.parameters(),1e-3,weight_decay=1.)
    for e in range(EP):
        for b in np.array_split(np.random.permutation(tr),len(tr)//128+1):
            v=n(b);mb=m[b];t=T[b];p=torch.softmax((v/.05).masked_fill(~mb,-1e9),1);L=((v-t)**2)[mb].mean()*4-(p*t.masked_fill(~mb,0)).sum(1).mean();o.zero_grad();L.backward();o.step()
    return n.eval()
TRS=np.isin(np.array(SRC),[DS.index(q) for q in os.environ['TR'].split(',')]) if os.environ.get('TR') else np.ones(ND,bool)
P=torch.zeros(ND,M)
for k in range(5):
    n=fit(np.where((G%5!=k)&TRS)[0]);te=np.where(G%5==k)[0]
    with torch.no_grad():P[te]=n(te)
P=P.masked_fill(~m,-1e9)
SEL=np.ones(ND,bool)
if os.environ.get('ON'):SEL=np.isin(np.array(SRC),[DS.index(q) for q in os.environ['ON'].split(',')])
ZK=np.array(ZK)
def pol(mar,hm,S=None):
    S=SEL if S is None else S
    Q=P-torch.where(HD,hm,mar);Q[:,0]=0;q=Q.argmax(1);g=T[torch.arange(ND),q].numpy();u,iv=np.unique(G[S],return_inverse=True);r=np.bincount(iv,g[S]-g[S].mean());h=HD[torch.arange(ND),q].numpy();N=S.sum();return '%+.4f +- %.4f (%d), switches %.0f%% (to hold %.0f%%)'%(g[S].mean(),1.96*np.sqrt((r**2).sum())/N,N,100*(q.numpy()>0)[S].mean(),100*(h&(q.numpy()>0))[S].mean())
for mar,hm in((0,0),(.01,.01),(.02,.02),(.01,.05),(0,9),(9,0),(9,.05)):print('margin play %.2f hold %.2f |'%(mar,hm),pol(torch.tensor(float(mar)),torch.tensor(float(hm))))
_z=lambda t:[print(t,'margin %.2f/%.2f'%w,'no Berserker',pol(torch.tensor(float(w[0])),torch.tensor(float(w[1])),SEL&~ZK),'| BERSERKER',pol(torch.tensor(float(w[0])),torch.tensor(float(w[1])),ZK)) for w in((0,0),(.01,.05)) if ZK.any()]
_z('NEW')
if os.environ.get('OLD'): # held-out comparison with a net already in use (it must not have seen these folders)
    W0=json.load(open(os.environ['OLD']));W0=W0.get('net',W0);z=((X-np.array(W0['mu'],'f'))/np.array(W0['sd'],'f')).clip(-5,5);a=np.maximum(z@np.array(W0['w1'],'f').reshape(W0['h'],-1).T+np.array(W0['b1'],'f'),0)@np.array(W0['w2'],'f')+z@np.array(W0['l'],'f')+W0['k']*VAL
    v=torch.tensor(a.astype('f'))[J];v=v-v[:,:1]+W0['o'];v[:,0]=0;PN=P;P=v.masked_fill(~m,-1e9)
    for mar,hm in((0,0),(.01,.05),(0,9)):print('OLD NET margin play %.2f hold %.2f |'%(mar,hm),pol(torch.tensor(float(mar)),torch.tensor(float(hm))))
    _z('OLD');P=PN
if KIND=='S': # split by what the bot itself chose
    pk=HD[:,0].numpy()
    for nm,Sx in(('own pick = cast',~pk),('own pick = no cast',pk)):
        for w in((0,0),(.005,.005),(.01,.01)):print(nm,w,pol(torch.tensor(float(w[0])),torch.tensor(float(w[1])),Sx))
n=fit(np.where(TRS)[0]);R=lambda t:[float('%.5g'%v) for v in t.detach().flatten().tolist()]
W={'nIn':X.shape[1],'h':HID,'mu':R(torch.tensor(mu)),'sd':R(torch.tensor(sd)),'l':R(n.l.weight*.1),'w1':R(n.a.weight),'b1':R(n.a.bias),'w2':R(n.b.weight),'k':n.k.item(),'o':n.o.item()}
if KIND!='A' or BRD:W['keys']=KEYS
if BRD:W['brd']=1
json.dump(W,open(out,'w'))
with torch.no_grad():json.dump({'x':X[ix[:4,:3]].tolist(),'v':VAL[ix[:4,:3]].tolist(),'p':n(np.arange(4))[:,:3].tolist()},open(out+'.check','w'))
