# straight.py <dir>: every pairing's plain score with error, and engine faults (one game per seed)
import json,glob,sys,collections as c
Q=c.defaultdict(list);bad=0
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/d.?'):
  for l in open(f):
    r=json.loads(l);X=r['pair'].split('>')[0];me='P' if r['a']==X else 'E';bad+=(r.get('inv') or {}).get('bad',0)>0;Q[r['pair']].append(1 if r['winner']==me else 0 if r['winner'] in('P','E') else .5)
print('faults',bad)
for k,v in sorted(Q.items()):
  n=len(v);m=sum(v)/n;print('%-14s %.3f +- %.3f (%d)'%(k,m,1.96*(max(1e-9,m*(1-m))/n)**.5,n))
