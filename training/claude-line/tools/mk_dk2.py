# mk_dk2.py <from> <to> <seed> <games>: confirmation cup by the rule of dk1: best 5 of each third of the new decks, 3 best old, 5 live; field = half the 12 best REAL decks of <from>, half balanced test decks.
import json,glob,sys,random,os,collections
a,b,sd,ng=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);T='runs/teacher/';J=json.load(open(T+a+'/jobs.json'));I=json.load(open(T+a+'/decks.json'));W=collections.defaultdict(list)
for f in glob.glob(T+a+'/d.?'):
    for l in open(f):
        r=json.loads(l);j=J[r['i']];W[j['k']].append(r['winner']==j['seat'])
M={k:sum(v)/len(v) for k,v in W.items()};best=lambda S,n:sorted(S,key=M.get,reverse=True)[:n];nm=I['nm'];new=[k for k in M if nm[k]=='new'];new.sort();t=len(new)//3
pick=[k for k in sorted(M) if nm[k].startswith('live')]+best([k for k in M if nm[k]=='cup47b'],3)+best(new[:t],5)+best(new[t:2*t],5)+best(new[2*t:],5);top=[I['D'][k] for k in best(M,12)];bal=json.load(open('runs/decklib3.json'))['test'];rg=random.Random(sd);field=[rg.choice(bal) if i%2 else rg.choice(top) for i in range(ng)]
D=[I['D'][k] for k in pick];O=[]
for i in range(ng):
    for k,x in enumerate(D):
        p=(i>>1)%2==0;O.append(dict(pair=str(k),k=k,seed=sd+i,f='bal' if i%2 else 'strong',a='R12',b='R12',deckP=x if p else field[i],deckE=field[i] if p else x,seat='P' if p else 'E'))
os.makedirs(T+b);json.dump(O,open(T+b+'/jobs.json','w'));json.dump(dict(D=D,nm=[nm[k] for k in pick],model=[M[k] for k in pick],field=field),open(T+b+'/decks.json','w'));json.dump({'R12':json.load(open('runs/r12.json'))},open(T+b+'/v.json','w'));print(pick,len(O))
