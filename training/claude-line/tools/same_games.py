# same_games.py <dirA> <botA> <dirB> <botB>: two bots on the same seeds, decks and foes; share of A minus share of B per foe (paired)
import json,glob,math,sys,collections as c
def L(d,b):
    o={}
    for f in glob.glob(d+'/d.?'):
        for l in open(f):
            r=json.loads(l)
            if b not in(r['a'],r['b']): continue
            me='P' if r['a']==b else 'E';o[(r['b'] if me=='P' else r['a'],r['seed'],me)]=1 if r['winner']==me else 0 if r['winner'] in('P','E') else .5
    return o
A,B=L(*sys.argv[1:3]),L(*sys.argv[3:5]);K=set(A)&set(B)
def show(n,ks):
    p=c.defaultdict(list)
    for k in ks:p[k[:2]].append(A[k]-B[k])
    v=[sum(x)/len(x) for x in p.values()];m=sum(v)/len(v);print('%-8s %.3f vs %.3f  diff %+.3f +- %.3f  %d games'%(n,sum(A[k] for k in ks)/len(ks),sum(B[k] for k in ks)/len(ks),m,1.96*math.sqrt(sum((x-m)**2 for x in v))/len(v),len(ks)))
for f in sorted({k[0] for k in K}): show(f,[k for k in K if k[0]==f])
show('all',list(K))
