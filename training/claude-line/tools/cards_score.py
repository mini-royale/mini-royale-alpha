# cards_score.py <dir> [min games]: per card: score using it, score facing it, edge = mean of both minus the average (deck strength cancels; low = the bot handles this card worse than its rivals do)
import json,glob,sys,math
D='runs/teacher/'+sys.argv[1];J=json.load(open(D+'/jobs.json'));G=[];bad=0
for f in glob.glob(D+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];me=j['pair'].split('>')[0];s='P' if j['a']==me else 'E';d,e=(j['deckP'],j['deckE'])[::1 if s=='P' else -1];bad+=(r.get('inv')or{}).get('bad',0)>0;G.append((1 if r['winner']==s else 0 if r['winner'] in('P','E') else .5,d,e))
Z=[x[0] for x in G if 'berserker' in x[2]];G=[x for x in G if 'berserker' not in x[2]];M=sum(x[0] for x in G)/len(G);print(len(G),'games mean %.3f faults %d'%(M,bad),'| facing Berserker %s'%('%.3f/%d'%(sum(Z)/len(Z),len(Z)) if Z else '-'));T=[]
for k in {k for x in G for k in x[1]}:
    a=[x[0] for x in G if k in x[1] and k not in x[2]];b=[x[0] for x in G if k in x[2] and k not in x[1]]
    if min(len(a),len(b))<int((sys.argv+['']*2)[2] or 40):continue
    p,q=sum(a)/len(a),sum(b)/len(b);T.append(((p+q)/2-M,k,p,q,len(a)+len(b)))
for t in sorted(T):print('%-13s edge %+.3f +-%.3f | using %.2f facing %.2f | %d games'%(t[1],t[0],1.96*math.sqrt(M*(1-M)/t[4]),t[2],t[3],t[4]))
