# dchk_read.py <dir>: arms of a dials test straight against the champion, all / mirror / two different decks; error by seed.
import json,glob,sys,collections as c,numpy as np
Q=c.defaultdict(lambda:c.defaultdict(list));X={};n=b=0
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/d.?'):
  for l in open(f):
    r=json.loads(l);a=r['pair'].split('>')[0];n+=1;b+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));Q[a][r['seed']].append(1 if r['winner']==('P' if r['a']==a else 'E') else 0 if r['winner'] in('P','E') else .5);X[r['seed']]=r['deckP']!=r['deckE']
print('games',n,'faults',b)
for a in Q:
  for nm,f in(('all',lambda s:1),('mirror',lambda s:not X[s]),('two decks',lambda s:X[s])):
    v=np.array([np.mean(w) for s,w in Q[a].items() if len(w)==2 and f(s)])
    if len(v)>2:e=1.96*v.std(ddof=1)/len(v)**.5;print(a,'%-9s %.4f +-%.4f  97.5%%: %.4f to %.4f  (%d)'%(nm,v.mean(),e,v.mean()-1.143*e,v.mean()+1.143*e,len(v)))
