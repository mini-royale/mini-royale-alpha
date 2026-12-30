# ply_read.py <dir> <base> <factor>: every arm of a play-out test against <base>: pool difference on the same games, straight games; low bound = factor x printed error
import json,glob,sys,math,collections as c
D,B,F=sys.argv[1],sys.argv[2],float(sys.argv[3]);G=[json.loads(l) for f in glob.glob('runs/teacher/%s/d.?'%D) for l in open(f)];P=c.defaultdict(dict);H=c.defaultdict(list)
def ms(x):
  m=sum(x)/len(x);return m,1.96*math.sqrt(sum((a-m)**2 for a in x)/(len(x)-1)/len(x))
for g in G:
  k,o=g['pair'].split('>');s=1 if g['winner']==('P' if g['a']==k else 'E') else 0 if g['winner'] in('P','E') else .5
  if o==B:H[k].append(s)
  else:P[k][g['seed']]=s
print(len(G),'games, faults',sum(g['inv']['bad']>0 for g in G),B,'%.3f+-%.3f'%ms(list(P[B].values())))
for k in sorted(P):
  if k!=B:
    K=[s for s in P[k] if s in P[B]];d=ms([P[k][s]-P[B][s] for s in K]);x=ms(H[k]);print(k,len(K),'%.3f'%(sum(P[k].values())/len(P[k])),'diff %+.3f+-%.3f low %+.3f'%(*d,d[0]-F*d[1]),'| straight',len(H[k]),'%.3f+-%.3f low %.3f'%(*x,x[0]-F*x[1]))
