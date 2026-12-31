# deck_read.py <dir>: deck cup table: all, against the strong half, against the balanced half, model's forecast; every deck minus each live deck on the same games.
import json,glob,sys,collections,numpy as np
d='runs/teacher/'+sys.argv[1];J=json.load(open(d+'/jobs.json'));I=json.load(open(d+'/decks.json'));D,nm,mo=I['D'],I['nm'],I['model'];W=collections.defaultdict(dict);F={};n=bad=0
for f in glob.glob(d+'/d.?'):
    for l in open(f):
        try:r=json.loads(l)
        except ValueError:continue
        j=J[r['i']];n+=1;bad+=(r.get('inv')or{}).get('bad',0)>0 or bool(r.get('audit'));F[j['seed']]=j['f'];W[j['k']][j['seed']]=1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5
print(n,'of',len(J),'faults',bad);lv=[k for k in W if nm[k].startswith('live')];z=float(sys.argv[2]) if len(sys.argv)>2 else 1.96
M={k:np.mean(list(v.values())) for k,v in W.items()}
for k in sorted(M,key=M.get,reverse=True):
    v=W[k];h=lambda t:np.mean([x for s,x in v.items() if F[s]==t]);o='%2d %.3f +-%.3f strong %.3f bal %.3f model %.2f %-7s %s |'%(k,M[k],1.96*np.std(list(v.values()))/len(v)**.5,h('strong'),h('bal'),mo[k],nm[k],' '.join(D[k]))
    if k not in lv:
        for q in sorted(lv,key=lambda q:nm[q]):
            s=np.array([v[x]-W[q][x] for x in v if x in W[q]]);a,e=s.mean(),z*s.std()/len(s)**.5;o+=' %+.2f%s'%(a,'*' if a>e else '')
    print(o)
k=sorted(M);print('forecast against result: corr %.2f'%np.corrcoef([mo[i] for i in k],[M[i] for i in k])[0,1])
