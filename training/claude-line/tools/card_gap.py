# card_gap.py <arms, comma> <dirs...>: from all matches of R12-like arms against OTHER bots: logistic-free linear fit result ~ own cards + rival cards + rival bot. use = what the card adds in our hands, face = what it adds in the rival's hands (against us), gap = use - face: low = we play it worse / answer it worse than the rivals do. Errors by seed.
import json,glob,sys,numpy as np
A=set(sys.argv[1].split(','));R=[];Y=[];Z=[];O=[]
for d in sys.argv[2:]:
  for f in glob.glob('runs/teacher/%s/d.?'%d):
    for l in open(f):
      g=json.loads(l)
      p=g['a'] in A;q=g['b'] in A
      if p==q:continue
      w=.5 if g['winner'] not in('P','E') else float((g['winner']=='P')==p)
      R.append((g['deckP'],g['deckE']) if p else (g['deckE'],g['deckP']));Y.append(w);Z.append(d+str(g['seed']));O.append(g['b'] if p else g['a'])
K=sorted({k for a,b in R for k in a+b});ix={k:i for i,k in enumerate(K)};B=sorted(set(O));n=len(K);X=np.zeros((len(Y),2*n+len(B)))
for i,(a,b) in enumerate(R):
  for k in a:X[i,ix[k]]=1
  for k in b:X[i,n+ix[k]]=1
  X[i,2*n+B.index(O[i])]=1
Y=np.array(Y);P=np.linalg.pinv(X.T@X);c=P@X.T@Y;e=(Y-X@c)[:,None]*X;u,inv=np.unique(Z,return_inverse=True);S=np.zeros((len(u),X.shape[1]));np.add.at(S,inv,e);V=P@S.T@S@P
C=np.eye(n)-1/n;a=np.hstack([C,np.zeros((n,n+len(B)))]);b=np.hstack([np.zeros((n,n)),-C,np.zeros((n,len(B)))]);out=lambda M:(M@c,1.96*np.sqrt(np.diag(M@V@M.T)))
(U,Ue),(F,Fe),(G,Ge)=out(a),out(b),out(a-b)
print(len(Y),'matches, mean %.3f'%Y.mean(),n,'cards; use / face are against the average card')
for i in np.argsort(G):print('%-14s use %+.3f+-%.3f face %+.3f+-%.3f gap %+.3f+-%.3f %s'%(K[i],U[i],Ue[i],F[i],Fe[i],G[i],Ge[i],'*' if abs(G[i])>1.6*Ge[i] else ''))
