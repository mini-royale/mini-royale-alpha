# cup47_diff.py <dir> — every deck vs every live deck on the same games (paired by seed), 97.5% bounds; per-field-deck scores for the live and best decks.
import json,glob,math,sys,collections
C=__file__.rsplit('/',2)[0]+'/';d=C+'runs/teacher/'+sys.argv[1]
J=json.load(open(d+'/jobs.json'));D=json.load(open(d+'/decks.json'));L=json.load(open(C+'runs/live-bot-decks47.json'))
W=collections.defaultdict(dict);bad=n=0
for f in glob.glob(d+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'))
        W[j['k']][j['seed']]=1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5
print('games',n,'faults',bad)
nm=lambda x:' '.join(x);key=lambda x:tuple(sorted(x))
lv={key(x):('champ',i+1) for i,x in enumerate(L['champ'])};lv.update({key(x):('chlg',i+1) for i,x in enumerate(L['chlg'])})
m={k:sum(v.values())/len(v) for k,v in W.items()}
lk=[k for k in m if key(D[k]) in lv]
for k in sorted(m,key=m.get,reverse=True):
    b='berserker' in D[k];o='%.3f %-11s %s'%(m[k],' '.join(map(str,lv.get(key(D[k]),''))) or ('new B' if b else 'new'),nm(sorted(D[k])))
    if k not in lk:
        for q in sorted(lk,key=lambda q:lv[key(D[q])]):
            if ('berserker' in D[q])!=b: continue
            s=[W[k][x]-W[q][x] for x in W[k] if x in W[q]];a=sum(s)/len(s);e=2.24*math.sqrt(sum((x-a)**2 for x in s)/(len(s)-1)/len(s))
            o+='\n        vs %s %d: %+.3f +-%.3f%s'%(*lv[key(D[q])],a,e,' PASS' if a>e else '')
    print(o)
