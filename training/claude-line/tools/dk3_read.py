# dk3_read.py <dir>: new decks minus live decks per pilot, field third and rival style; paired by seed
import json,glob,sys,collections,numpy as np
d='runs/teacher/'+sys.argv[1];J=json.load(open(d+'/jobs.json'));I=json.load(open(d+'/decks.json'));W=collections.defaultdict(dict);S={};bad=n=0
for f in glob.glob(d+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));W[j['q'],j['k']][j['seed']]=1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5;S[j['seed']]=(j['f'],j['b'] if j['seat']=='P' else j['a'])
print(n,'of',len(J),'faults',bad);L=[k for k,x in enumerate(I['nm']) if x.startswith('live')];N=[k for k in range(len(I['D'])) if k not in L]
def line(t,ok,q):
    s=[x for x in S if ok(x) and all(x in W[q,k] for k in L+N)]
    if not s:return
    a=np.array([[W[q,k][x] for k in range(len(I['D']))] for x in s]);g=a[:,N].mean(1)-a[:,L].mean(1);print('%-4s %-9s %4d boards live %.3f new %.3f gain %+.3f+-%.3f | new minus best live, worst new deck %+.2f'%(q,t,len(s),a[:,L].mean(),a[:,N].mean(),g.mean(),1.96*g.std()/len(s)**.5,a[:,N].mean(0).min()-a[:,L].mean(0).max()))
for q in sorted({j['q'] for j in J}):
    line('all',lambda x:1,q)
    for t in('own','bal','strong'):line(t,lambda x:S[x][0]==t,q)
    line('owner-style',lambda x:S[x][1].startswith('OW'),q)
    for t in sorted({v[1] for v in S.values()}):line(t,lambda x:S[x][1]==t,q)
    for k in L+N:v=W[q,k];print('   %s %.3f %s %s'%(q,np.mean(list(v.values())),I['nm'][k],' '.join(I['D'][k])))
