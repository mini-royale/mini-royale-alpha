# mk_zk.py: Berserker check. R8b and R9 on the same games against a foe who always has the Berserker, on three 48 test engines (n21* + the FKN15 block = n23*): today's, the proposal (zi), Nov 21 (zw).
import json,random,os
src=open('fixes/cards_brain.py').read();blk=src[src.index('# FKN15 genes'):]
for e in('-m','zi-m','zw-m'):
    s=open('/home/user/engines/n21%s.html'%e).read();g={}
    def r(a,b,n=1):
        global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
    exec(blk);open('/home/user/engines/n23%s.html'%e,'w').write(s)
v=json.load(open('runs/teacher/conf17/v.json'));v['R9']=json.load(open('runs/r9.json'))
L=json.load(open('runs/decklib2.json'));z='berserker';rnd=random.Random(48)
for e in('m','zi','zw'):
    J=[]
    for i in range(240):
        o=['P2','F6h','CHLp','MUSE7t','CHLb','ga9hx'][i%6];dp,de=list(rnd.choice(L)),list(rnd.choice(L))
        if z not in de:
            c=[q for q in range(8) if de[q] in('knight','minipekka','valkyrie','prince','darkprince','barbarians','hog')];de[c[0] if c else 0]=z
        me=(i//6)%2
        for a in('R8b','R9'):J.append(dict(pair=a+'>'+o,seed=343000000+i,a=a if me else o,b=o if me else a,deckP=dp if me else de,deckE=de if me else dp))
    os.makedirs('runs/teacher/zk'+e,exist_ok=True);json.dump(J,open('runs/teacher/zk%s/jobs.json'%e,'w'));json.dump(v,open('runs/teacher/zk%s/v.json'%e,'w'));print(e,len(J))
