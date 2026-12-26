# arm_score.py <dir> <base bot> — own score per bot and rival, and every bot minus the base on the same games (same seed, decks, seat). For job lists where each arm plays the same games once.
import json,glob,math,sys,collections
D=__file__.rsplit('/',2)[0]+'/runs/teacher/'+sys.argv[1];B=sys.argv[2];J=json.load(open(D+'/jobs.json'));W=collections.defaultdict(dict);bad=n=0
for f in glob.glob(D+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];m,o=j['pair'].split('>');n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0;s='P' if j['a']==m else 'E';W[m][o,j['seed'],s]=(1 if r['winner']==s else 0 if r['winner'] in('P','E') else .5,r['ticks'],r['hpP'],r['hpE'])
print('games',n,'faults',bad)
for m in W:
    o=' '.join('%s %.3f'%(q,sum(x)/len(x)) for q in sorted({k[0] for k in W[m]}) for x in [[v[0] for k,v in W[m].items() if k[0]==q]]);t=[v[0] for v in W[m].values()];s='%-6s %.3f/%d | %s'%(m,sum(t)/len(t),len(t),o)
    if m!=B:
        k=[x for x in W[m] if x in W[B]];d=[W[m][x][0]-W[B][x][0] for x in k];a=sum(d)/len(d);e=1.96*math.sqrt(sum((x-a)**2 for x in d)/(len(d)-1)/len(d));s+=' | minus %s %+.3f +-%.3f, games changed %d%%'%(B,a,e,100*sum(W[m][x]!=W[B][x] for x in k)/len(k))
    print(s)
