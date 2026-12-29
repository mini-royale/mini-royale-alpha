# end_read.py <dir>: is the 20 s judge right? Change minus own pick: imagined gain, judge after 20 s on the real match, FINAL RESULT; by kind of change and time. Then calibration of the judge on all 20 s states. Errors by match.
import json,glob,sys,math,collections
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
M=lambda v:sum(v)/len(v);G=collections.defaultdict(lambda:[[] for _ in R]);cal=[]
for q,r in enumerate(R):
    for d in r['d']:
        if d['kind']!='E' or None in d['ends'][0]+d['ends'][1]:continue
        A,B=d['ends'];j=M([e['v'] for e in B])-M([e['v'] for e in A]);w=M([e['w'] for e in B])-M([e['w'] for e in A]);el=M([e['el'] for e in B])-M([e['el'] for e in A])
        a,b=d['o'][1],d['o'][3];k='hold' if b[0] is None else 'race' if b[3]=='race' else 'same card, other spot' if a[0]==b[0] else 'other card'
        for g in('all','change to: '+k,'time '+('early' if d['t']<3600 else 'mid' if d['t']<7200 else 'late')):
            for n,x in(('imagined',d['g']),('judge 20 s',j),('RESULT',w),('RESULT minus judge',w-j),('own elixir at 20 s',el)):G[g,n][q].append(x)
        cal+=[(e['v'],e['w'],e['el']-e['ef'],q) for e in A+B if not e['o']]
print(len(R),'matches, faults',sum(r['bad']>0 for r in R))
for k,L in sorted(G.items()):
    n=sum(map(len,L));m=sum(map(sum,L))/n;print('%-34s %-20s %+.4f +- %.4f (%d)'%(k+(m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in L))/n,n)))
print('judge says -> really won');cal.sort()
for i in range(10):
    c=cal[i*len(cal)//10:(i+1)*len(cal)//10]
    if c:print('  %.3f -> %.3f (%d)'%(M([x[0] for x in c]),M([x[1] for x in c]),len(c)))
for lo,hi in((-10,-3),(-3,-1),(-1,1),(1,3),(3,10)):
    c=[x for x in cal if lo<=x[2]<hi]
    if c:print('  own minus rival elixir %d..%d: judge %.3f, won %.3f (%d)'%(lo,hi,M([x[0] for x in c]),M([x[1] for x in c]),len(c)))
