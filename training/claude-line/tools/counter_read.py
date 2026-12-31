# counter_read.py <dir> [z]: counters against pool (deck_counter.js): score per pool deck, per counter, forecast against result, errors by seed.
import json,glob,sys,collections,numpy as np
d='runs/teacher/'+sys.argv[1];z=float(sys.argv[2]) if len(sys.argv)>2 else 3
J=json.load(open(d+'/jobs.json'));I=json.load(open(d+'/decks.json'));n=bad=0;PP=[];BB=[];R=[];seen=set()
for f in glob.glob(d+'/d.?'):
    for l in open(f):
        try:r=json.loads(l)
        except ValueError:continue
        if r['i'] in seen:continue
        seen.add(r['i']);j=J[r['i']];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'))
        w=1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5
        if 'k1' in j:PP+=[(j['k1'],j['k2'],j['seed'],w),(j['k2'],j['k1'],j['seed'],1-w)];continue
        if 'b1' in j:BB.append((j['b1'],0,j['seed'],w));continue
        R.append((j['c'],j['k'],j['seed'],1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5))
print(n,'of',len(J),'faults',bad)
def ms(x):
    m=np.mean([a[3] for a in x]);g=collections.defaultdict(float)
    for a in x:g[a[2]]+=a[3]-m
    return m,sum(v*v for v in g.values())**.5/len(x)
print('POOL decks (their own score against all counters)')
for k,D in enumerate(I['POOL']):
    m,e=ms([a for a in R if a[1]==k]);print('%d %.3f +-%.3f (z=%.1f: %.3f..%.3f) %s'%(k,1-m,1.96*e,z,1-m-z*e,1-m+z*e,' '.join(sorted(D))))
print('COUNTERS (score against the whole pool | each)');M=[]
for c,D in enumerate(I['C']):
    m,e=ms([a for a in R if a[0]==c]);M.append(m);print('%2d %.3f (z=%.1f: %.3f..%.3f) model %.2f | %s | %s'%(c,m,z,m-z*e,m+z*e,I['model'][c],' '.join('%.2f'%np.mean([a[3] for a in R if a[0]==c and a[1]==k]) for k in range(len(I['POOL']))),' '.join(sorted(D))))
m,e=ms(R);print('all counters %.3f +-%.3f, forecast mean %.3f, corr %.2f'%(m,1.96*e,np.mean(I['model']),np.corrcoef(M,I['model'])[0,1]))
if PP:
    print('POOL against itself (row beats column)')
    for k in range(len(I['POOL'])):print(k,' '.join('  - ' if k==q else '%.2f'%np.mean([a[3] for a in PP if a[:2]==(k,q)]) for q in range(len(I['POOL']))),'| mean %.3f'%np.mean([a[3] for a in PP if a[0]==k]))
if BB:
    print('against balanced test decks');q=len(I['POOL'])
    for k in sorted({a[0] for a in BB}):m,e=ms([a for a in BB if a[0]==k]);print('pool' if k<q else 'counter',k if k<q else k-q,'%.3f (z=%.1f: %.3f..%.3f)'%(m,z,m-z*e,m+z*e))
