# quiet_room.py <dir>: quiet moments (kind Q). Room = best option on one noise run scored on the other, minus waiting. Plays by spot, elixir, card; fixed choices found on even matches are scored on odd ones and the other way round. Errors by match.
import json,glob,sys,math,collections as c
R=[]
for f in glob.glob('runs/teacher/'+sys.argv[1]+'/f.*'):
    for l in open(f):
        try:R.append(json.loads(l))
        except ValueError:pass
R.sort(key=lambda r:r['i']);print(len(R),'matches, faults',sum(r['bad']>0 for r in R),'moments',sum(len(r['d']) for r in R));G=c.defaultdict(lambda:c.defaultdict(list))
for q,r in enumerate(R):
    for d in r['d']:
        O=[(o,v) for o,v in zip(d['o'],d['v']) if v];w=O[0][1];e='%s el'%('3-4.5' if d['el']<4.5 else '4.5-6' if d['el']<6 else '6-8' if d['el']<8 else '8+')
        foe=[u for u in d['b']['u'] if not u[1]];th='foe '+('none' if not foe else 'own half' if min(u[3] for u in foe)<400 else 'far')
        room=sum(O[max(range(len(O)),key=lambda i:O[i][1][z])][1][1-z]-w[1-z] for z in(0,1))/2
        for k in('0 room',f'0 room {e}',f'0 room {th}',f'0 room rival {"own" if r["foe"]=="R12b" else "other"}'):G[k][q].append(room)
        for o,v in O[1:]:
            g=sum(v)/2-sum(w)/2
            for k in(f'1 {o[0]}',f'2 {o[0]} {e}',f'3 {o[0]} {th}',f'4 {o[1]} {o[0]}',f'5 {o[1]}'):G[k][q].append(g)
def st(D):
    n=sum(map(len,D.values()));m=sum(map(sum,D.values()))/n;return m,1.96*math.sqrt(sum((sum(x)-m*len(x))**2 for x in D.values()))/n,n
for k in sorted(G):
    m,e,n=st(G[k])
    if n>=60 or k[0]=='0':print('%-34s %+.4f +- %.4f (%d)'%(k,m,e,n))
for h in(0,1):
    P=[k for k in G if k[0]=='4' and sum(len(x) for q,x in G[k].items() if q%2==h)>=25 and st({q:x for q,x in G[k].items() if q%2==h})[0]>.02];D=c.defaultdict(list)
    for k in P:
        for q,x in G[k].items():
            if q%2!=h:D[q]+=x
    if D:print('card+spot above +.02 on half',h,len(P),'-> other half %+.4f +- %.4f (%d)'%st(D))
