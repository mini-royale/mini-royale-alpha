# rt5_read.py: teacher that imagines R11 (x) or the true rival (t), and plain R11 (p, pool.js) on the same jobs: score by rival and paired differences (error by deck pair)
import json,glob,math,collections,sys
J=json.load(open('runs/teacher/rt5x/jobs.json'));W=collections.defaultdict(dict)
DIR={'x':'rt5x','t':'rt5t'};DIR.update((d,d) for d in sys.argv[1:])
for a in DIR:
    for f in glob.glob('runs/teacher/%s/f.*'%DIR[a]):
        for l in open(f):
            try:r=json.loads(l)
            except ValueError:continue
            W[a][r['i']]=r['w']
            if r['bad']:print('FAULT',a,r['i'])
for f in glob.glob('runs/teacher/rt5p/f.*'):
    for l in open(f):
        r=json.loads(l);i=r['i'];W['p'][i]=r['w']
foe=lambda i:J[i]['b'] if J[i]['a']=='R11' else J[i]['a']
def st(D):
    n=len(D);m=sum(D.values())/n;G=collections.defaultdict(list)
    for i,v in D.items():G[i//2].append(v)
    return m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in G.values()))/n,n
for a in W:
    print(a,'%.3f +- %.3f (%d)'%st(W[a]),{v:'%.2f (%d)'%(st({i:w for i,w in W[a].items() if foe(i)==v})[0],sum(foe(i)==v for i in W[a])) for v in sorted({foe(i) for i in W[a]})})
for a,b in[('x','p'),('t','p'),('t','x')]+[(d,'p') for d in sys.argv[1:]]:
    D={i:W[a][i]-W[b][i] for i in W[a] if i in W[b]}
    if len(D)>3:print(a,'minus',b,'%+.3f +- %.3f (%d)'%st(D))
