# split_score.py <dir> <base> <seed>: arms against the base on the same games, seeds below <seed> (normal decks) and from it on (Berserker decks) apart
import json,glob,math,collections,sys
D='runs/teacher/'+sys.argv[1];B=sys.argv[2];C=int(sys.argv[3]);J=json.load(open(D+'/jobs.json'));W=collections.defaultdict(dict);bad=0
for f in glob.glob(D+'/d.?'):
    for l in open(f):
        r=json.loads(l);bad+=(r.get('inv') or {}).get('bad',0);j=J[r['i']];m,o=j['pair'].split('>');s='P' if j['a']==m else 'E';W[m][o,j['seed'],s]=1 if r['winner']==s else 0 if r['winner'] in('P','E') else .5
print('faults',bad)
for t,f in(('all',lambda s:True),('normal',lambda s:s<C),('Berserker',lambda s:s>=C)):
    for m in W:
        K=[k for k in W[m] if k in W[B] and f(k[1])]
        if not K:continue
        g=collections.defaultdict(list)
        for k in K:g[k[1]].append(W[m][k]-W[B][k])
        d=[sum(v)/len(v) for v in g.values()];a=sum(d)/len(d);e=1.96*math.sqrt(sum((x-a)**2 for x in d)/max(1,len(d)-1)/len(d));print('%-9s %-4s %.3f/%d'%(t,m,sum(W[m][k] for k in K)/len(K),len(K)),'' if m==B else '| minus %s %+.3f +-%.3f'%(B,a,e))
