# arm_diff.py <dir> <base>: every arm minus the base on the same seeds (both seats), with error
import json,glob,sys,collections as c
Q=c.defaultdict(lambda:c.defaultdict(list));B=sys.argv[2]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/d.?'):
  for l in open(f):
    r=json.loads(l);X,o=r['pair'].split('>');me='P' if r['a']==X else 'E';Q[X][o,r['seed']].append(1 if r['winner']==me else 0 if r['winner'] in('P','E') else .5)
for k in Q:
  d=[sum(Q[k][s])/len(Q[k][s])-sum(Q[B][s])/len(Q[B][s]) for s in Q[B] if s in Q[k]]
  if len(d)<3:continue
  n=len(d);m=sum(d)/n;e=1.96*(sum((x-m)**2 for x in d)/(n-1)/n)**.5;v=[x for a in Q[k].values() for x in a];print(k,'%.3f/%d'%(sum(v)/len(v),len(v)),'minus %s %+.3f +- %.3f'%(B,m,e))
