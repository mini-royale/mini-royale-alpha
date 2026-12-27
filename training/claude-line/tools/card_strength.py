# card_strength.py <dirs..>: strength of every card from all games together: win ~ bot pair + sum(own cards) - sum(rival cards), logistic with a light ridge; error from the Fisher matrix. Points = change of a 50% match when the card replaces an average one. Berserker decks are left out unless ZK=1
import json,glob,sys,os,numpy as np
G=[]
for d in sys.argv[1:]:
    for f in glob.glob('runs/teacher/'+d+'/d.?'):
        for l in open(f):
            r=json.loads(l);me=r['pair'].split('>')[0];s='P' if r['a']==me else 'E';o='E' if s=='P' else 'P'
            if r['winner'] in('P','E') and (os.environ.get('ZK') or 'berserker' not in r['deckP']+r['deckE']):G.append((d+r['pair'],r['deck'+s],r['deck'+o],r['winner']==s))
C=sorted({c for g in G for c in g[1]+g[2]});P=sorted({g[0] for g in G});I={c:i for i,c in enumerate(C)};J={p:len(C)+i for i,p in enumerate(P)};X=np.zeros((len(G),len(C)+len(P)));y=np.array([float(g[3]) for g in G])
for n,(p,a,b,_) in enumerate(G):
    X[n,J[p]]=1
    for c in a:X[n,I[c]]+=1
    for c in b:X[n,I[c]]-=1
R=np.diag([.5]*len(C)+[.01]*len(P));w=np.zeros(X.shape[1])
for _ in range(30):
    q=1/(1+np.exp(-X@w));H=X.T@(X*(q*(1-q))[:,None])+R;w+=np.linalg.solve(H,X.T@(y-q)-R@w)
V=np.linalg.inv(H);n=len(C);K=np.eye(n)-1/n;z=K@w[:n];E=np.diag(K@V[:n,:n]@K)**.5*1.96;T=sorted((100/(1+np.exp(-z[i]))-50,E[i]*25,C[i]) for i in range(n))[::-1]
print(len(G),'games');[print('%-13s %+5.1f +-%.1f'%(c,a,e)) for a,e,c in T]
