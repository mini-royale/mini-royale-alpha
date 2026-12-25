# weak_spots.py <bot> <skip,bots> <dirs...>: the bot's score holding a card, facing it, and the mean of both (its edge with deck luck cancelled: decks stay with the seat, bots swap). Low mean = card handled worst; low own / high foe = the card itself is weak.
import json,glob,sys,math,collections as c
me,skip,*D=sys.argv[1:];skip=skip.split(',');A=c.defaultdict(list);B=c.defaultdict(list);al=[];seen=set()
for d in D:
    for f in glob.glob(f'runs/teacher/{d}/d.?'):
        for l in open(f):
            r=json.loads(l)
            for a,b,x,y,w in((r['a'],r['b'],'deckP','deckE','P'),(r['b'],r['a'],'deckE','deckP','E')):
                if a!=me or b in skip or not r.get(x) or (b,r['seed'],w) in seen: continue
                seen.add((b,r['seed'],w)); s=.5 if r['winner'] not in('P','E') else float(r['winner']==w); al.append(s)
                for k in r[x]:A[k].append(s)
                for k in r[y]:B[k].append(s)
m=lambda v:sum(v)/len(v)
print(len(al),'games, score %.3f'%m(al))
L=sorted(((m(A[k])+m(B[k]))/2,k) for k in A if len(A[k])>=60 and len(B[k])>=60)
for e,k in L: print('%-14s edge %.3f +-%.3f  own %.2f (%d)  foe %.2f (%d)'%(k,e,.98*math.sqrt(.25/len(A[k])+.25/len(B[k])),m(A[k]),len(A[k]),m(B[k]),len(B[k])))
