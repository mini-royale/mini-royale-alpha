# hchk14_read.py [dir]: arms straight against R13 and own-strong against R12 with balanced decks, minus R13 on the same seeds; errors by seed, 98.3% = 1.22 x.
import json,glob,sys,collections as c,numpy as np
D=sys.argv[1] if len(sys.argv)>1 else 'hchk14';Q=c.defaultdict(lambda:c.defaultdict(list));n=bad=0
for f in glob.glob('runs/teacher/'+D+'/d.?'):
    for l in open(f):
        r=json.loads(l);X,o=r['pair'].split('>');n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[X,o][r['seed']].append(1 if r['winner']==('P' if r['a']==X else 'E') else 0 if r['winner'] in('P','E') else .5)
print('games',n,'faults',bad)
def s(v):v=np.array(v);e=1.96*v.std(ddof=1)/len(v)**.5;return '%+.4f +-%.4f (98.3%%: %+.4f to %+.4f, %d seeds)'%(v.mean(),e,v.mean()-1.22*e,v.mean()+1.22*e,len(v))
b=Q['R13','R12B@mix'];print('R13 mix %.3f'%np.mean([v[0] for v in b.values()]))
for A in sorted({k[0] for k in Q}-{'R13'}):
    print(A,'straight, over even',s([np.mean(v)-.5 for v in Q[A,'R13'].values() if len(v)==2]))
    a=Q[A,'R12B@mix'];print(A,'mix minus R13',s([a[k][0]-b[k][0] for k in a if k in b]))
