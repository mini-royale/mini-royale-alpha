# fork_room.py <dir>: how much better than the bot's own pick is another option, judged fairly: choose on noise run 1, score on run 2 (and the other way round). Error by match.
import json,glob,sys,math,collections
R=[json.loads(l) for f in glob.glob(sys.argv[1]+'/f.*') for l in open(f)];print(len(R),'matches, faults',sum(r['bad']>0 for r in R))
def st(L):
    n=sum(len(x) for x in L)
    if n<2: return 'none'
    m=sum(map(sum,L))/n;e=1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in L))/n;return '%+.4f +- %.4f (%d)'%(m,e,n)
for K in 'ADS':
    G=collections.defaultdict(lambda:[[] for _ in R])
    for q,r in enumerate(R):
        for d in r['d']:
            if d['kind']!=K: continue
            v=d['v'];P=[sum(x)/len(x) for x in v]
            g=sum(v[max(range(len(v)),key=lambda i:v[i][z])][1-z]-v[0][1-z] for z in(0,1))/2;G['best by the branch minus own pick'][q].append(g)
            rk=[i for i in range(1,len(v))];hold=[i for i in rk if d['k'][i].startswith('hold')]
            if hold: G['hold minus own pick'][q].append(P[hold[0]]-P[0])
            if len(v)>2: G['next best by own score minus own pick'][q].append(P[2 if hold==[1] else 1]-P[0]);G['random option minus own pick'][q].append(P[-1]-P[0])
            b='el %s'%('0-4' if d['el']<4.5 else '4-7' if d['el']<7 else '7-10');
            if hold: G['hold minus own pick, '+b][q].append(P[hold[0]]-P[0])
            if K=='S': c=d['k'][0];G['its cast %s minus not casting'%c if c!='hold' else 'holds: best cast minus hold'][q].append(P[0]-P[hold[0]] if hold else P[1]-P[0])
            G['noise |run1-run2|'][q].append(abs(v[0][0]-v[0][1]))
    print({'A':'ATTACK','D':'DEFENSE','S':'SPELLS'}[K])
    for k in sorted(G): print('  %-42s %s'%(k,st(G[k])))
