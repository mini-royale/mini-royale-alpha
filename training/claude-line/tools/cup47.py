# cup47.py make <dir> <seed> <games per deck> <decks.json> <field.json> | score <dir..> — which decks is the best bot strongest with? Every deck meets the same field decks on the same seeds, seats alternate, one bot (R8b) plays both sides.
import json,sys,random,glob,math,os
C=os.path.dirname(os.path.abspath(__file__))+'/../';T=C+'runs/teacher/'
def make(d,sd,n,D,F):
    rg=random.Random(sd);fo=[rg.choice(F) for _ in range(n)];J=[]
    for i in range(n):
        for k,x in enumerate(D):
            p=i%2==0;J.append(dict(pair=str(k),k=k,seed=sd+i,a='R8b',b='R8b',deckP=x if p else fo[i],deckE=fo[i] if p else x,seat='P' if p else 'E'))
    os.makedirs(T+d,exist_ok=True);json.dump(J,open(T+d+'/jobs.json','w'));json.dump(D,open(T+d+'/decks.json','w'));json.dump({'R8b':json.load(open(C+'runs/r8b.json'))},open(T+d+'/v.json','w'));print(d,len(D),'decks',len(J),'games, field',len(F))
def score(ds):
    W={}
    for d in ds:
        J=json.load(open(T+d+'/jobs.json'));D=json.load(open(T+d+'/decks.json'))
        for f in glob.glob(T+d+'/d.?'):
            for l in open(f):
                r=json.loads(l);j=J[r['i']];w=1 if r['winner']==j['seat'] else 0 if r['winner'] in('P','E') else .5
                W.setdefault(tuple(sorted(D[j['k']])),[]).append(w)
    return sorted(((sum(v)/len(v),1.96*math.sqrt(max(.04,(sum(v)/len(v))*(1-sum(v)/len(v)))/len(v)),len(v),list(k)) for k,v in W.items()),reverse=True)
if __name__=='__main__':
    a=sys.argv
    if a[1]=='make': make(a[2],int(a[3]),int(a[4]),json.load(open(a[5])),json.load(open(a[6])))
    else:
        for m,e,n,k in score(a[2:]): print('%.3f +- %.3f %4d %s %s'%(m,e,n,'B' if 'berserker' in k else ' ',' '.join(k)))
