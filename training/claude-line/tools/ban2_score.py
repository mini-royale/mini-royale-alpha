# ban2_score.py <dir>: worth of every card as R11 plays it (R11 minus the same game with that card never played); error by seed
import json,glob,math,sys,collections
D='runs/teacher/'+sys.argv[1];J=json.load(open(D+'/jobs.json'));W=collections.defaultdict(dict);bad=0
for f in glob.glob(D+'/d.?'):
    for l in open(f):
        try:r=json.loads(l)
        except ValueError:continue
        j=J[r['i']];m=j['pair'].split('>')[0];s='P' if j['a']==m else 'E';bad+=(r.get('inv')or{}).get('bad',0)>0;W[m][j['seed']]=1 if r['winner']==s else 0 if r['winner'] in('P','E') else .5
b=W['R11'];T=[]
for m in W:
    if m=='R11':continue
    d=[b[s]-W[m][s] for s in W[m] if s in b]
    if len(d)>2:a=sum(d)/len(d);T.append((a,1.96*math.sqrt(sum((x-a)**2 for x in d)/(len(d)-1)/len(d)),len(d),m[2:]))
print('faults',bad,'R11 %.3f'%(sum(b.values())/len(b)),len(b),'mean worth %.3f'%(sum(t[0] for t in T)/len(T)))
for t in sorted(T):print('%-12s %+.3f +-%.3f (%d)'%(t[3],*t[:3]))
