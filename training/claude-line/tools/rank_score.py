# rank_score.py <dir>: Elo of every bot (Bradley-Terry over all pairings), +- from resampling seed pairs
import json,glob,math,sys,random,collections as c
G=c.defaultdict(list)
for f in glob.glob(sys.argv[1]+'/d.?'):
    for l in open(f): r=json.loads(l);G[r['seed']].append((r['a'],r['b'],1 if r['winner']=='P' else 0 if r['winner']=='E' else .5))
N=sorted({x for g in G.values() for a,b,_ in g for x in(a,b)});I={n:i for i,n in enumerate(N)}
def fit(S):
    w=[.5]*len(N);m=c.Counter()
    for g in S:
        for a,b,s in g:w[I[a]]+=s;w[I[b]]+=1-s;m[(I[a],I[b])]+=1
    p=[1.]*len(N)
    for _ in range(200):
        d=[1/(x+1) for x in p]
        for(a,b),n in m.items():z=n/(p[a]+p[b]);d[a]+=z;d[b]+=z
        p=[w[i]/d[i] for i in range(len(N))];q=math.exp(sum(map(math.log,p))/len(N));p=[x/q for x in p]
    return [400*math.log10(x) for x in p]
S=list(G.values());E=fit(S);random.seed(1);B=[fit(random.choices(S,k=len(S))) for _ in range(40)]
for i in sorted(range(len(N)),key=lambda i:-E[i]):
    v=[b[i] for b in B];m=sum(v)/len(v);print('%-9s %+5.0f +- %.0f'%(N[i],E[i],1.96*math.sqrt(sum((x-m)**2 for x in v)/len(v))))
print(sum(map(len,S)),'games')
