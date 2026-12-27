# ban_score.py <dir>: worth of each spell as the bot casts it (own score minus the same bot never casting it, same games)
import json,glob,math,sys,collections
D='runs/teacher/'+sys.argv[1];J=json.load(open(D+'/jobs.json'));W=collections.defaultdict(dict);bad=0
for f in glob.glob(D+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];m,o=j['pair'].split('>');s='P' if j['a']==m else 'E';bad+=(r.get('inv')or{}).get('bad',0)>0;W[m][o,j['seed']]=1 if r['winner']==s else 0 if r['winner'] in('P','E') else .5
print('faults',bad)
for c in sorted({m[2:] for m in W}):
    b,n=W['B_'+c],W['N_'+c];k=[x for x in b if x in n];d=[b[x]-n[x] for x in k]
    if len(d)<3:continue
    a=sum(d)/len(d);print('%-10s casting it %.3f, never %.3f: worth %+.3f +-%.3f (%d games)'%(c,sum(b[x] for x in k)/len(k),sum(n[x] for x in k)/len(k),a,1.96*math.sqrt(sum((x-a)**2 for x in d)/(len(d)-1)/len(d)),len(d)))
