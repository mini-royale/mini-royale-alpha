# save_room.py <dir>: saving-up branches (kind H): every hold minus playing now, by elixir and rival elixir; room = best by one noise run scored on the other. Errors by match.
import json,glob,sys,math,collections
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
print(len(R),'matches, faults',sum(r['bad']>0 for r in R));G=collections.defaultdict(lambda:[[] for _ in R]);N=['now','hold1','hold3','hold6','to9']
for q,r in enumerate(R):
    for d in r['d']:
        if d['kind']!='H':continue
        v=d['v'];P=[sum(x)/len(x) for x in v]
        G['0 room'][q].append(sum(v[max(range(5),key=lambda i:v[i][z])][1-z]-v[0][1-z] for z in(0,1))/2)
        e='own %s'%('0-4' if d['el']<4.5 else '4-6' if d['el']<6.5 else '6-8' if d['el']<8 else '8-10');o='rival %s'%('0-3' if d['est']<3 else '3-6' if d['est']<6 else '6-10');b=sum(d['b']['tm'])-sum(d['b']['tf']);h='ahead' if b>400 else 'behind' if b<-400 else 'level'
        for i in range(1,5):
            g=P[i]-P[0]
            for k in('1 all',e,o,h,'kind '+d['k'][0].split(':')[1]):G[k+' '+N[i]][q].append(g)
for k in sorted(G):
    L=G[k];n=sum(map(len,L))
    if n<60:continue
    m=sum(map(sum,L))/n;print('%-28s %+.4f +- %.4f (%d)'%(k,m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in L))/n,n))
