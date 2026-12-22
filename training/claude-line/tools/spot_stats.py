import json,glob,collections,statistics as st
S=collections.defaultdict(list); best=collections.Counter(); reg=[]; n=0
for f in glob.glob('runs/teacher/dr/g.?'):
    for l in open(f):
        for x in json.loads(l)['d']:
            n+=1; k0=x['o'][0]; same=[o for o in x['o'] if o[0]==k0[0] and o[3]=='ans']
            nm=lambda o:'heur' if o is k0 else 'mid' if o[1:3]==[270,290] else 'front' if o[2]==300 else 'tower' if o[2]==190 else 'other'
            b=max(same,key=lambda o:o[4]); best[nm(b)]+=1; reg.append(b[4]-k0[4])
            for o in same[1:]: S[nm(o)].append(max(-3000,min(3000,o[4]-k0[4])))
            h=[o for o in x['o'] if o[3]=='hold']; S['hold'].append(max(-3000,min(3000,h[0][4]-k0[4])))
print(n,'decisions; best spot for the usual card',dict(best)); print('gain of best spot: median',st.median(reg),'mean clipped',st.mean(min(3000,r) for r in reg))
for k,v in S.items(): print(k,len(v),'mean vs usual spot %.0f median %.0f better %.2f'%(st.mean(v),st.median(v),sum(a>0 for a in v)/len(v)))
