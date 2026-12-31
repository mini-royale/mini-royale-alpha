# mk_dk3.py <to> <seed> <games per deck and pilot> [pilots, comma]: does the gain of the new decks hold away from R12 against R12? Pilots R12 and F6h (a Champion seat), rivals of other styles (owner-style OW1 / OW5, old line, Muse line, hunted attacker), field a third each: decks the owner played, balanced test decks, the best real decks.
import json,sys,random,os
b,sd,ng=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T='runs/teacher/';I=json.load(open(T+'dk2/decks.json'));P=json.load(open(T+'conf43/v.json'));H=json.load(open('runs/hunt11-bases.json'));V={k:P[k] for k in('F6h','CHLb','MUSEqx','P2','MUSE7t','G2x7','R1h')};V['R12']=json.load(open('runs/r12.json'));V.update({k:H[k] for k in('OW1','OW5n')});V['R11']=json.load(open('runs/r11.json'));V['R8b']=json.load(open('runs/r8b.json'));V.update(json.load(open('runs/upper23.json')));V['ga7h']=json.load(open(T+'rank24/v.json'))['ga7h'];PI=(sys.argv[4] if len(sys.argv)>4 else 'R12,F6h').split(',')
pick=[0,1,2,3,4,8,10,18,20,15,16,17];D=[I['D'][k] for k in pick];OWN=[["babydrag","darkprince","freeze","giantskel","goblinhut","log","minionhorde","skelarmy"],["arrows","babydrag","barbhut","darkprince","goblinhut","knight","pekka","rage"],["knight","xbow","minions","fireball","zap","archers","infernotower","skeletons"],["babydrag","barbhut","minipekka","darkprince","freeze","goblinhut","pekka","prince"]]
bal=json.load(open('runs/decklib3.json'))['test'];top=[I['D'][k] for k in(8,10,18,20,15,16,17,22)];
if len(sys.argv)>5:# pool file: its decks + the five live ones, strong field = the counters of the last round
    NW=json.load(open('runs/'+sys.argv[5]));LV=json.load(open('runs/live-bot-decks47.json'))['champ'];D=NW+LV;pick=list(range(len(D)));I=dict(D=D,nm=['new']*len(NW)+['live%d'%(i+1) for i in range(len(LV))],model=[0]*len(D));top=json.load(open(T+'dk8/decks.json'))['C']
FO=['OW1','CHLb','OW5n','MUSEqx','G2x7','P2','OW1','R1h','OW5n','MUSE7t'];rg=random.Random(sd);O=[];field=[]
for i in range(ng):
    t=('own','bal','strong')[i%3];f=rg.choice(dict(own=OWN,bal=bal,strong=top)[t]);foe=FO[rg.randrange(10)];field.append(f)
    for q in PI:
        for k,x in enumerate(D):
            p=(i//3)%2==0;O.append(dict(pair=q,q=q,k=k,seed=sd+i,f=t,a=q if p else foe,b=foe if p else q,deckP=x if p else f,deckE=f if p else x,seat='P' if p else 'E'))
os.makedirs(T+b);json.dump(O,open(T+b+'/jobs.json','w'));json.dump(dict(D=D,nm=[I['nm'][k] for k in pick],model=[I['model'][k] for k in pick],field=field),open(T+b+'/decks.json','w'));json.dump(V,open(T+b+'/v.json','w'));print(len(O))
