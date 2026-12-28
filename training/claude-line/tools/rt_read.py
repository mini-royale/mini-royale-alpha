# rt_read.py <dir>: teacher games: score against the untaught bot (error by deck pair), how often the teacher changed the pick, to what, and what the changes were worth
import json,glob,sys,math,collections
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
G=collections.defaultdict(list)
for r in R:G[r['i']//2].append(r['w']-.5)
n=len(R);m=sum(r['w'] for r in R)/max(n,1);e=1.96*math.sqrt(sum((sum(x)-(m-.5)*len(x))**2 for x in G.values()))/max(n,1)
print(n,'matches, faults',sum(r['bad']>0 for r in R),'| taught bot scores %.3f +- %.3f'%(m,e))
d=[x for r in R for x in r['d']];c=[x for x in d if x['ch']];M=lambda v:sum(v)/len(v);kd=lambda k:'hold' if k.startswith(('hold','none','wait')) or ':hold' in k else k.split(':')[0]
print('%.1f defense picks a match, changed %.0f%%'%(len(d)/n,100*len(c)/len(d)))
H=lambda x:len(x['v'][0])//2
print('worth of a change on its fresh runs: %+.4f'%M([M(x['v'][x['ch']][H(x):])-M(x['v'][0][H(x):]) for x in c]))
T=collections.Counter()
for x in c:
    a,b=x['o'][0],x['o'][x['ch']];ka,kb=x['k'][0],x['k'][x['ch']];ca,cb=ka.split(':')[0],kb.split(':')[0]
    T['same card, other spot' if ca==cb else 'other: '+('own hold' if a[0]=='hold' or 'hold' in ka else 'card')+' -> '+('hold' if 'hold' in kb else 'card')]+=1
print(T.most_common());print(collections.Counter(x['k'][0]+' -> '+x['k'][x['ch']] for x in c).most_common(12))
