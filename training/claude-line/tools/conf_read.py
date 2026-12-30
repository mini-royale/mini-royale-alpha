# conf_read.py <dir> <bot> <base>: full-check read, every error counted by seed (both seats together); 97.5% bounds = 1.15 x printed
import json,glob,sys,collections as c
D,A,B=sys.argv[1:4];Q=c.defaultdict(lambda:c.defaultdict(list));bad=n=0
for f in glob.glob('runs/teacher/'+D+'/d.?'):
  for l in open(f):
    r=json.loads(l);X,o=r['pair'].split('>');me='P' if r['a']==X else 'E';n+=1;bad+=(r.get('inv') or {}).get('bad',0)>0;Q[X][o,r['seed']].append(1 if r['winner']==me else 0 if r['winner'] in('P','E') else .5)
a=lambda v:sum(v)/len(v)
def s(d):
  k=len(d);m=a(d);return '%+.4f +- %.4f (%d seeds)'%(m,1.96*(sum((x-m)**2 for x in d)/(k-1)/k)**.5,k)
print('games',n,'faults',bad)
for nm,S in(('all 8',None),('usual',{'CHLb','ga9hx','R1h','MUSEqx'}),('unseen',{'P2','F6h','CHLp','MUSE7t'})):
  K=[k for k in Q[B] if k in Q[A] and(S is None or k[0] in S)];print(nm,'%.3f vs %.3f'%(a([a(Q[A][k]) for k in K]),a([a(Q[B][k]) for k in K])),s([a(Q[A][k])-a(Q[B][k]) for k in K]))
for o in(B,'G2x18','G1x18','G2x7','G2x8','G1x15'):
 if any(k[0]==o for k in Q[A]):print(A,'vs',o,'over even',s([a(v)-.5 for k,v in Q[A].items() if k[0]==o]))
