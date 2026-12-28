# wait_room.py <dir>: waiting branches (kind W): waiting 1 / 2 / 4 s minus playing now, by situation; room = best by one noise run scored on the other. Errors by match.
import json,glob,sys,math,collections
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
print(len(R),'matches, faults',sum(r['bad']>0 for r in R));G=collections.defaultdict(lambda:[[] for _ in R]);SP={'lightning','fireball','rocket','poison','arrows','zap','log','rage','gobbarrel','freeze'}
for q,r in enumerate(R):
    for d in r['d']:
        if d['kind']!='W':continue
        v=d['v'];P=[sum(x)/len(x) for x in v];G['0 room'][q].append(sum(v[max(range(4),key=lambda i:v[i][z])][1-z]-v[0][1-z] for z in(0,1))/2)
        u=d['b']['u'];foe=[a for a in u if not a[1]];near=min([a[3] for a in foe],default=999) # own frame: own King at small y
        own=sum(a[4] for a in u if a[1] and a[3]<430);th=sum(a[4] for a in foe if a[3]<470)
        s='2 threat '+('none (all foes past the river)' if near>470 else 'near river' if near>330 else 'deep');K=['1 all',s,'3 own elixir '+('<3.5' if d['el']<3.5 else '3.5-6' if d['el']<6 else '6+'),'5 '+('spell' if d['k'][0] in SP else 'troop/building')]
        if near<=470:K.append('4 defenders there '+('none' if own==0 else 'fewer hp than threat' if own<th else 'more hp than threat'))
        K.append('6 card '+d['k'][0])
        for i in(1,2,3):
            for k in K:G[k+' '+d['k'][i]][q].append(P[i]-P[0])
for k in sorted(G):
    L=G[k];n=sum(map(len,L))
    if n<(150 if k[0]=='6' else 40):continue
    m=sum(map(sum,L))/n;print('%-50s %+.4f +- %.4f (%d)'%(k,m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in L))/n,n))
