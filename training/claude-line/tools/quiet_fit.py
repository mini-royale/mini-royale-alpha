# quiet_fit.py <dir>: can the phone-sized view (f, 6 runs) pick the plays that the full play-outs (v, 2 runs on the real match) like? Policy = runs in stage 1, runs in stage 2, margin, least elixir. Best policy on even matches scored on odd ones and back. Gain per quiet look, errors by match.
import json,glob,sys,math,collections as c
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
R.sort(key=lambda r:r['i']);M=[(q,d['el'],[(sum(f)/6,f,sum(v)/2) for f,v in zip(d['f'],d['v']) if v and f],[o for o,v in zip(d['o'],d['v']) if v]) for q,r in enumerate(R) for d in r['d'] if d.get('f')];a=lambda x:sum(x)/len(x)
print(len(R),'matches, faults',sum(r['bad']>0 for r in R),'moments',len(M))
def pol(m,r1,r2,mg,el):
    q,e,O,_=m
    if e<el or len(O)<2:return 0
    k=max(range(1,len(O)),key=lambda i:a(O[i][1][:r1]))
    if a(O[k][1][:r1])<=a(O[0][1][:r1])+mg:return 0
    return k if not r2 or a(O[k][1][:r1+r2])>a(O[0][1][:r1+r2])+mg else 0
def st(L):
    D=c.defaultdict(list)
    for q,x in L:D[q].append(x)
    n=len(L);m=sum(x for _,x in L)/n;return m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in D.values()))/n
def run(S,p):
    L=[];n=0
    for m in S:k=pol(m,*p);n+=k>0;L.append((m[0],m[2][k][2]-m[2][0][2]))
    return (*st(L),n/len(S))
P=[(r1,r2,mg,el) for r1,r2 in((1,0),(1,2),(2,0),(2,2),(2,4),(3,3),(6,0)) for mg in(0,.01,.02,.03,.05,.08,.12) for el in(3,4.5,6,8)];print('stage1 stage2 margin elixir | gain a look | share changed')
for p in sorted(P,key=lambda p:-run(M,p)[0])[:12]:print(p,'%+.4f +- %.4f | %.2f'%run(M,p))
print('R12 style (2,2,.01,3)','%+.4f +- %.4f | %.2f'%run(M,(2,2,.01,3)))
L=[]
for h in(0,1):
    p=max(P,key=lambda p:run([m for m in M if m[0]%2==h],p)[0]);T=[m for m in M if m[0]%2!=h];print('best on half',h,p,'-> other half %+.4f +- %.4f | %.2f'%run(T,p));L+=[(m[0],m[2][pol(m,*p)][2]-m[2][0][2]) for m in T]
print('CROSS %+.4f +- %.4f'%st(L))
